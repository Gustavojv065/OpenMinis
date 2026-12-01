---
name: altive-commerce-booking
description: Fluxos comerciais para ecommerce e agendamento de barbearia, salão e serviços com WhatsApp, carrinho e reservas verificáveis.
version: 1.0.0
---
# ALTIVE Comércio e Agendamento

Use para lojas, checkout WhatsApp e calendários de serviços.

- Carrinho: mantenha itens, variações, tamanhos, cores, preço unitário, quantidade e total consistentes, inclusive depois de atualizar quantidades.
- WhatsApp: número deve ser informado/autorizado pelo dono, usando formato internacional; encode a mensagem com dados reais. Nunca entregue número de exemplo como produção.
- Agendamento: serviço, profissional, data, horário, nome e contato. Horários disponíveis devem vir de fonte real ou ser identificados como demonstração.
- Sem backend e proteção contra corrida, não declare horário confirmado nem prometa ausência de reservas duplicadas; ofereça solicitação de horário com confirmação manual.
- Formulários devem validar campos e acessibilidade; envio de sucesso simulado precisa ser explicitamente identificado.
- Testes devem cobrir fluxo de compra com dois produtos e mudança de quantidades, WhatsApp preenchido, disponibilidade de horário, horário indisponível e layout mobile.