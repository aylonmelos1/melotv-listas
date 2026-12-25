#!/usr/bin/env python3
"""
Pós-processa os arquivos gerados pelos testes, limpando nomes de EXTINF
malformados (atributos que vazaram para o nome) e recalculando siglas.
Rode depois de testar-tudo.py e testar-vod.py.
"""
import csv
import json
import re
from pathlib import Path

BASE = Path("/home/aylons1/tv-philco")


def limpar_nome(nome: str) -> str:
    if '" tvg-' in nome or 'group-title="' in nome:
        partes = nome.split(",")
        cand = partes[-1].strip().strip('"').strip()
        if cand and '" tvg-' not in cand and "group-title=" not in cand:
            return cand
    return nome.strip()


def sigla_de(nome: str) -> str:
    words = re.findall(r"[A-Za-zÀ-ÿ]+", nome)
    s = ""
    for w in words:
        if len(s) >= 3:
            break
        if w.lower() not in ("o", "a", "de", "da", "do", "the", "film", "movie",
                             "serie", "séries", "tv", "canal", "rede"):
            s += w[0].upper()
    if len(s) < 3:
        s = re.sub(r"[^A-Za-z]", "", nome)[:3].upper()
    return s[:3]


def clean_m3u(path: Path):
    txt = path.read_text(encoding="utf-8")
    out_lines = []
    changed = 0
    for line in txt.splitlines():
        if line.startswith("#EXTINF:"):
            m = re.search(r'tvg-name="([^"]*)"', line)
            if m:
                cleaned = limpar_nome(m.group(1))
                if cleaned != m.group(1):
                    line = line.replace(f'tvg-name="{m.group(1)}"',
                                        f'tvg-name="{cleaned}"', 1)
                    changed += 1
            idx = line.rfind(",")
            if idx > 0:
                disp = line[idx + 1:]
                cleaned = limpar_nome(disp)
                if cleaned != disp:
                    line = line[:idx + 1] + cleaned
                    changed += 1
        out_lines.append(line)
    path.write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    return changed


def clean_json(path: Path):
    data = json.loads(path.read_text(encoding="utf-8"))
    changed = 0
    for item in data:
        nome = item.get("nome", "")
        cleaned = limpar_nome(nome)
        if cleaned != nome:
            item["nome"] = cleaned
            item["sigla"] = sigla_de(cleaned)
            changed += 1
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    return changed


def clean_csv(path: Path):
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    changed = 0
    for row in rows[1:]:
        if len(row) >= 1:
            cleaned = limpar_nome(row[0])
            if cleaned != row[0]:
                row[0] = cleaned
                changed += 1
    with open(path, "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(rows)
    return changed


def main():
    alvos = [
        (BASE / "canais/canais-testados.json", clean_json),
        (BASE / "canais/canais-testados-todos.m3u", clean_m3u),
        (BASE / "canais/canais-resultados.csv", clean_csv),
        (BASE / "vod/filmes-series.json", clean_json),
        (BASE / "vod/filmes-series.m3u", clean_m3u),
    ]
    for path, fn in alvos:
        if path.exists():
            n = fn(path)
            print(f"{path.name}: {n} nomes corrigidos")
        else:
            print(f"{path.name}: AINDA NÃO GERADO (pule)")


if __name__ == "__main__":
    main()