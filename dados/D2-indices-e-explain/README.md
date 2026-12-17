# Treino D2: Índices e plano de execução

**Status:** não iniciado
**Vem depois da:** etapa 03
**Duração:** 30 a 45 minutos

## A situação

O app de agendamento de uma rede de clínicas está lento. O mentor entrega o schema, o volume de cada tabela e as 5 queries mais lentas. Sua missão é deixar tudo rápido sem travar as escritas.

## O que você treina

B-tree e como ele acelera a busca, índice composto e a ordem das colunas, índice que cobre a query (covering / INCLUDE), índice parcial, seletividade, custo do índice na escrita, ler um `EXPLAIN ANALYZE` (Seq Scan, Index Scan, Index Only Scan, Bitmap, Nested Loop, Hash Join), paginação por OFFSET vs por cursor.

## Banco em foco

Postgres

## Reviravolta sugerida

Uma das queries passa a filtrar por um campo de texto com `LIKE '%termo%'`.

## Tópicos do roadmap.sh

Database indexes, SQL tuning, Query optimization

## Leitura

- **Essencial:** *SQL Performance Explained* (Markus Winand), grátis em use-the-index-luke.com. Capítulos 1 a 3.
- **Aprofundar:** *Designing Data-Intensive Applications* (Kleppmann e Riccomini, 2ª ed., 2026), capítulo de armazenamento e recuperação (B-tree vs LSM).

## Tentativas

| # | Data | Nota | Resultado | Pasta |
|---|------|------|-----------|-------|
