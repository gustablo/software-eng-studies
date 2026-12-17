# Oficina O4: Código limpo e refatoração

**Status:** não iniciada
**Vem depois de:** oficina O3
**Formato:** código de verdade, na linguagem que você usa no trabalho

## O desafio

Você herda um arquivo de 150 linhas que calcula o total de um pedido (descontos, frete, cupom e impostos). Funciona, mas ninguém tem coragem de mexer. Antes de mudar qualquer coisa, você protege o comportamento com testes de caracterização e depois refatora em passos pequenos.

## Conceitos novos

Nomes que revelam a intenção, funções pequenas com uma responsabilidade, code smells (função longa, parâmetros demais, duplicação, feature envy, obsessão por tipos primitivos), refatorações básicas (extrair função, extrair variável, mover função, substituir condicional por polimorfismo), DRY, KISS, YAGNI, OOP de verdade (encapsulamento, abstração, polimorfismo), composição em vez de herança, tell don't ask, lei de Deméter, módulos profundos vs rasos.

## Reusa

Testes de caracterização (mesmo antes da O5).

## Entregável

O código refatorado, os testes que protegem o comportamento e uma lista dos code smells que você achou, com a refatoração que aplicou em cada um.

## Tópicos do roadmap.sh

Clean code principles, Meaningful names, Keep methods/classes/files small, DRY, YAGNI, KISS, Object-oriented programming, Encapsulation, Abstraction, Polymorphism, Composition over inheritance, Tell don't ask, Law of Demeter (roadmap de Software Design and Architecture)

## Leitura

- **Essencial:** *Refatoração* (Martin Fowler, 2ª ed., exemplos em JavaScript), tem em português. Capítulos 1 a 3 (o exemplo, os princípios e os code smells).
- **Essencial:** *A Philosophy of Software Design* (John Ousterhout), capítulos sobre complexidade e módulos profundos. É o contraponto ao *Clean Code*.
- **Aprofundar:** *Clean Code* (Robert C. Martin). A 1ª ed. tem em português (*Código Limpo*); a 2ª ed., reescrita, saiu em 2025. Leia com senso crítico: a regra de funções minúsculas é exagerada para muita gente boa.
- **Aprofundar:** *Tidy First?* (Kent Beck), sobre arrumar o código em passos pequenos e quando vale a pena.
- **Aprofundar:** *Working Effectively with Legacy Code* (Michael Feathers), para quando o código não tem teste nenhum.

## Tentativas

| # | Data | Nota | Resultado | Pasta |
|---|------|------|-----------|-------|
