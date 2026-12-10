---
name: kb-api-contract
description: Onde o contrato HTTP da simulação vive no código, armadilhas e divergências. O contrato em si está na spec simulation-api.
---

# Contrato da API (código)

Fontes: `openspec/specs/simulation-api/spec.md` (**dona do contrato**: entrada, saída, status, CORS), `openspec/specs/crop-simulation/spec.md` (campos e unidades da saída), `proj-lambda/lambda_function.py:138-251`, `README.md` (API Overview)

## Onde fica
- Parse do corpo, padrões e validações: `lambda_handler` (l.152-199).
- Montagem da resposta 200: l.212-222 (`json.dumps(..., ensure_ascii=False)`).
- Mapeamento de exceções em status: l.224-251.
- Documentação pública: `README.md` → sempre atualizar junto (rule de tasks do `config.yaml`).
- Cliente que consome: `Explant/app.js` `callApiWithRetries` e `onSimulate` (ver `kb-frontend-js`).

## Armadilhas
- `alt_cm` é profundidade da **raiz**, não altura da planta (o rótulo do gráfico induz ao erro).
- Os erros não têm formato único: cada 400 tem chaves diferentes (`regioes_validas`, `formato` ou só `error`).
- `details = str(e)` em 500 e 502 vaza detalhe interno: **dono deste fato** (citado em `kb-security`).
- `int(regiao)` com texto vira `ValueError` → 400 com a mensagem crua do Python.
- `daily` e `agua` não são validados; `agua` personalizado chega como texto (ver `kb-aquacrop`).
- Renomear campo: regra no `context` do `openspec/config.yaml`.
- Change em andamento que mexe aqui: `harden-simulation-api-validation`.
