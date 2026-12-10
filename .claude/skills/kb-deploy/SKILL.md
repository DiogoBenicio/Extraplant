---
name: kb-deploy
description: Comandos de build e deploy da Lambda (Docker, ECR, Function URL) e detalhes do proxy local fora das specs lambda-deployment e cors-proxy.
---

# Deploy e proxy (operação)

Fontes: `git branch` (fluxo informado pelo usuário), `openspec/specs/lambda-deployment/spec.md` e `cors-proxy/spec.md` (**donas** do comportamento), `proj-lambda/Dockerfile`, `README.md` (Deployment), `explant-web/proxy.py`

## Imagem
- O Dockerfile copia **só** `requirements.txt`, `lambda_function.py` e `regions.json`. Arquivo novo usado em runtime exige `COPY` e leitura relativa a `__file__`.
- Build: `docker buildx build --platform linux/amd64 --provenance=false --sbom=false --load -t aquacrop-lambda:latest proj-lambda` (amd64 obrigatório; sem provenance/SBOM porque a Lambda rejeita o manifesto).

## AWS (us-east-1) — **dono** dos limites da função
- ECR: `aws ecr get-login-password | docker login ...`, depois `docker tag` e `docker push <conta>.dkr.ecr.us-east-1.amazonaws.com/aquacrop-lambda:latest`.
- Função `aquacrop-api`: imagem, **timeout 300 s, memória 1024 MB**, role `lambda-execution-role`.
- Atualizar: `aws lambda update-function-code --function-name aquacrop-api --image-uri <uri@digest>`.
- Function URL: `auth-type NONE`, CORS `*`/POST/content-type. A URL está em `README.md` e `proxy.py:33`.
- Sem CI/CD nem IaC: deploy manual.

## Repositório
- Branches: `develop` = integração (trabalho do dia a dia), `main` = produção. Push direto em `main` só com pedido explícito.

## Proxy local (`explant-web/proxy.py`)
- `urlopen` com timeout de 300 s (cadeia em `kb-architecture`).
- Erro HTTP da Lambda: repassa status, corpo e `Content-Type` do upstream com CORS; falha de conexão/timeout → 502; erro interno do proxy → 500.
- `socketserver.TCPServer` atende uma conexão por vez: simulação longa bloqueia a página (sugestão: `ThreadingTCPServer`).
- Serve todo o diretório atual: só em localhost (ver `kb-security`).
