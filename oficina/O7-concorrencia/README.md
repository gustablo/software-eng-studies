# Oficina O7: Concorrência na prática

**Status:** não iniciada
**Vem depois de:** oficina O6
**Formato:** código de verdade, na linguagem que você usa no trabalho

## O desafio

Um contador de curtidas em memória perde votos quando muita gente curte ao mesmo tempo, e um worker que processa pedidos em paralelo às vezes trava para sempre. Você reproduz os dois bugs com um teste de carga simples, explica por que acontecem e corrige de três jeitos diferentes, comparando os trade-offs. O lado do banco (locks e isolamento) fica para o treino D3, logo depois.

## Conceitos novos

Processo vs thread, condição de corrida, seção crítica, mutex e lock, operações atômicas, deadlock e como evitar, threads vs async/await e event loop (quando cada um serve, I/O vs CPU), pools de threads e de conexões, operações atômicas no Redis (`INCR`), por que "ler, somar e gravar" quebra, e por que um lock em memória não protege nada quando existem vários servidores.

## Reusa

O teste de carga e os testes da O5.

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
