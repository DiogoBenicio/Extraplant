---
name: bmad-readiness-check
description: Gate antes do apply: cobertura cruzada cenário → tarefa, decisão → tarefa, risco → dono, capability → mapa. Devolve READY, CONCERNS ou NOT READY.
---

# Readiness check

Executado depois de `openspec-propose` (ou `openspec-update-change`) e **antes** de `openspec-apply-change`. Não reescreve artefatos.

A estrutura de cada artefato já é cobrada pelo OpenSpec: rode antes `openspec validate <nome> --strict` (falhou → NOT READY). As regras de qualidade estão nas instruções do schema e nas `rules` do `openspec/config.yaml`. Esta lente só confere o que nenhum dos dois verifica: a **cobertura cruzada** entre os artefatos.

## Checagens

- [ ] **Proposal → specs:** toda capability listada tem spec delta (ou `skip_specs` justificado); nada nas specs está fora do escopo da proposal.
- [ ] **Cenário → tarefa:** todo `#### Scenario:` é coberto por pelo menos uma tarefa de implementação ou de verificação.
- [ ] **Tarefa → origem:** toda tarefa remete a um requisito, a uma decisão do design ou a uma rule do projeto (nada "a mais").
- [ ] **Decisão → tarefa:** toda decisão do design com efeito em código aparece em alguma tarefa.
- [ ] **Risco → dono:** todo risco do design tem mitigação em tarefa ou dono explícito.
- [ ] **Capability → mapa:** toda capability da change tem linha no mapa de contexto do `CLAUDE.md`. Capability nova precisa da linha antes do apply.

## Decisão

- **READY** — nenhuma falha.
- **CONCERNS** — só falhas que não mudam o que será construído. Pode seguir, com a correção anotada.
- **NOT READY** — validate falhou, cenário sem tarefa, escopo divergente ou risco alto sem dono. Corrija com `openspec-update-change` antes do apply.

## Saída

Decisão · lista `artefato — falha — correção sugerida`.
