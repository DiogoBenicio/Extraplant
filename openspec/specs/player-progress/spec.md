# player-progress Specification

## Purpose

Mantém o progresso do jogador entre sessões no próprio navegador: melhor score, conquistas desbloqueadas e preferência de som, com opção de reinício.

## Requirements

### Requirement: Persistência local
O progresso SHALL ser salvo em localStorage nas chaves `ex_bestScore` (número), `ex_achievements` (lista JSON de ids) e `ex_audioEnabled` (booleano JSON, padrão true), sem envio a servidor.

#### Scenario: Recarregar a página
- **WHEN** o jogador recarrega a página após conquistar score 85
- **THEN** "Melhor pontuação" mostra 85 e as conquistas permanecem desbloqueadas

### Requirement: Melhor score
Após cada simulação, o melhor score SHALL ser atualizado quando o novo score for maior; sem histórico, exibe-se "—".

#### Scenario: Novo recorde
- **WHEN** o melhor score é 70 e uma simulação resulta em 82
- **THEN** o melhor score passa a 82 e um som de recorde é tocado

### Requirement: Conquistas
O sistema SHALL oferecer as conquistas: first_run "Primeira Colheita" (qualquer simulação), score_75 "Gestor 75+" (score ≥ 75), score_90 "Guardião 90+" (score ≥ 90), efic_2 "Eficiência 2.0+" (efic ≥ 2.0) e stress_50 "Stress ≤ 50" (stress ≤ 50 mm). Uma vez desbloqueada, a conquista é permanente.

#### Scenario: Primeira simulação
- **WHEN** o jogador conclui a primeira simulação
- **THEN** "Primeira Colheita" é marcada como "(Desbloqueada)" com borda verde e um acorde é tocado

#### Scenario: Stress ausente
- **WHEN** a resposta não contém `stress`
- **THEN** a conquista stress_50 não é desbloqueada

### Requirement: Reiniciar progresso
O botão "Reiniciar progresso" SHALL pedir confirmação e, se confirmado, apagar melhor score e conquistas, mantendo a preferência de som.

#### Scenario: Cancelar reinício
- **WHEN** o jogador cancela a confirmação
- **THEN** nenhum dado é apagado
