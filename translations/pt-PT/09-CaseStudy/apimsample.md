# Estudo de caso: Expor uma API REST no API Management como servidor MCP

Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermédio. **Duração:** 20–40 minutos, excluindo a configuração da conta e o
aprovisionamento na cloud. Conclua o [estudo de caso da documentação](./docs-mcp/README.md)
e reveja a [segurança](../02-Security/README.md) primeiro. O exercício gratuito
abaixo requer apenas o cenário de exemplo; a visita guiada opcional ao portal
requer uma subscrição do Azure, uma instância do API Management, uma API REST
importada, VS Code e acesso ao Copilot. Os recursos do Azure podem gerar custos.

Um ponto final de API é um endereço para uma operação. Um gateway fica à frente de uma
API e aplica regras configuradas aos pedidos. Um JSON Web Token (JWT) pode incluir
reivindicações utilizadas para autorização; um limite de pedidos restringe as chamadas num determinado período.

## Objetivos de aprendizagem

- Explicar como uma operação de API se torna uma ferramenta MCP através de um gateway.
- Selecionar uma operação só de leitura e identificar as respetivas necessidades de acesso e de limite de pedidos.

O Azure API Management coloca um gateway à frente das APIs. Consoante a sua
configuração, pode verificar credenciais, limitar as taxas de pedidos e encaminhar
pedidos para pontos finais de back-end. Também oferece
[funcionalidades de gateway de IA](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Porquê MCP + Azure API Management?

Uma ferramenta MCP pode utilizar uma operação de API existente. O API Management expõe operações selecionadas
através de um servidor MCP, aplicando as políticas de gateway que configurar.

## Descrição geral

Este estudo explora como expor operações de API selecionadas como ferramentas MCP.

O fluxo de trabalho opcional do portal segue as
[instruções do API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
O suporte da sua implementação para a revisão visada tem de ser testado separadamente.
Para verificar o suporte de MCP 2026-07-28 para o ponto final Streamable HTTP,
utilize um cliente SDK moderno rigoroso
para transmitir `server/discover`inspecionar `supportedVersions`e testar
`tools/list` e uma operação só de leitura `tools/call`. O
[cliente da documentação](./docs-mcp/solution/python/README.md) demonstra esse
limite de descoberta; uma implementação do APIM também precisa da sua própria configuração de autenticação.

## Principais funcionalidades

- Selecionar as operações que são expostas como ferramentas.
- Configurar políticas, como um limite de pedidos, para essas operações.

## Praticar sem implementar

Imagine uma API com `GET /orders/{id}` e `DELETE /orders/{id}`. Escolha a
operação só de leitura `GET` para uma primeira ferramenta. Anote o ID de encomenda obrigatório,
a permissão necessária para o autor do pedido e o que deverá acontecer se a encomenda estiver
em falta. Um limite de pedidos protege a capacidade, mas não autoriza o acesso; não
exponha a operação de eliminação sem uma necessidade comercial e aprovação explícitas.

## Opcional: Importar uma API

Se a sua instância do API Management não contiver uma API, siga as instruções para
[Importar e publicar uma API de back-end](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Opcional: Expor uma API como servidor MCP

Para expor os pontos finais da API, siga estes passos:

1. Aceda ao Portal do Azure no seguinte endereço <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Aceda à sua instância do API Management.

1. No menu à esquerda, selecione APIs > Servidores MCP > + Criar novo servidor MCP.

1. Em API, selecione uma API REST para expor como servidor MCP.

1. Selecione uma ou mais operações de API para expor como ferramentas. Pode selecionar todas as operações ou apenas operações específicas.

    ![Selecionar os métodos a expor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Selecione **Criar**.

1. Aceda à opção de menu **APIs** e **Servidores MCP**, deverá ver o seguinte:

    ![Veja o servidor MCP no painel principal](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    O servidor MCP é criado e as operações da API são expostas como ferramentas. O servidor MCP é apresentado no painel Servidores MCP. A coluna URL mostra o ponto final do servidor MCP que pode chamar para testes ou numa aplicação cliente.

## Opcional: Configurar políticas

As políticas são regras XML aplicadas aos pedidos. O exemplo seguinte limita as chamadas
por endereço IP do cliente. Um limite de pedidos não substitui a autenticação nem a autorização.

Veja como configurar uma política para limitar os pedidos ao seu servidor MCP:

1. No portal, em APIs, selecione **Servidores MCP**.

1. Selecione o servidor MCP que criou.

1. No menu à esquerda, em MCP, selecione **Políticas**.

1. No editor de políticas, adicione ou edite as políticas que pretende aplicar às ferramentas do servidor MCP. As políticas são definidas em formato XML. Por exemplo, pode adicionar uma política para limitar as chamadas às ferramentas do servidor MCP (neste exemplo, 5 chamadas por cada período de 30 segundos e por endereço IP de cliente). Eis o XML que limitará os pedidos:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Eis uma imagem do editor de políticas:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Experimente

Vamos confirmar se o nosso servidor MCP está a funcionar como esperado.

> [!NOTE]
> Atualmente, o Azure API Management expõe este servidor através de Streamable
> HTTP `/mcp` endpoint. O transporte HTTP+SSE anterior `/sse` está obsoleto e
> só deve ser utilizado com clientes antigos.

O VS Code com GitHub Copilot é a aplicação anfitriã; cria um cliente MCP
para cada servidor configurado. Para a configuração nativa, utilize **MCP: Add Server** e guarde
o servidor em **Copilot Global** ou, quando disponível, na raiz da área de trabalho `.mcp.json`.
Estes destinos nativos utilizam o `mcpServers` esquema:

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

Não utilize `.vscode/mcp.json` para uma nova configuração do Copilot. Esse ficheiro gerido pelo editor
utiliza o `servers` esquema do Local harness obsoleto. Consulte
[o guia de configuração do MCP do VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
para obter informações sobre os destinos atuais e a compatibilidade.

Se o seu produto APIM exigir uma chave de subscrição, configure
**Ocp-Apim-Subscription-Key**. Este mecanismo de acesso específico do APIM não é um
token de portador OAuth. Forneça a chave sem um `Bearer` prefixo e não a guarde
num ficheiro de configuração partilhado. A configuração nativa pode fazer referência a uma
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

Defina `APIM_KEY` no ambiente disponível para o anfitrião do Copilot. Para uma
implementação MCP protegida por OAuth, siga as
[orientações de segurança do MCP do APIM](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
e a [especificação atual de autorização do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
uma chave de subscrição não substitui a autorização do utilizador.

As capturas de ecrã do APIM incluídas nas ligações mostram uma configuração anterior gerida pelo editor e podem não
corresponder à interface atual do Copilot. Os passos na interface do VS Code e o ponto final remoto não foram
testados nesta lição.

### Utilize o modo Agente

Depois de adicionar o servidor através de um destino nativo do Copilot, abra o modo Agente
e verifique se as respetivas ferramentas estão listadas. A interface atual pode diferir das
capturas de ecrã incluídas nas ligações, que mostram um fluxo de configuração anterior.

Deverá existir um ícone Ferramentas como este, onde são listadas as ferramentas expostas pelo seu servidor:

![Ferramentas do servidor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Clique no ícone das ferramentas e deverá ver uma lista de ferramentas como esta:

    ![Ferramentas](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Introduza um pedido no chat para invocar a ferramenta. Por exemplo, se selecionou uma ferramenta para obter informações sobre uma encomenda, pode perguntar ao agente sobre uma encomenda. Eis um exemplo de pedido:

    ```text
    get information from order 2
    ```

    Será apresentado um ícone de ferramentas a pedir-lhe que avance com a chamada de uma ferramenta. Selecione para continuar a executar a ferramenta; deverá ver agora um resultado semelhante a este:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Verificar e resolver problemas

Para uma ferramenta de encomendas só de leitura, espere uma resposta relativa a uma encomenda que o autor do pedido esteja
autorizado a consultar, ou um erro explícito se esta não existir. A resposta exata
depende do back-end; não é garantido que o ID de encomenda do exemplo exista.
Se o servidor não aparecer listado no VS Code, verifique o URL e a configuração com base no
[guia de configuração do MCP do VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Se um pedido for rejeitado, verifique a subscrição e a política de autorização do APIM;
nunca cole chaves em ficheiros controlados pelo código-fonte. Se a descoberta falhar, verifique a
versão do protocolo suportada pelo gateway implementado, em vez de presumir que um ponto final
HTTP é atual.

## Resumo

O gateway expõe operações de API selecionadas como ferramentas e aplica as políticas
configuradas. A seleção, a autorização e a limitação de pedidos são decisões distintas.
Remova os recursos criados para este exercício quando já não forem necessários, seguindo
as políticas de limpeza e retenção da sua organização.


## Referências

Saiba mais:

- [Tutorial sobre o Azure API Management e MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Exemplo em Python: Proteger servidores MCP remotos com o Azure API Management (experimental)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [Laboratório de autorização de clientes MCP](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Utilizar a extensão do Azure API Management para VS Code para importar e gerir APIs](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Registar e detetar servidores MCP remotos no Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [Gateway de IA](https://github.com/Azure-Samples/AI-Gateway) Excelente repositório que demonstra muitas funcionalidades de IA com o Azure API Management
- [Workshops sobre o gateway de IA](https://azure-samples.github.io/AI-Gateway/)  Inclui workshops que utilizam o Portal do Azure, uma excelente forma de começar a avaliar as funcionalidades de IA.

## O que se segue

- Estudo de caso opcional anterior: [Azure DevOps e YouTube](./UpdateADOItemsFromYT.md)
- Estudo de caso opcional seguinte: [Publicação nas redes sociais](./publora-social-publishing.md)
- Voltar a: [Descrição geral dos estudos de caso](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->