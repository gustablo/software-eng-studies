# Treino D8: Dados analíticos e histórico

**Status:** não iniciado
**Vem depois da:** etapa 16
**Duração:** 30 a 45 minutos

## A situação

Uma rede de academias quer um painel: check-ins por unidade e por hora, receita por plano, cancelamentos por mês. Hoje rodam essas queries no banco de produção e ele cai toda segunda de manhã.

## O que você treina

OLTP vs OLAP, banco colunar vs por linha, star schema (fatos e dimensões), granularidade da tabela fato, histórico de dimensão (SCD tipo 2: o aluno mudou de plano), tabela de auditoria e soft delete, levar os dados de produção para o analítico (CDC, ETL vs ELT), ClickHouse, BigQuery e réplica de leitura como alternativas.

## Banco em foco

ClickHouse ou BigQuery (comparando com uma réplica do Postgres)

## Reviravolta sugerida

O jurídico pede para apagar todos os dados de um aluno (LGPD), inclusive do analítico.

## Tópicos do roadmap.sh

OLAP, Data warehouse, Star schema, Column-oriented databases, CDC

## Leitura

- **Essencial:** *Fundamentals of Data Engineering* (Reis e Housley).
- **Aprofundar:** *The Data Warehouse Toolkit* (Kimball e Ross, 3ª ed.), modelagem dimensional.
- **Aprofundar:** *Designing Data-Intensive Applications* (Kleppmann e Riccomini, 2ª ed., 2026), capítulos de processamento em lote e de streams.

## Tentativas

| # | Data | Nota | Resultado | Pasta |
|---|------|------|-----------|-------|
