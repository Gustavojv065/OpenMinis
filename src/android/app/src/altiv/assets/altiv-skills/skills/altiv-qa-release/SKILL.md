---
name: altiv-qa-release
description: Use para checklists de testes, revisão de PRs, auditoria pré-lançamento e verificação de segurança, desempenho e regressão dos aplicativos ALTIV.
version: 1.0.0
---
# QA e release gates

Checklist adaptativo: não marcar "aprovado" sem execução/evidência.

## Código / build
- Validar dependências, lint, tipos e testes existentes. Preferir `tsgo --noEmit` se o repositório usar `@typescript/native-preview`; caso contrário verificar tsc equivalente e registrar desvio.
- CI deve impedir merge de PR com falhas quando o projeto/configuração permitir.
- Inspecionar avisos de dependências e não atualizar major versions sem necessidade.

## Segurança e dados
- Validar autenticação, autorização em rotas/APIs, separação multi-tenant por RLS; usar fixtures fictícias.
- Não expor segredos em JS público ou logs; validar upload e permissões de storage.
- Avaliar backup/restauração e risco de migrations; staging antes de produção.

## Produto e experiência
- Checar desktop e mobile, touch targets, contrastes, erros de formulário, menu lateral, fluxo de login, relatórios e estados vazios.
- Observar regressões visuais e `tela preta` no Preview, inclusive após deploy e refresh.
- Descrever evidências (prints, arquivos, testes, hashes, links reais) e nível de confiança.

## Relatório
Produzir tabela enxuta: Área | Evidência | Status (passou/falhou/não testado) | Severidade | Próxima ação. Concluir com bloqueadores P0/P1 e decisão de release condicionada aos gates.