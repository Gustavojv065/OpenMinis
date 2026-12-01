---
name: altiv-backend-api
description: Desenvolva backend confiável para sites, SaaS e PWAs: endpoints Node/TypeScript, validação, autenticação, formulários reais, envio de mensagens, webhooks, filas simples e integração segura com serviços. Use quando houver necessidade de lógica no servidor, dados persistidos, APIs e automações de negócio.
version: 1.0.0
---
# ALTIV Backend & APIs — lógica de servidor confiável

## Quando usar
Quando houver dados persistentes, autenticação, ações privilegiadas, formulários com envio real, webhooks ou integrações externas. Para site estático simples, evitar backend sem necessidade.

## Desenho e implementação
- Levantar contrato: rota, método, payload, validação, erros, resposta, autenticação, autorização, limite de abuso e logs.
- Reutilizar a stack/server existente. Node/TypeScript e Vercel Functions são opções, mas confirmar infraestrutura e planos gratuitos antes.
- Separar `controller/handler`, serviço de domínio, validação, camada de persistência. Nunca confiar em entrada vinda do browser.
- Autenticação de sessão/token verificada no servidor; autorização por usuário e tenant em **cada** operação. Não permitir IDOR por parâmetro de cliente.
- Webhooks: verificar assinatura, idempotência, retries seguros e segredo apenas no servidor.
- Formulários: validação, antispam, tratamento de erro, confirmação apenas após persistência/envio real e política de dados pessoais.
- CORS restrito quando aplicável, headers seguros, limites de payload e mensagens sem expor stack trace.
- Observar impacto em LGPD e retenção de dados; não registrar CPF, token, documento ou conteúdo sensível em logs de debug.

## Testes de contrato
Exigir casos de sucesso, payload inválido, usuário não autenticado, tenant errado, erro do provedor, timeout e repetição/idempotência. Distinguir mock de execução real.

## Entrega
Mapa de endpoints e variáveis de ambiente por **nome** (nunca valores), teste executado, limites conhecidos e instruções de operação. Não fazer deploy nem habilitar cobrança sem autorização específica.

## Regras ALTIV obrigatórias
- Responder em português brasileiro; trabalhar de maneira incremental e econômica em tokens/API.
- **Antes de editar**: identificar projeto/pasta explicitamente selecionado e tarefa autorizada; inspecionar `pwd`, estrutura, `git status`, remoto e branch se for Git. Sem seleção explícita, permanecer em diagnóstico/leitura.
- Não assumir que o repo-guard do OpenCode protege o Open Minis ou Claude Code. Não executar autoautorizações. Não tocar em outros repositórios.
- Não alterar infraestrutura, banco, configurações globais, credenciais, produção ou serviços externos sem autorização específica. Nenhum commit, push, PR, merge, deploy, reset ou limpeza destrutiva sem escopo e permissão adequados. Nunca forçar push.
- Preservar recursos já aprovados e correções de tela preta, autenticação, roteamento e prévia. Não inventar dados de clientes, conteúdo, provas sociais ou funcionamento de botões.
- Usar recursos locais/gratuitos primeiro; não ativar faturamento, assinatura, APIs pagas nem Cloudflare. Se a operação usar API que pode cobrar, explicitar antes o risco e pedir autorização para esse consumo específico.
- Não expor nem copiar segredos de `.env`, tokens ou chaves. Preferir pequenas alterações e registrar evidências dos testes que **realmente** foram executados.