# Oficina O2: SQL na mão: modelagem, consultas e índices

**Status:** não iniciada
**Vem depois de:** etapa 01
**Formato:** código de verdade, na linguagem que você usa no trabalho

## O desafio

Uma loja online pequena (clientes, produtos, pedidos, itens do pedido, pagamentos) está lenta e cheia de dados inconsistentes. Você modela o banco do zero, escreve as consultas que o negócio pede e descobre, com `EXPLAIN`, por que uma delas demora 8 segundos.

## Conceitos novos

Modelagem relacional e normalização (1FN a 3FN), chaves primárias e estrangeiras, constraints, JOINs (inner, left), GROUP BY e HAVING, subqueries e CTEs, window functions, índices (B-tree, compostos, ordem das colunas, índice que cobre a consulta), `EXPLAIN`/`EXPLAIN ANALYZE`, transações e níveis de isolamento (read committed, repeatable read, serializable) e as anomalias que cada um evita, o problema N+1 com ORM, migrations.

## Reusa

Modelagem SQL, índices e ACID (E01).

## Entregável

O script de criação das tabelas, 6 a 8 consultas respondendo perguntas do negócio, o antes e depois do `EXPLAIN` da consulta lenta e uma explicação de qual nível de isolamento você usaria no fechamento de um pedido, e por quê.

## Tópicos do roadmap.sh

Relational databases, SQL, Normalization, Database indexes, Transactions, ACID, N+1 problem, ORMs, Migrations

## Leitura

- **Essencial:** *Use The Index, Luke!* / *SQL Performance Explained* (Markus Winand). Grátis em use-the-index-luke.com.
- **Essencial:** *Designing Data-Intensive Applications* (Kleppmann; a 2ª ed., com Chris Riccomini, saiu em 2026), capítulos de modelo de dados, armazenamento e transações.
- **Aprofundar:** *SQL Antipatterns, Volume 1* (Bill Karwin), para os erros clássicos de modelagem.
- **Aprofundar:** *Learning SQL* (Alan Beaulieu), se precisar de base de sintaxe.

## Tentativas

| # | Data | Nota | Resultado | Pasta |
|---|------|------|-----------|-------|
