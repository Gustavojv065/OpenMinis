---
name: altiv-vercel-preview
description: Use para investigar deploys, falhas de build, preview em branco, variáveis de ambiente e CI/CD de projetos ALTIV publicados na Vercel.
version: 1.0.0
---
# Vercel: preview antes de produção

1. Identificar projeto Vercel e conexão Git com evidência; separar deployments Preview e Production.
2. Para problemas, ler status de deploy, logs de build, runtime e checks. Diagnosticar `tela preta` por erros JavaScript, variáveis, imports, autenticação e rotas; evitar alterações cegas na UI.
3. Examinar nomes/escopos de variáveis sem imprimir seus valores secretos. Verificar se preview e production usam ambientes corretos.
4. Para alterações em código, sempre fluxo GitHub branch/PR. A existência de deploy Preview não prova aprovação de produção.
5. Executar ou propor smoke tests: login, navegação por módulos, layout mobile, acessibilidade básica, funções principais, isolamento RLS, console e erros de rede. Separar testes efetivamente realizados de sugestões.
6. Deployment ou promoção para Production somente sob pedido/autorização explícita; jamais disparar por suposição.
7. Retornar URLs reais dos previews e logs quando a ferramenta as fornecer; não inventar link ou declarar deploy bem-sucedido por ausência de erro.