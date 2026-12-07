# Case Study: Expose REST API in API Management as an MCP server

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Time:** 20–40 minutes, excluding account setup and
cloud provisioning. Complete the [documentation case](./docs-mcp/README.md)
and review [security](../02-Security/README.md) first. The no-cost exercise
below requires only the example scenario; the optional portal walkthrough
requires an Azure subscription, an API Management instance, an imported REST
API, VS Code, and Copilot access. Azure resources can incur charges.

An API endpoint is an address for an operation. A gateway sits in front of an
API and applies configured rules to requests. A JSON Web Token (JWT) can carry
claims used for authorization; a rate limit caps requests within a time window.

## Learning objectives

- Explain how an API operation becomes an MCP tool through a gateway.
- Select a read-only operation and identify its access and rate-limit needs.

Azure API Management places a gateway in front of APIs. Depending on your
configuration, it can check credentials, limit request rates, and route
requests to backend endpoints. It also offers
[AI gateway capabilities](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Why MCP + Azure API Management?

An MCP tool can use an existing API operation. API Management exposes selected
operations through an MCP server while applying the gateway policies you configure.

## Overview

This case explores how to expose selected API operations as MCP tools.

The optional portal workflow follows the
[API Management instructions](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Your deployment's support for the target revision must be tested separately.
To verify MCP 2026-07-28 support for the Streamable HTTP endpoint,
use a strict modern SDK client
to transmit `server/discover`, inspect `supportedVersions`, and exercise
`tools/list` and a read-only `tools/call`. The
[documentation client](./docs-mcp/solution/python/README.md) demonstrates that
discovery boundary; an APIM deployment also needs its own authentication setup.

## Key Features

- Select which operations are exposed as tools.
- Configure policies, such as a rate limit, for those operations.

## Practice without deploying

Imagine an API with `GET /orders/{id}` and `DELETE /orders/{id}`. Choose the
read-only `GET` operation for a first tool. Write down its required order ID,
the caller's required permission, and what should happen when the order is
missing. A rate limit protects capacity but doesn't authorize access; don't
expose the delete operation without an explicit business need and approval.

## Optional: Import an API

If your API Management instance doesn't contain an API, follow
[Import and publish a backend API](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Optional: Expose an API as an MCP server

To expose the API endpoints, follow these steps:

1. Navigate to Azure Portal and the following address <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Navigate to your API Management instance.

1. In the left menu, select APIs > MCP Servers > + Create new MCP Server.

1. In API, select a REST API to expose as an MCP server.

1. Select one or more API Operations to expose as tools. You can select all operations or only specific operations.

    ![Select methods to expose](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Select **Create**.

1. Navigate to the menu options **APIs** and **MCP Servers**. You should see the following:

    ![See the MCP Server in the main pane](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    The MCP server is created, and the API operations are exposed as tools. The MCP server is listed in the MCP Servers pane. The URL column shows the endpoint of the MCP server, which you can call for testing or from within a client application.

## Optional: Configure policies

Policies are XML rules applied to requests. The following example limits calls
by client IP address. A rate limit doesn't replace authentication or authorization.

Here's how you can set up a policy to rate-limit your MCP server:

1. In the portal, under APIs, select **MCP Servers**.

1. Select the MCP server you created.

1. In the left menu, under MCP, select **Policies**.

1. In the policy editor, add or edit the policies you want to apply to the MCP server's tools. The policies are defined in XML format. For example, you can add a policy to limit calls to the MCP server's tools (in this example, 5 calls per 30 seconds per client IP address). Here's XML that will rate-limit calls:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Here's an image of the policy editor:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Try it out

Let's make sure our MCP server is working as intended.

> [!NOTE]
> Azure API Management currently exposes this server through the Streamable
> HTTP `/mcp` endpoint. The older HTTP+SSE `/sse` transport is deprecated and
> should be used only with legacy clients.

VS Code with GitHub Copilot is the host application; it creates an MCP client
for each configured server. For native setup, use **MCP: Add Server** and save
the server to **Copilot Global** or, when offered, a workspace-root `.mcp.json`.
These native destinations use the `mcpServers` schema:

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

Don't use `.vscode/mcp.json` for a new Copilot setup. That editor-managed file
uses the `servers` schema for the deprecated Local harness. See
[VS Code's MCP configuration guide](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
for current destinations and compatibility details.

If your APIM product requires a subscription key, configure
**Ocp-Apim-Subscription-Key**. This APIM-specific access mechanism isn't an
OAuth bearer token. Supply the key without a `Bearer` prefix, and don't store
it in a shared configuration file. The native configuration can reference an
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

Set `APIM_KEY` in the environment available to the Copilot host. For an
OAuth-protected MCP deployment, follow
[APIM's MCP security guidance](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
and the [current MCP authorization specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
a subscription key isn't a substitute for user authorization.

The linked APIM screenshots show an earlier editor-managed setup and may not
match the current Copilot UI. The VS Code UI steps and remote endpoint haven't
been tested in this lesson.

### Use Agent mode

After adding the server through a native Copilot destination, open Agent mode
and check whether its tools are listed. The current UI may differ from the
linked screenshots, which show an earlier setup flow.

There should be a Tools icon like this, where the tools exposed by your server are listed:

![Tools from the server](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Click the tools icon to see a list of tools like this:

    ![Tools](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Enter a prompt in the chat to invoke the tool. For example, if you selected a tool to get information about an order, you can ask the agent about an order. Here's an example prompt:

    ```text
    get information from order 2
    ```

    You will now see a tools icon asking you to proceed with calling a tool. Select it to continue running the tool; you should then see output like this:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **What you see above depends on which tools you've set up, but the idea is that you get a textual response like the one above.**

## Check and troubleshoot

For a read-only order tool, expect a response for an order the caller is
authorized to read, or an explicit error if it doesn't exist. The exact response
depends on the backend; the example order ID isn't guaranteed to exist.
If the server isn't listed in VS Code, check the URL and configuration against
[VS Code's MCP configuration guide](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
For a rejected request, check the APIM subscription and authorization policy;
never paste keys into source-controlled files. If discovery fails, verify the
deployed gateway's supported protocol version instead of assuming that an HTTP
endpoint is current.

## Summary

The gateway exposes selected API operations as tools and applies configured
policies. Selection, authorization, and rate limiting are separate decisions.
Remove any resources created for this exercise when no longer needed, following
your organization's cleanup and retention policies.


## References

Here's how you can learn more:

- [Tutorial on Azure API Management and MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Python sample: Secure remote MCP servers using Azure API Management (experimental)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [MCP client authorization lab](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Use the Azure API Management extension for VS Code to import and manage APIs](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Register and discover remote MCP servers in Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI Gateway](https://github.com/Azure-Samples/AI-Gateway) Great repo that shows many AI capabilities with Azure API Management
- [AI Gateway workshops](https://azure-samples.github.io/AI-Gateway/)  Contains workshops using Azure Portal, which is a great way to start evaluating AI capabilities.

## What's Next

- Previous optional case: [Azure DevOps and YouTube](./UpdateADOItemsFromYT.md)
- Next optional case: [Social publishing](./publora-social-publishing.md)
- Back to: [Case studies overview](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->