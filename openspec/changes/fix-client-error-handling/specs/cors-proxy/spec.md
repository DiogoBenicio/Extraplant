# Spec Delta

## MODIFIED Requirements

### Requirement: Repasse de simulações
Um POST em `/api-proxy` SHALL ser repassado com o mesmo corpo à URL fixa da Lambda, com `Content-Type: application/json` e timeout de 300 segundos; a resposta da Lambda é devolvida com o mesmo status, o mesmo corpo e cabeçalhos CORS.

#### Scenario: Repasse bem-sucedido
- **WHEN** o frontend envia um POST válido para /api-proxy
- **THEN** o corpo JSON da Lambda é devolvido com status 200 e `Access-Control-Allow-Origin: *`

#### Scenario: Simulação longa
- **WHEN** a Lambda leva 90 segundos para responder
- **THEN** o proxy aguarda e devolve a resposta sem timeout

### Requirement: Erros do repasse
Quando a Lambda responder com status de erro, o proxy SHALL devolver o mesmo status e corpo; falha de conexão ou timeout com a Lambda SHALL resultar em 502 e erro interno do proxy em 500, ambos com `{"error": <mensagem>}` e cabeçalho CORS.

#### Scenario: Lambda retorna 400
- **WHEN** a Lambda responde 400 por região inválida
- **THEN** o proxy responde 400 com o corpo original da Lambda, incluindo `error` e a lista de regiões válidas

#### Scenario: Lambda inacessível
- **WHEN** não há conectividade com a Function URL
- **THEN** o proxy responde 502 com `error` descrevendo a falha
