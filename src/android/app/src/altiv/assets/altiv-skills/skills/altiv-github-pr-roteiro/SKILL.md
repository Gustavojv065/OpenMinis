---
name: altiv-github-pr-roteiro
description: "Planeja auditorias, branches, commits e Pull Requests sem alterar produção antes da aprovação."
version: 1.0.0
---
# ALTIV - GitHub seguro por PR

## Protocolo da skill recuperada

Primeiro confirme repositório, branch base e intenção. Use exclusivamente ferramentas GitHub já
autorizadas no aplicativo quando disponíveis. Para alterações, crie branch temática, commits pequenos,
PR com resumo, testes e riscos, e entregue link real. Nunca alegue commit, CI ou merge sem retorno da
ferramenta. Não faça merge automático; solicite aprovação específica. Nunca peça token ou senha por
conversa; oriente a usar o campo seguro de Conexões MCP. Se GitHub MCP estiver desconectado, trabalhe em
modo offline, criando patch e comandos Git que o usuário possa aplicar, deixando explícito que o
repositório remoto não foi modificado. Não exponha segredos, mantenha RLS e não mexa no Supabase de
produção.

# ALTIV - GitHub seguro por PR

**Referência de capacidade:** GitHub. Esta skill é independente e não é um plugin oficial nem copia conexões do ChatGPT.

**Exemplo:** Audite meu repositório e prepare PR de correções sem merge.

**Como usar:** habilite a skill no Mobile Agent e peça uma tarefa relacionada. Ações externas dependem de ferramentas e credenciais autorizadas separadamente.