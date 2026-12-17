# Oficina O11: Do código à produção

**Status:** não iniciada
**Vem depois de:** etapa 09
**Formato:** código de verdade, na linguagem que você usa no trabalho

## O desafio

A API que você vem construindo nas oficinas precisa ir para produção de verdade. Você empacota em container, sobe com banco e Redis via Docker Compose, monta um pipeline de CI que barra código quebrado e instrumenta a aplicação para que, quando der problema às 3h, alguém consiga descobrir o quê.

## Conceitos novos

Dockerfile (camadas, cache de build, imagem pequena, usuário não root), Docker Compose, twelve-factor app na prática (configuração por variável de ambiente, logs em stdout, processos sem estado), pipeline de CI (lint, testes, build da imagem), migrations no deploy sem derrubar nada, health check e readiness, logs estruturados, métricas (RED e USE), tracing distribuído com OpenTelemetry, noções de Kubernetes (pod, deployment, service) e de infraestrutura como código.

## Reusa

Containers e twelve-factor (E09), observabilidade (E05 e M2), testes (O5).

## Entregável

O Dockerfile, o compose, o arquivo do pipeline e um print de um trace ou dashboard mostrando uma requisição de ponta a ponta.

## Tópicos do roadmap.sh

Containers, Docker, Kubernetes, CI/CD, Twelve-factor apps, Infrastructure as code, Monitoring, Instrumentation, Observability, Telemetry

## Leitura

- **Essencial:** *Docker Deep Dive* (Nigel Poulton), curto e atualizado com frequência.
- **Essencial:** *Observability Engineering* (Majors, Fong-Jones e Miranda), capítulos 1 a 7.
- **Essencial:** The Twelve-Factor App (12factor.net/pt_br), grátis e em português.
- **Aprofundar:** *Continuous Delivery* (Humble e Farley) e *Accelerate* (Forsgren, Humble e Kim), sobre por que entrega frequente e segura importa.
- **Aprofundar:** *Kubernetes Up & Running* (Burns, Beda, Hightower e Evenson, 3ª ed.).

## Tentativas

| # | Data | Nota | Resultado | Pasta |
|---|------|------|-----------|-------|
