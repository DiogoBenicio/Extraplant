# Design

## Context

A motivação está em proposal.md (seção Why).

Estado atual:
- `.claude/skills/` tem só as 7 skills `openspec-*`, geradas pelo CLI do OpenSpec 2.3.0. Elas eram links simbólicos para `.agents/skills/`; foram trocadas por cópias reais e `.agents/` foi removido.
- Não há `CLAUDE.md`, `.claude/agents/` nem `.claude/settings.json`.
- O `openspec/config.yaml` já descreve o projeto, as 11 capabilities e as convenções, e é injetado nas instruções de cada artefato do OpenSpec.
- Código pequeno: `proj-lambda/lambda_function.py` (251 linhas) e `Explant/` (`app.js` 451, `farm.js` 120, `index.html`, `styles.css`, `proxy.py`). Sem testes automatizados.
- Referência: `/Prest.CS/.claude` (8 agentes curtos e skills por camada, com lentes `bmad-*` já adaptadas). Lá as skills misturam método com fatos do projeto (ex.: `bmad-review-edge-case-hunter` traz "classes do Prest.CS") e são pré-carregadas em bloco pelo frontmatter `skills:`.

Restrições do Claude Code que moldam o desenho:
- A `description` de toda skill fica no contexto da sessão o tempo todo. O corpo só é carregado quando a skill é invocada.
- Um subagente começa sem contexto. O frontmatter `skills:` pré-carrega skills de forma **estática**. Para carregar de forma dinâmica, o agente precisa ter a ferramenta `Skill` e receber os nomes no prompt.

## Goals / Non-Goals

**Goals:**
- O contexto de cada agente é formado pelo papel (arquivo do agente), pelas lentes do papel e por 1–4 micro skills `kb-*` escolhidas pelo mapa.
- Nenhum assunto tem duas skills donas. A separação entre camadas é verificável por script.
- O conhecimento melhora a cada change arquivada (ciclo de aprendizado).
- Nenhuma edição nas skills geradas pelo CLI. A integração com o OpenSpec acontece por `config.yaml` e `CLAUDE.md`.

**Non-Goals:**
- Hooks automáticos do Claude Code para injetar contexto (ficam para depois, se o mapa manual se provar insuficiente).
- Comandos `/` próprios: as skills já são invocáveis por nome.
- Medir o consumo de tokens de forma automatizada.

## Decisions

### D1 — Três camadas com regra de pertencimento exclusiva

| Camada | Prefixo | Contém | Não pode conter |
|---|---|---|---|
| Fluxo | `openspec-*`, `openspec` | ciclo de vida de change | — (gerada pelo CLI, intocada) |
| Lente | `bmad-*` | **método**: passos, critérios, formatos de saída | caminhos, nomes de arquivos ou fatos do Extraplant |
| Conhecimento | `kb-*` | **fatos** do Extraplant: onde fica, como funciona, invariantes, riscos | passo a passo de método, critérios genéricos |

Uma lente diz *como* revisar, testar ou decidir. Uma `kb` diz *o que é verdade* neste sistema. Ao combinar as duas, o agente recebe método e fatos sem repetição. A lente aponta para "a kb da área" (ex.: "os riscos P0 do domínio vêm de `kb-testing`"), nunca copia o fato.

*Alternativa descartada:* skills por camada técnica no estilo Prest.CS (`strapi-patterns` com 80 linhas de tudo). Elas carregam conhecimento demais por tarefa e acabam duplicando conteúdo entre lente e pacote.

### D2 — Catálogo de skills

**Fluxo (7, existentes):** `openspec`, `openspec-explore`, `openspec-propose`, `openspec-apply-change`, `openspec-update-change`, `openspec-sync-specs`, `openspec-archive-change`.

**Lentes (15), por papel do BMAD** (revisado pela D9):

| Papel | Lente | Ponto de uso no OpenSpec |
|---|---|---|
| Analyst | `bmad-research` — pesquisa de domínio, técnica e mercado com fontes e nível de confiança | explore, ou insumo da proposal |
| Analyst | `bmad-elicitation` — catálogo de técnicas nomeadas de ideação e elicitação (SCAMPER, inversão, pre-mortem, red team, socrático, 5 porquês, mesa de stakeholders) | profundidade extra dentro de `openspec-explore` ou para refinar um artefato |
| PM | `bmad-product-brief` — visão, público, problema, métricas de sucesso | escreve/atualiza `kb-product` |
| PM | `bmad-initiative-breakdown` — iniciativa grande → sequência de changes com dependências | escreve `openspec/roadmap.md` e cada item vira `openspec-propose` |
| UX | `bmad-ux-design` — fluxo, estados (vazio/carregando/erro/sucesso), hierarquia, microcopy, acessibilidade | cenários de UI nas specs |
| Architect | `bmad-architecture` — princípios e critérios de trade-off (o formato do design.md é do schema) | design.md |
| Architect | `bmad-readiness-check` — cobertura cruzada: cenário → tarefa, decisão → tarefa, risco → dono, capability → mapa | antes de `openspec-apply-change` |
| TEA | `bmad-tea-test-design` — riscos P×I, prioridades P0–P3, cobertura por nível | change com risco P0 |
| TEA | `bmad-tea-automate` — ATDD (red) e expand; inclui como iniciar um framework de testes quando ainda não existe | tarefas de teste |
| TEA | `bmad-tea-test-review` — critérios fixos HIGH/MEDIUM/LOW e recomendação derivada | revisar testes |
| TEA | `bmad-tea-nfr` — evidência de NFR com PASS/CONCERNS/FAIL | auditoria |
| TEA | `bmad-tea-trace` — matriz cenário → **teste** e gate quantitativo de testes | antes do archive |
| Review | `bmad-review-edge-case-hunter` — enumeração mecânica de fronteiras sem guarda | revisão de diff ou spec |
| Review | `bmad-review-adversarial` — ceticismo, foco no que falta | revisão de diff ou artefato |
| Learning | `bmad-knowledge-curation` — modo `bootstrap` (document-project: gerar `kb-*` a partir do código) e modo `retro` (retrospectiva: lacunas → `kb-*` e mapa) | última tarefa de toda change (antes do archive), ou sob demanda |

Do BMAD **não entram**: PRD como documento, epics/stories, sprint planning, create-story, dev-story, correct-course, party mode e tech writer. Os equivalentes no OpenSpec são proposal+specs, tasks, `openspec-apply-change` e `openspec-update-change`. Importar esses itens criaria duas skills donas do mesmo passo. O `test-strategy` do Prest.CS também não é copiado: o método fica nas lentes TEA, os fatos ficam em `kb-testing` e o "qual lente usar quando" fica no mapa (D4).

**Conhecimento (13), um assunto cada, ≤ 40 linhas de corpo:**

| Skill | Assunto |
|---|---|
| `kb-product` | visão, público, objetivos, métricas (mantida por `bmad-product-brief`) |
| `kb-architecture` | componentes, fluxo navegador → proxy (dev) → Lambda → NASA POWER/AquaCrop, invariantes |
| `kb-python-lambda` | convenções de `proj-lambda/`, handler, dependências fixadas, execução local |
| `kb-frontend-js` | `Explant/` sem build, organização de `app.js`/`farm.js`, Chart.js via CDN, chaves do `localStorage`, áudio sintetizado |
| `kb-api-contract` | entrada/saída/erros da Function URL, campos em pt-BR, regra de change MODIFIED e README |
| `kb-region-catalog` | catálogo duplicado (`lambda_function.py` e `app.js`) e regra de sincronia |
| `kb-nasa-power` | endpoint, parâmetros, unidades, cálculo de ET0, falhas conhecidas |
| `kb-aquacrop` | AquaCrop-OSPy 3.0.11: entradas, solo, cultura, irrigação (`agua`), saídas e unidades |
| `kb-scoring` | fórmula do score, badges, dicas, conquistas e melhor score |
| `kb-farm-game` | minijogo Fazendinha: grade, ações, ligação com a simulação |
| `kb-deploy` | Docker/ECR/Lambda Function URL e proxy CORS local |
| `kb-testing` | estado dos testes, ferramentas adotadas ou propostas, cenários como critério, riscos P0 do domínio |
| `kb-security` | Function URL pública, CORS, validação de entrada, segredos, limites de custo da Lambda |

Total: 35 skills, cada assunto com um único dono.

### D3 — Agentes são papéis; o conhecimento chega pelo pacote de contexto

Os agentes ficam em `.claude/agents/`, com no máximo 30 linhas e sempre com a ferramenta `Skill`. O frontmatter `skills:` só lista as **lentes intrínsecas ao papel**, nunca uma `kb-*`.

| Agente | Modelo | Lentes pré-carregadas | Escreve código? |
|---|---|---|---|
| `scout` | haiku | — | não |
| `runner` | haiku | — | não |
| `git-ops` | haiku | — | não (só commit/validate quando pedido) |
| `analyst` | sonnet | `bmad-research`, `bmad-elicitation` | não |
| `pm` | sonnet | `bmad-product-brief`, `bmad-initiative-breakdown` | só artefatos |
| `ux-designer` | sonnet | `bmad-ux-design` | só artefatos |
| `architect` | inherit | `bmad-architecture`, `bmad-readiness-check` | só artefatos |
| `test-architect` | sonnet | `bmad-tea-test-design`, `bmad-tea-automate`, `bmad-tea-test-review` (`nfr`/`trace` sob demanda) | testes |
| `reviewer` | sonnet | `bmad-review-edge-case-hunter`, `bmad-review-adversarial` | não |
| `backend` | sonnet | — | `proj-lambda/` |
| `frontend` | sonnet | — | `Explant/` |
| `knowledge-curator` | sonnet | `bmad-knowledge-curation` | só `kb-*` e mapa |

O papel de Scrum Master do BMAD é exercido pela sessão principal (orquestrador). O Quick Flow Solo Dev do BMAD corresponde à sessão principal fazendo mudanças pequenas sem delegar.

**Pacote de contexto** (o prompt que o orquestrador envia, sempre neste formato):

```
change: <nome> · tarefa: <n.m>        (ou: pedido: <uma frase>)
arquivos: <caminhos>
skills: <kb-a>, <kb-b>[, <lente extra>]
entrega: <o que devolver>
```

Regras do agente:
1. Carregar com `Skill` **exatamente** as skills listadas, antes de ler código.
2. Ler só a linha da tarefa, o cenário ligado a ela e os arquivos indicados.
3. Se faltar conhecimento, pode carregar **uma** `kb-*` extra ou ler código. O que precisou descobrir vai numa linha final `Lacunas de contexto:` da resposta (vazia = "nenhuma").

*Alternativa descartada:* pré-carregar `kb-*` no frontmatter de cada agente. É estático, então o `backend` carregaria `kb-aquacrop` mesmo numa tarefa de contrato da API, e voltaríamos ao problema de contexto difuso.
*Alternativa descartada:* hook `SubagentStart` que injeta contexto. Dá mais automação, porém o comportamento fica opaco e frágil. Pode ser revisto depois que o mapa estabilizar.

### D4 — Mapa determinístico no `CLAUDE.md`

O mapa fica no `CLAUDE.md` porque o orquestrador já carrega esse arquivo em toda sessão: não precisa de leitura extra e serve de fonte única. Duas tabelas:

**Capability → kb** (cobre as 11 capabilities de `openspec/specs/`):

| Capability | kb |
|---|---|
| region-catalog | `kb-region-catalog`, `kb-api-contract` |
| climate-data | `kb-nasa-power`, `kb-python-lambda` |
| crop-simulation | `kb-aquacrop`, `kb-python-lambda` |
| simulation-api | `kb-api-contract`, `kb-python-lambda` |
| lambda-deployment | `kb-deploy` |
| cors-proxy | `kb-deploy` |
| simulation-client | `kb-frontend-js`, `kb-api-contract` |
| sustainability-score | `kb-scoring`, `kb-frontend-js` |
| player-progress | `kb-scoring`, `kb-frontend-js` |
| audio-feedback | `kb-frontend-js` |
| farm-game | `kb-farm-game`, `kb-frontend-js` |

Acréscimos transversais: tarefa com entrada externa, CORS ou deploy → `+kb-security`. Tarefa de teste → `+kb-testing`. Decisão que cruza camadas → `+kb-architecture`. Decisão de produto → `+kb-product`.

**Tipo de tarefa → agente + lentes:** ideação → `analyst`; pesquisa → `analyst`; visão ou roadmap → `pm`; proposal/specs → sessão principal com `openspec-propose`, guiada pelas rules do `config.yaml` (UI: `ux-designer`); design.md → sessão principal com `bmad-architecture` (cruza camadas: `architect`); gate antes do apply → `bmad-readiness-check`; implementação → `backend`/`frontend`; testes → `test-architect`; revisão → `reviewer` (+`kb-security`); última tarefa da change, antes do archive → `knowledge-curator` (modo `retro`).

As capabilities da change vêm da proposal. As tarefas do `tasks.md` dizem a área. Com isso o orquestrador monta o pacote sem precisar explorar o código.

*Alternativa descartada:* chave própria no `openspec/config.yaml`. O OpenSpec não define essa chave e ela poderia ser rejeitada ou perdida num `openspec update`. Além disso, o conteúdo de `config.yaml` entra em toda instrução de artefato, o que é custo sem uso.

### D5 — Ganchos BMAD no OpenSpec pelas `rules` do `config.yaml`

As `rules` por artefato chegam ao escritor dos artefatos via `openspec instructions`. Acrescentamos:
- proposal: métrica de sucesso observável e escopo MoSCoW (rules próprias no `config.yaml`, sem lente; D9).
- specs: cenários de interface seguem `bmad-ux-design` (estados vazio, carregando, erro e sucesso).
- specs: NFR relevante vira requisito com limiar; cenários cobrem o caminho infeliz (D9).
- design: aplicar os princípios e critérios de `bmad-architecture` (o formato de decisão é o do schema). Change com risco P0 inclui um resumo de `bmad-tea-test-design`.
- tasks: cada tarefa começa com a área entre colchetes (`[backend]`, `[frontend]`, `[testes]`, `[docs]`) para roteamento.
- tasks: o **último grupo de toda change** é `Atualizar micro skills`, com a tarefa rastreada "[docs] `knowledge-curator` no modo `retro` atualiza as `kb-*` e o mapa afetados pela change e pelas lacunas registradas; verificar com `check-agent-system.sh` com código 0". Assim a change não chega a `all_done` sem atualizar o conhecimento (D6).

E uma linha no `context`: "Orquestração de agentes e mapa de micro skills: ver CLAUDE.md". As regras de teste e de revisão ficam fora das `rules` (já estão no mapa). As `rules` existentes são preservadas.

### D6 — Ciclo de aprendizado obrigatório ao final de cada change

Decisão do usuário: as micro skills **têm** que ser atualizadas ao final de cada change.

1. Cada resposta de agente termina com `Lacunas de contexto:`.
2. O orquestrador anota as lacunas não vazias numa seção `## Lacunas de contexto` no fim do `tasks.md` da change, fora das tarefas rastreadas.
3. **Antes do archive**, como última tarefa rastreada da change (imposta pela rule de tasks, D5), o `knowledge-curator` (modo `retro`) lê essa seção e o diff da change e atualiza as `kb-*` afetadas: fato novo, fato que mudou, `kb` que estourou o limite e precisa ser dividida, linha do mapa errada, capability nova sem linha no mapa. Se nada mudou, registra "sem alteração de conhecimento" na tarefa.
4. Em seguida roda o script de verificação (D7). A atualização entra no mesmo commit da change.

*Alternativa descartada:* retro depois do archive, como passo opcional. É fácil de esquecer, e as `kb-*` desatualizadas contaminariam a change seguinte.

Assim, cada change deixa o contexto mais preciso para a próxima.

### D7 — Script de verificação `.claude/scripts/check-agent-system.sh`

Em bash, sem dependências. Sai com código ≠ 0 se alguma checagem falhar e lista as violações:
1. Toda pasta de `.claude/skills/` aparece **uma vez** no catálogo do `CLAUDE.md`, e todo item do catálogo existe como pasta.
2. Prefixo válido por camada (`openspec`, `openspec-*`, `bmad-*`, `kb-*`). Não há duas skills com a mesma `description`.
3. Limites: corpo de `kb-*` ≤ 40 linhas; `bmad-*` ≤ 80; agentes ≤ 30; `CLAUDE.md` ≤ 120.
4. Toda capability de `openspec/specs/` tem linha no mapa, e toda `kb-*` citada no mapa existe.
5. O `skills:` dos agentes só referencia skills existentes e nunca `kb-*`. Todo agente tem `Skill` em `tools`.
6. Lentes `bmad-*` não citam fatos do projeto (grep por `proj-lambda`, `Explant`, `lambda_function`, `app.js`, `farm.js`, `Extraplant`, `NASA`, `AquaCrop`).
7. Layout do OpenSpec (decisão D8): `.agents/` só contém `skills/openspec*`; os únicos links em `.claude/` são skills `openspec*` apontando para `.agents/skills/<mesmo nome>`, sem link quebrado.

Acrescentado após a revisão (6.2): cada nome do catálogo está na linha da sua camada; descrição de `bmad-*`, `kb-*` e agentes ≤ 25 palavras; toda `kb-*` tem `Fontes:`; mapa ↔ `openspec/specs/` nos dois sentidos e capabilities presentes no `config.yaml`; referências a skills no `config.yaml` existem e a rule "Atualizar micro skills" está lá; `model` do agente é válido e igual ao da tabela; agentes somente leitura sem Edit/Write; agente fora da tabela é detectado; bloco "Pacote de contexto" idêntico em todos os agentes; termos proibidos nas lentes sem diferenciar maiúsculas. O script é a fonte única dos limites numéricos.

### D8 — `.agents/skills/` aceito como depósito interno do OpenSpec

O dry-run da tarefa 1.3 mostrou que o OpenSpec 2.3 usa `.agents/skills/` como depósito canônico das skills dele, mesmo com `--tools claude`, e só cria links em `.claude/skills/`. Não é um alvo do Codex. **Decisão do usuário:** aceitar esse layout e manter `openspec update` funcionando. As skills do projeto (`bmad-*`, `kb-*`) e os agentes continuam só em `.claude/`; a checagem 7 garante que `.agents/` guarda apenas skills `openspec*`.
*Alternativas descartadas:* script que refaz as cópias e apaga `.agents/` depois de cada update (mais uma peça para manter); proibir `openspec update` (atualização manual do CLI).

### D9 — Sem duplicação com o OpenSpec: fonte única por tipo de conteúdo

Revisão pedida pelo usuário depois do apply. Cada tipo de conteúdo tem um dono:

| Conteúdo | Dono | Os outros só referenciam |
|---|---|---|
| Contexto do projeto, componentes, convenções, mapa de capabilities | `openspec/config.yaml` (`context`) | `CLAUDE.md` e `kb-*` apontam para ele |
| Regras de qualidade dos artefatos | `openspec/config.yaml` (`rules`) + instruções do schema | lentes não repetem |
| Comportamento do sistema (requisitos, fórmulas, contrato) | `openspec/specs/<cap>/spec.md` | `kb-*` apontam para a spec |
| Onde está no código, armadilhas, divergências código × spec | `kb-*` | — |
| Método (como revisar, testar, decidir) | lentes `bmad-*` | — |

Consequências:
- **`bmad-prd` removida.** Os itens que o OpenSpec não cobria (métrica de sucesso, MoSCoW, NFR com limiar, caminho infeliz) viraram rules do `config.yaml`.
- **`bmad-brainstorm` fundida em `bmad-elicitation`.** A postura de exploração é do `openspec-explore`; a lente é só o catálogo de técnicas nomeadas.
- **`bmad-architecture`** perde o formato de decisão (o schema pede Decisions com alternativas) e fica com princípios e critérios.
- **`bmad-readiness-check`** perde o que a instrução de tasks já cobra e fica com a cobertura cruzada.
- **`bmad-tea-trace`** restrita a testes. O workflow `verify` do OpenSpec (implementação × artefatos) não é ativado agora; se for ativado, o trace continua só com o gate de testes.
- **`kb-*`** deixam de repetir requisitos das specs e o `context` do config.

*Alternativa descartada:* ativar o `verify` e remover o trace. O `verify` não mede cobertura de testes por prioridade, que é o valor do TEA.

### D10 — Modelo e esforço proporcionais à tarefa

Cada agente declara `model` e `effort` no frontmatter, e a tabela do `CLAUDE.md` repete os dois (o script confere). Padrão: utilitários (`scout`, `runner`, `git-ops`) e `knowledge-curator` em `low`; papéis em `sonnet`/`medium`; `architect` em `inherit`/`high`. Na chamada, a sessão principal rebaixa tarefa pequena (mecânica, um arquivo, sem decisão) para `haiku`/`low` e sobe tarefa ambígua ou com risco P0 para `effort: high`. Objetivo: economizar tokens e tempo sem perder qualidade onde há decisão. Os agentes não guardam fatos do projeto (D9): o que precisam do repositório vem de uma `kb-*`.

## Risks / Trade-offs

- [O orquestrador ignora o mapa e delega sem `skills:`] → o `CLAUDE.md` define o pacote de contexto como formato obrigatório, e o agente sem `skills:` responde pedindo o pacote em vez de explorar.
- [Uma `kb-*` envelhece e passa a afirmar algo falso] → curadoria `retro` obrigatória como última tarefa de cada change, e cada `kb` cita o arquivo-fonte de cada fato para conferência rápida.
- [35 descrições sempre no contexto] → descrições de no máximo ~25 palavras, focadas em *quando usar*. Isso é aceito porque o ganho por delegação (sem exploração) supera o custo fixo.
- [Micro skill pequena demais vira fragmentação] → granularidade por assunto, não por arquivo. O limite de 40 linhas força a divisão só quando o assunto cresce.
- [`openspec update` recria `.agents/`] → confirmado na implementação e aceito (D8). A checagem 7 impede que skills do projeto parem lá.
- [O conteúdo das `kb-*` vem da leitura do código atual e pode herdar ambiguidades] → a curadoria `bootstrap` registra o que é observado e o que é suposição, e não inventa comportamento.

## Migration Plan

Sem migração de dados. Tudo é aditivo: arquivos novos e `rules` acrescentadas ao `config.yaml`. Rollback: `git revert` do commit, ou remover `CLAUDE.md`, `.claude/agents/`, `.claude/skills/bmad-*`, `.claude/skills/kb-*` e `.claude/scripts/`. As skills `openspec-*` continuam funcionando sozinhas.
