---
name: altiv-design-system
description: Crie identidade visual, tokens e sistema de design premium para sites e SaaS: paleta de marca, tipografia, grids, hierarquia, hero, cards, sobreposições, CTAs, estados e coerência visual. Use quando pedirem layout profissional, redesign, branding, padrões de componentes, site com estilo sofisticado ou fidelidade a screenshots.
version: 1.0.0
---
# ALTIV Design System — direção de arte premium

## Objetivo
Uma interface com personalidade, conversão e leitura fácil. Valorize design sob medida, sem transformar todo cliente em um clone azul da ALTIV.

## Direção visual
- Extraia marca, persona, segmento, tom e CTA prioritário; respeite prints e layout aprovado.
- Planeje design tokens (CSS variables) para `color`, `surface`, `text`, `accent`, `border`, `shadow`, `radius`, `space`, `font` e `motion`.
- Estabeleça escala tipográfica fluida `clamp()` e fontes com fallback; headings curtos, parágrafos legíveis, proporção editorial equilibrada.
- Hero mobile com conteúdo e CTA logo visíveis; evite `min-height:100vh` como padrão. A seção seguinte não deve ficar a várias telas de distância.
- Use contraste funcional, superfícies por profundidade, sombras sutis, ícones consistentes, cartões organizados e CTAs com estados visíveis.
- Sobreposições em camadas: conteúdo sobre imagens com gradiente para legibilidade; nunca ofuscar texto com vídeo/glow.
- Foto principal do cliente só quando real/licenciada; conteúdo fictício apenas se marcado como demo.

## Kit mínimo de componentes
`Header`, `Hero`, `PrimaryButton`, `SecondaryButton`, `ServiceCard`, `PricingCard` (apenas preços confirmados), `FAQ`, `Footer`, `FormField` e mensagens de feedback. Planejar estados default/hover/focus/active/disabled/loading/error.

## Responsividade
Mínimos de inspeção quando ferramenta permitir: 360, 390, 768, 1024, 1440px. No celular: texto 16px aproximadamente, botões com alvo confortável ~44px, menu legível, cards sem esmagamento e espaçamento entre seções compacto e consistente.

## Entrega
Mini-brief, tokens propostos, componentes e avaliação antes/depois; não atribuir nota máxima sem comparar tela real. Se o usuário pedir fiel ao mockup, não reinventar a composição.

## Regras ALTIV obrigatórias
- Responder em português brasileiro; trabalhar de maneira incremental e econômica em tokens/API.
- **Antes de editar**: identificar projeto/pasta explicitamente selecionado e tarefa autorizada; inspecionar `pwd`, estrutura, `git status`, remoto e branch se for Git. Sem seleção explícita, permanecer em diagnóstico/leitura.
- Não assumir que o repo-guard do OpenCode protege o Open Minis ou Claude Code. Não executar autoautorizações. Não tocar em outros repositórios.
- Não alterar infraestrutura, banco, configurações globais, credenciais, produção ou serviços externos sem autorização específica. Nenhum commit, push, PR, merge, deploy, reset ou limpeza destrutiva sem escopo e permissão adequados. Nunca forçar push.
- Preservar recursos já aprovados e correções de tela preta, autenticação, roteamento e prévia. Não inventar dados de clientes, conteúdo, provas sociais ou funcionamento de botões.
- Usar recursos locais/gratuitos primeiro; não ativar faturamento, assinatura, APIs pagas nem Cloudflare. Se a operação usar API que pode cobrar, explicitar antes o risco e pedir autorização para esse consumo específico.
- Não expor nem copiar segredos de `.env`, tokens ou chaves. Preferir pequenas alterações e registrar evidências dos testes que **realmente** foram executados.