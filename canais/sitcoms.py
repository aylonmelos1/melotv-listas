#!/usr/bin/env python3
"""
Gera canais-sitcoms.m3u / canais-sitcoms.json: um canal 24h por sitcode,
testado com ffprobe (H.264, altura <= 1080).

Fonte: grupos "24h" das listas Ramys em canais/listas/.
"""
import hashlib
import json
import re
import subprocess
from pathlib import Path

BASE = Path("/home/aylons1/tv-philco/canais")
LISTAS = BASE / "listas"
OUT_M3U = BASE / "canais-sitcoms.m3u"
OUT_JSON = BASE / "canais-sitcoms.json"
RELATORIO = BASE / "relatorio-sitcoms.md"

FONTES = [
    # listas Ramys (canais 24h)
    "ramys-so-canais.m3u8", "ramys-so-canais2.m3u8", "ramys-br02.m3u8",
    "ramys-br03.m3u8", "ramys-br04.m3u8", "ramys-canais.m3u8", "ramys-br01.m3u8",
    # fontes novas (GitHub/iptv-org/Doubo)
    "bersoc-247.m3u", "iptvorg-comedy.m3u", "arazi-sitcoms.m3u",
    "streamline-series.m3u", "streamline-comedy.m3u",
]

# (rótulo, palavras-chave no nome)
SITCOMS = [
    ("Friends", ["friends"]),
    ("The Big Bang Theory", ["big bang"]),
    ("Two and a Half Men (Dois Homens e Meio)", ["dois homens e meio", "two and a half men", "two & a half men"]),
    ("Mr. Bean", ["mr. bean", "mr bean"]),
    ("Chaves", ["chaves", "el chavo del 8", "chavo del ocho"]),
    ("South Park", ["south park"]),
    ("American Dad", ["american dad"]),
    ("Bob's Burgers", ["bobs burgers", "bob's burgers"]),
    ("Rick and Morty", ["rick e morty", "rick and morty"]),
    ("iCarly", ["icarly"]),
    ("Everybody Hates Chris (Todo Mundo Odeia o Chris)", ["todo mundo odeia o", "alle hassen chris", "everybody hates chris"]),
    ("The Fresh Prince of Bel-Air (Um Maluco no Pedaço)", ["um maluco no peda", "fresh prince"]),
    ("The Nanny (A Patroa e as Crianças)", ["patroa e as crianc", "the nanny"]),
    ("Os Simpsons", ["simpsons"]),
    ("Chapolin Colorado", ["chapolin", "chapolim"]),
]

GRUPOS_24H = re.compile(r"(24\s*horas?|24h|24/7|s[ée]ries? 24|sitcom|comed|series|s[ée]ries|shows)", re.I)
MAX_CANDIDATOS_POR_SITCOM = 10
WORKERS = 8
TIMEOUT = 15


def parse(path: Path):
    """Retorna [(nome, grupo, url)] de entradas EXTINF."""
    out = []
    pending = None
    for raw in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        s = raw.strip()
        if not s:
            continue
        if s.startswith("#EXTINF:"):
            attrs, _, nome = s[8:].partition(",")
            gt = re.search(r'group-title="([^"]*)"', attrs)
            tn = re.search(r'tvg-name="([^"]*)"', attrs)
            logo = re.search(r'tvg-logo="([^"]*)"', attrs)
            pending = {
                "nome": (tn.group(1) if tn else nome).strip(),
                "grupo": gt.group(1) if gt else "",
                "logo": logo.group(1) if logo else "",
            }
        elif s.startswith("#EXTGRP:"):
            # formato alternativo: grupo em linha própria (ex.: arazi001/iptv)
            if pending is not None:
                pending["grupo"] = s[8:].strip()
        elif s.startswith("#"):
            continue
        elif pending is not None:
            out.append((pending["nome"], pending["grupo"], s, pending["logo"]))
            pending = None
    return out


def prioridade(nome: str, url: str = "") -> int:
    """Canais genéricos/ao-vivo antes de VOD; [24H] X antes de canais de temporada."""
    n = nome.lower()
    p = 0
    if re.search(r"s0?\d|\bst(?:ation)?\b|temporada", n):
        p += 2
    if re.search(r"\d{1,2}\b", n):
        p += 1
    if n.startswith("[24h]"):
        p -= 3
    if "24 hs" in n or n.endswith("24h"):
        p -= 2
    # URLs de canal ao vivo (/live/, .m3u8, .ts) antes de VOD (/movie/, /series/, .mp4)
    u = url.lower()
    if "/live/" in u or u.endswith((".m3u8", ".ts")):
        p -= 2
    if "/movie/" in u or "/series/" in u or u.endswith(".mp4"):
        p += 2
    return p


def testar(url: str):
    cmd = ["ffprobe", "-v", "error", "-select_streams", "v:0",
           "-show_entries", "stream=codec_name,width,height",
           "-show_entries", "format=duration", "-of", "json",
           "-rw_timeout", "12000000", url]
    try:
        r = subprocess.run(cmd, capture_output=True, timeout=TIMEOUT, text=True)
        if r.returncode == 0:
            d = json.loads(r.stdout)
            st = d.get("streams", [{}])[0]
            codec, alt = st.get("codec_name"), st.get("height")
            # altura 0/None aceitável (streams .ts às vezes não reportam na hora)
            if codec == "h264" and (not alt or alt <= 1080):
                return {"ok": True, "codec": codec, "altura": alt or 0}
            return {"ok": False, "motivo": f"codec={codec} altura={alt}"}
        err = (r.stderr or "").strip().splitlines()
        return {"ok": False, "motivo": err[-1][:100] if err else f"exit {r.returncode}"}
    except subprocess.TimeoutExpired:
        return {"ok": False, "motivo": f"timeout {TIMEOUT}s"}
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "motivo": str(e)[:100]}


def sigla_de(nome: str) -> str:
    s = ""
    for w in re.findall(r"[A-Za-zÀ-ÿ]+", nome):
        if len(s) >= 3:
            break
        if w.lower() not in ("o", "a", "de", "da", "do", "the", "24h", "hs"):
            s += w[0].upper()
    if len(s) < 3:
        s = re.sub(r"[^A-Za-z]", "", nome)[:3].upper()
    return s[:3]


def cor_de(nome: str) -> str:
    h = hashlib.md5(nome.encode()).hexdigest()
    r = max(0, min(180, int(h[0:2], 16) // 2))
    g = max(0, min(180, int(h[2:4], 16) // 2))
    b = max(0, min(180, int(h[4:6], 16) // 2))
    return f"#{r:02x}{g:02x}{b:02x}"


def main():
    # 1. Coletar candidatos por sitcode
    todos = []
    for arq in FONTES:
        p = LISTAS / arq
        if p.exists():
            todos.extend(parse(p))
    print(f"Entradas lidas das listas: {len(todos)}")

    candidados = {}
    for rotulo, chaves in SITCOMS:
        vistos = set()
        cands = []
        for nome, grupo, url, logo in todos:
            if not GRUPOS_24H.search(grupo):
                continue
            nl = nome.lower()
            if any(c in nl for c in chaves):
                if url in vistos:
                    continue
                vistos.add(url)
                cands.append({"nome": nome, "grupo": grupo, "url": url, "logo": logo})
        cands.sort(key=lambda c: (prioridade(c["nome"], c["url"]), c["nome"]))
        candidados[rotulo] = cands[:MAX_CANDIDATOS_POR_SITCOM]
        print(f"  {rotulo}: {len(cands)} candidatos -> top {min(MAX_CANDIDATOS_POR_SITCOM, len(cands))}")

    # 2. Testar candidatos em paralelo
    alvos = [(r, c) for r, cs in candidados.items() for c in cs]
    from concurrent.futures import ThreadPoolExecutor, as_completed
    res = {}
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futs = {ex.submit(testar, c["url"]): (r, c["url"]) for r, c in alvos}
        for f in as_completed(futs):
            res[futs[f]] = f.result()

    # 3. Escolher o melhor canal que passou por sitcode
    escolhidos = []
    falhas = []
    for rotulo, _ in SITCOMS:
        cands = candidados[rotulo]
        escolhido = None
        for c in cands:
            r = res.get((rotulo, c["url"]))
            if r and r["ok"]:
                escolhido = c
                escolhido["resultado"] = r
                break
        if escolhido:
            escolhidos.append(escolhido)
            print(f"  OK  {rotulo}: {escolhido['nome']} ({escolhido['resultado']['codec']} {escolhido['resultado']['altura']}p)")
        else:
            falhas.append((rotulo, cands))
            print(f"  FALHOU {rotulo}: nenhum dos {len(cands)} candidatos passou")

    # 4. M3U
    with open(OUT_M3U, "w", encoding="utf-8") as f:
        f.write("#EXTM3U\n")
        for c in escolhidos:
            parts = [f'#EXTINF:-1 tvg-name="{c["nome"]}"']
            if c.get("logo"):
                parts.append(f'tvg-logo="{c["logo"]}"')
            parts.append(f'group-title="Séries 24h",{c["nome"]}')
            f.write(" ".join(parts) + f"\n{c['url']}\n")
    print(f"\nM3U salvo: {OUT_M3U} ({len(escolhidos)} canais)")

    # 5. JSON (formato do app)
    output = []
    for i, c in enumerate(escolhidos, 1):
        alt = c["resultado"]["altura"]
        output.append({
            "num": i,
            "nome": c["nome"],
            "sigla": sigla_de(c["nome"]),
            "cor": cor_de(c["nome"]),
            "cat": "Variedades",
            "qual": "HD" if alt >= 720 else "SD",
            "url": c["url"],
        })
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=1)
    print(f"JSON salvo: {OUT_JSON} ({len(output)} canais)")

    # 6. Relatório
    L = ["# Canais 24h de Sitcoms - MeloTV\n"]
    L.append("Um canal por sitcode, testado com ffprobe (H.264, <= 1080p).\n")
    L.append("## Escolhidos\n")
    L.append("| Sitcode | Canal | Codec | Altura | URL |")
    L.append("|---------|-------|-------|--------|-----|")
    for c in escolhidos:
        r = c["resultado"]
        L.append(f"| {c['nome']} | {c['nome']} | {r['codec']} | {r['altura']}p | `{c['url']}` |")
    if falhas:
        L.append("\n## Sem canal funcional\n")
        for rotulo, cands in falhas:
            L.append(f"- **{rotulo}**: {len(cands)} candidatos testados, nenhum passou")
    L.append("\n## Arquivos\n")
    L.append("- `canais-sitcoms.m3u` - pra qualquer app IPTV (group-title \"Séries 24h\")")
    L.append("- `canais-sitcoms.json` - formato do app MeloTV")
    with open(RELATORIO, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print(f"Relatório salvo: {RELATORIO}")
    print(f"\nRESUMO: {len(escolhidos)}/{len(SITCOMS)} sitcodes com canal funcional")


if __name__ == "__main__":
    main()