# region-catalog Specification

## Purpose

Define o conjunto fechado de regiões agrícolas simuláveis, cada uma com identificador numérico, nome, coordenadas geográficas e tipo de solo, usado tanto pelo backend quanto pelo frontend.

## Requirements

### Requirement: Catálogo fechado de 21 regiões
O sistema SHALL oferecer exatamente 21 regiões, identificadas pelos ids 1, 10, 11, 12, 20, 21, 22, 30, 31, 32, 33, 40, 41, 42, 50, 51, 52, 53, 60, 61 e 62. Os ids são agrupados por continente na dezena: 1x Brasil, 2x África (Sahel), 3x Ásia, 4x Europa, 5x América do Norte, 6x Oceania.

#### Scenario: Região conhecida
- **WHEN** uma simulação é solicitada com `regiao` = 60
- **THEN** o sistema usa a região "Darling Downs-Queensland" (lat -27.5598, lon 151.9507, solo Clay)

#### Scenario: Região inexistente
- **WHEN** uma simulação é solicitada com `regiao` = 99
- **THEN** o sistema rejeita a requisição informando a lista de ids válidos

### Requirement: Atributos de cada região
Cada região SHALL possuir nome legível, latitude e longitude em graus decimais (WGS84) e um tipo de solo dentre os tipos padrão do AquaCrop: Sand, SandyLoam, SandyClayLoam, ClayLoam, Clay, SiltLoam ou SiltClayLoam.

#### Scenario: Solo usado na simulação
- **WHEN** a região 21 (Zinder-Níger) é simulada
- **THEN** o perfil de solo aplicado ao modelo é "Sand"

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
