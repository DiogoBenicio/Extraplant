# Proposal

## Why

Hoje o Extraplant só tem as 7 skills de fluxo do OpenSpec. Não há agentes, nem conhecimento do sistema empacotado, nem lentes de qualidade. Quando uma tarefa é delegada, o agente precisa redescobrir o projeto lendo arquivos inteiros: gasta tokens e trabalha com um contexto difuso. Queremos que a sessão principal (orquestrador) monte, para cada agente, um contexto pequeno e focado na tarefa, composto de micro skills. Queremos também trazer do BMAD o que falta ao OpenSpec (análise, produto, UX, arquitetura, testes, revisão e aprendizado contínuo), sem duplicar o ciclo de vida, que continua sendo do OpenSpec.

## What Changes

- **Arquitetura de skills em três camadas, sem sobreposição:**
  - **Fluxo** (`openspec-*`): as 7 skills geradas pelo CLI do OpenSpec, sem alteração. Elas são donas do ciclo de vida explorar → propor → implementar → atualizar → sincronizar → arquivar.
  - **Lentes de método** (`bmad-*`): técnicas do BMAD sem nenhum fato do projeto (pesquisa, elicitação, product brief, quebra de iniciativa em changes, UX, arquitetura, readiness check, as 5 lentes de teste do TEA, 2 lentes de revisão e curadoria de conhecimento). Nenhuma repete o que o OpenSpec já faz (design D9).
  - **Conhecimento** (`kb-*`): micro skills com fatos do Extraplant, um assunto por skill e no máximo 40 linhas (produto, arquitetura, Python/Lambda, frontend JS, contrato da API, catálogo de regiões, NASA POWER, AquaCrop, score, minijogo, deploy, testes, segurança).
- **Agentes como papéis enxutos** em `.claude/agents/`: `scout`, `runner`, `git-ops` (baratos); `analyst`, `pm`, `ux-designer`, `architect`, `test-architect`, `reviewer`, `backend`, `frontend`, `knowledge-curator`. O agente define papel, modelo, ferramentas e formato de resposta. O conhecimento sobre o sistema chega pelas micro skills que o orquestrador indica.
- **Mapa determinístico de contexto** no `CLAUDE.md` (novo): capability → skills `kb-*` e tipo de tarefa → agente + lentes `bmad-*`. O orquestrador monta o pacote de contexto de cada chamada a partir dele.
- **Ciclo de aprendizado:** os agentes reportam as lacunas de contexto que encontraram. Depois de cada archive, o `knowledge-curator` atualiza as `kb-*` e o mapa (é a retrospectiva do BMAD, voltada para o conhecimento).
- **Ganchos do BMAD dentro do OpenSpec** pelas `rules` do `openspec/config.yaml`: itens de produto que o schema não cobre (métrica, MoSCoW, NFR com limiar, caminho infeliz), design com os princípios de `bmad-architecture`, specs de interface com `bmad-ux-design` e gate `bmad-readiness-check` antes do apply. As skills geradas pelo CLI não são editadas.
- **Fonte única por tipo de conteúdo** (design D9): `config.yaml` para contexto e regras, specs para comportamento, `kb-*` para código e armadilhas, lentes para método.
- **Script de verificação** `.claude/scripts/check-agent-system.sh`: garante que não há skill duplicada nem fora do catálogo, que os limites de tamanho são respeitados, que o mapa cobre todas as capabilities e que lentes não contêm fatos do projeto.
- **`.agents/skills/`:** removida no início achando que era do Codex; a implementação mostrou que é o depósito interno do OpenSpec, e ela foi restaurada por decisão do usuário (design D8).

**Fora de escopo:**
- Do BMAD não entram PRD em documento separado, epics/stories, sprint planning, dev-story e correct-course: eles duplicariam proposal/specs, tasks, apply e update-change do OpenSpec. Também ficam de fora party mode, tech writer e expansion packs.
- Alterar as skills `openspec-*` geradas pelo CLI.
- Criar suíte de testes automatizados do produto. A lente `bmad-tea-automate` só orienta como fazer isso em uma change futura.
- Qualquer mudança em `proj-lambda/` ou `Explant/`.
- A integração de múltiplas fontes climáticas (`doc/integracao-fontes-climaticas.md`).

## Capabilities

### New Capabilities

Nenhuma. A change é só de ferramental de desenvolvimento (agentes, skills, `CLAUDE.md`, script de verificação) e não altera nenhum comportamento observável do produto. Por isso declara `skip_specs: true`. As regras do sistema de agentes ficam no `CLAUDE.md` e são verificadas pelo script, não por spec.

### Modified Capabilities

Nenhuma.

## Impact

- **Novos arquivos:** `CLAUDE.md`, `.claude/agents/*.md` (12), `.claude/skills/bmad-*` (15), `.claude/skills/kb-*` (13), `.claude/scripts/check-agent-system.sh`, `openspec/roadmap.md` (criado sob demanda pela lente `bmad-initiative-breakdown`).
- **Alterado:** `openspec/config.yaml` (só `rules` e uma linha de `context` apontando para o `CLAUDE.md`).
- **Contrato público da API (`simulation-api`):** não muda.
- **Custo fixo por sessão:** as descrições das cerca de 35 skills ficam sempre no contexto (aprox. 1–1,5 mil tokens), assim como o `CLAUDE.md` (meta: ≤ 120 linhas). Em troca, cada agente recebe só as 1–4 micro skills da tarefa, em vez de explorar o repositório.
- **Changes em andamento** (`unify-region-catalog`, `fix-client-error-handling`, `harden-simulation-api-validation`): não são afetadas. Passam a poder ser implementadas pelos agentes novos.
