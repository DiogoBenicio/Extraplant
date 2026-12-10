---
name: bmad-tea-automate
description: Gera testes em modo red (ATDD a partir dos cenários) ou expand (amplia cobertura), roda e corrige; inclui iniciar framework onde não existe.
---

# Automação de testes

## 0. Sem framework de testes?

Se a área ainda não tem testes (veja `kb-testing`):
1. Proponha a ferramenta **padrão do ecossistema**, com o mínimo de dependências, e a estrutura de pastas.
2. **Pergunte antes** de adicionar a dependência ou de criar a configuração.
3. Comece por um teste de fumaça que roda, e só então os testes da tarefa.
4. Registre a escolha (ferramenta, comando, pasta) em `Lacunas de contexto:` para entrar em `kb-testing`.

## 1. Modo e alvo

- **red (ATDD)** — antes da implementação: transforma os `#### Scenario:` da spec delta em testes que **falham pelo motivo certo** (funcionalidade ausente, não erro de sintaxe ou import).
- **expand** — depois: identifica lacunas de cobertura e gera testes priorizados (use o plano de `bmad-tea-test-design`, se existir).

Leia o código-alvo, os testes vizinhos e os helpers para seguir o padrão local.

## 2. Estratégia

Para cada cenário, o **nível mais baixo que prova o comportamento**, sem duplicar cobertura. Priorize P0 → P1 → P2. Cubra caminho feliz e infeliz (entrada inválida, dependência fora ou lenta, resposta vazia, limites).

## 3. Definition of Done de cada teste

- **Determinístico:** sem sleep ou espera arbitrária; relógio e aleatoriedade controlados; sem `if`/`try` que pule asserção.
- **Isolado:** sem estado compartilhado mutável sem reset; roda sozinho e em paralelo; limpa o que cria.
- **Explícito:** asserções visíveis, sobre **valores** (não só tipo ou presença).
- **Focado:** um assunto por teste; nome descreve o comportamento.
- **Pequeno:** arquivo com menos de 1000 linhas; dados por factory ou fixture, não literais repetidos.
- **Sem rede real:** dependências externas mockadas no limite do adaptador.
- UI: seletores por papel ou label; eventos do usuário realistas.

## 4. Rodar e curar

Rode só os arquivos novos.
- **red:** confirme que cada teste falha pela ausência da funcionalidade.
- **expand:** cada teste deve passar. Se falhar, classifique: **defeito do teste** (seletor, setup, mock, async) → corrija, até 3 tentativas; **defeito do produto** → não mascare: marque como skip com comentário e reporte.
- Nunca altere código de produção para um teste passar.

## Saída

Testes criados por arquivo e prioridade · comando para rodar · resultado (verde ou vermelho esperado) · defeitos de produto · lacunas restantes e motivo.
