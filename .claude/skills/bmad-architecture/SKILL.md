---
name: bmad-architecture
description: Princípios de arquitetura e critérios de trade-off para escolher entre alternativas técnicas. O formato do design.md é o do schema do OpenSpec.
---

# Princípios e trade-offs de arquitetura

As seções do `design.md` (Context, Goals/Non-Goals, Decisions com alternativas, Risks) são definidas pelas instruções do OpenSpec. Esta lente só diz **como pensar** cada decisão.

## Princípios

- Tecnologia consolidada e "sem graça" para estabilidade. Toda dependência nova precisa de justificativa.
- Regra de três antes de abstrair.
- A solução mais simples que atende os requisitos e NFRs da change.
- Respeite os invariantes do sistema (veja `kb-architecture`). Quebrar um invariante é decisão explícita, nunca efeito colateral.
- Reversibilidade importa: com incerteza alta, prefira decisões fáceis de desfazer.
- Registre só as decisões que alguém questionaria daqui a seis meses.

## Critérios para comparar alternativas

Para 2–3 opções reais, compare:
- **custo** de desenvolvimento e de operação;
- **risco** (técnico, de prazo, de segurança);
- **desempenho** e limites (tempo, memória, cota);
- **operação** e observabilidade (como saber que quebrou);
- **reversibilidade** (custo de voltar atrás);
- **aderência** ao padrão existente.

Recomende uma, dizendo qual critério decidiu.

## Crítica mais funda

- Pre-mortem e red team → `bmad-elicitation`.
- Caça a furos → `bmad-review-adversarial`.
- NFR com evidência → `bmad-tea-nfr`.

## Diagramas

Mermaid quando ajudar: `flowchart` para componentes e fluxo de dados, `sequenceDiagram` para interação com timeouts e erros. Um diagrama por pergunta, nada decorativo.
