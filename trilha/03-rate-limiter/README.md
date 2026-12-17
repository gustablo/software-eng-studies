# Etapa 03: Rate limiter de API

**Status:** não iniciada

## Conceitos novos

Algoritmos (token bucket, sliding window), throttling, estado compartilhado entre servidores, load balancer (camada 4 vs 7, algoritmos), reverse proxy, API gateway.

## Reusa de etapas anteriores

Redis, estimativas.

## Foco de produto

O impacto de bloquear um cliente pagante; limites por plano.

## Tópicos do roadmap.sh

Throttling, Load balancers, Layer 4/7 load balancing, LB vs reverse proxy, Gateway routing/offloading

## Leitura

- **Essencial:** *System Design Interview*, vol. 1 (Alex Xu), capítulo 4 (rate limiter).
- **Grátis:** "Scaling your API with rate limiters" (blog da Stripe) e a documentação do NGINX sobre limitação de requisições.
- **Aprofundar:** *Web Scalability for Startup Engineers*, capítulo da camada de front-end (load balancers e proxies).

## Tentativas

| # | Data | Nota | Resultado | Pasta |
|---|------|------|-----------|-------|
