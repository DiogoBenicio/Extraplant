---
name: bmad-initiative-breakdown
description: Quebra uma iniciativa maior que uma change em sequência de changes OpenSpec com dependências, registrada em openspec/roadmap.md. Substitui epics/stories do BMAD.
---

# Quebra de iniciativa em changes

O equivalente do BMAD a epics → stories → sprint, só que no OpenSpec: **cada fatia é uma change**. Não crie epics, stories nem sprint em arquivos próprios.

## 1. Entender a iniciativa

- Objetivo e métrica de sucesso (alinhar com `kb-product`).
- Capabilities afetadas (`openspec list --specs`) e capabilities novas.
- Restrições duras e riscos maiores (use `bmad-elicitation` → pre-mortem se o risco for alto).

## 2. Fatiar

Regras para cada fatia (change):
- **Vertical:** entrega valor observável ou reduz um risco. Não é "camada de banco" nem "camada de UI" isolada.
- **Pequena:** cabe em um `tasks.md` de até ~15 tarefas.
- **Independente o bastante** para ser arquivada sozinha. Dependências explícitas.
- Nome em kebab-case pelo resultado (`add-x`, `harden-y`), não pela atividade.
- Comece pela fatia que valida a maior incerteza (spike vira change pequena com resultado registrado).

## 3. Ordenar

- Grafo de dependências: quem bloqueia quem.
- Prioridade MoSCoW por fatia.
- Marque fatias que podem correr em paralelo.

## 4. Registrar em `openspec/roadmap.md`

Um único arquivo para todas as iniciativas, com uma seção por iniciativa:

```
## <iniciativa> — objetivo · métrica
| # | change | resultado esperado | depende de | MoSCoW | status |
```

`status` ∈ `planejada`, `proposta`, `em andamento`, `arquivada`. Atualize ao propor e ao arquivar cada change.

## Saída

A tabela da iniciativa · a primeira change a propor (próximo passo: `openspec-propose <nome>`) · riscos que atravessam várias fatias.
