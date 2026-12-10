# Design

## Context

`urllib.request.urlopen` lança `HTTPError` para status ≥ 400; o proxy captura
e responde 500 genérico. O cliente trata 5xx como recuperável e repete.
No cliente, `uiStatus` é chamado em sequência por fallback, dicas e calibração
da fazenda, e só a última chamada fica visível.

## Goals / Non-Goals

**Goals:**
- O status HTTP visto pelo navegador é o mesmo emitido pela Lambda.
- O jogador sempre sabe se está vendo dados reais ou de demonstração.

**Non-Goals:**
- Reescrever o cliente com framework ou módulos ES.

## Decisions

1. **Repassar `HTTPError` como resposta.** `HTTPError` é um objeto de resposta:
   ler `e.code` e `e.read()` e devolvê-los com cabeçalhos CORS. 500 fica
   reservado para falhas do próprio proxy; falha de conexão com a Lambda vira 502.
2. **Flag `isDemo` no resultado.** O fallback marca o resultado; renderização
   continua, mas progresso e conquistas são ignorados e um selo "Dados de
   demonstração" fica visível junto às métricas.
3. **Status composto.** A calibração da fazenda devolve o texto da temporada
   em vez de escrever no status; o fluxo principal monta uma única mensagem:
   `[aviso de demonstração] | Dicas: ... | Temporada: ...`.

## Risks / Trade-offs

- [Mensagem de status mais longa] → partes separadas por " | ", omitidas quando vazias.

## Migration Plan

Mudança apenas local/estática; basta recarregar a página e reiniciar o proxy.

## Open Questions

_(nenhuma)_
