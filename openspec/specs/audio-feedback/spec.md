# audio-feedback Specification

## Purpose

Dá retorno sonoro às ações do jogador com efeitos sintetizados no navegador, sem arquivos de áudio, com opção de silenciar.

## Requirements

### Requirement: Sons sintetizados
O sistema SHALL gerar os sons via Web Audio (osciladores), sem arquivos de mídia: bipe simples, acorde de sucesso (três notas ascendentes) e som de erro (duas notas graves).

#### Scenario: Erro de ação
- **WHEN** o jogador tenta colher um canteiro que não está pronto
- **THEN** o som de erro é tocado

### Requirement: Alternar som
O botão de som SHALL alternar entre 🔊 (ativo) e 🔇 (mudo), persistir a escolha e, ao reativar, retomar o contexto de áudio e tocar um bipe de confirmação. Com som desativado, nenhum som é tocado.

#### Scenario: Silenciar
- **WHEN** o jogador clica em 🔊
- **THEN** o ícone muda para 🔇 e as ações seguintes não produzem som
