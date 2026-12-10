# Tasks

## 1. Proxy

- [ ] 1.1 Repassar status e corpo de `HTTPError` da Lambda com cabeçalhos CORS
- [ ] 1.2 Responder 502 em falha de conexão/timeout com a Lambda e 500 só para erros internos do proxy
- [ ] 1.3 Aumentar timeout do repasse para 300 s

## 2. Cliente

- [ ] 2.1 Marcar resultado de fallback como demonstração e exibir selo "Dados de demonstração"
- [ ] 2.2 Não atualizar melhor score nem conquistas com dados de demonstração
- [ ] 2.3 Fazer a calibração da fazenda devolver o resumo da temporada em vez de escrever no status
- [ ] 2.4 Compor a mensagem final com aviso, dicas e temporada

## 3. Página de teste

- [ ] 3.1 Remover cabeçalho `Access-Control-Allow-Origin` da requisição em test-api.html

## 4. Verificação

- [ ] 4.1 Com proxy rodando, simular região 99 via curl em /api-proxy e confirmar 400 sem novas tentativas no cliente
- [ ] 4.2 Com proxy parado, rodar simulação e confirmar selo de demonstração e progresso inalterado
