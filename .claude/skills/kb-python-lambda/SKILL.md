---
name: kb-python-lambda
description: Mapa do código Python da Lambda (proj-lambda/), convenções observadas, execução local e armadilhas. Carregue em tarefa de backend.
---

# Python / Lambda (código)

Fontes: `openspec/config.yaml` (stack e versões fixadas), `proj-lambda/lambda_function.py`, `proj-lambda/Dockerfile`

## Mapa (um arquivo, ~250 linhas, sem pacotes, testes nem logging)
- `REGIOES` (l.8) → `kb-region-catalog`.
- `buscar_dados_nasa_power()` (l.33) → `kb-nasa-power`.
- `simular_crescimento()` (l.82) → `kb-aquacrop`.
- `lambda_handler(event, context)` (l.138) → `kb-api-contract`.

## Convenções observadas
- Identificadores e mensagens em português (`buscar_dados_nasa_power`, `dt_i`). Siga o padrão.
- Exceções mapeadas no handler: `ValueError` → 400, `requests.RequestException` → 502, `Exception` → 500.
- `pandas>=2.0.0` é a única dependência **não** fixada.

## Executar localmente
- Sem Docker (com as dependências instaladas), dentro de `proj-lambda/`: `python -c "from lambda_function import lambda_handler as h; print(h({'body': {'regiao': 60, 'dt_i': '2024-10-15', 'dt_f': '2025-03-15', 'daily': False}}, None))"`.
- Com Docker (a imagem base traz o emulador da Lambda): `docker run -p 9000:8080 <imagem>` e `curl -XPOST localhost:9000/2015-03-31/functions/function/invocations -d '{"body":{...}}'`. O build está em `kb-deploy`.
- Há chamada real à NASA POWER: precisa de rede e leva segundos.

## Armadilhas
- Divergência: o README manda `python lambda_function.py`, mas não existe bloco `__main__`.
- O Dockerfile copia só dois arquivos (`kb-deploy`): módulo ou dado novo exige `COPY`.
- Formato dos erros e vazamento em `details`: `kb-api-contract`.
