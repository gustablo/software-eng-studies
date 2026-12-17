# Oficina O7: Concorrência, paralelismo e race conditions

**Status:** não iniciada
**Vem depois de:** oficina O6
**Formato:** código de verdade, na linguagem que você usa no trabalho

## O desafio

Começa com dois cenários que caem em entrevista, e você mede os dois de verdade:

1. **Comparador de preços:** a busca chama 3 lojas, e cada API leva 2 segundos. Feito em sequência, demora 6 segundos. Por que dá para cair para 2 segundos mesmo com um único núcleo? (I/O bound: o processador fica esperando a rede; com chamadas assíncronas ou concorrentes as esperas se sobrepõem.)
2. **Conversor de vídeo:** um vídeo precisa sair em 480p, 720p e 1080p, e o servidor tem 1 núcleo. O truque do cenário 1 adianta? (Não: é CPU bound, o processador não fica esperando nada. Só paralelismo de verdade, com vários núcleos ou várias máquinas, reduz o tempo.)

Depois, o bug clássico: um contador de curtidas em memória perde votos quando muita gente curte ao mesmo tempo, e um worker que processa pedidos em paralelo às vezes trava para sempre. Você reproduz os dois bugs com um teste de carga simples, explica por que acontecem e corrige de três jeitos diferentes, comparando os trade-offs. O lado do banco (locks e isolamento) fica para o treino D3, logo depois.

## Conceitos novos

Como o processador executa um programa (núcleos, escalonador do sistema operacional, troca de contexto), concorrência vs paralelismo (lidar com várias coisas ao mesmo tempo vs fazer várias coisas ao mesmo tempo), síncrono vs assíncrono, bloqueante vs não bloqueante, CPU bound vs I/O bound, processo vs thread, condição de corrida, seção crítica, mutex e lock, operações atômicas, deadlock e como evitar, threads vs async/await e event loop (quando cada um serve, I/O vs CPU), pools de threads e de conexões, operações atômicas no Redis (`INCR`), por que "ler, somar e gravar" quebra, e por que um lock em memória não protege nada quando existem vários servidores.

## Reusa

O teste de carga e os testes da O5.

## Entregável

A medição dos dois cenários (tempo em sequência, com async e com paralelismo, e por que o resultado muda em cada caso), os testes que reproduzem os bugs, as três correções e uma tabela comparando desempenho, complexidade e o que acontece com vários servidores.

## Tópicos do roadmap.sh

Concurrency, Parallelism, Processes and threads, Threads, Locks, Race conditions, Async (bloco de fundamentos do Backend); Transactions

## Leitura

- **Comece por aqui (grátis, em português):** Akitando #43 e #44, "Concorrência e Paralelismo" partes 1 e 2. Depois, a palestra "Concurrency is not Parallelism" (Rob Pike). Os links estão em [livros.md](../../referencias/livros.md#grátis-e-em-português-os-temas-do-vídeo).
- **Essencial:** *Operating Systems: Three Easy Pieces* (Arpaci-Dusseau), os capítulos 4 a 7 (processos, troca de contexto e escalonamento) e a parte de concorrência (capítulos 26 a 32). Grátis em ostep.org.
- **Essencial:** *Designing Data-Intensive Applications*, o capítulo de transações (anomalias de concorrência, lost update, write skew).
- **Aprofundar:** *Seven Concurrency Models in Seven Weeks* (Paul Butcher).
- **Aprofundar:** *Java Concurrency in Practice* (Brian Goetz), se você usa a JVM. Os conceitos valem para qualquer linguagem.

## Tentativas

| # | Data | Nota | Resultado | Pasta |
|---|------|------|-----------|-------|
