---
name: altiv-supabase-security
description: Projete e audite Supabase/PostgreSQL para SaaS multiempresa, RLS por clínica, igreja, loja ou escritório, migrations, políticas de acesso, Auth, Storage e índices. Use quando banco de dados, esquema, autenticação, painel master, tenant_id ou isolamento de clientes estiverem envolvidos.
version: 1.0.0
---
# ALTIV Supabase & Segurança Multiempresa

## Objetivo
Isolamento verificável dos dados de cada organização; nenhuma funcionalidade deve permitir que um cliente enxergue dados de outro. Padrão: **read-only primeiro**.

## Modelo multi-tenant
- Tabelas de domínio com identificador de organização (`tenant_id` ou correspondente). Usuários têm memberships com papéis claros.
- Consultas, inserções, alterações e exclusões protegidas por RLS, e não só por filtros no frontend.
- Desenhar `SELECT/INSERT/UPDATE/DELETE` para cada papel; `WITH CHECK` nas gravações; negar por padrão.
- Políticas com predicados verificáveis e funções seguras, evitando dependência de metadados alteráveis pelo usuário.
- Tratar acesso do painel master como suporte **temporário, autorizado e auditável**, sem exposição rotineira do faturamento e dados privados de clientes.
- Storage: caminhos e políticas de bucket por tenant; não pressupor que RLS de tabelas protege objetos automaticamente.

## Segurança operacional
- Não conectar ou alterar Supabase sem projeto explicitamente selecionado e permissão apropriada.
- Nunca utilizar `service_role` no frontend, nem publicar secrets em console, repositório ou resposta.
- Consultas destrutivas, migrations, ajustes de RLS e alterações de políticas exigem autorização específica, backup e plano de rollback.
- Revisar função `SECURITY DEFINER`, RPC, triggers, índices, múltiplas memberships e vazamento por joins.

## QA mínimo de isolamento
Prepare cenários A/B: usuário A lê/cria/atualiza somente tenant A; usuário B só tenant B; visitante não obtém dados; admin de tenant não vira global; suporte não acessa sem sessão aprovada. Testar operações negativas, não só positivas.

## Entrega
Diagrama de tabelas, matriz papéis x ações, políticas propostas, SQL/migrations para revisão e evidências do que foi realmente testado. Sem modificar produção automaticamente.

## Regras ALTIV obrigatórias
- Responder em português brasileiro; trabalhar de maneira incremental e econômica em tokens/API.
- **Antes de editar**: identificar projeto/pasta explicitamente selecionado e tarefa autorizada; inspecionar `pwd`, estrutura, `git status`, remoto e branch se for Git. Sem seleção explícita, permanecer em diagnóstico/leitura.
- Não assumir que o repo-guard do OpenCode protege o Open Minis ou Claude Code. Não executar autoautorizações. Não tocar em outros repositórios.
- Não alterar infraestrutura, banco, configurações globais, credenciais, produção ou serviços externos sem autorização específica. Nenhum commit, push, PR, merge, deploy, reset ou limpeza destrutiva sem escopo e permissão adequados. Nunca forçar push.
- Preservar recursos já aprovados e correções de tela preta, autenticação, roteamento e prévia. Não inventar dados de clientes, conteúdo, provas sociais ou funcionamento de botões.
- Usar recursos locais/gratuitos primeiro; não ativar faturamento, assinatura, APIs pagas nem Cloudflare. Se a operação usar API que pode cobrar, explicitar antes o risco e pedir autorização para esse consumo específico.
- Não expor nem copiar segredos de `.env`, tokens ou chaves. Preferir pequenas alterações e registrar evidências dos testes que **realmente** foram executados.