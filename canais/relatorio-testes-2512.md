# Relatório de Teste Completo de Canais - MeloTV

**Data:** 25/12/2026 23:04

**Fontes:** iptv-org BR (356), iptv-org PT (440), Free-TV BR (11), iptv-com BR (16), Ramys Canais (52951), Ramys BR01 (27111), Ramys BR02 (1778), Ramys BR03 (52290), Ramys BR04 (52290), Ramys Só-Canais (861), Ramys Só-Canais 2 (861)

**Método:** ffprobe 2 fases (fase 1: 6 workers/12s; fase 2: 4 workers/25s + 1 retry). Critério: H.264, altura <= 1080. Filtro de política conforme ampliar.py.

## Números

- Lidos das 10 listas: **188965**
- Filmes/séries ignorados (testados em vod/testar-vod.py): **178597**
- Únicos após deduplicação por nome: **3163**
- Excluídos por política (não testados como recomendados): **766**
- Aprovados na fase 1: **2232**
- Aprovados finais (2 fases): **2157**
- **Recomendados** (política ok + testes ok): **1633**
- Funcionam mas excluídos por política: **524**
- Mortos/codec inválido: **1006**

## Exclusões por política

| Motivo | Qtd |
|--------|-----|
| Canal pago internacional bloqueado | 417 |
| Rede bloqueada (globo) | 204 |
| Rede bloqueada (record) | 59 |
| Rede bloqueada (band) | 47 |
| Rede bloqueada (sbt) | 34 |
| Rede bloqueada (redetv) | 3 |
| Host é redirecionador suspeito (rede bloqueada/pago) | 1 |
| Rede bloqueada (cultura) | 1 |

## Recomendados (JSON: canais-testados.json)

| # | Canal | Categoria | Codec | Altura | Fonte | URL |
|---|-------|-----------|-------|--------|-------|-----|
| 1 | Bem Mais TV (1080p) | Educativos | h264 | 1080 | iptv-org BR | `https://video09.logicahost.com.br/bemmaistv01/bemmaistv01/playlist.m3u8` |
| 2 | Canal FDR (1080p) | Educativos | h264 | 1080 | iptv-org BR | `https://v-us-01.wisestream.io/memfs/e4ade538-7924-4359-81ef-b9d4dd229e91.m3u8` |
| 3 | ISTV (Brazil) (720p) [Not 24/7] | Educativos | h264 | 1080 | iptv-org BR | `https://stmv1.srvstm.com/sistema7933/sistema7933/playlist.m3u8` |
| 4 | Pluto TV Misterios | Educativos | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5fac52f142044f00078e2a51.m3u8` |
| 5 | Pluto TV Natureza | Educativos | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5f1213ba0ecebc00070e170f.m3u8` |
| 6 | Pluto TV Paisagens por Stingray (720p) | Educativos | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-604a8dedbca75b0007b1c753.m3u8` |
| 7 | TV Life America (720p) | Educativos | h264 | 720 | iptv-org BR | `https://streaming.cloudecast.com/hls/tvlifeamerica/index.m3u8` |
| 8 | TV UFOP (1080p) | Educativos | h264 | 1080 | iptv-org BR | `https://app.tvufop.com.br/hls/tvufop.m3u8` |
| 9 | TVE RS (1080p) | Educativos | h264 | 1080 | iptv-org BR | `https://streaming.procergs.com.br:8443/tve/stve/playlist.m3u8` |
| 10 | Unisul TV (720p) | Educativos | h264 | 720 | iptv-org BR | `https://sitetv.brasilstream.com.br/hls/sitetv/index.m3u8?token=` |
| 11 | BRASILEIRÃO SERIE C (JOGO 1) | Esportes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922622.m3u8` |
| 12 | BRASILEIRÃO SERIE C (JOGO 2) | Esportes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922621.m3u8` |
| 13 | BRASILEIRÃO SERIE C (JOGO 3) | Esportes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922620.m3u8` |
| 14 | BUNDESLIGA 2 SD (PPV) | Esportes | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108709.m3u8` |
| 15 | CAZE TV FHD | Esportes | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/245797.ts` |
| 16 | Conmebol TV 1 FHD | Esportes | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/18198.m3u8` |
| 17 | Conmebol TV 2 FHD | Esportes | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/18201.m3u8` |
| 18 | Conmebol TV 3 FHD | Esportes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/18204.m3u8` |
| 19 | Conmebol TV 4 FHD | Esportes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/113232.m3u8` |
| 20 | LALIGA TV (PPV) | Esportes | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108705.m3u8` |
| 21 | LIGA FUTSAL HD | Esportes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922628.m3u8` |
| 22 | NORDESTE FC 01 | Esportes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108725.m3u8` |
| 23 | NORDESTE FC 02 | Esportes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108726.m3u8` |
| 24 | NORDESTE FC 03 | Esportes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108727.m3u8` |
| 25 | NSPORTS FHD | Esportes | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956007` |
| 26 | Pluto TV Esportes | Esportes | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5f32d2db0af67400077f29c4.m3u8` |
| 27 | SPORTYNET HD | Esportes | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955986` |
| 28 | SPORTYNET+ 01 | Esportes | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955987` |
| 29 | SPORTYNET+ 02 | Esportes | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955988` |
| 30 | SPORTYNET+ 03 | Esportes | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955989` |
| 31 | UFC FHD | Esportes | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956032` |
| 32 | Xsports (576i) | Esportes | h264 | 576 | iptv-org BR | `http://186.219.52.187/zoomoo/index.m3u8` |
| 33 | Adrenalina Pura TV Brazil | Filmes | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-61b790b985706b00072cb797.m3u8` |
| 34 | CINDIE TV (1080p) | Filmes | h264 | 1080 | iptv-org PT | `https://cc-hqw8u5r1nshjc.akamaized.net/scheduler/scheduleMaster/352.m3u8` |
| 35 | Cine Terror BR | Filmes | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5f12111c9e6c2c00078ef3bb.m3u8` |
| 36 | Cine: Adam Sandler | Filmes | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4617547.m3u8` |
| 37 | Cine: Apocalipse | Filmes | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4617546.m3u8` |
| 38 | Cine: Arnold Schwarzenegger | Filmes | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4617545.m3u8` |
| 39 | Cine: Brad Pitt | Filmes | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4617544.m3u8` |
| 40 | Cine: Denzel Washington | Filmes | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4617543.m3u8` |
| 41 | Cine: Dwayne Johnson | Filmes | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4617542.m3u8` |
| 42 | Cine: Especial de Natal | Filmes | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4617541.m3u8` |
| 43 | Cine: Jackie Chan | Filmes | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4617540.m3u8` |
| 44 | Cine: Os Trapalhões | Filmes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4617539.m3u8` |
| 45 | Cine: Quentin Tarantino | Filmes | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4617538.m3u8` |
| 46 | Cine: Rambo | Filmes | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4617537.m3u8` |
| 47 | Cine: Stallone | Filmes | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4617536.m3u8` |
| 48 | Cine: Will Smith | Filmes | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4617535.m3u8` |
| 49 | Classique TV (360p) | Filmes | h264 | 360 | iptv-org BR | `https://stmv1.srvif.com/classique/classique/playlist.m3u8` |
| 50 | Filmes Suspense | Filmes | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5f171d3442a0500007362f22.m3u8` |
| 51 | MyTime Movie Network (Brazil) (720p) | Filmes | h264 | 360 | iptv-org BR | `https://appletree-mytime-samsungbrazil.amagi.tv/playlist.m3u8` |
| 52 | Pluto TV Bang Bang | Filmes | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-663b9dc7cb3ea10008f1a0ce.m3u8` |
| 53 | Pluto TV Cine Classicos | Filmes | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5fa1612a669ba0000702017b.m3u8` |
| 54 | Pluto TV Cine Comedia (United States) BR | Filmes | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5f12101f0b12f00007844c7c.m3u8` |
| 55 | Pluto TV Cine Comedia Romantica | Filmes | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-62545ed3dab4380007582f7c.m3u8` |
| 56 | Pluto TV Cine Crime | Filmes | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-6479ff764f5ba5000878dfe2.m3u8` |
| 57 | Pluto TV Cine Drama | Filmes | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5f1210d14ae1f80007bafb1d.m3u8` |
| 58 | Pluto TV Cine Familia | Filmes | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5f171f032cd22e0007f17f3d.m3u8` |
| 59 | Pluto TV Cine Inspiracao | Filmes | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5fa991b1f09e020007e78626.m3u8` |
| 60 | Pluto TV Cine Romance | Filmes | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5f171f988ab9780007fa95ea.m3u8` |
| 61 | Pluto TV Cine Sucessos | Filmes | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5f120e94a5714d00074576a1.m3u8` |
| 62 | Pluto TV Ficcao Cientifica | Filmes | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5fa15ad6367e170007cdd098.m3u8` |
| 63 | Pluto TV Filmes Acao | Filmes | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5f120f41b7d403000783a6d6.m3u8` |
| 64 | Pluto TV Filmes Aventura | Filmes | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-66c79a4262e5510008ff68a5.m3u8` |
| 65 | Pluto TV Filmes de Luta | Filmes | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-6806d62369aec5b19cd628c0.m3u8` |
| 66 | Pluto TV Filmes Nacionais | Filmes | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5f5a545d0dbf7f0007c09408.m3u8` |
| 67 | Pluto TV Netmovies | Filmes | h264 | 576 | iptv-org BR | `https://jmp2.uk/plu-663b9de4f999220008230fa8.m3u8` |
| 68 | Pluto TV Terror Trash | Filmes | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-66aa67493a4ad2000806d91b.m3u8` |
| 69 | US: BET HD | Filmes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583733.m3u8` |
| 70 | US: BET SOUL HD | Filmes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583736.m3u8` |
| 71 | US: Bravo EAST HD | Filmes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583738.m3u8` |
| 72 | US: CMT HD | Filmes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583747.m3u8` |
| 73 | US: COZI TV HD | Filmes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583748.m3u8` |
| 74 | US: Freeform Channel HD | Filmes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583756.m3u8` |
| 75 | US: GRIT HD | Filmes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583760.m3u8` |
| 76 | US: Hallmark EAST HD | Filmes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583771.m3u8` |
| 77 | US: Hallmark Movies HD | Filmes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583775.m3u8` |
| 78 | US: Hallmark Movies&mysteries HD 1080p | Filmes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583777.m3u8` |
| 79 | US: Indie PLEX HD | Filmes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583778.m3u8` |
| 80 | US: ION Television EAST HD | Filmes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583779.m3u8` |
| 81 | US: MGM 2 HD | Filmes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583752.m3u8` |
| 82 | US: MGM Drive IN HD | Filmes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583754.m3u8` |
| 83 | US: MGM HD | Filmes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583751.m3u8` |
| 84 | US: MGM HITS HD | Filmes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583753.m3u8` |
| 85 | US: The Movie Channel | Filmes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583726.m3u8` |
| 86 | US: The Movie Channel Xtra | Filmes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583727.m3u8` |
| 87 | US: USA Network HD | Filmes | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583796.m3u8` |
| 88 | USA FHD | Filmes | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955721` |
| 89 | Avatar: A lenda de Aang | Infantil | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-6759eeb1bd523200083b4f29.m3u8` |
| 90 | BabyFirst (720p) | Infantil | h264 | 360 | iptv-org PT | `https://cdn.fast.jwp.services/v1/channel/1_jB6940Ei_TvhvIHDL/manifest.m3u8` |
| 91 | BABYTV FHD | Infantil | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955895` |
| 92 | Bob Esponja Calca Quadrada (720p) | Infantil | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-62545c0b002f4b0007688b61.m3u8` |
| 93 | BOX KIDS TV FHD | Infantil | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955912` |
| 94 | O Reino Infantil | Infantil | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5f5c216df68f920007888315.m3u8` |
| 95 | Oggy e as Baratas Tontas | Infantil | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-63221bafdc6e110007b50270.m3u8` |
| 96 | Pluto TV Junior | Infantil | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5f12141b146d760007934ea7.m3u8` |
| 97 | Pluto TV Kids | Infantil | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5f1214a637c6fd00079c652f.m3u8` |
| 98 | Pluto TV Kids Club | Infantil | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-66c8cae7fed35b0008580ec0.m3u8` |
| 99 | Turma da Monica (720p) | Infantil | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5f997e44949bc70007a6941e.m3u8` |
| 100 | TV RÁ TIM BUM FHD | Infantil | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955916` |
| 101 | ZooMoo FHD | Infantil | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/433938.m3u8` |
| 102 | ARTV (720p) [Not 24/7] | Legislativos | h264 | 720 | iptv-org PT | `https://playout172.livextend.cloud/liveiframe/_definst_/liveartvabr/playlist.m3u8` |
| 103 | TV Camara (Brazil) (1080p) | Legislativos | h264 | 1080 | iptv-org BR | `https://stream3.camara.gov.br/tv1/manifest.m3u8` |
| 104 | Famatv (1080p) [Not 24/7] | Música | h264 | 1080 | iptv-org PT | `https://tv2.fastcast4u.com:3310/live/famatvlive.m3u8` |
| 105 | KpopTV Play (720p) | Música | h264 | 720 | iptv-org BR | `https://live.kpoptv.top/cdn/index.m3u8` |
| 106 | Kuriakos Music (1080p) | Música | h264 | 1080 | iptv-org PT | `http://195.23.211.179:1935/kmusic/smil:kmusic.smil/playlist.m3u8` |
| 107 | Lamore Rock Show WebTV (720p) | Música | h264 | 720 | iptv-org BR | `https://a.cdni.live/rodrigo2364/rodrigo2364/playlist.m3u8` |
| 108 | MCM Top (France) (1080p) | Música | h264 | 504 | iptv-org BR | `http://edge02.cdn.omxx.net/live/ar/ae/osn/mcm_top/index.m3u8` |
| 109 | MusicTop | Música | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378748.m3u8` |
| 110 | Muzangala TV (1080p) | Música | h264 | 1080 | iptv-org PT | `https://5cf4a2c2512a2.streamlock.net/tvmuzangala/tvmuzangala/playlist.m3u8` |
| 111 | ON FM (720p) | Música | h264 | 720 | iptv-org PT | `https://5ce9406b73c33.streamlock.net/ONFM/livestream/playlist.m3u8` |
| 112 | PRIME BOX BRAZIL FHD | Música | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956236` |
| 113 | RFPtv (360p) | Música | h264 | 360 | iptv-org PT | `https://video03.logicahost.com.br/rfptv/rfptv/playlist.m3u8` |
| 114 | US: HIP HOP & R&B HD | Música | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583717.m3u8` |
| 115 | US: Music 90S HD | Música | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583713.m3u8` |
| 116 | US: Music Choice Dance EDM HD | Música | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583714.m3u8` |
| 117 | USA: Stingray POP Adult HD | Música | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583724.m3u8` |
| 118 | Aratu On (1080p) | Notícias | h264 | 1080 | iptv-org BR | `https://cdn.live.br1.jmvstream.com/w/LVW-9359/LVW9359_XSyReL0QVf/playlist.m3u8` |
| 119 | BBC NEWS FHD | Notícias | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956272` |
| 120 | BLOOMBERG FHD | Notícias | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956281` |
| 121 | Canal 38 (720p) | Notícias | h264 | 1080 | iptv-org BR | `https://cdn.jmvstream.com/w/LVW-8503/LVW8503_d0V5oduFlK/playlist.m3u8` |
| 122 | Canal Metropolitano de Noticias | Notícias | h264 | 720 | iptv-org BR | `https://stmv5.samcast.com.br/claudio8701/claudio8701/playlist.m3u8` |
| 123 | CNBC FHD | Notícias | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956260` |
| 124 | CNN INTERNACIONAL HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/455183.m3u8` |
| 125 | CNN INTERNATIONAL FHD | Notícias | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956245` |
| 126 | CNN MONEY FHD | Notícias | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956248` |
| 127 | CNN Portugal (720p) | Notícias | h264 | 720 | iptv-org PT | `https://github.com/thomraider12/canaistvpt/raw/main/m3u8s/cnnpt.m3u8` |
| 128 | DW FHD | Notícias | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956263` |
| 129 | Euronews Portuguese (720p) | Notícias | h264 | 360 | iptv-org PT | `https://jmp2.uk/plu-619e6614c9d9650007a2b171.m3u8` |
| 130 | J3NEWS TV | Notícias | h264 | 720 | iptv-org BR | `https://video01.brascast.com/d92ebb4f/d92ebb4f/playlist.m3u8` |
| 131 | JOVEM PAN FHD ¹ | Notícias | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/167984.ts` |
| 132 | JOVEM PAN NEWS FHD | Notícias | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/108191.ts` |
| 133 | NHK WORLD HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1100399.m3u8` |
| 134 | OESTE TV FHD | Notícias | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956269` |
| 135 | Plena TV (720p) | Notícias | h264 | 1080 | iptv-org BR | `https://cdn.jmvstream.com/w/LVW-9591/LVW9591_PmXtgATnaS/playlist.m3u8` |
| 136 | STZ TV (1080p) | Notícias | h264 | 720 | iptv-org BR | `https://cdn.live.br1.jmvstream.com/webtv/AVJ-12952/playlist/playlist.m3u8` |
| 137 | Times Brasil (720p) | Notícias | h264 | 720 | iptv-org BR | `https://ssai2-ads.api.leiniao.com/global-adinsertion-api/hls/live/v2/21fdb6dd7491406bba86497a24390a25/playlist.m3u8` |
| 138 | TV Brusque (720p) | Notícias | h264 | 720 | iptv-org BR | `https://5ad482a77183d.streamlock.net/rodrigotvbrusque.com.br/5d880199c902eb4a1e8df00d/playlist.m3u8` |
| 139 | TV Zoom (720p) | Notícias | h264 | 1080 | iptv-org BR | `https://cdn.jmvstream.com/w/LVW-9730/LVW9730_LmUwslM8jt/playlist.m3u8` |
| 140 | TVideoNews (720p) [Not 24/7] | Notícias | h264 | 1080 | iptv-org BR | `https://video01.logicahost.com.br/tvideonews/tvideonews/playlist.m3u8` |
| 141 | US: ABC NEWS HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583560.m3u8` |
| 142 | US: AccuWeather | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583555.m3u8` |
| 143 | US: Aljazeera Balkans HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583562.m3u8` |
| 144 | US: BBC America HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583564.m3u8` |
| 145 | US: BBC World NEWS HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583566.m3u8` |
| 146 | US: C-span 1 HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583568.m3u8` |
| 147 | US: C-span 2 HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583569.m3u8` |
| 148 | US: C-span 3 HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583570.m3u8` |
| 149 | US: Cheddar NEWS HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583573.m3u8` |
| 150 | US: CNBC HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583574.m3u8` |
| 151 | US: CNBC TV EN HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583575.m3u8` |
| 152 | US: CNN FHD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583571.m3u8` |
| 153 | US: CTV London HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583578.m3u8` |
| 154 | US: CTV NEWS Newtork HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583579.m3u8` |
| 155 | US: CW 11 HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583572.m3u8` |
| 156 | US: NEW Orleans TV HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583584.m3u8` |
| 157 | US: NEWS 12 Bronx HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583585.m3u8` |
| 158 | US: NEWS 12 LONG Island HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583558.m3u8` |
| 159 | US: NEWS NET HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583586.m3u8` |
| 160 | US: ONE America NEWS Network  HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583589.m3u8` |
| 161 | US: Parliament TV HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583590.m3u8` |
| 162 | US: Press TV HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583591.m3u8` |
| 163 | US: Real America's Voice | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583557.m3u8` |
| 164 | US: THE CW 4K HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583594.m3u8` |
| 165 | US: THE Weather Channel HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583592.m3u8` |
| 166 | US: TYT Network HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583593.m3u8` |
| 167 | US: Weather Nation HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583595.m3u8` |
| 168 | US: WGN America HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583596.m3u8` |
| 169 | USA: NBC NEWS NOW HD | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583587.m3u8` |
| 170 | VEJA+ TV (1080p) | Notícias | h264 | 720 | iptv-org BR | `https://gpa-vja.otteravision.com/gpa/vja/vja.m3u8` |
| 171 | ⭐⭐ ⭐ NEWS ⭐ ⭐⭐ | Notícias | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583559.m3u8` |
| 172 | 101 DÁLMATAS | Outros | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169265.ts` |
| 173 | 24H-101 DALMATAS | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299691.m3u8` |
| 174 | 24H-5 ALGUMA COISA | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299692.m3u8` |
| 175 | 24H-A BRUXINHA SABRINA TEMPORADA 1 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299693.m3u8` |
| 176 | 24H-A CASA DA RAVEN | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299694.m3u8` |
| 177 | 24H-A CASA DO MICKEY MOUSE | Outros | h264 | 336 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299695.m3u8` |
| 178 | 24H-A CEGONHA DA PERNA FINA | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299696.m3u8` |
| 179 | 24H-A COBRINHA AZUL | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299697.m3u8` |
| 180 | 24H-A COISA | Outros | h264 | 256 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299698.m3u8` |
| 181 | 24H-A FAMILIA ADDAMS | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299700.m3u8` |
| 182 | 24H-A FAMILIA DRACULA | Outros | h264 | 304 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299701.m3u8` |
| 183 | 24H-A FEITICEIRA FACEIRA | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299702.m3u8` |
| 184 | 24H-A FORMIGA ATOMICA | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299703.m3u8` |
| 185 | 24H-A GUARDA DO LEAO | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299705.m3u8` |
| 186 | 24H-A MANSAO FOSTER PARA AMIGOS IMAGINARIOS | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299706.m3u8` |
| 187 | 24H-A MUMIA | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299707.m3u8` |
| 188 | 24H-A PEQUENA SEREIA | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299709.m3u8` |
| 189 | 24H-A TURMA  DO ARCHIE | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299710.m3u8` |
| 190 | 24H-A TURMA DO ABOBRINHA | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299711.m3u8` |
| 191 | 24H-A TURMA DO CHARLIE BROWN E SNOOPY | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299712.m3u8` |
| 192 | 24H-ACAMPAMENTO LAKEBOTTOM | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299718.m3u8` |
| 193 | 24H-ALADDIN | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299720.m3u8` |
| 194 | 24H-ALF O ETEIMOSO | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299721.m3u8` |
| 195 | 24H-ANDY PANDA | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299722.m3u8` |
| 196 | 24H-ANIMANIACS | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299723.m3u8` |
| 197 | 24H-ANTIGO TESTAMENTO | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299724.m3u8` |
| 198 | 24H-AS AVENTURAS DE  TINTIN | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299725.m3u8` |
| 199 | 24H-AS AVENTURAS DE BOB ESPONJA | Outros | h264 | 352 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299726.m3u8` |
| 200 | 24H-AS AVENTURAS DE SONIC | Outros | h264 | 358 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299728.m3u8` |
| 201 | 24H-AS TERRIVEIS AVENTURAS DE BILLY E MANDY 24H | Outros | h264 | 478 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299732.m3u8` |
| 202 | 24H-AS TRAPALHADAS DE FLAPJACK | Outros | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299733.m3u8` |
| 203 | 24H-AS TRIGEMEAS | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299734.m3u8` |
| 204 | 24H-AS VISOES DE RAVEN | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299735.m3u8` |
| 205 | 24H-AVATAR | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299736.m3u8` |
| 206 | 24H-BACKYARDIGANS | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299738.m3u8` |
| 207 | 24H-BAKUGAN BATTLE BRAWLERS | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299739.m3u8` |
| 208 | 24H-BANAAS DE PIJAMA | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299740.m3u8` |
| 209 | 24H-BARNEY E SEUS AMIGOS | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299741.m3u8` |
| 210 | 24H-BATES MOTEL S05 | Outros | h264 | 718 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299746.m3u8` |
| 211 | 24H-BATFNK | Outros | h264 | 464 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299747.m3u8` |
| 212 | 24H-BATMAN | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299748.m3u8` |
| 213 | 24H-BATTLE FORCE  5 | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299749.m3u8` |
| 214 | 24H-BEAVIS A BUTT HEAD | Outros | h264 | 448 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299750.m3u8` |
| 215 | 24H-BEN 10 OMNIVERSE S01 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299751.m3u8` |
| 216 | 24H-BEN 10 OMNIVERSE S02 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299752.m3u8` |
| 217 | 24H-BEN 10 OMNIVERSE S03 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299753.m3u8` |
| 218 | 24H-BEN 10 OMNIVERSE S04 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299754.m3u8` |
| 219 | 24H-BETTY ATOMICA | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299755.m3u8` |
| 220 | 24H-BIBO PAI E  BOB FILHO | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299756.m3u8` |
| 221 | 24H-BICUDO | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299757.m3u8` |
| 222 | 24H-BLAYBLADE S01 | Outros | h264 | 416 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299758.m3u8` |
| 223 | 24H-BLAYBLADE S02 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299759.m3u8` |
| 224 | 24H-BLAYBLADE S03 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299760.m3u8` |
| 225 | 24H-BLAYBLADE S04 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299761.m3u8` |
| 226 | 24H-CHAVES  DESENHO SEGUNDA TEMPORADA | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300066.m3u8` |
| 227 | 24H-CHAVES DESENHO PRIMEIRA TEMPORADA | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300065.m3u8` |
| 228 | 24H-CHAVES DESENHO QUARTA TEMPORADA | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300068.m3u8` |
| 229 | 24H-CHAVES DESENHO TERCEIRA TEMPORADA | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300067.m3u8` |
| 230 | 24H-CLARENCIO O OTIMISTA | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300063.m3u8` |
| 231 | 24H-CORAGEM O CAO COVARDE | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300058.m3u8` |
| 232 | 24H-CURTAS METRAGENS | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300060.m3u8` |
| 233 | 24H-CYBERCHASE | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300061.m3u8` |
| 234 | 24H-DANNY PHANTOM | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300062.m3u8` |
| 235 | 24H-DESENHOS BIBLICOS | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300051.m3u8` |
| 236 | 24H-DIGIMON S01 | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300052.m3u8` |
| 237 | 24H-DIGIMON S05 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300053.m3u8` |
| 238 | 24H-DIGMON S02 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300054.m3u8` |
| 239 | 24H-DIGMON S03 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300055.m3u8` |
| 240 | 24H-DIGMON S04 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300056.m3u8` |
| 241 | 24H-DON DRACULA | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300047.m3u8` |
| 242 | 24H-DORA A AVENTUREIRA | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300048.m3u8` |
| 243 | 24H-DOUG | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300049.m3u8` |
| 244 | 24H-DR CALCA DIMENSIONAL | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300050.m3u8` |
| 245 | 24H-DRAGON BALL CLASSICO | Outros | h264 | 234 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300034.m3u8` |
| 246 | 24H-DRAGON BALL GT | Outros | h264 | 960 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300035.m3u8` |
| 247 | 24H-DRAGON BALL SUPER DEUS DA DESTRUICAO BILLS | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300036.m3u8` |
| 248 | 24H-DRAGON BALL SUPER FREEZA DOURADO | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300037.m3u8` |
| 249 | 24H-DRAGON BALL SUPER TRUNKS DO FUTURO | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300039.m3u8` |
| 250 | 24H-DRAGON BALL Z SAGA DE MAJIN BOO | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300041.m3u8` |
| 251 | 24H-DRAGON BALL Z SAGA DO GARLIC JR | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300042.m3u8` |
| 252 | 24H-DRAGON BALL Z SAGA DOS ANDROIDES | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300043.m3u8` |
| 253 | 24H-DRAGON BALL Z SAGA DOS SAIYAJIN | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300044.m3u8` |
| 254 | 24H-DRAGON BALL Z SAGA FREEZA | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300045.m3u8` |
| 255 | 24H-DRAGON BALL Z TORNEIO DE OUTRO MUNDO | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300046.m3u8` |
| 256 | 24H-DRAMATURGIA PANICO NA TV | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300095.m3u8` |
| 257 | 24H-DROPPY | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300029.m3u8` |
| 258 | 24H-DUCKTALES OS CADORES DE AVENTURAS | Outros | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300031.m3u8` |
| 259 | 24H-DUELO XAOLIN | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300033.m3u8` |
| 260 | 24H-EDGAR E ELLEN | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300028.m3u8` |
| 261 | 24H-EDU PRIMITIVO | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300100.m3u8` |
| 262 | 24H-EEK THE CAT | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300027.m3u8` |
| 263 | 24H-ENCRENCA | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300104.m3u8` |
| 264 | 24H-ESCOLINHA DO PROFESSOR RAIMUNDO | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300105.m3u8` |
| 265 | 24H-ESQUADRAO DE MARTE | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300025.m3u8` |
| 266 | 24H-ESQUADRAO DO TEMPO | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300026.m3u8` |
| 267 | 24H-FAMILIA DINOSSAURO | Outros | h264 | 464 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300022.m3u8` |
| 268 | 24H-FAMILIA URSO | Outros | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300023.m3u8` |
| 269 | 24H-FANTASMINHA LEGAL | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300024.m3u8` |
| 270 | 24H-FATOS INSANOS | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300102.m3u8` |
| 271 | 24H-FITDANCE | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300106.m3u8` |
| 272 | 24H-FLASH GORDON | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300015.m3u8` |
| 273 | 24H-FLY O PEQUENO GUERREIRO | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300016.m3u8` |
| 274 | 24H-FRANKENSTEIN JUNIOR | Outros | h264 | 332 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300017.m3u8` |
| 275 | 24H-FREAKAZOID | Outros | h264 | 416 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300018.m3u8` |
| 276 | 24H-GALAXY RANGER | Outros | h264 | 576 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300012.m3u8` |
| 277 | 24H-GALAXY TRIO | Outros | h264 | 576 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300013.m3u8` |
| 278 | 24H-GARFIELD E SEUS AMIGOS | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299981.m3u8` |
| 279 | 24H-GASPARZIHO E SEUS AMIGOS | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299982.m3u8` |
| 280 | 24H-GATO DE BOTAS | Outros | h264 | 406 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299984.m3u8` |
| 281 | 24H-GATO FELIX | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299985.m3u8` |
| 282 | 24H-GENERETOR REX | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299986.m3u8` |
| 283 | 24H-GO DIEGO GO | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299987.m3u8` |
| 284 | 24H-GUERREIRAS MAGICAS DE RAYEARTH | Outros | h264 | 464 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299988.m3u8` |
| 285 | 24H-GUERREIROS MISTICOS | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299989.m3u8` |
| 286 | 24H-GUNDAM WING | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299990.m3u8` |
| 287 | 24H-HARVEY O ADVOGADO | Outros | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299992.m3u8` |
| 288 | 24H-HE-MAN 24H | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299993.m3u8` |
| 289 | 24H-HELLO KITTY | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299994.m3u8` |
| 290 | 24H-HERCULES | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299995.m3u8` |
| 291 | 24H-HERCULOIDES | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299996.m3u8` |
| 292 | 24H-HEY ARNOLD | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299997.m3u8` |
| 293 | 24H-HEY ARNOLD S01 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299998.m3u8` |
| 294 | 24H-HEY ARNOLD S02 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299999.m3u8` |
| 295 | 24H-HEY ARNOLD S03 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300000.m3u8` |
| 296 | 24H-HEY ARNOLD S04 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300001.m3u8` |
| 297 | 24H-HEY ARNOLD S05 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300002.m3u8` |
| 298 | 24H-HICKORY DICKORY DOCK | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300003.m3u8` |
| 299 | 24H-HISTORINHAS DE DRAGOES | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300005.m3u8` |
| 300 | 24H-HO HO OLIMPICS | Outros | h264 | 466 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300006.m3u8` |
| 301 | 24H-HOMEM PASSARO | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300009.m3u8` |
| 302 | 24H-HOMEN ARANHA ACAO SEM LIMITES S01 | Outros | h264 | 320 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300010.m3u8` |
| 303 | 24H-ILHA DOS DESAFIOS | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299980.m3u8` |
| 304 | 24H-INCRIVEL | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299972.m3u8` |
| 305 | 24H-INCRIVEL HULK | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299973.m3u8` |
| 306 | 24H-INCRIVEL MUNDO DE GUMBAL | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299974.m3u8` |
| 307 | 24H-INVASOR ZIM | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299975.m3u8` |
| 308 | 24H-IRMAO DO JOREL | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299976.m3u8` |
| 309 | 24H-JAKERS! AS AVENTURAS DE PIGGLEY WINKS | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299977.m3u8` |
| 310 | 24H-JAMBO O RUIVAO | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299978.m3u8` |
| 311 | 24H-JASPION | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299979.m3u8` |
| 312 | 24H-JOHN LEITAO | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300098.m3u8` |
| 313 | 24H-JOHNNY BRAVO | Outros | h264 | 464 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299970.m3u8` |
| 314 | 24H-JONNY QUEST | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299971.m3u8` |
| 315 | 24H-JOSIE E AS GATINHAS | Outros | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299969.m3u8` |
| 316 | 24H-KICK BUTTOWSKI UM PROJETO DE DUBL | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299962.m3u8` |
| 317 | 24H-KIM POSSIBLE | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299963.m3u8` |
| 318 | 24H-KIMBA | Outros | h264 | 476 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299964.m3u8` |
| 319 | 24H-KONG REI DOS MACACOS | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299967.m3u8` |
| 320 | 24H-LABORATORIO DE DEXTER | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299968.m3u8` |
| 321 | 24H-LARVA | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299934.m3u8` |
| 322 | 24H-LAZYTOWN | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299935.m3u8` |
| 323 | 24H-LEAO DA MONTANHA | Outros | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299936.m3u8` |
| 324 | 24H-LEO O CAMINHAO CURIOSO | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299937.m3u8` |
| 325 | 24H-LIGA DA JUSTI | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299938.m3u8` |
| 326 | 24H-LIGEIRINHO | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299939.m3u8` |
| 327 | 24H-LIL BUSH | Outros | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299940.m3u8` |
| 328 | 24H-LIPPY E HARDY | Outros | h264 | 576 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299942.m3u8` |
| 329 | 24H-LULA LELE | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299944.m3u8` |
| 330 | 24H-LULUZINHA | Outros | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299945.m3u8` |
| 331 | 24H-LUZINHA | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299946.m3u8` |
| 332 | 24H-MADELINE | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299947.m3u8` |
| 333 | 24H-MAGUILA O GORILA | Outros | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299948.m3u8` |
| 334 | 24H-MANUAL DO  NED | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299950.m3u8` |
| 335 | 24H-MAQUINAS VOADORAS DICK VIGARISTA | Outros | h264 | 540 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299951.m3u8` |
| 336 | 24H-MARCELINO PAO E VINHO | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299952.m3u8` |
| 337 | 24H-MARSUPILAMUS | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299953.m3u8` |
| 338 | 24H-MARTIN MYSTERY | Outros | h264 | 568 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299954.m3u8` |
| 339 | 24H-MARVEL -ORDEM CRONOLOGICA 01 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299955.m3u8` |
| 340 | 24H-MARVEL DESENHO | Outros | h264 | 688 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299956.m3u8` |
| 341 | 24H-MARVEL-AGENTS DA S.H.I.E.L.D S01 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300288.m3u8` |
| 342 | 24H-MARVEL-AGENTS DA S.H.I.E.L.D S04 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300290.m3u8` |
| 343 | 24H-MARVEL-AGENTS DA S.H.I.E.L.D S06 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300292.m3u8` |
| 344 | 24H-MARVEL-DEMOLIDOR S02 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300298.m3u8` |
| 345 | 24H-MARVEL-FILMES 1 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300302.m3u8` |
| 346 | 24H-MARVEL-FILMES 2 | Outros | h264 | 814 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300303.m3u8` |
| 347 | 24H-MARVEL-HOMEM DE FERRO | Outros | h264 | 816 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300304.m3u8` |
| 348 | 24H-MARVEL-INUMANOS S01 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300305.m3u8` |
| 349 | 24H-MARVEL-JESSICA JONES S01 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300306.m3u8` |
| 350 | 24H-MARVEL-JESSICA JONES S02 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300307.m3u8` |
| 351 | 24H-MARVEL-JESSICA JONES S03 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300308.m3u8` |
| 352 | 24H-MARVEL-LEGIAO S01 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300311.m3u8` |
| 353 | 24H-MARVEL-LUKE CAGE S01 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300314.m3u8` |
| 354 | 24H-MARVEL-MANDALORIANO S01 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300315.m3u8` |
| 355 | 24H-MARVEL-O LEGADO DE JUPITER S01 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300316.m3u8` |
| 356 | 24H-MARVEL-O MANDALORIANO S01 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300317.m3u8` |
| 357 | 24H-MARVEL-ORDEM CRONOLOGICA 02 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300318.m3u8` |
| 358 | 24H-MARVEL-QUARTETO FANTASTICO | Outros | h264 | 536 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300321.m3u8` |
| 359 | 24H-MARVEL-THE GIFTED S01 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300322.m3u8` |
| 360 | 24H-MARVEL-TRILOGIA HOMEM-ARANHA | Outros | h264 | 688 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300324.m3u8` |
| 361 | 24H-MARVEL-WANDAVISION S01 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300326.m3u8` |
| 362 | 24H-MASTER TRASH E PANICO CHEF | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300094.m3u8` |
| 363 | 24H-MECANIMAIS | Outros | h264 | 352 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299958.m3u8` |
| 364 | 24H-MEDABOT | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299959.m3u8` |
| 365 | 24H-MEGAMAN | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299960.m3u8` |
| 366 | 24H-MEGAS XLR | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299961.m3u8` |
| 367 | 24H-MEU MELHOR AMIGO E UM MACACO | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299913.m3u8` |
| 368 | 24H-MEU TITIO AVO | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299914.m3u8` |
| 369 | 24H-MIB HOMENS DE PRETO | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299915.m3u8` |
| 370 | 24H-MICKEY E DONALD | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299916.m3u8` |
| 371 | 24H-MIGTHOR | Outros | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299917.m3u8` |
| 372 | 24H-MINI FILMES | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299918.m3u8` |
| 373 | 24H-MINI POLEGAR | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299919.m3u8` |
| 374 | 24H-MIRACULOUS AS AVENTURAS DE LADYBUG | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299920.m3u8` |
| 375 | 24H-MISSION HILL | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299921.m3u8` |
| 376 | 24H-MISTER MAGOO | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299922.m3u8` |
| 377 | 24H-MIX REYNOLD | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299923.m3u8` |
| 378 | 24H-MOBYDICK | Outros | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299924.m3u8` |
| 379 | 24H-MONSTER RANCHER | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299925.m3u8` |
| 380 | 24H-MORANGUINHO | Outros | h264 | 400 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299926.m3u8` |
| 381 | 24H-MORTAL KOMBAT | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299927.m3u8` |
| 382 | 24H-MOSQUETE MOSQUITO E MOSCADO | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299928.m3u8` |
| 383 | 24H-MR BEANS | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299929.m3u8` |
| 384 | 24H-MUCHA LUTA | Outros | h264 | 432 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299930.m3u8` |
| 385 | 24H-MUSCULO TOTAL | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299933.m3u8` |
| 386 | 24H-MUSICA FORRO | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300333.m3u8` |
| 387 | 24H-MUSICAS FUNK | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300334.m3u8` |
| 388 | 24H-MUSICAS GOSPEL | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300335.m3u8` |
| 389 | 24H-MUSICAS PAGODE | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300336.m3u8` |
| 390 | 24H-MUSICAS POP | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300337.m3u8` |
| 391 | 24H-MUSICAS POP NACIONAL | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300338.m3u8` |
| 392 | 24H-MUSICAS RAP | Outros | h264 | 540 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300339.m3u8` |
| 393 | 24H-MUSICAS SERTANEJO | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300340.m3u8` |
| 394 | 24H-MY LITTLE PONY | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299833.m3u8` |
| 395 | 24H-NARUTO CLASSICO | Outros | h264 | 432 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299834.m3u8` |
| 396 | 24H-NARUTO CLASSICO S01 | Outros | h264 | 960 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299835.m3u8` |
| 397 | 24H-NARUTO CLASSICO S02 | Outros | h264 | 960 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299836.m3u8` |
| 398 | 24H-NARUTO CLASSICO S03 | Outros | h264 | 960 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299837.m3u8` |
| 399 | 24H-NARUTO CLASSICO S04 | Outros | h264 | 960 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299838.m3u8` |
| 400 | 24H-NARUTO CLASSICO S05 | Outros | h264 | 960 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299839.m3u8` |
| 401 | 24H-NARUTO CLASSICO S06 | Outros | h264 | 960 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299840.m3u8` |
| 402 | 24H-NARUTO CLASSICO S07 | Outros | h264 | 960 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299841.m3u8` |
| 403 | 24H-NARUTO CLASSICO S08 | Outros | h264 | 960 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299842.m3u8` |
| 404 | 24H-NARUTO CLASSICO S09 | Outros | h264 | 960 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299843.m3u8` |
| 405 | 24H-NEON GENESIS EVANGELION | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299844.m3u8` |
| 406 | 24H-NOSSA TURMA | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299845.m3u8` |
| 407 | 24H-O FANTASMINHA  GALOPANTE | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299847.m3u8` |
| 408 | 24H-O FANTASTICO MUNDO DE BOBBY | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299848.m3u8` |
| 409 | 24H-O INSPETOR | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299849.m3u8` |
| 410 | 24H-O MASKARA | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299850.m3u8` |
| 411 | 24H-O MASKARA SERIE ANIMADA | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299851.m3u8` |
| 412 | 24H-O NOVO TESTAMENTO | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299852.m3u8` |
| 413 | 24H-O ONIBUS MAGICO | Outros | h264 | 538 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299853.m3u8` |
| 414 | 24H-O PEQUENO PRINCIPE CLASSICO | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299854.m3u8` |
| 415 | 24H-O PEQUENO SCOOBY DOO | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299855.m3u8` |
| 416 | 24H-O PEQUENO URSO | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299856.m3u8` |
| 417 | 24H-O QUE HA DE NOVO SCOOBYDOO | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299858.m3u8` |
| 418 | 24H-O REI DO PEDA | Outros | h264 | 536 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299859.m3u8` |
| 419 | 24H-O SEGREDO ALEM DO JARDIM | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299860.m3u8` |
| 420 | 24H-O SHOW DO SCOOBY DOO | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299861.m3u8` |
| 421 | 24H-O VIRA LATA | Outros | h264 | 576 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299862.m3u8` |
| 422 | 24H-O XODO DA VOVO | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299863.m3u8` |
| 423 | 24H-OGGY E AS BARATAS | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299864.m3u8` |
| 424 | 24H-OS APUROS DE PENELOPE CHARMOSA | Outros | h264 | 538 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299865.m3u8` |
| 425 | 24H-OS CASTORES PIRADOS | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299866.m3u8` |
| 426 | 24H-OS FLINTSTONES S01 | Outros | h264 | 960 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299868.m3u8` |
| 427 | 24H-OS FLINTSTONES S02 | Outros | h264 | 960 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299869.m3u8` |
| 428 | 24H-OS FLINTSTONES S03 | Outros | h264 | 960 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299870.m3u8` |
| 429 | 24H-OS FLINTSTONES S04 | Outros | h264 | 960 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299871.m3u8` |
| 430 | 24H-OS FLINTSTONES S05 | Outros | h264 | 960 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299872.m3u8` |
| 431 | 24H-OS FLINTSTONES S06 | Outros | h264 | 960 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299873.m3u8` |
| 432 | 24H-OS GARGULAS | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299874.m3u8` |
| 433 | 24H-OS IMPOSSIVEIS | Outros | h264 | 272 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299875.m3u8` |
| 434 | 24H-OS JORGES | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299877.m3u8` |
| 435 | 24H-OS JOVENS TITANS | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299878.m3u8` |
| 436 | 24H-OS OBLONGS | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299879.m3u8` |
| 437 | 24H-OS PADRINHOS MAGICOS | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299880.m3u8` |
| 438 | 24H-OS PINGUINS DE MADAGASCAR | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299881.m3u8` |
| 439 | 24H-OS SETE MONSTRINHOS | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299882.m3u8` |
| 440 | 24H-OS SIMPSONS S01 | Outros | h264 | 304 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299883.m3u8` |
| 441 | 24H-OS SIMPSONS S02 | Outros | h264 | 464 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299884.m3u8` |
| 442 | 24H-OS SIMPSONS S03 | Outros | h264 | 416 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299885.m3u8` |
| 443 | 24H-OS SIMPSONS S04 | Outros | h264 | 464 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299886.m3u8` |
| 444 | 24H-OS SIMPSONS S05 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299887.m3u8` |
| 445 | 24H-OS SIMPSONS S06 | Outros | h264 | 288 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299888.m3u8` |
| 446 | 24H-OS SIMPSONS S07 | Outros | h264 | 464 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299889.m3u8` |
| 447 | 24H-OS SIMPSONS S08 | Outros | h264 | 416 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299890.m3u8` |
| 448 | 24H-OS SIMPSONS S09 | Outros | h264 | 368 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299891.m3u8` |
| 449 | 24H-OS SIMPSONS S10 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299892.m3u8` |
| 450 | 24H-OS SIMPSONS S11 | Outros | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299893.m3u8` |
| 451 | 24H-OS SIMPSONS S12 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299894.m3u8` |
| 452 | 24H-OS SIMPSONS S13 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299895.m3u8` |
| 453 | 24H-OS SIMPSONS S14 | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299896.m3u8` |
| 454 | 24H-OS SIMPSONS S15 | Outros | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299897.m3u8` |
| 455 | 24H-OS SIMPSONS S16 | Outros | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299898.m3u8` |
| 456 | 24H-OS SIMPSONS S17 | Outros | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299899.m3u8` |
| 457 | 24H-OS SIMPSONS S18 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299900.m3u8` |
| 458 | 24H-OS SIMPSONS S19 | Outros | h264 | 380 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299901.m3u8` |
| 459 | 24H-OS SIMPSONS S20 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299902.m3u8` |
| 460 | 24H-OS SIMPSONS S21 | Outros | h264 | 352 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299903.m3u8` |
| 461 | 24H-OS SIMPSONS S22 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299904.m3u8` |
| 462 | 24H-OS SIMPSONS S23 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299905.m3u8` |
| 463 | 24H-OS SIMPSONS S24 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299906.m3u8` |
| 464 | 24H-OS SIMPSONS S25 | Outros | h264 | 718 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299907.m3u8` |
| 465 | 24H-OS SIMPSONS S26 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299908.m3u8` |
| 466 | 24H-OS SIMPSONS S28 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299910.m3u8` |
| 467 | 24H-OS SUPER GLOBETROTTERS | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299911.m3u8` |
| 468 | 24H-OS SUPER PATOS | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299912.m3u8` |
| 469 | 24H-OS VALENTES COWBOYS DE MOO MESA | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299827.m3u8` |
| 470 | 24H-OS VERDADEIROS CA FANTASMAS | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299828.m3u8` |
| 471 | 24H-OSWALDO | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299831.m3u8` |
| 472 | 24H-PAGODE DA OFENSA | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300093.m3u8` |
| 473 | 24H-PANICO TROLL | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300096.m3u8` |
| 474 | 24H-PANTERA COR DE ROSA | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299825.m3u8` |
| 475 | 24H-PARAFERNALHA | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300091.m3u8` |
| 476 | 24H-PATLABOR | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299788.m3u8` |
| 477 | 24H-PATRULHA CANINA S01 | Outros | h264 | 352 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299790.m3u8` |
| 478 | 24H-PATRULHA CANINA S02 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299791.m3u8` |
| 479 | 24H-PATRULHA CANINA S03 | Outros | h264 | 352 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299792.m3u8` |
| 480 | 24H-PEGADINHAS DO SILVIO SANTOS | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300069.m3u8` |
| 481 | 24H-PEGADINHAS JALALS | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300070.m3u8` |
| 482 | 24H-PEGADINHAS JOAO KLEBER | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300071.m3u8` |
| 483 | 24H-PEPE LEGAL | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299794.m3u8` |
| 484 | 24H-PERDIDO NAS ESTRELAS | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299796.m3u8` |
| 485 | 24H-PERDIDO NO ESPA | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299797.m3u8` |
| 486 | 24H-PETER POTAMUS E TICO MICO | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299799.m3u8` |
| 487 | 24H-PHINEAS E FERB | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299800.m3u8` |
| 488 | 24H-PINGU | Outros | h264 | 304 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299803.m3u8` |
| 489 | 24H-PINKY E CEREBRO | Outros | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299804.m3u8` |
| 490 | 24H-PLIC PLOC E CHUVISCO | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299806.m3u8` |
| 491 | 24H-POCOYO | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299807.m3u8` |
| 492 | 24H-POKEMON | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299808.m3u8` |
| 493 | 24H-POKEMON S01 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299809.m3u8` |
| 494 | 24H-POKEMON S02 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299810.m3u8` |
| 495 | 24H-POKEMON S03 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299811.m3u8` |
| 496 | 24H-POKEMON S04 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299812.m3u8` |
| 497 | 24H-POKEMON S05 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299813.m3u8` |
| 498 | 24H-POKEMON S06 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299814.m3u8` |
| 499 | 24H-POKEMON S07 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299815.m3u8` |
| 500 | 24H-POKEMON S08 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299816.m3u8` |
| 501 | 24H-POKEMON S09 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299817.m3u8` |
| 502 | 24H-POKEMON S10 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299818.m3u8` |
| 503 | 24H-POKEMON S11 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299819.m3u8` |
| 504 | 24H-POKEMON S12 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299820.m3u8` |
| 505 | 24H-POKEMON S13 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299821.m3u8` |
| 506 | 24H-POKEMON S14 | Outros | h264 | 396 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299822.m3u8` |
| 507 | 24H-POLEPOSITION | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299823.m3u8` |
| 508 | 24H-POLICIA | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300087.m3u8` |
| 509 | 24H-POPEYE | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299824.m3u8` |
| 510 | 24H-PORTAS DOS FUNDOS | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300092.m3u8` |
| 511 | 24H-REFUGIO MENTAL | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300088.m3u8` |
| 512 | 24H-SABADOS SECRETO | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300089.m3u8` |
| 513 | 24H-SAI DE BAIXO S01 | Outros | h264 | 540 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300080.m3u8` |
| 514 | 24H-SAI DE BAIXO S02 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300081.m3u8` |
| 515 | 24H-SAI DE BAIXO S04 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300083.m3u8` |
| 516 | 24H-SAIKI KUSUO NO PSI NAN REATIVADO | Outros | h264 | 1072 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299776.m3u8` |
| 517 | 24H-SAMURAI CHAMPLOO | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299777.m3u8` |
| 518 | 24H-SAMURAI WARRIOR | Outros | h264 | 352 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299778.m3u8` |
| 519 | 24H-SHAMAN KING | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299779.m3u8` |
| 520 | 24H-SHAZZAN | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299780.m3u8` |
| 521 | 24H-SHINZO | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299782.m3u8` |
| 522 | 24H-SHOW DA LUNA | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299783.m3u8` |
| 523 | 24H-SHURATO | Outros | h264 | 400 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299784.m3u8` |
| 524 | 24H-SHURIKEN SCHOOL | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299785.m3u8` |
| 525 | 24H-SILVERHAWKS | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299786.m3u8` |
| 526 | 24H-SITIO DO PICA PAU AMARELO | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300085.m3u8` |
| 527 | 24H-SLAM DUCK | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299787.m3u8` |
| 528 | 24H-WEBBULLYING NA TV | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300086.m3u8` |
| 529 | 24H-XXX ADULTO 02 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176571.m3u8` |
| 530 | 24H-XXX ADULTO 03 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176572.m3u8` |
| 531 | 24H-XXX ADULTO 04 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176573.m3u8` |
| 532 | 24H-XXX ADULTO 05 | Outros | h264 | 540 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176574.m3u8` |
| 533 | 24H-XXX ADULTO 06 | Outros | h264 | 540 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176575.m3u8` |
| 534 | 24H-XXX ADULTO 07 | Outros | h264 | 432 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176576.m3u8` |
| 535 | 24H-XXX ADULTO 08 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176577.m3u8` |
| 536 | 24H-XXX ADULTO 09 | Outros | h264 | 540 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176578.m3u8` |
| 537 | 24H-XXX ADULTO 10 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176579.m3u8` |
| 538 | 24H-XXX ADULTO 11 | Outros | h264 | 540 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176580.m3u8` |
| 539 | 24H-XXX ADULTO 12 | Outros | h264 | 540 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176581.m3u8` |
| 540 | 24H-XXX ADULTO 13 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176582.m3u8` |
| 541 | 24H-XXX ADULTO 14 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176583.m3u8` |
| 542 | 24H-XXX ADULTO 15 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176584.m3u8` |
| 543 | 24H-XXX ADULTO 16 | Outros | h264 | 540 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176585.m3u8` |
| 544 | 24H-XXX ADULTO 17 | Outros | h264 | 540 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176586.m3u8` |
| 545 | 24H-XXX ADULTO 18 | Outros | h264 | 540 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176587.m3u8` |
| 546 | 24H-XXX ADULTO 19 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176588.m3u8` |
| 547 | 24H-XXX ADULTO 20 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176589.m3u8` |
| 548 | 24H-XXX ADULTO 21 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176590.m3u8` |
| 549 | 24H-XXX ADULTO 22 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176591.m3u8` |
| 550 | 24H-XXX ADULTO 23 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176592.m3u8` |
| 551 | 24H-XXX ADULTO 24 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176593.m3u8` |
| 552 | 24H-XXX ADULTO 25 | Outros | h264 | 540 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176594.m3u8` |
| 553 | 24H-XXX ADULTO 26 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176595.m3u8` |
| 554 | 24H-XXX ADULTO 27 | Outros | h264 | 432 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176596.m3u8` |
| 555 | 24H-XXX ADULTO 28 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176597.m3u8` |
| 556 | 24H-XXX ADULTO 29 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176598.m3u8` |
| 557 | 24H-XXX ADULTO 30 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176599.m3u8` |
| 558 | 24H-XXX ADULTO 31 | Outros | h264 | 402 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176600.m3u8` |
| 559 | 24H-XXX ADULTO 32 | Outros | h264 | 406 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176601.m3u8` |
| 560 | 24H-XXX ADULTO 33 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176602.m3u8` |
| 561 | 24H-XXX ADULTO 34 | Outros | h264 | 540 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176603.m3u8` |
| 562 | 24H-XXX ADULTO 35 | Outros | h264 | 540 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176604.m3u8` |
| 563 | 24H-XXX ADULTO 36 | Outros | h264 | 540 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176605.m3u8` |
| 564 | 24H-XXX ADULTO 37 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176606.m3u8` |
| 565 | 24H-XXX ADULTO 38 | Outros | h264 | 540 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176607.m3u8` |
| 566 | 24H-XXX ADULTO 39 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176608.m3u8` |
| 567 | 24H-XXX ADULTO 40 | Outros | h264 | 400 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176609.m3u8` |
| 568 | 24H-XXX ADULTO GAY 09 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176539.m3u8` |
| 569 | 24H-XXX ADULTO GAY 10 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176540.m3u8` |
| 570 | 24H-XXX ADULTO GAY 11 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176541.m3u8` |
| 571 | 24H-XXX ADULTO GAY 12 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176542.m3u8` |
| 572 | 24H-XXX ADULTO GAY 13 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176543.m3u8` |
| 573 | 24H-XXX ADULTO GAY 14 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176544.m3u8` |
| 574 | 24H-XXX ADULTO GAY 15 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176545.m3u8` |
| 575 | 24H-XXX ADULTO GAY 16 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176546.m3u8` |
| 576 | 24H-XXX ADULTO GAY 17 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176547.m3u8` |
| 577 | 24H-XXX ADULTO GAY 18 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176548.m3u8` |
| 578 | 24H-XXX ADULTO GAY 19 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176549.m3u8` |
| 579 | 24H-XXX ADULTO GAY 20 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176550.m3u8` |
| 580 | 24H-XXX ADULTO TRANS 01 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176551.m3u8` |
| 581 | 24H-XXX ADULTO TRANS 02 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176552.m3u8` |
| 582 | 24H-XXX ADULTO TRANS 03 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176553.m3u8` |
| 583 | 24H-XXX ADULTO TRANS 04 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176554.m3u8` |
| 584 | 24H-XXX ADULTO TRANS 05 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176555.m3u8` |
| 585 | 24H-XXX ADULTO TRANS 06 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176556.m3u8` |
| 586 | 24H-XXX ADULTO TRANS 07 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176557.m3u8` |
| 587 | 24H-XXX ADULTO TRANS 08 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176558.m3u8` |
| 588 | 24H-XXX ADULTO TRANS 09 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176559.m3u8` |
| 589 | 24H-XXX ADULTO TRANS 10 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176560.m3u8` |
| 590 | 24H-XXX ADULTO TRANS 11 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176561.m3u8` |
| 591 | 24H-XXX ADULTO TRANS 12 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176562.m3u8` |
| 592 | 24H-XXX ADULTO TRANS 13 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176563.m3u8` |
| 593 | 24H-XXX ADULTO TRANS 14 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176564.m3u8` |
| 594 | 24H-XXX ADULTO TRANS 15 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176565.m3u8` |
| 595 | 24H-XXX ADULTO TRANS 16 | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176566.m3u8` |
| 596 | 24H-XXX ADULTO TRANS 17 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176567.m3u8` |
| 597 | 24H-XXX ADULTO TRANS 18 | Outros | h264 | 540 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176568.m3u8` |
| 598 | 24H-XXX ADULTO TRANS 19 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176569.m3u8` |
| 599 | 24H-XXX ADULTO TRANS 20 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176570.m3u8` |
| 600 | 24H-ZORRA TORAL 2015 | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300072.m3u8` |
| 601 | 24H-ZORRA TOTAL 1999 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300073.m3u8` |
| 602 | 24H-ZORRA TOTAL 2000 | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300074.m3u8` |
| 603 | 24H-ZORRA TOTAL 2006 | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300075.m3u8` |
| 604 | 24H-ZORRA TOTAL 2012 | Outros | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300077.m3u8` |
| 605 | 24H-ZORRA TOTAL 2013 | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300078.m3u8` |
| 606 | 24H-ZORRA TOTAL 2014 | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300079.m3u8` |
| 607 | 3 ESPIÃS DEMAIS | Outros | h264 | 716 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169266.ts` |
| 608 | 4 CONTRA APOCALIPSE 24 HS | Outros | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169268.ts` |
| 609 | [+18] ADULTO 01 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955609` |
| 610 | [+18] ADULTO 02 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955610` |
| 611 | [+18] ADULTO 03 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955611` |
| 612 | [+18] ADULTO 04 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955612` |
| 613 | [+18] ADULTO 05 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955613` |
| 614 | [+18] ADULTO 06 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955614` |
| 615 | [+18] ADULTO 08 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955616` |
| 616 | [+18] ADULTO 09 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955617` |
| 617 | [+18] ADULTO 10 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955618` |
| 618 | [+18] ADULTO 11 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955619` |
| 619 | [+18] ADULTO 12 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955620` |
| 620 | [+18] ADULTO 13 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955621` |
| 621 | [+18] ADULTO 14 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955622` |
| 622 | [+18] ADULTO 15 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955623` |
| 623 | [+18] ADULTO 16 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955624` |
| 624 | [+18] ADULTO 17 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955625` |
| 625 | [+18] ADULTO 18 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955626` |
| 626 | [+18] ADULTO 19 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955627` |
| 627 | [+18] ADULTO 20 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955628` |
| 628 | [+18] ADULTO 21 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955629` |
| 629 | [+18] ADULTO 22 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955630` |
| 630 | [+18] ADULTO 24 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955632` |
| 631 | [+18] ADULTO 29 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955637` |
| 632 | [+18] ADULTO 31 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955639` |
| 633 | [+18] ADULTO 32 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955640` |
| 634 | [+18] ADULTO 33 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955641` |
| 635 | [+18] ADULTO 35 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955643` |
| 636 | [+18] ADULTO 36 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955644` |
| 637 | [+18] ADULTO 38 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955646` |
| 638 | [+18] ADULTO 39 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955647` |
| 639 | [+18] ADULTO 40 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955648` |
| 640 | [+18] ADULTO 41 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955649` |
| 641 | [+18] ADULTO 42 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955650` |
| 642 | [+18] ADULTO 43 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955651` |
| 643 | [+18] ADULTO 44 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955652` |
| 644 | [+18] ADULTO 46 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955654` |
| 645 | [+18] ADULTO 47 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955655` |
| 646 | [+18] ADULTO 48 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955656` |
| 647 | [+18] ADULTO 49 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955657` |
| 648 | [+18] ADULTO 50 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955658` |
| 649 | [+18] ADULTO 52 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955660` |
| 650 | [+18] ADULTO 53 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955661` |
| 651 | [+18] ADULTO 54 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955662` |
| 652 | [+18] ADULTO 58 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955666` |
| 653 | [+18] ADULTO 59 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955667` |
| 654 | [+18] ADULTO 60 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955668` |
| 655 | [+18] ADULTO 61 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955669` |
| 656 | [+18] ADULTO 62 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955670` |
| 657 | [+18] ADULTO 63 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955671` |
| 658 | [+18] ADULTO 65 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955673` |
| 659 | [+18] ADULTO 66 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955674` |
| 660 | [+18] ADULTO 67 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955675` |
| 661 | [+18] ADULTO 68 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955676` |
| 662 | [+18] ADULTO 69 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955677` |
| 663 | [+18] ADULTO 70 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955678` |
| 664 | [+18] ADULTO 71 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955679` |
| 665 | [+18] ADULTO 72 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955680` |
| 666 | [+18] ADULTO 73 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955681` |
| 667 | [+18] ADULTO 75 | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955683` |
| 668 | [24H] 3 PALAVRINHAS | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956314` |
| 669 | [24H] A TURMA DO PATETA | Outros | h264 | 480 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956337` |
| 670 | [24H] AMERICAN DAD! | Outros | h264 | 480 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956358` |
| 671 | [24H] APENAS UM SHOW | Outros | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956359` |
| 672 | [24H] AS AVENTURAS DE JACKIE CHAN | Outros | h264 | 480 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956336` |
| 673 | [24H] AS MENINAS SUPERPODEROSAS | Outros | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956316` |
| 674 | [24H] BABY LOONEY TUNES | Outros | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956328` |
| 675 | [24H] BEYBLADE | Outros | h264 | 480 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956361` |
| 676 | [24H] BLAZE E OS MONSTER MACHINES | Outros | h264 | 540 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956362` |
| 677 | [24H] CACHOEIRA NA FLORESTA | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956311` |
| 678 | [24H] CAVERNA DO DRAGÃO | Outros | h264 | 480 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956315` |
| 679 | [24H] CHUVA NA JANELA | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956310` |
| 680 | [24H] CHUVA TELA PRETA | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956313` |
| 681 | [24H] CORRIDA MALUCA | Outros | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956364` |
| 682 | [24H] DEATH NOTE | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956348` |
| 683 | [24H] DESENHOS BÍBLICOS | Outros | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956365` |
| 684 | [24H] DRAGON BALL | Outros | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956367` |
| 685 | [24H] DRAGON BALL KAI | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956369` |
| 686 | [24H] DRAGON BALL SUPER | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956370` |
| 687 | [24H] DRAGON BALL Z | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956368` |
| 688 | [24H] EI NERD | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956417` |
| 689 | [24H] FATOS DESCONHECIDOS | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956416` |
| 690 | [24H] FUNDO DO MAR | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956309` |
| 691 | [24H] FUTURAMA | Outros | h264 | 480 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956371` |
| 692 | [24H] GAGUINHO E PATOLINO | Outros | h264 | 480 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956353` |
| 693 | [24H] GALINHA PINTADINHA | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956372` |
| 694 | [24H] HE-MAN | Outros | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956349` |
| 695 | [24H] HOMEM DE FERRO | Outros | h264 | 480 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956343` |
| 696 | [24H] HOMEM-ARANHA | Outros | h264 | 480 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956331` |
| 697 | [24H] HOMEM-ARANHA: AÇÃO SEM LIMITES | Outros | h264 | 480 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956333` |
| 698 | [24H] HOMEM-ARANHA: ULTIMATE | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956332` |
| 699 | [24H] HORA DE AVENTURA | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956330` |
| 700 | [24H] IRON MAN | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956344` |
| 701 | [24H] KND: A TURMA DO BAIRRO | Outros | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956350` |
| 702 | [24H] LAREIRA | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956312` |
| 703 | [24H] LIGA DA JUSTIÇA | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956323` |
| 704 | [24H] LIGA DA JUSTIÇA: SEM LIMITES | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956322` |
| 705 | [24H] LOONEY TUNES | Outros | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956351` |
| 706 | [24H] MANDA-CHUVA | Outros | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956334` |
| 707 | [24H] MANUAL DO MUNDO | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956419` |
| 708 | [24H] MR. BEAN | Outros | h264 | 480 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956374` |
| 709 | [24H] MUNDO BITA | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956375` |
| 710 | [24H] NARUTO | Outros | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956376` |
| 711 | [24H] NOITE DE LUA CHEIA | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956308` |
| 712 | [24H] O NOVO PICA-PAU | Outros | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956377` |
| 713 | [24H] ONE PIECE | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956378` |
| 714 | [24H] ONE PUNCH-MAN | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956335` |
| 715 | [24H] OS CAVALEIROS DO ZODÍACO | Outros | h264 | 544 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956340` |
| 716 | [24H] OS FLINTSTONES | Outros | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956379` |
| 717 | [24H] OS JETSONS | Outros | h264 | 480 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956380` |
| 718 | [24H] OS JOVENS TITÃS | Outros | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956381` |
| 719 | [24H] OS SIMPSONS | Outros | h264 | 480 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956326` |
| 720 | [24H] OS VINGADORES | Outros | h264 | 480 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956339` |
| 721 | [24H] PAPA-LÉGUAS | Outros | h264 | 336 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956352` |
| 722 | [24H] PATRULHA CANINA | Outros | h264 | 540 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956319` |
| 723 | [24H] PEPPA PIG | Outros | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956383` |
| 724 | [24H] PICA-PAU | Outros | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956355` |
| 725 | [24H] PIU-PIU E FRAJOLA | Outros | h264 | 480 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956354` |
| 726 | [24H] POKÉMON | Outros | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956384` |
| 727 | [24H] PRAIA PARADISÍACA | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956307` |
| 728 | [24H] RIO COM NEVASCA | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956306` |
| 729 | [24H] SANTIAGO DOS MARES | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956385` |
| 730 | [24H] SCOOBY-DOO | Outros | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956356` |
| 731 | [24H] SNOOPY | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956317` |
| 732 | [24H] SUPER CHOQUE | Outros | h264 | 480 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956324` |
| 733 | [24H] TEMPESTADE NO MAR | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956304` |
| 734 | [24H] THUNDERCATS | Outros | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956357` |
| 735 | [24H] TOM E JERRY | Outros | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956338` |
| 736 | [24H] WOLVERINE E OS X-MEN | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956341` |
| 737 | [24H] ÁGUA CORRENTE | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956305` |
| 738 | A CASA DO MICKEY MOUSE | Outros | h264 | 360 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169204.ts` |
| 739 | A Fazenda Camera 01 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/5605603.m3u8` |
| 740 | A Fazenda Camera 02 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/5605602.m3u8` |
| 741 | A Fazenda Camera 03 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/5605601.m3u8` |
| 742 | A Fazenda Camera 04 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/5605600.m3u8` |
| 743 | A Fazenda Camera 05 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/5605599.m3u8` |
| 744 | A Fazenda Camera 06 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/5605598.m3u8` |
| 745 | A GUARDA DO LEÃO | Outros | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169270.ts` |
| 746 | ALADIN 02 | Outros | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169275.ts` |
| 747 | Amazon Sat (1080p) | Outros | h264 | 1080 | iptv-org BR | `https://amazonsat.brasilstream.com.br/hls/amazonsat/index.m3u8` |
| 748 | ANIMANIACS | Outros | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169276.ts` |
| 749 | ARG : Canal Provincial SAN Miguel HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583887.m3u8` |
| 750 | ARG: America 24 HQ HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583994.m3u8` |
| 751 | ARG: Argentina C5N SD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583996.m3u8` |
| 752 | ARG: Canal 12 Cordoba HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583998.m3u8` |
| 753 | ARG: Canal 26 HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583999.m3u8` |
| 754 | ARG: Canal 9 Multivision HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584001.m3u8` |
| 755 | ARG: EL Nueve HQ HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584003.m3u8` |
| 756 | ARG: PAKA PAKA HQ HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584009.m3u8` |
| 757 | ARG: Rural HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584010.m3u8` |
| 758 | ARG: Telefe HQ HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584005.m3u8` |
| 759 | ARG: Telefe Internacional SD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584011.m3u8` |
| 760 | ARG: Telefe SD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584012.m3u8` |
| 761 | ARG: TN HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584014.m3u8` |
| 762 | ARG: TV Publica [HQ] HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584015.m3u8` |
| 763 | AS AVENTURAS DE JACKIE CHAN | Outros | h264 | 480 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169208.ts` |
| 764 | AS VISÕES DA RAVEN | Outros | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169209.ts` |
| 765 | ASSEMBLÉIA LEGISLATIVA FHD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1828770.m3u8` |
| 766 | Atualização de Conteúdos | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2168415.m3u8` |
| 767 | B THE BEGINNING 24 HS | Outros | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169283.ts` |
| 768 | BARBIE | Outros | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169285.ts` |
| 769 | BEN 10 | Outros | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169288.ts` |
| 770 | BEN 10 OMINIVERSE | Outros | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169289.ts` |
| 771 | BOBS BURGERS 02 | Outros | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169293.ts` |
| 772 | BOKU NO HERO ACADEMIA | Outros | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169212.ts` |
| 773 | Brasileirão Série C 02 HD (Eventos) | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300875.m3u8` |
| 774 | BUBBLE GUPPIES | Outros | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169294.ts` |
| 775 | Campeonato Alagoano 01 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300876.m3u8` |
| 776 | Campeonato Baiano 01 (Eventos) | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300905.m3u8` |
| 777 | Campeonato Baiano 02 (Eventos) | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300994.m3u8` |
| 778 | Campeonato Baiano 03 (Eventos) | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300995.m3u8` |
| 779 | Campeonato Baiano 04 (Eventos) | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300996.m3u8` |
| 780 | Campeonato Catarinense HD 01 (Eventos) | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300878.m3u8` |
| 781 | Campeonato Catarinense HD 02 (Eventos) | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300879.m3u8` |
| 782 | Campeonato Catarinense HD 03 (Eventos) | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300880.m3u8` |
| 783 | Campeonato Catarinense HD 04 (Eventos) | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300881.m3u8` |
| 784 | Campeonato Gaucho HD 01 (Eventos) | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300883.m3u8` |
| 785 | Campeonato Gaúcho 02 HD (Eventos) | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300882.m3u8` |
| 786 | Campeonato Goiano HD 01 (Eventos) | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300884.m3u8` |
| 787 | Campeonato Goiano HD 02 (Eventos) | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300885.m3u8` |
| 788 | Campeonato Paraibano 01 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300886.m3u8` |
| 789 | Campeonato Paraibano 02 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300887.m3u8` |
| 790 | Campeonato Paraibano 03 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300888.m3u8` |
| 791 | Campeonato Potiguar 01 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300896.m3u8` |
| 792 | Campeonato Sergipano 01 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300897.m3u8` |
| 793 | CANAL DO BOI FHD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1783975.m3u8` |
| 794 | CANAL RURAL FHD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1828793.m3u8` |
| 795 | CANCAO NOVA FHD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1783971.m3u8` |
| 796 | CAVALEIROS DO ZODIACO 1 | Outros | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169214.ts` |
| 797 | CAVERNA DO DRAGÃAO | Outros | h264 | 960 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169296.ts` |
| 798 | CAVERNA DO DRAGÃO | Outros | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169215.ts` |
| 799 | CHAVES ANIMADO | Outros | h264 | 480 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169297.ts` |
| 800 | CHEFINHO DE VOLTA AO BERÇO | Outros | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169298.ts` |
| 801 | CHEFINHO DE VOLTA AOS NEGÓCIOS | Outros | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169299.ts` |
| 802 | Cine Comédia | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378714.m3u8` |
| 803 | Cine Drama | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378715.m3u8` |
| 804 | Cine Romance | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378716.m3u8` |
| 805 | Cine Sucessos | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378717.m3u8` |
| 806 | CL : Ruidos TV HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584067.m3u8` |
| 807 | CL : TV5 Linares HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584068.m3u8` |
| 808 | CLEO E CUQUIN | Outros | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169300.ts` |
| 809 | CO : Mundo MAS HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584069.m3u8` |
| 810 | CO: CALI TV HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584058.m3u8` |
| 811 | CO: Canal 1 (movil) HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584019.m3u8` |
| 812 | CO: Canal 1 HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584021.m3u8` |
| 813 | CO: Canal Mundo + HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584053.m3u8` |
| 814 | CO: Canal TRO HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584059.m3u8` |
| 815 | CO: Caracol FULL HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584024.m3u8` |
| 816 | CO: Caracol INT HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584025.m3u8` |
| 817 | CO: Caracol SD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584022.m3u8` |
| 818 | CO: EL Gourmet HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584066.m3u8` |
| 819 | CO: Farra Music HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584063.m3u8` |
| 820 | CO: RCN HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584026.m3u8` |
| 821 | CO: Señal Colombia SD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584047.m3u8` |
| 822 | CO: Telepacifico HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584051.m3u8` |
| 823 | CO: Trece (movil) HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584055.m3u8` |
| 824 | CO: WIN Sport HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584017.m3u8` |
| 825 | CO: WIN Sports + HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584018.m3u8` |
| 826 | COELHO RICOCHETE | Outros | h264 | 480 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169302.ts` |
| 827 | CORRIDA MALUCA | Outros | h264 | 288 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169303.ts` |
| 828 | CR: Telesur HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583888.m3u8` |
| 829 | CULTURA PA | Outros | h264 | 480 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/21022.ts` |
| 830 | D.P.A. FAST HD | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956047` |
| 831 | DESIMPEDIDOS HD | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956050` |
| 832 | Desimpedidos TV 01 (Eventos) | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4615922.m3u8` |
| 833 | Desimpedidos TV 02 (Eventos) | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4615921.m3u8` |
| 834 | Dismar TV | PY | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378720.m3u8` |
| 835 | DR : Telefuturo 23 HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583893.m3u8` |
| 836 | DR: Microvision 10 HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583889.m3u8` |
| 837 | DR: Romana TV 42 HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583890.m3u8` |
| 838 | DR: Super TV 55 HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583891.m3u8` |
| 839 | DRAGON BALL 1 | Outros | h264 | 234 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169224.ts` |
| 840 | DRAGON BALL Z | Outros | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169226.ts` |
| 841 | DreamWorks Channel Latin America Brazil (720p) | Outros | h264 | 480 | iptv-org BR | `https://cdn-6.nxplay.com.br/DREAMWORKS/index.m3u8` |
| 842 | DUCK TALES OS CAÇADORES DE AVENTURAS | Outros | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169307.ts` |
| 843 | EC: CANAL UNO | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378650.m3u8` |
| 844 | EC: CANELA TV | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378651.m3u8` |
| 845 | EC: ECUADOR TV | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378652.m3u8` |
| 846 | EC: ECUAVISA | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378653.m3u8` |
| 847 | EC: GAMA TV | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378658.m3u8` |
| 848 | EC: GAMAVISION | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378654.m3u8` |
| 849 | EC: GOL TV | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378660.m3u8` |
| 850 | EC: RTS | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378661.m3u8` |
| 851 | EC: TELE AMAZONAS | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378657.m3u8` |
| 852 | EC: TVC | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378659.m3u8` |
| 853 | Estacion Cristal | PY | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378721.m3u8` |
| 854 | Filmes Ação | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378718.m3u8` |
| 855 | FlamengoTV | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/5005859.m3u8` |
| 856 | Flograppling: BJJ 01 (Eventos) | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4615920.m3u8` |
| 857 | Flograppling: BJJ 02 (Eventos) | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4615919.m3u8` |
| 858 | Flograppling: BJJ 03 (Eventos) | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4615918.m3u8` |
| 859 | FUTURA FHD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1783968.m3u8` |
| 860 | Geekdot (720p) | Outros | h264 | 720 | iptv-org BR | `https://stream.ichibantv.com:3764/hybrid/play.m3u8` |
| 861 | GOAT 1 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2294439.m3u8` |
| 862 | GOAT 3 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2294441.m3u8` |
| 863 | GOAT 4 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2294442.m3u8` |
| 864 | GOAT 5 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2294443.m3u8` |
| 865 | Guia de Canais | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378711.m3u8` |
| 866 | Jogos do Dia | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2152194.m3u8` |
| 867 | Kings League Brasil 01 (Eventos) | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4595267.m3u8` |
| 868 | Kings League Brasil 02 (Eventos) | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4595268.m3u8` |
| 869 | Kings League Brasil 03 (Eventos) | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4595269.m3u8` |
| 870 | LA : TEN Canal 10 HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583895.m3u8` |
| 871 | LA :telesur SD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583896.m3u8` |
| 872 | LA: ATB HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583897.m3u8` |
| 873 | LA: Azteca 7 HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583879.m3u8` |
| 874 | LA: Cableonda Sports HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583878.m3u8` |
| 875 | LA: Canal DE LAS Estrellas. HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583860.m3u8` |
| 876 | LAtin-c: America TV HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583886.m3u8` |
| 877 | LT: VTV HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583855.m3u8` |
| 878 | LT: VTV PLUS HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583856.m3u8` |
| 879 | MALHAÇÃO FAST HD | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956046` |
| 880 | MANUAL DO MUNDO HD | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956049` |
| 881 | MEgaTV HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583876.m3u8` |
| 882 | Mi TV | PY | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378724.m3u8` |
| 883 | MX | AZ Cinema HD (J) | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583913.m3u8` |
| 884 | MX | AZ Clic! HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583923.m3u8` |
| 885 | MX | AZ Corazon SD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583924.m3u8` |
| 886 | MX | Azteca Mundo HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583939.m3u8` |
| 887 | MX | Bitme SD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583929.m3u8` |
| 888 | MX | FORO TV HD @ | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583916.m3u8` |
| 889 | MX | Multimedios Monterrey HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583940.m3u8` |
| 890 | MX | Multimedios SD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583938.m3u8` |
| 891 | MX | Teleformula HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583934.m3u8` |
| 892 | MX | Televisa Puebla HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583914.m3u8` |
| 893 | MX: Distrito Comedia HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583962.m3u8` |
| 894 | MX: Garage TV HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583963.m3u8` |
| 895 | MX: HOLA TV HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583967.m3u8` |
| 896 | MX: LAS Estrellas HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583949.m3u8` |
| 897 | MX: Multimedios Laguna HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583941.m3u8` |
| 898 | MX: NICK SD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583956.m3u8` |
| 899 | MX: Telehit PLUS HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583945.m3u8` |
| 900 | MX: Tlnovelas HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583964.m3u8` |
| 901 | MX: TUDN HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583907.m3u8` |
| 902 | MX: TV4 Noticias HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583948.m3u8` |
| 903 | MX: TVC Deportes HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583954.m3u8` |
| 904 | MX: Unicable HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583965.m3u8` |
| 905 | Naruto 24h | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378712.m3u8` |
| 906 | Naruto Brazil | Outros | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5f6df5a173d7340007c559f7.m3u8` |
| 907 | NBA LEAGUE PASS 01 HD | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922629.m3u8` |
| 908 | NBA LEAGUE PASS 02 HD | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922630.m3u8` |
| 909 | NBA LEAGUE PASS 03 HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922631.m3u8` |
| 910 | NBA LEAGUE PASS 04 HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922632.m3u8` |
| 911 | NBA LEAGUE PASS 05 HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922633.m3u8` |
| 912 | NBA LEAGUE PASS 06 HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922634.m3u8` |
| 913 | NBA LEAGUE PASS 07 HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922635.m3u8` |
| 914 | NBA LEAGUE PASS 08 HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1781253.m3u8` |
| 915 | NBA LEAGUE PASS 09 HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1783978.m3u8` |
| 916 | NBA LEAGUE PASS 10 HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1781255.m3u8` |
| 917 | One Piece BR | Outros | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-624b1c8d4321e200073ee421.m3u8` |
| 918 | Play TV Horse | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2302360.m3u8` |
| 919 | Pluto TV Anime | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378713.m3u8` |
| 920 | Pluto TV Anime Acao | Outros | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-604b79c558393100078faeef.m3u8` |
| 921 | Pluto TV Anime BR | Outros | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5f12136385bccc00070142ed.m3u8` |
| 922 | Pluto TV Historia (United States) | Outros | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5f1ef1a8cec6be00072a7ac9.m3u8` |
| 923 | PR | WAPA HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583899.m3u8` |
| 924 | PREMIUM 09 | Outros | h264 | 576 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169318.ts` |
| 925 | PRIME VIDEO JOGO 1 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922626.m3u8` |
| 926 | PRIME VIDEO JOGO 2 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922625.m3u8` |
| 927 | PRIME VIDEO JOGO 3 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922624.m3u8` |
| 928 | PRIME VIDEO JOGO 4 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922623.m3u8` |
| 929 | RBS CAXIAS HD | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/446619.m3u8` |
| 930 | RCC TV | PY | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378725.m3u8` |
| 931 | RECEITAS FAST HD | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956045` |
| 932 | REDE CNT HD | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956218` |
| 933 | Rede Familia (720p) | Outros | h264 | 720 | iptv-org BR | `http://186.219.52.187/rede_familia/index.m3u8` |
| 934 | SEXTREME FHD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176613.m3u8` |
| 935 | SEXY HOT FHD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176616.m3u8` |
| 936 | SIC TV (720p) | Outros | h264 | 1080 | iptv-org BR | `https://parecisfmlive.brasilstream.com.br/hls/parecisfmlive/index.m3u8` |
| 937 | Somos Del Este TV | PY | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378726.m3u8` |
| 938 | SportyNet 1 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1109256.m3u8` |
| 939 | SportyNet 2 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1109257.m3u8` |
| 940 | SportyNet 3 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1109258.m3u8` |
| 941 | SportyNet 4 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1109259.m3u8` |
| 942 | Suceso TV | PY | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378727.m3u8` |
| 943 | Tastemade Brasil (720p) | Outros | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5fd1419a3b4f4b000773ba85.m3u8` |
| 944 | Tokusato | Outros | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5ff609de50ab210008025c1b.m3u8` |
| 945 | Trace Toca (1080p) | Outros | h264 | 720 | iptv-org PT | `https://channels.trace.plus/Traceprod/TOCA_hd/index.m3u8` |
| 946 | Trace Urban HD (1080p) | Outros | h264 | 720 | iptv-org PT | `https://channels.trace.plus/Traceprod/URBAN_FR_hd/index.m3u8` |
| 947 | TV A Critica (1080p) | Outros | h264 | 1080 | iptv-org BR | `https://cdn.live.br1.jmvstream.com/w/LVW-20715/LVW20715_50E3x2MCm2/playlist.m3u8` |
| 948 | TV ARATU HD | Outros | h264 | 1080 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956217` |
| 949 | TV BRASIL FHD | Outros | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/43030.ts` |
| 950 | TV CAMARA FHD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2295403.m3u8` |
| 951 | TV Cancao Nova (720p) | Outros | h264 | 720 | iptv-org BR | `http://170.83.16.50/CANCAO_NOVA/index.m3u8` |
| 952 | TV Cidade Verde Cuiaba | Outros | h264 | 720 | iptv-org BR | `https://televisaocidadeverde.brasilstream.com.br/hls/televisaocidadeverde/index.m3u8` |
| 953 | Tv Cidade Verde Picos FHD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2150673.m3u8` |
| 954 | TV Clube (720p) | Outros | h264 | 720 | iptv-org BR | `https://5c483b9d1019c.streamlock.net/8186/8186/playlist.m3u8` |
| 955 | TV DIÁRIO HD | Outros | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/69243.ts` |
| 956 | TV Gazeta (720p) | Outros | h264 | 1080 | iptv-org BR | `http://186.219.52.187/gazeta/index.m3u8` |
| 957 | TV GAZETA SP FHD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1796220.m3u8` |
| 958 | TV Guara (720p) [Not 24/7] | Outros | h264 | 720 | iptv-org BR | `https://video02.logicahost.com.br/tvguara23/tvguara23/playlist.m3u8` |
| 959 | TV Guarapari (720p) | Outros | h264 | 1080 | iptv-org BR | `https://video.welltecnologia.com.br/tvguarapari/tvguarapari/playlist.m3u8` |
| 960 | TV Justica (720p) | Outros | h264 | 720 | iptv-org BR | `http://170.83.16.50/TV_JUSTICA/index.m3u8` |
| 961 | TV JUSTIÇA HD | Outros | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956225` |
| 962 | TV PAMPA HD | Outros | h264 | 1080 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956209` |
| 963 | TV PAMPA RS FHD | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1783958.m3u8` |
| 964 | TV Santa Cruz Bahia HD | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/113042.m3u8` |
| 965 | TV Senado (Brazil) (720p) | Outros | h264 | 720 | iptv-org BR | `http://170.83.16.50/TV_SENADO/index.m3u8` |
| 966 | TV SENADO FHD | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2295400.m3u8` |
| 967 | TV Vila Real (720p) | Outros | h264 | 1080 | iptv-org BR | `https://cdn.jmvstream.com/w/LVW-10841/LVW10841_mT77z9o2cP/playlist.m3u8` |
| 968 | TVE Bahia (1080p) | Outros | h264 | 1080 | iptv-org BR | `http://streaming.procergs.com.br:1935/tve/stve/playlist.m3u8` |
| 969 | TVE FHD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300991.m3u8` |
| 970 | UFC FIGHT 03 | Outros | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/2403507.ts` |
| 971 | UFC FIGHT PASS | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1620234.m3u8` |
| 972 | UFC FIGHT PASS 2 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1738972.m3u8` |
| 973 | UFC FIGHT PASS 3 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1738973.m3u8` |
| 974 | UNivision HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583877.m3u8` |
| 975 | US: AFV! HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583487.m3u8` |
| 976 | US: Alternative HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583485.m3u8` |
| 977 | US: Atlanta Channel HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583488.m3u8` |
| 978 | US: AXS HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583489.m3u8` |
| 979 | US: BBC ONE HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583490.m3u8` |
| 980 | US: BIG LIFE TV HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583491.m3u8` |
| 981 | US: Bounce TV HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583492.m3u8` |
| 982 | US: Buzzr HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583493.m3u8` |
| 983 | US: Cheddar HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583494.m3u8` |
| 984 | US: CTN FHD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583496.m3u8` |
| 985 | US: Ditty TV HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583500.m3u8` |
| 986 | US: E! Entertainment HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583502.m3u8` |
| 987 | US: FOLK TV HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583507.m3u8` |
| 988 | US: FUSE HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583505.m3u8` |
| 989 | US: Fusion HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583506.m3u8` |
| 990 | US: FYI HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583509.m3u8` |
| 991 | US: GAME SHOW Network HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583510.m3u8` |
| 992 | US: HLN HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583511.m3u8` |
| 993 | US: HSN HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583512.m3u8` |
| 994 | US: LAFF TV | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583483.m3u8` |
| 995 | US: MavTV HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583513.m3u8` |
| 996 | US: ME TV HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583514.m3u8` |
| 997 | US: NFL Network 1 HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583673.m3u8` |
| 998 | US: OWN HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583515.m3u8` |
| 999 | US: Oxygen EAST HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583516.m3u8` |
| 1000 | US: Oxygen WEST HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583517.m3u8` |
| 1001 | US: QVC 2 HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583518.m3u8` |
| 1002 | US: Reelz HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583520.m3u8` |
| 1003 | US: Revolt HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583519.m3u8` |
| 1004 | US: RFD TV HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583521.m3u8` |
| 1005 | US: Smithsonian Channel WEST HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583522.m3u8` |
| 1006 | US: SYFY HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583523.m3u8` |
| 1007 | US: Tastemade HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583524.m3u8` |
| 1008 | US: TV ONE HD | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583536.m3u8` |
| 1009 | WOOHOO HD | Outros | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/9224.ts` |
| 1010 | XXX +18: 40 Something Mag | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621998.m3u8` |
| 1011 | XXX +18: Agtha Santos | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621997.m3u8` |
| 1012 | XXX +18: Alice Thunder | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621996.m3u8` |
| 1013 | XXX +18: AnalMom | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621995.m3u8` |
| 1014 | XXX +18: AnalVids | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621994.m3u8` |
| 1015 | XXX +18: Aria Banks | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621993.m3u8` |
| 1016 | XXX +18: Asian Girls | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621992.m3u8` |
| 1017 | XXX +18: Athena Palomino | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621991.m3u8` |
| 1018 | XXX +18: Bang Bros | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621989.m3u8` |
| 1019 | XXX +18: Banzai Hentai Legendado | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621988.m3u8` |
| 1020 | XXX +18: Bella da Semana | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621987.m3u8` |
| 1021 | XXX +18: Bound Gang Bangs | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621986.m3u8` |
| 1022 | XXX +18: Brasil Bimbos | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621985.m3u8` |
| 1023 | XXX +18: Brazzers | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621984.m3u8` |
| 1024 | XXX +18: Callie Murphy | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621983.m3u8` |
| 1025 | XXX +18: Cassiana Costa | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621982.m3u8` |
| 1026 | XXX +18: Chantal Danielle | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621981.m3u8` |
| 1027 | XXX +18: Coroas | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621980.m3u8` |
| 1028 | XXX +18: Cospuri | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621979.m3u8` |
| 1029 | XXX +18: Creampie Angels | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621978.m3u8` |
| 1030 | XXX +18: Crystina Rossi | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621977.m3u8` |
| 1031 | XXX +18: Cum Clinic | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621976.m3u8` |
| 1032 | XXX +18: CumpSters | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621975.m3u8` |
| 1033 | XXX +18: Deep Lush | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621974.m3u8` |
| 1034 | XXX +18: Dolly Dyson | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621973.m3u8` |
| 1035 | XXX +18: Dorcel Club | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621972.m3u8` |
| 1036 | XXX +18: Dorcel Russian Institute | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621971.m3u8` |
| 1037 | XXX +18: Ellie Idol | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621969.m3u8` |
| 1038 | XXX +18: Evolved Fights Wrestling | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621968.m3u8` |
| 1039 | XXX +18: Fake Hub | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621967.m3u8` |
| 1040 | XXX +18: Familia Sacana | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621966.m3u8` |
| 1041 | XXX +18: Felicity Feline | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621965.m3u8` |
| 1042 | XXX +18: Fellatio Japan | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621964.m3u8` |
| 1043 | XXX +18: Fighting Dolls | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621963.m3u8` |
| 1044 | XXX +18: First Glory Hole 2025 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621962.m3u8` |
| 1045 | XXX +18: Gabbie Carter | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621961.m3u8` |
| 1046 | XXX +18: Gangbang Creampie | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621960.m3u8` |
| 1047 | XXX +18: Gay | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621959.m3u8` |
| 1048 | XXX +18: Giovanna Talamini | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621958.m3u8` |
| 1049 | XXX +18: Gulliana Alexis | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621957.m3u8` |
| 1050 | XXX +18: Hazel Moore | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621956.m3u8` |
| 1051 | XXX +18: Hentai Pros | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621954.m3u8` |
| 1052 | XXX +18: Hentaied | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621955.m3u8` |
| 1053 | XXX +18: Honey Trans | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621953.m3u8` |
| 1054 | XXX +18: iLovePOV | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621952.m3u8` |
| 1055 | XXX +18: Incesto | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621951.m3u8` |
| 1056 | XXX +18: JAV | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621950.m3u8` |
| 1057 | XXX +18: JAV Affair | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621949.m3u8` |
| 1058 | XXX +18: JAV Big Tits | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621948.m3u8` |
| 1059 | XXX +18: JAV Cosplay | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621947.m3u8` |
| 1060 | XXX +18: JAV Milf | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621946.m3u8` |
| 1061 | XXX +18: Jenna Clove | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621945.m3u8` |
| 1062 | XXX +18: Knotty Natasha | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621944.m3u8` |
| 1063 | XXX +18: Latina Team | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621943.m3u8` |
| 1064 | XXX +18: Lesbicas | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621942.m3u8` |
| 1065 | XXX +18: Lets Post It 2 | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621939.m3u8` |
| 1066 | XXX +18: LetsDoeIt | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621941.m3u8` |
| 1067 | XXX +18: Lil Daffy | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621938.m3u8` |
| 1068 | XXX +18: Lilith Liber | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621937.m3u8` |
| 1069 | XXX +18: Liz Ocean | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621936.m3u8` |
| 1070 | XXX +18: Loiras | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621935.m3u8` |
| 1071 | XXX +18: Magrinhas | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621934.m3u8` |
| 1072 | XXX +18: Mature4K | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621933.m3u8` |
| 1073 | XXX +18: Melhor do OnlyFans | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621887.m3u8` |
| 1074 | XXX +18: MetArt | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621932.m3u8` |
| 1075 | XXX +18: Mia River | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621931.m3u8` |
| 1076 | XXX +18: Mila Marx | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621930.m3u8` |
| 1077 | XXX +18: Missax | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621929.m3u8` |
| 1078 | XXX +18: Mofos | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621928.m3u8` |
| 1079 | XXX +18: Mommys Girl | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621927.m3u8` |
| 1080 | XXX +18: Mona Wales | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621926.m3u8` |
| 1081 | XXX +18: Morenas | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621925.m3u8` |
| 1082 | XXX +18: Naughty Midwest Girls | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621924.m3u8` |
| 1083 | XXX +18: Novinhas | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621923.m3u8` |
| 1084 | XXX +18: Nubile Films | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621922.m3u8` |
| 1085 | XXX +18: Old Goes Young | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621921.m3u8` |
| 1086 | XXX +18: OnlyFans Trans: Chantall18 | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621861.m3u8` |
| 1087 | XXX +18: OnlyFans: Ahjaponesa | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621886.m3u8` |
| 1088 | XXX +18: OnlyFans: Anastasia xxx | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621885.m3u8` |
| 1089 | XXX +18: OnlyFans: Andressa Urach | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621884.m3u8` |
| 1090 | XXX +18: OnlyFans: Babi Palomas | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621883.m3u8` |
| 1091 | XXX +18: OnlyFans: BellaDoll | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621882.m3u8` |
| 1092 | XXX +18: OnlyFans: Bombenblondie | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621881.m3u8` |
| 1093 | XXX +18: OnlyFans: Candy Cameltoe | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621880.m3u8` |
| 1094 | XXX +18: OnlyFans: Cherry Apricot | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621879.m3u8` |
| 1095 | XXX +18: OnlyFans: Edenaprincesa | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621878.m3u8` |
| 1096 | XXX +18: OnlyFans: Elly & Nick | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621877.m3u8` |
| 1097 | XXX +18: OnlyFans: Gracewearslace | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621876.m3u8` |
| 1098 | XXX +18: OnlyFans: Gracyanne Barbosa | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621875.m3u8` |
| 1099 | XXX +18: OnlyFans: Haley Reed | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621874.m3u8` |
| 1100 | XXX +18: OnlyFans: Ivana Montana | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621873.m3u8` |
| 1101 | XXX +18: OnlyFans: Kleshko | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621872.m3u8` |
| 1102 | XXX +18: OnlyFans: Lis Del Castilho @lismodel | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621870.m3u8` |
| 1103 | XXX +18: OnlyFans: Maria Julia @fadinhamaju | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621869.m3u8` |
| 1104 | XXX +18: OnlyFans: MazCrystal | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621868.m3u8` |
| 1105 | XXX +18: OnlyFans: Mislene Sa | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621867.m3u8` |
| 1106 | XXX +18: OnlyFans: Nofacemom | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621866.m3u8` |
| 1107 | XXX +18: OnlyFans: Patricia Tarka | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621865.m3u8` |
| 1108 | XXX +18: OnlyFans: Princess Iggy | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621864.m3u8` |
| 1109 | XXX +18: OnlyFans: Rylie Rowan | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621863.m3u8` |
| 1110 | XXX +18: Parasited | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621920.m3u8` |
| 1111 | XXX +18: Pegadinhas Picantes | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621919.m3u8` |
| 1112 | XXX +18: Peludas | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621918.m3u8` |
| 1113 | XXX +18: Polly Yangs | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621917.m3u8` |
| 1114 | XXX +18: Porn Force | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621916.m3u8` |
| 1115 | XXX +18: Porn Mega Load | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621913.m3u8` |
| 1116 | XXX +18: PornHub | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621915.m3u8` |
| 1117 | XXX +18: PornHub - Heloisa Hotwife | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621914.m3u8` |
| 1118 | XXX +18: Porno com Legenda HD | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621911.m3u8` |
| 1119 | XXX +18: Privacy - Bella Ruiva @bellaruiva (2026) | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621894.m3u8` |
| 1120 | XXX +18: Privacy: Kah Dantas @contakah (2025/26) | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621893.m3u8` |
| 1121 | XXX +18: Privacy: Martina Oliver @martinaolvr | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621892.m3u8` |
| 1122 | XXX +18: Privacy: Mc Mirella | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621891.m3u8` |
| 1123 | XXX +18: Privacy: Tassi Araujo | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621890.m3u8` |
| 1124 | XXX +18: Privacy: Wine Flame | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621889.m3u8` |
| 1125 | XXX +18: Privacy: Yasmin Avila | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621888.m3u8` |
| 1126 | XXX +18: Reality Kings | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621910.m3u8` |
| 1127 | XXX +18: Ricki White | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621909.m3u8` |
| 1128 | XXX +18: Ruivas | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621908.m3u8` |
| 1129 | XXX +18: Sophia Lux | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621907.m3u8` |
| 1130 | XXX +18: Sunny Leone | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621906.m3u8` |
| 1131 | XXX +18: Tequileiras do Funk | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621905.m3u8` |
| 1132 | XXX +18: Trans e mulheres | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621904.m3u8` |
| 1133 | XXX +18: Trans TS Seduction | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621901.m3u8` |
| 1134 | XXX +18: Trans: TSPussyHunters | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621902.m3u8` |
| 1135 | XXX +18: True Amateurs | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621900.m3u8` |
| 1136 | XXX +18: Valentina Ricci | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621899.m3u8` |
| 1137 | XXX +18: Vampired | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621898.m3u8` |
| 1138 | XXX +18: Venus | Outros | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621897.m3u8` |
| 1139 | XXX +18: Voodooed | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621896.m3u8` |
| 1140 | XXX +18: Wrestling | Outros | h264 | 360 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621895.m3u8` |
| 1141 | XXX Anal | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176535.m3u8` |
| 1142 | XXX Big Ass | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176522.m3u8` |
| 1143 | XXX Big Dick | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176518.m3u8` |
| 1144 | XXX Big Tits | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176519.m3u8` |
| 1145 | XXX Blonde | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176538.m3u8` |
| 1146 | XXX Blowjob | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176526.m3u8` |
| 1147 | XXX Brunette | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176537.m3u8` |
| 1148 | XXX Compilation | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176536.m3u8` |
| 1149 | XXX Cuckold | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176529.m3u8` |
| 1150 | XXX Fetish | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176520.m3u8` |
| 1151 | XXX Gangbang | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176534.m3u8` |
| 1152 | XXX Hardcore | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176528.m3u8` |
| 1153 | XXX Interracial | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176523.m3u8` |
| 1154 | XXX Latina | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176524.m3u8` |
| 1155 | XXX Lesbian | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176532.m3u8` |
| 1156 | XXX Live Cams | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176516.m3u8` |
| 1157 | XXX MILF | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176517.m3u8` |
| 1158 | XXX POV | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176525.m3u8` |
| 1159 | XXX Rough | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176533.m3u8` |
| 1160 | XXX Russian | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176531.m3u8` |
| 1161 | XXX Teen | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176527.m3u8` |
| 1162 | XXX Threesome | Outros | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176530.m3u8` |
| 1163 | ⭐⭐⭐ Entertainment ⭐⭐⭐ | Outros | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583484.m3u8` |
| 1164 | GLOBO AMAZÔNICA CRUZEIRO ACRE H.265 | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168962.ts` |
| 1165 | GLOBO BAHIA VDC H.265 | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168964.ts` |
| 1166 | GLOBO CACOAL H.265 | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168965.ts` |
| 1167 | GLOBO DIVINÓPOLIS HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168969.ts` |
| 1168 | GLOBO EPTV CAMPINAS FHD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168970.ts` |
| 1169 | GLOBO INTEGRAÇÃO UBERLÂNDIA HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168974.ts` |
| 1170 | GLOBO INTER CABUGI FHD | Regionais | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168975.ts` |
| 1171 | GLOBO INTER TV COSTA BRANCA HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168980.ts` |
| 1172 | GLOBO NACIONAL FHD | Regionais | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168984.ts` |
| 1173 | GLOBO NOW | Regionais | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168985.ts` |
| 1174 | GLOBO NSC CENTRO OESTE FHD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168986.ts` |
| 1175 | GLOBO NSC TV BLUMENAU FHD | Regionais | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168990.ts` |
| 1176 | GLOBO NSC TV CRICIÚMA FHD | Regionais | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168993.ts` |
| 1177 | GLOBO RBS TV CAXIAS DO SUL HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168998.ts` |
| 1178 | GLOBO RBS TV ERECHIM HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169000.ts` |
| 1179 | GLOBO RBS TV PORTO ALEGRE FHD | Regionais | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169002.ts` |
| 1180 | GLOBO RBS TV SANTA MARIA HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169004.ts` |
| 1181 | GLOBO RBS TV SANTA ROSA HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169005.ts` |
| 1182 | GLOBO RBS TV URUGUAIANA HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169006.ts` |
| 1183 | GLOBO RPC CURITIBA FHD | Regionais | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169008.ts` |
| 1184 | GLOBO RPC GUARAPUAVA HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169012.ts` |
| 1185 | GLOBO RPC PONTA GROSSA FHD | Regionais | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169017.ts` |
| 1186 | GLOBO TV ASA BRANCA FHD | Regionais | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169026.ts` |
| 1187 | GLOBO TV BAHIA FHD | Regionais | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169027.ts` |
| 1188 | GLOBO TV CLUBE PIAUÍ FHD | Regionais | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169030.ts` |
| 1189 | GLOBO TV GAZETA ES HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169035.ts` |
| 1190 | GLOBO TV INTEGRAÇÃO ITUITABA HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169038.ts` |
| 1191 | GLOBO TV INTEGRAÇÃO JUIZ DE FORA HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169039.ts` |
| 1192 | GLOBO TV INTEGRAÇÃO JUIZ DE FORA MG FHD | Regionais | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169040.ts` |
| 1193 | GLOBO TV INTEGRAÇÃO UBERLANDIA FHD | Regionais | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169043.ts` |
| 1194 | GLOBO TV LIBERAL MARABÁ HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169049.ts` |
| 1195 | GLOBO TV LIBERAL REDENÇÃO HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169051.ts` |
| 1196 | GLOBO TV MIRANTE BALSAS HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169052.ts` |
| 1197 | GLOBO TV MIRANTE COCAIS FHD | Regionais | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169053.ts` |
| 1198 | GLOBO TV MIRANTE IMPERATRIZ HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169055.ts` |
| 1199 | GLOBO TV MIRANTE SÃO LUIS FHD | Regionais | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169056.ts` |
| 1200 | GLOBO TV MORENA CORUMBÁ HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169058.ts` |
| 1201 | GLOBO TV MORENA FHD | Regionais | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169059.ts` |
| 1202 | GLOBO TV PARAIBA HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169064.ts` |
| 1203 | GLOBO TV RECIFE FHD | Regionais | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169067.ts` |
| 1204 | GLOBO TV SERGIPE FHD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169071.ts` |
| 1205 | GLOBO TV SUBAÉ BA HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169074.ts` |
| 1206 | GLOBO TV SUDOESTE FHD | Regionais | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169075.ts` |
| 1207 | GLOBO TV SÃO FRANCISCO HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169076.ts` |
| 1208 | GLOBO TV TEM ITAPETININGA HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169077.ts` |
| 1209 | GLOBO TV TEM SOROCABA FHD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/2408947.ts` |
| 1210 | GLOBO TV TEM TAUBATÉ HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169079.ts` |
| 1211 | GLOBO TV TRIBUNA SANTOS HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169080.ts` |
| 1212 | GLOBO TV VANGUARDA TTE HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169083.ts` |
| 1213 | GLOBO TV VERDES MARES CARIRI HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169084.ts` |
| 1214 | GLOBO TV VILHENA HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169088.ts` |
| 1215 | NEWS 12 - Bronx HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583436.m3u8` |
| 1216 | NEWS 12 NEW Jersey HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583438.m3u8` |
| 1217 | SP: USA: Bally Sports NEW Orleans PLUS HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583333.m3u8` |
| 1218 | SP: USA: Nbcsn Washington HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583413.m3u8` |
| 1219 | TV DIÁRIO FORTALEZA HD | Regionais | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169089.ts` |
| 1220 | US - FOX NEW YORK HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583385.m3u8` |
| 1221 | US: ABC (wls) Chicago HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583313.m3u8` |
| 1222 | US: ABC 7 (detroit) HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583314.m3u8` |
| 1223 | US: ABC 7 (NEW York) | HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583315.m3u8` |
| 1224 | US: ABC Detroit MI WXYZ HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583317.m3u8` |
| 1225 | US: ABC Fresno HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583318.m3u8` |
| 1226 | US: ABC LOS Angeles HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583319.m3u8` |
| 1227 | US: ABC Miami HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583320.m3u8` |
| 1228 | US: ABC Philadelphia HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583321.m3u8` |
| 1229 | US: ABC ST Louis MO KDNL HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583323.m3u8` |
| 1230 | US: Atlanta NBC WXIA HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583331.m3u8` |
| 1231 | US: BALLY SPORTS WISCONSIN | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583263.m3u8` |
| 1232 | US: Boston ABC WCVB HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583330.m3u8` |
| 1233 | US: CBS Boston HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583336.m3u8` |
| 1234 | US: CBS Milwaukee HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583344.m3u8` |
| 1235 | US: CBS Philadelphia HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583345.m3u8` |
| 1236 | US: CBS Pittsburgh KDKA FHD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583346.m3u8` |
| 1237 | US: CBS Pittsburgh PA KDKA HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583347.m3u8` |
| 1238 | US: CBS Sacramento HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583349.m3u8` |
| 1239 | US: CBS SAN Antonio HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583350.m3u8` |
| 1240 | US: CBS Sport HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583343.m3u8` |
| 1241 | US: CBS ST Louis HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583351.m3u8` |
| 1242 | US: FOX 5 NEW YORK HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583352.m3u8` |
| 1243 | US: FOX Baltimore HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583353.m3u8` |
| 1244 | US: FOX Boston HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583354.m3u8` |
| 1245 | US: FOX Buffalo HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583355.m3u8` |
| 1246 | US: FOX Chicago HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583356.m3u8` |
| 1247 | US: FOX Cleveland HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583359.m3u8` |
| 1248 | US: FOX College Sports Atlantic HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583360.m3u8` |
| 1249 | US: FOX College Sports Pacific HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583361.m3u8` |
| 1250 | US: FOX Columbus HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583362.m3u8` |
| 1251 | US: FOX Dallas HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583363.m3u8` |
| 1252 | US: FOX Deportes HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583364.m3u8` |
| 1253 | US: FOX Indianapolis HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583365.m3u8` |
| 1254 | US: FOX LOS Angeles HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583366.m3u8` |
| 1255 | US: FOX Miami HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583367.m3u8` |
| 1256 | US: FOX Nashville HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583368.m3u8` |
| 1257 | US: FOX Ocala HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583369.m3u8` |
| 1258 | US: FOX Orlando HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583370.m3u8` |
| 1259 | US: FOX Philadelphia PA WTXF HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583371.m3u8` |
| 1260 | US: FOX Pittsburgh HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583372.m3u8` |
| 1261 | US: FOX SALT LAKE CITY HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583373.m3u8` |
| 1262 | US: FOX SAN Diego HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583374.m3u8` |
| 1263 | US: FOX SAN Francisco HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583375.m3u8` |
| 1264 | US: FOX Sports Detroit HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583377.m3u8` |
| 1265 | US: FOX Sports Florida HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583358.m3u8` |
| 1266 | US: FOX Sports Midwest HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583378.m3u8` |
| 1267 | US: FOX Sports OHIO HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583324.m3u8` |
| 1268 | US: FOX Sports Oklahoma HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583379.m3u8` |
| 1269 | US: FOX Sports South Carolina HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583380.m3u8` |
| 1270 | US: FOX Sports Southwest HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583381.m3u8` |
| 1271 | US: FOX Sports Tennessee HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583382.m3u8` |
| 1272 | US: FOX Sports Wisconsin HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583383.m3u8` |
| 1273 | US: FOX Tampa HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583384.m3u8` |
| 1274 | US: Global Calgary  HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583439.m3u8` |
| 1275 | US: NBC Atlanta TV FHD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583414.m3u8` |
| 1276 | US: NBC Augusta HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583390.m3u8` |
| 1277 | US: NBC Boston NEWS HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583391.m3u8` |
| 1278 | US: NBC Charlotte HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583392.m3u8` |
| 1279 | US: NBC Jacksonville HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583395.m3u8` |
| 1280 | US: NBC NEW YORK HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583396.m3u8` |
| 1281 | US: NBC Portland HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583397.m3u8` |
| 1282 | US: NBC SAN Diego HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583398.m3u8` |
| 1283 | US: NBC SAN Francisco HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583399.m3u8` |
| 1284 | US: NBC Seattle HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583400.m3u8` |
| 1285 | US: NBC Sports Boston | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583264.m3u8` |
| 1286 | US: NBC Sports Chicago HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583401.m3u8` |
| 1287 | US: NBC Sports Philadelphia PLUS HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583415.m3u8` |
| 1288 | US: NBC Tampa BAY WFLA HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583416.m3u8` |
| 1289 | US: NBC Washington HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583417.m3u8` |
| 1290 | US: Nbcsn FHD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583418.m3u8` |
| 1291 | US: Orlando ABC WFTV HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583328.m3u8` |
| 1292 | US: Orlando NBC WESH HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583402.m3u8` |
| 1293 | US: Showtime Beyond HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583420.m3u8` |
| 1294 | US: Showtime EAST HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583421.m3u8` |
| 1295 | US: Showtime Extreme HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583422.m3u8` |
| 1296 | US: Showtime Pacific & Beyond HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583423.m3u8` |
| 1297 | US: Showtime Showcase HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583424.m3u8` |
| 1298 | US: Starz EDGE FHD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583426.m3u8` |
| 1299 | US: Starz Encore Action HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583427.m3u8` |
| 1300 | US: Starz Encore Black HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583428.m3u8` |
| 1301 | US: Starz Encore Classic HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583429.m3u8` |
| 1302 | US: Starz Encore EAST HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583430.m3u8` |
| 1303 | US: Starz Encore Family HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583431.m3u8` |
| 1304 | US: Starz Encore HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583432.m3u8` |
| 1305 | US: Starz Encore Suspense HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583433.m3u8` |
| 1306 | US: Telemundo Boston HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583273.m3u8` |
| 1307 | USA | ABC 7 NEW YORK HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583329.m3u8` |
| 1308 | USA | CBS Miami HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583348.m3u8` |
| 1309 | USA | FOX Sports 1 HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583388.m3u8` |
| 1310 | USA | NBC 4 NEW YORK HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583403.m3u8` |
| 1311 | USA: ABC Columbus, OH WSYX HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583325.m3u8` |
| 1312 | USA: ABC Hartford HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583268.m3u8` |
| 1313 | USA: ABC Jacksonville HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583269.m3u8` |
| 1314 | USA: ABC NEW YORK HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583312.m3u8` |
| 1315 | USA: ABC WEST PALM Beach HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583281.m3u8` |
| 1316 | USA: CBS Columbus OH WBNS HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583326.m3u8` |
| 1317 | USA: CBS Dallas HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583337.m3u8` |
| 1318 | USA: CBS FORT Myers HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583283.m3u8` |
| 1319 | USA: CBS Greensboro HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583307.m3u8` |
| 1320 | USA: CBS Hartford HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583284.m3u8` |
| 1321 | USA: CBS NEWS Boston HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583338.m3u8` |
| 1322 | USA: CBS Orlando HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583286.m3u8` |
| 1323 | USA: CBS SAN Francisco HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583340.m3u8` |
| 1324 | USA: CBS Sports Network HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583341.m3u8` |
| 1325 | USA: CBS WEST PALM Beach HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583270.m3u8` |
| 1326 | USA: FOX Atlanta HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583287.m3u8` |
| 1327 | USA: FOX Columbus OH WTTE HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583327.m3u8` |
| 1328 | USA: FOX Hartford HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583288.m3u8` |
| 1329 | USA: FOX Jacksonville HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583289.m3u8` |
| 1330 | USA: NBC Boston HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583408.m3u8` |
| 1331 | USA: NBC Cincinnati HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583409.m3u8` |
| 1332 | USA: NBC Dallas FORT Worth HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583410.m3u8` |
| 1333 | USA: NBC FORT Myers HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583271.m3u8` |
| 1334 | USA: NBC Hartford HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583291.m3u8` |
| 1335 | USA: NBC LOS Angeles HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583411.m3u8` |
| 1336 | USA: NBC WEST PALM Beach HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583272.m3u8` |
| 1337 | USA: Nbcsn BAY AREA HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583404.m3u8` |
| 1338 | USA: Nbcsn Chicago PLUS HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583405.m3u8` |
| 1339 | USA: Nbcsn Philadelphia HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583406.m3u8` |
| 1340 | USA: Nbcsn Washington PLUS HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583407.m3u8` |
| 1341 | USA: Showtime 2 EAST FHD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583293.m3u8` |
| 1342 | USA: Showtime 2 WEST HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583294.m3u8` |
| 1343 | USA: Showtime EAST FHD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583295.m3u8` |
| 1344 | USA: Showtime Family ZONE FHD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583296.m3u8` |
| 1345 | USA: Showtime NEXT EAST HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583297.m3u8` |
| 1346 | USA: Showtime Showcase EAST FHD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583298.m3u8` |
| 1347 | USA: Showtime Women EAST HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583300.m3u8` |
| 1348 | USA: Starz Cinema EAST FHD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583301.m3u8` |
| 1349 | USA: Starz Comedy EAST FHD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583302.m3u8` |
| 1350 | USA: Starz EAST FHD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583303.m3u8` |
| 1351 | USA: Starz Kids&family EAST FHD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583305.m3u8` |
| 1352 | USA: WPIX 11 NEW YORK HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583437.m3u8` |
| 1353 | ||usa|| NBC GOLF HD | Regionais | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583412.m3u8` |
| 1354 | ADB TV (1080p) | Religiosos | h264 | 1080 | iptv-org PT | `https://live-tv.waytv.pt/adbtv/adbtv/playlist.m3u8` |
| 1355 | BOA VONTADE FHD | Religiosos | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1828788.m3u8` |
| 1356 | CANÇÃO NOVA FHD | Religiosos | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/117823.ts` |
| 1357 | Despertar TV (720p) | Religiosos | h264 | 1080 | iptv-org BR | `https://br.conectmy.com.br/DespertarTV/index.m3u8` |
| 1358 | Fonte TV | Religiosos | h264 | 720 | iptv-org BR | `https://59fb88a1b1108.streamlock.net/fonte/_definst_/fontetv/chunklist_w1224511652.m3u8` |
| 1359 | Gospel Movie TV (360p) | Religiosos | h264 | 360 | iptv-org BR | `https://stmv1.srvif.com/gospelf/gospelf/playlist.m3u8` |
| 1360 | IMPD TV Worldwide (1080p) | Religiosos | h264 | 1080 | iptv-org PT | `https://igrejamundial.nuvemplay.live/hls/stream.m3u8` |
| 1361 | Novo Tempo HD | Religiosos | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/17945.m3u8` |
| 1362 | Plenitude TV (1080p) | Religiosos | h264 | 1080 | iptv-org BR | `https://strv.painelvox.top/plenitude/plenitude/playlist.m3u8` |
| 1363 | REDE 21 HD | Religiosos | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/993838.m3u8` |
| 1364 | Rede Seculo 21 (720p) | Religiosos | h264 | 720 | iptv-org BR | `http://186.219.52.187/seculo21/index.m3u8` |
| 1365 | REDE SUPER HD | Religiosos | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/210171.ts` |
| 1366 | REDE VIDA FHD | Religiosos | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956293` |
| 1367 | RIT TV HD | Religiosos | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/113337.m3u8` |
| 1368 | TV Igreja Mundial HD | Religiosos | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2293978.m3u8` |
| 1369 | TV Maanaim (720p) [Not 24/7] | Religiosos | h264 | 1080 | iptv-org BR | `https://cpbr.appflux.com.br:2000/hls/maranatalive1/maranatalive1.m3u8` |
| 1370 | TV Padre Cicero (720p) | Religiosos | h264 | 720 | iptv-org BR | `https://video01.logicahost.com.br/tvpadrecicero/tvpadrecicero/playlist.m3u8` |
| 1371 | TV Terceiro Anjo (360p) | Religiosos | h264 | 720 | iptv-org BR | `https://streamer1.streamhost.org/salive/GMI3anjoh/playlist.m3u8` |
| 1372 | TV Universal (480p) | Religiosos | h264 | 360 | iptv-org BR | `https://644398c.ha.azioncdn.net/primary/tvuniversal_480p.sdp/playlist.m3u8` |
| 1373 | Universo TV HD | Religiosos | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1537501.m3u8` |
| 1374 | Way TV (1080p) | Religiosos | h264 | 1080 | iptv-org PT | `https://wayonecloud.b-cdn.net/waytv/waytv1/playlist.m3u8` |
| 1375 | +MaisUm (720p) | Variedades | h264 | 720 | iptv-org BR | `https://stream.ichibansys.com:3230/hybrid/play.m3u8` |
| 1376 | 24H-BATES MOTEL S01 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300114.m3u8` |
| 1377 | 24H-BATES MOTEL S03 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300116.m3u8` |
| 1378 | 24H-BATES MOTEL S04 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300117.m3u8` |
| 1379 | 24H-CAVALEIRO DOS ZODIACO SAINT SEIYA 2 TEMPORADA | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300119.m3u8` |
| 1380 | 24H-CAVALEIROS DO ZODIACO  SAGA DE POSEIDON | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300121.m3u8` |
| 1381 | 24H-CAVERNA DO DRAG | Variedades | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300123.m3u8` |
| 1382 | 24H-CHANPOLIN COLORADO | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300124.m3u8` |
| 1383 | 24H-CHAPOLIN | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300125.m3u8` |
| 1384 | 24H-CHARLIE CHAN | Variedades | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300126.m3u8` |
| 1385 | 24H-CHAVES CLASSICO S01 | Variedades | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300128.m3u8` |
| 1386 | 24H-CHAVES CLASSICO S02 | Variedades | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300129.m3u8` |
| 1387 | 24H-CHAVES CLASSICO S03 | Variedades | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300130.m3u8` |
| 1388 | 24H-CHAVES CLASSICO S04 | Variedades | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300131.m3u8` |
| 1389 | 24H-CHAVES CLASSICO S05 | Variedades | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300132.m3u8` |
| 1390 | 24H-CHAVES CLASSICO S06 | Variedades | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300133.m3u8` |
| 1391 | 24H-CHAVES CLASSICO S07 | Variedades | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300134.m3u8` |
| 1392 | 24H-DC COMICS-02 | Variedades | h264 | 800 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300136.m3u8` |
| 1393 | 24H-DC COMICS-ARROW S01 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300137.m3u8` |
| 1394 | 24H-DC COMICS-ARROW S02 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300138.m3u8` |
| 1395 | 24H-DC COMICS-ARROW S03 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300139.m3u8` |
| 1396 | 24H-DC COMICS-ARROW S04 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300140.m3u8` |
| 1397 | 24H-DC COMICS-ARROW S05 | Variedades | h264 | 718 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300141.m3u8` |
| 1398 | 24H-DC COMICS-ARROW S06 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300142.m3u8` |
| 1399 | 24H-DC COMICS-ARROW S07 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300143.m3u8` |
| 1400 | 24H-DC COMICS-LEGENDS OF TOMORROW S01 | Variedades | h264 | 718 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300147.m3u8` |
| 1401 | 24H-DC COMICS-LEGENDS OF TOMORROW S02 | Variedades | h264 | 718 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300148.m3u8` |
| 1402 | 24H-DC COMICS-LEGENDS OF TOMORROW S03 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300149.m3u8` |
| 1403 | 24H-DC COMICS-LEGENDS OF TOMORROW S04 | Variedades | h264 | 718 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300150.m3u8` |
| 1404 | 24H-DC COMICS-LEGENDS OF TOMORROW S05 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300151.m3u8` |
| 1405 | 24H-DC COMICS-RAIO NEGRO S02 | Variedades | h264 | 718 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300156.m3u8` |
| 1406 | 24H-DC COMICS-RAIO NEGRO S03 | Variedades | h264 | 1072 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300157.m3u8` |
| 1407 | 24H-DC COMICS-THE FLASH S01 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300158.m3u8` |
| 1408 | 24H-DC COMICS-THE FLASH S02 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300159.m3u8` |
| 1409 | 24H-DC COMICS-THE FLASH S03 | Variedades | h264 | 718 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300160.m3u8` |
| 1410 | 24H-DC COMICS-THE FLASH S04 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300161.m3u8` |
| 1411 | 24H-DC COMICS-THE FLASH S05 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300162.m3u8` |
| 1412 | 24H-DC COMICS-THE FLASH S07 | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300164.m3u8` |
| 1413 | 24H-DE FERIAS COM O EX S01 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300168.m3u8` |
| 1414 | 24H-DOIS HOMENS E MEIO S01 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300169.m3u8` |
| 1415 | 24H-DOIS HOMENS E MEIO S02 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300170.m3u8` |
| 1416 | 24H-DOIS HOMENS E MEIO S03 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300171.m3u8` |
| 1417 | 24H-DOIS HOMENS E MEIO S04 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300172.m3u8` |
| 1418 | 24H-DOIS HOMENS E MEIO S05 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300173.m3u8` |
| 1419 | 24H-DOIS HOMENS E MEIO S06 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300174.m3u8` |
| 1420 | 24H-DOIS HOMENS E MEIO S07 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300175.m3u8` |
| 1421 | 24H-DOIS HOMENS E MEIO S08 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300176.m3u8` |
| 1422 | 24H-DOIS HOMENS E MEIO S09 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300177.m3u8` |
| 1423 | 24H-DOIS HOMENS E MEIO S10 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300178.m3u8` |
| 1424 | 24H-DOIS HOMENS E MEIO S11 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300179.m3u8` |
| 1425 | 24H-DOIS HOMENS E MEIO S12 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300180.m3u8` |
| 1426 | 24H-FRIENDS S01 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300189.m3u8` |
| 1427 | 24H-FRIENDS S02 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300190.m3u8` |
| 1428 | 24H-FRIENDS S03 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300191.m3u8` |
| 1429 | 24H-FRIENDS S04 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300192.m3u8` |
| 1430 | 24H-FRIENDS S05 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300193.m3u8` |
| 1431 | 24H-FRIENDS S06 | Variedades | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300194.m3u8` |
| 1432 | 24H-FRIENDS S09 | Variedades | h264 | 368 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300197.m3u8` |
| 1433 | 24H-FRIENDS S10 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300198.m3u8` |
| 1434 | 24H-GAME OF THRONES S01 | Variedades | h264 | 352 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300199.m3u8` |
| 1435 | 24H-GAME OF THRONES S03 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300201.m3u8` |
| 1436 | 24H-GAME OF THRONES S05 | Variedades | h264 | 718 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300203.m3u8` |
| 1437 | 24H-GAME OF THRONES S06 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300204.m3u8` |
| 1438 | 24H-GAME OF THRONES S07 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300205.m3u8` |
| 1439 | 24H-GAME OF THRONES S08 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300206.m3u8` |
| 1440 | 24H-ICARLY S02 | Variedades | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300208.m3u8` |
| 1441 | 24H-ICARLY S05 | Variedades | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300211.m3u8` |
| 1442 | 24H-ICARLY S06 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300212.m3u8` |
| 1443 | 24H-NARCOS S01 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300214.m3u8` |
| 1444 | 24H-RICK E MORTY 2 TEMPORADA | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300218.m3u8` |
| 1445 | 24H-RICK E MORTY 3 TEMPORADA | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300219.m3u8` |
| 1446 | 24H-SMALLVILLE S02 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300222.m3u8` |
| 1447 | 24H-SMALLVILLE S04 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300224.m3u8` |
| 1448 | 24H-SMALLVILLE S06 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300226.m3u8` |
| 1449 | 24H-SMALLVILLE S07 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300227.m3u8` |
| 1450 | 24H-SMALLVILLE S08 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300228.m3u8` |
| 1451 | 24H-SMALLVILLE S09 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300229.m3u8` |
| 1452 | 24H-SMALLVILLE S10 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300230.m3u8` |
| 1453 | 24H-SOBRENATURAL S01 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300231.m3u8` |
| 1454 | 24H-SOBRENATURAL S02 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300232.m3u8` |
| 1455 | 24H-SOBRENATURAL S03 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300233.m3u8` |
| 1456 | 24H-SOBRENATURAL S04 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300234.m3u8` |
| 1457 | 24H-SOBRENATURAL S05 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300235.m3u8` |
| 1458 | 24H-SOBRENATURAL S06 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300236.m3u8` |
| 1459 | 24H-SOBRENATURAL S07 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300237.m3u8` |
| 1460 | 24H-SOBRENATURAL S08 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300238.m3u8` |
| 1461 | 24H-SOBRENATURAL S09 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300239.m3u8` |
| 1462 | 24H-SOBRENATURAL S10 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300240.m3u8` |
| 1463 | 24H-SOBRENATURAL S11 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300241.m3u8` |
| 1464 | 24H-SOBRENATURAL S13 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300243.m3u8` |
| 1465 | 24H-SOBRENATURAL S14 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300244.m3u8` |
| 1466 | 24H-SOUTH PARK | Variedades | h264 | 472 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300245.m3u8` |
| 1467 | 24H-SOUTH PARK ESPECIAL | Variedades | h264 | 352 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300246.m3u8` |
| 1468 | 24H-SOUTH PARK S01 | Variedades | h264 | 380 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300247.m3u8` |
| 1469 | 24H-SOUTH PARK S02 | Variedades | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300248.m3u8` |
| 1470 | 24H-SOUTH PARK S03 | Variedades | h264 | 288 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300249.m3u8` |
| 1471 | 24H-SOUTH PARK S04 | Variedades | h264 | 288 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300250.m3u8` |
| 1472 | 24H-SOUTH PARK S06 | Variedades | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300252.m3u8` |
| 1473 | 24H-SOUTH PARK S07 | Variedades | h264 | 576 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300253.m3u8` |
| 1474 | 24H-SOUTH PARK S08 | Variedades | h264 | 392 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300254.m3u8` |
| 1475 | 24H-SOUTH PARK S09 | Variedades | h264 | 528 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300255.m3u8` |
| 1476 | 24H-SOUTH PARK S10 | Variedades | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300256.m3u8` |
| 1477 | 24H-SOUTH PARK S11 | Variedades | h264 | 240 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300257.m3u8` |
| 1478 | 24H-SOUTH PARK S12 | Variedades | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300258.m3u8` |
| 1479 | 24H-SOUTH PARK S13 | Variedades | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300259.m3u8` |
| 1480 | 24H-SOUTH PARK S14 | Variedades | h264 | 288 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300260.m3u8` |
| 1481 | 24H-SOUTH PARK S17 | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300263.m3u8` |
| 1482 | 24H-SOUTH PARK S18 | Variedades | h264 | 718 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300264.m3u8` |
| 1483 | 24H-SOUTH PARK S20 | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300266.m3u8` |
| 1484 | 24H-THE BIG BANG THEORY S02 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300268.m3u8` |
| 1485 | 24H-THE BIG BANG THEORY S03 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300269.m3u8` |
| 1486 | 24H-THE BIG BANG THEORY S04 | Variedades | h264 | 352 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300270.m3u8` |
| 1487 | 24H-THE BIG BANG THEORY S05 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300271.m3u8` |
| 1488 | 24H-THE BIG BANG THEORY S06 | Variedades | h264 | 352 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300272.m3u8` |
| 1489 | 24H-THE BIG BANG THEORY S07 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300273.m3u8` |
| 1490 | 24H-THE BIG BANG THEORY S08 | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300274.m3u8` |
| 1491 | 24H-THE BIG BANG THEORY S09 | Variedades | h264 | 718 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300275.m3u8` |
| 1492 | 24H-TODO MUNDO ODEIA O CRIS S01 | Variedades | h264 | 352 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300276.m3u8` |
| 1493 | 24H-TODO MUNDO ODEIA O CRIS S02 | Variedades | h264 | 352 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300277.m3u8` |
| 1494 | 24H-TODO MUNDO ODEIA O CRIS S03 | Variedades | h264 | 352 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300278.m3u8` |
| 1495 | 24H-TODO MUNDO ODEIA O CRIS S04 | Variedades | h264 | 540 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300279.m3u8` |
| 1496 | 24H-UM MALUCO NO PEDA S01 | Variedades | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300280.m3u8` |
| 1497 | 24H-UM MALUCO NO PEDA S02 | Variedades | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300281.m3u8` |
| 1498 | 24H-UM MALUCO NO PEDA S03 | Variedades | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300282.m3u8` |
| 1499 | 24H-UM MALUCO NO PEDA S05 | Variedades | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300284.m3u8` |
| 1500 | 24H-UM MALUCO NO PEDA S06 | Variedades | h264 | 384 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300285.m3u8` |
| 1501 | [24H] A GRANDE FAMÍLIA DO ALASCA | Variedades | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956393` |
| 1502 | [24H] ALIENÍGENAS DO PASSADO | Variedades | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956410` |
| 1503 | [24H] AS PIORES PRISÕES DO MUNDO | Variedades | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956394` |
| 1504 | [24H] CHAVES | Variedades | h264 | 648 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/1493779` |
| 1505 | [24H] CONSTRUÇÕES NO ALASCA | Variedades | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956396` |
| 1506 | [24H] DOIS HOMENS E MEIO | Variedades | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956403` |
| 1507 | [24H] FEBRE DO OURO | Variedades | h264 | 360 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956412` |
| 1508 | [24H] FRIENDS | Variedades | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956413` |
| 1509 | [24H] LARGADOS E PELADOS | Variedades | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956398` |
| 1510 | [24H] LARGADOS E PELADOS: A TRIBO | Variedades | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956411` |
| 1511 | [24H] O MISTÉRIO DO TRIÂNGULO DAS BERMUDAS | Variedades | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956395` |
| 1512 | [24H] SMALLVILLE | Variedades | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956404` |
| 1513 | [24H] THE BIG BANG THEORY | Variedades | h264 | 576 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956402` |
| 1514 | [24H] TODO MUNDO ODEIA O CHRIS | Variedades | h264 | 540 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956401` |
| 1515 | [24H] UM MALUCO NO PEDAÇO | Variedades | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956405` |
| 1516 | [24H] VIDA REMOTA | Variedades | h264 | 432 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/956397` |
| 1517 | Adesso TV (720p) | Variedades | h264 | 720 | iptv-org BR | `https://cdn.jmvstream.com/w/LVW-9715/LVW9715_12B26T62tm/playlist.m3u8` |
| 1518 | ADULT SWIM FHD | Variedades | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955834` |
| 1519 | Araruna TV (614p) | Variedades | h264 | 720 | iptv-org BR | `https://video05.logicahost.com.br/ararunatv/ararunatv/playlist.m3u8` |
| 1520 | AWTV (1080p) [Geo-blocked] | Variedades | h264 | 720 | iptv-org BR | `https://awtv.nuvemplay.live/hls/stream.m3u8` |
| 1521 | BET Pluto TV BR | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5ff768b6a4c8b80008498610.m3u8` |
| 1522 | Canal Sete (1080p) | Variedades | h264 | 1080 | iptv-org BR | `http://play.canalsete.com.br:1935/canalsete/xpl-c7_source/playlist.m3u8` |
| 1523 | Casqueiro TV | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/5612473.m3u8` |
| 1524 | Catve FM (720p) [Not 24/7] | Variedades | h264 | 720 | iptv-org BR | `https://5b33b873179a2.streamlock.net:1443/radiocamera/livestream/playlist.m3u8` |
| 1525 | Catve Master TV (720p) [Not 24/7] | Variedades | h264 | 720 | iptv-org BR | `https://5b33b873179a2.streamlock.net:1443/mastertv/livestream/playlist.m3u8` |
| 1526 | Catve2 (720p) | Variedades | h264 | 720 | iptv-org BR | `https://5b33b873179a2.streamlock.net:1443/catve2/catve2/playlist.m3u8` |
| 1527 | CHDTV HD | Variedades | h264 | 480 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1109285.m3u8` |
| 1528 | Chroma TV (480p) | Variedades | h264 | 480 | iptv-org BR | `https://5c483b9d1019c.streamlock.net/8054/8054/playlist.m3u8` |
| 1529 | Conecta Mais TV (720p) | Variedades | h264 | 1080 | iptv-org BR | `https://adylnet.streampool.net/10324/live/hls/Conecta/index.m3u8` |
| 1530 | ConecTV Brasil (720p) | Variedades | h264 | 720 | iptv-org BR | `https://stream01.msolutionbrasil.com.br/hls/conectv/live.m3u8` |
| 1531 | Conexao TV (720p) | Variedades | h264 | 720 | iptv-org BR | `https://5a57bda70564a.streamlock.net/conexaotv/conexaotv.sdp/playlist.m3u8` |
| 1532 | CSI: Miami BR | Variedades | h264 | 576 | iptv-org BR | `https://jmp2.uk/plu-63eb9c5351f5d000085e8d7e.m3u8` |
| 1533 | Cultura Fast (720p) | Variedades | h264 | 720 | iptv-org BR | `https://fpa-gateway.tvcultura.com.br:8181/memfs/606caef0-a290-413d-9f1f-8fcdb3a73831.m3u8` |
| 1534 | Demais TV (720p) | Variedades | h264 | 1080 | iptv-org BR | `https://stmv1.samcast.com.br/demaistv6503/demaistv6503/playlist.m3u8` |
| 1535 | Detetives Medicos | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-638df93ae2f2a3000737c168.m3u8` |
| 1536 | Diff'rent Strokes Arnold | Variedades | h264 | 288 | iptv-org BR | `https://jmp2.uk/plu-61f1d27a189ed10007b7393e.m3u8` |
| 1537 | EcoTV (1080i) | Variedades | h264 | 720 | iptv-org PT | `https://streaming.ecotv.co.mz/hls/index.m3u8` |
| 1538 | ElyTV (360p) | Variedades | h264 | 360 | iptv-org BR | `https://stmv1.srvsite.com/ely/ely/playlist.m3u8` |
| 1539 | EUTV (1080p) | Variedades | h264 | 1080 | iptv-org BR | `https://srt01.logicahost.com.br/kc_eutv/index.m3u8` |
| 1540 | FailArmy Brazil | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5f5141c1605ddf000748eb1b.m3u8` |
| 1541 | Fala Litoral (480p) | Variedades | h264 | 360 | iptv-org BR | `https://5c483b9d1019c.streamlock.net/falalitoraltv/falalitoraltv/playlist.m3u8` |
| 1542 | FASHION TV FHD | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1828811.m3u8` |
| 1543 | FISH TV FHD | Variedades | h264 | 1080 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/8807.ts` |
| 1544 | H2 FHD | Variedades | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955804` |
| 1545 | iCarly | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-620ff46e0a576e0007dc2f89.m3u8` |
| 1546 | ID FHD | Variedades | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955810` |
| 1547 | Jornada nas Estrelas: A Nova Geracao | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-69162ad79505d0f3b1ebf07d.m3u8` |
| 1548 | Jornada nas Estrelas: Voyager | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-69162b1ef189e235142b17ab.m3u8` |
| 1549 | Kenan & Kel BR | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5ffcc5130fd98c0007f2e216.m3u8` |
| 1550 | Loading (720p) | Variedades | h264 | 720 | iptv-org BR | `https://stmv1.srvif.com/loadingtv/loadingtv/playlist.m3u8` |
| 1551 | Love Nature HD | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1772804.m3u8` |
| 1552 | MacGyver | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-63eb9dc84e83e70008abea92.m3u8` |
| 1553 | MARKKET FHD | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1828836.m3u8` |
| 1554 | MODO VIAGEM FHD | Variedades | h264 | 720 | Ramys Canais | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/8883.ts` |
| 1555 | NCIS | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-63eb9fdda995710008991c54.m3u8` |
| 1556 | NTV (Brazil) (720p) | Variedades | h264 | 720 | iptv-org BR | `https://cdn.livespanel.com/nossatv/nossatv/playlist.m3u8` |
| 1557 | Numbers | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-67f960c5441853fe50e7afc1.m3u8` |
| 1558 | O Dia TV (450p) | Variedades | h264 | 450 | iptv-org BR | `https://6836041ea1117.streamlock.net/tvodia/tvodia/playlist.m3u8` |
| 1559 | Petlovers TV (720p) | Variedades | h264 | 720 | iptv-org BR | `https://video04.logicahost.com.br/petloverstv/petloverstv/playlist.m3u8` |
| 1560 | Pluto TV Aliens | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-6806d65e84f24b70109485fa.m3u8` |
| 1561 | Pluto TV Animais | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-6474aa984cfc2c0008883a92.m3u8` |
| 1562 | Pluto TV Canal UOL (720p) | Variedades | h264 | 576 | iptv-org BR | `https://jmp2.uk/plu-64b9370b409629000802d32b.m3u8` |
| 1563 | Pluto TV Cozinha | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5f1ef23020a5ac0007e5e8ea.m3u8` |
| 1564 | Pluto TV Desenhos Classicos | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-655e5c4d2c46f3000877a54b.m3u8` |
| 1565 | Pluto TV Investigacao | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5f32cf37c9ff2b00082adbc8.m3u8` |
| 1566 | Pluto TV KFOOD | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-633ee9ba83c08f00076b60a6.m3u8` |
| 1567 | Pluto TV Negocio Fechado | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-64ad7394798def00087b2bfe.m3u8` |
| 1568 | Pluto TV Novelas BR | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-5f512365abe1f50007d3ff56.m3u8` |
| 1569 | Pluto TV Policial | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-678fdf9e3de7c8cf948e8824.m3u8` |
| 1570 | Pluto TV Series Novelescas | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-691627e4a29a6123e400b3e0.m3u8` |
| 1571 | Pluto TV Series Sci-Fi | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-63d2ba2f60bc8f0008981a0e.m3u8` |
| 1572 | Pluto TV Turbo | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-6014761dfb91870008ea6463.m3u8` |
| 1573 | Porto Canal (720p) | Variedades | h264 | 720 | iptv-org PT | `https://pull-live-156-1.global.ssl.fastly.net/pc5865dc25400thmb-ea6bf03b14fa318f7133/smil:pc1-jhrgyuoqe5865db-68tkgb14fa318f7133f03.smil/playlist.m3u8` |
| 1574 | Primer TV (1080p) | Variedades | h264 | 1080 | iptv-org BR | `http://200.194.238.229:8383/live/primer/playlist.m3u8` |
| 1575 | Radio Sines (720p) [Geo-blocked] | Variedades | h264 | 1080 | iptv-org PT | `https://load-balancer.azotosolutions.com/cdnedge19/smil:live19.smil/playlist.m3u8` |
| 1576 | RAI HD | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1828844.m3u8` |
| 1577 | RBATV (720p) | Variedades | h264 | 720 | iptv-org BR | `https://cdn.live.br1.jmvstream.com/w/LVW-15748/LVW15748_Yed7yzLuRC/playlist.m3u8` |
| 1578 | Rede NGT (1080p) | Variedades | h264 | 1080 | iptv-org BR | `https://isaocorp.cloudecast.com/ngt/index.m3u8` |
| 1579 | RTP Acores SD (504p) [Not 24/7] | Variedades | h264 | 504 | iptv-org PT | `https://streaming-live.rtp.pt/liverepeater/smil:rtpacores.smil/playlist.m3u8` |
| 1580 | RTP Africa (504p) [Not 24/7] | Variedades | h264 | 504 | iptv-org PT | `https://streaming-live.rtp.pt/liverepeater/smil:rtpafrica.smil/playlist.m3u8` |
| 1581 | RTP Madeira SD (504p) [Not 24/7] | Variedades | h264 | 504 | iptv-org PT | `https://streaming-live.rtp.pt/liverepeater/smil:rtpmadeira.smil/playlist.m3u8` |
| 1582 | RTP Mundo (576p) | Variedades | h264 | 540 | iptv-org PT | `https://n-5-2.eu.cdn-redge.media/livehls/oeu/mt/live/rtp_internacional/live.livx/playlist.m3u8` |
| 1583 | Smithsonian Channel Pluto TV | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-6298bd10d88ef000073f16b7.m3u8` |
| 1584 | SOU TV (720p) | Variedades | h264 | 1080 | iptv-org BR | `https://video10.logicahost.com.br/soutv/soutv/playlist.m3u8` |
| 1585 | South Park: Colecao Cartman | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-65df71008b24c80008f04281.m3u8` |
| 1586 | South Park: Colecao Kenny | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-65df704366eec8000898e32f.m3u8` |
| 1587 | South Park: Colecao Kyle | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-65df713dec9fda0008b7a81d.m3u8` |
| 1588 | South Park: Colecao Stan | Variedades | h264 | 360 | iptv-org BR | `https://jmp2.uk/plu-65df70b0f7f0af0008c3b316.m3u8` |
| 1589 | TELE 6 (1080p) | Variedades | h264 | 720 | iptv-org BR | `https://183.giatvcdn.com/ssh101/ssh101/tele6/playlist.m3u8` |
| 1590 | TRACE BRAZUCA FHD | Variedades | h264 | 720 | Ramys BR02 | `http://airloo.click:8880/20264972071740/185660543698/955877` |
| 1591 | TV Aldeia (720p) | Variedades | h264 | 360 | iptv-org BR | `https://stmv1.samcast.com.br/giovane7843/giovane7843/playlist.m3u8` |
| 1592 | TV Alianca Catarinense (720p) | Variedades | h264 | 480 | iptv-org BR | `https://video01.logicahost.com.br/tvalianca/tvalianca/playlist.m3u8` |
| 1593 | TV Alternativa (410p) | Variedades | h264 | 720 | iptv-org BR | `https://stmv5.samcast.com.br/wagner7919/wagner7919/playlist.m3u8` |
| 1594 | TV Brasil Oeste (720p) | Variedades | h264 | 1080 | iptv-org BR | `https://5ad482a77183d.streamlock.net/operacaotbomt.com/operacaotbomt.com/playlist.m3u8` |
| 1595 | TV BRICS Portuguese (1080p) | Variedades | h264 | 1080 | iptv-org BR | `https://porbrics.mediacdn.ru/cdn/brics/portuguese/playlist.m3u8` |
| 1596 | TV Caravelas (1080p) | Variedades | h264 | 720 | iptv-org BR | `https://video09.logicahost.com.br/tvcaravelas/tvcaravelas/playlist.m3u8` |
| 1597 | TV Comunitaria (360p) | Variedades | h264 | 360 | iptv-org BR | `https://5b7f3c45ab7c2.streamlock.net/8008/smil:8008.smil/playlist.m3u8?DVR=` |
| 1598 | TV Curuca (360p) | Variedades | h264 | 720 | iptv-org BR | `https://stmv1.srvif.com/tvcurucasp/tvcurucasp/playlist.m3u8` |
| 1599 | TV Difusao (720p) | Variedades | h264 | 1080 | iptv-org BR | `https://tvdsoultv.acessaradios.com.br/tvdsoultv/tvdsoultv.stream/playlist.m3u8` |
| 1600 | TV GRANDE NATAL HDTV BRASIL (1080p) | Variedades | h264 | 720 | iptv-org BR | `http://tvgrandenatalhd.duckdns.org:8080/hls/live.m3u8` |
| 1601 | TV Mais Marica (1080p) | Variedades | h264 | 1080 | iptv-org BR | `https://5cf4a2c2512a2.streamlock.net/tvmaismarica/tvmaismarica/playlist.m3u8` |
| 1602 | TV Marajoara (720p) | Variedades | h264 | 720 | iptv-org BR | `https://tv02.zas.media:1936/tvmarajoara/tvmarajoara/playlist.m3u8` |
| 1603 | TV Mega Brejo HD (1080i) | Variedades | h264 | 720 | iptv-org BR | `https://video11.logicahost.com.br/megabrejo/megabrejo/playlist.m3u8` |
| 1604 | TV Metropole (720p) [Not 24/7] | Variedades | h264 | 720 | iptv-org BR | `https://cdn-fundacao-2110.ciclano.io:1443/fundacao-2110/fundacao-2110/playlist.m3u8` |
| 1605 | TV Parana Turismo (720p) [Not 24/7] | Variedades | h264 | 720 | iptv-org BR | `http://200.189.113.201/hls/tve.m3u8` |
| 1606 | TV Passo Fundo (720p) | Variedades | h264 | 1080 | iptv-org BR | `https://5a57bda70564a.streamlock.net/tvpasso/tvpasso.sdp/playlist.m3u8` |
| 1607 | TV Petropolis (720p) | Variedades | h264 | 720 | iptv-org BR | `https://video02.logicahost.com.br/tvpetropolis/tvpetropolis/playlist.m3u8` |
| 1608 | TV Sao Raimundo (268p) | Variedades | h264 | 720 | iptv-org BR | `https://stmv1.voxtvhd.com.br/9030/9030/playlist.m3u8` |
| 1609 | TV Series (480p) | Variedades | h264 | 240 | iptv-org BR | `https://stmv1.srvif.com/tvserie/tvserie/playlist.m3u8` |
| 1610 | TV Show Fortaleza (720p) | Variedades | h264 | 1080 | iptv-org PT | `https://stmv8.samcast.com.br/raimundoanselmolimamororo1908/raimundoanselmolimamororo1908/playlist.m3u8` |
| 1611 | TV Vicosa (480p) | Variedades | h264 | 480 | iptv-org BR | `http://wz4.dnip.com.br/fratevitv/fratevitv.sdp/playlist.m3u8` |
| 1612 | TV WS BRASIL | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4597102.m3u8` |
| 1613 | TV+Pet | Variedades | h264 | 1080 | iptv-org BR | `https://stmv5.samcast.com.br/tvmaispet6354/tvmaispet6354/playlist.m3u8` |
| 1614 | TVCOM Maceio (480p) | Variedades | h264 | 480 | iptv-org BR | `https://srv5.zcast.com.br/tvcommaceio/tvcommaceio/playlist.m3u8` |
| 1615 | TVitape (720p) | Variedades | h264 | 1080 | iptv-org BR | `https://stream01.msolutionbrasil.com.br/hls/tvitape/live.m3u8` |
| 1616 | TVLatinaSat (720p) | Variedades | h264 | 720 | iptv-org BR | `https://www.latinasat.com.br/hls/live/stream/index.m3u8` |
| 1617 | TVM Internacional (1080p) [Not 24/7] | Variedades | h264 | 1080 | iptv-org PT | `https://stream.tvm.co.mz/hls/tvmi/playlist.m3u8` |
| 1618 | TVNBN (720p) | Variedades | h264 | 1080 | iptv-org BR | `https://cdn.jmvstream.com/w/LVW-8410/LVW8410_uiZOVm6vz1/playlist.m3u8` |
| 1619 | US: Court TV HD | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583445.m3u8` |
| 1620 | US: Crime & Investigation HD | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583442.m3u8` |
| 1621 | US: Destination America HD | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583446.m3u8` |
| 1622 | US: DIY Network HD | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583452.m3u8` |
| 1623 | US: Great American Country HD | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583459.m3u8` |
| 1624 | US: LAW & Crime Network HD | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583468.m3u8` |
| 1625 | US: NASA TV HD | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583470.m3u8` |
| 1626 | US: Outdoor Channel HD | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583473.m3u8` |
| 1627 | US: Outdoor ᴴᴰ HD | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583474.m3u8` |
| 1628 | US: Pursuit HD | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583475.m3u8` |
| 1629 | US: THE Blaze HD | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583477.m3u8` |
| 1630 | US: Viceland HD | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583479.m3u8` |
| 1631 | ⏱️ 15:45 ⚽ Braga x Académico de Viseu | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/5620412.m3u8` |
| 1632 | ⏱️ 17:00 ⚽ Inter x Lazio | Variedades | h264 | 720 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/5620413.m3u8` |
| 1633 | ⭐⭐⭐ Documentary ⭐⭐⭐ | Variedades | h264 | 1080 | Ramys BR03 | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583440.m3u8` |

## Funcionam mas foram excluídos por política (M3U: canais-testados-todos.m3u)

| Canal | Motivo da exclusão | URL |
|-------|--------------------|-----|
| 24H-A CORRIDA ESPECIAL DO ZE COLMEIA | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299699.m3u8` |
| 24H-A FORMIGA E O TAMANDUA | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299704.m3u8` |
| 24H-A NOVA ESCOLA DO IMPERADOR | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299708.m3u8` |
| 24H-A VACA E O FRANGO | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299714.m3u8` |
| 24H-A VIDA E AS AVENTURAS DE JUNIPER | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299715.m3u8` |
| 24H-AEON FLUX | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299719.m3u8` |
| 24H-AS TARTARUGAS NINJAS | Canal pago internacional bloqueado: 'star' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299731.m3u8` |
| 24H-BOB ESPONJA S01 | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299762.m3u8` |
| 24H-BOB ESPONJA S02 | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299763.m3u8` |
| 24H-BOB ESPONJA S03 | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299764.m3u8` |
| 24H-BOB ESPONJA S04 | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299765.m3u8` |
| 24H-BOB ESPONJA S05 | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299766.m3u8` |
| 24H-BOB ESPONJA S06 | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299767.m3u8` |
| 24H-BOB ESPONJA S07 | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299768.m3u8` |
| 24H-BOB ESPONJA S08 | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299769.m3u8` |
| 24H-BOB ESPONJA S09 | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299770.m3u8` |
| 24H-BOB ESPONJA S10 | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299771.m3u8` |
| 24H-BONECO ATOMICO | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299773.m3u8` |
| 24H-BRAVESTAR | Canal pago internacional bloqueado: 'star' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299775.m3u8` |
| 24H-DRAGON BALL SUPER SOBREVIVENCIA DO UNIVERSO | Rede bloqueada (globo): 'universo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300038.m3u8` |
| 24H-DRAGON BALL SUPER UNIVERSO 6 | Rede bloqueada (globo): 'universo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300040.m3u8` |
| 24H-EU A PATROA E AS CRIANCAS S01 | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300181.m3u8` |
| 24H-EU A PATROA E AS CRIANCAS S02 | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300182.m3u8` |
| 24H-EU A PATROA E AS CRIANCAS S04 | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300184.m3u8` |
| 24H-EU A PATROA E AS CRIANCAS S05 | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300185.m3u8` |
| 24H-EU SOU O MAXIMO | Canal pago internacional bloqueado: 'max' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300019.m3u8` |
| 24H-FABULAS DA DISNEY | Canal pago internacional bloqueado: 'disney+' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300020.m3u8` |
| 24H-FAISCA E FUMACA | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300021.m3u8` |
| 24H-GASPARZINHO O FANTASMA ESPACIAL | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299983.m3u8` |
| 24H-LILO E STITCH | Canal pago internacional bloqueado: 'tc' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299941.m3u8` |
| 24H-MATRACA E MATRICA | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299957.m3u8` |
| 24H-MUMIAS VIVAS | Rede bloqueada (globo): 'viva' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299931.m3u8` |
| 24H-MUNDO BITA E OS ANIMAIS | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299932.m3u8` |
| 24H-MUSICA ELETRONICA | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300332.m3u8` |
| 24H-PATRULHA ESTELAR | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299793.m3u8` |
| 24H-PERNALONGA E SUA TURMA | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299798.m3u8` |
| 24H-PLANET SURVIVAL | Rede bloqueada (globo): 'viva' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299805.m3u8` |
| [24H] AEROPORTO MIAMI | Canal pago internacional bloqueado: 'a&e' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956388` |
| [24H] AEROPORTO: ÁREA RESTRITA | Canal pago internacional bloqueado: 'a&e' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956389` |
| [24H] BOB ESPONJA | Canal pago internacional bloqueado: 'hbo' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956346` |
| [24H] BOB ZOOM | Canal pago internacional bloqueado: 'hbo' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956363` |
| [24H] BODYCAM | Canal pago internacional bloqueado: 'hbo' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956392` |
| [24H] BOKU NO HERO ACADEMIA | Canal pago internacional bloqueado: 'hbo' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956320` |
| [24H] DORA E SEUS AMIGOS | Canal pago internacional bloqueado: 'a&e' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956366` |
| [24H] MASHA E O URSO | Canal pago internacional bloqueado: 'a&e' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956373` |
| A VACA E O FRANGO | Canal pago internacional bloqueado: 'a&e' no nome (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169272.ts` |
| A&E Latin America Brazil (720p) | Canal pago internacional bloqueado: 'a&e' no nome (79.127.238.228:14551) | `http://79.127.238.228:14551` |
| AGRO CANAL HD | Rede bloqueada (band): 'agro' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956210` |
| AMC SERIES FHD | Canal pago internacional bloqueado: 'amc' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/955709` |
| Apple TV 01 | Canal pago internacional bloqueado: 'apple tv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2295679.m3u8` |
| Apple TV 02 | Canal pago internacional bloqueado: 'apple tv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2295680.m3u8` |
| Apple TV 03 | Canal pago internacional bloqueado: 'apple tv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2295681.m3u8` |
| Apple TV 04 | Canal pago internacional bloqueado: 'apple tv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2295682.m3u8` |
| ARG: Argentina EL Trece [HQ] HD | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583997.m3u8` |
| ARG: ESPN Premium HD | Canal pago internacional bloqueado: 'espn' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2302893.m3u8` |
| ARG: Telemax HD | Canal pago internacional bloqueado: 'max' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584013.m3u8` |
| ARG: TNT Sports HD | Canal pago internacional bloqueado: 'tnt' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583993.m3u8` |
| ARTE 1 FHD | Rede bloqueada (band): 'arte1' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/67512.ts` |
| AXN (Brazil) (720p) | Canal pago internacional bloqueado: 'axn' no nome (170.83.16.50) | `http://170.83.16.50/AXN/index.m3u8` |
| AXN Movies (720p) | Canal pago internacional bloqueado: 'axn' no nome (50.7.120.34:8080) | `http://50.7.120.34:8080/AXN_BLACK/index.m3u8` |
| Band 4K | Rede bloqueada (band): 'band' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1107713.m3u8` |
| BAND BAHIA FHD | Rede bloqueada (band): 'band' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1166298.ts` |
| Band Belem FHD | Rede bloqueada (band): 'band' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/5596998.m3u8` |
| BAND BRASÍLIA HD | Rede bloqueada (band): 'band' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956189` |
| BAND CAMPINAS FHD | Rede bloqueada (band): 'band' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1828780.m3u8` |
| BAND CASCAVEL TV TAROBA | Rede bloqueada (band): 'band' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1828777.m3u8` |
| BAND CEARA | Rede bloqueada (band): 'band' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1828778.m3u8` |
| BAND MANAIRA PARAIBA | Rede bloqueada (band): 'band' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1828776.m3u8` |
| BAND MINAS HD | Rede bloqueada (band): 'band' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956190` |
| BAND PARANÁ HD | Rede bloqueada (band): 'band' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956195` |
| BAND PAULISTA HD | Rede bloqueada (band): 'band' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956191` |
| BAND RIO DE JANEIRO HD | Rede bloqueada (band): 'band' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956185` |
| BAND RIO GRANDE DO NORTE HD | Rede bloqueada (band): 'band' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956192` |
| BAND RIO GRANDE DO SUL HD | Rede bloqueada (band): 'band' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956187` |
| BAND RJ FHD | Rede bloqueada (band): 'band' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1109293.m3u8` |
| BAND RS HD | Rede bloqueada (band): 'band' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/72575.ts` |
| BAND SÃO PAULO HD | Rede bloqueada (band): 'band' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956186` |
| BAND TV CAMPINAS FHD | Rede bloqueada (band): 'band' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108581.m3u8` |
| BAND TV GOIANIA FHD | Rede bloqueada (band): 'band' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108586.m3u8` |
| BAND TV MINAS FHD | Rede bloqueada (band): 'band' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108587.m3u8` |
| BAND TV NEWS FHD | Rede bloqueada (band): 'band' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108589.m3u8` |
| BAND TV RJ FHD | Rede bloqueada (band): 'band' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108582.m3u8` |
| BAND TV RS FHD | Rede bloqueada (band): 'band' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108583.m3u8` |
| BAND TV SP FHD | Rede bloqueada (band): 'band' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108580.m3u8` |
| BAND TV SPORTS FHD | Rede bloqueada (band): 'band' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108588.m3u8` |
| BAND TV TRIBUNA RECIFE [P] | Rede bloqueada (band): 'band' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1828775.m3u8` |
| BAND VALE HD | Rede bloqueada (band): 'band' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956193` |
| BIS FHD | Rede bloqueada (globo): 'bis' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/8680.ts` |
| Campeonato Paranaense 02 | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300890.m3u8` |
| Campeonato Paranaense 03 | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300891.m3u8` |
| Campeonato Paranaense 04 | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300892.m3u8` |
| Campeonato Paranaense 05 | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300893.m3u8` |
| Campeonato Paranaense 06 | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300894.m3u8` |
| CANAL BRASIL FHD | Rede bloqueada (globo): 'canal brasil' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/8691.ts` |
| CANAL SONY FHD | Canal pago internacional bloqueado: 'sony' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/955700` |
| Cartoon Network Latin America Brazil (720p) | Canal pago internacional bloqueado: 'cartoon' no nome (cdn-1.netplaygo.com.br) | `https://cdn-1.netplaygo.com.br/CARTOON_NETWORK/playlist.m3u8` |
| Cartoonito Latin America Brazil (720p) | Canal pago internacional bloqueado: 'cartoon' no nome (cdn-1.netplaygo.com.br) | `https://cdn-1.netplaygo.com.br/CARTOONITO/playlist.m3u8` |
| CINE SKY 04 | Canal pago internacional bloqueado: 'sky' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/955791` |
| CINE SKY 06 | Canal pago internacional bloqueado: 'sky' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/955793` |
| CINE SKY 07 | Canal pago internacional bloqueado: 'sky' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/955794` |
| CINE SKY 08 | Canal pago internacional bloqueado: 'sky' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/955795` |
| CINE SKY 09 | Canal pago internacional bloqueado: 'sky' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/955796` |
| Cine SKY 1 | Canal pago internacional bloqueado: 'sky' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/35643.m3u8` |
| CINE SKY 10 | Canal pago internacional bloqueado: 'sky' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/955797` |
| Cine SKY 2 | Canal pago internacional bloqueado: 'sky' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/35644.m3u8` |
| Cine SKY 3 | Canal pago internacional bloqueado: 'sky' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/35645.m3u8` |
| Cine SKY 4 | Canal pago internacional bloqueado: 'sky' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/35646.m3u8` |
| Cine SKY 5 | Canal pago internacional bloqueado: 'sky' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/35647.m3u8` |
| Cine SKY 6 | Canal pago internacional bloqueado: 'sky' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/455179.m3u8` |
| Cine SKY 7 | Canal pago internacional bloqueado: 'sky' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/455180.m3u8` |
| Cine SKY 8 | Canal pago internacional bloqueado: 'sky' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/455181.m3u8` |
| Cine SKY 9 | Canal pago internacional bloqueado: 'sky' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/455182.m3u8` |
| CO: FOX Sports 3 FHD | Canal pago internacional bloqueado: 'fox' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584062.m3u8` |
| CO: TV AGRO HD | Rede bloqueada (band): 'agro' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584049.m3u8` |
| Comedy Central Brasil (480p) | Canal pago internacional bloqueado: 'comedy central' no nome (stmv2.srvif.com) | `https://stmv2.srvif.com/gafeab/gafeab/playlist.m3u8` |
| Comedy Central Pluto TV BR | Canal pago internacional bloqueado: 'comedy central' no nome (jmp2.uk) | `https://jmp2.uk/plu-5f357e91b18f0b00073583d2.m3u8` |
| Comedy Central South Park | Canal pago internacional bloqueado: 'comedy central' no nome (jmp2.uk) | `https://jmp2.uk/plu-609ae66b359b270007869ff1.m3u8` |
| CONMEBOL PARAMOUNT+ 1 FHD | Canal pago internacional bloqueado: 'paramount' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1113540.m3u8` |
| CONMEBOL PARAMOUNT+ 2 FHD | Canal pago internacional bloqueado: 'paramount' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1113541.m3u8` |
| CONMEBOL PARAMOUNT+ 3 FHD | Canal pago internacional bloqueado: 'paramount' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1113542.m3u8` |
| CONMEBOL PARAMOUNT+ 4 FHD | Canal pago internacional bloqueado: 'paramount' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1113543.m3u8` |
| DAZN 1 HD | Canal pago internacional bloqueado: 'dazn' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922589.m3u8` |
| DAZN 2 HD | Canal pago internacional bloqueado: 'dazn' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922590.m3u8` |
| DAZN 3 HD | Canal pago internacional bloqueado: 'dazn' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922591.m3u8` |
| DISCOVERY H&H FHD | Canal pago internacional bloqueado: 'discovery' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/955816` |
| DISCOVERY HOME & HEALTH FHD | Canal pago internacional bloqueado: 'discovery' no nome (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/8739.ts` |
| Discovery Kids Latin America Brazil (720p) | Canal pago internacional bloqueado: 'discovery' no nome (cdn-1.netplaygo.com.br) | `https://cdn-1.netplaygo.com.br/DISCOVERY_KIDS/playlist.m3u8` |
| DISCOVERY TLC FHD | Canal pago internacional bloqueado: 'discovery' no nome (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/8753.ts` |
| Disney Channel Latin America (1080p) | Canal pago internacional bloqueado: 'disney+' no nome (45.185.163.75:8000) | `http://45.185.163.75:8000/play/a02j/index.m3u8` |
| Disney Channel Latin America Mexico (720p) | Canal pago internacional bloqueado: 'disney+' no nome (45.166.93.156:9999) | `http://45.166.93.156:9999/play/a0f3/index.m3u8` |
| EC: TC TELEVISION | Canal pago internacional bloqueado: 'tc' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1378656.m3u8` |
| EU A PATROA E AS CRIANÇAS 1 | Canal pago internacional bloqueado: 'a&e' no nome (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169228.ts` |
| Food Network EMEA (1080p) | Canal pago internacional bloqueado: 'food network' no nome (edge02.cdn.omxx.net) | `http://edge02.cdn.omxx.net/live/ar/qa/bein/bein_food_network_hd/index.m3u8` |
| FOOD NETWORK FHD | Canal pago internacional bloqueado: 'food network' no nome (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/8811.ts` |
| Food Network Latin America Brazil (720p) | Canal pago internacional bloqueado: 'food network' no nome (cdn-6.nxplay.com.br) | `https://cdn-6.nxplay.com.br/FOOD_NETWORK/index.m3u8` |
| GLOBO ACRE RIO BRANCO FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956096` |
| GLOBO ALAGOAS FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956132` |
| GLOBO AMAPÁ FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2168410.m3u8` |
| GLOBO AMAZONICA MANAUS HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168926.ts` |
| GLOBO AMAZONICA PORTO VELHO HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/410455.m3u8` |
| GLOBO AMAZÔNICA MACAPÁ HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168928.ts` |
| GLOBO ANHANGUERA CATALAO FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1794730.m3u8` |
| GLOBO ANHANGUERA FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956108` |
| GLOBO ASA BRANCA FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956134` |
| GLOBO BAHIA FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956110` |
| Globo Bahia Vitória da Conquista HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4616971.m3u8` |
| GLOBO BELO HORIZONTE FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451621.m3u8` |
| GLOBO BELÉM FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956098` |
| GLOBO BOA VISTA FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/410451.m3u8` |
| GLOBO BOA VISTA RORAIMA HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168931.ts` |
| Globo Brasilia FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/38965.m3u8` |
| GLOBO BRASÍLIA FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956100` |
| GLOBO CENTRO AMERICA FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451624.m3u8` |
| GLOBO CENTRO AMÉRICA FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956124` |
| GLOBO EPTV CAMPINAS FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451626.m3u8` |
| Globo EPTV Ribeirao Preto FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/38853.m3u8` |
| GLOBO EPTV RIBEIRAO PRETO FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451628.m3u8` |
| GLOBO EPTV RIBEIRÃO PRETO FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956092` |
| GLOBO EPTV SUL DE MINAS FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168933.ts` |
| GLOBO EPTV SUL DE MINAS FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451630.m3u8` |
| GLOBO EPTV SÃO CARLOS SD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/442383.m3u8` |
| GLOBO FEIRA DE SANTANA BAHIA FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2144113.m3u8` |
| GLOBO FRONTEIRA FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956136` |
| GLOBO GAZETA SUL FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956138` |
| GLOBO INTEG. JUIZ DE FORA FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956140` |
| GLOBO INTER TV ALTO LITORAL FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956126` |
| GLOBO INTER TV ALTO LITORAL FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451632.m3u8` |
| GLOBO INTER TV CABUGI FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451634.m3u8` |
| GLOBO INTER TV DOS VALES FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451636.m3u8` |
| GLOBO INTER TV GRANDE MINAS FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168935.ts` |
| GLOBO INTER TV GRANDE MINAS MG FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451638.m3u8` |
| GLOBO INTER VALE MG HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/113058.m3u8` |
| GLOBO INTERTV PLANICIE HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1792460.m3u8` |
| GLOBO JUAZEIRO BAHIA FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2144109.m3u8` |
| GLOBO MACAPÁ FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956160` |
| GLOBO MANAUS FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956106` |
| GLOBO MARANHÃO HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/39024.m3u8` |
| GLOBO MIRANTE IMPERATRIZ FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956152` |
| GLOBO MIRANTE SÃO LUÍS FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956150` |
| GLOBO MORENA FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956142` |
| GLOBO NORDESTE FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168941.ts` |
| GLOBO NSC BLUMENAU FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956070` |
| GLOBO NSC BLUMENAU FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451640.m3u8` |
| GLOBO NSC CHAPECO FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451642.m3u8` |
| GLOBO NSC CHAPECÓ FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956072` |
| GLOBO NSC CRICIUMA FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451644.m3u8` |
| GLOBO NSC CRICIÚMA FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956074` |
| GLOBO NSC JOINVILLE FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956076` |
| GLOBO NSC JOINVILLE FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451646.m3u8` |
| Globo NSC TV Florianopolis FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/38907.m3u8` |
| GLOBO NSC TV FLORIANOPOLIS FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451648.m3u8` |
| GLOBO PE (ASA BRANCA) HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/113383.m3u8` |
| GLOBO PERNAMBUCO HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2295678.m3u8` |
| GLOBO RBS CAXIAS DO SUL FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956060` |
| GLOBO RBS PASSO FUNDO FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956062` |
| GLOBO RBS PELOTAS FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956064` |
| GLOBO RBS PORTO ALEGRE FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956058` |
| GLOBO RBS PORTO ALEGRE FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451650.m3u8` |
| GLOBO RBS SANTA CRUZ DO SUL FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956066` |
| GLOBO RBS TV BAGE FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2144107.m3u8` |
| GLOBO RBS TV CAXIAS DO SUL FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451652.m3u8` |
| GLOBO RBS TV PASSO FUNDO FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451654.m3u8` |
| GLOBO RBS TV PELOTAS FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451656.m3u8` |
| Globo Rede Amazonica HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/38926.m3u8` |
| Globo Rede Amazonica Manaus FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/38928.m3u8` |
| Globo Rede Amazonica Rio Branco FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/38936.m3u8` |
| GLOBO REDE AMAZONICA RONDONIA FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451658.m3u8` |
| GLOBO REDE AMAZÔNICA BOA VISTA FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956158` |
| Globo Rede Bahia FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/38938.m3u8` |
| GLOBO RIO DE JANEIRO FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956055` |
| GLOBO RIO PRETO FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956156` |
| GLOBO RIO SUL FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956144` |
| GLOBO RJ FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168920.ts` |
| GLOBO RJ FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451660.m3u8` |
| GLOBO RJ INTER TV ALTO LITORAL FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168923.ts` |
| GLOBO RJ INTERIOR HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168924.ts` |
| GLOBO RPC CURITIBA FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451662.m3u8` |
| GLOBO RPC FOZ DO IGUACU FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451664.m3u8` |
| GLOBO RPC LONDRINA FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956088` |
| GLOBO RPC MARINGA FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451666.m3u8` |
| GLOBO RPC PARANAVAI FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451668.m3u8` |
| GLOBO RPC PARANAVAÍ FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956084` |
| Globo RPC TV Curitiba FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/38950.m3u8` |
| GLOBO RPC TV PONTA GROSSA FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451670.m3u8` |
| GLOBO SERGIPE FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956148` |
| GLOBO SERRA MAR FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956146` |
| GLOBO SUBAÉ FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956154` |
| GLOBO SÃO PAULO FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956057` |
| GLOBO TEM BAURU FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956112` |
| GLOBO TEM SOROCABA FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956114` |
| GLOBO TRIBUNA SANTOS FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956116` |
| GLOBO TV ALAGOAS FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451672.m3u8` |
| GLOBO TV ANHANGUERA ANAPOLIS HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4597619.m3u8` |
| GLOBO TV ANHANGUERA ARAGUAINA HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1794706.m3u8` |
| GLOBO TV ANHANGUERA GOIANIA FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1794734.m3u8` |
| GLOBO TV ANHANGUERA GOIÂNIA FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168944.ts` |
| GLOBO TV ANHANGUERA GURUPI TOCANTINS HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2293450.m3u8` |
| GLOBO TV ANHANGUERA ITUMBIARA HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4597618.m3u8` |
| GLOBO TV ANHANGUERA JATAI HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4597620.m3u8` |
| GLOBO TV ANHANGUERA LUZIANIA HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4597621.m3u8` |
| GLOBO TV ANHANGUERA PALMAS TOCANTINS HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2293449.m3u8` |
| GLOBO TV ANHANGUERA PORANGATU HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4597622.m3u8` |
| GLOBO TV BRASÍLIA FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168949.ts` |
| GLOBO TV CLUBE FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956162` |
| GLOBO TV CLUBE TERESINA FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922582.m3u8` |
| GLOBO TV DIARIO FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451677.m3u8` |
| GLOBO TV DIARIO MOGI DAS CRUZES FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2168412.m3u8` |
| GLOBO TV FRONTEIRA FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451679.m3u8` |
| GLOBO TV GAZETA SUL ES FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451681.m3u8` |
| GLOBO TV GAZETA VITORIA ES FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/410465.m3u8` |
| Globo TV Gazeta Vitoria FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/39000.m3u8` |
| GLOBO TV GAZETA VITORIA FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451683.m3u8` |
| GLOBO TV INTEG. ARAXA FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451685.m3u8` |
| Globo TV Integracao Juiz de Fora FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/39009.m3u8` |
| Globo TV Liberal Belem FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/39014.m3u8` |
| GLOBO TV LIBERAL BELÉM HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168955.ts` |
| GLOBO TV MIRANTE BALSAS MARANHAO FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2144105.m3u8` |
| GLOBO TV MIRANTE SAO LUIS FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/993833.m3u8` |
| GLOBO TV MORENA FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451690.m3u8` |
| GLOBO TV NORDESTE FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451692.m3u8` |
| GLOBO TV OESTE BAHIA HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1527828.m3u8` |
| Globo TV Rio Sul FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/39033.m3u8` |
| GLOBO TV RIO SUL FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451694.m3u8` |
| GLOBO TV SANTA CRUZ ITABUNA BAHIA FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2144111.m3u8` |
| GLOBO TV SERRA MAR FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451696.m3u8` |
| Globo TV TEM Bauru FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/39048.m3u8` |
| Globo TV TEM Sao Jose do Rio Preto FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/39061.m3u8` |
| GLOBO TV TEM SOROCABA FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451700.m3u8` |
| GLOBO TV TRIBUNA SANTOS FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451702.m3u8` |
| GLOBO TV VANG. S.J. CAMPOS FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451704.m3u8` |
| GLOBO TV VANG. TAUBATE FHD (BR2) | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451706.m3u8` |
| GLOBO TV VANG. TAUBATE HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/451707.m3u8` |
| Globo TV Vanguarda S.J dos Campos FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/392513.m3u8` |
| Globo TV Verdes Mares HD | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/39088.m3u8` |
| GLOBO VANG. S.J. CAMPOS FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956118` |
| GLOBO VANG. TAUBATÉ FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956120` |
| GLOBO VERDES MARES FHD | Rede bloqueada (globo): 'globo' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956122` |
| GLOOBINHO FHD | Rede bloqueada (globo): 'gloob' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/955909` |
| HBO 2 FHD | Canal pago internacional bloqueado: 'hbo' no nome (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/8897.ts` |
| HBO FAMILY FHD | Canal pago internacional bloqueado: 'hbo' no nome (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/8901.ts` |
| HBO FHD | Canal pago internacional bloqueado: 'hbo' no nome (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/8902.ts` |
| HBO MAX 01 HD | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922583.m3u8` |
| HBO MAX 02 HD | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922584.m3u8` |
| HBO MAX 03 HD | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922585.m3u8` |
| HBO MAX 04 HD | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922586.m3u8` |
| HBO MAX 05 HD | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922587.m3u8` |
| HBO MAX 06 HD | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922588.m3u8` |
| HBO MAX 07 HD | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922612.m3u8` |
| HBO MAX 08 HD | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/922613.m3u8` |
| HBO MUNDI FHD | Canal pago internacional bloqueado: 'hbo' no nome (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/8904.ts` |
| HBO SIGNATURE FHD | Canal pago internacional bloqueado: 'hbo' no nome (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/8912.ts` |
| HISTORY CHANNEL FHD | Canal pago internacional bloqueado: 'history' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/955801` |
| HISTORY FHD | Canal pago internacional bloqueado: 'history' no nome (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/304494.ts` |
| Investigation Discovery Europe (1080p) | Canal pago internacional bloqueado: 'discovery' no nome (edge02.cdn.omxx.net) | `http://edge02.cdn.omxx.net/live/ar/ae/osn/discovery_idx/index.m3u8` |
| Investigação Discovery FHD | Canal pago internacional bloqueado: 'discovery' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/17651.m3u8` |
| Jornada nas Estrelas: Deep Space Nine | Canal pago internacional bloqueado: 'space' no nome (jmp2.uk) | `https://jmp2.uk/plu-69162af591700f4c4c135c95.m3u8` |
| LA: A&E HD | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583857.m3u8` |
| LA: Boomerang HD | Canal pago internacional bloqueado: 'boomerang' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583859.m3u8` |
| LA: Discovery KIDS HD | Canal pago internacional bloqueado: 'discovery' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583866.m3u8` |
| LA: ESPN 2 HD | Canal pago internacional bloqueado: 'espn' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2302888.m3u8` |
| LA: ESPN HD | Canal pago internacional bloqueado: 'espn' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2302886.m3u8` |
| LA: HBO 2 HD | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583873.m3u8` |
| LA: HBO Family HD | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583874.m3u8` |
| LA: HBO HD | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583872.m3u8` |
| LIFETIME FHD | Canal pago internacional bloqueado: 'lifetime' no nome (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/8943.ts` |
| Lifetime Latin America Brazil (720p) | Canal pago internacional bloqueado: 'lifetime' no nome (170.83.16.50) | `http://170.83.16.50/LIFETIME/index.m3u8` |
| LT: Canal 12 HD | Canal pago internacional bloqueado: 'tc' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583853.m3u8` |
| MTV Are you the One? | Canal pago internacional bloqueado: 'mtv' no nome (jmp2.uk) | `https://jmp2.uk/plu-5f6108d8cc331900075e98e4.m3u8` |
| MTV Biggest Pop BR (1080p) | Canal pago internacional bloqueado: 'mtv' no nome (jmp2.uk) | `https://jmp2.uk/plu-6047fbdbbb776a0007e7f2ff.m3u8` |
| MTV Catfish BR (720p) | Rede bloqueada (record): 'r7' no nome, host não oficial (jmp2.uk) | `https://jmp2.uk/plu-626c2a3502d84a0007cec817.m3u8` |
| MTV Classic BR (720p) | Rede bloqueada (record): 'r7' no nome, host não oficial (jmp2.uk) | `https://jmp2.uk/plu-66a01dcb8561260008b0a41d.m3u8` |
| MTV Com o Ex | Canal pago internacional bloqueado: 'mtv' no nome (jmp2.uk) | `https://jmp2.uk/plu-61a528267e1b8b0007357920.m3u8` |
| MTV Dating | Canal pago internacional bloqueado: 'mtv' no nome (jmp2.uk) | `https://jmp2.uk/plu-6851bb3426beced4f2f67ee6.m3u8` |
| MTV Drag | Canal pago internacional bloqueado: 'mtv' no nome (jmp2.uk) | `https://jmp2.uk/plu-645111f1d8436e00081bb2bd.m3u8` |
| MTV Jovens e Maes (720p) | Canal pago internacional bloqueado: 'a&e' no nome (jmp2.uk) | `https://jmp2.uk/plu-620fdc7d8a36fc000710e3ba.m3u8` |
| MTV Pluto TV BR | Canal pago internacional bloqueado: 'mtv' no nome (jmp2.uk) | `https://jmp2.uk/plu-5f1212fb81e85c00077ae9ef.m3u8` |
| MTV Reality (720p) | Canal pago internacional bloqueado: 'mtv' no nome (jmp2.uk) | `https://jmp2.uk/plu-6851bdfc9ac48fde5e07f5ae.m3u8` |
| MTV Rocks | Canal pago internacional bloqueado: 'mtv' no nome (jmp2.uk) | `https://jmp2.uk/plu-66a01e07d2d50d0008100d6a.m3u8` |
| MTV Shore | Canal pago internacional bloqueado: 'mtv' no nome (jmp2.uk) | `https://jmp2.uk/plu-625463563b8ddc0007134aeb.m3u8` |
| MULTISHOW FHD | Rede bloqueada (globo): 'multishow' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/8975.ts` |
| MX: Disney JR HD | Canal pago internacional bloqueado: 'disney+' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583958.m3u8` |
| MX: Disney XD HD | Canal pago internacional bloqueado: 'disney+' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583959.m3u8` |
| MX: ESPN 1 HD | Canal pago internacional bloqueado: 'espn' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2302889.m3u8` |
| MX: ESPN 2 HD | Canal pago internacional bloqueado: 'espn' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2302890.m3u8` |
| MX: ESPN 3 HD | Canal pago internacional bloqueado: 'espn' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2302891.m3u8` |
| MX: ESPN HD | Canal pago internacional bloqueado: 'espn' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2302892.m3u8` |
| MX: FOX Sport 1 HD | Canal pago internacional bloqueado: 'fox' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583942.m3u8` |
| MX: Natgeo KIDS HD | Canal pago internacional bloqueado: 'natgeo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583960.m3u8` |
| MX: Tooncast HD | Canal pago internacional bloqueado: 'tooncast' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583961.m3u8` |
| MyCamTV Anal | Canal pago internacional bloqueado: 'mtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176509.m3u8` |
| MyCamTV Arab Girls | Canal pago internacional bloqueado: 'mtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176502.m3u8` |
| MyCamTV Asian Girls | Canal pago internacional bloqueado: 'mtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176504.m3u8` |
| MyCamTV Big Ass Girls | Canal pago internacional bloqueado: 'mtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176510.m3u8` |
| MyCamTV Big Tits Girls | Canal pago internacional bloqueado: 'mtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176512.m3u8` |
| MyCamTV Blonde Girls | Canal pago internacional bloqueado: 'mtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176508.m3u8` |
| MyCamTV Blowjob | Canal pago internacional bloqueado: 'mtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176515.m3u8` |
| MyCamTV Brunette Girls | Canal pago internacional bloqueado: 'mtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176505.m3u8` |
| MyCamTV Ebony Girls | Canal pago internacional bloqueado: 'mtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176503.m3u8` |
| MyCamTV Girls Squirt | Canal pago internacional bloqueado: 'mtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176511.m3u8` |
| MyCamTV Latina Girls | Canal pago internacional bloqueado: 'mtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176506.m3u8` |
| MyCamTV Mature | Canal pago internacional bloqueado: 'mtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176501.m3u8` |
| MyCamTV Medium Girls | Canal pago internacional bloqueado: 'mtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176514.m3u8` |
| MyCamTV MILF | Canal pago internacional bloqueado: 'mtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176499.m3u8` |
| MyCamTV Skinny Girls | Canal pago internacional bloqueado: 'mtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176513.m3u8` |
| MyCamTV Teen Girls | Canal pago internacional bloqueado: 'mtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176498.m3u8` |
| MyCamTV White Girls | Canal pago internacional bloqueado: 'mtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176507.m3u8` |
| MyCamTV Young Girls | Canal pago internacional bloqueado: 'mtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176500.m3u8` |
| NatureTime BR (720p) | Rede bloqueada (record): 'r7' no nome, host não oficial (jmp2.uk) | `https://jmp2.uk/plu-681ba2ad93d3d19bcab47433.m3u8` |
| Netflix Eventos 1 | Canal pago internacional bloqueado: 'netflix' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4596925.m3u8` |
| Netflix Eventos 2 | Canal pago internacional bloqueado: 'netflix' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4599467.m3u8` |
| Netflix Eventos 3 | Canal pago internacional bloqueado: 'netflix' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4599468.m3u8` |
| Nick Jr. Club (United States) BR (720p) | Rede bloqueada (record): 'r7' no nome, host não oficial (jmp2.uk) | `https://jmp2.uk/plu-6824ce95f09106f4b18f4114.m3u8` |
| Nickelodeon Classico (720p) | Canal pago internacional bloqueado: 'nickelodeon' no nome (jmp2.uk) | `https://jmp2.uk/plu-6824ce10c5d53e1351ceb8d1.m3u8` |
| Nickelodeon Teen (720p) | Canal pago internacional bloqueado: 'nickelodeon' no nome (jmp2.uk) | `https://jmp2.uk/plu-60f5fabf0721880007cd50e3.m3u8` |
| Nickelodeon Toons (720p) | Canal pago internacional bloqueado: 'nickelodeon' no nome (jmp2.uk) | `https://jmp2.uk/plu-645951c0e94c38000802d2cb.m3u8` |
| Nova Era TV (1080p) [Not 24/7] | Canal pago internacional bloqueado: 'a&e' no nome (wz3.dnip.com.br:1935) | `http://wz3.dnip.com.br:1935/novaeratv/novaeratv.sdp/live.m3u8` |
| O Encantador de Caes | Host é redirecionador suspeito (rede bloqueada/pago): jmp2.uk (contém jmp2.uk) | `https://jmp2.uk/plu-61099df8cee03b00074b2ecf.m3u8` |
| OFF FHD | Rede bloqueada (globo): 'off' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/8997.ts` |
| PARAMOUNT+ 01 | Canal pago internacional bloqueado: 'paramount' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/955982` |
| PARAMOUNT+ 03 | Canal pago internacional bloqueado: 'paramount' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/955984` |
| PARAMOUNT+ 04 | Canal pago internacional bloqueado: 'paramount' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/955985` |
| PREMIERE 3 FHD | Rede bloqueada (globo): 'premiere' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/13577.ts` |
| PREMIERE 4 FHD | Rede bloqueada (globo): 'premiere' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/108295.ts` |
| RBS PASSO FUNDO HD - GLOBO | Rede bloqueada (globo): 'globo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/410462.m3u8` |
| RECORD BAHIA HD | Rede bloqueada (record): 'record' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/291650.ts` |
| RECORD BAURU HD | Rede bloqueada (record): 'record' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956177` |
| RECORD BELEM | Rede bloqueada (record): 'record' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/241952.ts` |
| RECORD BRASÍLIA HD | Rede bloqueada (record): 'record' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956169` |
| RECORD CAMPINAS HD | Rede bloqueada (record): 'record' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956182` |
| RECORD CAMPOS DOS GOYTACAZES HD | Rede bloqueada (record): 'record' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956178` |
| RECORD FORTALEZA HD | Rede bloqueada (record): 'record' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956183` |
| RECORD GOIÁS HD | Rede bloqueada (record): 'record' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956170` |
| RECORD INTERIOR SP FHD | Rede bloqueada (record): 'record' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2296602.m3u8` |
| Record Itapoan FHD | Rede bloqueada (record): 'record' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/5596996.m3u8` |
| RECORD MANAUS HD | Rede bloqueada (record): 'record' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956171` |
| RECORD PARANÁ HD | Rede bloqueada (record): 'record' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956184` |
| RECORD RECIFE HD | Rede bloqueada (record): 'record' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956179` |
| RECORD RICTV MARINGA HD | Rede bloqueada (record): 'record' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1844589.m3u8` |
| RECORD RIO DE JANEIRO HD | Rede bloqueada (record): 'record' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956164` |
| RECORD RS FHD | Rede bloqueada (record): 'record' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/160052.ts` |
| RECORD SANTA CATARINA HD | Rede bloqueada (record): 'record' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/241179.ts` |
| RECORD SERGIPE HD | Rede bloqueada (record): 'record' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1110139.m3u8` |
| RECORD SP FHD | Rede bloqueada (record): 'record' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/9068.ts` |
| RECORD SÃO PAULO HD | Rede bloqueada (record): 'record' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956165` |
| RECORD TV BAHIA HD | Rede bloqueada (record): 'record' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108522.m3u8` |
| RECORD TV BRASILIA HD | Rede bloqueada (record): 'record' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108523.m3u8` |
| RECORD TV CIDADE CEARA HD | Rede bloqueada (record): 'record' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2178686.m3u8` |
| RECORD TV CORREIO JOAO PESSOA FHD | Rede bloqueada (record): 'record' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1828847.m3u8` |
| RECORD TV GOIAS FHD | Rede bloqueada (record): 'record' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108532.m3u8` |
| RECORD TV MINAS FHD | Rede bloqueada (record): 'record' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108533.m3u8` |
| RECORD TV NEWS FHD | Rede bloqueada (record): 'record' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108534.m3u8` |
| RECORD TV SANTA CATARINA HD | Rede bloqueada (record): 'record' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1828808.m3u8` |
| RECORD TV SP FHD | Rede bloqueada (record): 'record' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108530.m3u8` |
| RECORD TV TROPICAL HD | Rede bloqueada (record): 'record' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1826085.m3u8` |
| RECORD VITÓRIA HD | Rede bloqueada (record): 'record' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956181` |
| Rede TV! Mais (720p) | Rede bloqueada (redetv): 'rede tv' no nome, host não oficial (cdn.live.br1.jmvstream.com) | `https://cdn.live.br1.jmvstream.com/webtv/AVJ-15235/playlist/playlist.m3u8` |
| Rede Universo TV | Rede bloqueada (globo): 'universo' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2302358.m3u8` |
| REDETV FHD | Rede bloqueada (redetv): 'rede tv' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/9074.ts` |
| RedeTV! Parana (1080p) | Rede bloqueada (redetv): 'rede tv' no nome, host não oficial (tv01.zas.media:1936) | `https://tv01.zas.media:1936/redetvparana/redetvparana/playlist.m3u8` |
| SBT FHD | Rede bloqueada (sbt): 'sbt' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/9082.ts` |
| SBT Interior (720p) | Rede bloqueada (record): 'r7' no nome, host não oficial (cdn.jmvstream.com) | `https://cdn.jmvstream.com/w/LVW-10801/LVW10801_Xvg4R0u57n/playlist.m3u8` |
| SBT JORNAL (PE) HD | Rede bloqueada (sbt): 'sbt' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108555.m3u8` |
| SBT Nacional (1080p) | Rede bloqueada (sbt): 'sbt' no nome, host não oficial (cdn.live.br1.jmvstream.com) | `https://cdn.live.br1.jmvstream.com/w/LVW-10801/LVW10801_Xvg4R0u57n/chunklist.m3u8` |
| SBT PR HD | Rede bloqueada (sbt): 'sbt' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108564.m3u8` |
| SBT RS HD | Rede bloqueada (sbt): 'sbt' no nome, host não oficial (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/91907.ts` |
| SBT SP SD | Rede bloqueada (sbt): 'sbt' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108536.m3u8` |
| SBT TV ALTEROSA FHD | Rede bloqueada (sbt): 'sbt' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108560.m3u8` |
| SBT TV ARATU BAHIA HD | Rede bloqueada (sbt): 'sbt' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108552.m3u8` |
| SBT TV BRASILIA HD | Rede bloqueada (sbt): 'sbt' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108550.m3u8` |
| SBT TV CAMPINAS FHD | Rede bloqueada (sbt): 'sbt' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108563.m3u8` |
| SBT TV HD PIAUI | Rede bloqueada (sbt): 'sbt' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1109281.m3u8` |
| SBT TV HD RN | Rede bloqueada (sbt): 'sbt' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1109283.m3u8` |
| SBT TV JORNAL RECIFE SD | Rede bloqueada (sbt): 'sbt' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108539.m3u8` |
| SBT TV RBS FHD | Rede bloqueada (sbt): 'sbt' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108559.m3u8` |
| SBT TV RS HD | Rede bloqueada (sbt): 'sbt' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108549.m3u8` |
| SBT TV SERRA DOURADA FHD | Rede bloqueada (sbt): 'sbt' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108565.m3u8` |
| SBT TV SP FHD | Rede bloqueada (sbt): 'sbt' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108556.m3u8` |
| SBT TV TAMBAU PARAIBA | Rede bloqueada (sbt): 'sbt' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1828846.m3u8` |
| SBT VTV CAMPINAS SD | Rede bloqueada (sbt): 'sbt' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108543.m3u8` |
| SBT+ Novelas | Rede bloqueada (sbt): 'sbt' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2295671.m3u8` |
| SBT+ Tvzyn | Rede bloqueada (sbt): 'sbt' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2295676.m3u8` |
| Sony Channel (Brazil) (720p) | Canal pago internacional bloqueado: 'sony' no nome (170.83.16.50) | `http://170.83.16.50/SONY_CHANNEL/index.m3u8` |
| Sony Channel FHD | Canal pago internacional bloqueado: 'sony' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/17842.m3u8` |
| SONY MOVIES FHD | Canal pago internacional bloqueado: 'sony' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/955715` |
| Star Trek | Canal pago internacional bloqueado: 'star' no nome (jmp2.uk) | `https://jmp2.uk/plu-5f99ac4fded33000078f29ab.m3u8` |
| STUDIO UNIVERSAL FHD | Canal pago internacional bloqueado: 'universal' no nome (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/9115.ts` |
| Studio Universal Latin America Brazil (720p) | Canal pago internacional bloqueado: 'universal' no nome (187.102.210.46) | `http://187.102.210.46/universo/index.m3u8` |
| TCM 10 HD (1080p) | Canal pago internacional bloqueado: 'tcm' no nome (live.tcm10.com.br) | `https://live.tcm10.com.br/tcm10hd/stream.m3u8` |
| TCM FHD | Canal pago internacional bloqueado: 'tcm' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1101749.m3u8` |
| TELECINE ACTION FHD | Canal pago internacional bloqueado: 'telecine' no nome (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/9126.ts` |
| TELECINE CULT FHD | Canal pago internacional bloqueado: 'telecine' no nome (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/11770.ts` |
| TELECINE FUN FHD | Canal pago internacional bloqueado: 'telecine' no nome (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/9129.ts` |
| TELECINE PIPOCA FHD | Canal pago internacional bloqueado: 'telecine' no nome (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/9131.ts` |
| TELECINE PREMIUM FHD | Canal pago internacional bloqueado: 'telecine' no nome (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/9133.ts` |
| TELECINE TOUCH FHD | Canal pago internacional bloqueado: 'telecine' no nome (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/9135.ts` |
| TERRA VIVA HD | Rede bloqueada (globo): 'viva' no nome, host não oficial (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/956220` |
| The Pet Collective Brazil (720p) | Canal pago internacional bloqueado: 'tc' no nome (jmp2.uk) | `https://jmp2.uk/plu-5f515ebac01c0f00080e8439.m3u8` |
| TLC FHD | Canal pago internacional bloqueado: 'tlc' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/955871` |
| TLC Latin America Brazil (720p) | Canal pago internacional bloqueado: 'tlc' no nome (79.127.238.228:14433) | `http://79.127.238.228:14433` |
| TNT Series 4K | Canal pago internacional bloqueado: 'tnt' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1107728.m3u8` |
| Tooncast Brasil | Canal pago internacional bloqueado: 'tooncast' no nome (srv2.zcast.com.br) | `https://srv2.zcast.com.br/guilherme3439/guilherme3439/playlist.m3u8` |
| Tooncast Brazil (720p) | Canal pago internacional bloqueado: 'tooncast' no nome (170.83.16.50) | `http://170.83.16.50/TOONCAST/index.m3u8` |
| TOONCAST FHD | Canal pago internacional bloqueado: 'tooncast' no nome (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/125443.ts` |
| TruTV SD | Canal pago internacional bloqueado: 'truTV' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/408358.m3u8` |
| TV CULTURA FHD | Rede bloqueada (cultura): 'tvcultura' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1783961.m3u8` |
| TV GAZETA VITÓRIA ES FHD | Canal pago internacional bloqueado: 'a&e' no nome (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1168959.ts` |
| TV Globo Brasilia (1080p) | Rede bloqueada (globo): 'globo' no nome, host não oficial (79.127.238.228:14173) | `http://79.127.238.228:14173` |
| UNIVERSAL CHANNEL FHD | Canal pago internacional bloqueado: 'universal' no nome (feliznatalxp.live:80) | `http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/21682.ts` |
| Universal Studio FHD | Canal pago internacional bloqueado: 'universal' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/18040.m3u8` |
| US: A&E HD | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583730.m3u8` |
| US: Action MAX HD | Canal pago internacional bloqueado: 'max' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583731.m3u8` |
| US: Aljazeera English HD | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583563.m3u8` |
| US: AMC HD | Canal pago internacional bloqueado: 'amc' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583729.m3u8` |
| US: Animal Planet HD | Canal pago internacional bloqueado: 'animal planet' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583441.m3u8` |
| US: Boomerang HD | Canal pago internacional bloqueado: 'boomerang' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583540.m3u8` |
| US: BOX Offic: 01 HD | Rede bloqueada (globo): 'off' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583740.m3u8` |
| US: Cartoon Network HD | Canal pago internacional bloqueado: 'cartoon' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583541.m3u8` |
| US: Cinemax 5 HD | Canal pago internacional bloqueado: 'cinemax' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583749.m3u8` |
| US: Cinemax 5 Starmax HD | Canal pago internacional bloqueado: 'cinemax' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583743.m3u8` |
| US: Cinemax Action MAX EAST HD | Canal pago internacional bloqueado: 'cinemax' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583744.m3u8` |
| US: Cinemax MORE HD | Canal pago internacional bloqueado: 'cinemax' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583745.m3u8` |
| US: Discovery Channel HD | Canal pago internacional bloqueado: 'discovery' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583448.m3u8` |
| US: Discovery History HD | Canal pago internacional bloqueado: 'discovery' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583455.m3u8` |
| US: Discovery TLC Pacific HD | Canal pago internacional bloqueado: 'discovery' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583450.m3u8` |
| US: Discovery Velocity HD | Canal pago internacional bloqueado: 'discovery' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583451.m3u8` |
| US: Disney JR HD | Canal pago internacional bloqueado: 'disney+' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583546.m3u8` |
| US: Disney Junior HD | Canal pago internacional bloqueado: 'disney+' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583547.m3u8` |
| US: Disney Junior Pacific HD | Canal pago internacional bloqueado: 'disney+' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583544.m3u8` |
| US: Disney XD EAST HD | Canal pago internacional bloqueado: 'disney+' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583545.m3u8` |
| US: FOOD Network (east) HD | Canal pago internacional bloqueado: 'food network' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583503.m3u8` |
| US: FOOD Network HD | Canal pago internacional bloqueado: 'food network' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583508.m3u8` |
| US: FOX 2 HD | Canal pago internacional bloqueado: 'fox' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583580.m3u8` |
| US: FOX Business Network HD | Canal pago internacional bloqueado: 'fox' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583504.m3u8` |
| US: FOX NEWS Channel HD | Canal pago internacional bloqueado: 'fox' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583581.m3u8` |
| US: HBO 2 HD | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583762.m3u8` |
| US: HBO EAST HD | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583764.m3u8` |
| US: HBO Family HD | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583765.m3u8` |
| US: HBO HD | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583761.m3u8` |
| US: HBO WEST HD | Canal pago internacional bloqueado: 'hbo' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583766.m3u8` |
| US: HGTV  HD | Canal pago internacional bloqueado: 'hgtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583461.m3u8` |
| US: HGTV (east) HD | Canal pago internacional bloqueado: 'hgtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583462.m3u8` |
| US: HGTV (west) HD | Canal pago internacional bloqueado: 'hgtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583464.m3u8` |
| US: History Channel FHD | Canal pago internacional bloqueado: 'history' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583463.m3u8` |
| US: IFC FHD | Canal pago internacional bloqueado: 'ifc' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583482.m3u8` |
| US: Investigation Discovery EAST HD | Canal pago internacional bloqueado: 'discovery' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583466.m3u8` |
| US: Lifetime Movie Network HD | Canal pago internacional bloqueado: 'lifetime' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583780.m3u8` |
| US: Lifetime Movies FHD | Canal pago internacional bloqueado: 'lifetime' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583781.m3u8` |
| US: MTV 2 HD | Canal pago internacional bloqueado: 'mtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583710.m3u8` |
| US: MTV LIVE HD | Canal pago internacional bloqueado: 'mtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583711.m3u8` |
| US: MTV U HD | Canal pago internacional bloqueado: 'mtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583712.m3u8` |
| US: Newsmax FHD | Canal pago internacional bloqueado: 'max' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583588.m3u8` |
| US: NICK JR HD | Canal pago internacional bloqueado: 'nick jr' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583548.m3u8` |
| US: Nickelodeon EAST HD | Canal pago internacional bloqueado: 'nickelodeon' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583549.m3u8` |
| US: Nicktoons HD | Canal pago internacional bloqueado: 'nicktoons' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583550.m3u8` |
| US: Showtime NEXT HD | Canal pago internacional bloqueado: 'showtime' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583785.m3u8` |
| US: Showtime Women HD | Canal pago internacional bloqueado: 'showtime' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583787.m3u8` |
| US: SKY Cinema Action HD | Canal pago internacional bloqueado: 'sky' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583788.m3u8` |
| US: SONY Movies HD | Canal pago internacional bloqueado: 'sony' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583790.m3u8` |
| US: Start TV HD | Canal pago internacional bloqueado: 'star' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583798.m3u8` |
| US: Starz Cinema WEST FHD | Canal pago internacional bloqueado: 'star' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583791.m3u8` |
| US: Sundance HD | Canal pago internacional bloqueado: 'sundance' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583784.m3u8` |
| US: TBS HD | Canal pago internacional bloqueado: 'tbs' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583794.m3u8` |
| US: TLC 4K HD | Canal pago internacional bloqueado: 'tlc' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583526.m3u8` |
| US: TNT EAST HD | Canal pago internacional bloqueado: 'tnt' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583529.m3u8` |
| US: Travel Channel HD | Canal pago internacional bloqueado: 'travel channel' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583476.m3u8` |
| US: Travel Channel WEST HD | Canal pago internacional bloqueado: 'travel channel' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583478.m3u8` |
| US: Universal KIDS HD | Canal pago internacional bloqueado: 'universal' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583553.m3u8` |
| US: VH1 (east) HD | Canal pago internacional bloqueado: 'vh1' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583719.m3u8` |
| US: VH1 HD | Canal pago internacional bloqueado: 'vh1' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583716.m3u8` |
| US: VH1 WEST HD | Canal pago internacional bloqueado: 'vh1' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583720.m3u8` |
| USA: MC Throwback JAMZ HD | Canal pago internacional bloqueado: 'amc' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583721.m3u8` |
| USA: MTV HD | Canal pago internacional bloqueado: 'mtv' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583722.m3u8` |
| USA: Universal KIDS HD | Canal pago internacional bloqueado: 'universal' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583554.m3u8` |
| Viva FHD | Rede bloqueada (globo): 'viva' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/18025.m3u8` |
| WARNER CHANNEL FHD | Canal pago internacional bloqueado: 'warner' no nome (airloo.click:8880) | `http://airloo.click:8880/20264972071740/185660543698/955743` |
| XXX +18: Bailey Bae | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621990.m3u8` |
| XXX +18: DudCast.com | Canal pago internacional bloqueado: 'tc' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621970.m3u8` |
| XXX +18: Lets Go Bissexual | Rede bloqueada (globo): 'bis' no nome, host não oficial (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621940.m3u8` |
| XXX +18: OnlyFans: Kyure | Canal pago internacional bloqueado: 'sky' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621871.m3u8` |
| XXX +18: OnlyFans: Skylar Blue | Canal pago internacional bloqueado: 'sky' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621862.m3u8` |
| XXX +18: Trans: Rachael XXS | Canal pago internacional bloqueado: 'a&e' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/4621903.m3u8` |
| XXX Pornstar | Canal pago internacional bloqueado: 'star' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/2176521.m3u8` |
| |US| Cinemax Actionmax HD | Canal pago internacional bloqueado: 'cinemax' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583742.m3u8` |
| |US| Paramount Network HD | Canal pago internacional bloqueado: 'paramount' no nome (celoricdn.online:80) | `http://celoricdn.online:80/live/Lucas1234/Lucas1234/1583783.m3u8` |

## Falharam nos testes (amostra)

Total: 1006 (lista completa em canais-resultados.csv)

| Canal | Fonte | Motivo |
|-------|-------|--------|
| 1001 Noites (480p) | iptv-org BR | codec=h264, altura=0 |
| 24H-A VIDA MODERNA DE ROCKO | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299716.m3u8: Input/output error |
| 24H-ACAMPAMENTO DO LAZLO | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299717.m3u8: Input/output error |
| 24H-AS AVENTURAS DO URSINHO PUFF | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299729.m3u8: Connection timed out |
| 24H-BATES MOTEL S02 | Ramys BR03 | codec=h264, altura=1088 |
| 24H-CAVALEIRO DOS ZODIACO SAINT SEIYA 1 TEMPORADA | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300118.m3u8: Connection timed out |
| 24H-CAVALEIROS DO ZODIACO  SAGA DE ASGARD | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300120.m3u8: Connection timed out |
| 24H-CAVALEIROS DO ZODIACO SAGA TORNEIO GALACTICO | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300122.m3u8: Input/output error |
| 24H-CIENCIA TODO DIA | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300107.m3u8: Connection timed out |
| 24H-CLASSICOS DA DISNEY | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300064.m3u8: Connection timed out |
| 24H-DC COMICS-01 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300135.m3u8: Connection timed out |
| 24H-DC COMICS-CRONOLOGIA | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300144.m3u8: Connection timed out |
| 24H-DC COMICS-DUOLOGIA MULHER MARAVILHA | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300145.m3u8: Connection timed out |
| 24H-DC COMICS-ESQUADRAO SUICIDA | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300146.m3u8: Connection timed out |
| 24H-DC COMICS-LIGA DA JUSTICA | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300152.m3u8: Input/output error |
| 24H-DC COMICS-PENTALOGIA BATMAN | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300153.m3u8: Server returned 404 Not Found |
| 24H-DC COMICS-PENTALOGIA SUPERMAN | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300154.m3u8: Input/output error |
| 24H-DC COMICS-RAIO NEGRO S01 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300155.m3u8: Connection timed out |
| 24H-DC COMICS-THE FLASH S06 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300163.m3u8: Input/output error |
| 24H-DC COMICS-TITANS S01 | Ramys BR03 | timeout 12s |
| 24H-DC COMICS-TITANS S02 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300166.m3u8: Connection timed out |
| 24H-DC COMICS-TRILOGIA BATMAN | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300167.m3u8: Connection timed out |
| 24H-DINO BOY E O VALE PERDIDO | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300057.m3u8: Input/output error |
| 24H-DUCK DODGERS | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300030.m3u8: Input/output error |
| 24H-DUDLEY DO RIGHT OF THE MOUNTIES | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300032.m3u8: Input/output error |
| 24H-EL CHAPO S01 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300186.m3u8: Connection timed out |
| 24H-EL CHAPO S02 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300187.m3u8: Input/output error |
| 24H-EL CHAPO S023 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300188.m3u8: Connection timed out |
| 24H-EU A PATROA E AS CRIANCAS S03 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300183.m3u8: Input/output error |
| 24H-FILA DE PIADAS | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300103.m3u8: Connection timed out |
| 24H-FRIENDS S07 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300195.m3u8: Input/output error |
| 24H-FRIENDS S08 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300196.m3u8: Connection timed out |
| 24H-GAME OF THRONES S02 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300200.m3u8: Connection timed out |
| 24H-GAME OF THRONES S04 | Ramys BR03 | timeout 12s |
| 24H-GERSON ALBUQUERQUE | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300099.m3u8: Connection timed out |
| 24H-HANTARO | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299991.m3u8: Connection timed out |
| 24H-HILDA | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300004.m3u8: Connection timed out |
| 24H-ICARLY S01 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300207.m3u8: Connection timed out |
| 24H-ICARLY S03 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300209.m3u8: Input/output error |
| 24H-ICARLY S04 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300210.m3u8: Connection timed out |
| 24H-ICARLY S07 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300213.m3u8: Connection timed out |
| 24H-KUNG FU PANDA | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299966.m3u8: Connection timed out |
| 24H-MARVEL-CAPITAO AMERICA | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300293.m3u8: Input/output error |
| 24H-MARVEL-THOR | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300323.m3u8: Input/output error |
| 24H-NARCOS S02 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300215.m3u8: Connection timed out |
| 24H-NARCOS S03 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300216.m3u8: Connection timed out |
| 24H-NATUREZA S01 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300110.m3u8: Input/output error |
| 24H-NATUREZA S02 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300111.m3u8: Connection timed out |
| 24H-NATUREZA S03 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300112.m3u8: Connection timed out |
| 24H-NATUREZA S04 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300113.m3u8: Connection timed out |
| 24H-O CHEFINHO | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299846.m3u8: Connection timed out |
| 24H-O PRINCIPE DRAGAO | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299857.m3u8: Connection timed out |
| 24H-OCEANO | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300108.m3u8: Connection timed out |
| 24H-OS BARBIXAS | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300109.m3u8: Connection timed out |
| 24H-OS SIMPSONS S27 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299909.m3u8: Connection timed out |
| 24H-OS VIAJANTES DE MAYFLOWER | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299829.m3u8: Connection timed out |
| 24H-OVERMAN | Ramys BR03 | codec=h264, altura=0 |
| 24H-PAPALEGUAS E COIOTE | Ramys BR03 | codec=h264, altura=0 |
| 24H-PARA RELAXAR E DORMIR | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300090.m3u8: Connection timed out |
| 24H-PARTOBA | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300097.m3u8: Connection timed out |
| 24H-PICOLINO | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299802.m3u8: Connection timed out |
| 24H-RICK E MORTY 1 TEMPORADA | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300217.m3u8: Connection timed out |
| 24H-RICK E MORTY 4 TEMPORADA | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300220.m3u8: Connection timed out |
| 24H-SAI DE BAIXO S03 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300082.m3u8: Connection timed out |
| 24H-SAI DE BAIXO S05 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300084.m3u8: Connection timed out |
| 24H-SHE-RA | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2299781.m3u8: Connection timed out |
| 24H-SMALLVILLE S01 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300221.m3u8: Connection timed out |
| 24H-SMALLVILLE S03 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300223.m3u8: Connection timed out |
| 24H-SMALLVILLE S05 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300225.m3u8: Connection timed out |
| 24H-SOBRENATURAL S12 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300242.m3u8: Input/output error |
| 24H-SOUTH PARK S05 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300251.m3u8: Connection timed out |
| 24H-SOUTH PARK S15 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300261.m3u8: Connection timed out |
| 24H-SOUTH PARK S16 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300262.m3u8: Connection timed out |
| 24H-SOUTH PARK S19 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300265.m3u8: Connection timed out |
| 24H-THE BIG BANG THEORY S01 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300267.m3u8: Connection timed out |
| 24H-UM MALUCO NO PEDA S04 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300283.m3u8: Connection timed out |
| 24H-ZORRA TOTAL 2007 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300076.m3u8: Connection timed out |
| 3 PALAVRINHAS | Ramys Canais | codec=h264, altura=0 |
| 9 - São Miguel do Guamá | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/594837.ts: Connection timed out |
| 99FM Belém PA | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/594677.ts: Input/output error |
| [+18] ADULTO 07 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955615: Connection timed out |
| [+18] ADULTO 23 | Ramys BR02 | timeout 12s |
| [+18] ADULTO 25 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955633: Connection timed out |
| [+18] ADULTO 26 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955634: Connection timed out |
| [+18] ADULTO 27 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955635: Connection timed out |
| [+18] ADULTO 28 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955636: Connection timed out |
| [+18] ADULTO 30 | Ramys BR02 | timeout 12s |
| [+18] ADULTO 34 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955642: Server returned 404 Not Found |
| [+18] ADULTO 37 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955645: Server returned 404 Not Found |
| [+18] ADULTO 45 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955653: Server returned 404 Not Found |
| [+18] ADULTO 51 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955659: Server returned 404 Not Found |
| [+18] ADULTO 55 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955663: Server returned 404 Not Found |
| [+18] ADULTO 56 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955664: Input/output error |
| [+18] ADULTO 57 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955665: Server returned 404 Not Found |
| [+18] ADULTO 64 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955672: Server returned 404 Not Found |
| [+18] ADULTO 74 | Ramys BR02 | timeout 12s |
| [24H] BABY SHARK | Ramys BR02 | codec=h264, altura=0 |
| [24H] BATMAN: A SÉRIE ANIMADA | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956321: Input/output error |
| [24H] CIÊNCIA TODO DIA | Ramys BR02 | codec=h264, altura=0 |
| [24H] DIGIMON | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956318: Server returned 404 Not Found |
| [24H] FAMÍLIA DINOSSAUROS | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956409: Input/output error |
| [24H] LARGADOS E PELADOS: LATINOS | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956399: Server returned 404 Not Found |
| [24H] MR BEAST | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956414: Input/output error |
| [24H] O INCRÍVEL MUNDO DE GUMBALL | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956329: Server returned 404 Not Found |
| [24H] O MÁSKARA | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956347: Input/output error |
| [24H] OPERAÇÃO FRONTEIRA: BRASIL | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956390: Server returned 404 Not Found |
| [24H] PATATI PATATÁ | Ramys BR02 | codec=h264, altura=0 |
| [24H] QUILOS MORTAIS | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956391: Server returned 404 Not Found |
| [24H] RICK E MORTY | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956327: Server returned 404 Not Found |
| [24H] SONIC THE HEDGEHOG | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956386: Server returned 404 Not Found |
| [24H] TRÊS ESPIÃS DEMAIS | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956345: Server returned 404 Not Found |
| [24H] UMA FAMÍLIA DA PESADA | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956325: Server returned 404 Not Found |
| [24H] VOCÊ SABIA? | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956415: Server returned 404 Not Found |
| [24H] X-MEN: EVOLUTION | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956342: Input/output error |
| [24H] YIN YANG YO! | Ramys BR02 | codec=h264, altura=0 |
| A CASA DO MICKEY | Ramys Canais | codec=h264, altura=0 |
| A FAZENDA 18 01 | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/2470061.ts: Server returned 404 Not Found |
| A FAZENDA 18 02 | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/2470062.ts: Server returned 404 Not Found |
| A FAZENDA 18 03 | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/2470063.ts: Server returned 404 Not Found |
| A FAZENDA 18 04 | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/2470064.ts: Server returned 404 Not Found |
| A FAZENDA 18 05 | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/2470065.ts: Server returned 404 Not Found |
| A FAZENDA 18 06 | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/2470066.ts: Server returned 404 Not Found |
| A FAZENDA 18 MOSAICO | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/2470067.ts: Server returned 404 Not Found |
| A HORA DE AVENTURA | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169273.ts: Server returned 5XX Server Error reply |
| A PANTERA COR DE ROSA | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169205.ts: Server returned 5XX Server Error reply |
| A PATROA E AS CRIANÇAS | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956400: Server returned 404 Not Found |
| A PEQUENA SEREIA | Ramys Canais | codec=mpeg4, altura=480 |
| A&E FHD | Ramys Canais | codec=h264, altura=0 |
| ABM axé music BA | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/594819.ts: Server returned 400 Bad Request |
| ACELERADOS HD | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956051: Connection timed out |
| Aeroporto Internacional do Rio de Janeiro | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/594760.ts: Input/output error |
| Agogô carioca RJ | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/594820.ts: Server returned 404 Not Found |
| AGRO MAIS FHD | Ramys BR02 | timeout 12s |
| AgroBrasil TV | Free-TV BR | http://45.162.230.234:1935/agrobrasiltv/agrobrasiltv/playlist.m3u8: Connection timed out |
| AgroBrasil TV (720p) [Not 24/7] | iptv-org BR | http://45.162.230.234:1935/agrobrasiltv/agrobrasiltv/playlist.m3u8: Connection timed out |
| ALADIN 01 | Ramys Canais | codec=h264, altura=0 |
| Alpha Channel (720p) | iptv-org BR | https://5b01a3d32b65c.streamlock.net:1936/tvalpha/tvalpha/playlist.m3u8: Connection timed out |
| AMC FHD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/23687.ts: Server returned 5XX Server Error reply |
| AMERICAN DAD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169206.ts: Server returned 404 Not Found |
| Angel TV Portuguese (720p) | iptv-org BR | timeout 12s |
| ANIMAL PLANET FHD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/304491.ts: Server returned 5XX Server Error reply |
| Antenne Bayern Coffee Music Alemanha | Ramys Canais | sem stream de vídeo |
| Apenas Acústico | Ramys Canais | sem stream de vídeo |
| APENAS UM SHOW | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169277.ts: Server returned 404 Not Found |
| ARG : Telenord Corrientes HD | Ramys BR03 | timeout 12s |
| ARG: 5TV HD | Ramys BR03 | timeout 12s |
| ARG: America 2 HQ HD | Ramys BR03 | timeout 12s |
| ARG: Canal 4 HD | Ramys BR03 | timeout 12s |
| ARG: Cronica HD | Ramys BR03 | timeout 12s |
| ARG: EL Nueve SD | Ramys BR03 | timeout 12s |
| ARG: Encuentro HD | Ramys BR03 | timeout 12s |
| ARG: NET TV HD | Ramys BR03 | timeout 12s |
| AS AVENTURAS DE SUNNY BUNNIES 24 HS | Ramys Canais | codec=h264, altura=0 |
| AS MENINAS SUPER PODEROSAS 24 HS | Ramys Canais | codec=h264, altura=0 |
| AS TARTARUGAS NINJA | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169263.ts: Server returned 5XX Server Error reply |
| AS TARTARUGAS NINJAS | Ramys Canais | sem stream de vídeo |
| ATHLETICO - PR X SÃO PAULO 01 ÁS: 21:30 | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/630866.ts: Server returned 404 Not Found |
| ATHLETICO - PR X SÃO PAULO 02 ÁS: 21:30 | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/594008.ts: Server returned 404 Not Found |
| AXN (Portugal) (1080p) | iptv-org PT | http://188.115.15.121:8000/play/a02z: Connection timed out |
| AXN FHD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/23691.ts: Server returned 5XX Server Error reply |
| AXN White (United States) Portugal (576p) | iptv-org PT | http://188.115.15.121:8000/play/a01u: Connection timed out |
| Axé Brasil BA | Ramys Canais | sem stream de vídeo |
| BABY LOONEY TOONES | Ramys Canais | codec=h264, altura=0 |
| BAHIA X ATLÉTICO - MG 01 ÁS: 21:30 | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/592536.ts: Server returned 404 Not Found |
| BAHIA X ATLÉTICO - MG 02 ÁS: 21:30 | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/257414.ts: Server returned 404 Not Found |
| Band FM Bahia | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/594788.ts: Connection reset by peer |
| Band News  Goiânia | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/594762.ts: End of file |
| BAND NEWS FHD | Ramys Canais | codec=h264, altura=0 |
| Band News RJ | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/594802.ts: Input/output error |
| BAND SP FHD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/20525.ts: Server returned 404 Not Found |
| BAND SPORTS FHD | Ramys Canais | codec=h264, altura=0 |
| BAND TV PARANA FHD | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108584.m3u8: Input/output error |
| Barra Funda SP | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/594822.ts: Input/output error |
| BATMAN DO FUTURO | Ramys Canais | codec=h264, altura=0 |
| BEBÊ OGGY 24 HS | Ramys Canais | sem stream de vídeo |
| BIG BANG THEORY | Ramys Canais | codec=h264, altura=0 |
| Blitstv | iptv-org BR | codec=h264, altura=0 |
| BM&C NEWS FHD | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956266: Server returned 404 Not Found |
| Boas Novas (1080p) | iptv-org BR | https://cdn.jmvstream.com/w/LVW-9375/LVW9375_6i0wPBCHYc/playlist.m3u8: Server returned 404 Not Found |
| BOB ESPONJA 02 | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169290.ts: Server returned 5XX Server Error reply |
| BOB ESPONJA 03 | Ramys Canais | codec=h264, altura=0 |
| BOBS BURGERS 01 | Ramys Canais | codec=h264, altura=0 |
| Brasileirão Série C 01 HD (Eventos) | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300874.m3u8: Input/output error |
| BUNDESLIGA 8 HD (PPV) | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/1108716.m3u8: Input/output error |
| Cabo Frio TV (720p) | iptv-org BR | https://59f2354c05961.streamlock.net:1443/ararutv/_definst_/ararutv/playlist.m3u8: Connection timed out |
| CAM 01: A Fazenda | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955684: Server returned 404 Not Found |
| CAM 02: A Fazenda | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955685: Server returned 404 Not Found |
| CAM 03: A Fazenda | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955686: Server returned 404 Not Found |
| CAM 04: A Fazenda | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955687: Server returned 404 Not Found |
| CAM 05: A Fazenda | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955688: Server returned 404 Not Found |
| CAM 06: A Fazenda | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955689: Server returned 404 Not Found |
| CAM 07: A Fazenda Mosaico | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955690: Server returned 404 Not Found |
| Campeonato Alagoano 02 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300877.m3u8: Input/output error |
| Campeonato Paranaense 01 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300889.m3u8: Input/output error |
| Campeonato Piauiense 01 | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/2300895.m3u8: Input/output error |
| Canal 25 Jundiai (404p) [Not 24/7] | iptv-org BR | https://stream01.msolutionbrasil.com.br/hls/canal25/live.m3u8: Server returned 404 Not Found |
| CANAL DO ARTESANATO HD | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956048: Server returned 404 Not Found |
| Canal do Criador (1080p) | iptv-org BR | https://607d2a1a47b1f.streamlock.net/crur/smil:canaldocriador.smil/playlist.m3u8: Input/output error |
| Canal Educacao (720p) | iptv-org BR | http://45.177.114.115/CANAL_EDUCACAO/index.m3u8: Connection timed out |
| CANAL FUTURA FHD | Ramys BR02 | codec=h264, altura=0 |
| CANAL GOAT 01 | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/275100.ts: Server returned 404 Not Found |
| CANAL GOAT 02 | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/289540.ts: Server returned 404 Not Found |
| CANAL GOAT 03 | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/289541.ts: Server returned 404 Not Found |
| CANAL GOV HD | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956226: Server returned 404 Not Found |
| Canal Libras (720p) | iptv-org BR | https://canallibras-stream.ebc.com.br/mux_video_ts/index-1.m3u8: Server returned 400 Bad Request |
| Canal Macau (720p) [Not 24/7] | iptv-org PT | https://live3.tdm.com.mo/ch2/ch2.live/playlist.m3u8: Connection timed out |
| CANAL OFF FHD | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955843: Input/output error |
| Canal Ricos (480p) | iptv-org BR | https://5d82644094cc0.streamlock.net/ricostv/ricostv/playlist.m3u8: Connection timed out |
| Canal Saude | iptv-org BR | https://eitv7.cdn.broadpeak.io/account351-i1495/event/canalsaude/format720p.m3u8: Server returned 403 Forbidden (access  |
| Canal UOL (1080p) | iptv-org BR | timeout 12s |
| CANAL WOOHOO FHD | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955892: Server returned 404 Not Found |
| CARTOON NETWOORK HD ¹ | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/38015.ts: Server returned 5XX Server Error reply |
| Cartoon Network (United States) West (1080p) [Geo-blocked] | iptv-org PT | http://212.5.144.156:8080/cartoon/index.m3u8: Server returned 403 Forbidden (access denied) |
| CARTOON NETWORK FHD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/8698.ts: Server returned 5XX Server Error reply |
| CARTOONITO FHD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/8687.ts: Server returned 404 Not Found |
| CAZÉ TV HD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/227520.ts: Server returned 5XX Server Error reply |
| CAZÉTV 01 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956010: Input/output error |
| CAZÉTV 02 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956011: Server returned 404 Not Found |
| CAZÉTV 03 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956012: Server returned 404 Not Found |
| CAZÉTV 04 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956013: Server returned 404 Not Found |
| CAZÉTV 05 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956014: Server returned 404 Not Found |
| CAZÉTV 06 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956015: Server returned 404 Not Found |
| CAZÉTV 07 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956016: Server returned 404 Not Found |
| CAZÉTV 08 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956017: Server returned 404 Not Found |
| CHAPOLIN | Ramys Canais | codec=h264, altura=0 |
| CHAPOLIN COLORADO | Ramys Canais | codec=h264, altura=0 |
| CHAVES | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169218.ts: Server returned 404 Not Found |
| CHAVES DESENHO | Ramys Canais | codec=h264, altura=0 |
| Cidade 99.1 | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/594761.ts: Connection timed out |
| CINE SKY 01 | Ramys Canais | codec=h264, altura=0 |
| CINE SKY 02 | Ramys Canais | codec=h264, altura=0 |
| CINE SKY 03 | Ramys Canais | codec=h264, altura=0 |
| CINE SKY 05 | Ramys Canais | codec=h264, altura=0 |
| CINEMAX FHD | Ramys Canais | codec=h264, altura=0 |
| Cinturao Verde | iptv-org BR | https://play.redecinturaoverde.com.br/playlist.m3u8: Invalid data found when processing input |
| CL: FOX Sports 1 HD | Ramys BR03 | timeout 12s |
| CLUBE 105.5 FM | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/594830.ts: Server returned 404 Not Found |
| CNN BRASIL FHD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/8711.ts: Server returned 404 Not Found |
| CNN PT | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/1492741: Invalid data found when processing input |
| CO: ATN Televisión HD | Ramys BR03 | timeout 12s |
| CO: Cable Noticias FHD | Ramys BR03 | timeout 12s |
| CO: Canal Capital HD | Ramys BR03 | timeout 12s |
| CO: Canal Institucional HD | Ramys BR03 | timeout 12s |
| CO: Cantinazo HD | Ramys BR03 | timeout 12s |
| CO: CITY TV (movil) HD | Ramys BR03 | timeout 12s |
| CO: DirecTV Sports PLUS HD | Ramys BR03 | timeout 12s |
| CO: EL Tiempo HD | Ramys BR03 | timeout 12s |
| CO: HOLA TV HD | Ramys BR03 | timeout 12s |
| CO: Musica Tropical HD | Ramys BR03 | timeout 12s |
| CO: Ntn24 HD | Ramys BR03 | timeout 12s |
| CO: Pasiones FULL HD | Ramys BR03 | timeout 12s |
| CO: Pasiones HD | Ramys BR03 | timeout 12s |
| CO: RCN FULL HD | Ramys BR03 | timeout 12s |
| CO: RCN Novelas SD | Ramys BR03 | timeout 12s |
| CO: RCN Nuestra TELE INT. FHD | Ramys BR03 | timeout 12s |
| CO: Suram TV HD | Ramys BR03 | timeout 12s |
| CO: Teleantioquia (movil) HD | Ramys BR03 | timeout 12s |
| CO: Telecafe (movil) HD | Ramys BR03 | timeout 12s |
| CO: Telecaribe (movil) HD | Ramys BR03 | http://celoricdn.online:80/live/Lucas1234/Lucas1234/1584034.m3u8: Input/output error |
| CO: Telecaribe HD | Ramys BR03 | timeout 12s |
| CO: Teleisla SD | Ramys BR03 | timeout 12s |
| CO: Telemedellin HD | Ramys BR03 | timeout 12s |
| CO: Telepacifico (movil) HD | Ramys BR03 | timeout 12s |
| COCORICÓ | Ramys Canais | codec=h264, altura=0 |
| COM Brasil (720p) | iptv-org BR | timeout 12s |
| COMBATE FHD | Ramys Canais | codec=h264, altura=0 |
| Conexão Reggae AM | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/594784.ts: Connection refused |
| CRUZEIRO X INTERNACIONAL 01 ÁS: 21:30 | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1140854.ts: Server returned 404 Not Found |
| CRUZEIRO X INTERNACIONAL 02 ÁS: 21:30 | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/630868.ts: Server returned 404 Not Found |
| CULTURA FHD | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956204: Input/output error |
| Cultura Para (720p) | iptv-org BR | http://170.84.165.204/CANAL_21_HD/index.m3u8: Server returned 403 Forbidden (access denied) |
| CURTA! FHD | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/955840: Server returned 404 Not Found |
| DAZN 01 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956036: Server returned 404 Not Found |
| DAZN 02 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956037: Server returned 404 Not Found |
| DAZN 03 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956038: Server returned 404 Not Found |
| DAZN 04 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956039: Server returned 404 Not Found |
| DAZN 05 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956040: Server returned 404 Not Found |
| DAZN 06 | Ramys BR02 | http://airloo.click:8880/20264972071740/185660543698/956041: Server returned 404 Not Found |
| DAZN FHD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/54928.ts: Server returned 404 Not Found |
| DESENCANTO | Ramys Canais | codec=h264, altura=0 |
| DESENHOS BIBLICOS | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169222.ts: Server returned 404 Not Found |
| DISCOVERY CHANNEL FHD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/8735.ts: Server returned 404 Not Found |
| DISCOVERY HOME & HEALT HD ¹ | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/93902.ts: Server returned 5XX Server Error reply |
| DISCOVERY KIDS FHD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/8742.ts: Server returned 5XX Server Error reply |
| DISCOVERY SCIENCE FHD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/8745.ts: Server returned 5XX Server Error reply |
| DISCOVERY THEATER FHD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/8748.ts: Server returned 5XX Server Error reply |
| DISCOVERY TURBO FHD | Ramys Canais | timeout 12s |
| Discovery World Brazil (720p) [Geo-blocked] | iptv-org BR | http://15.204.246.24:8080/DiscoveryWorldHD/index.m3u8: Server returned 403 Forbidden (access denied) |
| DISCOVERY WORLD FHD | Ramys Canais | timeout 25s |
| DISNEY + 01 HD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169095.ts: Server returned 5XX Server Error reply |
| DISNEY + 02 HD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169096.ts: Server returned 404 Not Found |
| DISNEY + 03 HD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169097.ts: Server returned 404 Not Found |
| DISNEY + 04 HD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169098.ts: Server returned 5XX Server Error reply |
| DISNEY + 05 HD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169099.ts: Server returned 404 Not Found |
| DISNEY + 06 HD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169100.ts: Server returned 404 Not Found |
| DISNEY + 07 HD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169101.ts: Server returned 404 Not Found |
| DISNEY + 08 HD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169102.ts: Server returned 404 Not Found |
| DISNEY + 09 HD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169103.ts: Server returned 404 Not Found |
| DISNEY + 10 HD | Ramys Canais | http://feliznatalxp.live:80/3llohwk4g9/kwf099q30o/1169104.ts: Server returned 404 Not Found |
| Disney Channel (Portugal) (1080p) | iptv-org PT | http://151.80.18.177:86/Disney_Channel_HD/index.m3u8: Connection timed out |

## Arquivos gerados

- `canais-testados.json` - 1649 canais (16 originais + 1633 recomendados)
- `canais-testados-todos.m3u` - 2157 canais aprovados (recomendados + excluídos por política)
- `canais-resultados.csv` - resultado individual dos 3163 canais únicos
