---
name: bmad-tea-test-review
description: Revisa a qualidade de testes escritos contra critérios fixos HIGH/MEDIUM/LOW (determinismo, isolamento, asserções, manutenibilidade) e deriva a recomendação.
---

# Revisão de testes

## 1. Escopo

Um arquivo, um diretório, os testes de uma change ou os alterados no diff. Leia também alguns testes **fora** do escopo, na mesma área, para conhecer as convenções da casa.

## 2. Critérios (a severidade é fixa; só decida se o critério dispara)

**HIGH — sempre se aplicam**
- H1 Espera fixa (sleep/timer) usada para ordenar passos.
- H2 Relógio real em dado sensível a tempo, sem controle do tempo.
- H3 Asserção condicional: um caminho sem asserção, ou valor esperado tirado da própria saída do sistema.
- H4 Estado compartilhado mutável sem reset; a ordem dos testes muda o resultado.
- H5 Arquivo com mais de 1000 linhas.
- H6 Asserção só de forma: nenhuma asserção verifica o valor produzido.
- H7 Segredo literal (credencial, token, chave real).

**MEDIUM — quando o arquivo exercita o que o critério protege**
- M1 Payload literal repetido 3+ vezes, ou existe factory e o teste não usa.
- M2 Teste com 3+ assuntos não relacionados.
- M3 Arquivo com 3+ testes sem agrupamento.
- M4 Promise/async não aguardada.
- M5 Aninhamento maior que 3 níveis.
- M6 Rede real sem mock no limite do adaptador.
- M7 Aleatoriedade sem semente ou controle.

**LOW — convenções (só se a convenção existe em ≥ 50% dos testes da área)**
- L1 Seletor frágil (classe CSS, XPath, texto de layout) onde cabe papel, label ou test-id.
- L2 Valor mágico com significado de domínio sem nome nem comentário.
- L3 Estilos de asserção misturados contra o estilo da casa.

Defeito que não casa com nenhum critério vira **Observação**, sem severidade.

## 3. Recomendação (derivada, não escolhida)

Qualquer HIGH → **Request changes** · só MEDIUM → **Approve with comments** · só LOW ou observações → **Approve**.

## Saída

Recomendação · tabela critério → arquivo:linha → trecho → correção · contagem por severidade · pontos fortes · arquivos não avaliáveis. Ofereça aplicar as correções.
