# Oficina O1: A web na prática: sua primeira API

**Status:** não iniciada
**Vem depois de:** início da jornada (antes da etapa 01)
**Formato:** código de verdade, na linguagem que você usa no trabalho

## O desafio

Um pequeno estúdio de pilates quer parar de anotar agendamentos no caderno. Você vai construir uma API simples de agendamentos (criar, listar, remarcar e cancelar) e usá-la pelo terminal com `curl` e pelo DevTools do navegador.

A oficina termina com a pergunta mais clássica de entrevista júnior: **"o que acontece quando você digita google.com no navegador e aperta Enter?"**. Você responde em voz alta, passo a passo, e depois confere cada passo com as ferramentas:

```
cache do navegador e do SO ─▶ DNS (dig google.com) ─▶ TCP 3-way handshake (SYN, SYN-ACK, ACK)
 ─▶ TLS handshake e certificado (curl -v, o cadeado do navegador) ─▶ HTTP GET ─▶ servidor
 ─▶ resposta (status, headers, HTML) ─▶ navegador monta a página e busca CSS, JS e imagens
```

## Conceitos novos

Arquitetura cliente-servidor, o caminho de uma requisição na prática (DNS e resolução de nomes, TCP e o 3-way handshake, TCP vs UDP e quando cada um serve, TLS: handshake, certificados digitais e autoridades certificadoras, HTTP), métodos HTTP e quais são idempotentes, status codes (2xx, 4xx, 5xx) e quando usar cada um, headers, JSON, design de recursos REST, validação de entrada, paginação e filtros, cookies, CORS, ferramentas (`curl`, DevTools, logs do servidor).

## Reusa

—

## Entregável

Uma API funcionando com 4 ou 5 endpoints, um arquivo com exemplos de `curl` e a resposta, nas suas palavras, de "o que acontece quando você digita google.com e aperta Enter", com a saída de `dig` e de `curl -v` mostrando cada passo.

## Tópicos do roadmap.sh

How does the internet work, What is HTTP, DNS, TCP/UDP, HTTPS, TLS/SSL, Browsers and how they work, REST, JSON APIs, HTTP status codes, CORS, Learn about APIs

## Leitura

- **Comece por aqui (grátis, em português):** o artigo do TabNews "O que acontece quando você digita uma URL e aperta Enter, com saídas reais do curl" e os episódios #123 e #124 da série "Introdução a Redes" do Akitando. Os links estão em [livros.md](../../referencias/livros.md#grátis-e-em-português-os-temas-do-vídeo).
- **Essencial:** *High Performance Browser Networking* (Ilya Grigorik), capítulos 2 (TCP) e 4 (TLS), e os de HTTP/1.1–2. Grátis em hpbn.co.
- **Essencial:** Guia de HTTP da MDN (developer.mozilla.org/pt-BR/docs/Web/HTTP), grátis e em português.
- **Aprofundar:** *Redes de Computadores e a Internet* (Kurose e Ross), capítulos 2 e 3 (camada de aplicação, e camada de transporte: TCP, UDP e o handshake).
- **Aprofundar:** *The Design of Web APIs* (Arnaud Lauret), para desenhar recursos e contratos.
- **Aprofundar (grátis, em inglês):** o repositório alex/what-happens-when no GitHub, a resposta mais completa à pergunta do google.com; e os zines de Julia Evans (*Networking! ACK!*, *How DNS Works*).

## Tentativas

| # | Data | Nota | Resultado | Pasta |
|---|------|------|-----------|-------|
