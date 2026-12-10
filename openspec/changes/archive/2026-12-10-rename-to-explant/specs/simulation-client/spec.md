# Spec Delta

## ADDED Requirements

### Requirement: Identidade do produto
A página do cliente SHALL identificar o produto como "Explant" no título da aba do navegador e no cabeçalho principal, sem nenhuma menção ao nome antigo "Extraplant".

#### Scenario: Página carregada
- **WHEN** o usuário abre a página principal do cliente
- **THEN** a aba do navegador mostra um título que começa com "Explant" e o cabeçalho principal mostra "Explant"

#### Scenario: Nome antigo ausente
- **WHEN** o texto visível e o título da página são inspecionados
- **THEN** a palavra "Extraplant" não aparece

#### Scenario: Progresso preservado após o rename
- **GIVEN** um jogador com melhor score e conquistas salvos antes do rename
- **WHEN** ele abre a página renomeada no mesmo navegador
- **THEN** o melhor score e as conquistas continuam exibidos
