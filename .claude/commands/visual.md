---
description: Explica um conceito ou fluxo com diagramas e cria a nota visual. Use quando o usuário disser 'não entendi X', 'me explica X', 'desenha X' ou 'como funciona X?'.
argument-hint: conceito, fluxo ou parte do desafio
---

Explique de forma visual: $ARGUMENTS

Siga a seção "Visual primeiro" da skill mentor-engenharia.

1. No terminal: um diagrama ASCII curto, mais no máximo 3 linhas de texto.
2. Pergunte uma coisa para checar se ele entendeu (modo socrático).
3. Crie ou atualize `conceitos/<conceito>.md` a partir de `templates/conceito.md`, com os diagramas Mermaid (imagem geral, passo a passo, antes e depois) e a linha em `conceitos/README.md`.
4. Diga em uma linha que dá para abrir a nota no GitHub para ver os diagramas renderizados, ou colar o Mermaid no Excalidraw para editar.

Se $ARGUMENTS estiver vazio, faça isso com o conceito central da fase atual do desafio.
