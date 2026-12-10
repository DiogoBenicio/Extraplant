# simulation-api Specification

## Purpose

Define o contrato HTTP público do backend Extraplant: uma única operação POST que recebe parâmetros de simulação em JSON e devolve a série de crescimento e os indicadores de solo, com erros previsíveis.

## Requirements

### Requirement: Endpoint único de simulação
O sistema SHALL expor uma operação HTTP POST (Lambda Function URL, sem autenticação) que aceita um corpo JSON com `regiao` (inteiro, obrigatório), `dt_i` e `dt_f` (texto AAAA-MM-DD, obrigatórios), `daily` (booleano, padrão true), `agua` (texto, padrão "FC") e `crop` (texto, padrão "Maize").

#### Scenario: Requisição válida
- **WHEN** o cliente envia `{"regiao": 60, "dt_i": "2024-10-15", "dt_f": "2025-03-15", "daily": false, "agua": "FC", "crop": "Maize"}`
- **THEN** a resposta é 200 com `Content-Type: application/json`

#### Scenario: Corpo como objeto
- **WHEN** a função é invocada diretamente com os parâmetros no próprio evento, sem campo `body`
- **THEN** os parâmetros são lidos do evento e a simulação é executada normalmente

### Requirement: Formato da resposta de sucesso
Em caso de sucesso, o corpo SHALL ser um objeto JSON com `crescimento` (lista de `{alt_cm, bio_ton}`) e `solo` (objeto de indicadores), serializado em UTF-8 sem escapar caracteres acentuados.

#### Scenario: Nome de região acentuado
- **WHEN** a região 20 é simulada com sucesso
- **THEN** `solo.regiao` é "Kano-Nigéria" com o acento literal no corpo

### Requirement: Validação de parâmetros obrigatórios
O sistema MUST responder 400 quando `regiao` estiver ausente (incluindo `regioes_validas` na resposta), quando `dt_i` ou `dt_f` estiverem ausentes (incluindo `formato` "YYYY-MM-DD") ou quando uma data não seguir o formato AAAA-MM-DD.

#### Scenario: Região ausente
- **WHEN** o corpo não contém `regiao`
- **THEN** a resposta é 400 com `error` "Parâmetro \"regiao\" é obrigatório" e `regioes_validas` com os 21 ids

#### Scenario: Data malformada
- **WHEN** `dt_i` é "15/10/2024"
- **THEN** a resposta é 400 com `error` "Formato de data inválido. Use YYYY-MM-DD"

### Requirement: Erros de valor
O sistema MUST responder 400 com `{"error": <mensagem>}` quando o corpo não for JSON válido, quando `regiao` não puder ser convertido em inteiro ou não existir no catálogo, ou quando o modelo rejeitar um valor de entrada.

#### Scenario: Região fora do catálogo
- **WHEN** `regiao` é 99
- **THEN** a resposta é 400 com `error` contendo "Região 99 não existe" e a lista de ids válidos

#### Scenario: JSON inválido
- **WHEN** o corpo é o texto `{regiao:`
- **THEN** a resposta é 400

### Requirement: Erros de dependência e internos
O sistema MUST responder 502 com `error` e `details` quando a consulta climática falhar, e 500 com `error` "Erro interno do servidor" e `details` para qualquer outra falha inesperada.

#### Scenario: Falha inesperada
- **WHEN** o modelo lança uma exceção que não é de valor nem de rede
- **THEN** a resposta é 500 com `error` "Erro interno do servidor"

### Requirement: CORS na borda
As respostas da função NÃO incluem cabeçalhos CORS; o CORS SHALL ser fornecido pela configuração da Function URL (origens `*`, método POST, cabeçalho `content-type`).

#### Scenario: Chamada de navegador
- **WHEN** um navegador em outra origem faz POST com `Content-Type: application/json`
- **THEN** a Function URL responde ao preflight e adiciona `Access-Control-Allow-Origin`
