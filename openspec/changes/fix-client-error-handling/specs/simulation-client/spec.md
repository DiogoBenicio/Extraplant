# Spec Delta

## MODIFIED Requirements

### Requirement: Dados de demonstração quando a API falha
Se todas as tentativas falharem, a interface SHALL usar dados simulados fixos (efic 1.8, stress 45, prod 8.5 e 20 pontos de crescimento lineares), exibir métricas, gráfico, score e calibrar a fazenda, mostrando um selo "Dados de demonstração" visível até a próxima simulação real. Esses dados MUST NOT alterar melhor score nem conquistas.

#### Scenario: API indisponível
- **WHEN** o proxy local não está rodando e o usuário roda a simulação
- **THEN** métricas, gráfico e score são exibidos a partir dos dados simulados junto ao selo "Dados de demonstração"

#### Scenario: Progresso preservado
- **WHEN** o melhor score é 70 e a simulação cai nos dados de demonstração (score 97)
- **THEN** o melhor score continua 70 e nenhuma conquista é desbloqueada

### Requirement: Mensagem final de status
Ao concluir, a mensagem de status SHALL combinar, nesta ordem e separados por " | ", o aviso de demonstração (quando houver), as dicas de melhoria (quando houver) e o resumo da temporada calibrada; sem dicas nem aviso, exibe "Simulação concluída com sucesso." seguido do resumo.

#### Scenario: Página completa
- **WHEN** uma simulação real sem dicas termina na página principal
- **THEN** o status exibe "Simulação concluída com sucesso. | Temporada: crescimento X%/dia, drenagem Y/dia, rendimento xZ."

#### Scenario: Resultado real com dicas
- **WHEN** uma simulação real retorna efic 1.2
- **THEN** o status contém "Dicas: Baixa eficiência: tente outra região." e também "Temporada: crescimento X%/dia, drenagem Y/dia, rendimento xZ."

#### Scenario: Demonstração
- **WHEN** a simulação cai nos dados de demonstração
- **THEN** o status começa com "Usando dados simulados (API indisponível)" em estilo de aviso
