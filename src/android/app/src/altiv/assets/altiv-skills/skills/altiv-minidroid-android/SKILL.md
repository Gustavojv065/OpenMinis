---
name: altiv-minidroid-android
description: "Ajuda a analisar, compilar, instalar e testar APKs Android e fluxos Expo/React Native."
version: 1.0.0
---
# ALTIV - Android e APK

## Protocolo da skill recuperada

Identifique projeto, arquitetura do aparelho (por exemplo ARM64), versão do Android e erro preciso.
Diferencie Expo Development Build de APK standalone: para distribuição de teste, exigir bundle
JavaScript no build release e checar assinatura/instalação. MiniDroid pode ser um ambiente experimental
x86_64; não presumir que substitui um aparelho Android ARM64. Inspecione logs Gradle, ações GitHub,
instalação, permissões e abertura do app. Nunca alegue que um APK existe sem verificar artefato e
caminho. Preserve o aplicativo original usando applicationId separado para testes. Não solicite segredos
em chat; reporte causa, correção, teste e link comprovado se disponível.

# ALTIV - Android e APK

**Referência de capacidade:** MiniDroid. Esta skill é independente e não é um plugin oficial nem copia conexões do ChatGPT.

**Exemplo:** Meu APK abre a tela do Expo; encontre a causa e planeje correção.

**Como usar:** habilite a skill no Mobile Agent e peça uma tarefa relacionada. Ações externas dependem de ferramentas e credenciais autorizadas separadamente.