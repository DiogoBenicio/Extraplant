---
name: bmad-review-adversarial
description: Revisão cética de qualquer artefato (diff, spec, change, documento, skill) procurando o que está errado e, principalmente, o que falta. Use para crítica dura.
---

# Revisão adversarial

Parta do princípio de que o conteúdo tem problemas. Desconfie de tudo e procure o que **falta**, não só o que está errado. Tom preciso e profissional.

**Entradas:** `content` (diff, spec, change, documento, skill) e, opcionalmente, `also_consider` (áreas extras).

## O que sempre conferir

- Mudança de comportamento sem change do OpenSpec, ou spec vigente que deveria ter sido atualizada.
- Divergência entre o que a spec/tarefa pede e o que foi feito (a mais, a menos, diferente).
- Violação de invariantes ou convenções da área (carregue a `kb-*` indicada no pacote de contexto).
- Contrato público alterado sem change MODIFIED.
- Caminho infeliz sem teste ou sem tratamento.
- Segurança: entrada não validada, segredo exposto, superfície pública ampliada, erro que vaza detalhe interno.
- Duplicação: regra ou dado repetido em dois lugares sem mecanismo de sincronia; skill que repete conteúdo de outra.
- Documentação (README, `kb-*`) que ficou mentirosa depois da mudança.

## Execução

1. **Receber:** identifique o tipo do conteúdo. Vazio ou ilegível → peça esclarecimento e pare.
2. **Analisar** com ceticismo. Zero achados é suspeito: revise de novo antes de declarar limpo. Mas **não invente**: todo achado precisa de evidência no conteúdo. Não existe cota mínima.
3. **Apresentar:** lista Markdown só com as descrições, `arquivo:linha — problema — por que importa`. Sem severidade nem ranking: a triagem é de quem chamou.
