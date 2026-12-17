# Oficina O2: Debugar e ler código que não é seu

**Status:** não iniciada
**Vem depois de:** treino D1
**Formato:** código de verdade, na linguagem que você usa no trabalho

## O desafio

Primeira semana num emprego novo. Você recebe acesso a um serviço pequeno (uns 15 arquivos) que nunca viu e dois chamados: "o total do carrinho às vezes vem errado" e "a API às vezes demora 10 segundos". Ninguém do time está disponível hoje. Você precisa entender o código, reproduzir os dois problemas, achar a causa e explicar o que aconteceu, sem sair mudando coisas no escuro.

## Conceitos novos

Como ler uma base desconhecida (achar o ponto de entrada, seguir uma requisição de ponta a ponta, desenhar o mapa mental), reproduzir antes de corrigir, o método científico na depuração (hipótese, experimento, conclusão), ler stack trace e mensagem de erro com calma, debugger (breakpoint, step into/over, inspecionar variáveis, breakpoint condicional), logs como ferramenta de investigação, busca binária no problema (comentar metade, `git bisect`), diferença entre causa e sintoma, escrever o teste que reproduz o bug antes da correção, como pedir ajuda bem (o que você tentou, o que esperava, o que aconteceu).

## Reusa

A API da O1 e o modelo de dados do D1.

## Entregável

Um mapa curto do serviço (Mermaid ou Excalidraw), o teste que reproduz cada bug, a correção e um relato de 5 linhas por bug: sintoma, como reproduziu, hipóteses descartadas, causa e correção.

## Tópicos do roadmap.sh

Debugging, Logging, Monitoring (bloco de fundamentos e de observabilidade do Backend)

## Leitura

- **Essencial:** *O Programador Pragmático* (Hunt e Thomas, ed. de 20 anos), tem em português. O tópico sobre depuração.
- **Essencial:** *Debugging: The 9 Indispensable Rules for Finding Even the Most Elusive Software and Hardware Problems* (David Agans), curto e atemporal.
- **Aprofundar:** *Working Effectively with Legacy Code* (Michael Feathers), capítulos sobre entender código sem testes.
- **Aprofundar:** *The Programmer's Brain* (Felienne Hermans), sobre como ler código desconhecido.

## Tentativas

| # | Data | Nota | Resultado | Pasta |
|---|------|------|-----------|-------|
