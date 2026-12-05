# Auditoria das conexões MCP do ALTIV

Inventário dos servidores e atalhos exibidos no Android. A configuração da tela e a documentação dos provedores são evidência de configuração e compatibilidade esperada. A conexão só é validada no dispositivo depois de uma inicialização nova e da listagem de ferramentas.

| Serviço | Autenticação e verificação |
| --- | --- |
| Figma | O servidor oficial limita o acesso a clientes do catálogo. O 403 ocorreu no registro do cliente. O ALTIV apresenta essa condição e depende da aprovação pelo Figma. [Documentação e lista de espera](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/) |
| Canva | OAuth individual. A documentação para aplicativos próprios exige credenciais e callback cadastrados no Canva Developer Portal. Confirmar acesso para o ALTIV antes de usar o login automático. [Acesso e permissões](https://www.canva.dev/docs/apps/mcp/access/) |
| Context7 | Preservar a conexão existente. Validar descobrindo ferramentas e consultando a documentação de uma biblioteca pública. [Context7](https://github.com/upstash/context7) |
| DeepWiki | Endpoint público sem login. Validar com um repositório público. [DeepWiki MCP](https://docs.devin.ai/work-with-devin/deepwiki-mcp) |
| Imagera | Confirmar o método de autenticação e custo na conta antes de acionar geração. Limitar o teste inicial à listagem de ferramentas. |
| draw.io | A URL exibida corresponde ao servidor oficial de diagramas interativos. A listagem confirma a conexão; a renderização do diagrama interativo precisa de teste próprio no ALTIV. [draw.io](https://www.drawio.com/docs/manual/generate/drawio-mcp-server/) |
| fal.ai | O provedor orienta usar OAuth no endpoint exibido e deixar o cabeçalho Authorization sem configuração manual. Listar ferramentas; execuções de modelos podem usar saldo. [fal MCP](https://fal.ai/mcp) |
| Notion | Login pelo navegador e consentimento para um espaço de trabalho de teste. Validar acesso lendo apenas uma página autorizada. [Notion MCP](https://www.notion.com/help/notion-mcp) |
| GitHub | Validar o MCP remoto e a integração de desenvolvimento separadamente. Usar o método autorizado e listar repositórios antes de operações de escrita. [GitHub MCP](https://github.com/github/github-mcp-server) |
| MagicPath | Endpoint exibido no app. Autenticação da conta e listagem de ferramentas pendentes de validação. |
| Supabase | Validar conta e projeto separadamente. Começar com projeto de teste e configuração somente leitura. O parâmetro de projeto limita as ferramentas expostas na sessão. [Supabase MCP](https://supabase.com/docs/guides/ai-tools/mcp) |
| Vercel | Usa o endereço HTTPS público do documento do cliente como ID OAuth. A variável `ALTIV_VERCEL_CLIENT_METADATA_URL` deve apontar para o documento publicado com o callback do APK. Validar retorno ao app e listagem de projetos. [Vercel CIMD](https://vercel.com/changelog/vercel-mcp-now-supports-client-id-metadata-documents) |
| Magnific | Começar pela listagem de ferramentas e verificar a URL com a integração oficial. Chamadas de geração consomem créditos. [Magnific MCP](https://www.magnific.com/ai/docs/magnific-mcp) |

## Teste no Android

Execute `altiv-mcp list --all` para obter os nomes cadastrados e `altiv-mcp tools NOME --refresh` em cada servidor remoto habilitado. A segunda operação abre uma nova sessão e consulta `tools/list` sem invocar uma ferramenta. Registre por servidor o resultado, a quantidade de ferramentas ou o tipo de falha. Mantenha cabeçalhos, credenciais, descrições brutas de erro e dados privados fora do relatório.

Para OAuth, confirme a etapa em que o fluxo parou: descoberta, registro, consentimento, retorno ao aplicativo, troca de token ou listagem de ferramentas. Verifique renovação e desconexão com contas de teste. Serviços com cobrança ficam limitados à verificação de conexão.
