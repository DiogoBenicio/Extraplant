---
name: bmad-elicitation
description: Catálogo de técnicas nomeadas de ideação e elicitação (SCAMPER, inversão, pre-mortem, red team, socrático, 5 porquês) para gerar opções ou aprofundar um artefato.
---

# Técnicas de ideação e elicitação

Catálogo de métodos para usar **dentro** de uma conversa de exploração (`openspec-explore`) ou sobre um artefato já rascunhado (proposal, spec, design, tasks). A postura de exploração e o fechamento da conversa são do `openspec-explore`: esta lente só fornece técnicas.

## Como usar

1. Identifique a necessidade: **gerar** opções (divergir) ou **aprofundar** algo existente (o ponto mais fraco ou mais vago).
2. Ofereça de 2 a 4 técnicas adequadas e aplique a escolhida, uma por rodada, de verdade. Não basta listar.
3. Mostre o que mudou: opções novas ou o artefato revisado. Repita só se houver ganho real.

## Gerar opções (divergir antes de convergir)

| Técnica | Quando | Como |
|---|---|---|
| **What if** | ideia travada | "E se não houvesse a restrição X?" e "E se o usuário fosse Y?" |
| **SCAMPER** | melhorar algo existente | Substituir, Combinar, Adaptar, Modificar, Propor outro uso, Eliminar, Reverter |
| **First principles** | solução herdada sem justificativa | reduza a verdades básicas e reconstrua a partir delas |
| **Inversão** | riscos escondidos | "Como garantiríamos o fracasso?" e então inverta cada resposta |
| **Analogia** | falta de repertório | como outro domínio resolve problema parecido? |
| **Seis chapéus** | discussão polarizada | fatos, emoções, riscos, benefícios, criatividade, processo — um por vez |

Ao convergir: agrupe as ideias, avalie impacto × esforço × risco e recomende uma, com uma reserva.

## Aprofundar um artefato

| Técnica | Serve para | Como |
|---|---|---|
| **Pre-mortem** | riscos de plano ou design | "Seis meses depois, deu errado. Por quê?" Cada causa vira mitigação ou cenário. |
| **Red team** | segurança e abuso | aja como atacante: entrada maliciosa, custo, negação de serviço, vazamento |
| **Socrático** | suposições ocultas | pergunte "como sabemos?" até achar a premissa não verificada |
| **5 porquês** | causa raiz | pergunte "por quê?" até chegar a uma causa acionável |
| **Mesa de stakeholders** | requisitos incompletos | simule usuário final, operação, negócio e manutenção; cada um diz o que falta |
| **Casos extremos de uso** | escopo frouxo | primeiro uso, uso intenso, uso errado, dado vazio, dado enorme |
| **Melhor alternativa rejeitada** | decisão fraca | defenda a alternativa descartada como se fosse a escolhida e compare |
| **Critério de aceite reverso** | cenário vago | "Que resultado observável provaria que isto NÃO funciona?" |
| **Restrição forçada** | solução inchada | "E se só pudéssemos entregar metade?" O que fica? |

## Regras

- Todo achado precisa de evidência no artefato ou na resposta do usuário. Não invente problema.
- O resultado volta para o artefato de origem ou para a conversa de exploração. Nada vira documento solto.
