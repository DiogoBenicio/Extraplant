---
name: kb-nasa-power
description: Onde a consulta à NASA POWER e o cálculo de ET0 vivem no código, riscos e falhas conhecidas. Regras na spec climate-data.
---

# NASA POWER (código)

Fontes: `openspec/specs/climate-data/spec.md` (**dona**: endpoint, parâmetros, timeout, fórmula de ET0, formato), `proj-lambda/lambda_function.py:33-79`, `doc/integracao-fontes-climaticas.md`

## Onde fica
- `buscar_dados_nasa_power(lat, lon, dt_i, dt_f)`: l.33. Chamada `requests.get(..., timeout=30)` na l.55; ET0 na l.66; DataFrame do AquaCrop na l.69.
- Unidade de `ALLSKY_SFC_SW_DWN` com `community=AG`: MJ/m²/dia.

## Riscos e falhas conhecidas
- A fórmula usa radiação de **superfície** onde Hargreaves usa a **extraterrestre** (Ra). Hipótese: ET0 subestimada; validar antes de mexer.
- Valor ausente da POWER (`-999`) não é tratado e entra no cálculo: **dono deste fato**.
- `Tmax < Tmin` → raiz de número negativo (número complexo ou erro).
- Datas recentes (latência de alguns dias) ou futuras não têm dado.
- Sem cache: cada simulação chama a NASA (TODO de DynamoDB no código).
- Várias fontes climáticas no futuro: `doc/integracao-fontes-climaticas.md` (fora do código atual).
