# Higiene Git — decisões seguras

## Inspeção inicial (não mutante)
1. `pwd`, `git rev-parse --show-toplevel`, `git branch --show-current`,
   `git status --short`, `git remote` (só nomes). Para inspecionar URL de remote,
   evite imprimi-la sem antes ocultar credenciais embutidas.
2. `git ls-files` e `git diff --stat` para identificar o que é versionado.
3. `git check-ignore -v --no-index -- caminho` para verificar regras de ignore.
4. Ler `package.json`, `vite.config.ts`, `tsconfig*`, `.gitignore` e scripts reais.

## Artefatos comuns — verificar, não excluir automaticamente
- Geralmente ignoráveis: `dist/`, `node_modules/`, `coverage/`, `*.tsbuildinfo`,
  `.vite/`, logs de debug e caches transitórios.
- **Ambíguos:** `vite.config.js`, `vite.config.d.ts`, arquivos JS/DTS na raiz,
  `CHANGED_FILES_*`, relatórios e arquivos de lock. Examine se há fonte correspondente,
  se foram gerados e se são necessários antes de alterar.
- **Preservar:** código em `src/`, `public/`, assets e respectivas licenças,
  `package.json`, lockfile, configurações reais, documentação útil e README.
- O `.gitignore` não desversiona arquivo já rastreado. Quando comprovado artefato:
  `git rm --cached -- caminho` remove somente do índice Git, não do disco.
- Não use padrões amplos como `*.js` ou `*.d.ts` sem analisar o projeto.

## Regras de segurança
- Nunca limpar com `git clean -fdx`, `git reset --hard` ou comandos destrutivos.
- Não force push, não reescrever histórico, não apagar branches sem aprovação.
- Um PR precisa compartilhar ancestral com sua base; resolver no fluxo aprovado.
- Não exibir conteúdos de `.env` ou tokens em logs.
- Alterações locais exigem autorização para o projeto; push/PR/merge/deploy
  exigem escopo/conta corretos e autorização específica.
