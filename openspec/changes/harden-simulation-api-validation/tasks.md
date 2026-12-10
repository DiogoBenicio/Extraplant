# Tasks

## 1. Validação de entrada

- [ ] 1.1 Rejeitar `daily` não booleano com 400
- [ ] 1.2 Rejeitar `dt_f` menor ou igual a `dt_i` com 400
- [ ] 1.3 Rejeitar `crop` fora da lista suportada com 400 e `culturas_validas`
- [ ] 1.4 Validar `agua` ("FC", "WP", "SAT" ou percentual 0–100) com 400 e `formato`

## 2. Simulação

- [ ] 2.1 Mapear percentual de `agua` para umidade inicial do tipo percentual da água disponível
- [ ] 2.2 Retornar `crescimento` vazio quando não houver biomassa positiva
- [ ] 2.3 Proteger `efic` e `prod` quando as estatísticas finais estiverem vazias

## 3. Dados climáticos

- [ ] 3.1 Detectar valores -999 nos parâmetros da NASA POWER e responder 502 com mensagem específica

## 4. Documentação e verificação

- [ ] 4.1 Atualizar tabela de parâmetros e seção de erros no README
- [ ] 4.2 Verificar manualmente cada Scenario das deltas com curl contra a função implantada
