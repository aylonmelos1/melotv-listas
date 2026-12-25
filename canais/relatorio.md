# Canais MeloTV - relatório (11/12/2026)

Testes: ffprobe do notebook, 2 passadas (p1 e p2, ~5 min de intervalo, mais uma conferência extra nas variantes). Fonte: iptv-org (br.m3u / por.m3u / streams/br.m3u). TLS: raiz inferida da cadeia enviada pelo servidor (openssl s_client).

## Aceitos (16)
| # | Canal | URL | Codec | Resolução | Raiz TLS | p1 | p2 |
|---|---|---|---|---|---|---|---|
| 1 | TV Brasil (EBC) | https://tvbrasil-stream.ebc.com.br/index.m3u8 | h264+aac | master 324p-720p (ABR; áudio em grupo separado, por isso master) | ISRG Root X1 (via Root YR) | ok | ok |
| 2 | Canal Gov (EBC) | https://canalgov-stream.ebc.com.br/index.m3u8 | h264+aac | master 360p-720p | ISRG Root X1 | ok | ok |
| 3 | TV Cultura | https://player-tvcultura.stream.uol.com.br/live/tvcultura.m3u8 | h264+aac | 960x540 | DigiCert Global Root CA | ok | ok |
| 4 | Rede Minas | http://8hzcavccys.zoeweb.tv/redeminas/ngrp:redeminas_all/chunklist_b1731072.m3u8 | h264+aac | 854x480 (variante) | sem TLS (http); https usa USERTrust RSA | ok (master) | ok |
| 5 | TVE RS | http://streaming.procergs.com.br:1935/tve/stve/playlist.m3u8 | h264+aac | 1920x1080 (~7,6 Mbps, só existe essa) | sem TLS (https usa DigiCert Global Root G2) | ok | ok |
| 6 | TV Cultura do Pará (Funtelpa) | http://www.portalcultura.com.br/playerhtml/funtelpa/tv_funtelpa/playlist.m3u8 | h264+aac | 1280x720 | sem TLS | ok | ok |
| 7 | Canal Educação (EBC) | https://canaleducacao-stream.ebc.com.br/index.m3u8 | h264+aac | master 360p-720p | ISRG Root X1 | ok | ok |
| 8 | Unisul TV | http://sitetv.brasilstream.com.br/hls/sitetv/index.m3u8 | h264+aac | 1280x720 | sem TLS (https: USERTrust RSA) | ok | ok |
| 9 | TV UFOP | https://app.tvufop.com.br/hls/tvufop.m3u8 | h264+aac | 1920x1080 (avisos "non-existing SPS" ao entrar no meio do GOP, abre normal) | ISRG Root X1 (via X2) | ok | ok |
| 10 | SBT News | https://dai.google.com/linear/hls/event/1XSOdtQ0SH2G8OEmEfGgjQ/master.m3u8 | h264+aac | master 180p-720p | GTS Root R4 (cruzada por GlobalSign Root CA) - atenção; http só redireciona p/ https | ok | ok |
| 11 | TV Câmara | https://stream3.camara.gov.br/tv1/manifest.m3u8 | h264+aac | 1920x1080 (única variante, ~2,2 Mbps) | ISRG Root X1 (via Root YR) | ok | ok |
| 12 | Amazon Sat | http://amazonsat.brasilstream.com.br/hls/amazonsat/index.m3u8 | h264+aac | 1920x1080 (única) | sem TLS (https: USERTrust RSA) | ok | ok |
| 13 | TV Paraná Turismo | http://200.189.113.201/hls/tve.m3u8 | h264+aac | 1280x720 (marcado "não 24h" no iptv-org) | sem TLS | ok | ok |
| 14 | Cultura Fast | https://fpa-gateway.tvcultura.com.br:8181/memfs/606caef0-a290-413d-9f1f-8fcdb3a73831.m3u8 | h264+aac | 1280x720 | ISRG Root X2 cruzada por X1 - atenção; http não funciona (400) | ok | ok |
| 15 | MyTime Movie Network | https://appletree-mytime-samsungbrazil.amagi.tv/playlist480p.m3u8 | h264+aac | 848x480 (variante) | Amazon Root CA 1 (cruzada Starfield G2) | ok (master) | ok |
| 16 | FIFA+ (PT) | https://e3be9ac5.wurl.com/master/f36d25e7e52f1ba8d7e56eb859c636563214f541/TEctYnJfRklGQVBsdXNQb3J0dWd1ZXNlX0hMUw/playlist.m3u8 | h264+aac | master 216p-720p | Amazon Root CA 1 (cruzada Starfield G2) | ok | ok |

Observação: 3 passadas só foram feitas em Rede Minas e MyTime (variante). As URLs https "Root YR" são Let's Encrypt novo cruzado pela ISRG Root X1; a TV só valida se aceitar a cadeia cruzada e TLS 1.2 (Android 4.4 pode não ter TLS 1.2 habilitado em todos os players) - testar na TV.

## Rejeitados
- IPs/hosts de retransmissão de terceiros (170.83.x, 45.177.114.115, 186.219.52.187, 79.127.238.228, 46.151.196.223 etc.): pirata/não oficial (TV Brasil, TV Senado, TV Justiça, Futura, Globo, Band, canais pagos...). Descartados por regra; 45.177.114.115 também deu timeout.
- jmp2.uk (Pluto TV via redirecionador de terceiro): não é domínio oficial.
- Canal Libras (canallibras-stream.ebc.com.br): HTTP 400 em todas as tentativas.
- Assembleia CE e Fiocruz (zoeweb.tv): HTTP 5xx.
- TV Assembleia PI: 403. Canal Saúde: 403.
- TV Câmara 2: 404. TV Câmara Salvador, Alpha: timeout.
- Canal UOL: master com 1080p e áudio em grupo separado, e timeout intermitente; não incluído.
- CNN Brasil (cloudfront): timeout nas 2 passadas. Trace Brazuca: erro de URL redirecionada no ffprobe. COM Brasil / Times Brasil / TV BRICS (1080p, domínio russo) / Angel TV (raiz DigiCert Global Root G3, nova demais): descartados por origem ou TLS.
- Funcionam mas origem/legalidade não confirmada: Rede Brasil (nuvemplay), TV A Crítica, Rede TV Mais, Canal Sete, TCM 10, TVE Bahia (mesmo stream da TVE RS) - deixados de fora.
- UniTV UFRGS: formato .ogg, sem H.264.

## Não conseguido
- Streams oficiais de TV Senado, TV Justiça, TV Escola, Canal Futura e assembleias (ALESP etc.) em H.264/HLS aberto: não encontrados.
- Estabilidade 24h e comportamento real na TV (1080p em TVE RS, Câmara, Amazon Sat, UFOP; TLS) não testados.
