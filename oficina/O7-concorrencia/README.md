# Oficina O7: Concorrência na prática

**Status:** não iniciada
**Vem depois de:** oficina O6
**Formato:** código de verdade, na linguagem que você usa no trabalho

## O desafio

Um contador de curtidas perde votos quando muita gente curte ao mesmo tempo, e um sistema de estoque vende o mesmo produto duas vezes. Você reproduz os dois bugs com um teste de carga simples, explica por que acontecem e corrige de três jeitos diferentes, comparando os trade-offs.

## Conceitos novos

Processo vs thread, condição de corrida, seção crítica, mutex e lock, operações atômicas, deadlock e como evitar, threads vs async/await e event loop (quando cada um serve, I/O vs CPU), pools de threads e de conexões, lock no banco (pessimista com `SELECT ... FOR UPDATE` vs otimista com coluna de versão), operações atômicas no Redis (`INCR`), por que "ler, somar e gravar" quebra.

## Reusa

Transações e isolamento (O2).

## Entregável

Os testes que reproduzem os bugs, as três correções e uma tabela comparando desempenho, complexidade e o que acontece com vários servidores.

## Tópicos do roadmap.sh

Concurrency, Threads, Locks, Race conditions, Async (bloco de fundamentos do Backend); Transactions

## Leitura

- **Essencial:** *Operating Systems: Three Easy Pieces* (Arpaci-Dusseau), a parte de concorrência (capítulos 26 a 32). Grátis em ostep.org.
- **Essencial:** *Designing Data-Intensive Applications*, o capítulo de transações (anomalias de concorrência, lost update, write skew).
- **Aprofundar:** *Seven Concurrency Models in Seven Weeks* (Paul Butcher).
- **Aprofundar:** *Java Concurrency in Practice* (Brian Goetz), se você usa a JVM. Os conceitos valem para qualquer linguagem.

## Tentativas

| # | Data | Nota | Resultado | Pasta |
|---|------|------|-----------|-------|
