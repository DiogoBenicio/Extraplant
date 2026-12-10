# Proposal

## Why

O nome do produto é **Explant**; "Extraplant" foi um erro que se espalhou por página, specs, docs, skills, pasta raiz e repositório. Corrigir agora, antes da arquitetura de microserviços (que adota o prefixo `explant-` em todos os serviços), evita carregar o nome errado para dezenas de novos arquivos e containers.

## What Changes

**Must**
- A página do frontend passa a exibir **Explant** no `<title>` e no cabeçalho `<h1>` (hoje "Extraplant").
- A pasta do frontend `Explant/` é renomeada para `explant-web/`, seguindo o padrão `explant-<nome>-<tipo>`; todas as referências de caminho são atualizadas (`scripts/sync_regions.py`, README, `config.yaml`, specs, kb-*, agente `frontend`, CLAUDE.md, changes em andamento).
- Todas as menções a "Extraplant" fora do histórico arquivado passam a "Explant" (README, `config.yaml`, specs, `doc/`, kb-*, script de verificação, CLAUDE.md).

**Should**
- A pasta raiz local `/extraplant` é renomeada para `/explant`, e a memória do Claude Code indexada pelo caminho antigo é migrada.
- O repositório GitHub `DiogoBenicio/Extraplant` é renomeado para `DiogoBenicio/Explant` e o remote `origin` é atualizado.

**Could**
- Nada.

Não há mudança no contrato público da API (simulation-api): campos, rota e erros ficam iguais.

## Capabilities

### New Capabilities

Nenhuma.

### Modified Capabilities
- `cors-proxy`: o cenário "Abrir o frontend" passa a iniciar o proxy em `explant-web/` e a servir a página do Explant.
- `simulation-client`: novo requisito de identidade do produto (nome Explant no título e no cabeçalho da página).

## Impact

- Código: `Explant/` → `explant-web/` (`index.html`, `proxy.py`, `regions.js` gerado, demais arquivos só movidos), `scripts/sync_regions.py` (destino do arquivo gerado).
- Docs e ferramental: README, `doc/integracao-fontes-climaticas.md`, `openspec/config.yaml`, specs `cors-proxy` e `simulation-api` (Purpose), `.claude/skills/kb-*`, `.claude/agents/frontend.md`, `.claude/scripts/check-agent-system.sh`, CLAUDE.md, textos das changes em andamento `fix-client-error-handling` e `harden-simulation-api-validation`.
- Fora do repositório: pasta raiz local, repositório GitHub (o GitHub redireciona a URL antiga), diretório de memória do Claude Code. O `upstream` (`danielabenicio/Extraplant`) pertence a outra conta e não é renomeado.
- Chaves de `localStorage` não usam o nome do produto: o progresso dos jogadores é preservado.

## Fora de escopo

- Renomear `proj-lambda/` (fica para a change que a transformar em `explant-simulation-worker`).
- Renomear o repositório `upstream` de outra conta.
- Reescrever o histórico arquivado (`openspec/changes/archive/`) e o histórico do git.
- Qualquer mudança de comportamento além do nome exibido.

## Métrica de sucesso

`grep -rIi extraplant` fora de `.git/` e `openspec/changes/archive/` não retorna nada; a página aberta pelo proxy em `explant-web/` mostra "Explant"; `git remote get-url origin` aponta para `DiogoBenicio/Explant`.
