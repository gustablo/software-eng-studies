# Treino D3: Transações e concorrência

**Status:** não iniciado
**Vem depois da:** missão M1
**Duração:** 30 a 45 minutos

## A situação

Um app de carteira digital: usuários têm saldo, fazem transferências entre si e compram com o saldo. Duas requisições podem chegar ao mesmo tempo para a mesma conta.

## O que você treina

ACID de verdade, uma pergunta por letra (é assim que cai em entrevista):

| Letra | A pergunta | O que responde |
|-------|------------|----------------|
| Atomicidade | A compra grava em 3 tabelas e falha no meio. O que fica no banco? | Tudo ou nada: `BEGIN`, `COMMIT`, `ROLLBACK`, e o perigo do autocommit |
| Consistência | O que impede o estoque de ficar negativo? | Restrições (`CHECK`, FK, `UNIQUE`) e regras que a transação não pode quebrar |
| Isolamento | Duas pessoas compram o último ingresso no mesmo instante. Quem leva? | Níveis de isolamento e locks |
| Durabilidade | A compra foi confirmada e a energia caiu. Ela continua lá? | O log de escrita antecipada (WAL), `fsync` e o que "confirmado" garante |

Depois, as anomalias (dirty read, lost update, non-repeatable read, phantom, write skew), níveis de isolamento (read committed, repeatable read, serializable) e o que cada banco usa por padrão, `SELECT ... FOR UPDATE`, lock otimista com coluna de versão, UPDATE condicional (`WHERE saldo >= valor`), deadlock e ordem de locks, restrição UNIQUE e CHECK como última linha de defesa.

## Banco em foco

Postgres (e como seria no MySQL)

## Reviravolta sugerida

Agora a transferência também chama um serviço externo antifraude que demora 2 segundos.

## Tópicos do roadmap.sh

ACID, Transactions, Isolation levels, Locking, Write-ahead log

## Leitura

- **Comece por aqui (grátis, em português):** "Bancos de dados ACID explicados" (freeCodeCamp), link em [livros.md](../../referencias/livros.md#grátis-e-em-português-os-temas-do-vídeo).
- **Essencial:** *Designing Data-Intensive Applications* (Kleppmann e Riccomini, 2ª ed., 2026; em português, *Projetando Aplicações com Uso Intensivo de Dados*, Novatec), capítulo de transações (anomalias, níveis de isolamento, write skew).
- **Grátis:** Documentação do Postgres: "Transaction Isolation", "Explicit Locking" e "Reliability and the Write-Ahead Log".

## Tentativas

| # | Data | Nota | Resultado | Pasta |
|---|------|------|-----------|-------|
