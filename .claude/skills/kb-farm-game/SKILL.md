---
name: kb-farm-game
description: Onde o minijogo Fazendinha vive no código (farm.js), dependências de app.js e armadilhas. Regras na spec farm-game.
---

# Minijogo "Fazendinha" (código)

Fontes: `openspec/specs/farm-game/spec.md` (**dona**: grade, ferramentas, passagem do tempo, calibração, visual), `explant-web/farm.js`

## Onde fica
- Estado global `farm` (`farm.js:11`); estados de canteiro em `FarmTileState` (`farm.js:4`).
- Grade e cliques: `farmInitGrid`, `farmOnTileClick` (`farm.js:19`, `:62`); desenho em `farmRender`/`farmSpriteByTile`.
- Relógio: `setInterval(farmNextDay, 4000)` no boot (`farm.js`).
- Calibração pela simulação: `farmApplySimulation({solo, crescimento, crop})` (`farm.js`), chamada no fim de `onSimulate`; **devolve** o texto do resumo da temporada e não escreve no status (`onSimulate` o compõe na mensagem final).

## Armadilhas
- Depende dos globais de `app.js` (`playBeep`, `playChord`, `playError`, `computeScore`, `uiStatus`): `farm.js` tem que carregar depois.
- O jogo **não é persistido**: recarregar zera.
- O boot só roda se existir `#farmGrid`. O intervalo nunca é cancelado.
- `farm.currentAction` não existe no objeto inicial (o padrão `plant` vem do `||`).
- A acessibilidade se resume a `title` e `aria-label` com o nome do estado em inglês.
