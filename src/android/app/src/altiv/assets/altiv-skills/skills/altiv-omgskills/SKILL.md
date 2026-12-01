---
name: altiv-omgskills
description: "Pesquisa, compara e audita skills de agentes antes de instalar no ambiente móvel."
version: 1.0.0
---
# ALTIV - Catálogo e auditoria de skills

## Protocolo da skill recuperada

Receba a tarefa exata e encontre skills de fontes identificáveis, dando preferência a projetos com
licença, manutenção recente e documentação clara. Analise cada SKILL.md antes de recomendar: origem,
rede, comandos perigosos, coleta de credenciais, permissões e dependências. Não execute automaticamente
scripts desconhecidos nem conceda acesso amplo. Informe compatibilidade com Mobile Agent, OpenCode,
Termux ARM64 e limites de cada ambiente, sem inventar resultados de testes. Se nada compatível existir,
escreva uma skill mínima própria com frontmatter de Mobile Agent. Priorize opções gratuitas e não
adicione serviços pagos por padrão.

# ALTIV - Catálogo e auditoria de skills

**Referência de capacidade:** omgskills. Esta skill é independente e não é um plugin oficial nem copia conexões do ChatGPT.

**Exemplo:** Encontre skills gratuitas para OpenCode no Termux e explique os riscos.

**Como usar:** habilite a skill no Mobile Agent e peça uma tarefa relacionada. Ações externas dependem de ferramentas e credenciais autorizadas separadamente.