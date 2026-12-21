# ਕੇਸ ਅਧਿਐਨ: API Management ਵਿੱਚ REST API ਨੂੰ MCP ਸਰਵਰ ਵਜੋਂ ਉਪਲਬਧ ਕਰਨਾ

ਇਹ ਪਾਠ ਇਸ ਲਈ ਹੈ [MCP ਵਿਸ਼ੇਸ਼ਣ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ਪੱਧਰ:** ਦਰਮਿਆਨਾ। **ਸਮਾਂ:** 20–40 ਮਿੰਟ, ਖਾਤਾ ਸੈੱਟਅੱਪ ਅਤੇ
ਕਲਾਉਡ ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ ਤੋਂ ਇਲਾਵਾ। ਪਹਿਲਾਂ [ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਵਾਲਾ ਕੇਸ](./docs-mcp/README.md)
ਪੂਰਾ ਕਰੋ ਅਤੇ [ਸੁਰੱਖਿਆ ਦੀ](../02-Security/README.md) ਸਮੀਖਿਆ ਕਰੋ। ਹੇਠਾਂ ਦਿੱਤੀ ਬਿਨਾਂ ਲਾਗਤ ਵਾਲੀ ਕਸਰਤ
ਲਈ ਸਿਰਫ਼ ਉਦਾਹਰਨ ਵਾਲਾ ਦ੍ਰਿਸ਼ ਲੋੜੀਂਦਾ ਹੈ; ਵਿਕਲਪਿਕ ਪੋਰਟਲ ਵਾਕਥਰੂ
ਲਈ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ, API Management ਇੰਸਟੈਂਸ, ਇੱਕ ਇੰਪੋਰਟ ਕੀਤੀ REST
API, VS Code ਅਤੇ Copilot ਦੀ ਪਹੁੰਚ ਲੋੜੀਂਦੀ ਹੈ। Azure ਸਰੋਤਾਂ ਲਈ ਖਰਚਾ ਹੋ ਸਕਦਾ ਹੈ।

API ਐਂਡਪੌਇੰਟ ਕਿਸੇ ਓਪਰੇਸ਼ਨ ਦਾ ਪਤਾ ਹੁੰਦਾ ਹੈ। ਗੇਟਵੇ API ਦੇ ਸਾਹਮਣੇ ਹੁੰਦਾ ਹੈ ਅਤੇ ਬੇਨਤੀਆਂ ਉੱਤੇ
ਕੌਂਫਿਗਰ ਕੀਤੇ ਨਿਯਮ ਲਾਗੂ ਕਰਦਾ ਹੈ। JSON Web Token (JWT) ਅਜਿਹੇ
ਕਲੇਮ ਰੱਖ ਸਕਦਾ ਹੈ ਜੋ ਅਧਿਕਾਰ ਦੇਣ ਲਈ ਵਰਤੇ ਜਾਂਦੇ ਹਨ; ਰੇਟ ਲਿਮਿਟ ਇੱਕ ਸਮੇਂ ਦੀ ਮਿਆਦ ਵਿੱਚ ਬੇਨਤੀਆਂ ਦੀ ਗਿਣਤੀ ਸੀਮਤ ਕਰਦੀ ਹੈ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

- ਸਮਝਾਓ ਕਿ ਗੇਟਵੇ ਰਾਹੀਂ API ਓਪਰੇਸ਼ਨ MCP ਟੂਲ ਕਿਵੇਂ ਬਣਦਾ ਹੈ।
- ਸਿਰਫ਼ ਪੜ੍ਹਨ ਵਾਲਾ ਓਪਰੇਸ਼ਨ ਚੁਣੋ ਅਤੇ ਉਸ ਦੀ ਪਹੁੰਚ ਅਤੇ ਰੇਟ-ਲਿਮਿਟ ਦੀਆਂ ਲੋੜਾਂ ਪਛਾਣੋ।

Azure API Management APIs ਦੇ ਸਾਹਮਣੇ ਇੱਕ ਗੇਟਵੇ ਰੱਖਦਾ ਹੈ। ਤੁਹਾਡੀ
ਕੌਂਫਿਗਰੇਸ਼ਨ ਦੇ ਆਧਾਰ 'ਤੇ, ਇਹ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਦੀ ਜਾਂਚ ਕਰ ਸਕਦਾ ਹੈ, ਬੇਨਤੀਆਂ ਦੀ ਦਰ ਸੀਮਤ ਕਰ ਸਕਦਾ ਹੈ ਅਤੇ
ਬੇਨਤੀਆਂ ਨੂੰ ਬੈਕਐਂਡ ਐਂਡਪੌਇੰਟਾਂ ਵੱਲ ਭੇਜ ਸਕਦਾ ਹੈ। ਇਹ
[AI ਗੇਟਵੇ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## MCP + Azure API Management ਕਿਉਂ?

MCP ਟੂਲ ਮੌਜੂਦਾ API ਓਪਰੇਸ਼ਨ ਦੀ ਵਰਤੋਂ ਕਰ ਸਕਦਾ ਹੈ। API Management ਚੁਣੇ ਹੋਏ
ਓਪਰੇਸ਼ਨਾਂ ਨੂੰ MCP ਸਰਵਰ ਰਾਹੀਂ ਉਪਲਬਧ ਕਰਦਾ ਹੈ ਅਤੇ ਤੁਹਾਡੇ ਕੌਂਫਿਗਰ ਕੀਤੇ ਗੇਟਵੇ ਨਿਯਮ ਲਾਗੂ ਕਰਦਾ ਹੈ।

## ਸੰਖੇਪ ਜਾਣਕਾਰੀ

ਇਸ ਕੇਸ ਵਿੱਚ ਦੇਖਿਆ ਜਾਂਦਾ ਹੈ ਕਿ ਚੁਣੇ ਹੋਏ API ਓਪਰੇਸ਼ਨਾਂ ਨੂੰ MCP ਟੂਲਾਂ ਵਜੋਂ ਕਿਵੇਂ ਉਪਲਬਧ ਕਰਨਾ ਹੈ।

ਵਿਕਲਪਿਕ ਪੋਰਟਲ ਵਰਕਫਲੋ ਵਿੱਚ
[API Management ਦੀਆਂ ਹਦਾਇਤਾਂ](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
ਤੁਹਾਡੇ ਡਿਪਲੌਇਮੈਂਟ ਵੱਲੋਂ ਟਾਰਗੇਟ ਰੀਵਿਜ਼ਨ ਲਈ ਸਮਰਥਨ ਦੀ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਜਾਂਚ ਕਰਨੀ ਲਾਜ਼ਮੀ ਹੈ।
Streamable HTTP ਐਂਡਪੌਇੰਟ ਲਈ MCP 2026-07-28 ਦੇ ਸਮਰਥਨ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨ ਵਾਸਤੇ,
ਇੱਕ ਸਖ਼ਤ ਆਧੁਨਿਕ SDK ਕਲਾਇੰਟ ਵਰਤੋ
ਭੇਜਣ ਲਈ `server/discover`ਦੀ ਜਾਂਚ ਕਰਨ ਲਈ `supportedVersions`ਅਤੇ ਇਸਨੂੰ ਅਜ਼ਮਾਉਣ ਲਈ
`tools/list` ਅਤੇ ਸਿਰਫ਼ ਪੜ੍ਹਨ ਵਾਲੇ `tools/call`।
[ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਵਾਲਾ ਕਲਾਇੰਟ](./docs-mcp/solution/python/README.md) ਦਿਖਾਉਂਦਾ ਹੈ ਕਿ
ਖੋਜ ਦੀ ਹੱਦ ਕਿੱਥੇ ਹੈ; APIM ਡਿਪਲੌਇਮੈਂਟ ਲਈ ਆਪਣਾ ਪ੍ਰਮਾਣੀਕਰਨ ਸੈੱਟਅੱਪ ਵੀ ਲੋੜੀਂਦਾ ਹੈ।

## ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ

- ਚੁਣੋ ਕਿ ਕਿਹੜੇ ਓਪਰੇਸ਼ਨ ਟੂਲਾਂ ਵਜੋਂ ਉਪਲਬਧ ਹੋਣ।
- ਉਨ੍ਹਾਂ ਓਪਰੇਸ਼ਨਾਂ ਲਈ ਨੀਤੀਆਂ ਕੌਂਫਿਗਰ ਕਰੋ, ਜਿਵੇਂ ਕਿ ਰੇਟ ਲਿਮਿਟ।

## ਡਿਪਲੌਇਮੈਂਟ ਤੋਂ ਬਿਨਾਂ ਅਭਿਆਸ ਕਰੋ

ਕਲਪਨਾ ਕਰੋ ਕਿ ਇੱਕ API ਵਿੱਚ `GET /orders/{id}` ਅਤੇ `DELETE /orders/{id}`ਹਨ। ਪਹਿਲੇ ਟੂਲ ਲਈ
ਸਿਰਫ਼ ਪੜ੍ਹਨ ਵਾਲਾ `GET` ਓਪਰੇਸ਼ਨ ਚੁਣੋ। ਇਸ ਦਾ ਲੋੜੀਂਦਾ ਆਰਡਰ ID ਲਿਖੋ,
ਕਾਲ ਕਰਨ ਵਾਲੇ ਦੀ ਲੋੜੀਂਦੀ ਇਜਾਜ਼ਤ, ਅਤੇ ਆਰਡਰ
ਨਾ ਮਿਲਣ 'ਤੇ ਕੀ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਰੇਟ ਲਿਮਿਟ ਸਮਰੱਥਾ ਦੀ ਰੱਖਿਆ ਕਰਦੀ ਹੈ, ਪਰ ਪਹੁੰਚ ਦਾ ਅਧਿਕਾਰ ਨਹੀਂ ਦਿੰਦੀ;
ਸਪਸ਼ਟ ਕਾਰੋਬਾਰੀ ਲੋੜ ਅਤੇ ਮਨਜ਼ੂਰੀ ਤੋਂ ਬਿਨਾਂ ਮਿਟਾਉਣ ਵਾਲਾ ਓਪਰੇਸ਼ਨ ਉਪਲਬਧ ਨਾ ਕਰੋ।

## ਵਿਕਲਪਿਕ: ਇੱਕ API ਇੰਪੋਰਟ ਕਰੋ

ਜੇ ਤੁਹਾਡੇ API Management ਇੰਸਟੈਂਸ ਵਿੱਚ ਕੋਈ API ਨਹੀਂ ਹੈ, ਤਾਂ
[ਬੈਕਐਂਡ API ਇੰਪੋਰਟ ਅਤੇ ਪ੍ਰਕਾਸ਼ਿਤ ਕਰੋ](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## ਵਿਕਲਪਿਕ: ਇੱਕ API ਨੂੰ MCP ਸਰਵਰ ਵਜੋਂ ਉਪਲਬਧ ਕਰੋ

API ਐਂਡਪੌਇੰਟ ਉਪਲਬਧ ਕਰਨ ਲਈ, ਆਓ ਇਹ ਕਦਮ ਚੱਲੀਏ:

1. Azure Portal 'ਤੇ ਜਾਓ ਅਤੇ ਹੇਠਾਂ ਦਿੱਤਾ ਪਤਾ ਖੋਲ੍ਹੋ <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
ਆਪਣੇ API Management ਇੰਸਟੈਂਸ 'ਤੇ ਜਾਓ।

1. ਖੱਬੇ ਪਾਸੇ ਦੇ ਮੀਨੂ ਵਿੱਚ, APIs ਚੁਣੋ > MCP Servers > + ਨਵਾਂ MCP Server ਬਣਾਓ।

1. API ਵਿੱਚ, MCP ਸਰਵਰ ਵਜੋਂ ਉਪਲਬਧ ਕਰਨ ਲਈ ਇੱਕ REST API ਚੁਣੋ।

1. ਟੂਲਾਂ ਵਜੋਂ ਉਪਲਬਧ ਕਰਨ ਲਈ ਇੱਕ ਜਾਂ ਵੱਧ API ਓਪਰੇਸ਼ਨ ਚੁਣੋ। ਤੁਸੀਂ ਸਾਰੇ ਓਪਰੇਸ਼ਨ ਜਾਂ ਸਿਰਫ਼ ਖਾਸ ਓਪਰੇਸ਼ਨ ਚੁਣ ਸਕਦੇ ਹੋ।

    ![ਉਪਲਬਧ ਕਰਨ ਲਈ ਵਿਧੀਆਂ ਚੁਣੋ](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. ਚੁਣੋ **ਬਣਾਓ**.

1. ਮੀਨੂ ਵਿਕਲਪ 'ਤੇ ਜਾਓ **APIs** ਅਤੇ **MCP Servers**, ਤੁਹਾਨੂੰ ਇਹ ਦਿਖਾਈ ਦੇਣਾ ਚਾਹੀਦਾ ਹੈ:

    ![ਮੁੱਖ ਪੈਨ ਵਿੱਚ MCP ਸਰਵਰ ਵੇਖੋ](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    MCP ਸਰਵਰ ਬਣ ਗਿਆ ਹੈ ਅਤੇ API ਓਪਰੇਸ਼ਨ ਟੂਲਾਂ ਵਜੋਂ ਉਪਲਬਧ ਹਨ। MCP ਸਰਵਰ MCP Servers ਪੈਨ ਵਿੱਚ ਸੂਚੀਬੱਧ ਹੈ। URL ਕਾਲਮ MCP ਸਰਵਰ ਦਾ ਐਂਡਪੌਇੰਟ ਦਿਖਾਉਂਦਾ ਹੈ, ਜਿਸਨੂੰ ਤੁਸੀਂ ਜਾਂਚ ਲਈ ਜਾਂ ਕਲਾਇੰਟ ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਕਾਲ ਕਰ ਸਕਦੇ ਹੋ।

## ਵਿਕਲਪਿਕ: ਨੀਤੀਆਂ ਕੌਂਫਿਗਰ ਕਰੋ

ਨੀਤੀਆਂ XML ਨਿਯਮ ਹੁੰਦੀਆਂ ਹਨ ਜੋ ਬੇਨਤੀਆਂ 'ਤੇ ਲਾਗੂ ਹੁੰਦੀਆਂ ਹਨ। ਹੇਠਾਂ ਦਿੱਤੀ ਉਦਾਹਰਨ ਕਾਲਾਂ ਨੂੰ
ਕਲਾਇੰਟ IP ਪਤੇ ਦੇ ਆਧਾਰ 'ਤੇ ਸੀਮਤ ਕਰਦੀ ਹੈ। ਰੇਟ ਲਿਮਿਟ ਪ੍ਰਮਾਣੀਕਰਨ ਜਾਂ ਅਧਿਕਾਰ ਦੇਣ ਦੀ ਥਾਂ ਨਹੀਂ ਲੈਂਦੀ।

ਆਪਣੇ MCP ਸਰਵਰ ਲਈ ਰੇਟ ਲਿਮਿਟ ਨੀਤੀ ਸੈੱਟ ਕਰਨ ਦਾ ਤਰੀਕਾ ਇਹ ਹੈ:

1. ਪੋਰਟਲ ਵਿੱਚ, APIs ਹੇਠਾਂ, ਚੁਣੋ **MCP Servers**.

1. ਤੁਹਾਡੇ ਵੱਲੋਂ ਬਣਾਇਆ MCP ਸਰਵਰ ਚੁਣੋ।

1. ਖੱਬੇ ਪਾਸੇ ਦੇ ਮੀਨੂ ਵਿੱਚ, MCP ਹੇਠਾਂ, ਚੁਣੋ **Policies**.

1. ਨੀਤੀ ਸੰਪਾਦਕ ਵਿੱਚ, ਉਹ ਨੀਤੀਆਂ ਸ਼ਾਮਲ ਕਰੋ ਜਾਂ ਸੋਧੋ ਜੋ ਤੁਸੀਂ MCP ਸਰਵਰ ਦੇ ਟੂਲਾਂ 'ਤੇ ਲਾਗੂ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹੋ। ਨੀਤੀਆਂ XML ਫਾਰਮੈਟ ਵਿੱਚ ਪਰਿਭਾਸ਼ਿਤ ਹੁੰਦੀਆਂ ਹਨ। ਉਦਾਹਰਨ ਲਈ, ਤੁਸੀਂ MCP ਸਰਵਰ ਦੇ ਟੂਲਾਂ ਲਈ ਕਾਲਾਂ ਸੀਮਤ ਕਰਨ ਵਾਲੀ ਨੀਤੀ ਸ਼ਾਮਲ ਕਰ ਸਕਦੇ ਹੋ (ਇਸ ਉਦਾਹਰਨ ਵਿੱਚ, ਹਰੇਕ ਕਲਾਇੰਟ IP ਪਤੇ ਲਈ ਹਰ 30 ਸਕਿੰਟਾਂ ਵਿੱਚ 5 ਕਾਲਾਂ)। ਰੇਟ ਲਿਮਿਟ ਲਾਗੂ ਕਰਨ ਵਾਲਾ XML ਇਹ ਹੈ:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    ਨੀਤੀ ਸੰਪਾਦਕ ਦੀ ਤਸਵੀਰ ਇੱਥੇ ਹੈ:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## ਇਸਨੂੰ ਅਜ਼ਮਾਓ

ਆਓ ਯਕੀਨੀ ਬਣਾਈਏ ਕਿ ਸਾਡਾ MCP ਸਰਵਰ ਉਮੀਦ ਮੁਤਾਬਕ ਕੰਮ ਕਰ ਰਿਹਾ ਹੈ।

> [!NOTE]
> Azure API Management ਇਸ ਵੇਲੇ ਇਸ ਸਰਵਰ ਨੂੰ Streamable
> HTTP `/mcp` ਐਂਡਪੌਇੰਟ ਰਾਹੀਂ ਉਪਲਬਧ ਕਰਦਾ ਹੈ। ਪੁਰਾਣਾ HTTP+SSE `/sse` ਟ੍ਰਾਂਸਪੋਰਟ ਬੰਦ ਕੀਤਾ ਜਾ ਰਿਹਾ ਹੈ ਅਤੇ
> ਇਸਦੀ ਵਰਤੋਂ ਸਿਰਫ਼ ਪੁਰਾਣੇ ਕਲਾਇੰਟਾਂ ਨਾਲ ਹੀ ਕੀਤੀ ਜਾਣੀ ਚਾਹੀਦੀ ਹੈ।

VS Code with GitHub Copilot ਹੋਸਟ ਐਪਲੀਕੇਸ਼ਨ ਹੈ; ਇਹ ਹਰ ਕੌਂਫਿਗਰ ਕੀਤੇ ਸਰਵਰ ਲਈ ਇੱਕ MCP ਕਲਾਇੰਟ
ਬਣਾਉਂਦਾ ਹੈ। ਮੂਲ ਸੈੱਟਅੱਪ ਲਈ, ਵਰਤੋ **MCP: Add Server** ਅਤੇ ਸਰਵਰ ਨੂੰ
ਵਿੱਚ ਸੇਵ ਕਰੋ **Copilot Global** ਜਾਂ, ਜੇ ਵਿਕਲਪ ਦਿੱਤਾ ਹੋਵੇ, ਵਰਕਸਪੇਸ ਦੇ ਰੂਟ ਵਿੱਚ। `.mcp.json`.
ਇਹ ਮੂਲ ਟਿਕਾਣੇ `mcpServers` ਸਕੀਮਾ ਵਰਤਦੇ ਹਨ:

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

ਵਰਤੋਂ ਨਾ ਕਰੋ `.vscode/mcp.json` ਨਵੇਂ Copilot ਸੈੱਟਅੱਪ ਲਈ। ਸੰਪਾਦਕ ਵੱਲੋਂ ਪ੍ਰਬੰਧਿਤ ਇਹ ਫ਼ਾਈਲ
ਇਹ `servers` ਪੁਰਾਣੇ Local harness ਵਾਲਾ ਸਕੀਮਾ ਵਰਤਦੀ ਹੈ। ਵੇਖੋ
[VS Code ਦੀ MCP ਕੌਂਫਿਗਰੇਸ਼ਨ ਗਾਈਡ](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
ਮੌਜੂਦਾ ਟਿਕਾਣਿਆਂ ਅਤੇ ਅਨੁਕੂਲਤਾ ਦੇ ਵੇਰਵਿਆਂ ਲਈ।

ਜੇ ਤੁਹਾਡੇ APIM ਉਤਪਾਦ ਲਈ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਕੁੰਜੀ ਲੋੜੀਂਦੀ ਹੈ, ਤਾਂ ਕੌਂਫਿਗਰ ਕਰੋ
**Ocp-Apim-Subscription-Key**. APIM-ਵਿਸ਼ੇਸ਼ ਪਹੁੰਚ ਵਿਧੀ
OAuth bearer token ਨਹੀਂ ਹੈ। ਕੁੰਜੀ ਨੂੰ `Bearer` ਬਿਨਾਂ ਕਿਸੇ ਪ੍ਰੀਫ਼ਿਕਸ ਦੇ ਦਿਓ, ਅਤੇ ਇਸਨੂੰ
ਸਾਂਝੀ ਕੌਂਫਿਗਰੇਸ਼ਨ ਫ਼ਾਈਲ ਵਿੱਚ ਨਾ ਰੱਖੋ। ਮੂਲ ਕੌਂਫਿਗਰੇਸ਼ਨ ਕਿਸੇ
ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਦਾ ਹਵਾਲਾ ਦੇ ਸਕਦੀ ਹੈ:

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

ਸੈੱਟ ਕਰੋ `APIM_KEY` Copilot ਹੋਸਟ ਲਈ ਉਪਲਬਧ ਵਾਤਾਵਰਣ ਵਿੱਚ। ਕਿਸੇ
OAuth-ਸੁਰੱਖਿਅਤ MCP ਡਿਪਲੌਇਮੈਂਟ ਲਈ, ਪਾਲਣਾ ਕਰੋ
[APIM ਦੀ MCP ਸੁਰੱਖਿਆ ਸੰਬੰਧੀ ਹਦਾਇਤਾਂ](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
ਅਤੇ [ਮੌਜੂਦਾ MCP ਅਧਿਕਾਰ-ਪ੍ਰਮਾਣੀਕਰਨ ਵਿਸ਼ੇਸ਼ਣ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਕੁੰਜੀ ਵਰਤੋਂਕਾਰ ਦੇ ਅਧਿਕਾਰ ਦੀ ਥਾਂ ਨਹੀਂ ਲੈਂਦੀ।

ਲਿੰਕ ਕੀਤੀਆਂ APIM ਸਕ੍ਰੀਨਸ਼ਾਟਾਂ ਵਿੱਚ ਸੰਪਾਦਕ ਵੱਲੋਂ ਪ੍ਰਬੰਧਿਤ ਪੁਰਾਣਾ ਸੈੱਟਅੱਪ ਦਿਖਾਇਆ ਗਿਆ ਹੈ ਅਤੇ ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਉਹ
ਮੌਜੂਦਾ Copilot UI ਨਾਲ ਮੇਲ ਨਾ ਖਾਣ। ਇਸ ਪਾਠ ਵਿੱਚ VS Code UI ਦੇ ਕਦਮਾਂ ਅਤੇ ਰਿਮੋਟ ਐਂਡਪੌਇੰਟ ਦੀ
ਜਾਂਚ ਨਹੀਂ ਕੀਤੀ ਗਈ ਹੈ।

### Agent ਮੋਡ ਵਰਤੋ

ਮੂਲ Copilot ਟਿਕਾਣੇ ਰਾਹੀਂ ਸਰਵਰ ਸ਼ਾਮਲ ਕਰਨ ਤੋਂ ਬਾਅਦ, Agent ਮੋਡ ਖੋਲ੍ਹੋ
ਅਤੇ ਜਾਂਚੋ ਕਿ ਕੀ ਇਸਦੇ ਟੂਲ ਸੂਚੀਬੱਧ ਹਨ। ਮੌਜੂਦਾ UI ਲਿੰਕ ਕੀਤੀਆਂ
ਸਕ੍ਰੀਨਸ਼ਾਟਾਂ ਤੋਂ ਵੱਖਰਾ ਹੋ ਸਕਦਾ ਹੈ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਪੁਰਾਣਾ ਸੈੱਟਅੱਪ ਵਰਕਫਲੋ ਦਿਖਾਇਆ ਗਿਆ ਹੈ।

ਇੱਥੇ ਦਿਖਾਏ ਮੁਤਾਬਕ ਇੱਕ Tools ਆਈਕਨ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ ਤੁਹਾਡੇ ਸਰਵਰ ਦੇ ਉਪਲਬਧ ਟੂਲ ਸੂਚੀਬੱਧ ਹੋਣ:

![ਸਰਵਰ ਦੇ ਟੂਲ](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Tools ਆਈਕਨ 'ਤੇ ਕਲਿੱਕ ਕਰੋ ਅਤੇ ਤੁਹਾਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਦਿਖਾਈ ਦੇਣੀ ਚਾਹੀਦੀ ਹੈ:

    ![ਟੂਲ](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. ਟੂਲ ਚਲਾਉਣ ਲਈ ਚੈਟ ਵਿੱਚ ਇੱਕ ਪ੍ਰੌਂਪਟ ਦਿਓ। ਉਦਾਹਰਨ ਲਈ, ਜੇ ਤੁਸੀਂ ਆਰਡਰ ਬਾਰੇ ਜਾਣਕਾਰੀ ਲੈਣ ਵਾਲਾ ਟੂਲ ਚੁਣਿਆ ਹੈ, ਤਾਂ ਤੁਸੀਂ ਏਜੰਟ ਤੋਂ ਕਿਸੇ ਆਰਡਰ ਬਾਰੇ ਪੁੱਛ ਸਕਦੇ ਹੋ। ਪ੍ਰੌਂਪਟ ਦੀ ਇੱਕ ਉਦਾਹਰਨ ਇਹ ਹੈ:

    ```text
    get information from order 2
    ```

    ਹੁਣ ਤੁਹਾਨੂੰ ਟੂਲ ਆਈਕਨ ਦਿਖਾਈ ਦੇਵੇਗਾ ਜੋ ਟੂਲ ਚਲਾਉਣ ਲਈ ਅੱਗੇ ਵਧਣ ਦੀ ਇਜਾਜ਼ਤ ਮੰਗੇਗਾ। ਟੂਲ ਚਲਾਉਣਾ ਜਾਰੀ ਰੱਖਣ ਲਈ ਚੁਣੋ; ਫਿਰ ਤੁਹਾਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਦਾ ਨਤੀਜਾ ਦਿਖਾਈ ਦੇਣਾ ਚਾਹੀਦਾ ਹੈ:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## ਜਾਂਚ ਅਤੇ ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

ਸਿਰਫ਼ ਪੜ੍ਹਨ ਵਾਲੇ ਆਰਡਰ ਟੂਲ ਲਈ, ਉਮੀਦ ਕਰੋ ਕਿ ਉਸ ਆਰਡਰ ਦਾ ਜਵਾਬ ਮਿਲੇਗਾ ਜਿਸਨੂੰ ਕਾਲ ਕਰਨ ਵਾਲਾ
ਪੜ੍ਹਨ ਲਈ ਅਧਿਕਾਰਤ ਹੈ, ਜਾਂ ਜੇ ਉਹ ਮੌਜੂਦ ਨਹੀਂ ਤਾਂ ਸਪਸ਼ਟ ਗਲਤੀ ਮਿਲੇਗੀ। ਸਹੀ ਜਵਾਬ
ਬੈਕਐਂਡ 'ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ; ਇਹ ਯਕੀਨੀ ਨਹੀਂ ਕਿ ਉਦਾਹਰਨ ਵਾਲਾ ਆਰਡਰ ID ਮੌਜੂਦ ਹੋਵੇ।
ਜੇ ਸਰਵਰ VS Code ਵਿੱਚ ਸੂਚੀਬੱਧ ਨਹੀਂ ਹੈ, ਤਾਂ URL ਅਤੇ ਕੌਂਫਿਗਰੇਸ਼ਨ ਦੀ ਜਾਂਚ ਕਰੋ
[VS Code ਦੀ MCP ਕੌਂਫਿਗਰੇਸ਼ਨ ਗਾਈਡ](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
ਰੱਦ ਕੀਤੀ ਬੇਨਤੀ ਲਈ, APIM ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਅਤੇ ਅਧਿਕਾਰ ਨੀਤੀ ਦੀ ਜਾਂਚ ਕਰੋ;
ਕੁੰਜੀਆਂ ਨੂੰ ਕਦੇ ਵੀ ਸਰੋਤ-ਨਿਯੰਤਰਿਤ ਫ਼ਾਈਲਾਂ ਵਿੱਚ ਨਾ ਪੇਸਟ ਕਰੋ। ਜੇ ਖੋਜ ਅਸਫਲ ਹੋਵੇ, ਤਾਂ
ਇਹ ਮੰਨਣ ਦੀ ਬਜਾਏ ਕਿ HTTP ਐਂਡਪੌਇੰਟ ਮੌਜੂਦਾ ਹੈ, ਡਿਪਲੌਇ ਕੀਤੇ ਗੇਟਵੇ ਦੇ ਸਮਰਥਿਤ
ਪ੍ਰੋਟੋਕੋਲ ਸੰਸਕਰਣ ਦੀ ਜਾਂਚ ਕਰੋ।

## ਸਾਰ

ਗੇਟਵੇ ਚੁਣੇ ਹੋਏ API ਓਪਰੇਸ਼ਨਾਂ ਨੂੰ ਟੂਲਾਂ ਵਜੋਂ ਉਪਲਬਧ ਕਰਦਾ ਹੈ ਅਤੇ ਕੌਂਫਿਗਰ ਕੀਤੀਆਂ
ਨੀਤੀਆਂ ਲਾਗੂ ਕਰਦਾ ਹੈ। ਚੋਣ, ਅਧਿਕਾਰ ਅਤੇ ਰੇਟ ਲਿਮਿਟ ਵੱਖਰੇ ਫ਼ੈਸਲੇ ਹਨ।
ਇਸ ਕਸਰਤ ਲਈ ਬਣਾਏ ਸਰੋਤਾਂ ਦੀ ਲੋੜ ਨਾ ਰਹਿਣ 'ਤੇ,
ਆਪਣੀ ਸੰਸਥਾ ਦੀਆਂ ਸਫ਼ਾਈ ਅਤੇ ਧਾਰਨ ਨੀਤੀਆਂ ਮੁਤਾਬਕ ਉਨ੍ਹਾਂ ਨੂੰ ਹਟਾ ਦਿਓ।


## ਹਵਾਲੇ

ਹੋਰ ਜਾਣਕਾਰੀ ਲਈ ਇੱਥੇ ਵੇਖੋ:

- [Azure API Management ਅਤੇ MCP ਬਾਰੇ ਟਿਊਟੋਰਿਅਲ](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Python ਨਮੂਨਾ: Azure API Management ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਰਿਮੋਟ MCP ਸਰਵਰਾਂ ਨੂੰ ਸੁਰੱਖਿਅਤ ਕਰੋ (ਪ੍ਰਯੋਗਾਤਮਕ)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [MCP ਕਲਾਇੰਟ ਅਧਿਕਾਰ-ਪ੍ਰਮਾਣੀਕਰਨ ਲੈਬ](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [APIs ਇੰਪੋਰਟ ਅਤੇ ਪ੍ਰਬੰਧਿਤ ਕਰਨ ਲਈ VS Code ਵਾਸਤੇ Azure API Management ਐਕਸਟੈਂਸ਼ਨ ਵਰਤੋ](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Azure API Center ਵਿੱਚ ਰਿਮੋਟ MCP ਸਰਵਰ ਰਜਿਸਟਰ ਅਤੇ ਖੋਜੋ](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI Gateway](https://github.com/Azure-Samples/AI-Gateway) ਸ਼ਾਨਦਾਰ ਰਿਪੋਜ਼ਟਰੀ, ਜਿਸ ਵਿੱਚ Azure API Management ਨਾਲ AI ਦੀਆਂ ਕਈ ਸਮਰੱਥਾਵਾਂ ਦਿਖਾਈਆਂ ਗਈਆਂ ਹਨ
- [AI Gateway ਵਰਕਸ਼ਾਪਾਂ](https://azure-samples.github.io/AI-Gateway/)  ਇਸ ਵਿੱਚ Azure Portal ਦੀ ਵਰਤੋਂ ਵਾਲੀਆਂ ਵਰਕਸ਼ਾਪਾਂ ਹਨ, ਜੋ AI ਸਮਰੱਥਾਵਾਂ ਦਾ ਮੁਲਾਂਕਣ ਸ਼ੁਰੂ ਕਰਨ ਦਾ ਵਧੀਆ ਤਰੀਕਾ ਹੈ।

## ਅੱਗੇ ਕੀ?

- ਪਿਛਲਾ ਵਿਕਲਪਿਕ ਕੇਸ: [Azure DevOps ਅਤੇ YouTube](./UpdateADOItemsFromYT.md)
- ਅਗਲਾ ਵਿਕਲਪਿਕ ਕੇਸ: [ਸੋਸ਼ਲ ਪ੍ਰਕਾਸ਼ਨ](./publora-social-publishing.md)
- ਵਾਪਸ ਜਾਓ: [ਕੇਸ ਅਧਿਐਨਾਂ ਦੀ ਝਲਕ](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->