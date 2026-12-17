---
description: Registra a sessão, atualiza o progresso e faz commit + push. Use quando o usuário disser 'salva', 'vou parar', 'por hoje é isso', 'fechou' ou se despedir.
---

Salve tudo seguindo o CLAUDE.md:

1. Complete o `solucao.md` (e o `revisao.md`, se a tentativa fechou) da tentativa atual com o que aconteceu desde o último registro.
2. Procure imagens novas na pasta `imagens/` da tentativa e referencie-as no `solucao.md`.
3. Crie ou atualize as notas em `conceitos/` dos conceitos ensinados nesta sessão.
4. Atualize os status nos READMEs do item (etapa, missão, treino de dados, oficina ou entrevista) e do índice dele (`trilha/README.md`, `senior/README.md`, `dados/README.md`, `oficina/README.md` ou `entrevistas/README.md`), se mudaram. Registre a rodada de reunião da sessão em `progresso/reunioes.md`, se ainda não estiver lá.
5. Atualize `progresso/estado.md`: etapa atual, tentativa atual, fase em que paramos, mapa de habilidades, lacunas abertas e próxima ação.
6. Adicione uma linha em `progresso/historico.md`.
7. Rode `python3 scripts/painel.py` para atualizar o `painel.html`.
8. `git add -A`, commit com a mensagem no formato do CLAUDE.md e `git push`.

No fim, diga em 2 ou 3 linhas o que foi salvo e qual é a próxima ação.

$ARGUMENTS
