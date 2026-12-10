---
name: kb-region-catalog
description: Onde o catálogo de regiões vive (duplicado no backend, no frontend e no README), armadilhas e divergências. Regras na spec region-catalog.
---

# Catálogo de regiões (código)

Fontes: `openspec/specs/region-catalog/spec.md` (**dona**: as 21 regiões, atributos, sincronia), `openspec/config.yaml` (regra de sincronia nas convenções), `proj-lambda/lambda_function.py:8-30`, `Explant/app.js:78-100`, `README.md`

## Onde fica
- Backend: `REGIOES = {id: {nome, lat, lon, solo}}` (lat/lon → NASA POWER; solo → `Soil` do AquaCrop).
- Frontend: `const regions = [{id, name, soil}]`, sem coordenadas; popula o `<select>`.
- README: lista para humanos.
- Padrão do formulário: região 60 (`populateRegions`). O preset usa a 20 (`setupPreset`).

## Armadilhas e divergências
- Divergência: o README diz "22 regions", mas o código tem 21.
- O README usa nomes em inglês ("Kano-Nigeria"); o código usa português com acento, e `solo.regiao` devolve o nome do código.
- Chaves de `REGIOES` são `int`: uma fonte nova (ex.: JSON) precisa converter, senão toda busca falha.
- Change em andamento: `unify-region-catalog` (fonte única + geração do frontend).
