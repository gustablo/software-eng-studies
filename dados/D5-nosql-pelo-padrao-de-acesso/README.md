# Treino D5: NoSQL pelo padrão de acesso

**Status:** não iniciado
**Vem depois da:** etapa 10
**Duração:** 30 a 45 minutos

## A situação

Um app de reservas de quadras esportivas: quadras, horários, reservas e jogadores. O time decidiu usar DynamoDB e depois quer comparar com Cassandra. Você modela a partir das consultas, não das entidades.

## O que você treina

Modelar pelas queries (access patterns primeiro), partition key e sort key, single-table design, GSI e LSI, itens duplicados de propósito, chave composta (`QUADRA#12`, `DATA#2026-12-11`), escrita condicional para evitar reserva dupla, partição quente, modelo de tabela-por-query do Cassandra, o que fica difícil (joins, consultas novas, relatórios).

## Banco em foco

DynamoDB e Cassandra (comparando com Postgres)

## Reviravolta sugerida

O produto pede uma consulta nova que o modelo não previu: todas as reservas canceladas do mês, de todas as quadras.

## Tópicos do roadmap.sh

NoSQL, Key-value stores, Wide-column stores, DynamoDB, Cassandra

## Leitura

- **Essencial:** *The DynamoDB Book* (Alex DeBrie), sobre modelar pelo padrão de acesso.
- **Essencial:** *Designing Data-Intensive Applications* (Kleppmann e Riccomini, 2ª ed., 2026), capítulos de modelos de dados e de particionamento.
- **Aprofundar:** *MongoDB: The Definitive Guide* (3ª ed.) ou *Cassandra: The Definitive Guide* (3ª ed.), conforme o banco do treino.

## Tentativas

| # | Data | Nota | Resultado | Pasta |
|---|------|------|-----------|-------|
