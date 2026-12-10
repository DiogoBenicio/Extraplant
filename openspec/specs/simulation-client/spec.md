# simulation-client Specification

## Purpose

Interface web em que o jogador configura uma simulação, envia a requisição à API de forma resiliente e visualiza métricas, gráfico de crescimento e o JSON bruto do resultado.

## Requirements

### Requirement: Formulário de simulação
A interface SHALL oferecer seletores de região, cultura (Maize, Wheat, Rice, Cotton, Potato, Tomato, Soybean), resolução (diária ou semanal) e água inicial (FC, WP, SAT ou personalizado), além de exibir o período fixo somente leitura.

#### Scenario: Água personalizada
- **WHEN** o usuário escolhe "Personalizado (%)" na água inicial
- **THEN** um campo numérico de 0 a 100 é exibido; ao escolher outra opção, o campo é ocultado

### Requirement: Período fixo de simulação
Toda simulação disparada pela interface SHALL usar `dt_i` = 2024-10-15 e `dt_f` = 2025-10-03, sem permitir edição pelo usuário.

#### Scenario: Envio do período
- **WHEN** o usuário roda uma simulação
- **THEN** a requisição contém `dt_i` "2024-10-15" e `dt_f` "2025-10-03"

### Requirement: Validação no cliente
Antes de enviar, a interface MUST exigir uma região selecionada e, com água personalizada, um número entre 0 e 100, que é enviado como texto em `agua`. Entradas inválidas exibem a mensagem de erro no status e não disparam a requisição.

#### Scenario: Percentual inválido
- **WHEN** o usuário informa 150 em água personalizada e roda a simulação
- **THEN** o status mostra "Percentual de água deve ser entre 0 e 100." em estilo de erro

### Requirement: Preset de estresse hídrico
O botão "Preset: Estresse Hídrico" SHALL configurar região 20 (Kano-Nigéria), cultura Maize, resolução semanal e água WP, ocultando o campo personalizado.

#### Scenario: Aplicar preset
- **WHEN** o usuário clica no preset
- **THEN** os quatro seletores assumem esses valores sem disparar a simulação

### Requirement: Chamada resiliente à API
A interface SHALL enviar POST JSON ao endereço configurado (padrão http://localhost:8001/api-proxy) com timeout de 120 s por tentativa e até 3 novas tentativas com espera exponencial de 600 ms × 2^n, respeitando `Retry-After` quando presente.

#### Scenario: Erro 503 temporário
- **WHEN** a primeira tentativa recebe 503 e a segunda 200
- **THEN** o status mostra "Tentando novamente (1/3)..." e o resultado da segunda tentativa é exibido

#### Scenario: Erro não recuperável
- **WHEN** a API responde 400
- **THEN** nenhuma nova tentativa é feita para essa resposta

### Requirement: Política de novas tentativas
Novas tentativas MUST ocorrer apenas para status 5xx, 429, timeout ou falha de rede; demais status HTTP de erro encerram a chamada imediatamente.

#### Scenario: Timeout
- **WHEN** uma tentativa excede 120 s
- **THEN** ela é abortada e o status mostra "Timeout. Repetindo (n/3)..."

### Requirement: Dados de demonstração quando a API falha
Se todas as tentativas falharem, a interface SHALL usar dados simulados fixos (efic 1.8, stress 45, prod 8.5 e 20 pontos de crescimento lineares) e seguir o fluxo normal de exibição, pontuação e conquistas.

#### Scenario: API indisponível
- **WHEN** o proxy local não está rodando e o usuário roda a simulação
- **THEN** métricas, gráfico e score são exibidos a partir dos dados simulados

### Requirement: Exibição dos resultados
Após uma resposta, a interface SHALL remover do fim da série de crescimento os itens com `alt_cm` e `bio_ton` iguais a zero (mantendo ao menos um) e exibir efic (2 casas), stress (1 casa), prod (2 casas), score, badge e sprite.

#### Scenario: Série com zeros no final
- **WHEN** os três últimos itens de `crescimento` são `{alt_cm: 0, bio_ton: 0}`
- **THEN** o gráfico e o JSON bruto exibido não incluem esses itens

### Requirement: Gráfico de crescimento
A interface SHALL desenhar um gráfico de linhas com rótulos T1..Tn, a série "Altura da raiz (cm)" no eixo esquerdo e "Biomassa (ton/ha)" no eixo direito, atualizando o mesmo gráfico nas simulações seguintes.

#### Scenario: Segunda simulação
- **WHEN** o usuário roda uma nova simulação
- **THEN** o gráfico existente é atualizado com os novos dados, sem criar outro gráfico

### Requirement: JSON bruto e diagnóstico
A interface SHALL exibir o JSON do resultado (com a série já aparada) em um painel recolhível e registrar mensagens de diagnóstico com horário em um painel de depuração visível e no console.

#### Scenario: Ver JSON
- **WHEN** o usuário expande "Ver JSON bruto"
- **THEN** o resultado é mostrado formatado com indentação de 2 espaços

### Requirement: Mensagem final de status
Ao concluir, a mensagem de status SHALL refletir o último passo executado: quando a fazendinha está presente, o resumo da temporada calibrada substitui as dicas ou a mensagem de sucesso.

#### Scenario: Página completa
- **WHEN** uma simulação termina na página principal
- **THEN** o status exibe "Temporada: crescimento X%/dia, drenagem Y/dia, rendimento xZ."

### Requirement: Página de teste de conectividade
O projeto SHALL incluir uma página de diagnóstico que, ao carregar, envia uma requisição fixa (região 20, Maize, semanal, WP, período fixo) diretamente à Function URL e mostra sucesso com o JSON ou o erro obtido.

#### Scenario: API acessível
- **WHEN** test-api.html é aberta e a Lambda responde 200
- **THEN** a página mostra "✅ API funcionando!" e o JSON formatado

### Requirement: Identidade do produto
A página do cliente SHALL identificar o produto como "Explant" no título da aba do navegador e no cabeçalho principal, sem nenhuma menção ao nome antigo "Extraplant".

#### Scenario: Página carregada
- **WHEN** o usuário abre a página principal do cliente
- **THEN** a aba do navegador mostra um título que começa com "Explant" e o cabeçalho principal mostra "Explant"

#### Scenario: Nome antigo ausente
- **WHEN** o texto visível e o título da página são inspecionados
- **THEN** a palavra "Extraplant" não aparece

#### Scenario: Progresso preservado após o rename
- **GIVEN** um jogador com melhor score e conquistas salvos antes do rename
- **WHEN** ele abre a página renomeada no mesmo navegador
- **THEN** o melhor score e as conquistas continuam exibidos
