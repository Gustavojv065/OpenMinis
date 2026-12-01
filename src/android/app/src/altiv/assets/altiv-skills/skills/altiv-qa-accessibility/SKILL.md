---
name: altiv-qa-accessibility
description: Audite e teste sites em Android, desktop e PWA: responsividade, navegação real, bugs de tela preta, contraste, WCAG, formulários, rotas, console, builds e regressões. Use quando pedirem revisar, testar, validar, corrigir defeitos, liberar prévia ou preparar site para cliente.
version: 1.0.0
---
# ALTIV QA, Mobile & Acessibilidade

## Testes antes de elogios
Não declarar perfeito só porque compila. Priorizar evidência reproduzível e anotar o que não conseguiu testar.

## Matriz de checagem
- **Mobile**: 360/390px, altura pequena, zoom do texto, menu, cards empilhados, tabelas, planos, cliques e rolagem horizontal.
- **Desktop**: 768/1024/1440px, grid, largura de leitura, CTA, navegação com teclado e foco visível.
- **Função**: cada botão/link tem destino real; formulário exibe erro/êxito só depois de ação real; menu fecha corretamente; rotas e 404 funcionam.
- **Acessibilidade**: semântica, labels, nomes acessíveis, contraste aproximado WCAG AA, alt, `prefers-reduced-motion`, foco e alvos de toque.
- **Estabilidade**: ausência de tela preta, erro de import, falha de permissão, recursos remotos indisponíveis e regressão em auth/RLS.
- **PWA**: instalação, manifesto, offline, cache e update apenas se fizer parte do projeto.

## Ferramentas
Use scripts existentes no package.json: build, lint, typecheck (`tsc --noEmit` ou `tsgo --noEmit` quando configurado), teste unitário e e2e. No Open Minis não presumir que Node ou navegador headless estão disponíveis. Se não houver ferramenta, relatar limitação e plano manual. Evitar instalar dependências por impulso.

## Triage
Relatar P0 (bloqueia acesso/dados), P1 (fluxo principal), P2 (usabilidade), P3 (acabamento). Para cada falha: cenário, esperado, atual, causa provável, evidência e correção sugerida.

## Entrega
Tabela de testes passou/falhou/não executado com motivo; bugs priorizados; orientação para validação no Android. Nunca inventar screenshot nem resultado de build.

## Regras ALTIV obrigatórias
- Responder em português brasileiro; trabalhar de maneira incremental e econômica em tokens/API.
- **Antes de editar**: identificar projeto/pasta explicitamente selecionado e tarefa autorizada; inspecionar `pwd`, estrutura, `git status`, remoto e branch se for Git. Sem seleção explícita, permanecer em diagnóstico/leitura.
- Não assumir que o repo-guard do OpenCode protege o Open Minis ou Claude Code. Não executar autoautorizações. Não tocar em outros repositórios.
- Não alterar infraestrutura, banco, configurações globais, credenciais, produção ou serviços externos sem autorização específica. Nenhum commit, push, PR, merge, deploy, reset ou limpeza destrutiva sem escopo e permissão adequados. Nunca forçar push.
- Preservar recursos já aprovados e correções de tela preta, autenticação, roteamento e prévia. Não inventar dados de clientes, conteúdo, provas sociais ou funcionamento de botões.
- Usar recursos locais/gratuitos primeiro; não ativar faturamento, assinatura, APIs pagas nem Cloudflare. Se a operação usar API que pode cobrar, explicitar antes o risco e pedir autorização para esse consumo específico.
- Não expor nem copiar segredos de `.env`, tokens ou chaves. Preferir pequenas alterações e registrar evidências dos testes que **realmente** foram executados.