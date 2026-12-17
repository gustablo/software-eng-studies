# Etapa NN: título — tentativa XX

**Data de início:** AAAA-MM-DD
**Status:** em andamento

> Aqui fica a solução do jeito que eu dei, com os erros. As correções ficam no `revisao.md`.

## Aquecimento

Perguntas sobre etapas anteriores e como respondi.

## Briefing

O problema como o "cliente" apresentou.

## Produto

- **Quem usa:**
- **Qual dor resolve:**
- **Métrica de sucesso:**
- **MVP:**
- **Fora do escopo:**

## Requisitos e estimativas

- **Funcionais:**
- **Não funcionais:**
- **Estimativas (usuários, requisições/s, armazenamento):**

## Desenho

### Diagrama

```mermaid
flowchart LR
  cliente --> api
```

### Decisões e porquês

| Decisão | Por quê | Trade-off |
|---------|---------|-----------|

## Modelo de dados

> Fase obrigatória: sem as tabelas desenhadas, o critério "Dados" vale no máximo metade.

### Tabelas

```mermaid
erDiagram
  USUARIO ||--o{ LINK : cria
```

(colunas, tipos, PK, FK e restrições; em NoSQL: partition key, sort key e índices secundários)

### Queries principais e padrão de acesso

| Query | Frequência | Índice que atende |
|-------|------------|-------------------|

### Banco escolhido

- **Banco (específico: Postgres, DynamoDB, Cassandra...):**
- **Por quê:**
- **O que daria errado com a alternativa:**
- **Como cresce (réplicas, particionamento, shard key):**

## Decisões questionadas

| Pergunta do mentor | Minha defesa | Mantive ou mudei? |
|--------------------|--------------|-------------------|

## Iterações do desenho

| Versão | Imagem | O que mudou | Feedback do mentor |
|--------|--------|-------------|--------------------|

## Reviravolta

O que mudou e como adaptei o desenho.

## Dicas usadas

| Fase | Nível (1 pergunta, 2 direção, 3 resposta) | Sobre o quê |
|------|-------------------------------------------|-------------|

## Dúvidas que surgiram

- 
