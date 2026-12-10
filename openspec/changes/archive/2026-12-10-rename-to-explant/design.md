# Design

## Context

Ver proposal.md — Why. O rename cruza o repositório inteiro (frontend, script de sincronia, specs, skills, agentes) e três coisas fora dele: a pasta raiz local, o repositório GitHub e o diretório de memória do Claude Code, que é indexado pelo caminho absoluto (`~/.claude/projects/-extraplant/`). A sessão do Claude Code e o workspace do VS Code rodam dentro de `/extraplant`.

## Goals / Non-Goals

**Goals:**
- Rename atômico no repositório (um commit), verificável por `grep`.
- Passos externos em ordem segura e reversível.

**Non-Goals:**
- Reescrever histórico do git ou o arquivo de changes arquivadas (são registro histórico).

## Decisions

1. **`git mv Explant explant-web`** em vez de copiar e apagar: preserva o histórico por arquivo (`git log --follow`). O `regions.js` gerado é regenerado pelo `sync_regions.py` já apontando para o novo destino e verificado com `--check`.
2. **Substituição textual dirigida, não `sed` global cego**: `Extraplant` → `Explant` e `Explant/` (caminho) → `explant-web/` só nos arquivos listados no proposal, excluindo `openspec/changes/archive/` e `.git/`. Alternativa descartada: `sed` em todo o repo, que atingiria o arquivo histórico e o padrão `explant` do script de verificação (que precisa continuar barrando fatos do projeto nas lentes BMAD; ele já casa com `explant-web`, e a entrada `extraplant` é removida).
3. **Ordem dos passos externos**: (a) commit do rename no repo; (b) renomear o repositório no GitHub com `gh repo rename` e atualizar `origin`; (c) por último, renomear a pasta raiz e migrar a memória, fora da sessão. O GitHub mantém redirecionamento da URL antiga, então (b) não quebra clones existentes; (c) é feito por último porque quebra o diretório de trabalho da sessão atual.
4. **Migração da memória**: copiar `~/.claude/projects/-extraplant/` para `~/.claude/projects/-explant/` (cópia, não move) e só apagar a antiga depois de abrir uma sessão nova em `/explant` e ver a memória carregada. Rollback trivial.
5. **Changes em andamento** (`fix-client-error-handling`, `harden-simulation-api-validation`): atualizar só os caminhos citados nos textos, sem tocar no escopo delas.

## Risks / Trade-offs

- [O rename da pasta raiz quebra a sessão e o workspace abertos] → feito por último, com instruções ao usuário para fechar o VS Code, rodar `mv /extraplant /explant` e reabrir.
- [Links e bookmarks para `DiogoBenicio/Extraplant`] → o GitHub redireciona; o `upstream` de outra conta continua com o nome antigo e funciona.
- [Ferramenta externa referenciando `Explant/`] (atalhos, scripts locais do usuário) → o README documenta o novo caminho; não há CI no repositório.
- [Nome do repo upstream divergente do fork] → aceito; renomear o upstream é decisão da dona da conta.

## Migration Plan

1. Rename no repo + verificação (`grep`, `sync_regions.py --check`, proxy servindo `explant-web/`, check-agent-system.sh) → commit.
2. `gh repo rename Explant -R DiogoBenicio/Extraplant` → `git remote set-url origin https://github.com/DiogoBenicio/Explant.git` → `git fetch origin`.
3. Fora da sessão: fechar VS Code, `mv /extraplant /explant`, `cp -a ~/.claude/projects/-extraplant ~/.claude/projects/-explant`, reabrir em `/explant`, conferir memória e só então remover a cópia antiga.

Rollback: (1) `git revert`; (2) `gh repo rename Extraplant`; (3) `mv` de volta.
