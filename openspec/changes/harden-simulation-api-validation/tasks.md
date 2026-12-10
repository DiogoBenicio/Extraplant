# Tasks

## 1. Validação de entrada

- [x] 1.1 [backend] Rejeitar `daily` não booleano com 400
- [x] 1.2 [backend] Rejeitar `dt_f` menor ou igual a `dt_i` com 400
- [x] 1.3 [backend] Rejeitar `crop` fora da lista suportada com 400 e `culturas_validas`
- [x] 1.4 [backend] Validar `agua` ("FC", "WP", "SAT" ou percentual 0–100) com 400 e `formato`

## 2. Simulação

- [x] 2.1 [backend] Mapear percentual de `agua` para umidade inicial do tipo percentual da água disponível
- [x] 2.2 [backend] Retornar `crescimento` vazio quando não houver biomassa positiva
- [x] 2.3 [backend] Proteger `efic` e `prod` quando as estatísticas finais estiverem vazias

## 3. Dados climáticos

- [x] 3.1 [backend] Detectar valores -999 nos parâmetros da NASA POWER e responder 502 com mensagem específica

## 4. Documentação e verificação

- [x] 4.1 [docs] Atualizar tabela de parâmetros e seção de erros no README
- [ ] 4.2 [testes] Verificar manualmente cada Scenario das deltas com curl contra a função implantada

## 5. Atualizar micro skills

- [x] 5.1 [docs] knowledge-curator no modo retro atualiza as kb-* e o mapa do CLAUDE.md afetados pela change e pelas lacunas registradas; verificar com .claude/scripts/check-agent-system.sh com código 0

## Lacunas de contexto

- `kb-aquacrop` e `kb-security` descrevem `agua`, `daily` e `crop` como não validados; `kb-nasa-power` diz que -999 não é tratado (atualizar na retro).
- Números de linha citados nas kb-* mudaram em `lambda_function.py`.
- Assinatura `InitialWaterContent(wc_type='Pct', value=[n])` conferida no pacote aquacrop 3.0.11 (method/depth_layer com padrão); registrar na `kb-aquacrop`.
- 4.2 verificada localmente (handler real, aquacrop 3.0.11, NASA POWER real; -999 via monkeypatch): todos os Scenarios OK. Falta repetir via curl contra a função implantada após o deploy da nova imagem.
- Fora de escopo (pré-existente): período que não contém a data de plantio da cultura (ex.: Wheat/Potato, região 60, 2024-10-15 a 2024-10-25) gera 500 "list index out of range" dentro de `read_model_parameters` do AquaCrop. Candidato a change futura (validação de período × plantio).
- Revisão (decisões pendentes, fora das deltas): `regiao` sem validação de tipo (`true` → região 1, `1.9` → 1); `details` do -999 pode listar milhares de datas; `_erro` usa `json.dumps` sem `ensure_ascii=False`.
