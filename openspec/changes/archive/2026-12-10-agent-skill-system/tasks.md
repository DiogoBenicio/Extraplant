# Tasks

## 1. Base: CLAUDE.md, script de verificação e higiene do OpenSpec

- [x] 1.1 [docs] Criar `CLAUDE.md` (≤ 120 linhas) com: resumo de uma linha apontando para o `context` do `openspec/config.yaml` (sem repeti-lo), regras globais (OpenSpec obrigatório, idioma, sem `.agents/`), fluxo "sessão principal orquestra, agentes executam", formato obrigatório do pacote de contexto e regra de `Lacunas de contexto` (design D3/D6), tabela de agentes, catálogo das 37 skills por camada (só nomes) e as duas tabelas do mapa (design D4). Verificar: o arquivo existe, `wc -l` ≤ 120 e as 11 capabilities de `openspec/specs/` aparecem no mapa.
- [x] 1.2 [docs] Criar `.claude/scripts/check-agent-system.sh` (bash, executável) com as 7 checagens do design D7. Verificar: rodando agora, ele falha apontando só as skills e agentes ainda inexistentes, e a checagem 7 (`.agents/` ausente) passa.
- [x] 1.3 [docs] Rodar `openspec update --dry-run --json` e confirmar que ele não recria `.agents/` nem links simbólicos. Se recriar, reconfigurar com `openspec init --tools claude --scope project` e repetir o dry-run. Verificar: a saída do dry-run não planeja escrita em `.agents/`.
  - Resultado: recria mesmo com `--tools claude` (testado em cópia descartável). O usuário decidiu aceitar `.agents/skills/` como depósito interno do OpenSpec (design D8); `openspec update` foi rodado e a checagem 7 passou a validar esse layout.

## 2. Lentes de método `bmad-*` (17)

- [x] 2.1 [docs] Criar as lentes de Analyst: `bmad-brainstorm`, `bmad-research`, `bmad-elicitation` (esta é a dona do pre-mortem, e as demais lentes só a referenciam). Verificar: o script não acusa limite (≤ 80 linhas) nem fato do projeto nessas três.
- [x] 2.2 [docs] Criar as lentes de PM: `bmad-product-brief` (saída: `kb-product`), `bmad-initiative-breakdown` (saída: `openspec/roadmap.md`, cada item é uma change a propor), `bmad-prd` (checklist de proposal/specs). Verificar com o script, e confirmar que nenhuma delas cria PRD, epic ou story em documento próprio.
- [x] 2.3 [docs] Criar `bmad-ux-design`, `bmad-architecture` (formato D1… e trade-offs; para pre-mortem, aponta para `bmad-elicitation`) e `bmad-readiness-check` (gate antes do apply). Verificar com o script.
- [x] 2.4 [testes] Criar as 5 lentes TEA a partir das versões do Prest.CS, retirando todo fato do projeto: `bmad-tea-test-design`, `bmad-tea-automate` (com a seção "quando ainda não há framework: propor e perguntar antes de adicionar dependência"), `bmad-tea-test-review`, `bmad-tea-nfr`, `bmad-tea-trace`. As referências a riscos, caminhos e ferramentas passam a apontar para `kb-testing`. Verificar: o script não encontra `proj-lambda`, `Explant`, `Jest`, `Strapi` nem `prefeitura` nessas lentes.
- [x] 2.5 [docs] Criar as lentes de revisão `bmad-review-edge-case-hunter` e `bmad-review-adversarial`, sem as "classes do projeto" (essas vão para as `kb-*` de cada área), e `bmad-knowledge-curation` (modos `bootstrap` e `retro`, formato e limite de `kb-*`, regra de citar o arquivo-fonte e de separar o observado do suposto). Verificar com o script.

## 3. Micro skills de conhecimento `kb-*` (13)

- [x] 3.1 [backend] Usando `bmad-knowledge-curation` no modo `bootstrap`, criar `kb-python-lambda`, `kb-api-contract`, `kb-region-catalog`, `kb-nasa-power`, `kb-aquacrop` a partir de `proj-lambda/`, `README.md` e das specs vigentes, citando o arquivo-fonte de cada fato. Verificar: corpo ≤ 40 linhas cada no script e conferência pontual de 3 fatos contra o código (ex.: os nomes dos campos de saída batem com `lambda_handler`).
- [x] 3.2 [frontend] Criar `kb-frontend-js` (inclui áudio), `kb-scoring`, `kb-farm-game` a partir de `Explant/`. Verificar: limite no script e conferência das chaves do `localStorage` (`ex_bestScore`, `ex_achievements`) e da fórmula de `computeScore`.
- [x] 3.3 [docs] Criar `kb-architecture`, `kb-deploy` (Dockerfile, ECR, Function URL, `proxy.py`), `kb-security`, `kb-testing` (estado atual sem testes, cenários como critério, riscos P0 do domínio) e `kb-product` (rascunho a partir do README, marcado para revisão do `pm`). Verificar: limite no script e que cada uma cita suas fontes.
- [x] 3.4 [docs] Rodar `.claude/scripts/check-agent-system.sh` e confirmar que as checagens 1, 2, 3 (skills), 4 e 6 passam. Verificar: só as checagens de agentes ainda podem falhar.

## 4. Agentes (12)

- [x] 4.1 [docs] Criar os utilitários `scout`, `runner`, `git-ops` (haiku, somente leitura, exceto o commit/validate pedido ao `git-ops`), com os comandos e caminhos do Extraplant (`python`, `docker build` em `proj-lambda/`, `openspec validate --strict`). Verificar: ≤ 30 linhas cada e `tools` inclui `Skill`.
- [x] 4.2 [docs] Criar os papéis de planejamento `analyst`, `pm`, `ux-designer`, `architect`, com as lentes pré-carregadas do design D3, as regras do pacote de contexto e a saída em formato curto. Verificar com o script (checagem 5).
- [x] 4.3 [docs] Criar os papéis de execução e qualidade `backend`, `frontend`, `test-architect`, `reviewer`, `knowledge-curator`. Nenhum pré-carrega `kb-*`. Todos seguem o pacote de contexto e terminam a resposta com `Lacunas de contexto:`. Se chamados sem `skills:` no pacote, pedem o pacote em vez de explorar. Verificar: o script passa por completo (código de saída 0).

## 5. Ganchos no OpenSpec

- [x] 5.1 [docs] Acrescentar ao `openspec/config.yaml` as `rules` do design D5 (proposal → `bmad-prd`; specs → `bmad-ux-design`; design → `bmad-architecture` + resumo de `bmad-tea-test-design` quando houver P0; tasks → prefixo de área **e último grupo obrigatório `Atualizar micro skills`**), preservando as `rules` existentes, e a linha de `context` apontando para o `CLAUDE.md`. Verificar: `openspec instructions proposal --change agent-skill-system --json` mostra as novas `rules`, e `openspec validate agent-skill-system --strict` passa.

## 6. Verificação integrada (piloto)

- [x] 6.1 [testes] Verificação manual do fluxo completo, sem alterar código do produto: para a tarefa 1.1 da change `unify-region-catalog`, a sessão principal monta o pacote de contexto só a partir do mapa, chama o `scout` com esse pacote pedindo o plano de implementação (sem editar) e confere que ele carregou só as skills listadas (`kb-region-catalog`, `kb-api-contract`, `kb-python-lambda`) e devolveu `Lacunas de contexto:`. Verificar: a resposta do agente cita as skills carregadas e as lacunas, e qualquer lacuna é registrada na seção abaixo.
- [x] 6.2 [testes] Revisar este sistema com o agente `reviewer` (lentes adversarial + edge case) contra o design D1–D7, com foco em duplicação entre skills e em fato do projeto vazando para lentes. Corrigir os achados do balde `patch`. Verificar: `check-agent-system.sh` com código 0 depois das correções.

## 7. Atualizar micro skills

- [x] 7.1 [docs] `knowledge-curator` no modo `retro` atualiza as `kb-*` e o mapa com as lacunas registradas abaixo e com o que o piloto revelou. Verificar: `check-agent-system.sh` com código 0 e a tarefa registra o que mudou (ou "sem alteração de conhecimento").
  - Feito na sessão principal (o agente só carrega após reiniciar): `+` regra do pacote de contexto incluir a spec delta em `arquivos:`; `+` acréscimos de área no mapa (`[backend]` → `kb-python-lambda`, `[frontend]` → `kb-frontend-js`); `+` aviso de reinício para agentes novos no `CLAUDE.md`; `+ kb-deploy`: o Dockerfile copia só dois arquivos. Script: OK.

## 8. Remover duplicação com o OpenSpec (design D9)

- [x] 8.1 [docs] Mover para as `rules` do `config.yaml` os itens únicos de `bmad-prd` (proposal: métrica de sucesso e MoSCoW; specs: NFR com limiar e caminho infeliz), trocar a rule de design para "princípios de `bmad-architecture`" e remover `bmad-prd` (pasta, catálogo, mapa, agente `pm`). Verificar: `openspec instructions proposal --change agent-skill-system --json` mostra as rules novas e o script não acusa referência a `bmad-prd`.
- [x] 8.2 [docs] Fundir `bmad-brainstorm` em `bmad-elicitation` (catálogo de técnicas de ideação e de elicitação, sem a "postura" que é do `openspec-explore`) e remover `bmad-brainstorm` (pasta, catálogo, mapa, agente `analyst`). Verificar: script OK e `bmad-elicitation` dentro do limite.
- [x] 8.3 [docs] Enxugar `bmad-architecture` (só princípios e critérios de trade-off), `bmad-readiness-check` (só cobertura cruzada) e `bmad-tea-trace` (só cenário → teste e gate de testes, citando que o `verify` do OpenSpec não está ativo). Verificar: nenhuma das três descreve seções ou formato de artefato que o schema já define.
- [x] 8.4 [docs] Tirar das `kb-*` o que repete as specs ou o `context` do `config.yaml`, trocando por referência (`openspec/specs/<cap>/spec.md` ou `openspec/config.yaml`), e ajustar o `CLAUDE.md` para tratar o `config.yaml` como fonte única. Verificar: `kb-scoring` e `kb-api-contract` não trazem mais fórmulas nem tabelas de contrato, e o script sai com OK.
- [x] 8.5 [docs] Tirar dos agentes os fatos do projeto (fluxo de branches do `git-ops` → `kb-deploy`; mapa de pastas do `scout` → `kb-architecture`; comandos do `runner` → `kb-testing`/`kb-deploy`/`kb-python-lambda`; escopo detalhado de `backend`/`frontend`). Os agentes carregam a `kb-*` quando precisam. Verificar: script OK.
- [x] 8.6 [docs] Modelo e esforço por agente (design D10): campo `effort` em todo agente, coluna "Esforço" na tabela do `CLAUDE.md`, regra de rebaixar tarefa pequena para `haiku`/`low` na chamada e checagem no script (valor válido e igual à tabela). Verificar: script OK e teste negativo com esforço inválido falha.

## 9. Atualizar micro skills (após a limpeza)

- [x] 9.1 [docs] `knowledge-curator` no modo `retro` confere as `kb-*` e o mapa depois do grupo 8 (referências válidas, nada perdido que não esteja na spec ou no config). Verificar: script com código 0 e registro do que mudou. Feito: script OK (35 skills, 12 agentes); referências e linhas citadas conferidas; nenhum fato perdido nem repetido; só `kb-aquacrop` mudou (`agua` personalizado virou `Divergência:` com a spec crop-simulation); mapa sem alteração.
- [x] 9.2 [docs] Conferir as `kb-*` alteradas em 8.5 (`kb-deploy`, `kb-architecture`, `kb-testing`): dentro de 40 linhas, com `Fontes:` e sem repetir spec ou config. Feito: script OK (35 skills, 12 agentes); mapa sem alteração.

## Lacunas de contexto

<!-- Preenchido pelo orquestrador durante o apply (design D6); lido pelo knowledge-curator no modo retro. -->

- 6.1 (piloto, `scout` emulado): o pacote não incluiu a spec delta da change (`openspec/changes/unify-region-catalog/specs/region-catalog/spec.md`), e o agente não soube se havia formato ou ordenação exigidos. → O pacote de contexto deve sempre listar em `arquivos:` a spec delta da capability da tarefa.
- 6.1: o mapa não acrescenta a `kb-*` da área da tarefa. Numa tarefa que toca `proj-lambda/`, faltou `kb-python-lambda` (o agente descobriu sozinho que o Dockerfile só copia `requirements.txt` e `lambda_function.py`). → Acréscimo no mapa: `[backend]` → `+kb-python-lambda`, `[frontend]` → `+kb-frontend-js`; e `kb-deploy` deve registrar o que o Dockerfile copia.
- 6.1: os agentes criados durante a sessão só ficam disponíveis depois de reiniciar o Claude Code; o piloto emulou o `scout` com um agente genérico (haiku) usando o corpo do `scout.md`.

## Workflow follow-up

- Arquivar a change com `openspec archive agent-skill-system -y` depois da revisão.
- Commit somente quando o usuário pedir.
