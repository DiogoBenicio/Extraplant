# Proposal

## Why

O fluxo de erros entre frontend, proxy e Lambda engana o jogador: o proxy
transforma qualquer 4xx da Lambda em 500, o que faz o cliente repetir 3 vezes
uma requisição que nunca vai funcionar; o timeout do proxy (30 s) é menor que
o da Lambda (300 s), cortando simulações diárias longas; e, quando a API falha,
o cliente mostra dados de demonstração como se fossem reais, concede
conquistas e recordes e, no fim, sobrescreve o aviso com "Temporada: ...".
Além disso, as dicas de melhoria nunca chegam a aparecer.

## What Changes

- Proxy passa a repassar status e corpo originais da Lambda (inclusive 4xx/5xx).
- Timeout do proxy passa a 300 s, alinhado à Lambda.
- Dados de demonstração ficam marcados de forma persistente na interface e
  **não** atualizam melhor score nem conquistas.
- Mensagem final de status combina dicas e resumo da temporada em vez de um
  substituir o outro.
- A página de teste deixa de enviar o cabeçalho de requisição
  `Access-Control-Allow-Origin`, que dispara preflight rejeitado pela Function URL.
- Contrato público da API: **inalterado**.

Fora de escopo: esconder o painel de depuração, configuração de endpoint por
ambiente, i18n.

## Capabilities

### New Capabilities

_(nenhuma)_

### Modified Capabilities

- `cors-proxy`: preservação de status/corpo e novo timeout.
- `simulation-client`: tratamento de dados de demonstração e mensagem final de status.

## Impact

- Código: `explant-web/proxy.py`, `explant-web/app.js`, `explant-web/farm.js`, `explant-web/test-api.html`.
- Nenhuma mudança no backend nem em `localStorage` (chaves inalteradas).
