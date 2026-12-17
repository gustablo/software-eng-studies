# Entrevista C3: sênior

**Status:** não iniciada
**Vem depois de:** treino D9 (logo antes do chefe final)

## O formato

Um ciclo completo numa vaga sênior, que pode ser feito em duas sessões: uma rodada de system design de 45 minutos, uma de arquitetura distribuída, uma de coding com IA liberada e uma comportamental de liderança.

| Bloco | Tempo | O que acontece |
|-------|-------|----------------|
| System design | 45 min | Um problema aberto e ambíguo, do tipo que mais cai: um YouTube, um Google Drive, um Ticketmaster ou um encurtador de URL em escala (o mentor escolhe um que você já desenhou na jornada, com outra reviravolta). Você conduz: requisitos, estimativas, desenho, aprofundamento em 2 pontos escolhidos pelo entrevistador, falhas, custo e evolução. |
| Arquitetura distribuída | 20 min | Duas conversas obrigatórias. Uma compra passa por pedido, pagamento e estoque, cada um no seu serviço: como garantir que tudo ou nada aconteça? (saga, orquestração vs coreografia, compensação; E15). E: o sistema é um monolito de 10 anos, como você migra para microsserviços sem parar o negócio? (strangler fig, bounded contexts do DDD, onde a IA ajuda; E12, M6). |
| Coding com IA liberada | 30 min | Uma tarefa realista numa base de código pequena, podendo usar IA. Avalia como você especifica, verifica e explica o que aceitou. |
| Comportamental de liderança | 30 min | Influenciar sem autoridade, discordar de uma decisão, mentorar alguém, lidar com um projeto atrasado, um trade-off entre prazo e qualidade. |
| Deep dive no seu projeto | 15 min | O entrevistador escava um projeto seu até achar o limite do que você sabe. |
| Suas perguntas | 5 min | Perguntas de quem vai ajudar a decidir rumos. |

## O que o entrevistador procura

Escopo e julgamento: lidar com ambiguidade, escolher o que importa, pensar em falhas, custo e pessoas, e multiplicar o time. A pergunta de fundo é: "eu confiaria um projeto inteiro a essa pessoa?".

O que se espera de cada nível está em [referencias/niveis-junior-pleno-senior.md](../../referencias/niveis-junior-pleno-senior.md).

## Antes de começar

- Atualize o [banco de histórias](../../historias-star.md): a entrevista comportamental puxa de lá.
- Tenha à mão o seu pitch de 2 minutos.

## Leitura

- **Essencial:** *Beyond Cracking the Coding Interview* (McDowell, Mroczka, Lerner e Mamano, 2025), as partes sobre o dia da entrevista, comportamental e negociação.
- **Essencial:** *The Software Engineer's Guidebook* (Gergely Orosz, 2023), os capítulos do nível desta entrevista.
- **Para o system design:** *System Design Interview*, volumes 1 e 2 (Alex Xu), capítulo 3 do volume 1 (o roteiro da entrevista).
- **Para a arquitetura distribuída:** *Monolith to Microservices* (Sam Newman; em português, *Migrando Sistemas Monolíticos para Microsserviços*) e *Microservices Patterns* (Chris Richardson), o capítulo de sagas.

## Tentativas

| # | Data | Nota | Resultado | Pasta |
|---|------|------|-----------|-------|
