# Etapa 14: Venda de ingressos com pico (tipo Ticketmaster)

**Status:** não iniciada

## Conceitos novos

Concorrência, locks otimistas vs pessimistas, reservas temporárias, fila virtual (queue-based load leveling), proteção contra bots, antipadrões de performance (banco sobrecarregado, noisy neighbor).

## Reusa de etapas anteriores

Rate limit, cache, filas, elasticidade e autoscaling (E09), transações e locks do treino D3 (agora sob pico e com vários servidores).

## Foco de produto

Justiça para o fã, combate a cambistas e bots.

## Tópicos do roadmap.sh

Queue-based load leveling, Priority queue, Busy database, Noisy neighbor, Performance antipatterns, Transactions

## Leitura

- **Essencial:** *System Design Interview*, vol. 2 (Alex Xu e Sahn Lam), capítulo 7 (reserva de hotel: concorrência e double booking).
- **Essencial:** *Designing Data-Intensive Applications* (Kleppmann e Riccomini, 2ª ed., 2026; a 1ª ed. de 2017 também serve), capítulo de transações (lost update, write skew, locks).
- **Grátis:** Padrões de nuvem da Microsoft (learn.microsoft.com, "Cloud Design Patterns"): queue-based load leveling, priority queue, throttling.

## Tentativas

| # | Data | Nota | Resultado | Pasta |
|---|------|------|-----------|-------|
