# Spec Delta

## MODIFIED Requirements

### Requirement: Catálogo sincronizado entre backend e frontend
A lista de regiões exibida ao usuário MUST conter os mesmos ids, nomes e tipos de solo do catálogo do backend. O catálogo SHALL ter uma única fonte de verdade editável, da qual a cópia do frontend é gerada, e MUST existir uma verificação automatizada que falha quando as duas divergem.

#### Scenario: Opções do seletor
- **WHEN** o usuário abre o seletor de região
- **THEN** são exibidas 21 opções no formato "<id> • <nome> (<solo>)", na mesma ordem e com os mesmos valores do backend

#### Scenario: Região padrão
- **WHEN** a página é carregada
- **THEN** a região 60 vem pré-selecionada

#### Scenario: Cópia desatualizada
- **WHEN** a fonte de verdade é alterada sem regenerar a cópia do frontend
- **THEN** a verificação de sincronização termina com erro apontando a divergência

#### Scenario: Documentação alinhada
- **WHEN** o README lista as regiões disponíveis
- **THEN** a contagem e os nomes coincidem com o catálogo
