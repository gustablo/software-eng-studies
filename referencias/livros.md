# Biblioteca

Os livros e materiais gratuitos que cobrem a jornada inteira, separados por tema. Cada item da jornada tem uma seção **Leitura** no README dele, com os capítulos certos daquele momento. Esta página é o mapa completo.

## Como ler sem se afogar

- **Não leia de capa a capa.** Leia o capítulo ligado ao item da jornada em que você está. O mentor indica a leitura no fim de cada item, e ela vira pergunta nas revisões espaçadas.
- **Um livro por vez.** O núcleo abaixo resolve 80% da jornada.
- **Leitura vem depois da tentativa, não antes.** Primeiro você tenta resolver e trava; depois lê. Assim o livro responde a uma dúvida que você já tem.
- **Anote nas suas palavras** em `conceitos/`. Grifar não é aprender.
- Edição: quando houver tradução, ela está marcada como "PT". Antes de comprar, confira se é a edição mais nova.

## Grátis e em português: os temas do vídeo

O vídeo de referência (Renato Augusto) cobra fundamentos que dá para estudar sem gastar nada. Pesquisado em 2026-12-17. Os links em inglês estão marcados com (en).

**"O que acontece quando você digita google.com?" (O1)**
- [Como a Web funciona (MDN)](https://developer.mozilla.org/pt-BR/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works): a visão geral, curta.
- [O que acontece quando você digita uma URL e aperta Enter, com saídas reais do curl (TabNews)](https://www.tabnews.com.br/prodready/o-que-acontece-quando-voce-digita-uma-url-e-aperta-enter-com-saidas-reais-do-curl): DNS, TCP, TLS e tempo até o primeiro byte, medidos. É o formato do entregável da O1.
- [O que acontece quando você clica em uma URL no seu navegador (freeCodeCamp)](https://www.freecodecamp.org/portuguese/news/o-que-acontece-quando-voce-clica-em-um-url-no-seu-navegador/).
- [Análise detalhada de um navegador moderno, parte 2 (Chrome for Developers)](https://developer.chrome.com/blog/inside-browser-part2?hl=pt-br): o lado de dentro do navegador, da navegação à renderização (série de 4 posts).
- Akitando, série "Introdução a Redes" ([lista no blog](https://akitaonrails.com/tags/redes/)): o #123 "Como sua Internet Funciona" (DHCP, ARP, DNS, NAT) e o [#124 "Como Funciona Sockets, Cliente, Servidor e a Web?"](https://akitaonrails.com/2022/08/04/akitando-124-como-funciona-sockets-cliente-servidor-e-a-web-introducao-a-redes-parte-4/) são os mais ligados à pergunta.
- (en) [alex/what-happens-when](https://github.com/alex/what-happens-when): a resposta mais detalhada que existe, mantida pela comunidade no GitHub.
- (en) [*High Performance Browser Networking*](https://hpbn.co/), grátis: capítulo 2 ("Building Blocks of TCP") e capítulo 4 ([TLS](https://hpbn.co/tls)).
- (en) [Mess With DNS](https://jvns.ca/blog/2021/12/15/mess-with-dns/) (Julia Evans): um laboratório para mexer em registros DNS de verdade.

**Concorrência, paralelismo, CPU bound e I/O bound (O7)**
- Akitando [#43 "Concorrência e Paralelismo, parte 1"](https://akitaonrails.com/2019/03/13/akitando-43-concorrencia-e-paralelismo-parte-1-entendendo-back-end-para-iniciantes-parte-3/) e [#44, parte 2](https://akitaonrails.com/2019/03/20/akitando-44-concorrencia-e-paralelismo-parte-2-entendendo-back-end-para-iniciantes-parte-4/): processos, threads, escalonador e como cada linguagem lida com isso. O blog tem o roteiro escrito.
- [Concorrência ou paralelismo: threads, processes, fibers e actors (Alura)](https://www.alura.com.br/artigos/concorrencia-ou-paralelismo-threads-processes-fibers-e-actors).
- (en) [Concurrency is not Parallelism (Rob Pike)](https://go.dev/blog/waza-talk): a palestra que fixou a diferença. Concorrência é estrutura, paralelismo é execução; um programa pode ser concorrente com um único núcleo, mas não paralelo.
- (en) [*Operating Systems: Three Easy Pieces*](https://pages.cs.wisc.edu/~remzi/OSTEP/), grátis: capítulos 4 a 7 (processo, troca de contexto, escalonamento) e 26 a 32 (concorrência).

**Transações e ACID (D3)**
- [Bancos de dados ACID explicados (freeCodeCamp)](https://www.freecodecamp.org/portuguese/news/bancos-de-dados-acid-atomicidade-consistencia-isolamento-e-durabilidade-explicados/).
- (en) Documentação do Postgres: [Reliability and the Write-Ahead Log](https://www.postgresql.org/docs/current/wal.html) (a durabilidade de verdade) e Transaction Isolation.

**Escalabilidade, elasticidade e a Black Friday (E09, C2)**
- [O que é o Amazon EC2 Auto Scaling (AWS, em português)](https://docs.aws.amazon.com/pt_br/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html): escalonamento dinâmico, agendado e preditivo. O agendado e o preditivo são a resposta da pegadinha: a máquina precisa estar de pé antes do pico.
- [PERF02-BP05: dimensionar recursos de computação dinamicamente (AWS Well-Architected)](https://docs.aws.amazon.com/pt_br/wellarchitected/latest/performance-efficiency-pillar/perf_compute_hardware_scale_compute_resources_dynamically.html): elasticidade para não pagar por capacidade parada.
- [Comércio eletrônico bem-sucedido na Black Friday com a AWS, parte 1 (blog AWS Brasil)](https://aws.amazon.com/pt/blogs/aws-brasil/comercio-eletronico-bem-sucedido-na-black-friday-com-a-aws-parte-1).
- [Escalabilidade em datas sazonais: como suportar 10x mais tráfego (Mercado Pago)](https://www.mercadopago.com.br/blog/escalabilidade-datas-sazonais-infraestrutura): teste de carga antes do pico.
- (en) [Mercado Libre na Black Friday (estudo de caso da Datadog)](https://www.datadoghq.com/case-studies/mercado-libre/): simulação de demanda semanas antes e o que se monitora no dia. É material de fornecedor, leia como tal.

**Transações distribuídas e sagas (E15, C3)**
- [Padrões saga (AWS, em português)](https://docs.aws.amazon.com/pt_br/prescriptive-guidance/latest/cloud-design-patterns/saga.html) e [coreografia saga](https://docs.aws.amazon.com/pt_br/prescriptive-guidance/latest/cloud-design-patterns/saga-choreography.html): compensação, coreografia vs orquestração e o fato de que a saga não dá isolamento.
- (en) [Pattern: Saga (microservices.io, Chris Richardson)](https://microservices.io/patterns/data/saga): a definição de quem popularizou o padrão.
- (en) [Saga distributed transactions pattern (Microsoft)](https://learn.microsoft.com/azure/architecture/patterns/saga): inclui os riscos, como compensações que também falham.

**Migrar o monolito (E12, M6, C3)**
- [Decompor monólitos em microsserviços (AWS, guia em português)](https://docs.aws.amazon.com/pt_br/prescriptive-guidance/latest/modernization-decomposing-monoliths/welcome.html): padrões de decomposição e strangler fig.
- [Decomposição de monólitos, segundo Sam Newman (InfoQ Brasil)](https://www.infoq.com/br/news/2020/06/monolith-decomposition-newman): um resumo das ideias do livro que o vídeo recomenda.
- (en) [Strangler Fig Application (Martin Fowler)](https://martinfowler.com/bliki/StranglerFigApplication.html): o texto original. A razão principal para trocar aos poucos em vez de reescrever é reduzir o risco.

## O núcleo: 12 livros, nesta ordem

| # | Livro | Por que este | Quando, na jornada |
|---|-------|--------------|--------------------|
| 1 | *Entendendo Algoritmos* (Aditya Bhargava) · PT | A porta de entrada mais leve para estruturas de dados e Big O | O3, O9 |
| 2 | *Refatoração* (Martin Fowler, 2ª ed.) · PT | Código bom na prática, passo a passo | O4 |
| 3 | *Unit Testing: Principles, Practices, and Patterns* (Vladimir Khorikov) | Saber o que testar e o que não testar | O5 |
| 4 | *Use a Cabeça! Padrões de Projetos* (Freeman e Robson, 2ª ed.) · PT | Patterns com exemplos que grudam | O6 |
| 5 | *System Design Interview*, vol. 1 (Alex Xu) | O roteiro de system design e 12 problemas clássicos | E01 a E10 |
| 6 | *Designing Data-Intensive Applications* (Kleppmann e Riccomini, 2ª ed., 2026) · PT: *Projetando Aplicações com Uso Intensivo de Dados* (Novatec, 2026) | A bíblia de dados e sistemas distribuídos | D1 a D8 e E01 em diante, como consulta |
| 7 | *Get Your Hands Dirty on Clean Architecture* (Tom Hombergs, 2ª ed.) | Arquitetura hexagonal na prática, curto | O8 |
| 8 | *Release It!* (Michael Nygard, 2ª ed.) | Como sistemas quebram em produção e como evitar | E05, E12, M2 |
| 9 | *Fundamentals of Software Architecture* (Richards e Ford, 2ª ed., 2025) | Estilos de arquitetura e como decidir entre eles | O8, E12, E19 |
| 10 | *Learning Domain-Driven Design* (Vlad Khononov) | DDD sem o peso do livro azul | O12, M6 |
| 11 | *The Software Engineer's Guidebook* (Gergely Orosz, 2023) | O que muda de júnior para sênior, na prática | C1 a C3 |
| 12 | *Beyond Cracking the Coding Interview* (McDowell, Mroczka, Lerner e Mamano, 2025) | Entrevista técnica de hoje, de algoritmos à negociação | O3, O9, C1 a C3 |

## Por tema

### Fundamentos: web, redes e sistemas operacionais

| Livro | Nível | Para quê | Onde |
|-------|-------|----------|------|
| *High Performance Browser Networking* (Ilya Grigorik), grátis em hpbn.co | jr → pleno | TCP, TLS, HTTP/2, WebSocket por dentro | O1, E10 |
| MDN Web Docs: HTTP, grátis e em PT | jr | Referência de HTTP | O1 |
| *Redes de Computadores e a Internet* (Kurose e Ross) · PT | jr → pleno | Redes em profundidade | O1 |
| *Operating Systems: Three Easy Pieces* (Arpaci-Dusseau), grátis em ostep.org | jr → pleno | Processos, memória, concorrência | O7 |
| Zines de Julia Evans: *Networking! ACK!* e *How DNS Works* (wizardzines.com) | jr | Redes em quadrinhos: DNS, TCP, TLS e HTTP em poucas páginas | O1 |

### Estruturas de dados, algoritmos e entrevista técnica

| Livro | Nível | Para quê | Onde |
|-------|-------|----------|------|
| *Entendendo Algoritmos* (Bhargava) · PT | jr | Base visual e leve | O3, O9 |
| *Beyond Cracking the Coding Interview* (McDowell e outros, 2025) | jr → sênior | Padrões de problema, roteiro, comportamental, negociação. 9 capítulos grátis | O3, O9, C1 a C3 |
| *Cracking the Coding Interview* (McDowell, 6ª ed.) | jr → pleno | O clássico; o *Beyond* é a continuação | O3 |
| *A Common-Sense Guide to Data Structures and Algorithms* (Jay Wengrow) | jr | Alternativa didática ao Bhargava | O3 |
| *The Algorithm Design Manual* (Steven Skiena, 3ª ed.) | pleno | Reconhecer o tipo de problema | O9 |
| *Algoritmos: Teoria e Prática* (Cormen e outros, "CLRS") · PT | referência | Consulta, não leitura | O9 |
| NeetCode 150 / Blind 75 (neetcode.io), grátis | jr → pleno | Lista de prática por padrão | O3, O9 |

### Código: OOP, código limpo, refatoração e ofício

| Livro | Nível | Para quê | Onde |
|-------|-------|----------|------|
| *Refatoração* (Fowler, 2ª ed.) · PT | jr → pleno | Code smells e refatorações | O4 |
| *A Philosophy of Software Design* (John Ousterhout, 2ª ed.) | pleno | Complexidade, módulos profundos; contraponto ao *Clean Code* | O4, O8 |
| *Clean Code* (Robert C. Martin; 1ª ed. em PT como *Código Limpo*; 2ª ed. reescrita em 2025) | jr → pleno | Nomes, funções, legibilidade. Leia com senso crítico | O4 |
| *Tidy First?* (Kent Beck, 2023) | pleno | Arrumar em passos pequenos e quando vale | O4 |
| *Working Effectively with Legacy Code* (Michael Feathers) | pleno → sênior | Mexer em código sem testes | O4, M6 |
| *O Programador Pragmático* (Hunt e Thomas, ed. de 20 anos) · PT | jr → sênior | Hábitos de ofício, depuração | O2 |
| *Debugging: The 9 Indispensable Rules* (David Agans) | jr | Método para achar qualquer bug | O2 |
| *The Programmer's Brain* (Felienne Hermans) | jr → pleno | Ler e entender código alheio | O2 |
| *Code Complete* (Steve McConnell, 2ª ed.) | referência | Construção de software em detalhe | consulta |

### Testes

| Livro | Nível | Para quê | Onde |
|-------|-------|----------|------|
| *Unit Testing: Principles, Practices, and Patterns* (Khorikov) | jr → sênior | O que testar, mocks, testes de integração | O5 |
| *TDD: Desenvolvimento Guiado por Testes* (Kent Beck) · PT | jr | TDD na origem | O5 |
| *Growing Object-Oriented Software, Guided by Tests* (Freeman e Pryce) | pleno | TDD de fora para dentro | O5, O8 |
| "The Practical Test Pyramid" (Ham Vocke, martinfowler.com), grátis | jr | Pirâmide de testes | O5 |

### Design patterns e princípios

| Livro | Nível | Para quê | Onde |
|-------|-------|----------|------|
| *Use a Cabeça! Padrões de Projetos* (Freeman e Robson) · PT | jr → pleno | Patterns GoF com exemplos | O6 |
| refactoring.guru/pt-br, grátis e em PT | jr → pleno | Patterns e refatorações ilustrados | O4, O6 |
| *Padrões de Projeto* (GoF) · PT | referência | A fonte original | O6 |
| *Patterns of Enterprise Application Architecture* (Fowler) | pleno → sênior | Repository, Unit of Work, Domain Model | O8 |
| *Enterprise Integration Patterns* (Hohpe e Woolf) | pleno → sênior | Vocabulário de mensageria | E05 |

### Arquitetura de software

| Livro | Nível | Para quê | Onde |
|-------|-------|----------|------|
| *Get Your Hands Dirty on Clean Architecture* (Hombergs, 2ª ed.) | pleno | Hexagonal na prática | O8 |
| *Arquitetura Limpa* (Robert C. Martin) · PT | pleno | SOLID e regra de dependência | O6, O8 |
| *Fundamentals of Software Architecture* (Richards e Ford, 2ª ed., 2025) | pleno → sênior | Estilos, características, decisões | O8, E12, E19 |
| *Head First Software Architecture* (Gandhi, Richards e Ford, 2024) | jr → pleno | Introdução visual ao anterior | O8 |
| *Software Architecture: The Hard Parts* (Ford, Richards, Sadalage e Dehghani) | sênior | Trade-offs em sistemas distribuídos | M1, M6, E19 |
| *Building Evolutionary Architectures* (Ford, Parsons, Kua e Sadalage, 2ª ed.) | sênior | Arquitetura que muda sem quebrar | E19 |
| *Design It!* (Michael Keeling) | pleno → sênior | Processo de arquitetura, ADRs | M1, M4 |
| *The Software Architect Elevator* (Gregor Hohpe) | sênior | O arquiteto entre a técnica e o negócio | M4, M7 |
| C4 Model (c4model.com, Simon Brown), grátis | pleno | Como desenhar arquitetura em níveis | todos os desenhos |

### Domain-Driven Design

| Livro | Nível | Para quê | Onde |
|-------|-------|----------|------|
| *Learning Domain-Driven Design* (Vlad Khononov) | pleno | Estratégico e tático, moderno | O12, M6 |
| *Domain-Driven Design Distilled* (Vaughn Vernon) | pleno | Resumo curto | O12 |
| *Domain-Driven Design* (Eric Evans) · PT | sênior | O livro azul, a fonte | O12, M6 |
| *Implementing Domain-Driven Design* (Vaughn Vernon) | sênior | Agregados em detalhe | O12 |

### Bancos de dados e dados

| Livro | Nível | Para quê | Onde |
|-------|-------|----------|------|
| *Designing Data-Intensive Applications* (Kleppmann e Riccomini, 2ª ed., 2026) · PT: *Projetando Aplicações com Uso Intensivo de Dados* (Novatec) | pleno → sênior | Tudo sobre dados em escala | D3, D5 a D8, E01 a E19 |
| *SQL Performance Explained* (Winand), grátis em use-the-index-luke.com | jr → pleno | Índices de verdade | D2, E11 |
| *SQL Antipatterns, Vol. 1* (Bill Karwin) | jr → pleno | Erros clássicos de modelagem | D1, D4 |
| *Database Internals* (Alex Petrov) | sênior | Como bancos funcionam por dentro | D6, E10, E18 |
| *Fundamentals of Data Engineering* (Reis e Housley) | pleno → sênior | Dados analíticos, pipelines, warehouse | D8 |
| *Refactoring Databases* (Ambler e Sadalage) | sênior | Migrações seguras | M5 |
| *The DynamoDB Book* (Alex DeBrie) | pleno → sênior | Modelar NoSQL pelo padrão de acesso | D5 |
| *The Data Warehouse Toolkit* (Kimball e Ross, 3ª ed.) | sênior | Modelagem dimensional | D8 |

### System design e sistemas distribuídos

| Livro | Nível | Para quê | Onde |
|-------|-------|----------|------|
| *System Design Interview*, vol. 1 e 2 (Alex Xu; vol. 2 com Sahn Lam) | pleno → sênior | Problemas clássicos resolvidos | E01 a E15 |
| *The System Design Primer* (github.com/donnemartin), grátis | jr → pleno | Mapa de conceitos | E01 a E10 |
| *Understanding Distributed Systems* (Roberto Vitillo, 2ª ed.) | pleno | Sistemas distribuídos, curto e claro | E04, E10, E18 |
| *Web Scalability for Startup Engineers* (Artur Ejsmont) | jr → pleno | Escala para quem está começando | E02, E03 |
| Microsoft Cloud Design Patterns (learn.microsoft.com), grátis | pleno | Os padrões de nuvem do roadmap.sh | E09, E12, E14 |

### Microsserviços, mensageria e confiabilidade

| Livro | Nível | Para quê | Onde |
|-------|-------|----------|------|
| *Building Microservices* (Sam Newman, 2ª ed.) · PT: *Criando Microsserviços* | pleno → sênior | Quando e como | E12 |
| *Monolith to Microservices* (Sam Newman) · PT: *Migrando Sistemas Monolíticos para Microsserviços* (Novatec, ISBN 978-65-86057-04-1). O livro que o vídeo de referência recomenda | sênior | Migração gradual, strangler fig | E12, M6 |
| *Microservices Patterns* (Chris Richardson, 2018). A 2ª ed. está em pré-lançamento na Manning, prevista para 2027 | sênior | Sagas, CQRS, event sourcing | E15 |
| *Release It!* (Michael Nygard, 2ª ed.) | pleno → sênior | Estabilidade em produção | E05, E12, M2 |
| *Kafka: The Definitive Guide* (2ª ed.) | pleno | Kafka por dentro | E05 |

### Operação: SRE, observabilidade, deploy e custo

| Livro | Nível | Para quê | Onde |
|-------|-------|----------|------|
| *Site Reliability Engineering* e *The Site Reliability Workbook* (Google), grátis em sre.google/books | pleno → sênior | SLOs, incidentes, postmortems | E13, M2 |
| *Implementing Service Level Objectives* (Alex Hidalgo) | sênior | SLOs na prática | M2 |
| *Observability Engineering* (Majors, Fong-Jones e Miranda) | pleno | Logs, métricas, traces | E05, O11 |
| *Docker Deep Dive* (Nigel Poulton) | jr → pleno | Containers | O11, E09 |
| *Kubernetes Up & Running* (3ª ed.) | pleno | Kubernetes | O11 |
| *Continuous Delivery* (Humble e Farley) e *Accelerate* (Forsgren, Humble e Kim) | pleno → sênior | Entrega contínua e as métricas DORA | O11, E13 |
| *Cloud FinOps* (Storment e Fuller, 2ª ed.) | sênior | Custo de nuvem | M7 |

### Segurança

| Livro | Nível | Para quê | Onde |
|-------|-------|----------|------|
| OWASP Top 10 e Cheat Sheet Series, grátis | jr → sênior | O mínimo obrigatório | O10, E08, E15 |
| *API Security in Action* (Neil Madden) | pleno | Segurança de APIs na prática | O10 |
| *OAuth 2 in Action* (Richer e Sanso) | pleno | OAuth e OIDC por dentro | E08, O10 |
| *Web Application Security* (Andrew Hoffman, 2ª ed., 2024) | pleno | Atacar e defender aplicações web | O10 |

### IA aplicada

| Livro | Nível | Para quê | Onde |
|-------|-------|----------|------|
| *AI Engineering* (Chip Huyen, 2025) | pleno → sênior | Construir produtos com LLMs: RAG, agentes, avaliação | E17, O13 |
| *Build a Large Language Model (From Scratch)* (Sebastian Raschka) | pleno | O que tem dentro de um LLM | E17 |
| *Prompt Engineering for LLMs* (Berryman e Ziegler) | jr → pleno | Prompts e contexto | E17 |
| *Designing Machine Learning Systems* (Chip Huyen) | sênior | ML em produção | E16, E17 |

### Produto

| Livro | Nível | Para quê | Onde |
|-------|-------|----------|------|
| *Inspired* (Marty Cagan, 2ª ed.) | jr → sênior | Como times de produto bons trabalham | foco de produto, M8 |
| *Continuous Discovery Habits* (Teresa Torres) | pleno → sênior | Discovery contínuo | M8 |
| *The Mom Test* (Rob Fitzpatrick) | jr | Conversar com usuários | M8 |
| *Escaping the Build Trap* (Melissa Perri) | pleno | Resultado em vez de entrega | M3, M8 |
| *Lean Analytics* (Croll e Yoskovitz) | pleno | Escolher métricas | M3 |
| *Trustworthy Online Controlled Experiments* (Kohavi, Tang e Xu) | pleno → sênior | Testes A/B confiáveis | E16, M3 |

### Carreira, senioridade e comunicação

| Livro | Nível | Para quê | Onde |
|-------|-------|----------|------|
| *The Software Engineer's Guidebook* (Gergely Orosz) | jr → sênior | O que se espera em cada nível | C1 a C3 |
| *Software Engineering at Google* (Winters, Manshreck e Wright), grátis em abseil.io | pleno → sênior | Code review, testes, decisões em escala | O13, M1 |
| *The Staff Engineer's Path* (Tanya Reilly) | sênior | Influência, escrita, visão técnica | M4, C3 |
| *Staff Engineer* (Will Larson) | sênior | Os arquétipos de staff | C3 |
| *The Effective Engineer* (Edmond Lau) | jr → pleno | Onde pôr esforço | qualquer momento |
| *The Pyramid Principle* (Barbara Minto) | pleno → sênior | Comunicar começando pela conclusão | M4, rodadas de reunião |
| "Design Docs at Google" (Malte Ubl) e ADRs (Michael Nygard), grátis | pleno | Escrever RFCs e registrar decisões | M4 |
