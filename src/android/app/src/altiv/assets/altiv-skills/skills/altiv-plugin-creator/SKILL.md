---
name: altiv-plugin-creator
description: "Planeja e especifica plugins, APIs e ferramentas compatíveis com MCP ou com o Mobile Agent."
version: 1.0.0
---
# ALTIV - Criador de plugin seguro

## Protocolo da skill recuperada

Defina público, tarefa, funções, entradas, saídas e autorização. Escolha skill para instrução e
plugin/MCP para ação externa. Produza manifesto de ferramentas com schemas, tipos, erros e permissões
mínimas; para OAuth, use PKCE e redirect permitido pelo provedor, nunca copie tokens de outros
aplicativos. Inclua consentimento, revogação, logs sem segredos, testes com credenciais falsas,
versionamento e plano de manutenção. Não afirme que o plugin foi instalado no ChatGPT ou Mobile Agent se
só produziu código ou especificação. Use branches e PRs; não escreva no ambiente de produção sem
aprovação.

# ALTIV - Criador de plugin seguro

**Referência de capacidade:** Plugin Creator. Esta skill é independente e não é um plugin oficial nem copia conexões do ChatGPT.

**Exemplo:** Especifique um plugin para consultar Pull Requests e criar tarefas.

**Como usar:** habilite a skill no Mobile Agent e peça uma tarefa relacionada. Ações externas dependem de ferramentas e credenciais autorizadas separadamente.