# cors-proxy Specification

## Purpose

Fornece um servidor local de desenvolvimento que serve o frontend estático e repassa chamadas à API da Lambda adicionando cabeçalhos CORS.

## Requirements

### Requirement: Servidor local na porta 8001
O proxy SHALL escutar na porta 8001 em todas as interfaces e servir via GET os arquivos estáticos do diretório em que foi iniciado.

#### Scenario: Abrir o frontend
- **WHEN** o proxy é iniciado no diretório explant-web/ e o navegador acessa http://localhost:8001/index.html
- **THEN** a página do Explant é servida

#### Scenario: Arquivo inexistente
- **WHEN** o proxy é iniciado no diretório explant-web/ e o navegador acessa um caminho que não existe nele
- **THEN** o proxy responde 404

### Requirement: Repasse de simulações
Um POST em `/api-proxy` SHALL ser repassado com o mesmo corpo à URL fixa da Lambda, com `Content-Type: application/json` e timeout de 30 segundos; a resposta da Lambda é devolvida com status 200 e cabeçalhos CORS.

#### Scenario: Repasse bem-sucedido
- **WHEN** o frontend envia um POST válido para /api-proxy
- **THEN** o corpo JSON da Lambda é devolvido com status 200 e `Access-Control-Allow-Origin: *`

### Requirement: Erros do repasse
Qualquer falha no repasse (status HTTP de erro da Lambda, falha de rede, timeout ou erro interno) SHALL resultar em status 500 com `{"error": <mensagem>}` e cabeçalho CORS; o corpo de erro original da Lambda não é preservado.

#### Scenario: Lambda retorna 400
- **WHEN** a Lambda responde 400 por região inválida
- **THEN** o proxy responde 500 com `error` "HTTP Error 400: Bad Request"

### Requirement: Preflight CORS
Requisições OPTIONS em qualquer caminho SHALL receber 200 com `Access-Control-Allow-Origin: *`, métodos POST, GET, OPTIONS e cabeçalho Content-Type permitidos.

#### Scenario: Preflight do navegador
- **WHEN** o navegador envia OPTIONS para /api-proxy
- **THEN** o proxy responde 200 com os cabeçalhos CORS
