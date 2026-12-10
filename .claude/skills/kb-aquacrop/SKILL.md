---
name: kb-aquacrop
description: Onde e como o AquaCrop-OSPy é chamado no código, atributos internos usados e armadilhas. Regras na spec crop-simulation.
---

# AquaCrop-OSPy (código)

Fontes: `openspec/specs/crop-simulation/spec.md` (**dona**: configuração, umidade inicial, culturas, séries diária/semanal, indicadores), `proj-lambda/lambda_function.py:82-135`, https://aquacropos.github.io/aquacrop/

## Onde fica
- `simular_crescimento()`: l.82. Montagem do `AquaCropModel` nas l.90-97; `run_model(till_termination=True)` na l.99.
- Sem `IrrigationManagement`: cultivo de **sequeiro** (só chuva). A data de plantio é o mês/dia de `dt_i`.
- Saídas lidas de atributos **privados**: `modelo._outputs.crop_growth` (`z_root` em m, `biomass` em kg/ha), `.water_flux` (`Infl`, `Runoff`, `DeepPerc`, `Tr`, `TrPot`) e `.final_stats` (coluna posicional 4 = produtividade seca em ton/ha).
- Corte da série: `fim` = último índice com biomassa > 0 (l.104). Agregação semanal: l.111-118.

## Armadilhas
- Atributo privado e coluna posicional: atualizar a versão (fixada no `config.yaml`) exige conferir as saídas.
- `efic` (l.128) lê `fs.iloc[0, 4]` **antes** da checagem de `len(fs)` (l.129). Hipótese: sem colheita, `final_stats` vazio → `IndexError` → 500.
- Divergência: a spec diz que `agua` fora de FC/WP/SAT resulta em erro, mas o cliente envia texto ("50") e o `InitialWaterContent` também aceita proporção. Hipótese: o valor passa sem erro e é lido como proporção, não percentual.
- Limites de tempo e memória da Lambda: `kb-deploy`.
