---
name: altiv-gpts-to-plugin
description: "Transforma instruções de um GPT ou agente em uma skill ou especificação de plugin independente."
version: 1.0.0
---
# ALTIV - Converter assistente em skill

## Protocolo da skill recuperada

Receba o objetivo, instruções que o usuário tem direito de reutilizar, ferramentas necessárias e
exemplos de entrada/saída. Separe comportamento do agente de ações externas: orientação deve virar
SKILL.md; ações reais podem exigir plugin, API e autenticação própria. Gere título, descrição,
instruções, palavras-chave, testes de gatilho e limites. Evite copiar prompts privados ou código de
terceiros. Nunca prometa que a skill passa a ter as conexões do ChatGPT. Para importar no Mobile Agent,
entregue um único SKILL.md com frontmatter compatível. Se for preciso executar API, produza
especificação de integração separada e segura.

# ALTIV - Converter assistente em skill

**Referência de capacidade:** GPTs to Plugin. Esta skill é independente e não é um plugin oficial nem copia conexões do ChatGPT.

**Exemplo:** Transforme o atendimento comercial que descrevi numa skill do Mobile Agent.

**Como usar:** habilite a skill no Mobile Agent e peça uma tarefa relacionada. Ações externas dependem de ferramentas e credenciais autorizadas separadamente.