# Missão M5: Migrar o banco sem parar o sistema

**Status:** não iniciada
**Vem depois da:** etapa 10
**Sistema base:** Chat em tempo real (etapa 10)

## A situação

O banco do chat não aguenta mais e precisa ser trocado. O app não pode parar nem perder mensagem, e são bilhões de linhas.

## O que você treina

Dupla escrita, backfill, leitura sombra (shadow reads), feature flags, verificação de consistência, plano de rollback, migração em fases.

## Entregável

O plano de migração em fases, com critérios de avanço e de rollback em cada fase.

## Quem o mentor interpreta

O SRE preocupado com risco e o PM que quer saber quando acaba.

## Leitura

- **Grátis:** "Parallel Change" (expand/contract, em martinfowler.com) e "Online migrations at scale" (blog da Stripe).
- **Essencial:** *Designing Data-Intensive Applications* (Kleppmann e Riccomini, 2ª ed., 2026; a 1ª ed. de 2017 também serve), capítulo de codificação e evolução de esquemas.
- **Aprofundar:** *Refactoring Databases* (Ambler e Sadalage).

## Tentativas

| # | Data | Nota | Resultado | Pasta |
|---|------|------|-----------|-------|
