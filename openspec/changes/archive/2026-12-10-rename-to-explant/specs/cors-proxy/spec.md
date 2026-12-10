# Spec Delta

## MODIFIED Requirements

### Requirement: Servidor local na porta 8001
O proxy SHALL escutar na porta 8001 em todas as interfaces e servir via GET os arquivos estáticos do diretório em que foi iniciado.

#### Scenario: Abrir o frontend
- **WHEN** o proxy é iniciado no diretório explant-web/ e o navegador acessa http://localhost:8001/index.html
- **THEN** a página do Explant é servida

#### Scenario: Arquivo inexistente
- **WHEN** o proxy é iniciado no diretório explant-web/ e o navegador acessa um caminho que não existe nele
- **THEN** o proxy responde 404
