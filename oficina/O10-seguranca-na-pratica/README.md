# Oficina O10: Segurança na prática

**Status:** não iniciada
**Vem depois de:** etapa 08
**Formato:** código de verdade, na linguagem que você usa no trabalho

## O desafio

Você implementa o login e as permissões da API de arquivos da etapa 08 e depois recebe um relatório de pentest com 6 achados. Para cada um, você explora o problema no seu próprio código, corrige e escreve o teste que impede que ele volte.

## Conceitos novos

Hash de senha (bcrypt, argon2, por que não MD5 ou SHA), sessão com cookie vs JWT (expiração, refresh token, revogação, onde guardar no navegador), OAuth 2 e OIDC na prática (authorization code + PKCE), autorização (RBAC e checagem por recurso; IDOR), OWASP Top 10 (injeção, XSS, CSRF, SSRF, controle de acesso quebrado, configuração insegura), validação e sanitização de entrada, CORS e CSP, segredos fora do código, rate limit e bloqueio no login, princípio do menor privilégio.

## Reusa

Autenticação e autorização (E08), rate limiter (E03), API (O1).

## Entregável

O código corrigido, um teste para cada achado e uma tabela "achado, risco, como explorei, como corrigi".

## Tópicos do roadmap.sh

Authentication, JWT, OAuth, OpenID, Cookie-based auth, bcrypt, OWASP risks, CORS, CSP, Web security, API security best practices

## Leitura

- **Essencial:** OWASP Top 10 e o *OWASP Cheat Sheet Series* (cheatsheetseries.owasp.org), grátis. Leia os de autenticação, sessão e autorização.
- **Essencial:** *API Security in Action* (Neil Madden).
- **Aprofundar:** *OAuth 2 in Action* (Justin Richer e Antonio Sanso).
- **Aprofundar:** *Web Application Security* (Andrew Hoffman, 2ª ed., 2024).

## Tentativas

| # | Data | Nota | Resultado | Pasta |
|---|------|------|-----------|-------|
