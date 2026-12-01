---
name: altive-3d-motion-design
description: Microanimações e efeitos 3D sutis com acessibilidade e desempenho em Android e desktop.
version: 1.0.0
---
# ALTIVE 3D e Motion Design

Use ao criar interfaces premium com profundidade ou animação.

- Prefira CSS transform, perspective, sombras e transições leves a bibliotecas pesadas quando o efeito for apenas decorativo.
- Respeite prefers-reduced-motion e teclado/foco. Movimentos nunca podem ocultar texto, bloquear botões ou prejudicar o formulário.
- Faça lazy loading de assets decorativos e reduza efeitos em aparelhos de menor capacidade. Evite jank em Android de 4 GB.
- Planeje fallback estático quando 3D/Canvas/WebGL não estiver disponível.
- Execute build e verifique comportamento visual real; não trate a presença de uma classe CSS como prova de animação funcionando.