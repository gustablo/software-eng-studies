# Entrevista C2: pleno

**Status:** não iniciada
**Vem depois de:** missão M5 (fecha o bloco do pleno)

## O formato

75 minutos numa vaga de dev back-end pleno. Mesmo formato, um nível acima, com um mini system design e um trecho de code review.

| Bloco | Tempo | O que acontece |
|-------|-------|----------------|
| Apresentação | 5 min | Pitch e o projeto do qual você mais se orgulha, com o seu papel exato nele. |
| Conceitos e stack | 15 min | As clássicas do júnior, agora com mais profundidade, e as de escala: vertical vs horizontal, elasticidade e autoscaling, load balancer de camada 4 vs 7 e seus algoritmos. Uma é obrigatória e tem pegadinha: "um e-commerce recebe 50 vezes mais acessos só na Black Friday; como você escala?" (escalar de vez para o pico é desperdício; o certo é elasticidade). Depois, cache e invalidação, filas e idempotência, índices e isolamento, autenticação. Cada resposta leva um "e por quê?". |
| Live coding | 25 min | 1 problema médio, no nível da O9. |
| Mini system design | 20 min | Um sistema parecido com um que você já desenhou, em outro contexto, com foco em trade-offs. |
| Comportamental | 10 min | Um conflito técnico com um colega e uma falha em produção da qual você participou. |
| Suas perguntas | 5 min | Perguntas sobre o time, o processo e os desafios técnicos. |

## O que o entrevistador procura

Autonomia: entregar uma feature de ponta a ponta, defender escolhas técnicas, enxergar falhas e operação, e já começar a pensar em sistema e não só em código.

O que se espera de cada nível está em [referencias/niveis-junior-pleno-senior.md](../../referencias/niveis-junior-pleno-senior.md).

## Antes de começar

- Atualize o [banco de histórias](../../historias-star.md): a entrevista comportamental puxa de lá.
- Tenha à mão o seu pitch de 2 minutos.

## Leitura

- **Essencial:** *Beyond Cracking the Coding Interview* (McDowell, Mroczka, Lerner e Mamano, 2025), as partes sobre o dia da entrevista, comportamental e negociação.
- **Essencial:** *The Software Engineer's Guidebook* (Gergely Orosz, 2023), os capítulos do nível desta entrevista.
- **Para o system design:** *System Design Interview*, volumes 1 e 2 (Alex Xu), capítulo 3 do volume 1 (o roteiro da entrevista).

## Tentativas

| # | Data | Nota | Resultado | Pasta |
|---|------|------|-----------|-------|
