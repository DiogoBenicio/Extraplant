# farm-game Specification

## Purpose

Minijogo "Fazendinha" em que o jogador planta, rega e colhe em uma grade de canteiros, com ritmo de crescimento calibrado pelo resultado da última simulação científica.

## Requirements

### Requirement: Grade de canteiros
A fazenda SHALL ter 25 canteiros em grade 5×5, todos inicialmente vazios, com dia 1, nível de água 50 e 0 moedas. Cada canteiro está em um dos estados: vazio, plantado, crescendo ou pronto.

#### Scenario: Início
- **WHEN** a página é carregada
- **THEN** a barra mostra "Dia: 1 • Água: 50 • Moedas: 0" e os 25 canteiros estão vazios

### Requirement: Ferramentas
O jogador SHALL escolher entre Plantar (padrão), Regar e Colher; o clique em um canteiro aplica a ferramenta ativa.

#### Scenario: Plantar em canteiro vazio
- **WHEN** a ferramenta é Plantar e o jogador clica em um canteiro vazio
- **THEN** o canteiro passa a plantado com crescimento 0

#### Scenario: Plantar em canteiro ocupado
- **WHEN** a ferramenta é Plantar e o canteiro não está vazio
- **THEN** nada muda e o som de erro é tocado

#### Scenario: Regar
- **WHEN** a ferramenta é Regar e o jogador clica em qualquer canteiro
- **THEN** o nível de água global aumenta 15, limitado a 100

#### Scenario: Colher
- **WHEN** a ferramenta é Colher e o canteiro está pronto
- **THEN** o jogador ganha max(1, round(5 × multiplicador de rendimento)) moedas e o canteiro volta a vazio

### Requirement: Passagem do tempo
A cada 4 segundos SHALL passar um dia: a água diminui pela drenagem diária (mínimo 0) e cada canteiro plantado ou crescendo avança taxa diária × fator hídrico (1.0 se água ≥ 50, 0.7 se ≥ 25, senão 0.4), ficando pronto ao atingir 100%.

#### Scenario: Seca
- **WHEN** a água está em 20 e a taxa é 6%/dia
- **THEN** cada canteiro em crescimento avança 2.4% no dia

### Requirement: Calibração pela simulação
Após cada simulação, a temporada SHALL ser recalibrada: taxa base 12/9/7/5 %/dia para score ≥90/≥75/≥60/abaixo, × 1.1 se a série tiver ≥120 pontos, 1.0 se ≥60, 0.9 abaixo (arredondada); drenagem 3/5/7 para stress ≤50/≤150/acima; rendimento ×1.8/1.4/1.1/0.8 pelas mesmas faixas de score.

#### Scenario: Valores padrão sem simulação
- **WHEN** nenhuma simulação foi feita
- **THEN** a temporada usa crescimento 6%/dia, drenagem 4/dia e rendimento ×1.0

#### Scenario: Simulação excelente
- **WHEN** a simulação tem score 95, stress 30 e 52 pontos semanais
- **THEN** a temporada passa a crescimento 11%/dia, drenagem 3/dia e rendimento ×1.8

### Requirement: Representação visual dos canteiros
Cada canteiro SHALL exibir um sprite conforme o estado (planta crescendo proporcional ao progresso), uma dica com estado e percentual e o selo "Pronto" quando pronto para colheita.

#### Scenario: Canteiro pronto
- **WHEN** um canteiro atinge 100% de crescimento
- **THEN** ele mostra o sprite maduro e o selo "Pronto"
