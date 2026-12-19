# Estudo de caso: Expor uma API REST no API Management como servidor MCP

Esta lição tem como alvo [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermediário. **Tempo:** 20–40 minutos, sem contar a configuração da conta e o
provisionamento na nuvem. Conclua o [estudo de documentação](./docs-mcp/README.md)
e revise a [segurança](../02-Security/README.md) primeiro. O exercício gratuito
abaixo exige apenas o cenário de exemplo; o tour opcional pelo portal
exige uma assinatura do Azure, uma instância do API Management, uma API REST
importada, VS Code e acesso ao Copilot. Os recursos do Azure podem gerar cobranças.

Um endpoint de API é um endereço para uma operação. Um gateway fica diante de uma
API e aplica regras configuradas às solicitações. Um token da Web JSON (JWT) pode conter
declarações usadas para autorização; um limite de taxa restringe solicitações dentro de um intervalo de tempo.

## Objetivos de aprendizagem

- Explique como uma operação de API se torna uma ferramenta MCP por meio de um gateway.
- Selecione uma operação somente de leitura e identifique as necessidades de acesso e limite de taxa.

O Azure API Management coloca um gateway diante das APIs. Dependendo da sua
configuração, ele pode verificar credenciais, limitar as taxas de solicitação e encaminhar
solicitações para endpoints de back-end. Ele também oferece
[recursos de gateway de IA](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Por que MCP + Azure API Management?

Uma ferramenta MCP pode usar uma operação de API existente. O API Management expõe operações selecionadas
por meio de um servidor MCP e aplica as políticas de gateway que você configurar.

## Visão geral

Este estudo explora como expor operações de API selecionadas como ferramentas MCP.

O fluxo opcional pelo portal segue as
[instruções do API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
O suporte da sua implantação à revisão de destino deve ser testado separadamente.
Para verificar o suporte a MCP 2026-07-28 para o endpoint Streamable HTTP,
use um cliente SDK moderno e rigoroso
para transmitir `server/discover`, inspecionar `supportedVersions`e exercitar
`tools/list` e uma operação somente de leitura `tools/call`. O
[cliente de documentação](./docs-mcp/solution/python/README.md) demonstra esse
limite de descoberta; uma implantação do APIM também precisa de sua própria configuração de autenticação.

## Principais recursos

- Selecione quais operações serão expostas como ferramentas.
- Configure políticas, como um limite de taxa, para essas operações.

## Praticar sem implantar

Imagine uma API com `GET /orders/{id}` e `DELETE /orders/{id}`. Escolha a operação
somente de leitura `GET` para uma primeira ferramenta. Anote o ID do pedido necessário,
a permissão necessária de quem faz a chamada e o que deve acontecer quando o pedido estiver
ausente. Um limite de taxa protege a capacidade, mas não autoriza o acesso; não
exponha a operação de exclusão sem uma necessidade comercial explícita e aprovação.

## Opcional: importar uma API

Se sua instância do API Management não contiver uma API, siga as instruções para
[importar e publicar uma API de back-end](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Opcional: expor uma API como servidor MCP

Para expor os endpoints da API, siga estas etapas:

1. Acesse o Portal do Azure e o seguinte endereço <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Acesse sua instância do API Management.

1. No menu à esquerda, selecione APIs > Servidores MCP > + Criar novo servidor MCP.

1. Em API, selecione uma API REST para expor como servidor MCP.

1. Selecione uma ou mais operações de API para expor como ferramentas. Você pode selecionar todas as operações ou apenas operações específicas.

    ![Selecione os métodos a expor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Selecione **Criar**.

1. Acesse a opção de menu **APIs** e **Servidores MCP**, você deverá ver o seguinte:

    ![Veja o servidor MCP no painel principal](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    O servidor MCP foi criado e as operações da API foram expostas como ferramentas. O servidor MCP aparece no painel Servidores MCP. A coluna URL mostra o endpoint do servidor MCP que você pode chamar para testar ou usar em um aplicativo cliente.

## Opcional: configurar políticas

As políticas são regras XML aplicadas às solicitações. O exemplo a seguir limita as chamadas
por endereço IP do cliente. Um limite de taxa não substitui a autenticação nem a autorização.

Veja como configurar uma política para limitar a taxa do seu servidor MCP:

1. No portal, em APIs, selecione **Servidores MCP**.

1. Selecione o servidor MCP que você criou.

1. No menu à esquerda, em MCP, selecione **Políticas**.

1. No editor de políticas, adicione ou edite as políticas que deseja aplicar às ferramentas do servidor MCP. As políticas são definidas em formato XML. Por exemplo, você pode adicionar uma política para limitar as chamadas às ferramentas do servidor MCP (neste exemplo, 5 chamadas por cliente, por endereço IP, a cada 30 segundos). Veja o XML que aplicará o limite de taxa:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Veja uma imagem do editor de políticas:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Experimente

Vamos garantir que nosso servidor MCP esteja funcionando como esperado.

> [!NOTE]
> Atualmente, o Azure API Management expõe esse servidor pelo endpoint
> HTTP `/mcp` Streamable. O transporte HTTP+SSE mais antigo `/sse` está obsoleto e
> deve ser usado apenas com clientes legados.

O VS Code com GitHub Copilot é o aplicativo host; ele cria um cliente MCP
para cada servidor configurado. Para a configuração nativa, use **MCP: Add Server** e salve
o servidor em **Copilot Global** ou, quando disponível, na raiz do espaço de trabalho `.mcp.json`.
Esses destinos nativos usam o `mcpServers` esquema:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp"
    }
  }
}
```

Não use `.vscode/mcp.json` para uma nova configuração do Copilot. Esse arquivo gerenciado pelo editor
usa o `servers` esquema do harness Local obsoleto. Consulte
[o guia de configuração de MCP do VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
para ver os destinos atuais e os detalhes de compatibilidade.

Se o produto APIM exigir uma chave de assinatura, configure
**Ocp-Apim-Subscription-Key**. Esse mecanismo de acesso específico do APIM não é um
token bearer OAuth. Forneça a chave sem um `Bearer` prefixo e não a armazene
em um arquivo de configuração compartilhado. A configuração nativa pode fazer referência a uma
variável de ambiente:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp",
      "headers": {
        "Ocp-Apim-Subscription-Key": "${APIM_KEY}"
      }
    }
  }
}
```

Defina `APIM_KEY` no ambiente disponível para o host do Copilot. Para uma
implantação de MCP protegida por OAuth, siga as orientações de segurança de MCP do
[APIM](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
e a [especificação atual de autorização MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
uma chave de assinatura não substitui a autorização do usuário.

As capturas de tela do APIM vinculadas mostram uma configuração anterior gerenciada pelo editor e podem não
corresponder à interface atual do Copilot. As etapas pela interface do VS Code e o endpoint remoto não foram
testados nesta lição.

### Use o modo Agente

Depois de adicionar o servidor por um destino nativo do Copilot, abra o modo Agente
e verifique se as ferramentas dele aparecem na lista. A interface atual pode ser diferente das
capturas de tela vinculadas, que mostram um fluxo de configuração anterior.

Deve haver um ícone Ferramentas como este, onde as ferramentas expostas pelo seu servidor aparecem listadas:

![Ferramentas do servidor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Clique no ícone de ferramentas e você deverá ver uma lista de ferramentas como esta:

    ![Ferramentas](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Digite um prompt no chat para invocar a ferramenta. Por exemplo, se você selecionou uma ferramenta para obter informações sobre um pedido, pode perguntar ao agente sobre um pedido. Veja um exemplo de prompt:

    ```text
    get information from order 2
    ```

    Agora será exibido um ícone de ferramentas solicitando que você prossiga com a chamada de uma ferramenta. Selecione para continuar a execução da ferramenta; você deverá ver uma saída como esta:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Verificar e solucionar problemas

Para uma ferramenta de pedidos somente de leitura, espere uma resposta para um pedido que a pessoa que faz a chamada esteja
autorizada a ler, ou um erro explícito caso ele não exista. A resposta exata
depende do back-end; não há garantia de que o ID do pedido de exemplo exista.
Se o servidor não aparecer no VS Code, confira a URL e a configuração no
[guia de configuração de MCP do VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Para uma solicitação rejeitada, verifique a assinatura e a política de autorização do APIM;
nunca cole chaves em arquivos controlados pelo código-fonte. Se a descoberta falhar, verifique a
versão do protocolo compatível com o gateway implantado, em vez de presumir que um endpoint HTTP
seja atual.

## Resumo

O gateway expõe operações de API selecionadas como ferramentas e aplica as políticas
configuradas. A seleção, a autorização e a limitação de taxa são decisões distintas.
Remova os recursos criados para este exercício quando não forem mais necessários, seguindo
as políticas de limpeza e retenção da sua organização.


## Referências

Veja como saber mais:

- [Tutorial sobre Azure API Management e MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Exemplo em Python: proteger servidores MCP remotos usando o Azure API Management (experimental)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [Laboratório de autorização de cliente MCP](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Use a extensão do Azure API Management para VS Code para importar e gerenciar APIs](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Registrar e descobrir servidores MCP remotos no Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [Gateway de IA](https://github.com/Azure-Samples/AI-Gateway) Ótimo repositório que mostra muitos recursos de IA com o Azure API Management
- [Workshops de Gateway de IA](https://azure-samples.github.io/AI-Gateway/)  Contém workshops que usam o Portal do Azure, uma ótima maneira de começar a avaliar recursos de IA.

## Próximos passos

- Estudo de caso opcional anterior: [Azure DevOps e YouTube](./UpdateADOItemsFromYT.md)
- Próximo estudo de caso opcional: [Publicação em redes sociais](./publora-social-publishing.md)
- Voltar para: [Visão geral dos estudos de caso](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->