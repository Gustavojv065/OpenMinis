---
name: altiv-supabase
description: "Ajuda a auditar bancos Supabase e planejar schemas, Auth e RLS por cliente sem alterar produção."
version: 1.0.0
---
# ALTIV - Supabase seguro multi-tenant

## Protocolo da skill recuperada

Antes de qualquer consulta, identifique qual projeto Supabase, ambiente (produção ou staging), tenant e
operação. Por padrão, somente leitura em produção; nunca migrar, apagar registros, relaxar RLS ou
alterar auth sem autorização explícita. Para multi-tenant, isole por tenant_id/clinic_id/church_id,
valide políticas USING e WITH CHECK e teste acesso cruzado com contas de teste em staging. Proteja
service_role e secrets; nunca coloque essas chaves no app móvel ou em chats. Escreva SQL de migração
reversível e checklist de backup; só execute SQL se existir conector autorizado e permissão específica.
Reporte resultados verificados separadamente de sugestões.

# ALTIV - Supabase seguro multi-tenant

**Referência de capacidade:** Supabase. Esta skill é independente e não é um plugin oficial nem copia conexões do ChatGPT.

**Exemplo:** Audite o isolamento RLS entre clínicas do CRM sem mudar produção.

**Como usar:** habilite a skill no Mobile Agent e peça uma tarefa relacionada. Ações externas dependem de ferramentas e credenciais autorizadas separadamente.