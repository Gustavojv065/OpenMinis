---
name: altive-supabase-saas-security
description: Projetar SaaS Supabase com autenticação, RLS multiempresa, migrações reversíveis e testes de isolamento.
version: 1.0.0
---
# ALTIVE Supabase SaaS Seguro

- Modele tenants, papéis, permissões e trilha de auditoria antes das tabelas; nunca exponha service_role no cliente.
- Cada tabela com dados de clientes deve ter RLS habilitada e políticas explícitas de isolamento entre empresas.
- Faça migrações versionadas e backups seguros; testes com duas organizações devem provar que A não acessa B.
- Só acesse projetos Supabase realmente conectados e autorizados; operações destrutivas pedem confirmação.