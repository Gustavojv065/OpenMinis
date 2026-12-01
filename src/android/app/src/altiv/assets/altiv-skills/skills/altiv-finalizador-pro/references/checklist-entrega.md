# Checklist de entrega — ALTIV

## Visual e experiência
- Desktop e mobile reais: 320, 360, 390, 768 e 1280px, se os recursos permitirem.
- Hero: legibilidade, CTA visível, sem manchas de glow nem overlays indevidos.
- Sem overflow horizontal, espaços gigantes ou letras minúsculas no smartphone.
- Menu funciona, links com destinos válidos, anchors corretas, botão WhatsApp verificado.
- Componentes consistentes; formulários com estados de erro/sucesso.
- Acessibilidade: heading hierarchy, alt text, labels, foco, teclado, contraste,
  alvos de toque confortáveis, redução de movimento.
- Motion e 3D: usar transform/opacity quando possível, evitar blur pesado e
  parallax prejudicial em mobile; verificar reduced-motion.
- Depoimentos, métricas e preços: não inventar comprovações comerciais.

## Código
- Verificar se há build/lint/TypeScript/testes disponíveis em `package.json`.
- Rodar e registrar comando, saída resumida e status de sucesso/falha.
- Não modificar ESLint globalmente só para silenciar erros.
- Evitar warnings relevantes, dependências não utilizadas e regressão na prévia.
- Testar refresh de rota (quando aplicável) para prevenir tela preta.

## Performance e SEO
- Imagens com dimensão, compressão, formatos adequados e licença registrada.
- Lazy-load quando cabível, alt text e posters para vídeo.
- Título único, descrição útil, estrutura semântica, OG quando solicitado.
- Lighthouse/LCP/CLS apenas como 'medidos' se de fato executados; nunca inventar nota.

## Segurança e publicação
- Não commitar `.env`, tokens, credenciais, dados reais ou backups privados.
- Conferir histórico/diff e repositório correto antes de publicar.
- Validar build e CI do commit atual, não apenas de commits anteriores.
- Se app SaaS: autenticação, autorização e RLS multitenant são gates específicos,
  preferencialmente testados em ambiente seguro. Não alterar produção automaticamente.
- Deploy sempre condicionado a autorização explícita e ambiente correto.
