---
description: Mostra a escada, o mapa de habilidades, as notas e atualiza o painel. Use quando o usuário perguntar 'como estou?', 'meu progresso', 'minhas notas' ou pedir o painel.
---

Rode `python3 scripts/painel.py` (atualiza só o `painel.html`) e diga ao usuário para abrir o `painel.html` no navegador, onde estão a escada, o radar de habilidades e os gráficos de notas. Depois leia `progresso/estado.md` e `trilha/README.md` e mostre no terminal, sem alterar nenhum outro arquivo:

1. A escada dos 19 degraus, marcando os concluídos (✅), o atual (👉) e os próximos.
2. O mapa de habilidades em barras ASCII.
3. A evolução das notas, lida de `progresso/notas.md`: a média geral, a última nota, a melhor e a pior etapa, e o critério da rubrica em que costumo perder mais pontos.
4. As lacunas abertas e a próxima ação sugerida.
5. Quantas sessões, tentativas e conceitos estão registrados.

Seja curto.
