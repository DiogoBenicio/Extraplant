# Tasks

## 1. Fonte única

- [ ] 1.1 Criar `proj-lambda/regions.json` com os 21 registros atuais (sem alterar valores)
- [ ] 1.2 Carregar o catálogo do JSON no backend e copiar o arquivo no Dockerfile

## 2. Geração para o frontend

- [ ] 2.1 Criar `scripts/sync_regions.py` que gera `Explant/regions.js`
- [ ] 2.2 Implementar `--check` que falha quando o arquivo gerado estiver desatualizado
- [ ] 2.3 Remover a lista embutida de `app.js` e incluir `regions.js` em `index.html` antes de `app.js`

## 3. Documentação

- [ ] 3.1 Corrigir README: "21 regions" e nomes iguais aos da API
- [ ] 3.2 Documentar o fluxo para adicionar uma região

## 4. Verificação

- [ ] 4.1 Conferir que o seletor exibe as 21 opções e a região 60 pré-selecionada
- [ ] 4.2 Alterar um nome só no JSON e confirmar que `--check` falha
