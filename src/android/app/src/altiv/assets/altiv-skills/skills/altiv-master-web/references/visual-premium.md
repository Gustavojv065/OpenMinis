# Guia visual ALTIV — consulte apenas na fase de design

## Site comercial eficiente
- Primeiro bloco com marca, título claro, diferenciação e CTA compreensível.
- Evitar grandes espaços verticais vazios, principalmente entre Hero e serviços.
- Seção de serviços escaneável; navegação móvel acessível; cartões com texto suficiente para orientar sem sobrecarregar.
- Use espaçamento consistente (escala de 4/8 px), grids fluidos e um limite de largura para textos longos.
- Tipografia base ~16 px em mobile; títulos fluidos e sem cortes; proporção de linha confortável. Verificar contraste WCAG em texto normal.
- Design de preços: nome, público, valor com unidade, benefícios reais e CTA; nunca inventar métricas, depoimentos ou funcionalidades.

## Acabamento de agência premium
- Preferir identidade consistente, tipografia marcante, iluminação/gradientes deliberados e poucas animações de alta qualidade.
- Cards podem usar `perspective`, gradiente e sombra de contato. Movimento 3D sutil (2° a 5°), desligado em `prefers-reduced-motion` e em cenários de baixo desempenho.
- Não usar tilt baseado exclusivamente em `mousemove`. Ofereça feedback de clique e toque sem comprometer acessibilidade.
- Use `transform` e `opacity` para transições; evite animar propriedades custosas e efeitos contínuos desnecessários.
- Imagem Hero é opcional: só usar quando melhora a mensagem, não como decoração genérica.

## Revisão visual comparativa
Compare a versão atual com a anterior: densidade, primeira dobra, ordem de CTAs, legibilidade real, altura total, cards, contraste, scroll e touch. Cite problemas concretos observados, não notas arbitrárias. Não classificar como melhor só porque a compilação passou.
