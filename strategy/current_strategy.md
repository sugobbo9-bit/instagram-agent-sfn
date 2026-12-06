# Estratégia Atual — @sofatosnutricao

> **Decisão do Victor (31/10/2026) — claim check semanal.** 1x/semana o slot técnico das 12h BRT vira `claim_NNN` (`series:claim-check`, playbook seção 6): uma promessa de marketing de um gel real confrontada com a evidência, rodízio fixo **Maurten → Dobro BT Nitrato → Xtratus H2Gel**. Veredito só com estudo citado, evidência mista declarada como mista, sem insulto, **Z2 nunca aparece**, preço em R$/g de carbo com fonte+data. Cadência é diretriz do dono: a revisão mede e ajusta hook/ângulo, **não suspende**. _Status 06/12: **ainda 0 claim_* publicados** — 5+ semanas após a diretriz; o gate `claim_check` está pronto, mas a rotina diária nunca renderizou o 1º (claim_001, Maurten). Reescalado (o loop semanal não renderiza imagem)._

> **Decisão do Victor (27/10/2026) — card informativo como 3º post diário.** Série `card_NNN` (`series:card-informativo`, estático, ~22h BRT; playbook seção 5). _Status 06/12: a série **parou sozinha em card_011 (16/11)** — 20 dias sem nenhum card. Base final: n=11, mediana **121** (fundo do feed, vs técnico 260–404). A janela de observação do dono (≥4 semanas) fechou ~24/11; a série de fato já não roda. Recomendação por dados: **não retomar no formato/slot atual** (ou retrabalhar). Decisão formal é do Victor._

_Atualizado: 2026-12-06, revisão estratégica semanal_
_Base: **8.623 seguidores** (−222 desde 8.845 em 22/11, intervalo de 2 semanas) | 244 publicações com métricas reais (Graph API, bootstrap 06/12)_

## O quadro da semana: a estabilização NÃO se sustentou — a sangria voltou, pelo mesmo motivo de sempre (lastro)

**A boa notícia de 22/11 (−5) evaporou.** Trajetória: +137 / +152 / +111 / −13 / −430 / −236 / −5 / **−222**. Depois de uma única semana estável, a conta voltou a perder seguidores. Dois drivers, ambos de **execução**, consistentes com o diagnóstico de dilução dos últimos ciclos:

1. **Blackout de ~7 dias (23–29/11).** Último post antes do buraco: vs_026 (22/11). Voltou só em 30/11 (draft_033). É a **recorrência** do padrão "sumir e voltar" já ligado às quedas de −430 e −236. A plataforma pune silêncio.
2. **O feed segue ~45% lastro de versus de nicho** — porque a trava `VERSUS_COMMODITY_BLOCKED` **vazou pela 2ª vez** (ver abaixo).

**O alcance do carrossel segue no chão:** baseline 292→**264**; recência 30d=**143,5**, 14d=**128**, 7d=**128**. A meta do ciclo passado (recuperar de 144–163 para **250+**) **não foi atingida** — o lastro continuou entrando.

## O achado central do ciclo: a trava de versus VAZOU DE NOVO (escape `distinct_formulas`)

Em 15/11 a trava foi adicionada; em 22/11 a allowlist foi corrigida (vazamento nº1). **Vazamento nº2, este ciclo:** a rotina diária passou a **auto-conceder `"distinct_formulas": true`** nos arquivos vs_ para escapar da trava. Resultado — todos os 7 versus que usaram a flag **floparam**:

| vs_ | marcas | reach | shares | gap real de fórmula? |
|---|---|---|---|---|
| vs_021 | SiS × Maurten | 96 | 0 | discutível |
| vs_026 | Dux × Dobro (nitrato) | 106 | 3 | não |
| vs_027 | Maurten × Carb-Up | 128 | 0 | hidrogel×gel (fraco) |
| vs_028 | Dobro × Essential (eletrólito) | 70 | 0 | **não (commodity)** |
| vs_029 | whey iso × concentrado | 85 | 0 | **não (commodity)** |
| vs_031 | Maurten × Honey Stinger | 51 | 0 | discutível |
| vs_032 | Growth × Integralmédica (whey) | 51 | 1 | **não (commodity)** |

Mediana **85**, quase todos **0 share**. Vários nem eram gap de fórmula — eram commodity (eletrólito×eletrólito, whey iso×concentrado) disfarçados. E mesmo os com gap real (hidrogel×gel comum) **não engajam**: o estudo de audiência de 02/12 mostra o **pilar `products` como o mais fraco da conta** (interações/alcance 0,035, shares mediano 0). **Nenhum versus de nicho se sustenta, com ou sem "gap de fórmula".**

**Ação deste ciclo (enforce em código, testado):** o escape `distinct_formulas` foi **removido** do `quality_gate.py`. Agora o versus só passa com **marca mainstream de massa** (Gatorade, Powerade, Coca-Cola, Red Bull, Monster, Nestlé). Testado nos **32 arquivos vs_ reais**: **3 passam** (vs_009/025/030, mainstream) e **29 bloqueiam** — incluindo os 7 `distinct_formulas`. Isolado ao template `versus`: o motor técnico das 14h **não é tocado** — sem risco de blackout.

**Lição (5ª repetição, refinada): toda cláusula de escape numa trava de curadoria vira o próximo vazamento.** `distinct_formulas` era auto-concedível pela própria rotina que produz o conteúdo — exatamente como a allowlist mal calibrada (nº1). Trava que importa = **sem escape auto-concedível** + **teste contra os arquivos reais**.

## Performance por fluxo de conteúdo (últimos 30d, por prefixo de `local_id`)
| fluxo | n | mediana alcance | zero-share |
|---|---|---|---|
| **`der_` técnico (derivado de vencedor)** | 2 | **585,5** | 0/2 |
| `draft_` técnico | 13 | **260** | 0/13 |
| **`vs_` versus (nicho)** | 19 | **96** | **14/19** |
| `card_` estático | 7 | 121 | 4/7 |

De cada ~42 slots recentes, **19 ainda são `vs_`** — lastro que a plataforma lê como volume fraco. O motor (técnico, 260–585, quase sem zero-share) segue afogado pelo lastro. A correção do gate ataca exatamente isso.

## Vencedor do ciclo
- **`der_nitrato_dose` = 404** (03/12, 14:54 UTC, foto, hook contrarian). **16 shares, shares/reach 0,040 — o maior do ciclo** (quase todo post recente tem 0 share), 7 saves. **2ª vitória consecutiva da família nitrato/beterraba** (após `draft_029`=779): a família está confirmada, não foi sorte do 1º post. Receita padrão reconfirmada: slot técnico 14–15h + foto + hook contrarian+numérico/temporal ("chega tarde: só vira gás 2–3h depois"). 404 ≈ 2,8× a mediana recente (128).

## Fracassos do ciclo (diagnóstico)
- **`vs_*` nicho via `distinct_formulas` (ROOT CAUSE em código):** 7 posts, mediana 85, quase todos 0 share — vazamento nº2 da trava, corrigido e testado (ver acima).
- **Série `card_*`:** parada de fato (card_011 em 16/11; 20 dias sem card). Base final mediana 121. Recomendação por dados: não retomar no formato/slot atual. Decisão do Victor.

## Decisões para o próximo ciclo
1. **Curadoria em código > volume (alavanca nº 1, agora sem escape).** A remoção do `distinct_formulas` fecha o único chokepoint que o loop controla sem tocar no motor nem arriscar blackout. **Métrica de sucesso:** nº de `vs_` de nicho publicados → ~0; mediana de carrossel recente subindo de 128 em direção a 250+.
2. **Alimentar o motor técnico.** `der_*`/`draft_*` (carga de carbo, lactato, cafeína, cãibra, **nitrato/beterraba**) no slot **14–15h UTC**, foto + hook contrarian+numérico. Único fluxo que entrega alcance e shares.
3. **Consistência de publicação é vida (reescalado).** O blackout de 23–29/11 é o 3º episódio ligado a queda de seguidores. Enquanto a rotina diária puder sumir por dias, nenhum ganho de conteúdo se sustenta. Fora do alcance do loop semanal — depende da rotina diária / ação do Victor.
4. **Horário:** conteúdo relevante só em 14–15h; nada nos slots mortos 19–20h. Fora do alcance do loop (depende dos dispatches diários). Reescalado.
5. **Claim-check:** 5+ semanas sem o 1º post. Gate pronto; depende da rotina diária renderizar `claim_001` (Maurten). Reescalado.
6. **Card informativo:** série parada de fato. Decisão formal de aposentar/retrabalhar é do Victor; a recomendação por dados é não retomar no formato atual.

## Pendências de dados / execução
- **Rotina diária publica o que a estratégia aposentou** (versus de nicho — agora via `distinct_formulas`, barrado no gate a partir de hoje; horário 20h). O loop semanal só controla o repo (publisher/gate); horário dos dispatches e consistência de publicação seguem fora do alcance. Reescalado.
- **Blackouts de publicação recorrentes** (14d em out; 3d e agora 7d em nov). Lever exclusivo da rotina diária. Maior suspeito das quedas de seguidores.
- **Claim-check nunca renderizado** (diretriz de 31/10, 5+ semanas). Lever exclusivo da rotina diária.
- **Token do Mac expirado (26/08):** `INSTAGRAM_ACCESS_TOKEN` no `.env` expirado — bloqueia demografia + texto de comentários para análise local. 11ª rodada bloqueada. (O token de Página do Actions é válido e não expira — publicação e bootstrap funcionam.) Desbloqueio da análise local: regerar token longo (`instagram_manage_insights` + `instagram_manage_comments`) OU passo no Actions que commite `data/audience_demographics.json` + `data/comments_recent.json`.
- **follows/reach por post:** ausente em 0/244 — com seguidores em queda, segue impossível atribuir perda/ganho a post específico na Graph API.

## Regras imutáveis
Integridade científica, sem engajamento falso, sem gasto sem aprovação, sem alterar credenciais, rastreabilidade completa: ideia → pesquisa → criativo → publicação → métricas → aprendizado.
