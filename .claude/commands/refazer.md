---
description: Nova tentativa de uma etapa já feita, sem apagar as anteriores. Use quando o usuário disser 'quero refazer a 3' ou 'fazer de novo o encurtador'.
argument-hint: número da etapa
---

O usuário quer refazer a etapa $ARGUMENTS. Use a skill mentor-engenharia e siga o CLAUDE.md.

1. Encontre a pasta `trilha/$ARGUMENTS-*`. Se ele não disse o número, pergunte.
2. Leia as tentativas anteriores dela, mas não mostre as soluções antigas ao usuário.
3. Crie a próxima `tentativa-XX`, sem tocar nas anteriores.
4. Conduza a etapa inteira de novo, com um briefing em contexto diferente do anterior e uma reviravolta diferente.
5. Na revisão, dê a nota pela rubrica e compare critério por critério com as tentativas anteriores: a nota antes e agora, o que melhorou e o que ainda falta. Só no fim, se ele quiser, mostre as soluções antigas lado a lado.

Refazer uma etapa não muda a posição atual da trilha em `progresso/estado.md`, só o mapa de habilidades.
