# climate-data Specification

## Purpose

Obtém séries climáticas diárias históricas da NASA POWER para as coordenadas de uma região e as converte no formato de clima exigido pelo modelo AquaCrop, incluindo a evapotranspiração de referência.

## Requirements

### Requirement: Consulta diária à NASA POWER
O sistema SHALL consultar o endpoint diário por ponto da NASA POWER (comunidade AG, formato JSON) com a latitude e longitude da região e o intervalo `dt_i`..`dt_f` (datas no formato AAAAMMDD), solicitando T2M_MAX, T2M_MIN, PRECTOTCORR e ALLSKY_SFC_SW_DWN.

#### Scenario: Requisição bem-sucedida
- **WHEN** uma simulação da região 1 entre 2024-10-15 e 2025-03-15 é solicitada
- **THEN** o sistema obtém um registro diário por data do intervalo com temperatura máxima e mínima (°C), precipitação corrigida (mm/dia) e radiação solar de superfície (MJ/m²/dia)

### Requirement: Tempo limite da consulta climática
A consulta à NASA POWER MUST expirar após 30 segundos sem resposta, e qualquer falha de rede, timeout ou status HTTP de erro MUST ser tratada como falha de dependência externa.

#### Scenario: NASA indisponível
- **WHEN** a NASA POWER não responde em 30 segundos
- **THEN** a simulação é interrompida e a API responde 502 com `error` "Erro ao buscar dados da NASA API" e `details` com a causa

### Requirement: Cálculo da evapotranspiração de referência
O sistema SHALL calcular a ET0 diária (mm/dia) pela variante de Hargreaves `0.0023 × (Tmédia + 17.8) × √(Tmax − Tmin) × (Rs × 0.408)`, onde Tmédia = (Tmax + Tmin)/2 e Rs é a radiação de superfície da NASA POWER.

#### Scenario: Dia de exemplo
- **WHEN** um dia tem Tmax 30 °C, Tmin 20 °C e Rs 20 MJ/m²/dia
- **THEN** a ET0 calculada é aproximadamente 0.0023 × 42.8 × 3.162 × 8.16 ≈ 2.54 mm/dia

### Requirement: Formato de clima para o modelo
O sistema SHALL entregar ao modelo uma tabela diária com as colunas MinTemp, MaxTemp, Precipitation, ReferenceET e Date, sem cache: cada simulação faz uma nova consulta à NASA POWER.

#### Scenario: Simulações repetidas
- **WHEN** a mesma simulação é solicitada duas vezes
- **THEN** a NASA POWER é consultada nas duas vezes
