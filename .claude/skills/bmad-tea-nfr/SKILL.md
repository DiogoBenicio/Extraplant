---
name: bmad-tea-nfr
description: Audita evidências de requisitos não funcionais (segurança, desempenho, confiabilidade, manutenibilidade, custo) com PASS/CONCERNS/FAIL. Use com implementação existente.
---

# Auditoria de NFR

Avalia o que **está implementado e evidenciado**, não o que foi prometido. O relatório vai na resposta. Se o escopo é uma change, registre o resumo e as ações no `design.md`/`tasks.md` dela.

## 1. Escopo e limiares

Defina o escopo (sistema, capability ou change). Para cada domínio, registre o limiar e a fonte (spec, `kb-*`, design). Limiar desconhecido = **UNKNOWN**. Um achado que depende de UNKNOWN é no máximo CONCERNS, nunca PASS: ausência de medida não é evidência.

## 2. Evidências por domínio (leia código, configuração, testes, CI)

Os fatos de cada área estão nas `kb-*` (`kb-security`, `kb-deploy`, `kb-architecture`, `kb-testing`).

- **Segurança** — validação de entrada antes do uso; superfície pública (endpoints, CORS); segredos fora do repositório e dos logs; dependências com vulnerabilidade conhecida; mensagens de erro sem detalhe interno.
- **Desempenho** — timeouts encadeados coerentes (cliente > servidor > dependência); tempo de resposta medido; tamanho de payload; trabalho repetido que caberia em cache.
- **Confiabilidade** — tratamento de falha de dependência externa; retry com backoff e limite; idempotência; comportamento degradado explícito; contrato de erro consistente.
- **Custo** — limites de execução (tempo, memória, concorrência); proteção contra abuso de endpoint público; chamadas pagas ou com cota.
- **Manutenibilidade** — testes das áreas P0; CI; versões fixadas; código duplicado com regra de sincronia; specs em dia.

## 3. Status

- **PASS** — implementado, atende o limiar, com evidência.
- **CONCERNS** — parcial, perto do limite ou sem evidência de apoio. Não bloqueia, mas exige acompanhamento.
- **FAIL** — ausente, limiar violado ou defeito que tira a confiança.
- **N/A** — não se aplica.

O status do domínio é o pior dos seus achados. O status geral é o pior dos domínios.

## Saída

Status geral e por domínio · tabela achado → status → evidência (arquivo:linha, comando, saída) → recomendação · UNKNOWN e como medir · ações priorizadas (FAIL primeiro). Correção que muda comportamento vira change do OpenSpec.
