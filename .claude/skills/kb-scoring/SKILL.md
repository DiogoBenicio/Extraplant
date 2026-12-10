---
name: kb-scoring
description: Onde score, badges, conquistas e melhor score vivem no frontend, armadilhas e divergências. Regras nas specs sustainability-score e player-progress.
---

# Score e progresso (código)

Fontes: `openspec/specs/sustainability-score/spec.md` (**dona** da fórmula, faixas, badges, sprite e dicas), `openspec/specs/player-progress/spec.md` (**dona** de persistência, melhor score e conquistas), `Explant/app.js`

## Onde fica (tudo no cliente; o backend só devolve métricas)
- `computeScore(solo, crop)`: `app.js:275`. Faixas por cultura em `byCropTargetYield`: `app.js:101`.
- Badge e sprite: `computeScore` e `spriteSVG` (`app.js:49`). Dicas: fim de `onSimulate` (`app.js:~397`).
- Conquistas: `ACHIEVEMENTS` (`app.js:56`), avaliação em `evaluateAchievements` (`app.js:346`).
- Persistência: `loadProgress`/`saveProgress` (`app.js:63-64`); chaves em `kb-frontend-js`.
- O minijogo também chama `computeScore` (ver `kb-farm-game`).

## Armadilhas e divergências
- Campo ausente: `stress` vale 0 no score (pStress 100), mas 9999 na avaliação das conquistas.
- O score e as conquistas também são calculados sobre o fallback de dados falsos (`kb-frontend-js`).
- `localStorage` é editável pelo usuário: o progresso não é confiável (aceito; só local).
- Mudar a fórmula ou as faixas é mudança de comportamento: change com MODIFIED na spec.
