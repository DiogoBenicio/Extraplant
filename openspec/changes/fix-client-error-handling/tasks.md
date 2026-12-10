# Tasks

## 1. Proxy

- [x] 1.1 [frontend] Repassar status e corpo de `HTTPError` da Lambda com cabeçalhos CORS
- [x] 1.2 [frontend] Responder 502 em falha de conexão/timeout com a Lambda e 500 só para erros internos do proxy
- [x] 1.3 [frontend] Aumentar timeout do repasse para 300 s

## 2. Cliente

- [x] 2.1 [frontend] Marcar resultado de fallback como demonstração e exibir selo "Dados de demonstração"
- [x] 2.2 [frontend] Não atualizar melhor score nem conquistas com dados de demonstração
- [x] 2.3 [frontend] Fazer a calibração da fazenda devolver o resumo da temporada em vez de escrever no status
- [x] 2.4 [frontend] Compor a mensagem final com aviso, dicas e temporada

## 3. Página de teste

- [x] 3.1 [frontend] Remover cabeçalho `Access-Control-Allow-Origin` da requisição em test-api.html

## 4. Verificação

- [ ] 4.1 [testes] Com proxy rodando, simular região 99 via curl em /api-proxy e confirmar 400 sem novas tentativas no cliente
- [ ] 4.2 [testes] Com proxy parado, rodar simulação e confirmar selo de demonstração e progresso inalterado

## 5. Atualizar micro skills

- [x] 5.1 [docs] knowledge-curator no modo retro atualiza as kb-* e o mapa do CLAUDE.md afetados pela change e pelas lacunas registradas; verificar com .claude/scripts/check-agent-system.sh com código 0

## Lacunas de contexto

- Revisão achou bug pré-existente que impedia o cenário 4.1: o `throw` de erro HTTP dentro do `try` caía no `catch` e um 400 era repetido 3 vezes como "Falha de rede". Corrigido com `noRetry` (verificado no Node: 400 → 1 chamada; 503 → 4).
- Proxy passou a repassar o `Content-Type` do upstream.
- Decisão pendente: hoje qualquer falha final (inclusive 400 de validação) cai nos dados de demonstração; a spec não define o caso 4xx. Sugestão: 4xx mostrar o erro sem demonstração (exige atualizar a spec simulation-client).
- Pendente (defer): proxy com `TCPServer` atende uma conexão por vez; com timeout de 300 s uma simulação longa bloqueia a página (sugestão: `ThreadingTCPServer`).
- 4.1 depende da Lambda implantada com a nova imagem (hoje a região 99 devolve 502 do runtime); 4.2 precisa de navegador.
