#!/usr/bin/env python3
"""
Testa só os CANAIS AO VIVO das listas baixadas em canais/listas/
(iptv-org BR/PT, Free-TV BR, Ramys Canais/BR01-04/Só-Canais).
Filmes/séries (VOD) são ignorados aqui; quem testa VOD é vod/testar-vod.py.

Regras reutilizadas de ampliar.py: filtro de pirataria/política,
critério H.264 com altura <= 1080, 2 rodadas de ffprobe.

Saídas:
  - canais-testados.json        (16 originais + recomendados aprovados)
  - canais-testados-todos.m3u   (todos os aprovados, recomendados primeiro)
  - canais-resultados.csv       (resultado de cada canal testado)
  - relatorio-testes-2512.md    (relatório completo)
"""
import csv
import json
import re
import subprocess
import sys
from collections import OrderedDict
from datetime import datetime
from pathlib import Path

BASE = Path("/home/aylons1/tv-philco/canais")
sys.path.insert(0, str(BASE))
import ampliar as a  # reuso: Channel, filtro, categorias, sigla/cor, build_output_json

LISTAS = BASE / "listas"
FONTES = [
    ("iptv-org BR", "iptvorg-br.m3u"),
    ("iptv-org PT", "iptvorg-por.m3u"),
    ("Free-TV BR", "freetv-brazil.m3u8"),
    ("iptv-com BR", "iptvcom-brazil.m3u"),
    ("Ramys Canais", "ramys-canais.m3u8"),
    ("Ramys BR01", "ramys-br01.m3u8"),
    ("Ramys BR02", "ramys-br02.m3u8"),
    ("Ramys BR03", "ramys-br03.m3u8"),
    ("Ramys BR04", "ramys-br04.m3u8"),
    ("Ramys Só-Canais", "ramys-so-canais.m3u8"),
    ("Ramys Só-Canais 2", "ramys-so-canais2.m3u8"),
]

OUT_JSON = BASE / "canais-testados.json"
OUT_M3U = BASE / "canais-testados-todos.m3u"
OUT_CSV = BASE / "canais-resultados.csv"
RELATORIO = BASE / "relatorio-testes-2512.md"

# Configuração dos testes (poucas conexões para não saturar o Wi-Fi da casa)
WORKERS_R1 = 6
RW_R1_US = 10_000_000   # 10s
TIMEOUT_R1 = 12         # s
WORKERS_R2 = 4
RW_R2_US = 20_000_000   # 20s
TIMEOUT_R2 = 25         # s
RETRIES_R2 = 1

# Categorias extras para group-titles das listas Ramys
a.CATEGORY_MAP.update({
    "séries": "Variedades", "series": "Variedades", "séries": "Variedades",
    "lançamentos": "Filmes", "lancamentos": "Filmes",
    "rádios": "Música", "radios": "Música", "radio": "Música",
    "novelas": "Variedades", "cam": "Variedades", "reality": "Variedades",
})


# ===================== PARSER PRÓPRIO (trata #EXTVLCOPT) =====================
def _attr(attrs: str, name: str) -> str:
    m = re.search(rf'{name}="([^"]*)"', attrs)
    return m.group(1) if m else ""


def parse_m3u(path: Path) -> list:
    """Parseia M3U/M3U8 capturando #EXTVLCOPT (user-agent/referer)."""
    lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    channels = []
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
                nome = pending["nome"]
                # corrige EXTINF malformados (atributos vazando pro nome)
                if '" tvg-' in nome or 'group-title="' in nome:
                    partes = nome.split(",")
                    cand = partes[-1].strip().strip('"').strip()
                    if cand and '" tvg-' not in cand and "group-title=" not in cand:
                        nome = cand
                ch = a.Channel(
                    nome=nome,
                    tvg_id=pending["tvg_id"],
                    tvg_logo=pending["tvg_logo"],
                    group_title=pending["group_title"],
                    url=line,
                    ua=ua,
                    referer=referer,
                )
                channels.append(ch)
                pending = None
                ua = None
                referer = None
    return channels


# ===================== FILTRO VOD =====================
def is_vod(url: str) -> bool:
    """True para filme/série: URL /movie/ ou /series/, ou arquivo de vídeo direto."""
    u = url.lower()
    if "/movie/" in u or "/series/" in u:
        return True
    return u.split("?", 1)[0].endswith((".mp4", ".mkv", ".avi"))


# ===================== DEDUPLICATE POR NOME =====================
def norm_name(name: str) -> str:
    n = name.lower()
    n = re.sub(r"\(?\b(fhd|hd|sd|4k|uhd|h\.?\s?26[45]|hevc|x26[45])\b\)?", " ", n)
    n = re.sub(r"\(\d{3,4}p\)", " ", n)
    n = re.sub(r"[^a-z0-9à-ÿ]+", "", n)
    return n


def quality_score(name: str) -> int:
    n = name.lower()
    s = 0
    if "h.265" in n or "hevc" in n or "h265" in n:
        s -= 2
    if "4k" in n or "uhd" in n:
        s += 3
    if "fhd" in n:
        s += 3
    if re.search(r"\bhd\b", n):
        s += 2
    if re.search(r"\bsd\b", n):
        s += 1
    return s


def dedup_por_nome(channels: list) -> list:
    """Uma entrada por canal (nome normalizado); fica a de maior qualidade."""
    best: "OrderedDict[str, a.Channel]" = OrderedDict()
    for ch in channels:
        key = norm_name(ch.nome) or ch.tvg_id.lower()
        if not key:
            continue
        if key not in best or quality_score(ch.nome) > quality_score(best[key].nome):
            best[key] = ch
    return list(best.values())


# ===================== TESTE (regista erro) =====================
def test_one(ch: a.Channel, rw_timeout_us: int, timeout_sec: int) -> a.Channel:
    cmd = [
        "ffprobe", "-v", "error",
        "-select_streams", "v:0",
        "-show_entries", "stream=codec_name,width,height",
        "-of", "json",
        "-rw_timeout", str(rw_timeout_us),
    ]
    if ch.ua:
        cmd += ["-user_agent", ch.ua]
    if ch.referer:
        cmd += ["-headers", f"Referer: {ch.referer}\r\n"]
    cmd.append(ch.url)
    try:
        r = subprocess.run(cmd, capture_output=True, timeout=timeout_sec, text=True)
        if r.returncode == 0:
            data = json.loads(r.stdout)
            streams = data.get("streams", [])
            if streams:
                st = streams[0]
                ch.codec = st.get("codec_name")
                ch.height = st.get("height")
                if ch.codec == "h264" and ch.height and ch.height <= 1080:
                    ch.passed = True
                    ch.error = None
                else:
                    ch.passed = False
                    ch.error = f"codec={ch.codec}, altura={ch.height}"
            else:
                ch.passed = False
                ch.error = "sem stream de vídeo"
        else:
            ch.passed = False
            err = (r.stderr or "").strip().splitlines()
            ch.error = err[-1][:120] if err else f"ffprobe exit {r.returncode}"
    except subprocess.TimeoutExpired:
        ch.passed = False
        ch.error = f"timeout {timeout_sec}s"
    except Exception as e:  # noqa: BLE001
        ch.passed = False
        ch.error = str(e)[:120]
    return ch


def test_round(channels: list, workers: int, rw_us: int, timeout: int, retries: int) -> list:
    from concurrent.futures import ThreadPoolExecutor, as_completed

    def run_with_retry(ch):
        for _ in range(retries + 1):
            test_one(ch, rw_us, timeout)
            if ch.passed:
                break
        return ch

    results = []
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(run_with_retry, ch): ch for ch in channels}
        for f in as_completed(futs):
            results.append(f.result())
    return results


# ===================== MAIN =====================
def main():
    print("=" * 60)
    print("TESTE COMPLETO DE CANAIS - MELOTV")
    print("=" * 60)

    # 1. Parsear todas as listas
    todos = []
    stats_fonte = {}
    for fonte, arquivo in FONTES:
        p = LISTAS / arquivo
        if not p.exists():
            print(f"  AVISO: {arquivo} não encontrado, pulando")
            continue
        chs = parse_m3u(p)
        for ch in chs:
            ch.fonte = fonte
        stats_fonte[fonte] = len(chs)
        todos.extend(chs)
        print(f"  {fonte}: {len(chs)} entradas ({arquivo})")
    print(f"\nTotal lido: {len(todos)}")

    # 2. Tirar VOD antes do dedup (um filme não pode eliminar um canal de mesmo nome)
    ao_vivo = [ch for ch in todos if not is_vod(ch.url)]
    vod_ignorados = len(todos) - len(ao_vivo)
    print(f"Filmes/séries ignorados (vod/testar-vod.py): {vod_ignorados}")

    # 2b. Deduplicar por nome normalizado
    unique = dedup_por_nome(ao_vivo)
    print(f"Após deduplicação por nome: {len(unique)}")

    # 3. Filtro de política (regras ampliar.py) - marca recomendados/excluídos
    aprovados_politica, excluidos, exclude_counts = a.filter_channels(unique)
    print(f"Política: {len(aprovados_politica)} elegíveis, {len(excluidos)} excluídos")

    # 4. Testar TODOS (fase 1 rápida, fase 2 estrita nos aprovados)
    print(f"\nFase 1: {len(unique)} canais (workers={WORKERS_R1}, timeout={TIMEOUT_R1}s)...")
    fase1 = test_round(unique, WORKERS_R1, RW_R1_US, TIMEOUT_R1, retries=0)
    passou1 = [ch for ch in unique if ch.passed]
    print(f"  Fase 1: {len(passou1)} passaram")

    print(f"Fase 2: {len(passou1)} canais (workers={WORKERS_R2}, timeout={TIMEOUT_R2}s, retry={RETRIES_R2})...")
    test_round(passou1, WORKERS_R2, RW_R2_US, TIMEOUT_R2, retries=RETRIES_R2)
    aprovados = [ch for ch in unique if ch.passed]
    print(f"  Fase 2: {len(aprovados)} aprovados finais")

    recomendados = [ch for ch in aprovados if ch in aprovados_politica]
    funcionam_excluidos = [ch for ch in aprovados if ch not in aprovados_politica]
    print(f"  Recomendados (política ok): {len(recomendados)}")
    print(f"  Funcionam mas excluídos por política: {len(funcionam_excluidos)}")

    # 5. CSV com tudo
    with open(OUT_CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["nome", "fonte", "categoria", "url", "codec", "altura", "status", "motivo"])
        for ch in unique:
            status = "OK" if ch.passed else "FALHOU"
            w.writerow([ch.nome, getattr(ch, "fonte", ""), a.map_category(ch.group_title),
                        ch.url, ch.codec or "", ch.height or "", status, ch.error or ""])
    print(f"\nCSV salvo: {OUT_CSV}")

    # 6. JSON final (16 originais + recomendados aprovados)
    existing = a.load_existing_channels()
    output_json = a.build_output_json(existing, recomendados)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(output_json, f, ensure_ascii=False, indent=2)
    print(f"JSON salvo: {OUT_JSON} ({len(output_json)} canais)")

    # 7. M3U com todos os aprovados (recomendados primeiro)
    def m3u_entry(ch):
        cat = a.map_category(ch.group_title)
        logo = ch.tvg_logo or ""
        parts = [f'#EXTINF:-1 tvg-name="{ch.nome}"']
        if logo:
            parts.append(f'tvg-logo="{logo}"')
        parts.append(f'group-title="{cat}",{ch.nome}')
        return " ".join(parts) + f"\n{ch.url}\n"

    with open(OUT_M3U, "w", encoding="utf-8") as f:
        f.write("#EXTM3U\n")
        for ch in sorted(recomendados, key=lambda c: (a.map_category(c.group_title), c.nome.lower())):
            f.write(m3u_entry(ch))
        for ch in sorted(funcionam_excluidos, key=lambda c: (a.map_category(c.group_title), c.nome.lower())):
            f.write(m3u_entry(ch))
    print(f"M3U salvo: {OUT_M3U}")

    # 8. Relatório
    hoje = datetime.now().strftime("%d/%m/%Y %H:%M")
    L = []
    L.append("# Relatório de Teste Completo de Canais - MeloTV\n")
    L.append(f"**Data:** {hoje}\n")
    L.append("**Fontes:** " + ", ".join(f"{k} ({v})" for k, v in stats_fonte.items()) + "\n")
    L.append(f"**Método:** ffprobe 2 fases (fase 1: {WORKERS_R1} workers/{TIMEOUT_R1}s; "
             f"fase 2: {WORKERS_R2} workers/{TIMEOUT_R2}s + {RETRIES_R2} retry). "
             f"Critério: H.264, altura <= 1080. Filtro de política conforme ampliar.py.\n")
    L.append("## Números\n")
    L.append(f"- Lidos das 10 listas: **{len(todos)}**")
    L.append(f"- Filmes/séries ignorados (testados em vod/testar-vod.py): **{vod_ignorados}**")
    L.append(f"- Únicos após deduplicação por nome: **{len(unique)}**")
    L.append(f"- Excluídos por política (não testados como recomendados): **{len(excluidos)}**")
    L.append(f"- Aprovados na fase 1: **{len(passou1)}**")
    L.append(f"- Aprovados finais (2 fases): **{len(aprovados)}**")
    L.append(f"- **Recomendados** (política ok + testes ok): **{len(recomendados)}**")
    L.append(f"- Funcionam mas excluídos por política: **{len(funcionam_excluidos)}**")
    L.append(f"- Mortos/codec inválido: **{len(unique) - len(aprovados)}**\n")

    L.append("## Exclusões por política\n")
    if exclude_counts:
        L.append("| Motivo | Qtd |")
        L.append("|--------|-----|")
        for r, c in sorted(exclude_counts.items(), key=lambda x: -x[1]):
            L.append(f"| {r} | {c} |")
    L.append("")

    L.append("## Recomendados (JSON: canais-testados.json)\n")
    L.append("| # | Canal | Categoria | Codec | Altura | Fonte | URL |")
    L.append("|---|-------|-----------|-------|--------|-------|-----|")
    for i, ch in enumerate(sorted(recomendados, key=lambda c: (a.map_category(c.group_title), c.nome.lower())), 1):
        L.append(f"| {i} | {ch.nome} | {a.map_category(ch.group_title)} | {ch.codec} | "
                 f"{ch.height} | {getattr(ch, 'fonte', '')} | `{ch.url}` |")
    L.append("")

    L.append("## Funcionam mas foram excluídos por política (M3U: canais-testados-todos.m3u)\n")
    L.append("| Canal | Motivo da exclusão | URL |")
    L.append("|-------|--------------------|-----|")
    for ch in sorted(funcionam_excluidos, key=lambda c: c.nome.lower()):
        L.append(f"| {ch.nome} | {ch.exclude_reason or ''} | `{ch.url}` |")
    L.append("")

    L.append("## Falharam nos testes (amostra)\n")
    falharam = [ch for ch in unique if not ch.passed]
    L.append(f"Total: {len(falharam)} (lista completa em canais-resultados.csv)\n")
    L.append("| Canal | Fonte | Motivo |")
    L.append("|-------|-------|--------|")
    for ch in sorted(falharam, key=lambda c: c.nome.lower())[:300]:
        L.append(f"| {ch.nome} | {getattr(ch, 'fonte', '')} | {ch.error or 'ffprobe erro'} |")
    L.append("")
    L.append("## Arquivos gerados\n")
    L.append(f"- `canais-testados.json` - {len(output_json)} canais (16 originais + {len(recomendados)} recomendados)")
    L.append(f"- `canais-testados-todos.m3u` - {len(aprovados)} canais aprovados (recomendados + excluídos por política)")
    L.append(f"- `canais-resultados.csv` - resultado individual dos {len(unique)} canais únicos")
    L.append("")

    with open(RELATORIO, "w", encoding="utf-8") as f:
        f.write("\n".join(L))
    print(f"Relatório salvo: {RELATORIO}")

    # 9. Validar JSON
    validated = json.load(open(OUT_JSON, encoding="utf-8"))
    print(f"\nJSON válido: {len(validated)} entradas")
    print("=" * 60)
    print(f"RESUMO: {len(unique)} únicos -> {len(aprovados)} aprovados "
          f"({len(recomendados)} recomendados)")
    print("=" * 60)


if __name__ == "__main__":
    main()