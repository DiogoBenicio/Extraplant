---
name: bmad-ux-design
description: Desenho de fluxos e telas (objetivo, passos, estados vazio/carregando/erro/sucesso, hierarquia, microcopy, acessibilidade) e cenários de UI nas specs.
---

# Design de UX

Toda decisão de interface serve a uma necessidade real do público (veja `kb-product`). Comece simples e evolua com feedback. As restrições técnicas do frontend estão na `kb-*` da área.

## Fluxo

Objetivo do usuário → passos → decisões → saídas. Para cada passo:
- O que o usuário vê, faz e espera que aconteça?
- O que acontece se ele errar, desistir, recarregar a página ou voltar?
- Qual é o caminho mais curto para o objetivo?

Represente em lista numerada ou em diagrama Mermaid (`flowchart`).

## Tela

- **Hierarquia:** a informação mais importante primeiro. Uma ação primária por tela ou seção.
- **Estados obrigatórios:** vazio (primeiro uso), carregando (com duração esperada se > 2 s), erro (o que houve + o que fazer), sucesso, e parcial ou degradado quando houver fallback.
- **Microcopy** no idioma do produto, voz ativa, sem jargão técnico nem códigos de erro crus. Erro diz a causa provável e a próxima ação.
- **Feedback:** toda ação tem resposta visível em até 100 ms (mesmo que seja um "processando").
- **Acessibilidade:** navegação por teclado e foco visível; label em todo controle; contraste ≥ 4.5:1; não depender só de cor ou som; `aria-live` para status assíncrono.
- **Responsivo:** funciona em tela estreita (≥ 360 px).

## Revisão de tela existente

Leia o código da tela e liste `arquivo:linha — atrito ou estado ausente — sugestão`. Priorize o que bloqueia o objetivo do usuário.

## Levar para a change

Cada requisito de interface vira um requisito com cenários na spec da change:

```
#### Scenario: <estado> em <tela>
- **WHEN** <ação ou condição>
- **THEN** <o que o usuário vê/ouve, com o texto exato quando importa>
```

Cubra no mínimo: sucesso, erro e carregando. Vazio e acessibilidade entram quando aplicáveis. Alternativas de layout antes de decidir: técnicas de `bmad-elicitation`.

## Saída

Fluxo · estados por tela · microcopy proposta · cenários prontos para a spec · dúvidas para o usuário.
