# Automação das Listas IPTV - MeloTV

Pipeline que mantém um repositório GitHub de listas IPTV sempre atualizado:
**baixa as listas fonte → testa os canais com ffprobe → testa filmes/séries → corrige nomes → commita e publica.**

## O que roda

| Passo | Script | O que faz |
|-------|--------|-----------|
| 1. Download | `atualizar.sh` | Baixa 13 listas M3U (iptv-org BR/PT, Free-TV BR, iptv-com BR, Ramys canais ×7, Ramys VOD ×2) para `canais/listas/` e `vod/listas/` |
| 2. Teste canais | `canais/testar-tudo.py` | Testa só canais ao vivo: ignora filmes/séries (VOD), deduplica, filtra por política (redes pagas/hosts suspeitos), testa com ffprobe em 2 fases (H.264 ≤ 1080p). Gera `canais-testados.json`, `canais-testados-todos.m3u`, `canais-resultados.csv`, `relatorio-testes-*.md` |
| 3. Teste VOD | `vod/testar-vod.py` | Deduplica filmes/séries (~32 mil títulos), testa amostra estratificada. Gera `filmes-series.m3u`, `filmes-series.json`, `relatorio-vod.md` |
| 4. Correção | `fixar-nomes.py` | Limpa nomes malformados dos EXTINFs fonte nos arquivos gerados |
| 5. Publicação | `atualizar.sh` | `git add` + `commit` + `push` para o remote configurado |

## Requisitos no servidor

- `python3` (3.10+), `ffprobe` (FFmpeg), `git`, `curl`, `flock`
- Testado em: Ubuntu, Python 3.14, ffprobe 8.0

## Uso manual

```bash
cd /caminho/do/projeto
./automacao/atualizar.sh              # pipeline completo (~30-90 min)
./automacao/atualizar.sh --so-listas  # só baixa e commita as listas (~2 min)
```

Logs em `automacao/log/atualizar-AAAA-MM-DD-HHMMSS.log` (mantém os 30 mais recentes).
Proteção contra execuções sobrepostas via `flock`.

## Configurar o GitHub

1. Crie o repositório no GitHub (ex.: `melotv-listas`), **sem** README para não conflitar.
2. Aponte o remote (SSH recomendado no servidor):
   ```bash
   cd /caminho/do/projeto
   git remote add origin git@github.com:SEU-USUARIO/melotv-listas.git
   ```
3. Autenticação (escolha uma):
   - **SSH**: chave sem passphrase no usuário que roda o cron (ou `ssh-agent` persistente).
   - **HTTPS + PAT**: token com escopo `repo`, guardado via credential store:
     ```bash
     git config --global credential.helper store
     # no primeiro push, use o token como senha; fica salvo em ~/.git-credentials
     ```
4. Branch de push: padrão = branch atual do repo. Para mudar: `BRANCH=main ./automacao/atualizar.sh` ou edite o script.

## Agendamento (cron)

Edite `crontab -e` no servidor:

```cron
# Completo (testa tudo) - toda segunda às 04h
0 4 * * 1 /caminho/do/projeto/automacao/atualizar.sh >> /caminho/do/projeto/automacao/log/cron.log 2>&1

# Ou só as listas (rápido) - todo dia às 04h
0 4 * * * /caminho/do/projeto/automacao/atualizar.sh --so-listas >> /caminho/do/projeto/automacao/log/cron.log 2>&1
```

### Alternativa: systemd timer

`/etc/systemd/system/melotv-listas.service`:
```ini
[Unit]
Description=MeloTV atualização de listas IPTV

[Service]
Type=oneshot
ExecStart=/caminho/do/projeto/automacao/atualizar.sh
```

`/etc/systemd/system/melotv-listas.timer`:
```ini
[Unit]
Description=Timer semanal MeloTV listas IPTV

[Timer]
OnCalendar=Mon *-*-* 04:00:00
Persistent=true

[Install]
WantedBy=timers.target
```

Ative: `sudo systemctl enable --now melotv-listas.timer`

## Fontes das listas

| Fonte | Lista | Licença/obs |
|-------|-------|-------------|
| [iptv-org](https://github.com/iptv-org/iptv) | BR + PT (português) | CC0; só streams publicamente disponíveis |
| [Free-TV/IPTV](https://github.com/free-tv/iptv) | playlist_brazil | Só canais cedidos grátis pelas emissoras |
| [iptv-com](https://github.com/iptv-com/iptv) | brazil.m3u | Unlicense; curadoria PT-BR |
| [Ramys/Iptv-Brasil-2027](https://github.com/Ramys/Iptv-Brasil-2027) | Canais ×7 + Filmes/Séries ×2 | Links obtidos da internet pela comunidade; 1.5k stars |

## Saídas publicadas no repo

```
canais/
  canais-testados.json        # formato do app MeloTV (16 originais + recomendados)
  canais-testados-todos.m3u   # todos os aprovados (recomendados + excluídos por política)
  canais-resultados.csv       # resultado individual de cada canal testado
  relatorio-testes-*.md       # relatório da rodada
  listas/*.m3u                # fontes baixadas (cache versionado p/ rastreabilidade)
vod/
  filmes-series.m3u           # ~32 mil títulos deduplicados
  filmes-series.json          # formato do app MeloTV
  relatorio-vod.md            # amostra testada + fontes legais (Pluto TV, Plex, Archive.org...)
  listas/*.m3u                # fontes VOD
```