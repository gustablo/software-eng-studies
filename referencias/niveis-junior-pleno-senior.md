# O que as empresas cobram: júnior, pleno e sênior

> Pesquisa feita em 2026-12-17, a partir do vídeo "O que as empresas estão cobrando nas entrevistas pra programador!" (Renato Augusto) e dos roadmaps do roadmap.sh (Backend, System Design, Software Design and Architecture e Software Architect).
>
> A transcrição do vídeo foi conferida item por item: tudo o que ele cobra está na seção "O que o vídeo cobra, nível por nível" e tem lugar na jornada.

## A ideia central

O nível não é medido por anos de experiência nem por quantas tecnologias você conhece. É medido pelo **tamanho do problema que dá para te entregar sem supervisão**:

```
júnior  ──▶ uma tarefa bem definida, com ajuda
pleno   ──▶ uma feature inteira, sozinho, do início à produção
sênior  ──▶ um problema ambíguo, um sistema ou um projeto, levando o time junto
```

Tudo o que as entrevistas cobram é uma forma de testar isso.

## O que o vídeo cobra, nível por nível

O recado do vídeo: as empresas voltaram a cobrar **fundamentos**. Não basta saber usar o framework; é preciso explicar o que acontece por baixo. E cada nível herda tudo o que o anterior cobra, com mais profundidade.

### Júnior: três perguntas clássicas

| Tema | A pergunta que cai | O que precisa saber | Onde a jornada treina |
|------|--------------------|---------------------|-----------------------|
| Redes e HTTP | "O que acontece quando você digita google.com e aperta Enter?" | Arquitetura cliente-servidor, DNS e resolução de nomes, TCP e o 3-way handshake, TCP vs UDP, TLS e certificados digitais, métodos HTTP, headers, status codes | O1 (é o entregável), E01 |
| Processador e concorrência | Dois cenários. **1.** Um comparador de preços chama 3 APIs de 2 s cada: 6 s em sequência; como cair para 2 s? **2.** Converter um vídeo para 480p, 720p e 1080p num servidor de 1 núcleo: o mesmo truque ajuda? | Como o processador funciona, processos e threads, troca de contexto, concorrência vs paralelismo, síncrono vs assíncrono, bloqueante vs não bloqueante, CPU bound vs I/O bound. No 1, é I/O bound: async resolve. No 2, é CPU bound: async não ajuda, só paralelismo com mais núcleos | O7 (mede os dois cenários) |
| Banco e transações | Quatro situações, uma por letra do ACID: a compra que grava em várias tabelas e falha no meio (**A**tomicidade); o estoque que não pode ficar negativo (**C**onsistência); duas pessoas comprando o último ingresso (**I**solamento); a compra confirmada que precisa sobreviver a uma queda de energia (**D**urabilidade) | Transações, ACID, commit, rollback e autocommit, níveis de isolamento | D3 (a tabela das 4 perguntas), E14 |

### Pleno: tudo do júnior, mais fundo, e escala

| Tema | A pergunta que cai | O que precisa saber | Onde a jornada treina |
|------|--------------------|---------------------|-----------------------|
| Escalabilidade | "Como você escala esse sistema?" | Escala vertical vs horizontal, load balancer de camada 4 vs 7 e os algoritmos de balanceamento | E03, E04 |
| A pegadinha | "Um e-commerce recebe 50 vezes mais acessos, mas só na Black Friday. Como você resolve?" | Responder "escala horizontal" não basta: escalar de vez para o pico é pagar o ano inteiro por um dia. O certo é **elasticidade**: autoscaling que cresce no pico e encolhe depois (de preferência agendado antes do evento, porque subir máquina leva tempo) | E09, E14, C2 |

### Sênior: sistemas e arquitetura

| Tema | A pergunta que cai | Onde a jornada treina |
|------|--------------------|-----------------------|
| System design | "Desenhe um YouTube / um Google Drive / um Ticketmaster / um encurtador de URL" | E13, E08, E14, E01 (e todas as outras etapas) |
| Transações distribuídas | "Pedido, pagamento e estoque estão em serviços diferentes. Como garantir que tudo ou nada aconteça?" (não existe `ROLLBACK` entre serviços) | E15: saga, orquestração vs coreografia, compensação; C3 |
| Migração de monolito | "Como você quebraria um monolito em microsserviços sem parar o negócio?" | E12 e M6: strangler fig, bounded contexts do DDD, anti-corruption layer. O vídeo lembra que a IA facilita a migração para quem sabe o que está fazendo: ela acelera o mapeamento e a extração, mas o corte certo continua sendo julgamento |

Livro que o vídeo recomenda: *Migrando Sistemas Monolíticos para Microsserviços* (Sam Newman; o original é *Monolith to Microservices*), leitura essencial da M6.

Material grátis e em português para cada uma dessas perguntas: [livros.md, seção "Grátis e em português"](livros.md#grátis-e-em-português-os-temas-do-vídeo).

O mentor usa essas perguntas nos aquecimentos, nas revisões e, obrigatoriamente, nas entrevistas C1, C2 e C3.

## O que se espera em cada nível

| Dimensão | Júnior | Pleno | Sênior |
|----------|--------|-------|--------|
| **Escopo** | Tarefa definida por outra pessoa | Feature de ponta a ponta | Sistema ou projeto; ajuda a definir o que fazer |
| **Autonomia** | Precisa de direção e revisão frequente | Precisa de direção nas decisões grandes | Dá direção aos outros; sabe quando pedir ajuda e a quem |
| **Código** | Código que funciona, legível, com testes básicos | Código bem estruturado, testável, que outros conseguem manter | Define padrões; enxerga o custo de manutenção de longo prazo |
| **Fundamentos** | HTTP e redes (DNS, TCP, TLS), REST, SQL e ACID, concorrência vs paralelismo, OOP, Git, depuração, estruturas de dados básicas | Tudo do júnior mais fundo, escalabilidade e elasticidade, load balancer, cache, filas, índices, segurança | Sistemas distribuídos, consistência, falhas, desempenho em escala |
| **Design** | Design de uma classe ou endpoint | Design de um serviço e da sua API | System design com trade-offs, evolução e custo |
| **Operação** | Lê logs e reproduz um bug | Coloca em produção, monitora, participa de incidentes | Lidera incidentes, define SLOs, previne a classe inteira de problemas |
| **Comunicação** | Faz boas perguntas, avisa quando trava | Explica decisões técnicas, faz code review útil | Escreve RFCs, convence, discorda bem, traduz técnica para negócio |
| **Produto** | Entende o que a tarefa resolve | Questiona requisitos, propõe alternativas mais simples | Pensa em métrica, custo e valor; diz não a coisas que não valem |
| **Pessoas** | Aprende rápido com feedback | Ajuda juniores | Mentora, multiplica o time, cria contexto para outros decidirem |
| **IA no trabalho** | Usa IA e entende o código que aceita | Usa IA para acelerar, revisa com senso crítico | Define como o time usa IA com segurança; sabe onde ela erra |

### As nuances que mais confundem

- **O título muda de empresa para empresa.** Um "sênior" de uma startup de 10 pessoas pode ser um "pleno" numa big tech, e o contrário também acontece. Olhe o escopo, não o nome do cargo.
- **Sênior não é "pleno que sabe mais coisa".** A diferença principal é julgamento: escolher o que importa, lidar com ambiguidade, enxergar riscos e custos, levar pessoas junto. Dá para saber muita tecnologia e continuar pleno.
- **Profundidade em T.** O esperado é conhecer o básico de tudo (o traço horizontal) e ter profundidade de verdade em uma ou duas áreas (o traço vertical). Quem é raso em tudo trava em entrevista de pleno para cima.
- **"Eu não sei" é uma resposta boa.** Sobretudo de júnior e pleno. O ruim é inventar. A resposta forte é "não sei, mas pensaria assim: ...".
- **Falar enquanto resolve vale tanto quanto resolver.** Live coding e system design avaliam o raciocínio. Uma solução certa feita em silêncio pontua menos do que uma quase certa bem explicada.
- **IA nas entrevistas, em 2026.** Parte das empresas libera IA em algumas rodadas, e a avaliação passou a olhar como você a usa: o que pede, o que confere, o que recusa e se consegue explicar o código que aceitou. Aceitar código gerado sem verificar é uma das formas mais rápidas de reprovar. Pergunte ao recrutador, rodada por rodada, se a IA é permitida.

## As rodadas mais comuns

| Rodada | O que avalia | Júnior | Pleno | Sênior | Onde a jornada treina |
|--------|--------------|:------:|:-----:|:------:|------------------------|
| Triagem com RH | Motivação, comunicação, faixa salarial | ✓ | ✓ | ✓ | [banco de histórias](../historias-star.md) |
| Teste técnico para casa (take-home) | Código, testes, organização, README | ✓ | ✓ | às vezes | O4, O5, O6, O8 |
| Live coding (algoritmos) | Estruturas de dados, Big O, raciocínio em voz alta | ✓ | ✓ | ✓ | O3, O9 |
| Modelagem de dados | Tabelas, queries, índices, escolha de banco | ✓ | ✓ | ✓ | D1 a D9 (D9 é um simulado) |
| Perguntas técnicas | Fundamentos e a sua stack | ✓ | ✓ (mais fundo) | ✓ (casos-limite) | O1, D1 a D3, O7, O10, revisões espaçadas |
| Code review | Ler código alheio, priorizar, comunicar | às vezes | ✓ | ✓ | O13, M1 |
| Coding com IA liberada | Especificar, verificar, explicar | às vezes | ✓ | ✓ | O13, C3 |
| System design | Arquitetura, trade-offs, escala, falhas | raro | ✓ (menor) | ✓ (principal) | E01 a E19 |
| Comportamental / cultura | Histórias reais: conflito, erro, impacto | ✓ | ✓ | ✓ (liderança) | C1 a C3, rodadas de reunião, M4 |
| Deep dive em projeto | Até onde você realmente sabe | às vezes | ✓ | ✓ | C2, C3 |
| Conversa com a liderança | Encaixe, ambição, como você trabalha | ✓ | ✓ | ✓ | [perguntas-coringa.md](../perguntas-coringa.md) |

### O roteiro de cada rodada técnica

**Live coding (UMPIRE, ou o roteiro do *Beyond CtCI*)**

1. Repita o problema com suas palavras e pergunte o que não estiver claro (tamanho da entrada, valores negativos, duplicados, ordem).
2. Faça 2 ou 3 exemplos, incluindo casos-limite.
3. Diga a solução ingênua e a complexidade dela antes de otimizar.
4. Ache o padrão (hash map, dois ponteiros, janela, BFS, heap...).
5. Code falando.
6. Teste na mão com um exemplo e um caso-limite.
7. Diga a complexidade final de tempo e espaço.

**System design**

1. Requisitos funcionais e não funcionais (pergunte, não chute).
2. Estimativas de ordem de grandeza que mudem decisões.
3. API e modelo de dados.
4. Desenho de alto nível.
5. Aprofundar 2 ou 3 partes (o entrevistador costuma escolher).
6. Gargalos, falhas, custo e como evolui.

**Comportamental (STAR)**

**S**ituação, **T**arefa, **A**ção (o que *você* fez, não "a gente") e **R**esultado (com número, se der), mais o que aprendeu. Prepare de 6 a 8 histórias que cubram: conflito, erro seu, entrega difícil, influência sem autoridade, decisão técnica de que se orgulha, feedback recebido. Elas ficam no [banco de histórias](../historias-star.md).

## Mapa: o que precisa saber × onde está na jornada

| Tema | Júnior | Pleno | Sênior | Itens da jornada |
|------|:------:|:-----:|:------:|------------------|
| HTTP, REST, redes (DNS, TCP/UDP, TLS) | ●●● | ●●● | ●●● | O1, E01 |
| SQL, modelagem, índices, transações | ●●● | ●●● | ●●● | D1 a D4, E01, E11, M5 |
| Escolha de banco, NoSQL, particionamento | ●○○ | ●●○ | ●●● | D5 a D9 |
| Depurar e ler código alheio | ●●● | ●●● | ●●○ | O2, M2 |
| Estruturas de dados e algoritmos | ●●● | ●●○ | ●○○ | O3, O9 |
| OOP, código limpo, refatoração | ●●● | ●●● | ●●○ | O4 |
| Testes | ●●○ | ●●● | ●●● | O5, O13 |
| SOLID e design patterns | ●●○ | ●●● | ●●○ | O6 |
| Concorrência, paralelismo, CPU vs I/O bound | ●●○ | ●●● | ●●● | O7, D3, E04, E14 |
| Escalabilidade, elasticidade, load balancer | ○○○ | ●●● | ●●● | E03, E04, E09, E14 |
| Arquitetura do código (camadas, hexagonal) | ●○○ | ●●● | ●●● | O8 |
| Segurança | ●●○ | ●●● | ●●● | O10, E08, E15 |
| Docker, CI/CD, observabilidade | ●○○ | ●●● | ●●● | O11, E09, E13, M2 |
| Cache, filas, mensageria | ●○○ | ●●● | ●●● | E02, E05 |
| System design | ○○○ | ●●○ | ●●● | E01 a E19 |
| Sistemas distribuídos, consistência, sagas | ○○○ | ●○○ | ●●● | E04, E10, E15, E18 |
| DDD, arquitetura, migração de monolito | ○○○ | ●○○ | ●●● | O12, E12, M6 |
| IA no código e em produto | ●○○ | ●●○ | ●●● | E17, O13, M1 |
| Operação, incidentes, custo | ○○○ | ●●○ | ●●● | M2, M7 |
| Comunicação, RFC, reunião | ●○○ | ●●○ | ●●● | rodadas de reunião, M4 |
| Produto e negócio | ●○○ | ●●○ | ●●● | foco de produto de cada etapa, M3, M8 |

● = quanto pesa na entrevista desse nível.

## Fontes

- Vídeo de origem: [O que as empresas estão cobrando nas entrevistas pra programador! (Renato Augusto)](https://youtu.be/b_yP7fhGwK8)
- Roadmaps: [Backend](https://roadmap.sh/backend), [System Design](https://roadmap.sh/system-design), [Software Design and Architecture](https://roadmap.sh/software-design-architecture), [Software Architect](https://roadmap.sh/software-architect)
- Níveis: [Dev Júnior, Pleno e Sênior: qual a diferença na prática? (Code Crush)](https://codecrush.com.br/blog/dev-junior-pleno-senior), [A dura realidade das entrevistas em 2025 (Na Gringa)](https://newsletter.nagringa.dev/p/realidade-das-entrevistas-em-2025), [Como se preparar para entrevista júnior (Dev em Dobro)](https://www.devemdobro.com/blog/como-se-preparar-pra-entrevista-de-vaga-junior-de-programador), [11 mil vagas de 2021 a 2026 (DEV Community)](https://dev.to/danielcamucatto/programador-20-li-11-mil-vagas-de-2021-a-2026-para-ver-o-que-mudou-no-pedido-3ged)
- IA nas entrevistas: [AI-assisted coding interviews (Formation)](https://formation.dev/blog/ai-assisted-coding-interviews), [Which companies allow AI in technical interviews (tracker 2026)](https://www.genaidojo.io/guides/companies-using-ai-in-technical-interviews), [Technical interview prep in 2026 (DEV Community)](https://dev.to/developersmatrixhq/technical-interview-prep-in-2026-what-actually-works-now-1de6)
- Livros-base desta página: *The Software Engineer's Guidebook* (Gergely Orosz), *Beyond Cracking the Coding Interview* (McDowell e outros), *The Staff Engineer's Path* (Tanya Reilly). A lista completa está em [livros.md](livros.md).

Os números e as políticas de IA citados vêm de blogs e relatórios de empresas do setor. Servem como tendência, não como regra.
