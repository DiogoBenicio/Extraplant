# Proposal

## Why

O catálogo de 21 regiões está duplicado à mão em `lambda_function.py` e
`app.js`, e o README já divergiu (anuncia "22 regions" e usa nomes em inglês
diferentes dos retornados pela API). Qualquer nova região exige editar três
lugares, sem nada que detecte esquecimentos.

## What Changes

- Criar um arquivo de dados único (`proj-lambda/regions.json`) como fonte de
  verdade do catálogo (id, nome, lat, lon, solo, continente).
- O backend passa a carregar o catálogo desse arquivo.
- O frontend passa a usar `Explant/regions.js`, gerado a partir do JSON por um
  script, com verificação que falha se a cópia estiver desatualizada.
- Corrigir o README: 21 regiões e nomes iguais aos retornados pela API.
- Contrato público da API: **inalterado** (mesmos ids, nomes e mensagens).

Fora de escopo: endpoint para listar regiões, mapa interativo, novas regiões.

## Capabilities

### New Capabilities

_(nenhuma)_

### Modified Capabilities

- `region-catalog`: sincronização passa de disciplina manual para fonte única com verificação.

## Impact

- Código: `proj-lambda/lambda_function.py`, `proj-lambda/Dockerfile` (copiar o JSON),
  novo `proj-lambda/regions.json`, novo `Explant/regions.js`, `Explant/app.js`,
  `Explant/index.html`, novo `scripts/sync_regions.py`.
- Documentação: `README.md`.
