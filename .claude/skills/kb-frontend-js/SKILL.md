---
name: kb-frontend-js
description: Mapa do código em Explant/ (scripts globais sem build), chaves de localStorage, como rodar e armadilhas. Regras nas specs simulation-client e audio-feedback.
---

# Frontend (código)

Fontes: `openspec/specs/simulation-client/spec.md` e `audio-feedback/spec.md` (**donas** do comportamento), `openspec/config.yaml` (stack), `Explant/`

## Mapa
- `index.html` carrega Chart.js (CDN), `app.js`, `farm.js`, nessa ordem; tudo é global.
- `app.js`: `APP_CONFIG` (l.2), áudio (l.40-46), `ACHIEVEMENTS` (l.56), `regions` (l.78, ver `kb-region-catalog`), `callApiWithRetries` (l.160), `computeScore` (l.275, ver `kb-scoring`), `renderChart` (l.304), `validateInputs` (l.322), `onSimulate` (l.356), `init` (l.423).
- `farm.js`: ver `kb-farm-game`. `test-api.html`: testador manual da API.
- Chaves do `localStorage`: `ex_bestScore`, `ex_achievements`, `ex_audioEnabled`.

## Rodar
`cd Explant && python3 proxy.py` → `http://localhost:8001/index.html` (o proxy serve os arquivos e o `/api-proxy`; ver `kb-deploy`).

## Armadilhas
- `APP_CONFIG.apiBaseUrl` está fixo no proxy local: não há configuração para produção.
- O fallback de **dados falsos** quando a API falha é **dono deste fato** (citado em `kb-scoring` e `kb-testing`). Change em andamento: `fix-client-error-handling`.
- `debugLog` usa `innerHTML` com dados da resposta: risco descrito em `kb-security`.
- O rótulo "Altura da raiz" no gráfico: o dado é a profundidade da raiz.
- Mudar a ordem dos `<script>` quebra o `farm.js`.
