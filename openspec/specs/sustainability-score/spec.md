# sustainability-score Specification

## Purpose

Converte os indicadores da simulação em um Sustainability Score de 0 a 100, um título (badge), um sprite visual e dicas de melhoria, tornando o resultado agronômico compreensível e gamificado.

## Requirements

### Requirement: Componente de eficiência hídrica
A pontuação de eficiência SHALL ser 100 se efic ≥ 2.0; 80 + (efic − 1.5)/0.5 × 20 se 1.5 ≤ efic < 2.0; e max(20, efic/1.5 × 80) se efic < 1.5. Valores ausentes contam como 0.

#### Scenario: Eficiência intermediária
- **WHEN** efic = 1.75
- **THEN** a pontuação de eficiência é 90

### Requirement: Componente de estresse hídrico
A pontuação de estresse SHALL ser 100 se stress ≤ 50 mm; 100 − (stress − 50)/100 × 60 se 50 < stress ≤ 150; e 20 se stress > 150.

#### Scenario: Estresse moderado
- **WHEN** stress = 100 mm
- **THEN** a pontuação de estresse é 70

### Requirement: Componente de produtividade por cultura
A pontuação de produtividade SHALL ser 100 se prod estiver na faixa típica da cultura, senão max(30, 100 − 10 × distância até a faixa). Faixas (ton/ha): Maize 8–12, Wheat 4–6, Rice 6–9, Cotton 2.5–4.5, Potato 20–40, Tomato 50–90, Soybean 2.5–4.5.

#### Scenario: Produtividade abaixo da faixa
- **WHEN** a cultura é Maize e prod = 6
- **THEN** a pontuação de produtividade é 80

#### Scenario: Cultura sem faixa
- **WHEN** a cultura não tem faixa definida
- **THEN** a pontuação de produtividade é 100

### Requirement: Score ponderado
O score SHALL ser round(0.40 × eficiência + 0.35 × estresse + 0.25 × produtividade).

#### Scenario: Dados de demonstração com Maize
- **WHEN** efic 1.8, stress 45 e prod 8.5 com Maize
- **THEN** o score é round(0.40 × 92 + 0.35 × 100 + 0.25 × 100) = 97

### Requirement: Badges
O badge SHALL ser "Guardião da Água 🏅" para score ≥ 90, "Gestor Sustentável 🥈" para ≥ 75, "Agrônomo Consciente 🥉" para ≥ 60 e "Aprendiz" abaixo disso.

#### Scenario: Score 80
- **WHEN** o score é 80
- **THEN** o badge exibido é "Gestor Sustentável 🥈"

### Requirement: Sprite da planta
A interface SHALL exibir uma planta exuberante com sol para score ≥ 90, uma planta média para score ≥ 60 e uma planta murcha abaixo de 60; antes de qualquer simulação é exibida a planta murcha.

#### Scenario: Estado inicial
- **WHEN** a página é carregada
- **THEN** o sprite mostra a planta murcha

### Requirement: Dicas de melhoria
O sistema SHALL gerar dicas quando efic < 1.5 ("Baixa eficiência: tente outra região."), stress > 200 ("Stress muito alto: use água inicial maior (FC/SAT) ou resolução diária.") ou prod fora da faixa da cultura ("Prod fora da faixa típica: ajuste cultura/região.").

#### Scenario: Várias dicas
- **WHEN** efic = 1.0 e stress = 250
- **THEN** as duas dicas correspondentes são geradas, unidas por " | " e prefixadas por "Dicas: "
