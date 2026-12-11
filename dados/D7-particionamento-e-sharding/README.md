# Treino D7: Particionamento, sharding e multi-tenant

**Status:** não iniciado
**Vem depois da:** missão M6
**Duração:** 30 a 45 minutos

## A situação

Um SaaS de gestão para 50 mil empresas, de padarias com 2 usuários a redes com 20 mil. O banco único está no limite. Você decide como dividir os dados.

## O que você treina

Particionamento de tabela no Postgres (por data, por lista, por hash), sharding entre servidores, escolher a shard key, tenant grande demais (hot tenant), queries que cruzam shards, os 3 modelos multi-tenant (banco por cliente, schema por cliente, coluna `tenant_id`), row-level security, resharding e consistent hashing, Citus / Vitess como ferramentas.

## Banco em foco

Postgres (com Citus ou sharding na aplicação)

## Reviravolta sugerida

Um cliente enorme exige que os dados dele fiquem num banco separado, na Europa.

## Tópicos do roadmap.sh

Sharding, Partitioning, Consistent hashing, Multi-tenancy

## Tentativas

| # | Data | Nota | Resultado | Pasta |
|---|------|------|-----------|-------|
