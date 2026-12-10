---
name: kb-aquacrop
description: Onde e como o AquaCrop-OSPy é chamado no código, atributos internos usados e armadilhas. Regras na spec crop-simulation.
---

# AquaCrop-OSPy (código)

Fontes: `openspec/specs/crop-simulation/spec.md` (**dona**: configuração, umidade inicial, culturas, séries diária/semanal, indicadores), `proj-lambda/lambda_function.py` (`simular_crescimento`), https://aquacropos.github.io/aquacrop/

## Onde fica
- `simular_crescimento()`: monta o `AquaCropModel` e chama `run_model(till_termination=True)`. `agua` percentual → `InitialWaterContent(wc_type='Pct', value=[n])` (conferido no aquacrop 3.0.11; `method`/`depth_layer` com padrão); nominal FC/WP/SAT segue o caminho antigo.
- Sem `IrrigationManagement`: cultivo de **sequeiro** (só chuva). A data de plantio é o mês/dia de `dt_i`.
- Saídas lidas de atributos **privados**: `modelo._outputs.crop_growth` (`z_root` em m, `biomass` em kg/ha), `.water_flux` (`Infl`, `Runoff`, `DeepPerc`, `Tr`, `TrPot`) e `.final_stats` (coluna posicional 4 = produtividade seca em ton/ha).
- Corte da série: `fim` = último índice com biomassa > 0; sem biomassa positiva → `crescimento` `[]`. Agregação semanal logo após.

## Armadilhas
- Atributo privado e coluna posicional: atualizar a versão (fixada no `config.yaml`) exige conferir as saídas.
- `prod`/`efic` ficam 0 quando `final_stats` está vazio (protegido).
- Pré-existente: período que não contém a data de plantio da cultura (ex.: Wheat/Potato, região 60, 2024-10-15 a 2024-10-25) → 500 `list index out of range` dentro de `read_model_parameters`; sem validação período × plantio.
- Limites de tempo e memória da Lambda: `kb-deploy`.
