---
description: Mostra a escada, o mapa de habilidades, as notas e atualiza o painel. Use quando o usuário perguntar 'como estou?', 'meu progresso', 'minhas notas' ou pedir o painel.
---

Rode `python3 scripts/painel.py` (atualiza só o `painel.html`) e diga ao usuário para abrir o `painel.html` no navegador, onde estão a escada, o radar de habilidades e os gráficos de notas. Depois leia `progresso/estado.md` e `jornada.md` e mostre no terminal, sem alterar nenhum outro arquivo:

1. A jornada (`jornada.md`), marcando os itens concluídos (✅), o atual (👉) e os próximos 3.
2. O mapa de habilidades em barras ASCII.
3. A evolução das notas, lida de `progresso/notas.md`, `progresso/notas-senior.md`, `progresso/notas-dados.md`, `progresso/notas-oficina.md`, `progresso/notas-entrevistas.md` e `progresso/reunioes.md`: a média geral, a última nota, a melhor e a pior etapa, e o critério da rubrica em que costumo perder mais pontos.
4. As lacunas abertas e a próxima ação sugerida.
5. Quantas sessões, tentativas e conceitos estão registrados.

Seja curto.
