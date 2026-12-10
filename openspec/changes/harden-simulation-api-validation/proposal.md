# Proposal

## Why

Hoje a API aceita entradas que o modelo não consegue tratar e devolve erros
pouco previsíveis: `daily: "false"` (texto) é tratado como verdadeiro, `dt_f`
anterior a `dt_i` só falha dentro do modelo, culturas desconhecidas podem
gerar 500, o percentual personalizado de água enviado pelo frontend nunca
funciona, temporadas sem biomassa derrubam a função e valores ausentes da
NASA POWER (-999) contaminam a simulação sem aviso.

## What Changes

- Validar tipo de `daily` (booleano) e ordem das datas (`dt_f` > `dt_i`), com 400.
- Restringir `crop` à lista suportada (Maize, Wheat, Rice, Cotton, Potato,
  Tomato, Soybean), com 400 e lista de valores válidos.
- `agua` passa a aceitar, além de "FC", "WP" e "SAT", um percentual de 0 a 100
  (número ou texto numérico) como fração da água disponível no solo; outros
  valores retornam 400.
- Temporada sem biomassa positiva retorna 200 com `crescimento` vazio em vez de 500.
- `efic` e `prod` passam a 0 quando o modelo não produz estatísticas finais.
- Dias com valores ausentes na NASA POWER (-999) passam a gerar 502 com
  mensagem específica.
- Contrato público da API: **compatível** para clientes que já enviam
  entradas válidas; entradas inválidas que antes geravam 500 ou resultados
  incorretos passam a gerar 400/502.

Fora de escopo: cache de dados climáticos (DynamoDB), períodos livres no
frontend, autenticação da Function URL.

## Capabilities

### New Capabilities

_(nenhuma)_

### Modified Capabilities

- `simulation-api`: novas regras de validação de tipo, domínio e ordem de datas.
- `crop-simulation`: domínio de `agua` (percentual), lista fechada de culturas,
  temporada sem biomassa e estatísticas finais ausentes.
- `climate-data`: tratamento de valores ausentes da NASA POWER.

## Impact

- Código: `proj-lambda/lambda_function.py`.
- Documentação: tabela de parâmetros e respostas de erro no `README.md`.
- Frontend: nenhuma alteração obrigatória; a opção "Personalizado (%)" passa a funcionar.
