# Spec Delta

## ADDED Requirements

### Requirement: Valores climáticos ausentes
Quando algum dia do intervalo vier da NASA POWER com valor de preenchimento -999 em qualquer parâmetro solicitado, o sistema MUST interromper a simulação e responder 502 com `error` "Dados climáticos incompletos" e `details` listando as datas afetadas.

#### Scenario: Período muito recente
- **WHEN** os últimos 3 dias do intervalo têm T2M_MAX igual a -999
- **THEN** a resposta é 502 com `details` contendo essas 3 datas
