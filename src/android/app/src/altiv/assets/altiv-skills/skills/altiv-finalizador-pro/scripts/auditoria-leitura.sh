#!/bin/sh
# ALTIV FINALIZADOR PRO — somente leitura, não imprime tokens nem conteúdo de .env
set -eu
printf '%s\n' '=== ALTIV: AUDITORIA SOMENTE LEITURA ==='
printf 'Pasta: '; pwd
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  printf 'Raiz Git: '; git rev-parse --show-toplevel
  printf 'Branch: '; git branch --show-current
  printf '%s\n' 'Mudancas locais:'
  git status --short
  printf '%s\n' 'Remotes (somente nomes; sem URLs):'
  git remote
  printf '%s\n' 'Artefatos comuns rastreados (revisar; nao remover sem autorizacao):'
  git ls-files | grep -E '(^|/)(dist|coverage|node_modules)/|\.tsbuildinfo$|(^|/)\.vite/' || true
else
  printf '%s\n' 'Fora de um repositorio Git.'
fi
if [ -f package.json ] && command -v node >/dev/null 2>&1; then
  printf '%s\n' 'Scripts disponíveis:'
  node -e 'try { const p=require("./package.json"); console.log(Object.keys(p.scripts||{}).join(", ") || "nenhum"); } catch(e) { console.log("package.json nao analisavel"); }'
fi
printf '%s\n' 'Somente leitura concluida.'
