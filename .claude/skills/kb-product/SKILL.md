---
name: kb-product
description: Visão de produto do Extraplant (problema, público, proposta de valor, métricas, não-objetivos, hipóteses). Carregue em decisão de produto ou escopo.
---

# Produto

Fontes: `README.md` (About, Features, Future Enhancements), `doc/integracao-fontes-climaticas.md` (resumo executivo). **Rascunho do bootstrap: revisar com o agente `pm` (`bmad-product-brief`).**

## Problema
Práticas agrícolas insustentáveis ameaçam a produção de alimentos e os recursos naturais (solo, água, biodiversidade).

## Público
- Hipótese: produtores rurais e estudantes ou interessados em agricultura sustentável. O README fala em "farmers/producers".

## Proposta de valor
Simulador real de safra (AquaCrop, FAO + clima histórico da NASA) que ensina, de forma interativa e gamificada, a colher mais e melhor preservando solo e água.

## Métricas de sucesso
- `UNKNOWN` — nenhuma definida. Candidatas: simulações por sessão, retorno do jogador (melhor score), conquistas desbloqueadas.

## Não-objetivos atuais (Hipótese)
Contas de usuário · recomendação agronômica com garantia · dados por fazenda específica.

## Restrições
Compatível com o AWS Free Tier · licença GPL-3.0 · sem backend de estado.

## Hipóteses e apostas
- A gamificação aumenta o aprendizado sobre eficiência hídrica.
- Evolução para "clima passado, presente e previsto no ponto da fazenda", com várias fontes e alertas (`doc/integracao-fontes-climaticas.md`).
- Roadmap do README: cache de clima, projeções plurianuais, irrigação ótima, fertilização, pragas, análise econômica, app móvel.
