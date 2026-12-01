---
name: altiv-termux-opencode
description: Use quando o desenvolvimento ALTIV depender de Android ARM64 com Termux e OpenCode, incluindo scripts, CLI, GitHub Actions e testes compatíveis.
version: 1.0.0
---
# Termux + OpenCode Android ARM64

- Confirmar versões e ambiente real antes de propor comandos com dependências nativas; não presumir que binários x86/Linux/glibc funcionam no Android bionic/ARM64.
- Preferir Node.js/TypeScript, Git, ferramentas compatíveis via Termux e GitHub Actions para builds pesadas de Android, quando apropriado.
- Propor alternativas gratuitas ou freemium com limites declarados; evitar Cloudflare e serviços pagos sem autorização.
- Não colar tokens em exemplos, histórico shell, URLs ou repositórios; orientar variáveis de ambiente e secrets seguros.
- Para APK, confirmar existência de workflow de build, artefatos e versões; reportar links apenas quando verificados. Não prometer APK sem compilação concluída.
- Manter scripts reproduzíveis com versões fixas quando necessário; registrar comandos realmente testados e separar os não executados.