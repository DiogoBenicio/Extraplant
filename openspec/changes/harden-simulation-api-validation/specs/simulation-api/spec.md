# Spec Delta

## ADDED Requirements

### Requirement: Validação de tipo e domínio
Antes de consultar dados climáticos, o sistema MUST responder 400 quando `daily` não for booleano JSON, quando `dt_f` não for posterior a `dt_i`, quando `crop` não estiver na lista suportada (incluindo `culturas_validas`) ou quando `agua` estiver fora do domínio aceito (incluindo `formato`).

#### Scenario: daily como texto
- **WHEN** o corpo contém `"daily": "false"`
- **THEN** a resposta é 400 com `error` indicando que `daily` deve ser booleano

#### Scenario: Datas invertidas
- **WHEN** `dt_i` é "2025-03-15" e `dt_f` é "2024-10-15"
- **THEN** a resposta é 400 com `error` indicando que `dt_f` deve ser posterior a `dt_i` e a NASA POWER não é consultada

#### Scenario: Cultura desconhecida
- **WHEN** `crop` é "Banana"
- **THEN** a resposta é 400 com `culturas_validas` contendo as sete culturas suportadas

#### Scenario: Água fora do domínio
- **WHEN** `agua` é "150"
- **THEN** a resposta é 400 com `formato` descrevendo "FC", "WP", "SAT" ou percentual de 0 a 100
