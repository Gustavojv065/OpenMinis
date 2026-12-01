---
name: altiv-ui-ux
description: Use para revisar e modernizar interfaces web/PWA ALTIV com design premium, navegação intuitiva e responsividade, preservando a funcionalidade existente.
version: 1.0.0
---
# Design ALTIV: premium sem quebrar o produto

- Primeiro ler o layout real, screenshots enviadas e a arquitetura do repo. Se houver imagem de referência aprovada pelo usuário, tratá-la como alvo visual mensurável: tamanhos de cards, espaçamentos, alinhamentos e hierarquia.
- Priorizar densidade útil: área de trabalho compacta, navegação clara, cards acionáveis, ações principais visíveis; esconder menus laterais quando apropriado ao contexto mobile.
- Usar efeitos discretos de profundidade/3D, sombra, animações leves e estados de carregamento/erro, sem custo elevado de performance.
- Respeitar responsividade, acessibilidade WCAG, contraste e tamanhos de toque; revisar especialmente textos apagados e telas longas.
- Não alterar pipelines de renderização que poderiam criar tela preta; verificar importações, hydration, suspense, providers, rotas e build após UI changes.
- Separar proposta visual de implementação: mudanças somente via PR GitHub e conferência de Preview Vercel; publicar em produção apenas com autorização.
- O usuário pode pedir plugins de Figma, UI UX Designer e afins; usar apenas quando disponíveis e adequados, sem assumir que são internos ao ALTIV DEV Assistant.