---
name: altive-visual-quality-audit
description: Auditoria visual e funcional real de sites: imagens, mobile, botões, checkout, agendamento, localhost e evidências.
version: 1.0.0
---
# ALTIVE Auditoria Visual e Funcional

Use antes de afirmar que um site ou SaaS está pronto.

1. Execute o build e registre código de saída. Verifique que o servidor responde no localhost.
2. Teste telas 390px e 1440px; para páginas longas, role/capture em partes. Uma captura apenas do hero NÃO comprova a página inteira.
3. Revise cada imagem por coerência semântica e qualidade; rejeite prédios em pet shop, navios em cafeteria e fotos repetidas ou quebradas.
4. Teste menu, filtros, formulário, WhatsApp, quantidade do carrinho, total e agendamento. Diferencie validação local de persistência/servidor real.
5. Verifique telefone: links de WhatsApp de demonstração não são válidos para homologação comercial. Não enviar pedido para contato de terceiros.
6. Reporte falhas com arquivo/componente afetado e evidência. Execute uma rodada de correções focadas; evite loops ilimitados.
7. Não declare como executado um teste que não conseguiu realizar. Não use códigos HTTP 200 como prova de qualidade do layout.