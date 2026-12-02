# Inteligência de Audiência — @sofatosnutricao (SFN)
_Documento vivo mantido pela rotina semanal de estudo. SOMENTE análise — não publica, não comenta, não interage._
_Última execução: 2026-12-02 (10ª execução)_

---

## PERFIL ATUAL DA AUDIÊNCIA
_(resumo que evolui a cada semana — leia isto primeiro)_

### Quem são
- **Demografia ainda NÃO medida por dado próprio** (idade, gênero, país/cidade, `online_followers` seguem **desconhecidos**). Bloqueio inalterado e reconfirmado em **02/12 (10ª rodada)**: o `.env` do Mac (`SFN/Instagram Agent/.env`, mtime **26/08**, não mudou) traz um `INSTAGRAM_ACCESS_TOKEN` de 306 chars **EXPIRADO desde 26/08/2026** — `GET /{ig-id}` devolve **OAuthException 190** ("Session has expired on 26-Aug-26"). O `INSTAGRAM_BUSINESS_ACCOUNT_ID`/`FACEBOOK_APP_ID` do `.env` são placeholders ("your_..."); o id real é `17841472609243044` (em `data/performance_history.json`/`account`). O token válido da Página segue só como **Secret do GitHub Actions**, inalcançável a esta rotina. **Não há arquivo de demografia/comentários commitado** em `data/`. Ver "Demografia — bloqueio".
- **Base: 8.845 seguidores** (snapshot do bootstrap de **22/11**, `account.followers_count`; `media_count` 211). Série semanal: …9.516 → 9.086 (−430) → 8.850 (−236) → **8.845 (−5)**. **A sangria praticamente PAROU** — depois de duas quedas grandes, a conta estabilizou (2ª derivada positiva: −430 → −236 → −5). Conta `sofatosnutricao`.
- Perfil presumido pelo nicho (hipótese, **não medido**): público brasileiro de endurance (corrida, ciclismo, triatlo) interessado em nutrição esportiva baseada em evidência.

### O que engaja (medido em 232 posts com métricas reais; coleta "import" de **22/11/2026**; 237 posts no total)
> **1ª leitura de AUDIÊNCIA sobre a coleta de 22/11** (a revisão estratégica já a consumiu; este doc estava em 15/11). **232 posts medidos** (eram 219). Os 5 sem métrica são os mais recentes (publicados 22/11–01/12, coletados antes de maturar). Não há coleta mais nova que 22/11. Tudo abaixo vem dessa coleta.

- **Carrossel e estático engajam ~3× mais que Reel — padrão forte e repetido em 9 coletas.** Normalizado por alcance (mediana das razões; só posts com reach>0):

  | formato | n | alcance mediano | saves/r | shares/r | comments/r | likes/r | **interações/r** |
  |---|---|---|---|---|---|---|---|
  | **carrossel** | 120 | 292 | 0,0117 | 0,0081 | 0,0000 | 0,0367 | **0,0634** |
  | **estático** | 35 | 197 | 0,0121 | 0,0071 | 0,0000 | 0,0331 | **0,0524** |
  | reel | 77 | 256 | 0,0052 | 0,0000 | 0,0000 | 0,0110 | **0,0186** |

  **Leitura de audiência:** o Reel **não sofre de falta de alcance** (256, perto do carrossel 292) — ele **recebe alcance e não converte**: interações/alcance **3,4× menor** (0,019 vs 0,063) e mediana de **shares = 0**. Para este público, o valor está no material **salvável/compartilhável** (carrossel de referência), não no vídeo. Reel = experimento controlado, só quando o conteúdo é intrinsecamente visual.

- **Top 10% vs bottom 25% (por interações/alcance) — o formato separa quase sozinho:**
  - **Top 10% (n=23):** inter/r mediano **0,118**, alcance mediano 459 — **20 carrosséis, 2 reels, 1 estático**. Temas: how-to/mecanismo prático (carga de carbo passo a passo, beta-alanina uso correto, cãibra = reflexo neural, suco de picles, habituação à cafeína, ferro só com deficiência).
  - **Bottom 25% (n=58):** inter/r mediano **0,012**, alcance mediano 194 — **47 reels, 7 carrosséis, 4 estáticos**. Temas: **comparação de produto "rótulo lado a lado"** e **notícia** (tempo de Ironman do Magnus Ditlev, suspensão por EPO da Jepchirchir).

- **Pilar de conteúdo — "products" é o mais fraco da conta (achado forte, n=25):**

  | pilar | n | inter/r mediano | saves/r | alcance mediano |
  |---|---|---|---|---|
  | hydration | 5 | 0,0737 | 0,0142 | 343 |
  | nutrition | 3 | 0,0701 | 0,0166 | 301 |
  | supplements | 16 | 0,0696 | 0,0122 | 243 |
  | recovery | 12 | 0,0567 | 0,0105 | 286 |
  | fueling | 13 | 0,0524 | 0,0146 | 299 |
  | **products** | **25** | **0,0347** | **0,0061** | **144** |

  O pilar **products** (as comparações "marca vs marca / rótulo lado a lado") rende **metade** do engajamento dos demais e o **menor alcance** (144 vs ~244 do resto), com **mediana de shares = 0**. Esta é a leitura de AUDIÊNCIA do mesmo lastro que a estratégia vê pelo fluxo `vs_`: o público não salva nem compartilha comparação de commodity de nicho.

- **Hook contrarian ≥ myth, reconfirmado com n maior (tags `experiment_tags`):**
  - `hook:contrarian` (**n=25**): alcance mediano **343**, saves/r **0,0152**, shares/r **0,0118**.
  - `hook:myth` (**n=16**): alcance mediano **312**, saves/r **0,0113**, shares/r **0,0077**.
  - `hook:number` (n=2): amostra mínima.
  - Contrarian lidera em **alcance e salvamento**; em interações/alcance os dois praticamente empatam (0,068 vs 0,069, myth puxado por likes). Padrão de produção: "o protocolo que quase todo mundo faz errado + número".

- **Famílias de tema mais fortes (n pequeno, mas consistentes com os vencedores):** `topic:cafeina` (n=5, inter/r **0,090**) e `topic:carga-carbo` (n=4, inter/r 0,075, alcance mediano **492**) lideram. A estrutura vencedora estável segue sendo **derrubar uma crença + entregar protocolo** (lactato, privação de sono, carga de carbo, cafeína, intestino 60 g/h).

- **`visual:foto` (n=18): alcance mediano 342, inter/r 0,075** — acima do baseline, **mas ainda confundido** com o hook contrarian e com a família carga-de-carbo. n subiu 13→18; segue hipótese a confirmar com corte limpo, não alavanca isolada comprovada.

### O que eles comentam
- **A audiência salva e compartilha, mas quase não comenta** — idêntico nas 9 coletas. **94 comentários** somando 232 posts; apenas **41 posts com ≥1**; **mediana 0 por post**; o maior em um único post = **16**. Comentar não é o comportamento dominante desta audiência.
- Maior ímã de comentário (por contagem): o **Reel de nitrato (16 comentários)**, muito acima do resto; depois um pelotão pequeno em **comparação/ranking de produto** e **Reels de dúvida prática**. Hipótese **reconfirmada** (ainda só por contagem): o que gera pergunta/comentário se concentra em **comparação de produto** e **dúvida operacional** — exatamente o terreno do futuro banco de respostas.
- **Texto dos comentários: ainda não lido** — depende de token válido + escopo `instagram_manage_comments`. O `posts_db.json` guarda só a contagem. Ver seção "Comentários — PENDENTE".

### Janelas de publicação (por horário de Brasil, UTC-3)
| horário BR | n | alcance mediano | inter/r | leitura |
|---|---|---|---|---|
| 11h | 25 | 343 | 0,0578 | bloco forte |
| **12h** | 23 | **760** | 0,0624 | **pico de alcance da conta** |
| 13–14h | 14 | ~190 | **0,076** | pico de engajamento (reach menor) |
| 15–16h | 42 | ~370 | 0,039 | alcance ok, engajamento médio |
| **19h** | 14 | **134** | 0,028 | **fraco** (slot onde o lastro `vs_`/`card_` sai) |
| 23h–00h | 33 | ~230 | 0,015 | **o pior** (madrugada) |

Tag `time:12brt` (n=21): alcance mediano 315, inter/r 0,068 — **meio-dia de Brasil é a janela mais sólida e agora bem amostrada**. Caveat honesto: horário e conteúdo seguem **confundidos** — os piores números de 19h coincidem com onde os `vs_`/`card_` são despejados. Sinal limpo: **11h–14h BR (14h–17h UTC) é o bloco forte**; madrugada e 19h são fracos.

### Implicação de conteúdo (o que os dados sustentam)
Otimizar para **salvável/compartilhável** (carrossel de **contrarian/mito + protocolo prático**), não para "pergunta no fim pedindo comentário". Priorizar **fueling / hidratação / recovery / cafeína / carga de carbo** (famílias campeãs); **cortar o pilar products / versus de commodity de nicho** (menor alcance e 0 share — o público simplesmente não engaja). Hook **contrarian** como padrão, no bloco **11h–14h BR**. Reel só quando o conteúdo é intrinsecamente visual.

---

## Demografia — bloqueio (token do Mac EXPIRADO, inalterado — 10ª rodada)
- `.env` do Mac com `INSTAGRAM_ACCESS_TOKEN` **expirado em 26/08/2026** (OAuthException 190, error_subcode 463) — reconfirmado em **02/12** via `GET /{ig-id}`. Arquivo não mudou desde 26/08.
- Token válido da Página só como **Secret do GitHub Actions**, write-only, inalcançável aqui. (Renovar credencial está **fora do escopo** desta rotina de análise — "não altere credenciais nem escopos do token".)
- **Nenhum arquivo de demografia/comentários commitado** no repo (reconfirmado).
- Nenhuma chamada a `follower_demographics`/`engaged_audience` (breakdown age/gender/city/country), `online_followers` ou `{media-id}/comments` é possível a partir daqui.

**Para desbloquear (decisão do Victor):**
- **(preferida)** Passo no **GitHub Actions** que puxe `follower_demographics`/`online_followers` **e o texto dos comentários** dos ~15 posts recentes e **commite** `data/audience_demographics.json` + `data/comments_recent.json`. Aí esta rotina lê dado próprio sem depender do token no Mac.
- **(rápida)** Regerar o token de longa duração e atualizar o `.env` do Mac (com `instagram_manage_insights` + `instagram_manage_comments`) — destrava demografia E comentários imediatamente.
- Métricas vigentes (v21.0): `follower_demographics`/`engaged_audience` com `breakdown` age/gender/city/country; `online_followers` p/ horários. Se a métrica antiga for depreciada, usar o equivalente vigente na doc da versão corrente.

---

## Comentários — PENDENTE de token válido + escopo `instagram_manage_comments`
O estudo do **texto** dos comentários segue **não executado**: (1) token do Mac expirado; (2) ler/responder comentário exige **`instagram_manage_comments`** — o mesmo escopo necessário para responder no futuro. O embrião do **banco de respostas** (sentimento + perguntas/objeções mais frequentes) fica parado. Só por contagem: volume baixíssimo (94 comentários / 232 posts, mediana 0, máx 16), concentrado em **comparação/ranking de produto** e no **Reel de nitrato**.

---

## Lacunas de dados (o que ainda não conseguimos medir)
- Demografia (idade/gênero/local) e `online_followers` — token do Mac expirado; sem arquivo próprio.
- **follows/reach** e `profile_visits` por post — o snapshot `import` do `posts_db.json` **não traz** esses campos (**0 de 232** registros têm `follows`); conversão em seguidor segue **cega no nível do post**. Agora que os seguidores estabilizaram, saber QUAL conteúdo converte seguidor continua sendo a lacuna de maior valor.
- Texto/sentimento dos comentários — ver acima.
- Granularidade temporal: a coleta de 22/11 é um **snapshot único `import`** (sem checkpoints 24h/72h/7d/30d); mede o lifetime no momento da coleta, não a curva de maturação.

---

## HISTÓRICO POR EXECUÇÃO

### 2026-12-02 (10ª execução)
**O que foi feito:** Retest do token do `.env` do Mac (`GET /{ig-id}`) e **1ª análise de AUDIÊNCIA sobre a coleta de 22/11** (`posts_db.json`, 232 posts medidos): formato normalizado por alcance, pilar de conteúdo, top 10%/bottom 25%, hook (tags), janelas por horário de Brasil, famílias de tema, contagem de comentários, seguidores. Rodada inteira pelo Mac; clone parcial (blobless + sparse-checkout) por falta de espaço em `/sessions` (repo ~95 MB de imagens) — trabalho em `/tmp/work`.

**O que mudou desde a última execução (18/11):**
- **Seguidores: 8.845 (−5) — a sangria praticamente PAROU.** Trajetória …9.086 (−430) → 8.850 (−236) → **8.845 (−5)**. 2ª derivada positiva; a conta estabilizou depois de 2 quedas grandes. (A revisão estratégica de 22/11 já havia registrado isso; é a 1ª vez que o doc de audiência confirma.)
- **Novo recorte de AUDIÊNCIA — pilar "products" é o mais fraco da conta (n=25):** inter/r 0,035 e alcance 144 vs ~0,06 e ~244 dos demais pilares, com **mediana de shares = 0**. É a leitura de comportamento de público do mesmo lastro que a estratégia vê como fluxo `vs_`: o público não salva nem compartilha comparação de commodity.
- **Reel reconfirmado como conversor fraco, não como alcance fraco:** reach 256 (perto do carrossel 292) mas inter/r 0,019 = **3,4× menor**; shares mediano 0. O público recebe o Reel e não age.
- **Top 10% = 20/23 carrossel** (how-to/mecanismo); **bottom 25% = 47/58 reel** + comparação de produto + notícia. O formato separa topo e fundo quase sozinho.
- **Hook contrarian ≥ myth com n maior:** contrarian n=20→**25** (alcance 343; saves/r 0,0152) ≥ myth n=16 (312; 0,0113).
- **Janelas (ângulo de atividade do público):** **12h BR = pico de alcance (mediana 760)**; 11h–14h BR é o bloco forte; **19h (134) e madrugada 23h–00h (0,015) são fracos**. Tag `time:12brt` n=21: 315 / 0,068.
- **Comentários:** 94/232, 41 com ≥1, máx 16 (Reel de nitrato). Padrão idêntico há 9 coletas. Texto segue bloqueado.
- **Token do Mac:** 10ª rodada bloqueada — re-testado 02/12, ainda expirado 26/08 (OAuthException 190), `.env` inalterado.

**Hipóteses acionáveis (com tamanho de amostra):**
- **(confirmada, n=25 vs 16)** Hook contrarian ≥ myth em alcance E salvamento — padrão de produção.
- **(confirmada, 9 coletas)** Carrossel/estático são o motor de save/share; Reel converte ~3× pior apesar de alcance parecido (top 10% = 20/23 carrossel).
- **(confirmada, n=25, novo recorte por pilar)** Pilar products / versus de commodity = menor alcance (144) + menor engajamento (0,035) + mediana de shares 0. O público não engaja com comparação de commodity.
- **(forte, repetida)** Famílias cafeína e carga de carbo são as de maior engajamento por tema.
- **(pendente de corte limpo)** `visual:foto` como alavanca isolada — n=18 mas confundida com contrarian/carga-carbo.

**Bloqueios que persistem:** demografia e **texto** de comentários não medíveis (token do Mac expirado, sem arquivo próprio commitado); **follows/reach ausente** do snapshot (0/232); coleta é snapshot único (sem curva de maturação).

**A confirmar na próxima execução:**
- Se os seguidores seguem estáveis (depende de novo snapshot) e se o alcance recente do carrossel reage ao corte do lastro.
- Se entra coleta mais nova que 22/11 (os posts de 22/11–01/12 ainda estavam sem métrica).
- Se o token do Mac foi regerado OU entrou o passo de Actions que commita demografia/comentários → iniciar demografia + análise temática de comentários (banco de respostas).

### 2026-11-18 (9ª execução)
Retest do token (ainda expirado 26/08) e reanálise da coleta NOVA de 15/11 (219 posts; eram 195). Base do carrossel caiu 366→301 (queda severa por recência: 30d=181, 14d=165, 7d=118,5) — safra fraca (`vs_`/`card_`) entrando no conjunto, não mudança de natureza do formato. Seguidores 8.850 (−236), 2ª queda seguida. Hook contrarian n=12→20 (374,5; 0,0149) > myth n=16 (312; 0,0113). Versus bimodal n=19 (Gatorade×Powerade 1.061/10 shares no topo; commodity de nicho no fundo, maioria 0 share). Fluxo: motor técnico `der_` 406 vs lastro `vs_` 138,5 + `card_` 98 — feed diluído por formato fraco (hipótese central da queda de alcance). Comentários 94/219, mediana 0, Reel nitrato 16. follows/reach 0/219. Token re-testado: expirado 26/08.

### 2026-11-11 (8ª execução)
Retest do token (expirado 26/08) e reanálise do `posts_db.json` (195 medidos, snapshot de 01/11). Nenhum dado de engajamento novo — 8ª leitura coerente (carrossel 366 / reel 256 / estático 212; contrarian 430 > myth 312; 92 comentários, mediana 0, Reel nitrato 16; top 10% 18/19 carrossel). 2º blackout de publicação detectado (~11 dias parados; fila 6/12 marca-vs-marca de commodity).

### 2026-11-04 (7ª execução)
1ª análise sobre a coleta de 01/11 (195/200) — 1º dado fresco desde 11/10. Seguidores 9.516→9.086 (−430), 1ª queda grande. Carga de carbo re-medida 1.840. Versus n=9 com split mainstream×nicho. Foto n=6, mediana 469. 14h UTC emergiu como slot forte e limpo.

### 2026-10-28 (6ª execução)
1ª análise sobre a coleta de 11/10 (178/185). Formatos agente-era medidos pela 1ª vez (foto n=3, provocativo n=3, versus n=2). Hook contrarian (n=7, 424) > myth (n=16, 312). Seguidores 9.516 (−13), 1ª semana não-positiva.

### 2026-10-07 (5ª execução)
Reanálise (coleta 04/10; 168/171). Reconfirmou bloqueios de token/demografia/comentários. Baseline carrossel 474→418. Base 9.418→9.529 (+111). Correção de integridade das janelas (confundimento por lote).

### 2026-09-30 (4ª execução)
Reanálise (coleta 27/09; 160/163). Base 9.266→9.418 (+152). Carrossel domina; myth-busting vence; comparação compartilha; nicho no fundo; mediana 0 de comentário.

### 2026-09-23 (3ª execução)
Reanálise (151 posts). Diagnóstico do bloqueio de demografia mudou de "token expirado" para **arquitetural** (token só no Actions). Horário publica ~08h BRT; estático não pausado.

### 2026-09-16 (1ª execução)
Primeira montagem; 135 posts. Graph API falhou por token expirado (26/08). Achados: carrossel > Reel; sono/recuperação maior alcance mediano; sexta pior dia; audiência salva/compartilha e quase não comenta.

_(As revisões estratégicas e decisões — pausa/enforce do estático, proibição de sexta, famílias vencedoras, retestes, formatos prov_*/foto/versus, volta do card informativo, claim-check, escalonamento dos blackouts, trava de versus-commodity e a correção da allowlist que vazava — estão em `current_strategy.md` e `learnings.md`.)_
