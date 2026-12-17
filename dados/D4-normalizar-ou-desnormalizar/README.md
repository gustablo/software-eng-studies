# Treino D4: Normalizar ou desnormalizar

**Status:** não iniciado
**Vem depois da:** etapa 07
**Duração:** 30 a 45 minutos

## A situação

Um fórum tipo Reddit: comunidades, posts, comentários aninhados, votos. A home mostra cada post com autor, comunidade, total de votos e total de comentários, e está lenta.

## O que você treina

Quando desnormalizar (colunas de contagem, dados copiados), como manter a cópia consistente (trigger, na aplicação, por evento), materialized view e refresh, árvore de comentários (adjacency list, path / ltree, closure table), JSONB vs colunas, o problema N+1 visto pelo banco.

## Banco em foco

Postgres

## Reviravolta sugerida

O post mais votado da semana recebe 5 mil votos por minuto e a linha dele vira gargalo.

## Tópicos do roadmap.sh

Normalization vs Denormalization, Materialized views, Data modeling

## Leitura

- **Essencial:** *Designing Data-Intensive Applications* (Kleppmann e Riccomini, 2ª ed., 2026), capítulos de modelos de dados e de dados derivados.
- **Aprofundar:** *SQL Antipatterns, Vol. 1* (Bill Karwin).

## Tentativas

| # | Data | Nota | Resultado | Pasta |
|---|------|------|-----------|-------|
