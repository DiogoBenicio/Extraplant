# lambda-deployment Specification

## Purpose

Estabelece como o backend é empacotado e implantado na AWS, de forma reprodutível e compatível com o nível gratuito.

## Requirements

### Requirement: Imagem de contêiner
O backend SHALL ser empacotado como imagem de contêiner baseada em `public.ecr.aws/lambda/python:3.11`, para a plataforma linux/amd64, instalando as dependências fixadas em requirements.txt e usando `lambda_function.lambda_handler` como handler.

#### Scenario: Build da imagem
- **WHEN** a imagem é construída com `docker buildx build --platform linux/amd64 --provenance=false --sbom=false`
- **THEN** a imagem resultante pode ser enviada ao ECR e usada por uma função Lambda do tipo Image

### Requirement: Versões de dependências
As dependências SHALL ser: aquacrop==3.0.11, requests==2.31.0, numpy==1.23.5 e pandas>=2.0.0, preferindo wheels binários na instalação.

#### Scenario: Atualização de dependência
- **WHEN** uma versão de dependência é alterada
- **THEN** a mudança é registrada em requirements.txt e validada com uma simulação de referência antes da implantação

### Requirement: Configuração da função
A função Lambda SHALL ser criada em us-east-1 com timeout de 300 segundos e 1024 MB de memória, exposta por Function URL com `auth-type NONE` e CORS (origens `*`, método POST, cabeçalho content-type).

#### Scenario: Simulação longa
- **WHEN** uma simulação diária de um ano completo leva mais de 30 segundos
- **THEN** a função conclui dentro do limite de 300 segundos sem ser interrompida
