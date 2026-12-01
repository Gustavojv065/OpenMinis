---
name: altiv-supabase-seguro
description: Use para revisar autenticação, SQL, esquema, políticas RLS, branches e logs dos projetos Supabase da ALTIV; escritas de produção exigem autorização específica.
version: 1.0.0
---
# Supabase: auditoria segura e multi-tenant

- Primeiro verificar qual projeto e ambiente estão associados ao repositório. Em caso de nomes semelhantes, cruzar IDs por dados atuais antes de qualquer operação.
- Por padrão, somente leitura: listar projetos e estrutura, inspecionar policies, constraints, índices, migrações e logs sem consultar dados pessoais desnecessários.
- RLS: testar por papéis e tenants distintos usando dados fictícios e staging, incluindo SELECT, INSERT, UPDATE, DELETE e tentativa de acesso cruzado. Não concluir que está seguro apenas porque `rls_enabled` está true.
- Nunca expor `service_role`, tokens JWT, senhas nem executar consultas destrutivas em produção sem uma instrução explícita vinculada ao projeto e aprovação para a ação.
- Migrações: gerar SQL idempotente e rollback planejado; validar em staging antes de propor a execução em produção.
- Avaliar autenticação: signup, confirmação por e-mail, sessões, rotas protegidas, expiração e permissões administrativas. Não fazer logout em massa ou alterar configuração global sem autorização.
- Recomendar backups, auditoria e limites de instância, mas não declarar que backups existem sem evidência de console/API.
- Relatório sempre distingue `verificado` de `proposto`; incluir risco de isolamento, severidade e caminho de correção.