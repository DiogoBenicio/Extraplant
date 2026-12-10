# Spec Delta

## MODIFIED Requirements

### Requirement: Valores de umidade inicial
O parâmetro `agua` SHALL aceitar "FC" (capacidade de campo), "WP" (ponto de murcha), "SAT" (saturação) ou um percentual de 0 a 100 (número ou texto numérico) da água disponível no solo, com "FC" como padrão. Outros valores MUST ser rejeitados com 400.

#### Scenario: Umidade padrão
- **WHEN** `agua` não é informado
- **THEN** o solo começa na capacidade de campo (FC)

#### Scenario: Percentual personalizado
- **WHEN** `agua` é "50"
- **THEN** o solo começa com 50% da água disponível e a simulação conclui com 200

### Requirement: Culturas suportadas
O parâmetro `crop` SHALL aceitar exatamente Maize, Wheat, Rice, Cotton, Potato, Tomato e Soybean, com "Maize" como padrão; qualquer outro valor MUST ser rejeitado com 400.

#### Scenario: Cultura padrão
- **WHEN** `crop` não é informado
- **THEN** a simulação usa Maize

#### Scenario: Cultura válida no AquaCrop mas fora da lista
- **WHEN** `crop` é "Sorghum"
- **THEN** a resposta é 400

### Requirement: Indicadores de solo e produtividade
O sistema SHALL retornar em `solo`: `regiao` (nome), `infilt`, `escoa`, `percol` (infiltração, escoamento e percolação profunda acumulados, mm, 1 casa), `stress` (transpiração potencial − real, mm, 1 casa), `prod` (produtividade seca, ton/ha, 2 casas) e `efic` (prod ÷ transpiração real × 100, kg/m³, 2 casas).

#### Scenario: Sem transpiração
- **WHEN** a transpiração real acumulada é zero
- **THEN** `efic` é 0

#### Scenario: Resultado típico
- **WHEN** a simulação termina normalmente
- **THEN** todos os campos de `solo` estão presentes e numéricos, exceto `regiao`, que é texto

#### Scenario: Sem estatísticas finais
- **WHEN** o modelo termina sem registrar estatísticas de colheita
- **THEN** `prod` e `efic` são 0 e a resposta é 200

## ADDED Requirements

### Requirement: Temporada sem biomassa
Quando nenhum dia da simulação tiver biomassa maior que zero, o sistema SHALL responder 200 com `crescimento` vazio e os indicadores de `solo` calculados normalmente.

#### Scenario: Cultura que não emerge
- **WHEN** a cultura não acumula biomassa em todo o período
- **THEN** a resposta é 200 com `crescimento` igual a `[]`
