# Tasks

## 1. Fonte única

- [x] 1.1 [backend] Criar `proj-lambda/regions.json` com os 21 registros atuais (sem alterar valores)
- [x] 1.2 [backend] Carregar o catálogo do JSON no backend e copiar o arquivo no Dockerfile

## 2. Geração para o frontend

- [x] 2.1 [backend] Criar `scripts/sync_regions.py` que gera `Explant/regions.js`
- [x] 2.2 [backend] Implementar `--check` que falha quando o arquivo gerado estiver desatualizado
- [x] 2.3 [frontend] Remover a lista embutida de `app.js` e incluir `regions.js` em `index.html` antes de `app.js`

## 3. Documentação

- [x] 3.1 [docs] Corrigir README: "21 regions" e nomes iguais aos da API
- [x] 3.2 [docs] Documentar o fluxo para adicionar uma região

## 4. Verificação

- [x] 4.1 [testes] Conferir que o seletor exibe as 21 opções e a região 60 pré-selecionada
- [x] 4.2 [testes] Alterar um nome só no JSON e confirmar que `--check` falha

## 5. Atualizar micro skills

- [x] 5.1 [docs] knowledge-curator no modo retro atualiza as kb-* e o mapa do CLAUDE.md afetados pela change e pelas lacunas registradas; verificar com .claude/scripts/check-agent-system.sh com código 0

## Lacunas de contexto

- 4.1 verificada executando `regions.js` + `populateRegions` no Node (21 opções no formato "<id> • <nome> (<solo>)", padrão 60); conferência visual no navegador ainda recomendada.
- `continente` foi acrescentado ao JSON (derivado da faixa de id) e só é usado no README; o `regions.js` gerado expõe apenas id/name/soil.
- Open question do design (GitHub Actions para `--check`) segue aberta; nenhum CI foi criado.
