# Etapa 05: Sistema de notificações (push, e-mail, SMS)

**Status:** não iniciada

## Conceitos novos

Filas e message brokers (RabbitMQ, Kafka), pub/sub, competing consumers, background jobs, retries com backoff, retry storm, idempotência, dead-letter queue, backpressure, observabilidade (logs, métricas, traces, alertas).

## Reusa de etapas anteriores

Rate limit, consistência eventual.

## Foco de produto

Fadiga de notificação, preferências e opt-out.

## Tópicos do roadmap.sh

Message queues, Task queues, Publisher/Subscriber, Competing consumers, Background jobs, Retry, Retry storm, Back pressure, Idempotent operations, Monitoring, Instrumentation, Observability

## Leitura

- **Essencial:** *System Design Interview*, vol. 1 (Alex Xu), capítulo 10 (sistema de notificações).
- **Essencial:** *Release It!* (Michael Nygard, 2ª ed.), capítulos sobre padrões de estabilidade (timeouts, retries, circuit breaker).
- **Aprofundar:** *Enterprise Integration Patterns* (Hohpe e Woolf), para o vocabulário de mensageria; *Kafka: The Definitive Guide* (2ª ed.).
- **Aprofundar:** *Observability Engineering* (Majors, Fong-Jones e Miranda).

## Tentativas

| # | Data | Nota | Resultado | Pasta |
|---|------|------|-----------|-------|
