# Gates ALTIV — antes de declarar entrega

## 1. Integridade
- Identificar scripts disponíveis e executar build e typecheck se configurados; registrar saídas relevantes.
- Não esconder erro de lint, warnings significativos ou teste pendente.
- Nenhuma mudança não autorizada em dados, banco, infra, configuração de segurança ou projeto vizinho.

## 2. UX e comportamento
- Abrir em tela mobile e desktop, inspecionar quebras, rolagem horizontal, imagens distorcidas, espaços vazios e cortes.
- Verificar cada CTA e link principal (WhatsApp, e-mail, âncoras, formulários, login, preço, menu). Link fictício deve ser apontado, não dito funcional.
- Testar teclado, foco, toque, alvos de toque, sem depender exclusivamente de hover.
- Garantir preferências de movimento reduzido e labels acessíveis.

## 3. Funcionalidade, backend, segurança
- Validar dados do formulário no servidor. Tratamento de erros e estados de loading.
- Se multiempresa/Supabase: RLS aplicado por tenant; testes positivos e negativos para isolamento; nenhuma service role no client.
- Não mudar regras RLS ou acessar dados de clientes reais sem permissão específica.

## 4. Qualidade de mídia e desempenho
- Licenças, poster e fallback em vídeos, imagens responsivas, lazy loading quando adequado, compressão sem perda perceptível.
- Conferir experiência em rede lenta e evitar carregamentos desnecessários de Three/WebGL.
- Se houver ferramenta para medir, registrar LCP/CLS/INP com contexto; não inventar números.

## 5. Evidência de conclusão
- Relatar o comando do teste, se passou ou não, qual dispositivo/viewport, URL local e se a prévia estava efetivamente acessível.
- Separar verificado, relatado pelo agente e ainda não testado.
- Nenhum deploy ou commit sem repositório e autorização confirmados.
