# Case study: Show REST API for inside API Management as MCP server

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Middle level. **Time:** 20–40 minutes, no include account setup and
cloud provisioning. Complete the [documentation case](./docs-mcp/README.md)
and check [security](../02-Security/README.md) first. The free exercise
wey dey below need only the example scenario; the optional portal walkthrough
need Azure subscription, API Management instance, imported REST
API, VS Code, and Copilot access. Azure resources fit cost money.

API endpoint na address for one operation. Gateway dey front of
API and e dey apply rules wey dem configure to requests. JSON Web Token (JWT) fit carry
claims wey dem use for authorization; rate limit dey cap requests inside one time window.

## Wetin you go learn

- Explain how gateway dey turn API operation to MCP tool.
- Choose one read-only operation and identify wetin e need for access and rate limit.

Azure API Management dey put gateway for front of APIs. Depending on your
configuration, e fit check credentials, limit how often requests fit come, and route
requests go backend endpoints. E still get
[AI gateway capabilities](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Why MCP + Azure API Management?

MCP tool fit use API operation wey don already dey. API Management dey expose selected
operations through MCP server while e apply gateway policies wey you configure.

## Overview

Dis case dey explore how to expose selected API operations as MCP tools.

The optional portal workflow dey follow the
[API Management instructions](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
You must test your deployment support for the target revision separately.
To confirm say e support MCP 2026-07-28 for Streamable HTTP endpoint,
use strict modern SDK client
to send `server/discover`, inspect `supportedVersions`, and test
`tools/list` and one read-only `tools/call`. The
[documentation client](./docs-mcp/solution/python/README.md) dey show
discovery boundary; APIM deployment still need its own authentication setup.

## Main features

- Choose which operations to expose as tools.
- Configure policies, like rate limit, for those operations.

## Practice without deploying

Imagine say one API get `GET /orders/{id}` and `DELETE /orders/{id}`. Choose the
read-only `GET` operation for your first tool. Write down the order ID wey e need,
the permission wey the caller need, and wetin suppose happen if the order
no dey. Rate limit dey protect capacity but e no authorize access; no
expose the delete operation unless business need and approval dey clear.

## Optional: Import API

If your API Management instance no get API, follow
[Import and publish a backend API](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Optional: Expose API as MCP server

To expose the API endpoints, make we follow these steps:

1. Go Azure Portal and open dis address <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Go your API Management instance.

1. For the left menu, choose APIs > MCP Servers > + Create new MCP Server.

1. For API, choose REST API to expose as MCP server.

1. Choose one or more API Operations to expose as tools. You fit choose all operations or only some specific operations.

    ![Choose methods to expose](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Choose **Create**.

1. Go the menu option **APIs** and **MCP Servers**, you suppose see dis:

    ![See the MCP Server for the main pane](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    Dem don create the MCP server and expose the API operations as tools. The MCP server dey listed for MCP Servers pane. The URL column dey show the MCP server endpoint wey you fit call for testing or inside client application.

## Optional: Configure policies

Policies na XML rules wey dem dey apply to requests. The example below dey limit calls
by client IP address. Rate limit no replace authentication or authorization.

Na so you fit set policy to rate limit your MCP Server:

1. For the portal, under APIs, choose **MCP Servers**.

1. Choose the MCP server wey you create.

1. For the left menu, under MCP, choose **Policies**.

1. For the policy editor, add or edit the policies wey you want to apply to the MCP server tools. Dem dey define the policies in XML format. For example, you fit add policy to limit calls to the MCP server tools (for dis example, 5 calls every 30 seconds for each client IP address). Na XML be dis wey go make am rate limit:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Na so the policy editor look for picture:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Try am

Make we confirm say our MCP Server dey work as e suppose.

> [!NOTE]
> Azure API Management dey currently expose dis server through the Streamable
> HTTP `/mcp` endpoint. The old HTTP+SSE `/sse` transport don become deprecated and
> na only legacy clients suppose use am.

VS Code with GitHub Copilot na the host application; e dey create MCP client
for each server wey you configure. For native setup, use **MCP: Add Server** and save
the server to **Copilot Global** or, if e show, one workspace-root `.mcp.json`.
These native destinations dey use the `mcpServers` schema:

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

No use `.vscode/mcp.json` for new Copilot setup. That editor-managed file
dey use the `servers` schema for the deprecated Local harness. See
[VS Code's MCP configuration guide](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
for current destinations and compatibility details.

If your APIM product need subscription key, configure
**Ocp-Apim-Subscription-Key**. Dis APIM-specific access method no be
OAuth bearer token. Supply the key without `Bearer` prefix, and no store
am inside shared configuration file. The native configuration fit reference one
environment variable:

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

Set `APIM_KEY` for the environment wey Copilot host fit access. For
OAuth-protected MCP deployment, follow
[APIM's MCP security guidance](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
and the [current MCP authorization specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
subscription key no replace user authorization.

The linked APIM screenshots dey show older editor-managed setup and e fit no
match current Copilot UI. Dem never test the VS Code UI steps and remote endpoint
for dis lesson.

### Use Agent mode

After you add the server through native Copilot destination, open Agent mode
and check whether e list the tools. The current UI fit differ from the
linked screenshots, wey dey show older setup flow.

Tools icon suppose dey like dis, and e go list the exposed tools from your server:

![Tools from the server](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Click the tools icon and you suppose see list of tools like dis:

    ![Tools](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Enter prompt for the chat to call the tool. For example, if you choose tool to get information about order, you fit ask the agent about an order. Na example prompt be dis:

    ```text
    get information from order 2
    ```

    You go see tools icon wey dey ask you to continue make e call one tool. Choose to continue running the tool; you suppose see output like dis:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Check and fix problem

For read-only order tool, expect response for order wey the caller get permission to
read, or clear error if e no dey. The exact response
depend on the backend; no guarantee say the example order ID dey.
If the server no dey listed for VS Code, check the URL and configuration against
[VS Code's MCP configuration guide](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
If request get rejected, check the APIM subscription and authorization policy;
no ever paste keys inside files wey source control dey track. If discovery fail, verify the
deployed gateway supported protocol version instead of just assuming say HTTP
endpoint dey current.

## Summary

The gateway dey expose selected API operations as tools and apply the policies wey dem configure.
Choosing, authorization, and rate limiting na separate decisions.
Remove any resources wey you create for dis exercise when you no need dem again, as
your organization cleanup and retention policies talk.


## References

Na so you fit learn more:

- [Tutorial on Azure API Management and MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Python sample: Secure remote MCP servers using Azure API Management (experimental)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [MCP client authorization lab](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Use Azure API Management extension for VS Code to import and manage APIs](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Register and discover remote MCP servers in Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI Gateway](https://github.com/Azure-Samples/AI-Gateway) Better repo wey dey show plenty AI capabilities with Azure API Management
- [AI Gateway workshops](https://azure-samples.github.io/AI-Gateway/)  E get workshops wey use Azure Portal, wey na fine way to start evaluating AI capabilities.

## Wetin go next

- Previous optional case: [Azure DevOps and YouTube](./UpdateADOItemsFromYT.md)
- Next optional case: [Social publishing](./publora-social-publishing.md)
- Go back to: [Case studies overview](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->