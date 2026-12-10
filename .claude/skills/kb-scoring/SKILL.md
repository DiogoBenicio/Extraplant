---
name: kb-scoring
description: Onde score, badges, conquistas e melhor score vivem no frontend, armadilhas e divergências. Regras nas specs sustainability-score e player-progress.
---

# Score e progresso (código)

Fontes: `openspec/specs/sustainability-score/spec.md` (**dona** da fórmula, faixas, badges, sprite e dicas), `openspec/specs/player-progress/spec.md` (**dona** de persistência, melhor score e conquistas), `explant-web/app.js`

## Onde fica (tudo no cliente; o backend só devolve métricas)
- `computeScore(solo, crop)` e faixas por cultura em `byCropTargetYield` (`app.js`; localize por nome).
- Badge e sprite: `computeScore` e `spriteSVG`. Dicas: fim de `onSimulate`.
- Conquistas: `ACHIEVEMENTS`, avaliação em `evaluateAchievements`.
- Persistência: `loadProgress`/`saveProgress`; chaves em `kb-frontend-js`.
- O minijogo também chama `computeScore` (ver `kb-farm-game`).

## Armadilhas e divergências
- Campo ausente: `stress` vale 0 no score (pStress 100), mas 9999 na avaliação das conquistas.
- Com dados de demonstração (`isDemo`) o melhor score e as conquistas não são atualizados (`kb-frontend-js`); o score exibido ainda é calculado.
- `localStorage` é editável pelo usuário: o progresso não é confiável (aceito; só local).
- Mudar a fórmula ou as faixas é mudança de comportamento: change com MODIFIED na spec.
