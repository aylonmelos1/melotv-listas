#!/usr/bin/env bash
# =====================================================================
# MeloTV - Pipeline automático de listas IPTV
#
# Baixa as listas fonte -> testa canais (ffprobe) -> testa VOD ->
# corrige nomes -> commita e publica no GitHub.
#
# Uso:
#   ./atualizar.sh              # pipeline completo (testes inclusos)
#   ./atualizar.sh --so-listas  # só baixa e commita as listas (rápido)
#
# Configuração (env ou editando abaixo):
#   REMOTE  = remote git (padrão: origin)
#   BRANCH  = branch de push (padrão: branch atual)
# =====================================================================
set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(dirname "$SCRIPT_DIR")"
LOG_DIR="$SCRIPT_DIR/log"
mkdir -p "$LOG_DIR"
LOG="$LOG_DIR/atualizar-$(date +%Y%m%d-%H%M%S).log"

REMOTE="${REMOTE:-origin}"
BRANCH="${BRANCH:-$(git -C "$ROOT" branch --show-current 2>/dev/null || echo master)}"
SO_LISTAS=0
[ "${1:-}" = "--so-listas" ] && SO_LISTAS=1

# Evita execuções sobrepostas (cron + manual)
exec 200>"$LOG_DIR/.lock"
if ! flock -n 200; then
    echo "[$(date '+%F %T')] outra execução em andamento, saindo" | tee -a "$LOG"
    exit 0
fi

export PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
export LANG=C.UTF-8
export PYTHONUNBUFFERED=1

log() { echo "[$(date '+%F %T')] $*" | tee -a "$LOG"; }

baixar() {
    local url="$1" dest="$2"
    mkdir -p "$(dirname "$dest")"
    local tmp="$dest.tmp"
    # baixa em temp; só substitui o cache se der certo (falha não corrompe o arquivo anterior)
    if curl -sL --retry 3 --retry-delay 5 --max-time 240 "$url" -o "$tmp" && [ -s "$tmp" ]; then
        mv "$tmp" "$dest"
        log "OK  $(basename "$dest") ($(du -h "$dest" | cut -f1))"
    else
        rm -f "$tmp"
        log "ERRO ao baixar: $url (mantendo versão anterior de $(basename "$dest"))"
    fi
}

log "=== Pipeline MeloTV iniciado (modo: $([ $SO_LISTAS -eq 1 ] && echo 'só listas' || echo 'completo')) ==="

# ---------- 1. Baixar listas fonte ----------
RAMYS="https://raw.githubusercontent.com/Ramys/Iptv-Brasil-2027/master"
baixar "https://iptv-org.github.io/iptv/countries/br.m3u"            "$ROOT/canais/listas/iptvorg-br.m3u"
baixar "https://iptv-org.github.io/iptv/languages/por.m3u"           "$ROOT/canais/listas/iptvorg-por.m3u"
baixar "https://raw.githubusercontent.com/Free-TV/IPTV/master/playlists/playlist_brazil.m3u8" "$ROOT/canais/listas/freetv-brazil.m3u8"
baixar "https://raw.githubusercontent.com/iptv-com/iptv/main/lists/brazil.m3u" "$ROOT/canais/listas/iptvcom-brazil.m3u"
baixar "$RAMYS/Canais.m3u8"                                          "$ROOT/canais/listas/ramys-canais.m3u8"
baixar "$RAMYS/CanaisBR01.m3u8"                                      "$ROOT/canais/listas/ramys-br01.m3u8"
baixar "$RAMYS/CanaisBR02.m3u8"                                      "$ROOT/canais/listas/ramys-br02.m3u8"
baixar "$RAMYS/CanaisBR03.m3u8"                                      "$ROOT/canais/listas/ramys-br03.m3u8"
baixar "$RAMYS/CanaisBR04.m3u8"                                      "$ROOT/canais/listas/ramys-br04.m3u8"
baixar "$RAMYS/S%C3%B3-Canais.m3u8"                                  "$ROOT/canais/listas/ramys-so-canais.m3u8"
baixar "$RAMYS/S%C3%B3-Canais%20(2).m3u8"                            "$ROOT/canais/listas/ramys-so-canais2.m3u8"
baixar "$RAMYS/Filmes-Series.m3u8"                                   "$ROOT/vod/listas/ramys-filmes-series.m3u8"
baixar "$RAMYS/Filmes-Series-2.m3u8"                                 "$ROOT/vod/listas/ramys-filmes-series2.m3u8"
# fontes extras de canais temáticos/sitcoms (para sitcoms.py)
baixar "https://raw.githubusercontent.com/BERSOC/tv/main/Canales%2024-7.m3u" "$ROOT/canais/listas/bersoc-247.m3u"
baixar "https://iptv-org.github.io/iptv/categories/comedy.m3u"        "$ROOT/canais/listas/iptvorg-comedy.m3u"
baixar "https://raw.githubusercontent.com/arazi001/iptv/main/index10.m3u" "$ROOT/canais/listas/arazi-sitcoms.m3u"
baixar "https://raw.githubusercontent.com/streamline-iptv/iptv-playlists/dist/categories/series.m3u" "$ROOT/canais/listas/streamline-series.m3u"
baixar "https://raw.githubusercontent.com/streamline-iptv/iptv-playlists/dist/categories/comedy.m3u" "$ROOT/canais/listas/streamline-comedy.m3u"

if [ "$SO_LISTAS" -eq 0 ]; then
    # ---------- 2. Testar canais ----------
    log "Testando canais (ffprobe, 2 fases)..."
    if (cd "$ROOT/canais" && python3 testar-tudo.py) >>"$LOG" 2>&1; then
        log "Testes de canais concluídos"
    else
        log "AVISO: testes de canais falharam (seguindo em frente)"
    fi

    # ---------- 3. Testar VOD ----------
    log "Testando VOD (filmes/séries, amostra)..."
    if (cd "$ROOT/vod" && python3 testar-vod.py) >>"$LOG" 2>&1; then
        log "Testes de VOD concluídos"
    else
        log "AVISO: testes de VOD falharam (seguindo em frente)"
    fi

    # ---------- 3b. Testar canais 24h de sitcoms ----------
    log "Testando canais 24h de sitcoms (um por série)..."
    if (cd "$ROOT/canais" && python3 sitcoms.py) >>"$LOG" 2>&1; then
        log "Testes de sitcoms concluídos"
    else
        log "AVISO: testes de sitcoms falharam (seguindo em frente)"
    fi

    # ---------- 4. Corrigir nomes malformados ----------
    log "Corrigindo nomes nos arquivos gerados..."
    if (cd "$ROOT" && python3 fixar-nomes.py) >>"$LOG" 2>&1; then
        log "Correção de nomes concluída"
    else
        log "AVISO: correção de nomes falhou"
    fi
fi

# ---------- 5. Git: add, commit, push ----------
cd "$ROOT"
git add canais/ vod/ automacao/ .gitignore fixar-nomes.py 2>/dev/null
if git diff --cached --quiet; then
    log "Sem mudanças para commitar"
else
    git -c user.name="MeloTV Bot" -c user.email="bot@melotv.local" \
        commit -m "Atualização automática de listas IPTV - $(date +%Y-%m-%d)" >>"$LOG" 2>&1
    log "Commit local feito"

    if git remote | grep -q "^$REMOTE$"; then
        # pull antes do push evita non-fast-forward (repo só do bot, conflito improvável)
        git pull --rebase "$REMOTE" "$BRANCH" >>"$LOG" 2>&1 || log "AVISO: pull --rebase falhou (seguindo para push)"
        if git push "$REMOTE" "$BRANCH" >>"$LOG" 2>&1; then
            log "Push OK: $REMOTE/$BRANCH"
        else
            log "ERRO no push para $REMOTE/$BRANCH (verifique autenticação/remote)"
        fi
    else
        log "Push pulado: remote '$REMOTE' não configurado. Crie o repo no GitHub e rode: git remote add $REMOTE <url>"
    fi
fi

# ---------- 6. Limpeza de logs (mantém os 30 mais recentes) ----------
ls -t "$LOG_DIR"/atualizar-*.log 2>/dev/null | tail -n +31 | xargs -r rm -f

log "=== Pipeline concluído. Log: $LOG ==="