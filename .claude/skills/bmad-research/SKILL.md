---
name: bmad-research
description: Pesquisa de domínio, técnica ou mercado com fontes citadas e nível de confiança. Use quando uma decisão depende de fato externo.
---

# Pesquisa

Responde a uma pergunta de decisão com evidência, não com memória.

## 1. Pergunta

Escreva a pergunta de decisão em uma frase e o que muda conforme a resposta. Sem decisão associada, a pesquisa não começa.

Tipo:
- **Técnica** — biblioteca, API, versão, limite, licença, compatibilidade.
- **Domínio** — ciência, regra de negócio, unidade, fórmula, norma.
- **Mercado** — usuários, concorrentes, alternativas, preço.

## 2. Coleta

- Prefira fonte primária: documentação oficial, código-fonte, artigo revisado, changelog, especificação.
- Para fato técnico, confira a **versão** usada no projeto (veja a `kb-*` da área). Documentação de outra versão não vale como evidência.
- Use no mínimo 2 fontes independentes para afirmações que sustentam a decisão.
- Registre a data de acesso para fatos que mudam (preço, cota, versão, disponibilidade).
- Não envie dados do usuário ou do projeto para serviços externos em consultas.

## 3. Síntese

Para cada achado:

`afirmação — fonte (link/arquivo) — confiança (alta/média/baixa) — implicação para a decisão`

- **Alta** — fonte primária e confirmada por outra fonte.
- **Média** — fonte única confiável, ou várias secundárias.
- **Baixa** — inferência, fonte antiga ou contraditória.

Contradições entre fontes são achados: registre as duas versões.

## Saída

Resposta direta à pergunta (1–3 frases) · tabela de achados · lacunas e como fechá-las · recomendação.
O resultado vai para a resposta, para a proposal ou para o design da change. Fato novo e durável sobre o sistema é candidato a `kb-*`: anote em `Lacunas de contexto:`.
