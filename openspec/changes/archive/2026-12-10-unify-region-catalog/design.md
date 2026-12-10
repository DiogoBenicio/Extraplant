# Design

## Context

O frontend é estático (sem build) e pode ser aberto via `file://`, o que impede
`fetch` de um JSON local em vários navegadores. O backend roda em contêiner com
apenas `lambda_function.py` copiado.

## Goals / Non-Goals

**Goals:**
- Um único lugar para editar regiões.
- Detecção automática de divergência.

**Non-Goals:**
- Introduzir bundler ou etapa de build obrigatória no frontend.

## Decisions

1. **JSON no backend como fonte.** O backend precisa de lat/lon; o frontend
   precisa só de id/nome/solo. O JSON fica junto da Lambda e é copiado na imagem.
2. **Arquivo JS gerado e versionado.** `scripts/sync_regions.py` escreve
   `Explant/regions.js` (`const regions = [...]`). Versionar o gerado mantém o
   uso via `file://`. Alternativa (fetch do JSON) descartada pelo motivo acima.
3. **Modo `--check`.** O script compara o gerado com o versionado e sai com
   código ≠ 0 se diferirem; pode ser usado em CI ou hook de pre-commit.

## Risks / Trade-offs

- [Esquecer de rodar o script] → `--check` em CI acusa a divergência.

## Migration Plan

Gerar o JSON a partir do dicionário atual, sem alterar valores; conferir que a
API responde idêntico para os 21 ids antes e depois.

## Open Questions

- Adotar GitHub Actions para rodar `--check` (a pasta `.github/` existe, mas está vazia)?
