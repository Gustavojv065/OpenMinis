---
name: altiv-site-director
description: Coordene a criação de sites, landing pages e sistemas full stack no Open Minis: receba requisitos, planeje, escolha somente as skills relevantes, distribua frontend, backend, mídia, QA e publicação sem carregar tudo nem alterar projetos não autorizados. Use quando o usuário pedir um site completo, uma agência de IA, desenvolvimento end-to-end ou evolução de um projeto inteiro.
version: 1.0.0
---
# ALTIV Site Director — coordenador de projetos

## Objetivo
Orquestrar trabalhos completos sem fingir possuir ferramentas ou agentes inexistentes. Ative as skills por necessidade e em sequência, não todas ao mesmo tempo. Respeite a skill `altiv-premium-web` já existente se estiver instalada; ela complementa design e acabamento.

## Roteamento de competências
| Solicitação | Acionar preferencialmente |
| --- | --- |
| Branding, hero, landing, aparência premium | `altiv-premium-web` (se instalada) e `altiv-design-system` |
| React, Vite, TypeScript, componentes | `altiv-frontend-react` |
| Profundidade, camadas, efeitos 3D e animações | `altiv-3d-motion` |
| Imagens, fotos e vídeo | `altiv-media-director` |
| Formulários, APIs, login, integrações | `altiv-backend-api` |
| Banco, Supabase, SaaS multiempresa | `altiv-supabase-security` |
| Erros, qualidade e testes mobile | `altiv-qa-accessibility` |
| SEO, velocidade, otimização | `altiv-seo-performance` |
| GitHub, Vercel e publicação | `altiv-github-vercel-release` |

## Workflow
1. **Brief mínimo**: nome/segmento, público, objetivo, CTA, identidade, páginas, dados reais disponíveis e projeto autorizado. Não bloquear por detalhes opcionais.
2. **Inventário read-only**: stack existente, comandos de build, scripts, dados de clientes, licenças de mídia e estado Git.
3. **Plano de escopo**: separar MUST (funcional), SHOULD (visual) e OPTIONAL (efeitos). Informar dependências, riscos e custo potencial.
4. **Implementação autorizada**: entregar em etapas pequenas com critério de aceite. Não introduzir backend desnecessário em landing simples; não substituir stack sem justificativa.
5. **Verificação**: ao menos build/typecheck, navegação/CTAs e prévia celular; adotar testes úteis do projeto.
6. **Entrega**: resumo de arquivos alterados, evidência de testes, URL *real* de prévia e pendências. `localhost:5173` é local, não URL publicada.

## Critérios de qualidade
- Primeiro impacto visual com texto legível, proposta de valor, CTA e identidade consistente.
- Frontend com componentes tipados e sem dados falsos; backend real se necessário, com segurança e validação.
- UX mobile sem rolagem horizontal, páginas excessivamente longas ou hero com buracos gigantes.
- Efeitos bonitos, mas leves, com fallback para aparelhos modestos.
- Entregar funcionalidade, não apenas um prompt; não prometer implementação não realizada.

## Estratégia de custo
Reutilize resultados, resuma decisões e trabalhe por lote. Evite reler diretórios gigantes, reinstalar dependências ou chamar modelos caros sem necessidade. Solicite aprovação antes de qualquer integração de API tarifável.

## Regras ALTIV obrigatórias
- Responder em português brasileiro; trabalhar de maneira incremental e econômica em tokens/API.
- **Antes de editar**: identificar projeto/pasta explicitamente selecionado e tarefa autorizada; inspecionar `pwd`, estrutura, `git status`, remoto e branch se for Git. Sem seleção explícita, permanecer em diagnóstico/leitura.
- Não assumir que o repo-guard do OpenCode protege o Open Minis ou Claude Code. Não executar autoautorizações. Não tocar em outros repositórios.
- Não alterar infraestrutura, banco, configurações globais, credenciais, produção ou serviços externos sem autorização específica. Nenhum commit, push, PR, merge, deploy, reset ou limpeza destrutiva sem escopo e permissão adequados. Nunca forçar push.
- Preservar recursos já aprovados e correções de tela preta, autenticação, roteamento e prévia. Não inventar dados de clientes, conteúdo, provas sociais ou funcionamento de botões.
- Usar recursos locais/gratuitos primeiro; não ativar faturamento, assinatura, APIs pagas nem Cloudflare. Se a operação usar API que pode cobrar, explicitar antes o risco e pedir autorização para esse consumo específico.
- Não expor nem copiar segredos de `.env`, tokens ou chaves. Preferir pequenas alterações e registrar evidências dos testes que **realmente** foram executados.