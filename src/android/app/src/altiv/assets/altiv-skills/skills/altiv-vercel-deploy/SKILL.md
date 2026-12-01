---
name: altiv-vercel-deploy
description: "Planeja deploys, variáveis de ambiente e diagnóstico de builds Vercel com GitHub e validação."
version: 1.0.0
---
# ALTIV - Deploy e diagnóstico Vercel

## Protocolo da skill recuperada

Identifique projeto, repositório, branch, framework, ambiente e erro de build. Use logs e integrações
Vercel autorizadas quando existentes; sem conexão, analise mensagens trazidas pelo usuário e produza
correção/procedimento, sem afirmar deployment concluído. Priorize Preview Deployment ligado a PR; só
promover para produção após aprovação e teste. Revise variáveis sem expor valores, domínio, rotas,
autenticação, redirects e cache. Não altere Supabase produção nem use recursos pagos/Cloudflare por
padrão. Confirme URL real de Preview e status do deploy antes de enviar link.

# ALTIV - Deploy e diagnóstico Vercel

**Referência de capacidade:** Vercel. Esta skill é independente e não é um plugin oficial nem copia conexões do ChatGPT.

**Exemplo:** Investigue por que meu deploy Vercel mostra tela preta sem alterar produção.

**Como usar:** habilite a skill no Mobile Agent e peça uma tarefa relacionada. Ações externas dependem de ferramentas e credenciais autorizadas separadamente.