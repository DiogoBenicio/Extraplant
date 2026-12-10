---
name: bmad-knowledge-curation
description: Cria e atualiza as micro skills kb-* e o mapa de contexto: modo bootstrap (a partir do código) e modo retro (fim de toda change).
---

# Curadoria de conhecimento

Mantém as micro skills de conhecimento (`kb-*`) curtas, verdadeiras e sem sobreposição. É o "document-project" e a "retrospectiva" do BMAD, voltados para o contexto dos agentes.

## Formato de uma `kb-*`

```
---
name: kb-<assunto>
description: <assunto> — <quando carregar>. (≤ 25 palavras, única)
---

# <Assunto>

Fontes: <arquivos de onde os fatos vêm>

## <seções curtas: Onde fica · Como funciona · Invariantes · Armadilhas/bordas · Riscos>
- fato curto (`arquivo:linha` quando ajuda a conferir)
```

Regras:
- **Um assunto por skill.** Corpo dentro do limite de linhas do script de verificação (citado no guia do projeto). Passou → divida o assunto e atualize o mapa.
- **Só fatos do sistema**, nunca método (método é lente `bmad-*`). Nada que já esteja em outra `kb-*`: referencie a `kb-<dona>` entre crases.
- Separe o **observado** (com fonte) do **suposto** (prefixo `Hipótese:`). Não invente comportamento.
- Divergência entre código e spec/README é um fato: registre como `Divergência:`.
- Inclua as **classes de borda e os riscos** da área: as lentes de revisão e de teste os buscam aqui.

## Modo `bootstrap`

1. Receba o assunto e as fontes (arquivos, specs, README).
2. Leia só essas fontes. Extraia o que um agente precisa para trabalhar na área sem explorar o repositório.
3. Escreva a `kb-*` no formato acima e confira 3 fatos contra o código.

## Modo `retro` (obrigatório como última tarefa de toda change)

1. Entradas: `git diff` da change, a seção `## Lacunas de contexto` do `tasks.md` e as capabilities da change.
2. Para cada `kb-*` mapeada para essas capabilities: algum fato mudou, surgiu ou morreu? Atualize.
3. Para cada lacuna: o fato faltante entra na `kb-*` dona do assunto. Se não há dona, crie uma `kb-*` nova, ponha no catálogo e no mapa do `CLAUDE.md`. Se a lacuna era de linha errada no mapa, corrija o mapa.
4. Capability nova → linha no mapa. Capability removida → tire do mapa.
5. Rode o script de verificação do sistema de agentes até o código de saída ser 0.

## Saída

Lista `kb-* — o que mudou (+ fato, ~ fato, − fato)` · alterações no mapa · resultado do script. Sem mudança: "sem alteração de conhecimento" e o motivo.
