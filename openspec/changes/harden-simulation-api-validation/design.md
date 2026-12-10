# Design

## Context

O handler valida apenas presença de campos e formato de datas. Todo o resto é
delegado ao AquaCrop-OSPy, cujas exceções variam (ValueError, KeyError,
IndexError), produzindo 400 ou 500 de forma inconsistente.

## Goals / Non-Goals

**Goals:**
- Rejeitar entradas inválidas antes de chamar a NASA POWER (economiza tempo e cota).
- Respostas de erro sempre com `error` legível e, quando aplicável, valores válidos.

**Non-Goals:**
- Alterar os nomes dos campos ou o formato da resposta de sucesso.
- Validar plausibilidade agronômica (ex.: plantio fora de época).

## Decisions

1. **Validação antecipada no handler.** Todas as regras de domínio rodam antes
   da consulta climática. Alternativa (deixar o modelo falhar) foi descartada
   por ser lenta e gerar 500.
2. **Lista fechada de culturas.** Usar a mesma lista exposta no frontend em vez
   de toda a biblioteca do AquaCrop: o score só tem faixas para essas sete.
3. **Percentual de água via `wc_type='Pct'`.** O AquaCrop-OSPy suporta umidade
   inicial como percentual da água disponível (TAW); isso atende à opção já
   existente no frontend sem mudar o contrato (campo continua `agua`).
4. **Booleano estrito em `daily`.** Aceitar apenas `true`/`false` JSON; textos
   como "false" são rejeitados em vez de convertidos, para evitar ambiguidade.
5. **-999 como erro de dependência (502).** Interpolar dados ausentes mascararia
   problemas de cobertura; preferimos falhar explicitamente.

## Risks / Trade-offs

- [Clientes que enviam `daily` como texto passam a receber 400] → documentar no
  README; o frontend oficial já envia booleano.
- [Períodos recentes podem ter dias -999 na NASA POWER] → mensagem 502 indica
  o problema; o frontend usa período fixo já consolidado.

## Migration Plan

Implantar nova imagem; rollback é reapontar a função para o digest anterior.

## Open Questions

- Devemos impor duração máxima do período (ex.: 400 dias) para limitar custo?
