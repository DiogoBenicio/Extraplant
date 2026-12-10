# Tasks

## 1. Frontend e script de sincronia

- [x] 1.1 [frontend] `git mv Explant explant-web` e trocar "Extraplant" por "Explant" no `<title>` e no `<h1>` de `explant-web/index.html`; verificar com `git status` (arquivos como renomeados) e `grep -i extraplant explant-web/` vazio
- [x] 1.2 [backend] Atualizar o destino em `scripts/sync_regions.py` para `explant-web/regions.js` (docstring e constante), regenerar e verificar com `python3 scripts/sync_regions.py --check` saindo com código 0
- [x] 1.3 [testes] Verificação manual: iniciar `python3 proxy.py` dentro de `explant-web/`, abrir http://localhost:8001/index.html e conferir os cenários "Abrir o frontend" e "Arquivo inexistente" (cors-proxy) e "Página carregada", "Nome antigo ausente" e "Progresso preservado após o rename" (simulation-client)

## 2. Specs, config e documentação

- [x] 2.1 [docs] Trocar "Extraplant" → "Explant" e `Explant/` → `explant-web/` em `openspec/config.yaml`, no Purpose de `openspec/specs/simulation-api/spec.md`, no README e em `doc/integracao-fontes-climaticas.md`; verificar com `openspec validate rename-to-explant --strict`
- [x] 2.2 [docs] Atualizar caminhos `Explant/` → `explant-web/` nos textos das changes em andamento `fix-client-error-handling` e `harden-simulation-api-validation`, sem alterar escopo; verificar com `openspec validate --strict` em ambas

## 3. Sistema de agentes

- [x] 3.1 [docs] Atualizar `.claude/agents/frontend.md`, as `kb-*` que citam `Explant/` ou "Extraplant" e o CLAUDE.md; remover `extraplant` do padrão `FORBIDDEN_IN_LENS` em `.claude/scripts/check-agent-system.sh` (o padrão `explant` continua); verificar com o script saindo com código 0
- [x] 3.2 [testes] Verificar que `grep -rIi extraplant --exclude-dir=.git --exclude-dir=archive .` não retorna nada e que `grep -rIn "Explant/" --exclude-dir=.git --exclude-dir=archive .` só mostra ocorrências intencionais (nenhuma)

## 4. Repositório GitHub

- [x] 4.1 [docs] Após o commit da change, `gh repo rename Explant -R DiogoBenicio/Extraplant` e `git remote set-url origin https://github.com/DiogoBenicio/Explant.git`; verificar com `git remote get-url origin` e `git fetch origin` sem erro

## 5. Atualizar micro skills

- [x] 5.1 [docs] knowledge-curator no modo retro atualiza as kb-* e o mapa do CLAUDE.md afetados pela change e pelas lacunas registradas; verificar com .claude/scripts/check-agent-system.sh com código 0

## Lacunas de contexto

## Workflow follow-up

- Arquivar a change junto do commit do rename (git-ops).
- Fora da sessão do Claude Code: fechar o VS Code, `mv /extraplant /explant`, `cp -a ~/.claude/projects/-extraplant ~/.claude/projects/-explant`, reabrir em `/explant`, confirmar a memória carregada e só então remover `~/.claude/projects/-extraplant`.
