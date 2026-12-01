---
name: altiv-3d-motion
description: Crie efeitos 3D sutis, profundidade, sobreposições de imagens, parallax moderado, glassmorphism, luz, glow e microanimações com CSS, SVG, Canvas ou Three.js quando justificável. Use para hero cinematográfico, visual premium 3D, animação scroll, cards em camadas e interatividade visual em sites Android.
version: 1.0.0
---
# ALTIV 3D & Motion — camadas, profundidade e animação

## Princípio de qualidade
Efeito é reforço de narrativa, não substituto de boa interface. Preferir **CSS + SVG** a WebGL para efeitos simples. Introduzir `three`/`@react-three/fiber` somente quando houver 3D realmente interativo, autorização e desempenho aceitável.

## Receitas visuais aprovadas
1. **Hero em camadas**: foto de fundo otimizada + overlay gradiente + conteúdo nítido + elemento decorativo em plano separado (`position:absolute`, `z-index` disciplinado, `pointer-events:none`).
2. **Depth cards**: bordas e luz suaves, transformações `translateY/rotate` pequenas e hover que também funciona com foco de teclado.
3. **Glassmorphism**: superfícies semitransparentes e `backdrop-filter` apenas quando contraste for preservado; fallback sólido para navegadores inferiores.
4. **Elementos recortados**: imagem foreground com recorte legítimo/PNG ou WebP com alpha, sombras coerentes e sem criar figura quebrada ou cortada.
5. **Reveal discreto**: preferir CSS; usar IntersectionObserver só quando necessário, sem esconder conteúdo se JS falhar.
6. **Vídeo hero**: poster presente, sem autoplay sonoro, mobile `playsinline`, fallback estático e tamanho restrito.

## Proteções técnicas
- Não instalar dependência pesada apenas para sombra, tilt ou animação de texto.
- Respeitar `prefers-reduced-motion`; para mobile low-end oferecer renderização estática e evitar WebGL sempre ativo.
- Animar preferencialmente `transform` e `opacity`, não layout em loop. Evitar background-video 4K, filtros enormes e parallax que prejudique scroll.
- Camadas não podem bloquear CTA, seleção de texto, menu ou navegação. Controlar `isolation`, stacking context e clique.
- Testar em 360 e 390px; check de overflow horizontal e CLS. Não inventar suporte do aparelho.

## Checklist final
CTA clicável; textos contrastados; 3D não invade conteúdo; performance aceitável; comportamento com movimento reduzido; fallback sem JS; hero mobile compacto; botão de pausa para movimento relevante quando necessário.

## Exemplo de execução
'Quero carro recortado flutuando diante de uma foto de garagem no Hero': planejar layers (`background`, overlay, figura PNG com transparência, texto, CTA), respeitar perspectiva/luz, evitar posicionamento fixo em pixel, verificar corte no mobile.

## Regras ALTIV obrigatórias
- Responder em português brasileiro; trabalhar de maneira incremental e econômica em tokens/API.
- **Antes de editar**: identificar projeto/pasta explicitamente selecionado e tarefa autorizada; inspecionar `pwd`, estrutura, `git status`, remoto e branch se for Git. Sem seleção explícita, permanecer em diagnóstico/leitura.
- Não assumir que o repo-guard do OpenCode protege o Open Minis ou Claude Code. Não executar autoautorizações. Não tocar em outros repositórios.
- Não alterar infraestrutura, banco, configurações globais, credenciais, produção ou serviços externos sem autorização específica. Nenhum commit, push, PR, merge, deploy, reset ou limpeza destrutiva sem escopo e permissão adequados. Nunca forçar push.
- Preservar recursos já aprovados e correções de tela preta, autenticação, roteamento e prévia. Não inventar dados de clientes, conteúdo, provas sociais ou funcionamento de botões.
- Usar recursos locais/gratuitos primeiro; não ativar faturamento, assinatura, APIs pagas nem Cloudflare. Se a operação usar API que pode cobrar, explicitar antes o risco e pedir autorização para esse consumo específico.
- Não expor nem copiar segredos de `.env`, tokens ou chaves. Preferir pequenas alterações e registrar evidências dos testes que **realmente** foram executados.