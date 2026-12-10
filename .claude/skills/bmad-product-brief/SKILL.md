---
name: bmad-product-brief
description: Visão de produto (problema, público, proposta de valor, métricas, não-objetivos) mantida na kb-product. Use ao definir ou rever a direção do produto.
---

# Product brief

Mantém a visão de produto curta e durável. A saída **é** a micro skill `kb-product`: não há documento de brief separado.

## 1. Entrevista (uma pergunta por vez; pule o que já está em `kb-product`)

1. Que problema existe hoje e para quem? Qual a evidência?
2. Quem é o público principal? E o secundário? O que cada um quer conseguir fazer?
3. Qual é a proposta de valor em uma frase ("Para X que precisa de Y, o produto faz Z, diferente de W")?
4. Como medimos sucesso? Escolha de 2 a 4 métricas observáveis, com meta e prazo.
5. O que o produto **não** é ou não fará agora (não-objetivos)?
6. Quais restrições valem para todo o produto (custo, plataforma, licença, dados, público)?
7. Quais são as grandes apostas ou hipóteses ainda não validadas?

## 2. Consolidar

- Escreva em frases curtas, sem marketing.
- Separe o **observado** (com fonte) do **suposto** (marcado como hipótese).
- Métrica sem forma de medir é marcada como `UNKNOWN`, com a ação para medir.

## 3. Gravar em `kb-product`

Siga o formato e o limite de `kb-*` definidos em `bmad-knowledge-curation`. Seções: Problema · Público · Proposta de valor · Métricas · Não-objetivos · Restrições · Hipóteses.

Se a visão mudou de forma que afeta changes em andamento ou o roadmap, aponte quais e sugira `openspec-update-change` ou `bmad-initiative-breakdown`.

## Saída

Diff resumido da `kb-product` · hipóteses que precisam de validação · impactos em changes ou no roadmap.
