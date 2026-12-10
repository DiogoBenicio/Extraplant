---
name: kb-region-catalog
description: Onde o catálogo de regiões vive (regions.json como fonte única, regions.js gerado), fluxo de sincronia e armadilhas. Regras na spec region-catalog.
---

# Catálogo de regiões (código)

Fontes: `openspec/specs/region-catalog/spec.md` (**dona**: as 21 regiões, atributos, sincronia), `openspec/config.yaml` (regra de sincronia nas convenções), `proj-lambda/regions.json`, `scripts/sync_regions.py`, `explant-web/regions.js`, `README.md`

## Onde fica
- Fonte única: `proj-lambda/regions.json` (21 registros: id, nome, lat, lon, solo, `continente`); `continente` só serve ao README.
- Backend: `carregar_regioes()` lê o JSON (ao lado de `lambda_function.py`, via `__file__`) e converte ids em `int` para `REGIOES`; o Dockerfile copia o JSON.
- Frontend: `explant-web/regions.js` **gerado** (`const regions` com id/name/soil, sem coordenadas), carregado em `index.html` antes de `app.js`; não editar à mão.
- Fluxo: editar o JSON → `python3 scripts/sync_regions.py` → commitar os dois; `--check` sai com 1 se `regions.js` estiver desatualizado.
- README: tabela para humanos, alinhada a "21 regions" e aos nomes da API (manual).
- Padrão do formulário: região 60 (`populateRegions`); o preset usa a 20 (`setupPreset`).

## Armadilhas
- Chaves de `REGIOES` são `int`; JSON tem chave texto ou lista: a conversão está no loader.
- Sem CI para `--check` (open question): a sincronia depende de rodar o script.
- Esquecer o `COPY` do JSON no Dockerfile quebra a Lambda na importação.
