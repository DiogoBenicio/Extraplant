# crop-simulation Specification

## Purpose

Executa o modelo de cultura AquaCrop para uma região, cultura, período e umidade inicial do solo, e resume o resultado em uma série de crescimento e em indicadores de balanço hídrico e produtividade.

## Requirements

### Requirement: Configuração do modelo
O sistema SHALL executar o AquaCrop com início em `dt_i`, fim em `dt_f`, clima da região, solo da região, cultura `crop` com data de plantio igual ao mês/dia de `dt_i`, e umidade inicial `agua`, rodando até o término da temporada.

#### Scenario: Plantio na data inicial
- **WHEN** a simulação começa em 2024-10-15
- **THEN** a cultura é plantada em 15/10 e o modelo roda até a colheita ou até `dt_f`

### Requirement: Valores de umidade inicial
O parâmetro `agua` SHALL aceitar "FC" (capacidade de campo), "WP" (ponto de murcha) e "SAT" (saturação), com "FC" como padrão. Outros valores não são suportados e resultam em erro.

#### Scenario: Umidade padrão
- **WHEN** `agua` não é informado
- **THEN** o solo começa na capacidade de campo (FC)

### Requirement: Culturas suportadas
O parâmetro `crop` SHALL aceitar nomes de cultura reconhecidos pelo AquaCrop-OSPy 3.0.11; a interface oferece Maize, Wheat, Rice, Cotton, Potato, Tomato e Soybean, com "Maize" como padrão.

#### Scenario: Cultura padrão
- **WHEN** `crop` não é informado
- **THEN** a simulação usa Maize

### Requirement: Série de crescimento diária
Com `daily` verdadeiro (padrão), o sistema SHALL retornar um item por dia, do primeiro dia até o último dia com biomassa maior que zero, cada um com `alt_cm` (profundidade da raiz em cm, 1 casa decimal) e `bio_ton` (biomassa em ton/ha, 2 casas decimais).

#### Scenario: Corte após a colheita
- **WHEN** a biomassa vai a zero após a colheita
- **THEN** os dias seguintes não aparecem em `crescimento`

### Requirement: Série de crescimento semanal
Com `daily` falso, o sistema SHALL agrupar os dias em semanas de 7 dias a partir do início e retornar, por semana, o último valor de `alt_cm` e `bio_ton`, até a semana que contém o último dia com biomassa maior que zero.

#### Scenario: Temporada de 150 dias
- **WHEN** a última biomassa positiva ocorre no dia de índice 149
- **THEN** `crescimento` contém 22 itens semanais

### Requirement: Indicadores de solo e produtividade
O sistema SHALL retornar em `solo`: `regiao` (nome), `infilt`, `escoa`, `percol` (infiltração, escoamento e percolação profunda acumulados, mm, 1 casa), `stress` (transpiração potencial − real, mm, 1 casa), `prod` (produtividade seca, ton/ha, 2 casas) e `efic` (prod ÷ transpiração real × 100, kg/m³, 2 casas).

#### Scenario: Sem transpiração
- **WHEN** a transpiração real acumulada é zero
- **THEN** `efic` é 0

#### Scenario: Resultado típico
- **WHEN** a simulação termina normalmente
- **THEN** todos os campos de `solo` estão presentes e numéricos, exceto `regiao`, que é texto
