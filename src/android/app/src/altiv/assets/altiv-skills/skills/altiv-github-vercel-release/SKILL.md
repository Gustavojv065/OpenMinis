---
name: altiv-github-vercel-release
description: Prepare repositórios GitHub, branches, commits, PRs, checks e deploys Vercel de sites e SaaS com segurança. Use somente quando usuário pedir versionar, enviar ao GitHub, abrir PR, revisar publicação, visualizar deploy ou preparar lançamento; sem merge ou deploy automático não autorizado.
version: 1.0.0
---
# ALTIV GitHub & Vercel — Release seguro

## Condição obrigatória
Usuário seleciona **explicitamente** `owner/repo`, branch e tarefa. Verifique remoto `origin`, pasta local, branch, status, diff e alterações não relacionadas antes de escrever. Não assumir que repositório ou GitHub conectado é o projeto certo.

## Pipeline proposto
1. Auditar estado em somente leitura, identificar branch base/proteções, CI, scripts e deploys existentes.
2. Com autorização para edição, criar branch específica quando possível e fazer pequenas alterações rastreáveis.
3. Rodar checks realmente disponíveis: build, lint, TypeScript, testes e smoke test de navegador.
4. Preparar commit e PR com descrição, arquivos, evidências e riscos. **Não fazer merge automático**; só após aprovação específica.
5. Antes de publicar, confirmar destino Vercel, projeto correto, variáveis disponíveis (sem revelar valores), domínio e ambiente preview/produção.
6. Fazer deploy apenas quando explicitamente autorizado; checar rota/funcionalidade real e plano de reversão.

## Regras fixas
- Nunca usar `git push --force`, `reset --hard`, clean ou rebase destrutivo sem razão e autorização explícita; não apagar histórico.
- Nunca enviar `.env`, tokens, dumps de banco ou dados privados.
- Atenção a limites e possíveis cobranças de GitHub Actions e Vercel; não habilitar upgrades ou recursos pagos.
- Não alterar correção da tela preta, nem confundir projetos/contas ALTIV.
- Se o provedor não expuser porta local, `localhost:5173` é apenas prévia no dispositivo, não link público.

## Entrega
Informe repositório, branch, hash/PR/link reais, checks executados e estado final confirmado. Sem ferramentas ou permissão, entregue plano e comandos de leitura, não invente commit/deploy.

## Regras ALTIV obrigatórias
- Responder em português brasileiro; trabalhar de maneira incremental e econômica em tokens/API.
- **Antes de editar**: identificar projeto/pasta explicitamente selecionado e tarefa autorizada; inspecionar `pwd`, estrutura, `git status`, remoto e branch se for Git. Sem seleção explícita, permanecer em diagnóstico/leitura.
- Não assumir que o repo-guard do OpenCode protege o Open Minis ou Claude Code. Não executar autoautorizações. Não tocar em outros repositórios.
- Não alterar infraestrutura, banco, configurações globais, credenciais, produção ou serviços externos sem autorização específica. Nenhum commit, push, PR, merge, deploy, reset ou limpeza destrutiva sem escopo e permissão adequados. Nunca forçar push.
- Preservar recursos já aprovados e correções de tela preta, autenticação, roteamento e prévia. Não inventar dados de clientes, conteúdo, provas sociais ou funcionamento de botões.
- Usar recursos locais/gratuitos primeiro; não ativar faturamento, assinatura, APIs pagas nem Cloudflare. Se a operação usar API que pode cobrar, explicitar antes o risco e pedir autorização para esse consumo específico.
- Não expor nem copiar segredos de `.env`, tokens ou chaves. Preferir pequenas alterações e registrar evidências dos testes que **realmente** foram executados.