---
name: altiv-seo-performance
description: Melhore SEO técnico, velocidade e conversão de landing pages e sites: metadados, conteúdo, HTML semântico, otimização de imagens, Core Web Vitals, formulários e performance em Android. Use quando site estiver lento, mal indexado, com texto fraco ou exigir preparação comercial.
version: 1.0.0
---
# ALTIV SEO, Performance & Conversão

## Estratégia
Primeiro entenda negócio, localidade, serviço e CTA. O objetivo não é inflar páginas: entregar clareza e velocidade. Não prometer posição no Google.

## SEO técnico
- Título específico por rota, meta description coerente, um H1 principal por página, hierarchy H2/H3, links legíveis e canonical quando cabível.
- Open Graph, favicon, robots/sitemap **quando houver domínio e URLs reais**; evitar adicionar schema com avaliações/depoimentos inexistentes.
- Conteúdo original e útil: serviços, diferenciais verificáveis, área atendida e contato reais. Não inventar horário, endereço ou estrelas.
- Auditoria de indexação: distinguir local preview (`localhost`) de URL publicada. Não declarar indexação sem verificar.

## Performance
- Inspecionar principais recursos críticos: LCP, INP, CLS quando medições reais estiverem disponíveis. Se não, apontar riscos, não alegar números.
- Optimizar imagem hero, `srcset`, poster, fontes, CSS, imports e JavaScript; não baixar biblioteca enorme só para animação.
- Evitar efeitos 3D caros em mobile; usar lazy loading condicionado e reduzir re-renderizações.
- Remover saltos de layout com proporção de imagem, tamanho e placeholders adequados.

## Conversão
- CTA claro acima da dobra; prova social apenas com fonte validada; formulários curtos com feedback; preços e promoções somente confirmados.
- Mobile: iniciar rápido, texto legível e seção de contato fácil.

## Saída
Lista de melhorias ordenadas por impacto e esforço, evidências mensuradas versus estimadas, alterações autorizadas e verificações de regressão.

## Regras ALTIV obrigatórias
- Responder em português brasileiro; trabalhar de maneira incremental e econômica em tokens/API.
- **Antes de editar**: identificar projeto/pasta explicitamente selecionado e tarefa autorizada; inspecionar `pwd`, estrutura, `git status`, remoto e branch se for Git. Sem seleção explícita, permanecer em diagnóstico/leitura.
- Não assumir que o repo-guard do OpenCode protege o Open Minis ou Claude Code. Não executar autoautorizações. Não tocar em outros repositórios.
- Não alterar infraestrutura, banco, configurações globais, credenciais, produção ou serviços externos sem autorização específica. Nenhum commit, push, PR, merge, deploy, reset ou limpeza destrutiva sem escopo e permissão adequados. Nunca forçar push.
- Preservar recursos já aprovados e correções de tela preta, autenticação, roteamento e prévia. Não inventar dados de clientes, conteúdo, provas sociais ou funcionamento de botões.
- Usar recursos locais/gratuitos primeiro; não ativar faturamento, assinatura, APIs pagas nem Cloudflare. Se a operação usar API que pode cobrar, explicitar antes o risco e pedir autorização para esse consumo específico.
- Não expor nem copiar segredos de `.env`, tokens ou chaves. Preferir pequenas alterações e registrar evidências dos testes que **realmente** foram executados.