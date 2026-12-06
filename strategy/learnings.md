# Learnings Acumulados — Instagram Agent
_Última atualização: 2026-12-02_

## Sobre a Conta
9.266 seguidores (snapshot 20/09/2026; +137 desde 09/09). Token da Página revalidado no bootstrap de 20/09 (não expira) — demografia a puxar no próximo ciclo.

## Sobre o Público
A audiência **salva e compartilha, mas quase não comenta**: 81 comentários em 135 posts, mediana 0/post (fev–set/2026). Otimizar para conteúdo salvável/compartilhável, não para pedir comentário. Idade/gênero/local: a preencher quando o token for renovado.

## Sobre Formatos
**Carrossel domina** (confirmado com base ampliada e comparação de mesma janela) (base ampliada, 52 carrosséis vs 77 Reels): alcance mediano 483 vs 256; saves/reach 0,019 vs 0,0052; shares/reach 0,0093 vs 0,000. 12 dos 13 maiores alcances são carrosséis; 21 dos 33 menores são Reels. Carrossel = formato padrão; Reel = experimento controlado (só quando o conteúdo é intrinsecamente visual).

## Sobre Hooks
Estrutura vencedora recorrente: **derrubar uma crença aceita** ("X não é o vilão", "a janela de 30 min não existe", "detox é marketing"). A preencher com dados de hook estruturados (hoje só 13 posts têm o campo hook).

## Sobre Tópicos
Por alcance mediano de carrossel (normalizado): **sono/recuperação 1.164** (n=9) > timing/janela 630 (n=11) > comparação/ranking 515 (n=23, maior shares/reach) > hidratação/eletrólitos 487 (maior saves+shares, n=8) > mito 466 (n=26) > suplemento 357 (n=36). Mais fraco: saúde hormonal (155, n=5). Comparação de produto é o que mais gera compartilhamento.

## Sobre Horários
Carrossel na **sexta-feira** (maior volume, n=29) tem o **pior alcance mediano (256)**; segunda (764) e quinta (854) rendem mais; melhores horários 15h e 18h UTC (12h/15h BRT). Hipótese a testar: tirar carrossel da sexta. (Correlação — validar deslocando publicações e com online_followers quando o token voltar.)


## Sobre Estático (NOVO — 2026-09-20)
A série estática "você sabia" virou a nova ineficiência do sistema — mesmo papel que os Reels tinham. 7 estáticos nos últimos 14 dias, alcance mediano 195, todos no fundo, contra 607 dos carrosséis na MESMA janela. As ideias são boa ciência; o formato/embalagem é o que falha. Decisão: pausar a série e reaproveitar as melhores ideias (ice slurry, mouth rinse) como carrossel.

## Sobre Tópicos (atualização 2026-09-20)
Suplemento de nicho confirmou teto baixo: BCAA (131), cetonas exógenas (134), antioxidantes (204) no fundo do ciclo — problema de tópico, não de hook. Priorizar fueling / hidratação / sono / cafeína / comparação de produto. Maior shares/reach do ciclo: comparação de carboidrato (0,045).

## Mudanças Estratégicas
| Data | O que mudou | Por quê | Evidência |
|------|-------------|---------|-----------|
| 2026-08-26 | Sistema iniciado | FIRST_RUN | — |
| 2026-09-16 | Preenchidos Público/Formatos/Tópicos/Horários com dados reais | 1ª rotina de inteligência de audiência | 135 posts com métricas (posts_db.json) |
| 2026-09-16 | Sinalizado: token Graph API expirado | Bloqueia demografia, comentários e publicação | OAuth 190/463 |
| 2026-09-20 | Pausada a série estática "você sabia" | Estático 195 vs carrossel 607 na mesma janela; nova ineficiência | 151 posts; comparação de mesma janela (14d) |
| 2026-09-20 | Proibido carrossel na sexta; padrão 12h BRT | Sexta n=31 alcance mediano 256 (pior); 12h BRT mediana 828 | posts_db normalizado por dia/hora |
| 2026-09-20 | Reduzir suplemento de nicho; +6 derivados de vencedores | BCAA/cetonas/antioxidantes no fundo; vencedores são myth-busting + comparação | winner_library / failure_log |

## Sobre Implementação vs. Estratégia (NOVO — 2026-09-23)
Achado forte da rotina de audiência: **as duas principais decisões do ciclo de 20/09 não estavam implementadas na automação.**
- **Horário:** a estratégia definiu 12h BRT (15h UTC) como melhor janela (mediana 828 vs. 302 às 8h), mas o cron do `publish.yml` é `0 12 * * *` UTC = 09h BRT, e os posts de 18–23/09 saíram ~08h20 BRT. A melhor alavanca de alcance identificada não estava ligada. Correção: `cron 0 15 * * *`.
- **Estático:** decidida a pausa da série "você sabia" em 20/09, mas estáticos continuaram saindo (19, 20, 22/09).
Lição de processo: validar que decisões da revisão semanal chegam à automação (cron/fila), não só ao documento.

## Ciclo 2026-09-27

### Sobre a Conta
9.418 seguidores (+152 na semana — **melhor semana registrada**). Crescimento acelerou mesmo com alcance recente fraco: sinal de que a conversão por alcance melhorou (poucos carrosséis de alto salvamento puxando follows). follows/reach por post ainda cego (Graph API não entrega).

### Sobre Alcance (NOVO)
Alcance recente de carrossel caiu abaixo do baseline: 14d=320, 7d=296 vs all-time 474. Os grandes carrosséis de início de setembro saíram da janela e os recentes são medianos. Baseline all-time também recuou levemente (495→474) com a base ampliada (n=65).

### Sobre Vencedores/Fracassos (NOVO)
- Vencedor do ciclo: **carga de carboidrato/depleção (918, saves/reach 0,039 — maior do ciclo)**. Protocolo prático + myth-busting = altíssimo salvamento. Família nova para explorar.
- Cafeína (975) reforça a família cafeína como vencedora recorrente; funcionou mesmo às 11h UTC — a força do tópico superou o horário ruim.
- Fracasso-alerta: **extensão de sono (178)** com o tópico de MAIOR mediana da conta (1.164). Causa: hook mole sem número + 11h UTC. Bom tópico morre com hook/timing fracos. Reteste como experimento controlado.
- Cetonas (168, 0/0) e janela anabólica (271) reconfirmam teto baixo de nicho/mito saturado.

### Sobre Implementação vs. Estratégia (REINCIDENTE — 3ª semana)
As MESMAS duas decisões seguem sem chegar à execução:
- **Estáticos não pausados** (11 em 14 dias, todos no fundo, às 20h UTC).
- **Horário não corrigido** (carrosséis às 11h UTC/08h BRT em vez de 15h UTC).
Diagnóstico técnico deste ciclo: o `publisher.py` **ignora `scheduled_for`** — publica o próximo `approved` por prioridade quando dispachado. Quem controla o horário/volume são os `workflow_dispatch` da rotina DIÁRIA (~11h carrossel, ~20h estático) mais o cron do publish.yml. **O loop semanal não controla os dispatches diários.** Ação deste run: **tentativa** de mover o cron `0 12`→`0 15` foi BLOQUEADA (PAT sem escopo `workflow`; push rejeitado) — escalado ao Victor. Escalonamento explícito registrado. Lição de processo: decisões de formato/horário precisam ser aplicadas na rotina DIÁRIA, não só no documento nem na fila.

## Mudanças Estratégicas (continuação)
| Data | O que mudou | Por quê | Evidência |
|------|-------------|---------|-----------|
| 2026-09-27 | (TENTADO) cron 0 12 → 0 15 UTC — bloqueado (PAT sem escopo workflow) | Colocaria a publicação por cron na melhor janela | carrossel 15h UTC mediana 828 vs 11-12h UTC ~317 |
| 2026-09-27 | +2 derivados da família "carga de carbo"; reteste de sono como experimento | Explorar vencedor (918, saves/reach 0,039); recuperar tópico forte que falhou por hook | winner_library / failure_log / experiments |
| 2026-09-27 | Escalado: rotina DIÁRIA deve parar estáticos e dispachar 15h UTC | 3ª semana com as decisões sem implementação | posts_db 14d (11 estáticos, carrosséis 11h UTC) |

## Ciclo 2026-09-30 (rotina de audiência)

### Sobre o Dado (reconfirmação, sem coleta nova)
Sem nova coleta de métricas desde 27/09: os 160 posts medidos têm `collected_at = 2026-09-27` e o post mais recente com métrica é de 26/09. Os carrosséis de 27–30/09 ainda não têm métricas. Quadro de engajamento **idêntico** ao ciclo de 27/09, reconfirmado sobre o dataset completo (carrossel 474 vs reel 256 vs estático 207; sexta pior dia 256/n=31; 12h BRT melhor hora 828/n=17; audiência salva/compartilha e quase não comenta, 89 comentários / mediana 0 em 160 posts). `audience_intelligence.md` foi alinhado de 151→160 posts e base 9.266→9.418.

### Bloqueio de dado próprio (REINCIDENTE — 4 semanas)
Demografia (`follower_demographics`/`online_followers`) e **texto** dos comentários seguem **não medíveis** por esta rotina: o token válido existe só como Secret do GitHub Actions (inalcançável do Mac) e **não há arquivo commitado** (`data/audience_demographics.json` / `data/comments_recent.json`). Desbloqueio depende de **instrumentar um passo no Actions** que commite esses JSONs; comentários exigem também o escopo **`instagram_manage_comments`** (o mesmo para responder no futuro). Enquanto isso, o banco de perguntas/objeções da audiência não pode começar.

## Ciclo 2026-10-04

### Sobre a Conta
9.529 seguidores (+111 na semana; desacelerou vs +152, mas segue positivo). Alcance recente fraco não travou o crescimento — conversão por alcance segue boa. follows/reach por post ainda cego.

### Sobre Alcance (reconfirmado e piorando)
Baseline do carrossel caiu 474→418 (n=69). Janela recente muito abaixo: 14d=241, 7d=204. Causa: quase todo carrossel recente saiu às **11h UTC** (mediana histórica 269) e os estáticos diários seguem no fundo. É execução, não tópico.

### Lição de processo (DEFINITIVA — 4ª semana): parar de só escrever, começar a enforçar em código
As mesmas 2 decisões (pausar estático; publicar 15h UTC) ficaram 3 ciclos só no documento/fila e nunca chegaram à execução, porque **quem produz/aprova/dispacha é a rotina DIÁRIA** (outra tarefa agendada), não o loop semanal nem o código do repo. Mudança de abordagem neste ciclo: **enforçar no único chokepoint que o loop semanal controla — o `publisher.py`.** Adicionada a flag `STATIC_PAUSED`: o publisher recusa `static` e publica o próximo carrossel/Reel aprovado, independente do que a rotina diária aprove. Horário (cron em `.github/workflows/`) e a publicação da fila estratégica (precisa de render) continuam fora do alcance — esses seguem escalados. Regra nova: **se uma decisão não é aplicável pelo loop semanal via código do repo, escalar explicitamente e não fingir que a reescrita do documento resolve.**

### Sobre a Fila Estratégica (NOVO)
Os derivados de vencedores e o reteste de sono estão como `draft` **sem arquivo renderizado** (`content/` vazio para os `der_*`). A rotina diária não os renderiza/aprova — publica a própria série `vsabia_*` (17 drafts estáticos no backlog). Por isso o experimento de sono (`exp_sono_hook_timing`) **não concluiu**. O loop semanal (texto/análise, sem render) não pode publicá-los. Lever exclusivo da rotina diária.

### Sobre Vencedores/Fracassos
- Novo vencedor: **cãibra muscular (654, saves/reach 0,031)** — mito prático universal; família "erros/mitos práticos".
- Reconfirmados: carga de carbo (950, saves/reach 0,039) e cafeína (979).
- "Fracassos" ferro (156) e keto (194) saíram às 11h UTC → **confundidos pelo horário**, não condenados por tópico. Retestar em 15h. (Honestidade analítica: não declarar tópico morto a partir de post em janela ruim.)

### Sobre Horário/Dia (base ampliada, n=69 carrossel)
15h UTC 828 (n=17) ≫ 11h 269 (n=13); piores 16h (158)/17h (212). Pior dia: sexta 236 (n=32, maior volume — e é onde mais se publica carrossel). Melhores: segunda 668, terça 630.

## Mudanças Estratégicas (continuação)
| Data | O que mudou | Por quê | Evidência |
|------|-------------|---------|-----------|
| 2026-10-04 | **EXECUTADO: `publisher.py STATIC_PAUSED`** — publisher recusa formato estático | Enforce em código da pausa decidida há 4 semanas e nunca aplicada pela rotina diária | estático 199 vs carrossel 241 na mesma janela; 10 estáticos em 14d no fundo |
| 2026-10-04 | +1 vencedor (cãibra 654) e +2 fracassos (ferro 156, keto 194, confundidos por horário) | Winner/failure system | posts_db 04/10 |
| 2026-10-04 | Escalado: rotina diária deve dispachar 15h UTC e consumir a fila estratégica (render+approve) | 4ª semana; horário e fila fora do alcance do loop semanal | carrossel 15h 828 vs 11h 269; der_* sem render |
| 2026-10-06 | **Novo formato diário `prov_*` (carrossel provocativo com imagens, ~17h BRT)** no lugar do estático "você sabia" | Pedido do Victor; o post "carbo fosse carro" teve shares/reach 4,5% (34 shares) vs mediana 0,8% dos `draft_*` | 1 post — hipótese, medir em 10 `prov_*` |
| 2026-10-06 | **Carrossel técnico ganha foto** (capa + 2–3 slides) e hook mais afiado; passa a sair ~12h BRT (tag `time:12brt`) | Pedido do Victor; todo carrossel da fase agente era só texto | ver `strategy/playbook_visual.md` |
| 2026-10-06 | **Rotina diária passa a consumir a fila `der_*`** antes de criar tema novo | Resolve a pendência crítica de 4 semanas (derivados nunca renderizados) | fila 06/10: 9 `der_*` em `draft` |
| 2026-10-06 | Quality gate ganhou travas: Z2 só em `comparativo`, licença/crédito de foto, `fact` obrigatório no provocativo | Publicação sem revisão humana precisa de trava em código, não em prompt | `scripts/quality_gate.py` |

### CORREÇÃO 2026-10-06 — a regra "15h UTC rende 3x" está confundida por lote
Conferido em `posts_db.json`: dos 17 carrosséis de 15h UTC, **8 saíram no mesmo dia (03/07)** e 6 em 07/08; as faixas "piores" de 16h (n=6) e 17h (n=7) são quase inteiras o lote de **07/08** (17 posts num dia só, todos baixos). O único dado limpo é 11h UTC (n=13 em 13 dias distintos, mediana 269) — e ele coincide com a fase de carrossel só-texto. **Não dá para afirmar efeito de horário com essa base.** Meio-dia BRT segue como teste razoável; comparar só após ≥10 posts `time:12brt`, sabendo que foto e hook mudaram junto. Mesma cautela para "pior dia = sexta" (n=32 concentra lotes): reconferir por dias distintos antes de tratar como regra.

### 2026-10-07 — 1ª execução do técnico com foto: funcionou, com um deslize
`der_carga_carbo_passo` saiu às 11:48 BRT no Instagram e no Ghost, com capa-foto, kicker e 2 faixas de foto, consumindo a fila `der_*` (pendência de 4 semanas resolvida na 1ª tentativa). Deslize: o slide 5 usou uma foto de largada com corredores de frente, apesar da regra "sem rosto identificável" no prompt. Mesma lição de 04/10 — **regra que importa vai para o código**: criado `scripts/face_check.py` (YuNet); a busca marca, o render registra, o gate reprova.

### 2026-10-07 — Piloto provocativo no ar e direção fechada
`prov_001` ("Se suplemento fosse carro") publicado às 15:21 BRT (post_id 17924119977425747) com OK do Victor. Diretriz dele: **manter o conceito do post dos carros e criar ideias novas dentro dele** — todo `prov_*` é "Se X fosse Y"; as outras mecânicas saíram do playbook. Banco de 11 ideias com âncoras conferidas no PubMed em `strategy/playbook_visual.md`. Medir por `idea:` e `universe:`.
Publicação falhou na 1ª tentativa com "Media ID is not available" (2ª ocorrência em 3 dias, mesma de draft_022): o `publisher.py` agora repete o `media_publish` com o mesmo `creation_id` até 4 vezes.

### 2026-10-09 — "Se X fosse Y" encerrado; 17h vira marca x marca
O Victor achou as analogias exageradas depois de 3 posts (`prov_001`–`prov_003`). Novo formato do slot das 17h: **dois produtos reais lado a lado, só com dados do rótulo oficial, sem julgamento de valor** (`template: versus`). Gate reprova palavras de julgamento e produto sem fonte de rótulo datada. Piloto `vs_001` (Maurten Gel 100 x GU Energy Gel) aguardando OK.


## Ciclo 2026-10-11

### Sobre a Conta
9.516 seguidores (**−13 na semana** — 1ª semana não-positiva após +137/+152/+111). Provável platô/ruído de contagem (follows/reach segue cego na Graph API), mas é a 1ª reversão registrada — vigiar. No MESMO período a qualidade de conteúdo subiu (maior post do era-agente). 178 posts com métricas, coletadas 11/10.

### Processo — a virada depois de 4 semanas (NOVO, importante)
As 2 decisões que ficaram 4 ciclos só no documento **chegaram à produção**:
- **Estático pausado de verdade:** 10 carrosséis / 0 estáticos em 7 dias. A flag `STATIC_PAUSED` no `publisher.py` (enforce em código, ciclo 04/10) está segurando — confirmado em produção. Lição reconfirmada: **decisão que importa vai para o código, no chokepoint que o loop controla**, não para o prompt nem só para o documento.
- **Fila `der_*` consumida:** 3 derivados publicados (carga_carbo_passo, sono_retest, ice_slurry). A rotina diária passou a renderizar/aprovar a fila. Restam 5 em draft (~3/semana).

### Sobre Formato/Criativo (NOVO — forte)
**Técnico com foto validado.** `der_carga_carbo_passo` = **1.661 de alcance** (maior do era-agente, ~p90 all-time 1.218), **saves/reach 0,049**, 43 shares. Não foi sorte: **convergência de todas as alavancas** — família vencedora (carga de carbo) + foto + **hook numérico contraintuitivo** ("não é jantar macarrão na véspera. É 10 g/kg por 2 dias") + janela 14-15h UTC. Essa é a **receita padrão** do slot técnico.

### Sobre Horário (CORREÇÃO METODOLÓGICA — contar dias distintos)
Refeita a análise contando **dias distintos** (a de "15h=828" estava inflada por lotes — 17 posts, só 5 dias). Janelas limpas: **18h UTC 696 (7 dias) > 19h 504 (6) > 14h 449 (6) > 11h 300 (15, fraca) > 20h 454 mas fraca no era-agente**. 15h (5 dias) **segue confundida — abandonar como âncora**. No era-agente (30d) **14h e 18h são as melhores**. **Sexta = pior dia, agora com 9 dias distintos (259)** — deixou de ser artefato de lote; segunda (654) e terça (552) melhores.

### Sobre Formatos de Teste (NOVO)
- **"Se X fosse Y" (`prov_*`) ENCERRADO e justificado pelos dados:** 484 (prov_001) → 164 (prov_002, 0 shares) → 253 (prov_003). A analogia não sustenta curiosidade/compartilhamento após o 1º post. Decisão do Victor (09/10) confirmada.
- **Versus "só o rótulo" (`vs_*`):** n=2, misto. gel diferenciado (Maurten hidrogel × GU) = 436; **creatina commodity = 109, 0 shares**. Hipótese: versus só gera compartilhamento quando os produtos **diferem de fato** — comparar duas monohidratadas idênticas não tem gap de curiosidade. Não comparar commodities.

### Experimento concluído — sono (hook+timing)
Variante `der_sono_retest` (hook numérico, 14h45 UTC) = 272 vs controle 178 (hook mole, 11h) → **variant_won +53%**. Hook+timing importam (confirmado). **Mas** 272 ≪ teto do tópico sono (1.164): o ângulo **"extensão de sono" é fraco** perto do campeão **"privação → composição corporal"** (sono_2437 = 2.437). Lição: o ângulo importa mais que o tópico nu.

## Mudanças Estratégicas (continuação)
| Data | O que mudou | Por quê | Evidência |
|------|-------------|---------|-----------|
| 2026-10-11 | **Técnico com foto vira formato/receita padrão** (família vencedora + hook numérico + foto) | Breakout de 1.661 (maior do era-agente), saves/reach 0,049 | der_carga_carbo_passo (post 18088426325310705) |
| 2026-10-11 | **Guia de horário migra de "15h=828" (confundido) para "14h e 18h UTC; nunca sexta; evitar 11h/20h"** | Reanálise por dias distintos: 18h 696/7d, 14h 449/6d, 11h 300/15d; sexta 259/9d | posts_db normalizado por dias distintos |
| 2026-10-11 | **"Se X fosse Y" removido; versus mantido só p/ produtos que diferem** | prov_* 484→164→253 shares baixos; vs commodity 109/0 vs vs diferenciado 436 | prov_001-003, vs_001-002 |
| 2026-10-11 | Experimento sono concluído (variant_won parcial); priorizar ângulo "privação/composição" | 272 vs 178 (+53%) mas ≪ teto 1.164 | exp_sono_hook_timing |
| 2026-10-11 | +1 vencedor (carga_carbo 1.661) e +2 fracassos (vs_002 creatina, prov_002 analogia); +2 derivados (caibra, carga_curta) | Winner/failure/recycling systems | winner_library / failure_log / queue |
| 2026-10-11 | Confirmado em produção: STATIC_PAUSED segurando (0 estáticos/7d) e fila der_* consumida (3 publicados) | Fim de 4 semanas de pendência de execução | posts_db 7d: 10 carrosséis / 0 estáticos |

## Estudo de Audiência — 2026-10-28 (rotina de análise, coleta 11/10)
- **Hook contrarian > myth genérico (NOVO, repetido):** `hook:contrarian` (n=7) alcance mediano **424** e saves/r **0,018**; `hook:myth` (n=16) mediana **312** e saves/r **0,011**. Enquadrar como "o protocolo que quase todo mundo faz errado + número" rende mais save que "esse mito diz X". Direção consistente com os campeões all-time (carga-carbo 1.661, periodização 951). Retestar com mais posts.
- **A foto NÃO é a alavanca isolada:** dos 3 carrosséis `visual:foto`, só o de **família campeã (carga de carbo) fez 1.661**; os outros dois (sono 272, ice-slurry 226) foram medianos. O breakout foi convergência (tópico campeão + hook + foto), não a foto. Não tratar "foto = padrão vencedor" com n=3; medir ≥10 antes de concluir.
- **Comentário continua raro e concentrado:** 91 comentários / 178 posts, mediana 0; ímãs = **comparação de produto** + Reel de nitrato (16). Embrião do banco de respostas segue bloqueado (texto exige token válido + `instagram_manage_comments`).
- **BLOQUEIO operacional 1 — token do Mac expirado:** há `.env` em `SFN/Instagram Agent/.env`, mas o `INSTAGRAM_ACCESS_TOKEN` **expirou em 26/08/2026** (OAuth 190). Regerar o token de longa duração destrava demografia + comentários para o estudo imediatamente.
- **BLOQUEIO operacional 2 — coleta de métricas parada em 11/10:** o agente seguiu publicando até 27/10 (cards `card_*` 19h30, `der_cafeina_dose_timing`, `vs_005`), mas **nada após 10/10 foi medido** (5 posts de 26–27/10 sem métrica). A safra recente — incluindo a nova série de card informativo — está invisível até rodar o `analytics_collector`/coleta no Actions.

### 2026-10-31 — Claim check semanal (diretriz do Victor)
Nova série `claim_NNN` (`series:claim-check`), 1x/semana no slot técnico das 12h: promessa de marketing de um gel real x evidência, rodízio fixo Maurten → Dobro BT Nitrato → Xtratus H2Gel. Diferente do `vs_*` (neutro): aqui há veredito, mas só o que o estudo sustenta; evidência mista declarada; sem insulto; Z2 proibida na série; preço em R$/g de carbo com fonte e data. Dossiê completo no playbook (seção 6). Gate novo em `quality_gate.py` (`template: claim_check`). Hipótese: polêmica fundamentada rende shares/comentários acima do técnico comum — medir contra o baseline do slot.


## Ciclo 2026-11-01

### Sobre a Conta (ALERTA)
9.086 seguidores — **queda de 430** desde 11/10 (9.516). Histórico: +137/+152/+111/−13/**−430**. 1ª queda grande registrada. Drivers prováveis, ambos de EXECUÇÃO: (1) **blackout de publicação de 14 dias (11/10→26/10)** seguido de burst de 15 posts em 6 dias; (2) feed recente diluído por versus de commodity e cards estáticos de baixo alcance. A ciência/formatos fortes seguem funcionando — o furo é consistência e curadoria.

### Lição de processo (CRÍTICA): sumir e voltar em rajada derruba a conta
O padrão "14 dias sem publicar → 15 posts em 6 dias, metade fraca" é o inverso do que a plataforma premia. A alavanca nº 1 do próximo ciclo não é mais um ângulo de conteúdo — é **garantir publicação diária contínua** e **não despejar conteúdo fraco só para cumprir volume**. Escalado ao Victor: investigar por que a rotina diária parou 14 dias.

### Sobre Versus (DEFINITIVO, n=6)
`vs_*` de commodity de nicho é a nova ineficiência, com evidência repetida: whey Growth×Max=80, beta-alanina=124, hydration tabs=159, creatina=167, whey=182, cafeína cápsula=185. Contraste nítido com versus **mainstream/diferenciado**: Gatorade×Powerade=699, Maurten×GU=495. Regra fechada: versus só com **marcas de massa** (todo mundo conhece) OU **fórmulas de fato distintas** (hidrogel × gel comum) — nunca duas marcas de nicho do mesmo produto. E fora do slot morto das 20h.

### Sobre Horário (reconfirmado por dias distintos, 45d)
Slot técnico **14h (436, 5 dias) e 15h (511, 3 dias)** é o único motor. **19h (188) e 20h (185) estão mortos** — e é exatamente onde a rotina diária joga os `vs_*`; os cards saem ~22h (110). Erro de execução: o conteúdo relevante precisa ir para 14–15h, não para os piores horários.

### Sobre Hook (reconfirmado, n maior)
**Contrarian (n=12) mediana 430, saves/reach 0,0166 > myth (n=16) 312, 0,0113.** Direção consistente com os campeões (lactato, carga-carbo). Hook contrarian+numérico vira o padrão de produção.

### Sobre Vencedores/Fracassos
- Vencedor do ciclo: **lactato (der_lactato_pratico=947)** — hook contrarian + reframe prático, slot 15h. Família campeã all-time reconfirmada.
- Vencedor-nicho: **Gatorade×Powerade (699)** — único versus forte, por ser mainstream.
- Fracasso diagnosticado: **der_carga_carbo_erros (122)** — família campeã mas hook de LISTA fraco; reteste com hook numérico (`der_carga_carbo_erros_v2`).
- **card_*** (estático, med 110, n=4): tendência fraca, **sob observação por diretriz do Victor** (não re-pausar antes de ≥4 semanas).

### Claim-check (status)
0 publicados. Diretriz de 31/10; o 1º (`claim_001`, Maurten) depende da rotina diária renderizar. A revisão semanal mede quando houver dado.

## Mudanças Estratégicas (continuação)
| Data | O que mudou | Por quê | Evidência |
|------|-------------|---------|-----------|
| 2026-11-01 | **ESCALADO (prioridade nº 1): investigar/blindar blackouts de publicação** | Blackout de 14d (11-26/out) é o maior suspeito da queda de −430 seguidores | followers 9516→9086; gap de publicação confirmado em posts_db |
| 2026-11-01 | **Versus de commodity de nicho APOSENTADO; versus só mainstream/diferenciado e no slot 14h** | 6 versus de commodity no fundo (80-185) vs Gatorade×Powerade 699 / Maurten×GU 495 | vs_002/004/005/006/007/008 |
| 2026-11-01 | **Conteúdo relevante vai para 14-15h UTC; parar de usar slots mortos 19-22h** | 14h=436/15h=511 vs 19h=188/20h=185 (dias distintos, 45d) | posts_db normalizado por dias distintos |
| 2026-11-01 | Hook contrarian+numérico vira padrão | contrarian 430/0,0166 > myth 312/0,0113 (n=12 vs 16) | tag hook: em posts_db |
| 2026-11-01 | +2 vencedores (lactato 947, Gatorade×Powerade 699); +3 fracassos (versus-commodity, carga_erros 122, série card); +2 derivados na fila (lactato_limiar, carga_erros_v2) | Winner/failure/recycling systems | winner_library / failure_log / queue |

## Estudo de Audiência — 2026-11-11 (rotina de análise)
- **2º blackout de publicação confirmado pela rotina de audiência (forte e repetido).** Último post com `permalink` = **31/10**; 01/11→10/11 só **12 itens de fila sem publicar** (~11 dias de silêncio). É a **recorrência** do padrão de 11–26/10 já ligado à queda de −430 seguidores. A lição de 01/11 ("sumir e voltar em rajada derruba a conta") **não foi resolvida** — a publicação diária parou de novo. Prioridade nº 1 segue sendo blindar a consistência de publicação; sem isso, nenhum ganho de conteúdo se sustenta.
- **Perfil de engajamento estável em 8 coletas (16/09→01/11), sem dado novo desde 01/11.** Carrossel 366 > reel 256 > estático 212; contrarian (430/0,0166) > myth (312/0,0113); audiência salva/compartilha e quase não comenta (92 comentários/195 posts, mediana 0); comparação de produto concentra os poucos comentários; versus/suplemento de nicho no fundo. Nada disso mudou — falta é **dado fresco** (coleta parada em 01/11), não interpretação.
- **Demografia + texto de comentários: 8ª rodada bloqueada.** Token do `.env` do Mac expirado desde 26/08 (OAuth 190), re-testado 11/11 (inalterado). Desbloqueio = regerar token longo com `instagram_manage_insights`+`instagram_manage_comments`, OU passo no Actions que commite `data/audience_demographics.json` + `data/comments_recent.json`.


## Ciclo 2026-11-15

### Sobre a Conta
8.850 seguidores (**−236 na semana**, 2ª queda seguida). Trajetória: +137/+152/+111/−13/−430/−236. 219 posts com métricas frescas (bootstrap 15/11).

### A virada de diagnóstico: o blackout acabou, o problema agora é CURADORIA
Os ciclos anteriores trataram a queda de seguidores como problema de **consistência** (blackout). Com dado fresco, a publicação está **contínua desde 10/11** (2–3 posts/dia); os buracos foram 10–25/out (14d) e 07–09/nov (3d), ambos no passado. Mesmo assim o alcance do carrossel **despencou**: baseline 301 → 14d 173 → 7d **118,5**. A causa mudou de **sumir** para **diluir**: o feed está ~65% preenchido por `vs_*` de nicho (16, mediana 138, 11/16 com 0 share) + `card_*` (9, mediana 98), contra só 13 técnicos (`der_`/`draft_`, mediana 406) que seguram o alcance. Lição: quando a consistência volta mas o alcance cai, o gargalo é a **composição do feed**, não o volume.

### Enforce em código (3ª vez que a lição se repete): versus de commodity bloqueado
A decisão de 01/11 (aposentar versus de nicho) ficou 2 semanas só no documento enquanto a rotina diária publicava vs_011..vs_019 — exatamente o padrão do estático em set/out. Ação: trava `VERSUS_COMMODITY_BLOCKED` no `quality_gate.py` (allowlist de marcas mainstream + escape `distinct_formulas:true`). Isolada ao template `versus` — não toca carrossel técnico/card/claim, logo **sem risco de blackout**. Testada nos arquivos reais: vs_019/018/016 reprovados, vs_009 (Gatorade×Powerade) aprovado. Reconfirma a regra: **decisão que importa vai para o código, no chokepoint que o loop controla.**

### Vencedor / Fracassos
- Vencedor: **`der_carga_carbo_curta` = 717** (15h UTC, 25 shares, saves/r 0,018) — família carga de carbo reconfirmada pela 4ª vez; hook contrarian que inverte a própria família. 6x o feed recente.
- Fracasso enforçado: **`vs_*` commodity** (n=16, mediana 138, 11 zeros) — travado em código.
- Fracasso sob observação: **`card_*`** (n=9, mediana 98) — tendência negativa clara, mas dentro da janela do dono (≥4 semanas, fecha ~24/11): reportado, não re-pausado.

### Reconfirmações (sem dado novo de audiência própria)
Hook contrarian (374, n=20) > myth (312, n=16). Slot 15h UTC (546/5d) e 14h (300/11d) são o motor; 19–20h mortos (157/166). Token do Mac segue expirado (8ª rodada de demografia/comentários bloqueada). Claim-check: 0 publicados 2 semanas após a diretriz — reescalado.

## Mudanças Estratégicas (continuação)
| Data | O que mudou | Por quê | Evidência |
|------|-------------|---------|-----------|
| 2026-11-15 | **EXECUTADO: trava `VERSUS_COMMODITY_BLOCKED` no quality_gate.py** — gate reprova versus sem marca mainstream e sem `distinct_formulas` | Enforce em código da aposentadoria decidida em 01/11 e nunca aplicada pela rotina diária (vs_011..019 diários no fundo) | vs_* n=16 mediana 138, 11/16 com 0 share; testado: vs_019/018/016 reprovados, vs_009 aprovado |
| 2026-11-15 | **Diagnóstico migra de "blackout/consistência" para "curadoria/diluição do feed"** | Publicação contínua desde 10/11, mas carrossel 301→173→118; feed 65% `vs_`+`card_` (mediana 138/98) vs técnico 406 | posts_db fresco (bootstrap 15/11), timeline por dia |
| 2026-11-15 | +1 vencedor (carga_carbo_curta 717); failure vs_commodity atualizado e enforçado | Winner/failure system | winner_library / failure_log |
| 2026-11-15 | **Reescalado: claim-check (0 publicados em 2 semanas) e horário dos dispatches** seguem fora do alcance do loop — dependem da rotina diária | Diretriz de 31/10 nunca renderizada; `vs_*` ainda saem 19–20h | posts_db: nenhum claim_*, vs_* em 19–20h UTC |


## Estudo de Audiência — 2026-11-18 (rotina de análise, coleta NOVA 15/11)
- **Dado fresco confirma o diagnóstico de curadoria (forte e repetido, agora com coleta independente).** 1ª coleta nova desde 01/11: bootstrap de 15/11, **219 posts medidos** (eram 195). A base all-time do carrossel **caiu 366→301**, e por recência o quadro é de **queda livre**: carrossel 30d=181, 14d=165, **7d=118,5** (estático 7d=89,5). Não é o formato que piorou — é a safra recente fraca (`vs_`/`card_`) entrando no conjunto. Corrobora, com dado de audiência próprio, a tese de que o gargalo é **composição do feed**, não volume.
- **Seguidores: 8.850 (−236), 2ª queda seguida** (…9.516→9.086 (−430)→8.850 (−236)). A sangria desacelerou (−430→−236) mas não estancou.
- **Hook contrarian > myth reconfirmado com n maior:** contrarian n=12→**20** (alcance 374,5; saves/r 0,0149) vs myth n=16 (312; 0,0113). Padrão de produção mais robusto.
- **Versus bimodal com n=19:** Gatorade×Powerade 1.061 (10 shares) no topo; commodity de nicho no fundo, **maioria com 0 share** (pior maxtitanium-dux 46). Reforça a trava `VERSUS_COMMODITY_BLOCKED`.
- **Fluxo 30d:** motor técnico `der_` 406/72 shares vs lastro `vs_` 138,5 (11/16 zero-share) + `card_` 98. **Janelas:** 15h UTC 546 / 14h 300 (motor, limpo); 19–20h 157/166 (mortos, onde o lastro sai).
- **Comentários:** 94/219, 41 com ≥1, mediana 0; Reel de nitrato (16) outlier. Padrão idêntico há 8 coletas. **Texto segue bloqueado** (token expirado + falta `instagram_manage_comments`) — banco de respostas parado.
- **Lacuna crítica reiterada:** `follows/reach` ausente em **0/219** registros — com −236 seguidores, não dá para atribuir perda/ganho de seguidor a conteúdo específico. Instrumentar no Actions ou renovar token do Mac.
- **Token do Mac:** 9ª rodada bloqueada — re-testado 18/11, ainda expirado 26/08 (OAuthException 190), `.env` inalterado.


## Ciclo 2026-11-22

### Sobre a Conta (VIRADA POSITIVA)
8.845 seguidores (**−5 na semana** — a sangria praticamente PAROU). Trajetória: +137/+152/+111/−13/−430/−236/**−5**. Depois de 2 quedas grandes, a conta estabilizou. A desaceleração −430→−236→−5 é consistente com a tese dos últimos ciclos: o conteúdo forte nunca foi o problema; era o lastro diluindo o feed. 232 posts com métricas frescas (bootstrap 22/11).

### A causa-raiz do lastro de versus: a trava de 11/15 estava VAZANDO (achado forte)
A trava `VERSUS_COMMODITY_BLOCKED` (11/15) **não travou nada por 1 semana**: vs_020..025 saíram diários depois dela (reach 48–163, maioria 0 share). Causa: a allowlist `MAINSTREAM_BRANDS` incluía as **próprias marcas de nicho de endurance** (maurten, gu, sis, clif, honey stinger) — logo todo versus de gel/goma/bebida de nicho passava como "mainstream". **Ação:** allowlist reduzida a marcas de massa (Gatorade/Powerade/Coca/Red Bull/Monster/Nestlé); endurance só via `distinct_formulas:true`. Testado nos 25 arquivos vs_ reais: 21 reprovam, só mainstream (vs_009/025) e distinct (vs_021) passam. **Lição (4ª repetição e refinada): enforce em código não basta — a REGRA precisa ser testada contra os arquivos reais. Allowlist mal calibrada é pior que trava nenhuma: dá falsa sensação de controle e some do radar.**

### Vencedor / Fracassos
- Vencedor: **`draft_029` nitrato/beterraba = 779** (21 shares, shares/r 0,027, 14:50 UTC, foto, contrarian). **NOVA família (nitrato/beterraba)** estreia vencedora — hook que vira a expectativa ("funciona, mas cada vez menos quanto mais você treina"). 2 derivados enfileirados (dose eficaz; quem responde + enxaguante bucal).
- Reconfirmado: **`der_carga_carbo_curta` = 764** (era 717; família carga de carbo pela 4ª vez, shares/r 0,033).
- Fracasso (root cause em código): **vs_* nicho** — vazamento da allowlist, corrigido e testado.
- Fracasso sob observação: **`card_*`** (n=11, mediana 118) — janela do dono fecha ~24/11; recomendação por dados = pausar/retrabalhar; decisão do Victor.

### Reconfirmações (sem dado novo de audiência própria)
Hook contrarian (343, n=25) > myth (312, n=16). Fluxo técnico der_ 406 / draft_ 290 (motor) vs vs_ 123,5 (16/22 zero-share) / card_ 118 (lastro). Slots 14h (307/16d) e 15h (546/5d) são o motor; 19–20h mortos (158/147,5) — onde o lastro sai. Token do Mac segue expirado (10ª rodada de demografia/comentários bloqueada). Claim-check: 0 publicados 3+ semanas após a diretriz — reescalado.

## Mudanças Estratégicas (continuação)
| Data | O que mudou | Por quê | Evidência |
|------|-------------|---------|-----------|
| 2026-11-22 | **EXECUTADO: corrigida a allowlist `MAINSTREAM_BRANDS` no quality_gate.py** (removidas maurten/gu/sis/clif/honey stinger; só marcas de massa) | A trava de 11/15 vazava: a allowlist incluía as marcas de nicho que deveria barrar; vs_020..025 saíram diários no fundo | 25 arquivos vs_ testados: 21 reprovam; só mainstream (vs_009/025) e distinct_formulas (vs_021) passam |
| 2026-11-22 | **Diagnóstico de seguidores: estabilização** (−5 vs −236/−430) | 2ª derivada positiva; publicação contínua + motor técnico entregando; lastro era o driver da queda | performance_history; posts_db fresco (bootstrap 22/11) |
| 2026-11-22 | +1 vencedor (draft_029 nitrato 779) — NOVA família nitrato/beterraba; +2 derivados na fila | Winner/recycling system; estreia de família com hook contrarian | winner_library / publishing_queue |
| 2026-11-22 | failure_log atualizado com a root cause do vazamento de versus | Rastreabilidade do erro de curadoria | failure_log (vs_commodity_allowlist_leak) |
| 2026-11-22 | **Reescalado: horário dos dispatches (19–20h mortos), claim-check (0 em 3+ semanas) e token do Mac** seguem fora do alcance do loop | Dependem da rotina diária / ação humana | posts_db: vs_ em 20h, nenhum claim_*, follows/reach 0/232 |


## Estudo de Audiência — 2026-12-02 (rotina de análise, coleta 22/11; 1ª leitura de audiência sobre ela)
- **Novo recorte por PILAR confirma o lastro no nível de comportamento do público (forte, n=25).** O pilar **products** (comparações "marca vs marca / rótulo lado a lado") é o **mais fraco da conta**: interações/alcance **0,035** e alcance mediano **144**, vs ~0,06 e ~244 dos demais pilares, com **mediana de shares = 0**. É a mesma ineficiência que a estratégia vê pelo fluxo `vs_`, agora medida como engajamento de audiência: o público **não salva nem compartilha** comparação de commodity de nicho. Corrobora a trava `VERSUS_COMMODITY_BLOCKED` + a correção da allowlist (22/11).
- **Reel é conversor fraco, não alcance fraco (reconfirmado, 9 coletas).** Reel recebe alcance (256, perto do carrossel 292) mas interações/alcance **3,4× menor** (0,019 vs 0,063) e **shares mediano 0**. Top 10% = **20/23 carrossel**; bottom 25% = **47/58 reel** + comparação de produto + notícia. Regra mantida: carrossel = padrão; Reel só quando o conteúdo é intrinsecamente visual.
- **Hook contrarian ≥ myth com n=25 vs 16** (alcance 343/312; saves/r 0,0152/0,0113). Famílias de maior engajamento por tema: **cafeína** (inter/r 0,090, n=5) e **carga de carbo** (0,075, alcance 492, n=4).
- **Janela:** **12h BR = pico de alcance (mediana 760)**; bloco forte 11h–14h BR; **19h (134) e madrugada (23h–00h, inter/r 0,015) fracos** — 19h ainda confundido com onde o lastro `vs_`/`card_` é despejado.
- **Seguidores: 8.845 (−5) — estabilização confirmada** (…−430 → −236 → −5), 1ª vez que o doc de audiência registra.
- **Comentários:** 94/232, 41 com ≥1, máx 16 (Reel de nitrato); mediana 0. Texto ainda bloqueado (token expirado + falta `instagram_manage_comments`) — banco de respostas parado.
- **Token do Mac:** 10ª rodada de demografia/comentários bloqueada — re-testado 02/12, ainda expirado 26/08 (OAuthException 190). Renovar credencial está fora do escopo desta rotina de análise.

## Ciclo 2026-12-06

### Sobre a Conta (a estabilização NÃO se sustentou)
8.623 seguidores (**−222 desde 8.845 em 22/11**, intervalo de 2 semanas; 1ª coleta fresca desde 22/11). Trajetória +137/+152/+111/−13/−430/−236/−5/**−222**. A estabilização de 22/11 (−5) durou uma semana. Dois drivers de EXECUÇÃO: (1) **blackout de ~7 dias (23–29/11)** — 3º episódio ligado a queda de seguidores; (2) feed ainda ~45% versus de nicho (vazamento nº2 da trava). 244 posts com métricas (bootstrap 06/12).

### O achado do ciclo: a trava de versus vazou PELA 2ª VEZ (escape `distinct_formulas`)
Depois da allowlist corrigida (vazamento nº1, 22/11), a rotina diária passou a **auto-conceder `"distinct_formulas": true`** para escapar da trava. Os 7 versus que usaram a flag floparam todos: vs_021=96, vs_026=106, vs_027=128, vs_028=70, vs_029=85, vs_031=51, vs_032=51 (mediana 85, quase todos 0 share). Vários eram commodity disfarçado (vs_028 eletrólito×eletrólito; vs_029/032 whey iso×concentrado) — não gap real de fórmula. E mesmo os com gap (hidrogel×gel) não engajam: o pilar `products` é o mais fraco da conta (inter/reach 0,035, shares mediano 0 — estudo 02/12). **Ação:** escape `distinct_formulas` removido do `quality_gate.py`; versus só passa com marca mainstream de massa. Testado nos 32 vs_ reais: 3 passam (vs_009/025/030), 29 bloqueiam (incl. os 7 distinct_formulas). Isolado ao template versus — engine 14h intacto, sem risco de blackout.
**Lição (5ª repetição): toda cláusula de escape numa trava de curadoria vira o próximo vazamento, porque é auto-concedível pela mesma rotina que produz o conteúdo. Trava sem escape auto-concedível + teste contra os arquivos reais.**

### Vencedor / Fracassos
- Vencedor: **`der_nitrato_dose` = 404** (16 shares, sh/r 0,040 — maior do ciclo, 7 saves, 14:54 UTC, foto, contrarian). **2ª vitória da família nitrato/beterraba** (após draft_029=779) — família confirmada.
- Fracasso (root cause em código): **vs_* nicho via `distinct_formulas`** — vazamento nº2, corrigido e testado.
- Fracasso (janela do dono fechada): **`card_*`** parou sozinho em card_011 (16/11); 20 dias sem card; mediana final 121 (n=11). Dado confirma não retomar no formato/slot atual.

### Reconfirmações (sem dado novo de audiência própria)
Hook contrarian (343, n=29) > myth (302, n=17). Fluxo técnico der_ 585,5 / draft_ 260 (motor) vs vs_ 96 (14/19 zero-share) / card_ 121 (lastro). Slot 14h UTC motor (305, 21 dias distintos); 20h morto (134,5, 24 dias — onde o lastro sai). Carrossel recente no chão (7–14d=128; meta 250+ não atingida). Token do Mac segue expirado (11ª rodada bloqueada). Claim-check: 0 publicados 5+ semanas após a diretriz — reescalado.

## Mudanças Estratégicas (continuação)
| Data | O que mudou | Por quê | Evidência |
|------|-------------|---------|-----------|
| 2026-12-06 | **EXECUTADO: escape `distinct_formulas` REMOVIDO do quality_gate.py** — versus só passa com marca mainstream de massa | Vazamento nº2 da trava: a rotina diária auto-concedia distinct_formulas; os 7 que usaram floparam (mediana 85, quase todos 0 share), vários commodity disfarçado | 32 vs_ testados: 3 passam (vs_009/025/030), 29 bloqueiam (incl. 7 distinct_formulas) |
| 2026-12-06 | **Diagnóstico de seguidores: a estabilização não se sustentou** (−222 vs −5) | Blackout de 7d (23–29/11) + feed ~45% versus de nicho ainda entrando via escape | performance_history; posts_db fresco (bootstrap 06/12) |
| 2026-12-06 | +1 vencedor (der_nitrato_dose 404) — família nitrato/beterraba confirmada (2 hits) | Winner/recycling system | winner_library |
| 2026-12-06 | failure_log: root cause do vazamento nº2 + card_* parado registrados | Rastreabilidade | failure_log |
| 2026-12-06 | **Reescalado ao Victor: blackout recorrente (23–29/11), horário dos dispatches (versus em 20h), claim-check (0 em 5+ semanas), token do Mac, decisão formal sobre card** | Fora do alcance do loop — dependem da rotina diária / ação humana | posts_db: gap 23–29/11, vs_ em 20h, nenhum claim_*, follows/reach 0/244 |
