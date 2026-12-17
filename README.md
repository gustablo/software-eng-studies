# software-eng-studies

Meus estudos de **código**, **dados**, **system design** e **produto**, de júnior a sênior, com o Claude como mentor socrático.

Em vez de decorar teoria, eu sigo uma [jornada](jornada.md) única, em três blocos (base de júnior, autonomia de pleno, julgamento de sênior), com quatro tipos de desafio na mesma fila:

- **19 desafios de system design** (do encurtador de links ao Pix, ao Google Docs e a um assistente com IA);
- **9 treinos de dados** (modelar tabelas, escrever as queries, escolher índices e o banco certo, e um simulado de entrevista de modelagem);
- **13 oficinas de código** (live coding, depuração, código limpo, testes, design patterns, concorrência, arquitetura hexagonal, segurança, Docker e CI/CD, DDD, programar com IA);
- **8 missões sêniores** (incidente às 3h, migração sem downtime, RFC defendida em reunião, DDD, custo de cloud, discovery de produto...);
- **3 entrevistas simuladas**, uma no fim de cada bloco, para saber se eu passaria numa entrevista daquele nível.

Cada passo cobra os anteriores e me obriga a pensar como produto antes de pensar em arquitetura. Eu nunca escolho o que estudar: é só entrar e dizer "bora". A jornada cobre os roadmaps de [Backend](https://roadmap.sh/backend), [System Design](https://roadmap.sh/system-design), [Software Design and Architecture](https://roadmap.sh/software-design-architecture) e [Software Architect](https://roadmap.sh/software-architect) do roadmap.sh. O que cada nível cobra está em [referencias/niveis-junior-pleno-senior.md](referencias/niveis-junior-pleno-senior.md) e os livros, ligados a cada item, em [referencias/livros.md](referencias/livros.md).

Tudo o que eu faço fica registrado aqui: cada tentativa de cada problema, os diagramas, a revisão do mentor, os conceitos aprendidos e o meu progresso.

## Como usar

1. Abra o terminal na pasta do repositório e rode `claude`.
2. Digite um comando:

| Comando | O que faz |
|---------|-----------|
| `/estudar` | Começa do zero (com diagnóstico) ou continua exatamente de onde parei |
| `/salvar` | Registra tudo, atualiza o progresso e faz commit + push |
| `/progresso` | Mostra a escada e o mapa de habilidades |
| `/dica` | Dica no desafio atual: 1ª é uma pergunta, 2ª a direção, 3ª a resposta |
| `/print` | Feedback na versão mais nova do meu desenho em `imagens/` |
| `/visual sharding` | Explica um conceito com diagramas e cria a nota visual dele |
| `/refazer 03` | Nova tentativa de uma etapa já feita (a anterior fica guardada) |
| `/livre WhatsApp` | Desafio avulso, fora da trilha |
| `/caso-real` | Estudo de caso de uma empresa real, ligado à última etapa |
| `/revisao` | Bateria rápida de perguntas sobre o que já estudei |

Durante a sessão também valem: "mais difícil", "mais fácil" e "só me fala" (resposta direta, sem modo socrático).

Também dá para só conversar: perguntar um conceito, pedir uma dica, colar um print. O mentor responde como professor, com perguntas, sem entregar a solução.

### Fluxo de um desafio

1. `/estudar` → o mentor apresenta o problema e começa pelas perguntas de produto.
2. Eu desenho no [Excalidraw](https://excalidraw.com) e exporto para `imagens/` da tentativa como `desenho-v1.png` (com **Embed scene** ligado, o PNG reabre editável no Excalidraw).
3. `/print` → feedback em forma de perguntas. Ajusto e salvo `desenho-v2.png`, `desenho-v3.png`... Cada versão fica guardada.
4. Travei? Pergunto ou uso `/dica`.
5. Reviravolta e check final.
6. Eu me dou uma nota primeiro (autoavaliação). Depois vem a **nota de 0 a 10** do mentor, por uma rubrica fixa (produto, requisitos, arquitetura, dados, escala, trade-offs, reviravolta), o que faltou, como chegar ao 10 e uma solução de referência. Cada nota cita o trecho da minha solução que a justifica, e no fim vem um exercício curto de reforço no meu ponto mais fraco. Tudo fica no `revisao.md` da tentativa, e a nota vai para [progresso/notas.md](progresso/notas.md), onde dá para ver a evolução.
7. `/salvar` → tudo vai para o repositório com commit.

## Toda sessão

1. Revisão rápida dos conceitos que estão para ser esquecidos.
2. **Rodada de reunião** (2 a 3 minutos): o mentor apresenta uma proposta como um colega numa reunião e eu levanto perguntas e opiniões na hora. Treino para falar mais nas reuniões de verdade. As boas perguntas vão para [perguntas-coringa.md](perguntas-coringa.md).
3. O próximo item da jornada, ou continuar o que parei.

## Ele questiona e não deixa esquecer

- No fim de cada desafio, a revisão é invertida: eu tenho que achar os pontos fracos da solução de referência.
- Durante o desenho, o mentor questiona cada decisão importante, inclusive as certas, como numa revisão de design. Saber defender uma boa escolha conta.
- Cada conceito aprendido volta em forma de pergunta depois de 1, 3, 7, 14, 30 e 60 dias. Toda sessão começa pelas revisões vencidas.

## Tudo visual

- **Painel:** abra o `painel.html` no navegador para ver a escada, o radar de habilidades, a evolução das notas e onde ganho e perco pontos. Ele é atualizado a cada `/salvar` e `/progresso` (ou rode `python3 scripts/painel.py`).
- **Conceitos:** cada nota em `conceitos/` começa por diagramas (fluxo, passo a passo, antes e depois), que aparecem renderizados aqui no GitHub.
- **Soluções de referência:** sempre com diagrama da arquitetura e do fluxo principal.
- **Editar no Excalidraw:** qualquer diagrama Mermaid daqui pode ser colado no Excalidraw (menu de ferramentas → "Mermaid para Excalidraw") para continuar desenhando em cima.

## Organização

```
progresso/        estado atual e histórico de sessões
trilha/           os 19 degraus de system design; cada um com as suas tentativas versionadas
dados/            os 9 treinos de dados
oficina/          as 13 oficinas de código
senior/           as 8 missões sêniores
entrevistas/      as 3 entrevistas simuladas
referencias/      o que cada nível cobra e a biblioteca
livres/           desafios avulsos
casos-reais/      estudos de caso
conceitos/        uma nota por conceito aprendido, para revisar
templates/        modelos usados pelo mentor
.claude/          a skill do mentor e os comandos
```

## A jornada

Veja [jornada.md](jornada.md). Índices por tipo: [trilha](trilha/README.md), [dados](dados/README.md), [oficinas](oficina/README.md), [missões](senior/README.md) e [entrevistas](entrevistas/README.md).
