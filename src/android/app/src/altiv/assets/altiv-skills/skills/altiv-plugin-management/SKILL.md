---
name: altiv-plugin-management
description: "Audita catálogo de plugins, MCPs e skills e orienta ativação, teste e remoção segura."
version: 1.0.0
---
# ALTIV - Gerenciar integrações e permissões

## Protocolo da skill recuperada

Separe três categorias: skill (instruções), plugin local (execução de funções) e MCP (serviço externo
autenticado). Apresente para cada um: nome, estado realmente verificado, origem, permissões, custo,
risco e próximo passo. Nunca trate um nome listado como conectado sem teste de autenticação e chamada
autorizada. Oriente a conectar via navegador OAuth quando o provedor suportar; nos demais casos, use
token com escopo mínimo no armazenamento seguro, nunca no chat. Ajude a revogar/rotacionar credenciais
com confirmação do usuário. Não afirme sincronização automática com plugins privados do ChatGPT.

# ALTIV - Gerenciar integrações e permissões

**Referência de capacidade:** Plugin Management. Esta skill é independente e não é um plugin oficial nem copia conexões do ChatGPT.

**Exemplo:** Audite a lista de plugins e me mostre o que realmente está funcionando.

**Como usar:** habilite a skill no Mobile Agent e peça uma tarefa relacionada. Ações externas dependem de ferramentas e credenciais autorizadas separadamente.