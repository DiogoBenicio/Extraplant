---
name: bmad-tea-test-design
description: Plano de testes por risco (probabilidade × impacto, P0–P3, cobertura por nível) para o sistema ou uma change. Use em change com risco P0.
---

# Test design

Plano de testes baseado em risco. **Não cria documento solto:** em modo change, o resultado vai para o `design.md` (resumo) e para o `tasks.md` (tarefas de teste); em modo sistema, vai na resposta.

## 1. Modo e contexto

- **Sistema** — o produto todo. Leia `kb-architecture`, `kb-testing` e `openspec/specs/`.
- **Change** — `openspec/changes/<nome>/` (proposal, specs, design, tasks).
- Levante os testes existentes da área (onde ficam: `kb-testing`) para não duplicar cobertura.

## 2. Riscos e testabilidade

Para cada risco: categoria (`SEC`, `DATA`, `BUS`, `PERF`, `OPS`, `TECH`), descrição, **probabilidade** (1 improvável · 2 possível · 3 provável) × **impacto** (1 menor · 2 degradado · 3 crítico) = **nota 1–9**, mitigação e dono.

| Nota | Ação | Efeito no gate |
|---|---|---|
| 9 | BLOCK | FAIL até resolver |
| 6–8 | MITIGATE | CONCERNS; exige mitigação com dono |
| 4–5 | MONITOR | acompanhar |
| 1–3 | DOCUMENT | só registro |

Os riscos de domínio que puxam P0 estão em `kb-testing`. Aponte também problemas de **testabilidade**: dependência externa difícil de isolar, estado global, ausência de seams, relógio real, dados sem factory, aleatoriedade.

## 3. Plano de cobertura

Para cada requisito/cenário:
- prioridade **P0** (segurança, integridade de dados, cálculo central, contrato público, regressão) · **P1** (jornada principal, integração) · **P2** (secundário) · **P3** (cosmético);
- **nível** mais baixo que prova o comportamento: unit > integração (com dependência externa mockada no limite do adaptador) > E2E;
- caminho feliz **e** infeliz.

Evite cobrir a mesma coisa em dois níveis sem motivo.

## 4. Critérios de entrada e saída

- Entrada: ambiente e dados de teste disponíveis; dependências externas com mock definido.
- Saída: P0 100% passando; P1 ≥ 90%; nenhum risco de nota 9 aberto.

## Saída

Tabela de riscos · matriz cenário → prioridade → nível → teste proposto · problemas de testabilidade · tarefas de teste para o `tasks.md` (com prefixo `[testes]`). Implementação dos testes: `bmad-tea-automate`.
