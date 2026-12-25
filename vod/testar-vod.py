#!/usr/bin/env python3
"""
Processa as listas de filmes/séries (Ramys Filmes-Series 1 e 2):
- baixa já está em vod/listas/
- deduplica por nome normalizado
- testa amostra estratificada com ffprobe (até 40 por grupo)
- gera: filmes-series.m3u, filmes-series.json, relatorio-vod.md
"""
import json
import random
import re
import subprocess
import sys
from collections import OrderedDict, defaultdict
from datetime import datetime
from pathlib import Path

BASE = Path("/home/aylons1/tv-philco/vod")
LISTAS = BASE / "listas"
sys.path.insert(0, str(BASE.parent / "canais"))

ARQUIVOS = [
    "ramys-filmes-series.m3u8",
    "ramys-filmes-series2.m3u8",
]

OUT_M3U = BASE / "filmes-series.m3u"
OUT_JSON = BASE / "filmes-series.json"
RELATORIO = BASE / "relatorio-vod.md"

WORKERS = 16
TIMEOUT = 30
RW_TIMEOUT_US = 25_000_000
POR_GRUPO = 40  # amostra por grupo
random.seed(42)

EMOJI_RE = re.compile(
    "[" 
    u"\U0001F300-\U0001F5FF" u"\U0001F600-\U0001F64F"
    u"\U0001F680-\U0001F6FF" u"\U00002600-\U000027BF"
    u"\U0001F900-\U0001F9FF" u"\U00002B00-\U00002BFF"
    u"\U0001FA00-\U0001FA6F" u"\U0000FE00-\U0000FE0F"
    "]+"
)


def _attr(attrs: str, name: str) -> str:
    m = re.search(rf'{name}="([^"]*)"', attrs)
    return m.group(1) if m else ""


def parse_m3u(path: Path):
    lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    items = []
    pending = None
    ua = None
    referer = None
    for raw in lines:
        line = raw.strip()
        if not line:
            continue
        if line.startswith("#EXTINF:"):
            attrs, _, nome = line[8:].partition(",")
            pending = {
                "nome": nome.strip(),
                "tvg_id": _attr(attrs, "tvg-id"),
                "tvg_logo": _attr(attrs, "tvg-logo"),
                "group_title": _attr(attrs, "group-title"),
            }
            ua = None
            referer = None
        elif line.startswith("#EXTVLCOPT:"):
            opt = line[11:].strip()
            if opt.startswith("http-user-agent="):
                ua = opt[16:].strip('"')
            elif opt.startswith("http-referrer="):
                referer = opt[14:].strip('"')
        elif line.startswith("#"):
            continue
        else:
            if pending is not None:
                items.append({**pending, "nome": limpar_nome(pending["nome"]),
                              "url": line, "ua": ua, "referer": referer})
                pending = None
                ua = None
                referer = None
    return items


def norm_name(name: str) -> str:
    n = name.lower()
    n = re.sub(r"\(?\b(fhd|hd|sd|4k|uhd|h\.?\s?26[45]|hevc)\b\)?", " ", n)
    n = re.sub(r"\(\d{3,4}p\)", " ", n)
    n = re.sub(r"[^a-z0-9à-ÿ]+", "", n)
    return n


def limpar_nome(nome: str) -> str:
    """Corrige EXTINF malformados onde atributos vazaram para o nome."""
    if '" tvg-' in nome or 'group-title="' in nome:
        partes = nome.split(",")
        cand = partes[-1].strip().strip('"').strip()
        if cand and '" tvg-' not in cand and 'group-title=' not in cand:
            return cand
    return nome.strip()


def limpar_grupo(g: str) -> str:
    g = EMOJI_RE.sub("", g).strip()
    g = re.sub(r"\s+", " ", g)
    return g


def vod_cat(group: str) -> str:
    g = group.lower()
    if "séri" in g or "série" in g or g.startswith("series") or "séries" in g:
        return "Séries"
    return "Filmes"


def quality_score(name: str) -> int:
    n = name.lower()
    s = 0
    if "4k" in n or "uhd" in n:
        s += 3
    if "fhd" in n:
        s += 3
    if re.search(r"\bhd\b", n):
        s += 2
    if re.search(r"\bsd\b", n):
        s += 1
    if "h.265" in n or "hevc" in n:
        s -= 1
    return s


def test_item(it, timeout=TIMEOUT):
    cmd = [
        "ffprobe", "-v", "error",
        "-select_streams", "v:0",
        "-show_entries", "stream=codec_name,width,height",
        "-show_entries", "format=duration",
        "-of", "json",
        "-rw_timeout", str(RW_TIMEOUT_US),
    ]
    if it.get("ua"):
        cmd += ["-user_agent", it["ua"]]
    if it.get("referer"):
        cmd += ["-headers", f"Referer: {it['referer']}\r\n"]
    cmd.append(it["url"])
    try:
        r = subprocess.run(cmd, capture_output=True, timeout=timeout, text=True)
        if r.returncode == 0:
            data = json.loads(r.stdout)
            streams = data.get("streams", [])
            if streams:
                st = streams[0]
                it["codec"] = st.get("codec_name")
                it["height"] = st.get("height")
                dur = data.get("format", {}).get("duration")
                it["duration"] = round(float(dur)) if dur else None
                it["passed"] = True
                it["error"] = None
            else:
                it["passed"] = False
                it["error"] = "sem stream de vídeo"
        else:
            it["passed"] = False
            err = (r.stderr or "").strip().splitlines()
            it["error"] = err[-1][:120] if err else f"ffprobe exit {r.returncode}"
    except subprocess.TimeoutExpired:
        it["passed"] = False
        it["error"] = f"timeout {timeout}s"
    except Exception as e:  # noqa: BLE001
        it["passed"] = False
        it["error"] = str(e)[:120]
    return it


def sigla_de(nome: str) -> str:
    words = re.findall(r"[A-Za-zÀ-ÿ]+", nome)
    s = ""
    for w in words:
        if len(s) >= 3:
            break
        if w.lower() not in ("o", "a", "de", "da", "do", "the", "film", "movie", "serie", "séries"):
            s += w[0].upper()
    if len(s) < 3:
        s = re.sub(r"[^A-Za-z]", "", nome)[:3].upper()
    return s[:3]


def cor_de(nome: str) -> str:
    import hashlib
    h = hashlib.md5(nome.encode()).hexdigest()
    r = max(0, min(180, int(h[0:2], 16) // 2))
    g = max(0, min(180, int(h[2:4], 16) // 2))
    b = max(0, min(180, int(h[4:6], 16) // 2))
    return f"#{r:02x}{g:02x}{b:02x}"


def main():
    print("=" * 60)
    print("VOD - FILMES E SÉRIES")
    print("=" * 60)

    todos = []
    for arq in ARQUIVOS:
        p = LISTAS / arq
        if not p.exists():
            print(f"  AVISO: {arq} não encontrado")
            continue
        items = parse_m3u(p)
        print(f"  {arq}: {len(items)} itens")
        todos.extend(items)
    print(f"\nTotal lido: {len(todos)}")

    # Dedup por nome normalizado (mantém maior qualidade; primeira lista tem prioridade)
    best = OrderedDict()
    for it in todos:
        key = norm_name(it["nome"])
        if not key:
            continue
        if key not in best or quality_score(it["nome"]) > quality_score(best[key]["nome"]):
            best[key] = it
    unicos = list(best.values())
    print(f"Após deduplicação: {len(unicos)}")

    # Agrupar e montar amostra estratificada
    por_grupo = defaultdict(list)
    for it in unicos:
        it["grupo"] = limpar_grupo(it["group_title"]) or "Filmes"
        por_grupo[it["grupo"]].append(it)

    amostra = []
    for grupo, items in por_grupo.items():
        n = min(POR_GRUPO, len(items))
        amostra.extend(random.sample(items, n))
    print(f"Amostra de teste: {len(amostra)} itens ({len(por_grupo)} grupos)")

    # Testar amostra em paralelo
    from concurrent.futures import ThreadPoolExecutor, as_completed
    ok = 0
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futs = [ex.submit(test_item, it) for it in amostra]
        for f in as_completed(futs):
            if f.result().get("passed"):
                ok += 1
    print(f"Amostra testada: {ok}/{len(amostra)} funcionaram ({100*ok//max(1,len(amostra))}%)")

    # M3U completo (deduplicado, grupos limpos)
    with open(OUT_M3U, "w", encoding="utf-8") as f:
        f.write("#EXTM3U\n")
        for it in unicos:
            logo = it.get("tvg_logo") or ""
            parts = [f'#EXTINF:-1 tvg-name="{it["nome"]}"']
            if logo:
                parts.append(f'tvg-logo="{logo}"')
            parts.append(f'group-title="{it["grupo"]}",{it["nome"]}')
            f.write(" ".join(parts) + f"\n{it['url']}\n")
    print(f"M3U salvo: {OUT_M3U} ({len(unicos)} itens)")

    # JSON no formato do app (num/nome/sigla/cor/cat/qual/url)
    output = []
    for i, it in enumerate(sorted(unicos, key=lambda x: (vod_cat(x["grupo"]), x["grupo"], x["nome"].lower())), 1):
        qual = ""
        if it.get("height"):
            qual = "HD" if it["height"] >= 720 else "SD"
        output.append({
            "num": i,
            "nome": it["nome"],
            "sigla": sigla_de(it["nome"]),
            "cor": cor_de(it["nome"]),
            "cat": vod_cat(it["grupo"]),
            "qual": qual,
            "url": it["url"],
        })
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=1)
    print(f"JSON salvo: {OUT_JSON} ({len(output)} itens)")

    # Relatório
    hoje = datetime.now().strftime("%d/%m/%Y %H:%M")
    L = []
    L.append("# Relatório VOD - Filmes e Séries (MeloTV)\n")
    L.append(f"**Data:** {hoje}\n")
    L.append("**Fonte principal:** Ramys/Iptv-Brasil-2027 (GitHub, 1.5k stars) - "
             "`Filmes-Series.m3u8` + `Filmes-Series-2.m3u8`, deduplicados por nome.\n")
    L.append("## Números\n")
    L.append(f"- Lidos das 2 listas: **{len(todos)}**")
    L.append(f"- Únicos após deduplicação: **{len(unicos)}**")
    L.append(f"- Amostra testada (até {POR_GRUPO}/grupo): **{len(amostra)}**")
    L.append(f"- Amostra funcionou: **{ok}** ({100*ok//max(1,len(amostra))}%)\n")

    L.append("## Grupos\n")
    L.append("| Grupo | Itens | Testados | OK |")
    L.append("|-------|-------|----------|----|")
    for grupo in sorted(por_grupo):
        items = por_grupo[grupo]
        testados = [it for it in amostra if it["grupo"] == grupo]
        oks = sum(1 for it in testados if it.get("passed"))
        L.append(f"| {grupo} | {len(items)} | {len(testados)} | {oks} |")
    L.append("")

    L.append("## Amostra - detalhes das falhas\n")
    falhas = [it for it in amostra if not it.get("passed")]
    if falhas:
        L.append("| Título | Grupo | Erro |")
        L.append("|--------|-------|------|")
        for it in sorted(falhas, key=lambda x: x["nome"].lower()):
            L.append(f"| {it['nome']} | {it['grupo']} | {it.get('error','')} |")
    else:
        L.append("*Nenhuma falha na amostra.*")
    L.append("")

    L.append("## Fontes gratuitas e legais (complemento, foco Brasil)\n")
    L.append("| Fonte | Tipo | Acesso | Observação |")
    L.append("|-------|------|--------|------------|")
    L.append("| Pluto TV | AVOD (grátis c/ anúncios) | pluto.tv/br | Canais ao vivo BR + filmes/séries sob demanda; opera no Brasil |")
    L.append("| Plex | AVOD | watch.plex.tv | Catálogo BR; apps para quase toda smart TV |")
    L.append("| Samsung TV Plus | AVOD | TVs Samsung | Canais grátis ao vivo + filmes/séries |")
    L.append("| LG Channels | AVOD | TVs LG | Idem para TVs LG |")
    L.append("| Globoplay (faixa grátis) | Freemium | globoplay.com | Conta Globo grátis: TV ao vivo + parte do catálogo |")
    L.append("| +SBT / RecordPlus / Bandplay | Grátis | apps/sites oficiais | TV ao vivo e sob demanda das emissoras |")
    L.append("| TV Brasil Play | Grátis | tvbrasil.ebc.com.br | EBC, sob demanda |")
    L.append("| Internet Archive | Domínio público | archive.org/details/movies | Links diretos .mp4; coleções feature_films, classic_tv |")
    L.append("| Tubi | AVOD | tubitv.com | NÃO opera oficialmente no Brasil (EUA/MÉXICO/LATAM) |")
    L.append("| Roku Channel | AVOD | therokuchannel.com | Não tem lançamento oficial no Brasil |")
    L.append("")
    L.append("### Exemplos verificados no Internet Archive (links diretos, testados com ffprobe)\n")
    L.append("| Filme | Ano | Codec | Duração | Link direto |")
    L.append("|-------|-----|-------|---------|-------------|")
    L.append("| A Rainha Diaba (BR) | 1974 | h264 640x464 | 99 min | https://archive.org/download/a-rainha-diaba-1974/A%20Rainha%20Diaba%201974.ia.mp4 |")
    L.append("| Êxtase Tropical (BR) | 1969 | h264 640x480 | 67 min | https://archive.org/download/extasis-tropical-1969/Extasis%20tropical%20(1969).mp4 |")
    L.append("")
    L.append("*Nota: downloads do Archive.org podem demorar a iniciar (arquivos grandes, ~300-1200 MB).*\n")
    L.append("## Arquivos gerados\n")
    L.append(f"- `filmes-series.m3u` - lista completa ({len(unicos)} itens, grupos organizados)")
    L.append(f"- `filmes-series.json` - mesmo conteúdo no formato do app ({len(output)} itens)")
    L.append(f"- `listas/` - M3Us originais baixados")
    L.append("")

    with open(RELATORIO, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    print(f"Relatório salvo: {RELATORIO}")
    print("=" * 60)
    print(f"RESUMO: {len(unicos)} títulos únicos -> {ok}/{len(amostra)} na amostra OK")
    print("=" * 60)


if __name__ == "__main__":
    main()