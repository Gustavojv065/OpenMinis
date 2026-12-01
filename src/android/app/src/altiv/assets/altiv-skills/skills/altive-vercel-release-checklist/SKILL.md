---
name: altive-vercel-release-checklist
description: Publicação segura no Vercel com preview, ambiente, domínio e rollback sem alterar produção por engano.
version: 1.0.0
---
# ALTIVE Publicação Vercel

- Verifique build local e logs antes do deploy; distinguia preview de produção.
- Confira variáveis de ambiente sem revelar segredos, domínio e proteção de rotas.
- Prepare deploy em preview e mostre URL real; solicite autorização para promover à produção.
- Se o Vercel não estiver conectado por MCP/API, entregue instruções e nunca invente deploy bem-sucedido.