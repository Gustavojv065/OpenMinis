---
name: altiv-github-pr
description: Use para auditar repositórios ALTIV, planejar commits, implementar mudanças em branches e criar PRs GitHub com testes, sem merge automático.
version: 1.0.0
---
# GitHub: PR obrigatório

1. Pela conexão GitHub existente, localizar repositório e branch-base autorizados, conferir últimas alterações, CI e PRs abertos. Não inferir repo por nome de produto.
2. Para auditoria: só leituras; retornar arquivos/linhas relevantes, problemas, impactos e evidências.
3. Para implementação autorizada: criar branch dedicada, organizar escopo em Fase 1, Fase 2 etc., commits pequenos com descrição concreta, testes e PR para a branch-base. Não utilizar edições diretas na `main`.
4. Validar diff: nenhuma chave ou arquivo sensível; nenhuma exclusão de dado sem autorização; preservar roteamento e pipeline visual que evita tela preta.
5. Garantir checks disponíveis no repositório; quando possível configurar/verificar `tsgo --noEmit` como gate de CI, sem assumir presença do binário.
6. Exibir link real do PR, arquivos alterados, checks executados e pendências. Caso build/APK não tenha sido gerado por workflow confirmado, não afirmar que existe.
7. **Não fazer merge** sem ordem explícita para o PR exato. Se houver ordem de merge, confirmar PR, branch de destino, estado dos checks e riscos, e então usar a ferramenta permitida; relatar SHA/status verificados.
8. Preferir GitHub Actions gratuito dentro dos limites disponíveis e não iniciar ações que possam provocar custo sem aviso e aprovação.

Exemplos de relatórios: `PR #123 — criado`; `CI — ainda não executado`; `Merge — aguardando aprovação`.