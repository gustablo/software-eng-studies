# Treino D3: Transações e concorrência

**Status:** não iniciado
**Vem depois da:** missão M1
**Duração:** 30 a 45 minutos

## A situação

Um app de carteira digital: usuários têm saldo, fazem transferências entre si e compram com o saldo. Duas requisições podem chegar ao mesmo tempo para a mesma conta.

## O que você treina

ACID de verdade, as anomalias (dirty read, lost update, non-repeatable read, phantom, write skew), níveis de isolamento (read committed, repeatable read, serializable) e o que cada banco usa por padrão, `SELECT ... FOR UPDATE`, lock otimista com coluna de versão, UPDATE condicional (`WHERE saldo >= valor`), deadlock e ordem de locks, restrição UNIQUE e CHECK como última linha de defesa.

## Banco em foco

Postgres (e como seria no MySQL)

## Reviravolta sugerida

Agora a transferência também chama um serviço externo antifraude que demora 2 segundos.

## Tópicos do roadmap.sh

ACID, Transactions, Isolation levels, Locking

## Leitura

- **Essencial:** *Designing Data-Intensive Applications* (Kleppmann e Riccomini, 2ª ed., 2026), capítulo de transações (anomalias, níveis de isolamento, write skew).
- **Grátis:** Documentação do Postgres: "Transaction Isolation" e "Explicit Locking".

## Tentativas

| # | Data | Nota | Resultado | Pasta |
|---|------|------|-----------|-------|
