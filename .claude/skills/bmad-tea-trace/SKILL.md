---
name: bmad-tea-trace
description: Matriz cenário → teste e gate quantitativo de testes (PASS/CONCERNS/FAIL/WAIVED) por prioridade. Use antes do archive ou de um release.
---

# Rastreabilidade e gate

Mede se os cenários estão **provados por testes**, por prioridade. Não verifica se a implementação segue os artefatos: isso seria o workflow `verify` do OpenSpec (não ativado neste projeto); se ele for ativado, esta lente continua só com o gate de testes.

O resultado vai na resposta. Lacunas viram tarefas no `tasks.md` da change correspondente.

## Fase 1 — Matriz

1. **Requisitos:** extraia `### Requirement:` e `#### Scenario:` da change (`openspec/changes/<nome>/specs/`) ou das capabilities (`openspec/specs/<cap>/spec.md`). Atribua P0–P3 a cada um (use o plano de `bmad-tea-test-design`, se existir).
2. **Testes:** descubra os testes relacionados (onde ficam: `kb-testing`) por nome, função, rota ou mensagem. Se puder, rode-os.
3. **Mapeie** cada cenário aos testes que o provam:
   - **FULL** — todos os aspectos provados no nível adequado, incluindo o caminho infeliz relevante;
   - **PARTIAL** — parte provada;
   - **UNIT-ONLY** / **INTEGRATION-ONLY** — só um nível, quando o cenário exige outro;
   - **MANUAL** — verificado só por roteiro manual registrado;
   - **NONE** — sem teste.
   Mapeie também ao contrário: testes que não provam nenhum requisito.
4. **Lacunas:** crítica = P0 abaixo de FULL; alta = P1 abaixo de FULL. Sugira o teste que falta (nível e arquivo).

Estatísticas: total e % FULL, geral e por prioridade (arredonde para baixo).

## Fase 2 — Gate

Política padrão: P0 = 100%, P1 meta 90% e mínimo 80%, geral mínimo 80%. Aplique na ordem:

1. P0 < 100% → **FAIL**.
2. Geral < 80% → **FAIL**.
3. P1 < 80% → **FAIL**.
4. P1 ≥ 90% → **PASS**.
5. P1 entre 80% e 90% → **CONCERNS**.

Ajustes: sem P1, trate P1 como 100%. Teste que falha na execução rebaixa PASS para CONCERNS. Riscos abertos afetam o gate conforme a tabela de notas de `bmad-tea-test-design`. Onde ainda não há suíte automatizada, MANUAL conta como FULL só para P2/P3; para P0/P1, conta como PARTIAL.

**WAIVED:** só com dispensa explícita do usuário (justificativa, aprovador, prazo). É reportado ao lado da decisão calculada e nunca a altera.

## Saída

Decisão e justificativa com números · estatísticas por prioridade · matriz · lacunas críticas e altas com o teste sugerido · testes órfãos · próximos passos (`bmad-tea-automate` para fechar lacunas).
