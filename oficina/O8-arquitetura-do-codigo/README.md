# Oficina O8: Arquitetura do código: camadas e hexagonal

**Status:** não iniciada
**Vem depois de:** etapa 05
**Formato:** código de verdade, na linguagem que você usa no trabalho

## O desafio

O serviço de notificações que você desenhou na etapa 05 virou um controller de 600 linhas que chama o banco, a fila e o provedor de SMS ao mesmo tempo. Você reorganiza o código em camadas e depois em portas e adaptadores, de forma que dê para trocar o provedor de SMS e testar a regra de negócio sem banco nem rede.

## Conceitos novos

Arquitetura em camadas (controller, serviço, repositório) e seus vazamentos, Clean Architecture e hexagonal (portas e adaptadores), regra de dependência (o domínio não conhece o framework), injeção de dependência, DTO vs entidade, onde mora a regra de negócio, transaction script vs domain model, modelo anêmico, monolito modular por dentro, por que "organizar por camada técnica" e "organizar por funcionalidade" mudam tudo.

## Reusa

Patterns (O6) e testes (O5); o desenho da etapa 05.

## Entregável

O código reorganizado, um diagrama dos módulos e das dependências (Mermaid ou Excalidraw) e um teste da regra de negócio que roda sem infraestrutura.

## Tópicos do roadmap.sh

Layered architectures, Architectural patterns, Policy vs detail, Keep framework code distant, Repositories, DTOs, Transaction script, Anemic models, Boundaries

## Leitura

- **Essencial:** *Get Your Hands Dirty on Clean Architecture* (Tom Hombergs, 2ª ed.), prático e curto.
- **Essencial:** *Fundamentals of Software Architecture* (Richards e Ford, 2ª ed., 2025), capítulos de modularidade, estilos em camadas e monolito modular.
- **Aprofundar:** *Arquitetura Limpa* (Robert C. Martin), partes V e VI.
- **Aprofundar:** *Patterns of Enterprise Application Architecture* (Martin Fowler), capítulos 2 e 9 a 11 (transaction script, domain model, repository).

## Tentativas

| # | Data | Nota | Resultado | Pasta |
|---|------|------|-----------|-------|
