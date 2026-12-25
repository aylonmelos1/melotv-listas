#!/usr/bin/env python3
"""
Script para ampliar a lista de canais do MeloTV a partir de listas públicas M3U.
Baixa, filtra, testa com ffprobe e gera JSON + relatório.
"""
import json
import re
import hashlib
import subprocess
import sys
import urllib.request
import urllib.error
from urllib.parse import urlparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field
from typing import Optional
from pathlib import Path

# ===================== CONFIGURAÇÕES =====================
M3U_SOURCES = [
    "https://iptv-org.github.io/iptv/countries/br.m3u",
    "https://iptv-org.github.io/iptv/languages/por.m3u",
]

# Configurações separadas por rodada
MAX_WORKERS_R1 = 12      # Rodada 1: mais concorrência
MAX_WORKERS_R2 = 4       # Rodada 2: menos concorrência (conforme solicitado)
FFPROBE_TIMEOUT_R1 = 15  # segundos por teste (rodada 1)
FFPROBE_TIMEOUT_R2 = 25  # segundos por teste (rodada 2, maior p/ timeout de rede)
RETRY_COUNT = 1          # 1 nova tentativa para quem falhar

FFPROBE_CMD_BASE = [
    "ffprobe", "-v", "error",
    "-select_streams", "v:0",
    "-show_entries", "stream=codec_name,width,height",
    "-of", "json"
]

INPUT_JSON = Path("/home/aylons1/tv-philco/canais/canais.json")
OUTPUT_JSON = Path("/home/aylons1/tv-philco/canais/canais-ampliado.json")
REPORT_MD = Path("/home/aylons1/tv-philco/canais/relatorio-ampliado.md")

# ===================== LISTAS DE BLOQUEIO =====================
# Redes nacionais pagas (bloquear SOMENTE quando host NÃO for domínio oficial)
BLOCKED_NETWORKS = {
    "globo": ["globo", "globonews", "sportv", "multishow", "gnt", "viva", "gloob", "megapix", "premiere", "combate", "canal brasil", "bis", "universo", "off", "sexprive"],
    "band": ["band", "bandnews", "bandsports", "band fm", "arte1", "agro", "sabor & arte"],
    "record": ["record", "record news", "r7"],
    "sbt": ["sbt", "sbt news"],
    "redetv": ["rede tv", "redetv"],
    "cultura": ["tvcultura", "cultura fast", "cultura fm"],  # TV Cultura = pública, mas afiliadas pagas existem
}

# Canais pagos internacionais (bloquear salvo domínio oficial - difícil, então bloquear)
BLOCKED_PAID_INTERNATIONAL = [
    "hbo", "telecine", "espn", "fox", "discovery", "warner", "tnt", "cartoon",
    "nickelodeon", "premiere", "combate", "paramount", "universal", "sony",
    "axn", "fx", "natgeo", "national geographic", "history", "a&e", "lifetime",
    "cinemax", "star", "showtime", "amc", "tcm", "ifc", "sundance", "epix",
    "starz", "cinecanal", "space", "tc", "tc premium", "moviecity", "hbo2",
    "hbo plus", "hbo signature", "hbo family", "hbo mundi", "max", "cinemax",
    "telecine premium", "telecine action", "telecine touch", "telecine pipoca",
    "telecine cult", "telecine fun", "espn2", "espn3", "espn4", "espn extra",
    "fox sports", "fox sports 2", "fox life", "fox premium", "fx", "fxm",
    "discovery channel", "discovery home & health", "discovery kids", "discovery turbo",
    "discovery world", "investigation discovery", "animal planet", "tlc",
    "food network", "hgtv", "travel channel", "truTV", "tbs", "tnt series",
    "warner channel", "warner bros", "cartoon network", "boomerang", "tooncast",
    "nickelodeon", "nick jr", "nicktoons", "mtv", "mtv live", "vh1", "comedy central",
    "paramount network", "paramount+", "sky", "sky cinema", "sky sports",
    "bt sport", "eurosport", "bein sports", "dazn", "fubo", "sling", "hulu",
    "netflix", "amazon prime", "disney+", "apple tv", "peacock", "paramount plus",
    "crunchyroll", "funimation", "hidive", "vrV", "wakanim", "anime onegai"
]

# Domínios oficiais permitidos para exceções das redes nacionais
OFFICIAL_DOMAINS = {
    "record": ["record.com.br", "recordtv.com.br", "r7.com", "r7cdn.com"],
    "sbt": ["sbt.com.br", "dai.google.com"],  # SBT News em dai.google.com já aceito
    "globo": ["globo.com", "globoplay.com", "g1.globo.com", "ge.globo.com"],
    "band": ["band.com.br", "band.uol.com.br", "bandnewstv.com.br"],
    "redetv": ["redetv.com.br", "redetv.uol.com.br"],
    "cultura": ["tvcultura.com.br", "cultura.gov.br", "cultura.uol.com.br", "fpa-gateway.tvcultura.com.br"],
}

# Redirecionadores suspeitos (apenas bloquear para redes nacionais acima)
SUSPICIOUS_HOSTS = [
    "jmp2.uk", "jmp.sh", "bit.ly", "tinyurl.com", "t.co", "goo.gl",
    "cutt.ly", "rebrand.ly", "short.io", "shorte.st", "adf.ly", "bc.vc",
    "ouo.io", "clk.ink", "urlz.fr", "v.gd", "is.gd", "tiny.cc"
]

# Categorias de canais INDEPENDENTES (aceitos mesmo em IP numérico)
INDEPENDENT_CATEGORIES = {
    "religiosos", "religious", "religioso", "religion",
    "regionais", "regional", "local",
    "educativos", "education", "educational", "educativo",
    "publicos", "públicos", "public", "government",
    "legislativos", "legislative", "parliament",
    "comunitarios", "comunitários", "community",
    "universitarios", "universitários", "university", "college",
}

# Mapeamento de group-title para categorias PT-BR (máx ~12)
CATEGORY_MAP = {
    "news": "Notícias", "noticias": "Notícias", "notícias": "Notícias",
    "religious": "Religiosos", "religioso": "Religiosos", "religion": "Religiosos",
    "education": "Educativos", "educational": "Educativos", "educativo": "Educativos",
    "general": "Variedades", "variedades": "Variedades", "entertainment": "Variedades",
    "regional": "Regionais", "regionais": "Regionais", "local": "Regionais",
    "sports": "Esportes", "esportes": "Esportes", "sport": "Esportes",
    "music": "Música", "musica": "Música", "música": "Música",
    "kids": "Infantil", "children": "Infantil", "infantil": "Infantil", "kids": "Infantil",
    "movies": "Filmes", "movie": "Filmes", "filmes": "Filmes", "cinema": "Filmes",
    "legislative": "Legislativos", "legislativo": "Legislativos", "parliament": "Legislativos",
    "public": "Públicos", "publico": "Públicos", "público": "Públicos", "government": "Públicos",
    "documentary": "Variedades", "documentario": "Variedades", "documentário": "Variedades",
    "lifestyle": "Variedades", "estilo de vida": "Variedades",
    "shopping": "Variedades", "compras": "Variedades",
    "weather": "Variedades", "tempo": "Variedades",
    "business": "Variedades", "negocios": "Variedades", "negócios": "Variedades",
    "science": "Educativos", "ciencia": "Educativos", "ciência": "Educativos",
    "culture": "Educativos", "cultura": "Educativos",
    "health": "Variedades", "saude": "Variedades", "saúde": "Variedades",
    "travel": "Variedades", "viagem": "Variedades", "turismo": "Variedades",
    "auto": "Variedades", "automovel": "Variedades", "automóvel": "Variedades",
    "gaming": "Variedades", "jogos": "Variedades",
    "anime": "Infantil", "animacao": "Infantil", "animação": "Infantil",
    "classic": "Variedades", "classicos": "Variedades", "clássicos": "Variedades",
    "comedy": "Variedades", "comedia": "Variedades", "comédia": "Variedades",
    "drama": "Variedades", "drama": "Variedades",
    "reality": "Variedades", "reality show": "Variedades",
    "talk": "Variedades", "talk show": "Variedades",
    "game show": "Variedades", "gameshow": "Variedades",
    "variety": "Variedades",
    "other": "Outros", "outros": "Outros", "misc": "Outros", "undefined": "Outros",
}

VALID_CATEGORIES = [
    "Notícias", "Religiosos", "Educativos", "Variedades", "Regionais",
    "Esportes", "Música", "Infantil", "Filmes", "Legislativos", "Públicos", "Outros"
]

# ===================== DATACLASSES =====================
@dataclass
class Channel:
    nome: str
    tvg_id: str
    tvg_logo: str
    group_title: str
    url: str
    ua: Optional[str] = None
    referer: Optional[str] = None
    # resultados do teste
    height: Optional[int] = None
    codec: Optional[str] = None
    passed: bool = False
    exclude_reason: Optional[str] = None

# ===================== FUNÇÕES AUXILIARES =====================
def download_m3u(url: str) -> str:
    """Baixa conteúdo M3U."""
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="ignore")

def parse_m3u(content: str) -> list[Channel]:
    """Parseia M3U e retorna lista de Channel."""
    channels = []
    lines = content.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("#EXTINF:"):
            # Parsear atributos
            extinf = line[8:]  # remove #EXTINF:
            # Formato: duration attrs, name
            parts = extinf.split(",", 1)
            attrs_str = parts[0].strip()
            nome = parts[1].strip() if len(parts) > 1 else ""
            
            # Extrair atributos
            tvg_id = extract_attr(attrs_str, "tvg-id")
            tvg_logo = extract_attr(attrs_str, "tvg-logo")
            group_title = extract_attr(attrs_str, "group-title")
            
            # Próxima linha = URL
            i += 1
            while i < len(lines) and lines[i].strip() == "":
                i += 1
            if i < len(lines):
                url = lines[i].strip()
                
                # Verificar linhas #EXTVLCOPT antes/Depois
                ua = None
                referer = None
                # Olhar linhas anteriores para EXTVLCOPT
                j = i - 1
                while j >= 0 and lines[j].startswith("#EXTVLCOPT:"):
                    opt = lines[j][11:].strip()
                    if opt.startswith("http-user-agent="):
                        ua = opt[16:].strip('"')
                    elif opt.startswith("http-referrer="):
                        referer = opt[14:].strip('"')
                    j -= 1
                
                if url and not url.startswith("#"):
                    channels.append(Channel(
                        nome=nome,
                        tvg_id=tvg_id,
                        tvg_logo=tvg_logo,
                        group_title=group_title,
                        url=url,
                        ua=ua,
                        referer=referer
                    ))
        i += 1
    return channels

def extract_attr(attrs_str: str, attr: str) -> str:
    """Extrai valor de atributo do EXTINF."""
    pattern = rf'{attr}="([^"]*)"'
    match = re.search(pattern, attrs_str)
    return match.group(1) if match else ""

def get_host(url: str) -> str:
    """Extrai host da URL."""
    try:
        return urlparse(url).netloc.lower()
    except:
        return ""

def is_ip_host(host: str) -> bool:
    """Verifica se host é IP numérico."""
    # IPv4
    if re.match(r'^\d{1,3}(\.\d{1,3}){3}$', host):
        return True
    # IPv6 entre colchetes
    if host.startswith("[") and host.endswith("]"):
        return True
    return False

def normalize_name(name: str) -> str:
    """Normaliza nome para comparação."""
    return re.sub(r'[^a-z0-9]', '', name.lower())

def get_channel_category(channel: Channel) -> str:
    """Retorna categoria normalizada do canal."""
    return map_category(channel.group_title).lower()

def is_independent_channel(channel: Channel) -> bool:
    """Verifica se é canal independente (religioso, regional, comunitário, universitário, público, legislativo, educativo)."""
    cat = get_channel_category(channel)
    return cat in INDEPENDENT_CATEGORIES

def check_blocked_networks(channel: Channel) -> Optional[str]:
    """
    Verifica se canal pertence a rede bloqueada.
    NOVA REGRA: Só bloqueia redes nacionais pagas QUANDO host NÃO for domínio oficial.
    Canais independentes em IP numérico são ACEITOS.
    """
    nome_norm = normalize_name(channel.nome)
    host = get_host(channel.url)
    cat = get_channel_category(channel)
    is_independent = is_independent_channel(channel)
    
    for network, keywords in BLOCKED_NETWORKS.items():
        for kw in keywords:
            kw_norm = normalize_name(kw)
            if kw_norm in nome_norm:
                # Verificar exceção de domínio oficial
                official = OFFICIAL_DOMAINS.get(network, [])
                is_official = any(dom in host for dom in official)
                
                # Exceções especiais já conhecidas
                if network == "record" and "record news" in nome_norm and is_official:
                    continue
                if network == "sbt" and "sbt news" in nome_norm and "dai.google.com" in host:
                    continue
                
                # NOVA REGRA: Canais independentes NÃO são bloqueados mesmo que tenham nome similar
                if is_independent:
                    continue
                
                if not is_official:
                    return f"Rede bloqueada ({network}): '{kw}' no nome, host não oficial ({host})"
    return None

def check_paid_international(channel: Channel) -> Optional[str]:
    """
    Verifica se é canal pago internacional sem domínio oficial.
    NOVA REGRA: Canais independentes não entram aqui.
    """
    nome_norm = normalize_name(channel.nome)
    host = get_host(channel.url)
    
    # Canais independentes não são bloqueados como "pago internacional"
    if is_independent_channel(channel):
        return None
    
    for kw in BLOCKED_PAID_INTERNATIONAL:
        kw_norm = normalize_name(kw)
        if kw_norm in nome_norm:
            return f"Canal pago internacional bloqueado: '{kw}' no nome ({host})"
    return None

def check_suspicious_host(channel: Channel) -> Optional[str]:
    """
    Verifica host suspeito (IP numérico ou redirecionador).
    NOVA REGRA: 
    - IP numérico: SÓ bloqueia para redes nacionais (Globo/Band/Record/SBT/RedeTV/Cultura) e canais pagos internacionais
    - Canais independentes (religiosos, regionais, comunitários, universitários) em IP numérico são ACEITOS
    - Redirecionadores suspeitos: mesma regra
    """
    host = get_host(channel.url)
    cat = get_channel_category(channel)
    is_independent = is_independent_channel(channel)
    nome_norm = normalize_name(channel.nome)
    
    # Verificar se é rede nacional bloqueada ou canal pago internacional
    is_blocked_network = False
    for network, keywords in BLOCKED_NETWORKS.items():
        for kw in keywords:
            if normalize_name(kw) in nome_norm:
                is_blocked_network = True
                break
        if is_blocked_network:
            break
    
    is_paid_international = False
    for kw in BLOCKED_PAID_INTERNATIONAL:
        if normalize_name(kw) in nome_norm:
            is_paid_international = True
            break
    
    # Se NÃO é rede bloqueada NEM pago internacional, ACEITA IP numérico e redirecionadores
    if not is_blocked_network and not is_paid_international:
        return None
    
    # Só chega aqui se for rede nacional bloqueada OU canal pago internacional
    if is_ip_host(host):
        return f"Host é IP numérico (rede bloqueada/pago): {host}"
    
    for sus in SUSPICIOUS_HOSTS:
        if sus in host:
            return f"Host é redirecionador suspeito (rede bloqueada/pago): {host} (contém {sus})"
    
    return None

def filter_channels(channels: list[Channel]) -> tuple[list[Channel], list[tuple[Channel, str]], dict]:
    """Filtra canais, retorna (aprovados, excluídos_com_motivo, contagem_por_motivo)."""
    approved = []
    excluded = []
    exclude_counts = {}
    
    for ch in channels:
        reason = check_blocked_networks(ch)
        if not reason:
            reason = check_paid_international(ch)
        if not reason:
            reason = check_suspicious_host(ch)
        
        if reason:
            ch.exclude_reason = reason
            excluded.append((ch, reason))
            # Contar por motivo (primeira parte antes dos dois pontos)
            main_reason = reason.split(":")[0] if ":" in reason else reason
            exclude_counts[main_reason] = exclude_counts.get(main_reason, 0) + 1
        else:
            approved.append(ch)
    
    return approved, excluded, exclude_counts

def deduplicate_channels(channels: list[Channel]) -> list[Channel]:
    """Remove duplicatas por URL e por tvg-id."""
    seen_urls = set()
    seen_tvg_ids = set()
    unique = []
    
    for ch in channels:
        url_key = ch.url.strip().lower()
        tvg_key = ch.tvg_id.strip().lower() if ch.tvg_id else ""
        
        if url_key in seen_urls:
            continue
        if tvg_key and tvg_key in seen_tvg_ids:
            continue
        
        seen_urls.add(url_key)
        if tvg_key:
            seen_tvg_ids.add(tvg_key)
        unique.append(ch)
    
    return unique

def test_channel_ffprobe(ch: Channel, rw_timeout_us: int, timeout_sec: int) -> Channel:
    """Testa canal com ffprobe uma vez."""
    cmd = FFPROBE_CMD_BASE.copy()
    cmd.extend(["-rw_timeout", str(rw_timeout_us)])
    
    # Adicionar headers se existirem
    if ch.ua:
        cmd.extend(["-user_agent", ch.ua])
    if ch.referer:
        cmd.extend(["-headers", f"Referer: {ch.referer}\r\n"])
    
    cmd.append(ch.url)
    
    try:
        result = subprocess.run(cmd, capture_output=True, timeout=timeout_sec, text=True)
        if result.returncode == 0:
            data = json.loads(result.stdout)
            streams = data.get("streams", [])
            if streams:
                stream = streams[0]
                ch.codec = stream.get("codec_name")
                ch.height = stream.get("height")
                # Verificar critérios: h264 e altura <= 1080
                if ch.codec == "h264" and ch.height and ch.height <= 1080:
                    ch.passed = True
                else:
                    ch.passed = False
            else:
                ch.passed = False
        else:
            ch.passed = False
    except subprocess.TimeoutExpired:
        ch.passed = False
    except Exception:
        ch.passed = False
    
    return ch

def test_channel_with_retry(ch: Channel, rw_timeout_us: int, timeout_sec: int, retries: int) -> Channel:
    """Testa canal com retry."""
    for attempt in range(retries + 1):
        ch = test_channel_ffprobe(ch, rw_timeout_us, timeout_sec)
        if ch.passed:
            return ch
    return ch

def test_channels_parallel(channels: list[Channel], max_workers: int, rw_timeout_us: int, timeout_sec: int, retries: int) -> list[Channel]:
    """Testa canais em paralelo com configurações específicas."""
    results = []
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {
            executor.submit(test_channel_with_retry, ch, rw_timeout_us, timeout_sec, retries): ch 
            for ch in channels
        }
        for future in as_completed(futures):
            results.append(future.result())
    return results

def two_round_test(channels: list[Channel]) -> list[Channel]:
    """Executa 2 rodadas de teste, segunda só nos aprovados da primeira."""
    print(f"  Rodada 1: testando {len(channels)} canais (workers={MAX_WORKERS_R1}, rw_timeout=12s, timeout={FFPROBE_TIMEOUT_R1}s)...")
    round1 = test_channels_parallel(
        channels, 
        max_workers=MAX_WORKERS_R1, 
        rw_timeout_us=12000000, 
        timeout_sec=FFPROBE_TIMEOUT_R1,
        retries=0  # rodada 1 sem retry
    )
    passed1 = [ch for ch in round1 if ch.passed]
    print(f"  Rodada 1: {len(passed1)} passaram, {len(round1) - len(passed1)} falharam")
    
    print(f"  Rodada 2: testando {len(passed1)} canais (workers={MAX_WORKERS_R2}, rw_timeout=20s, timeout={FFPROBE_TIMEOUT_R2}s, retry={RETRY_COUNT})...")
    round2 = test_channels_parallel(
        passed1, 
        max_workers=MAX_WORKERS_R2, 
        rw_timeout_us=20000000, 
        timeout_sec=FFPROBE_TIMEOUT_R2,
        retries=RETRY_COUNT
    )
    passed2 = [ch for ch in round2 if ch.passed]
    print(f"  Rodada 2: {len(passed2)} passaram, {len(round2) - len(passed2)} falharam")
    
    return passed2

def map_category(group_title: str) -> str:
    """Mapeia group-title para categoria PT-BR."""
    if not group_title:
        return "Outros"
    
    gt_lower = group_title.lower().strip()
    
    # Tentar match exato
    if gt_lower in CATEGORY_MAP:
        return CATEGORY_MAP[gt_lower]
    
    # Tentar match parcial (palavras-chave)
    for key, cat in CATEGORY_MAP.items():
        if key in gt_lower:
            return cat
    
    return "Outros"

def generate_sigla(nome: str) -> str:
    """Gera sigla de 3 letras do nome."""
    # Pegar primeiras letras de palavras significativas
    words = re.findall(r'[A-Za-zÀ-ÿ]+', nome)
    sigla = ""
    for w in words:
        if len(sigla) >= 3:
            break
        if w.lower() not in ["tv", "hd", "sd", "4k", "uhd", "full", "canal", "rede", "network", "channel", "brasil", "brazil"]:
            sigla += w[0].upper()
    
    # Se ainda curto, pegar do nome completo
    if len(sigla) < 3:
        clean = re.sub(r'[^A-Za-z]', '', nome)
        sigla = clean[:3].upper()
    
    return sigla[:3]

def generate_color(nome: str) -> str:
    """Gera cor hex escura baseada no hash do nome."""
    h = hashlib.md5(nome.encode()).hexdigest()
    # Usar primeiros 6 chars mas escurecer
    r = int(h[0:2], 16)
    g = int(h[2:4], 16)
    b = int(h[4:6], 16)
    # Escurecer (multiplicar por ~0.5)
    r = max(0, min(180, r // 2))
    g = max(0, min(180, g // 2))
    b = max(0, min(180, b // 2))
    return f"#{r:02x}{g:02x}{b:02x}"

def determine_quality(height: Optional[int]) -> str:
    """Determina qualidade baseada na altura."""
    if height and height >= 720:
        return "HD"
    return "SD"

def load_existing_channels() -> list[dict]:
    """Carrega canais.json existente."""
    with open(INPUT_JSON, "r", encoding="utf-8") as f:
        return json.load(f)

def build_output_json(existing: list[dict], new_channels: list[Channel]) -> list[dict]:
    """Constrói JSON final mantendo 16 originais no topo."""
    output = []
    
    # 1. Canais originais (1..16) mantidos iguais
    for ch in existing:
        output.append(ch.copy())
    
    # 2. Novos canais ordenados por categoria e nome
    cat_order = {cat: i for i, cat in enumerate(VALID_CATEGORIES)}
    new_sorted = sorted(new_channels, key=lambda c: (cat_order.get(map_category(c.group_title), 99), c.nome.lower()))
    
    # Adicionar novos com numeração continuada
    next_num = 17
    for ch in new_sorted:
        cat = map_category(ch.group_title)
        qual = determine_quality(ch.height)
        sigla = generate_sigla(ch.nome)
        cor = generate_color(ch.nome)
        
        entry = {
            "num": next_num,
            "nome": ch.nome,
            "sigla": sigla,
            "cor": cor,
            "cat": cat,
            "qual": qual,
            "url": ch.url
        }
        if ch.ua:
            entry["ua"] = ch.ua
        if ch.referer:
            entry["referer"] = ch.referer
        
        output.append(entry)
        next_num += 1
    
    return output

def generate_report_md(stats: dict, excluded: list, approved: list[Channel], exclude_counts: dict) -> str:
    """Gera relatório markdown."""
    lines = []
    lines.append("# Relatório de Ampliação de Canais - MeloTV\n")
    lines.append(f"**Data:** {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    lines.append("## Estatísticas Gerais\n")
    lines.append(f"- **Lidos das fontes M3U:** {stats['total_read']}")
    lines.append(f"- **Após deduplicação (URL + tvg-id):** {stats['after_dedup']}")
    lines.append(f"- **Excluídos por pirataria/suspeitos:** {stats['excluded_piracy']}")
    lines.append(f"- **Testados com ffprobe (rodada 1):** {stats['tested_round1']}")
    lines.append(f"- **Aprovados rodada 1:** {stats['passed_round1']}")
    lines.append(f"- **Testados rodada 2:** {stats['tested_round2']}")
    lines.append(f"- **Aprovados finais (2 rodadas):** {stats['final_approved']}")
    lines.append(f"- **Mortos/Erro ffprobe:** {stats['dead']}")
    lines.append(f"- **Codec inválido (não h264 ou >1080p):** {stats['bad_codec']}\n")
    
    lines.append("## Exclusão por Motivo\n")
    if exclude_counts:
        lines.append("| Motivo | Quantidade |")
        lines.append("|--------|------------|")
        for reason, count in sorted(exclude_counts.items(), key=lambda x: -x[1]):
            lines.append(f"| {reason} | {count} |")
    else:
        lines.append("*Nenhum canal excluído.*")
    lines.append("")
    
    lines.append("## Canais Excluídos (Detalhado)\n")
    if excluded:
        lines.append("| # | Canal | Motivo | URL |")
        lines.append("|---|-------|--------|-----|")
        for i, (ch, reason) in enumerate(excluded, 1):
            url_short = ch.url[:80] + "..." if len(ch.url) > 80 else ch.url
            lines.append(f"| {i} | {ch.nome} | {reason} | `{url_short}` |")
    else:
        lines.append("*Nenhum canal excluído.*")
    lines.append("")
    
    lines.append("## Canais Aprovados (Finais)\n")
    if approved:
        lines.append("| # | Nome | Categoria | Qualidade | Codec | Altura | URL |")
        lines.append("|---|------|-----------|-----------|-------|--------|-----|")
        for i, ch in enumerate(approved, 1):
            url_short = ch.url[:70] + "..." if len(ch.url) > 70 else ch.url
            lines.append(f"| {i} | {ch.nome} | {map_category(ch.group_title)} | {determine_quality(ch.height)} | {ch.codec or '?'} | {ch.height or '?'} | `{url_short}` |")
    else:
        lines.append("*Nenhum canal aprovado.*")
    
    return "\n".join(lines)

# ===================== MAIN =====================
def main():
    print("=" * 60)
    print("AMPLIAÇÃO DE CANAIS MELOTV")
    print("=" * 60)
    
    stats = {
        "total_read": 0,
        "after_dedup": 0,
        "excluded_piracy": 0,
        "tested_round1": 0,
        "passed_round1": 0,
        "tested_round2": 0,
        "final_approved": 0,
        "dead": 0,
        "bad_codec": 0,
    }
    
    # 1. Baixar e parsear M3Us
    all_channels = []
    for src in M3U_SOURCES:
        print(f"\nBaixando: {src}")
        try:
            content = download_m3u(src)
            channels = parse_m3u(content)
            print(f"  Encontrados: {len(channels)} canais")
            all_channels.extend(channels)
        except Exception as e:
            print(f"  ERRO ao baixar {src}: {e}")
    
    stats["total_read"] = len(all_channels)
    print(f"\nTotal lido: {stats['total_read']}")
    
    # 2. Deduplicação
    unique_channels = deduplicate_channels(all_channels)
    stats["after_dedup"] = len(unique_channels)
    print(f"Após deduplicação: {stats['after_dedup']}")
    
    # 3. Filtro de pirataria/suspeitos (novas regras)
    print("\nFiltrando pirataria e hosts suspeitos (novas regras)...")
    approved_filtered, excluded, exclude_counts = filter_channels(unique_channels)
    stats["excluded_piracy"] = len(excluded)
    print(f"  Aprovados no filtro: {len(approved_filtered)}")
    print(f"  Excluídos: {len(excluded)}")
    print("  Por motivo:")
    for reason, count in sorted(exclude_counts.items(), key=lambda x: -x[1]):
        print(f"    {reason}: {count}")
    
    # 4. Teste ffprobe (2 rodadas com novas configurações)
    print("\nIniciando testes ffprobe...")
    stats["tested_round1"] = len(approved_filtered)
    round1_results = test_channels_parallel(
        approved_filtered,
        max_workers=MAX_WORKERS_R1,
        rw_timeout_us=12000000,
        timeout_sec=FFPROBE_TIMEOUT_R1,
        retries=0
    )
    passed_round1 = [ch for ch in round1_results if ch.passed]
    stats["passed_round1"] = len(passed_round1)
    print(f"  Rodada 1: {len(passed_round1)} passaram, {len(round1_results) - len(passed_round1)} falharam")
    
    stats["tested_round2"] = len(passed_round1)
    round2_results = test_channels_parallel(
        passed_round1,
        max_workers=MAX_WORKERS_R2,
        rw_timeout_us=20000000,
        timeout_sec=FFPROBE_TIMEOUT_R2,
        retries=RETRY_COUNT
    )
    final_approved = [ch for ch in round2_results if ch.passed]
    stats["final_approved"] = len(final_approved)
    print(f"  Rodada 2: {len(final_approved)} passaram, {len(round2_results) - len(final_approved)} falharam")
    
    # Contar mortos e codec inválido (baseado na rodada 1)
    for ch in round1_results:
        if not ch.passed:
            if ch.codec and ch.codec != "h264":
                stats["bad_codec"] += 1
            elif ch.height and ch.height > 1080:
                stats["bad_codec"] += 1
            else:
                stats["dead"] += 1
    
    # 5. Carregar canais existentes
    existing = load_existing_channels()
    print(f"\nCanais originais carregados: {len(existing)}")
    
    # 6. Gerar JSON final
    output_json = build_output_json(existing, final_approved)
    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(output_json, f, ensure_ascii=False, indent=2)
    print(f"JSON salvo em: {OUTPUT_JSON} ({len(output_json)} canais total)")
    
    # 7. Gerar relatório
    report = generate_report_md(stats, excluded, final_approved, exclude_counts)
    with open(REPORT_MD, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"Relatório salvo em: {REPORT_MD}")
    
    # 8. Validar JSON
    print("\nValidando JSON...")
    with open(OUTPUT_JSON, "r", encoding="utf-8") as f:
        validated = json.load(f)
    print(f"  JSON válido: {len(validated)} entradas")
    print(f"  Primeiros 16 mantidos: {all(v['num'] == i+1 for i, v in enumerate(validated[:16]))}")
    
    # Resumo final
    print("\n" + "=" * 60)
    print("RESUMO FINAL")
    print("=" * 60)
    print(f"Lidos:           {stats['total_read']}")
    print(f"Deduplicados:    {stats['after_dedup']}")
    print(f"Excluídos:       {stats['excluded_piracy']}")
    print("  Por motivo:")
    for reason, count in sorted(exclude_counts.items(), key=lambda x: -x[1]):
        print(f"    {reason}: {count}")
    print(f"Testados R1:     {stats['tested_round1']}")
    print(f"Aprovados R1:    {stats['passed_round1']}")
    print(f"Testados R2:     {stats['tested_round2']}")
    print(f"Aprovados Finais:{stats['final_approved']}")
    print(f"Mortos:          {stats['dead']}")
    print(f"Codec inválido:  {stats['bad_codec']}")
    print(f"Total no JSON:   {len(output_json)} (16 originais + {len(final_approved)} novos)")
    print("=" * 60)
    
    # Imprimir categorias finais
    print("\nCategorias no JSON final:")
    cat_counts = {}
    for ch in validated:
        cat_counts[ch['cat']] = cat_counts.get(ch['cat'], 0) + 1
    for cat in VALID_CATEGORIES:
        if cat in cat_counts:
            print(f"  {cat}: {cat_counts[cat]}")

if __name__ == "__main__":
    main()