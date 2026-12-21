# ਮੋਡੀਊਲ 07 ਦੀ ਪ੍ਰਮਾਣਿਕਤਾ ਦੇ ਸਬੂਤ

**ਜਾਂਚਿਆ:** 2026-12-03. **ਦਾਇਰਾ:** ਅੰਗਰੇਜ਼ੀ ਸਰੋਤ ਅਤੇ ਨਵਾਂ ਸਥਾਨਕ Python
ਨਮੂਨੇ ਨੂੰ ਸਿਰਫ਼ `07-LessonsfromEarlyAdoption` ਦੇ ਅਧੀਨ। ਇਹ ਰਿਕਾਰਡ ਪ੍ਰਮਾਣਿਤ ਨਹੀਂ ਕਰਦਾ
ਹੋਰ ਮੋਡੀਊਲਾਂ, ਅਨੁਵਾਦਿਤ ਕਾਪੀਆਂ, ਬਾਹਰੀ ਸਰਵਰਾਂ ਜਾਂ ਉਤਪਾਦਨ ਡਿਪਲੌਇਮੈਂਟਾਂ ਨੂੰ।

## ਨਤੀਜਾ

ਬਦਲਿਆ ਹੋਇਆ Python ਸਰਵਰ ਅਤੇ ਕਲਾਇੰਟ ਅਧਿਕਾਰਤ
`mcp==2.3.0` ਪੈਕੇਜ ਦੇ ਖ਼ਿਲਾਫ਼ ਚੱਲਦੇ ਹਨ। **ਨੌਂ ਏਕੀਕਰਨ ਟੈਸਟ ਪਾਸ ਹੋਏ** ਨੂੰ ਮੁੜ ਸਥਾਪਤ ਕਰਨ ਤੋਂ ਬਾਅਦ
ਨਵੀਂ ਵਾਤਾਵਰਣ ਵਿੱਚ ਪਿੰਨ ਕੀਤੀਆਂ ਸਿੱਧੀਆਂ ਨਿਰਭਰਤਾਵਾਂ। ਇਹ ਅਸਲ
stdio ਸਬਪ੍ਰੋਸੈੱਸਾਂ ਅਤੇ ਕੱਚੀਆਂ ਆਧੁਨਿਕ ਬੇਨਤੀਆਂ ਦੀ ਜਾਂਚ ਕਰਦੇ ਹਨ, ਕਿਸੇ ਨਕਲੀ SDK ਦੀ ਨਹੀਂ।

ਕਾਰੋਬਾਰ ਨਾਲ ਜੁੜੇ ਤਿੰਨ ਦ੍ਰਿਸ਼ਟਾਂਤ ਉਦਾਹਰਨ ਵਜੋਂ ਹਨ। ਪਹਿਲਾਂ ਦਾਅਵਾ ਕੀਤੇ ਗਏ ਗਾਹਕ
ਨਤੀਜਿਆਂ ਅਤੇ ਪਾਲਣਾ ਬਾਰੇ ਭਰੋਸਿਆਂ ਨੂੰ
ਲੇਖਾਂ ਵਿੱਚ ਸਬੂਤ ਦਾ ਸਮਰਥਨ ਨਹੀਂ ਸੀ ਅਤੇ ਉਹ ਹਟਾ ਦਿੱਤੇ ਗਏ ਹਨ। ਅਸਲ ਗਾਹਕ ਨਤੀਜੇ ਅਜੇ ਵੀ **ਅਪ੍ਰਮਾਣਿਤ**.

## ਖੋਜਾਂ ਅਤੇ ਬਦਲਵਾਂ ਲਈ ਸਬੂਤ

ਹੇਠਾਂ ਦਿੱਤੇ ਮੂਲ-ਸਰੋਤ ਲਿੰਕ ਸਮੀਖਿਆ ਕੀਤੇ ਆਧਾਰ ਸੰਸਕਰਣ ਨਾਲ ਪਿੰਨ ਕੀਤੇ ਗਏ ਹਨ,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`ਕਿਸੇ ਬਦਲਦੀ ਸ਼ਾਖਾ ਨਾਲ ਨਹੀਂ।

| ਖੋਜ | ਮੂਲ ਸਬੂਤ | ਹੱਲ ਅਤੇ ਸਬੂਤ |
| --- | --- | --- |
| 07-01: ਬਿਨਾਂ ਸਰੋਤ ਵਾਲੇ ਅਪਣਾਉਣ ਵਾਲੇ ਅਤੇ ਅੰਕੀ ਨਤੀਜੇ | [ਸਹਾਇਤਾ ਨਤੀਜੇ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) ਦੇ ਦਾਅਵੇ ਵਿੱਚ ਲਾਗਤ 30% ਘਟਣ ਅਤੇ ਇਕਸਾਰਤਾ 45% ਸੁਧਰਨ ਦੀ ਗੱਲ ਹੈ; [ਵਿੱਤੀ ਨਤੀਜੇ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) ਵਿੱਚ ਡਿਪਲੌਇਮੈਂਟ 40% ਤੇਜ਼ ਹੋਣ ਦਾ ਦਾਅਵਾ ਹੈ। ਇਨ੍ਹਾਂ ਅੰਕੜਿਆਂ ਨਾਲ ਕੋਈ ਅਧਿਐਨ, ਗਾਹਕ-ਸੰਬੰਧੀ ਹਵਾਲਾ, ਡੇਟਾਸੈੱਟ ਜਾਂ ਮਾਪਣ ਦੀ ਵਿਧੀ ਨਹੀਂ ਦਿੱਤੀ ਗਈ। | **ਅਪ੍ਰਮਾਣਿਤ**, ਇਹ ਮਾਪੇ ਹੋਏ ਨਤੀਜੇ ਨਹੀਂ ਹਨ। [README.md](README.md) ਹੁਣ ਘੜੇ ਹੋਏ ਦ੍ਰਿਸ਼ਟਾਂਤਾਂ ਦੀ ਪਛਾਣ ਕਰਦਾ ਹੈ, ਉਨ੍ਹਾਂ ਦੇ ਖੇਤਰੀ ਸਬਕ ਬਰਕਰਾਰ ਰੱਖਦਾ ਹੈ ਅਤੇ ਦੱਸਦਾ ਹੈ ਕਿ ਨਤੀਜੇ ਕਿਵੇਂ ਮਾਪੇ ਜਾ ਸਕਦੇ ਹਨ। ਬਦਲਵੇਂ ਪ੍ਰਦਰਸ਼ਨ ਅੰਕੜਿਆਂ ਦਾ ਕੋਈ ਦਾਅਵਾ ਨਹੀਂ ਕੀਤਾ ਗਿਆ। |
| 07-02: Python ਟੁਕੜਾ ਚੱਲਣਯੋਗ ਅਧਿਕਾਰਤ-SDK ਉਦਾਹਰਨ ਨਹੀਂ ਹੈ | [ਮੂਲ ਇੰਪੋਰਟਾਂ ਅਤੇ ਹੈਂਡਲਰ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) ਵਰਤਦੇ ਹਨ `modelcontextprotocol.create_server`, `ServerConfig`, ਅਤੇ ਐਪਲੀਕੇਸ਼ਨ ਦੇ ਅਜਿਹੇ ਹੈਂਡਲਰ ਜਿਨ੍ਹਾਂ ਦੀ ਪਰਿਭਾਸ਼ਾ ਨਹੀਂ ਹੈ। ਸਾਫ਼ ਅਧਿਕਾਰਤ-SDK ਵਾਤਾਵਰਣ ਵਿੱਚ, `find_spec("modelcontextprotocol")` ਨੇ ਵਾਪਸ ਕੀਤਾ `None`; `mcp.server.mcpserver.MCPServer` ਸਫਲਤਾਪੂਰਵਕ ਇੰਪੋਰਟ ਹੋਇਆ। | ਇਸ ਦੀ ਥਾਂ [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) ਅਤੇ [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)ਦਿੱਤੇ ਗਏ ਹਨ, ਜੋ [ਅਧਿਕਾਰਤ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਉਦਾਹਰਨ](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)ਅਤੇ ਅਸਲ stdio ਟੈਸਟਾਂ 'ਤੇ ਆਧਾਰਿਤ ਹਨ। |
| 07-03: ਸਿਹਤ-ਸੰਭਾਲ ਟੁਕੜੇ ਅਤੇ ਪਾਲਣਾ ਭਰੋਸੇ ਲਈ ਚੱਲਣਯੋਗ ਆਧਾਰ ਨਹੀਂ | [ਮੂਲ C# ਟੁਕੜਾ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) ਵਰਤਦਾ ਹੈ `MCPHostClient`, `EncryptionLevel.Medical`, ਅਤੇ `HIPAACompliantAuthProvider` ਬਿਨਾਂ ਕਿਸੇ ਪੈਕੇਜ/ਪ੍ਰੋਜੈਕਟ ਲਾਗੂਕਰਨ ਦੇ, ਫਿਰ ਪੂਰੀ HIPAA ਪਾਲਣਾ ਦਾ ਦਾਅਵਾ ਕਰਦਾ ਹੈ। | ਇਸ ਦੀ ਥਾਂ MCP ਰਾਹੀਂ ਚਲਾਇਆ ਗਿਆ ਸਿੰਥੈਟਿਕ ਸਿਹਤ-ਸੰਭਾਲ ਸੰਦਰਭ ਟੂਲ ਦਿੱਤਾ ਗਿਆ ਹੈ। ਕਲੀਨੀਕੀ ਉਪਯੋਗਤਾ ਅਤੇ ਪਾਲਣਾ ਅਜੇ ਵੀ **ਅਪ੍ਰਮਾਣਿਤ**; ਕੋਈ ਕਲੀਨੀਕੀ ਜਾਂ ਕਾਨੂੰਨੀ ਮੁਲਾਂਕਣ ਨਹੀਂ ਕੀਤਾ ਗਿਆ। ਇਹ ਦਾਅਵਾ ਨਹੀਂ ਕੀਤਾ ਜਾਂਦਾ ਕਿ ਹਟਾਏ ਗਏ ਟੁਕੜੇ ਨੂੰ ਕੰਪਾਇਲ ਕੀਤਾ ਗਿਆ ਸੀ। |
| 07-04: ਵਿੱਤੀ ਟੁਕੜੇ ਵਿੱਚ ਚੱਲਣਯੋਗ ਲਾਗੂਕਰਨ ਨਹੀਂ | [ਮੂਲ Java ਟੁਕੜਾ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) ਦਾ ਹਵਾਲਾ ਦਿੰਦਾ ਹੈ `org.mcp`, `SOCCompliantAccessControl`, ਅਤੇ ਸਰੋਤ ਜਾਂ ਬਿਲਡ ਮੈਨੀਫੈਸਟ ਤੋਂ ਬਿਨਾਂ ਐਪਲੀਕੇਸ਼ਨ-ਵਿਸ਼ੇਸ਼ ਪ੍ਰਦਾਤਾਵਾਂ ਦਾ। | ਇਸ ਦੀ ਥਾਂ MCP ਉੱਤੇ ਸੀਮਿਤ ਦਸ਼ਮਲਵ ਅੰਕਗਣਿਤ ਦਿੱਤੀ ਗਈ ਹੈ। ਟੈਸਟ ਇੱਕ ਜਾਣੇ-ਪਛਾਣੇ ਨਤੀਜੇ, ਜ਼ੀਰੋ/ਅਤੇ ਪੂਰੀ ਸੰਭਾਵਨਾਵਾਂ ਤੇ ਮੁੜ-ਪ੍ਰਾਪਤੀ, ਵੱਧ ਤੋਂ ਵੱਧ ਐਕਸਪੋਜ਼ਰ, ਅੱਧੇ-ਸੈਂਟ ਦੀ ਗੋਲਾਈ ਅਤੇ ਅਵੈਧ ਇਨਪੁੱਟ ਦੀ ਜਾਂਚ ਕਰਦੇ ਹਨ। ਪੁਰਾਣੇ ਟੁਕੜੇ ਦਾ Java ਕੰਪਾਇਲੇਸ਼ਨ **ਅਪ੍ਰਮਾਣਿਤ**; ਕਿਉਂਕਿ ਇਸ ਮੋਡੀਊਲ ਵਿੱਚ ਕੋਈ ਪੂਰਾ Java ਪ੍ਰੋਜੈਕਟ ਨਹੀਂ ਸੀ। |
| 07-05: ਮੁੜ-ਬਣਾਈਆਂ Playwright ਅਤੇ Azure ਉਦਾਹਰਨਾਂ ਪ੍ਰਕਾਸ਼ਕ ਦੇ ਚੱਲਣਯੋਗ ਲਾਗੂਕਰਨ ਨਹੀਂ ਹਨ | [ਮੂਲ ਬ੍ਰਾਊਜ਼ਰ ਕੋਡ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) ਵਰਤਦਾ ਹੈ `createServer` ਤੋਂ `modelcontextprotocol`; [Azure ਭਾਗ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) ਪ੍ਰਬੰਧਿਤ ਹੋਸਟਿੰਗ ਅਤੇ ਇੱਕ `mcp.microsoft.com/v1` ਕਸਟਮ ਸਰੋਤ ਪੇਸ਼ ਕਰਦਾ ਹੈ, ਪਰ ਲਾਗੂਕਰਨ ਨਹੀਂ ਦਿੰਦਾ। | ਇਸ ਦੀ ਥਾਂ ਪ੍ਰਕਾਸ਼ਕ-ਸਰੋਤ ਲਿੰਕ ਅਤੇ ਪ੍ਰਯੋਗ ਦੀਆਂ ਠੋਸ ਹੱਦਾਂ ਦਿੱਤੀਆਂ ਗਈਆਂ ਹਨ। [Playwright ਸਰੋਤ](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) ਇਸ ਦੇ ਅਸਲ ਪੈਕੇਜ ਦੀ ਪਛਾਣ ਕਰਦਾ ਹੈ। [Azure ਸਰੋਤ](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) ਸੇਵਾ ਟੂਲਾਂ ਅਤੇ ਰਿਮੋਟ ਹੋਸਟਿੰਗ ਵਿੱਚ ਫ਼ਰਕ ਦੱਸਦਾ ਹੈ। ਦੋਹਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਬਾਹਰੀ ਲਾਗੂਕਰਨ ਨੂੰ ਚਲਾਇਆ ਨਹੀਂ ਗਿਆ। |
| 07-06: ਸੈਟਅੱਪ ਹਦਾਇਤਾਂ ਵਿੱਚ ਮੇਲ ਨਾ ਖਾਂਦੇ ਪੈਕੇਜ ਅਤੇ ਪੁਰਾਣੀਆਂ ਹੋਸਟ ਹਦਾਇਤਾਂ ਹਨ | [ਮੂਲ ਵਿਕਰੇਤਾ ਗਾਈਡ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) VS Code ਸੰਰਚਨਾ ਨੂੰ ਭੇਜਦੀ ਹੈ `settings.json`; ਲਾਈਨਾਂ 278, 319 ਅਤੇ 338 ਵਿੱਚ ਪੁਰਾਣੇ MarkItDown, Playwright ਅਤੇ Dev Box ਪੈਕੇਜ ਨਾਮ ਦਿੱਤੇ ਹਨ। | [ਸੋਧੀ ਗਾਈਡ](microsoft-mcp-servers.md) ਮੌਜੂਦਾ ਹੋਸਟ ਹਦਾਇਤਾਂ ਅਤੇ ਪਿੰਨ ਕੀਤੇ ਪ੍ਰਕਾਸ਼ਕ ਸਬੂਤਾਂ ਦੇ ਲਿੰਕ ਦਿੰਦੀ ਹੈ। ਦਸਤਾਵੇਜ਼ਾਂ ਵਿੱਚ ਸਹੀ ਪਛਾਣਾਂ Python `markitdown-mcp`, npm `@playwright/mcp`ਅਤੇ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਦਰਜ `@microsoft/devbox-mcp`ਹਨ। ਇੰਸਟਾਲੇਸ਼ਨ ਹਾਲੇ ਵੀ **ਅਪ੍ਰਮਾਣਿਤ**; ਬਿਨਾਂ ਪਿੰਨ ਕੀਤੀਆਂ ਇੱਕ-ਕਲਿੱਕ ਕਮਾਂਡਾਂ ਨੂੰ ਚੁੱਪਚਾਪ ਬਦਲਣ ਦੀ ਬਜਾਏ ਹਟਾ ਦਿੱਤਾ ਗਿਆ। |
| 07-07: ਪੁਰਾਣੀ Foundry ਕਮਾਂਡ ਮੌਜੂਦਾ ਸੇਵਾ ਬਾਰੇ ਹਦਾਇਤ ਨਹੀਂ | [ਮੂਲ Foundry ਸੈਟਅੱਪ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) ਪ੍ਰਯੋਗਾਤਮਕ Git-ਆਧਾਰਿਤ ਲਾਗੂਕਰਨ ਇੰਸਟਾਲ ਕਰਦਾ ਹੈ। | ਪ੍ਰਕਾਸ਼ਕ ਦਾ [ਨੋਟਿਸ](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਉਸ ਜਾਣਕਾਰੀ ਨੂੰ ਪੁਰਾਣੀ ਦੱਸਦਾ ਹੈ ਅਤੇ ਪਾਠਕਾਂ ਨੂੰ ਰਿਮੋਟ ਪ੍ਰੀਵਿਊ ਵੱਲ ਭੇਜਦਾ ਹੈ। ਗਾਈਡ ਹੁਣ ਇਹ ਫ਼ਰਕ ਬਰਕਰਾਰ ਰੱਖਦੀ ਹੈ। ਪ੍ਰੀਵਿਊ ਦੀ ਉਪਲਬਧਤਾ ਅਤੇ ਪ੍ਰੋਟੋਕੋਲ ਸਹਾਇਤਾ ਹਾਲੇ ਵੀ **ਅਪ੍ਰਮਾਣਿਤ**. |
| 07-08: ਬਾਹਰੀ ਸਰਵਰਾਂ ਦੇ ਵਰਣਨ ਅਨੁਕੂਲਤਾ ਅਤੇ ਨਤੀਜਿਆਂ ਨੂੰ ਵਧਾ-ਚੜ੍ਹਾ ਕੇ ਦੱਸਦੇ ਹਨ | [ਮੂਲ ਜਾਣ-ਪਛਾਣ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) ਮਾਪਾਂ ਤੋਂ ਬਿਨਾਂ ਅਸਲ-ਦੁਨੀਆ ਦੇ ਪ੍ਰਭਾਵ ਦਾ ਦਾਅਵਾ ਕਰਦੀ ਹੈ; [ਬ੍ਰਾਊਜ਼ਰ ਦਾ ਕਿੱਸਾ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) ਦਾਅਵਾ ਕਰਦਾ ਹੈ ਕਿ ਬਣਾਇਆ ਗਿਆ ਟੈਸਟ ਪਹਿਲੀ ਵਾਰ ਚਲਾਉਣ 'ਤੇ ਪਾਸ ਹੋ ਗਿਆ, ਪਰ ਕੋਈ ਚੱਲਣਯੋਗ ਕਲਾਕ੍ਰਿਤੀ ਨਹੀਂ ਦਿੱਤੀ। | ਹਰ ਬਾਹਰੀ ਏਕੀਕਰਨ ਲਈ ਹੁਣ ਸਪਸ਼ਟ **ਅਪ੍ਰਮਾਣਿਤ** ਪ੍ਰੋਟੋਕੋਲ/ਚਲਾਉਣ ਦੀ ਹੱਦ ਦਿੱਤੀ ਗਈ ਹੈ। ਸਰੋਤਾਂ ਦੇ ਵਰਣਨ ਖੋਜ-ਨਤੀਜੇ, ਸੁਰੱਖਿਆ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਜਾਂ ਮਾਪੇ ਹੋਏ ਉਤਪਾਦਕਤਾ ਸਬੂਤ ਨਹੀਂ ਹਨ। ਗੈਰ-ਉਪਲਬਧ SQL ਬਲੌਗ ਦਾ ਹਵਾਲਾ ਅਤੇ ਬਿਨਾਂ ਸਮਰਥਨ ਵਾਲੇ ਕਿੱਸੇ ਹਟਾ ਦਿੱਤੇ ਗਏ। |

ਇਹ ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਅਤੇ ਨਮੂਨਿਆਂ ਦੀ ਦੁਹਰਾਉਣਯੋਗਤਾ ਨਾਲ ਜੁੜੀਆਂ ਖੋਜਾਂ ਹਨ। ਇਹ ਰਿਕਾਰਡ
ਨਿੱਜੀ ਕਮਜ਼ੋਰੀ-ਸਬੰਧੀ ਜਾਣਕਾਰੀ ਪ੍ਰਕਾਸ਼ਿਤ ਨਹੀਂ ਕਰਦਾ ਅਤੇ ਨਾ ਹੀ ਪੂਰੇ
ਸੁਰੱਖਿਆ ਮੁਲਾਂਕਣ ਦਾ ਦਾਅਵਾ ਕਰਦਾ ਹੈ।

## ਸਰੋਤ ਅਤੇ ਸੰਸਕਰਣ ਜਾਂਚਾਂ

ਇਸ ਸਮੀਖਿਆ ਦੌਰਾਨ [ਨਵੀਨਤਮ ਵਿਸ਼ੇਸ਼ਤਾ URL](https://modelcontextprotocol.io/specification/latest)
ਨੇ ਰੀਡਾਇਰੈਕਟ ਕੀਤਾ `2026-07-28.md` ਵੱਲ।
[ਸੰਸਕਰਣਬੱਧ ਤਬਦੀਲੀ-ਸੂਚੀ](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
ਟੈਸਟਾਂ ਵਿੱਚ ਵਰਤੀਆਂ ਗਈਆਂ ਸਟੇਟਲੈੱਸ ਬੇਨਤੀਆਂ, ਖੋਜ, ਨਤੀਜੇ ਦਾ ਮੈਟਾਡੇਟਾ, ਕੈਸ਼ ਖੇਤਰ ਅਤੇ
ਗਲਤੀ-ਕੋਡ ਤਬਦੀਲੀਆਂ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦੀ ਹੈ।

ਅਧਿਕਾਰਤ Python SDK ਟੈਗ `v2.3.0` GitHub ਦੀ Git ਰੈਫ਼ਰੈਂਸ API ਰਾਹੀਂ
ਕਮਿਟ ਤੱਕ ਪਹੁੰਚਿਆ `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
ਇੰਸਟਾਲ ਕੀਤੇ ਪੈਕੇਜ ਨੇ ਸੰਸਕਰਣ ਦੱਸਿਆ `2.3.0`. ਰਜਿਸਟ੍ਰੇਸ਼ਨ, ਪ੍ਰੌਂਪਟ,
ਖੋਜ ਅਤੇ ਅਪਣਾਉਣ ਵਾਲੇ ਸਰੋਤ ਲਿੰਕ [ਨਮੂਨਾ README](samples/python/README.md).
ਵਿੱਚ ਹਨ। ਡੋਮੇਨ ਫਿਕਸਚਰ ਅਤੇ ਫ਼ਾਰਮੂਲਾ ਮੂਲ ਸਿੱਖਿਆਤਮਕ ਕੋਡ ਹਨ।

ਬਾਹਰੀ ਸਮਰੱਥਾ ਦੇ ਵਰਣਨਾਂ ਦੀ ਜਾਂਚ ਇਨ੍ਹਾਂ ਪ੍ਰਕਾਸ਼ਕ ਸਰੋਤਾਂ ਨਾਲ ਕੀਤੀ ਗਈ:

| ਪ੍ਰਕਾਸ਼ਕ ਰਿਪੋਜ਼ਟਰੀ | ਸਮੀਖਿਆ ਕੀਤਾ ਸੰਸ਼ੋਧਨ | ਸਰੋਤ |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [ਡਾਇਰੈਕਟਰੀ](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) ਅਤੇ [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [ਹਟਾਉਣ ਦਾ ਨੋਟਿਸ](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box, SQL ਅਤੇ Microsoft 365 Agents Toolkit ਦੇ ਵਰਣਨ
Microsoft ਡਾਇਰੈਕਟਰੀ ਦੇ ਹਵਾਲੇ ਨਾਲ ਹਨ, ਉਨ੍ਹਾਂ ਦੇ ਲਾਗੂਕਰਨਾਂ ਦੀ ਜਾਂਚ ਦੇ ਆਧਾਰ 'ਤੇ ਨਹੀਂ।
ਇਹ ਦਾਅਵਾ ਨਹੀਂ ਕੀਤਾ ਜਾਂਦਾ ਕਿ ਦਸ ਬਾਹਰੀ ਏਕੀਕਰਨਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ ਚਲਾਇਆ ਗਿਆ ਹੈ।

## ਸਥਾਨਕ ਜਾਂਚਾਂ ਨੂੰ ਮੁੜ ਚਲਾਓ

PowerShell ਵਿੱਚ ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

ਦਰਜ ਕੀਤੀ ਚਲਾਉਣ ਦੌਰਾਨ ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਨੂੰ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਕਮਿਟ ਕਰਨ ਦੀ ਬਜਾਏ
ਸੈਸ਼ਨ ਦੀ ਕਲਾਕ੍ਰਿਤੀ ਸਟੋਰੇਜ ਵਿੱਚ ਰੱਖਿਆ ਗਿਆ ਸੀ। ਕਮਾਂਡਾਂ ਨੇ ਉਸ
ਵਾਤਾਵਰਣ ਦੇ ਪੂਰੇ Python ਐਗਜ਼ਿਕਿਊਟੇਬਲ ਦੀ ਵਰਤੋਂ ਕੀਤੀ; ਉੱਪਰ ਦਿੱਤਾ ਸਾਪੇਖ-ਮਾਰਗ ਰੂਪ
ਯੋਗਦਾਨਕਰਤਾ ਦੇ ਸਮਾਨ ਕਾਰਜ-ਪ੍ਰਵਾਹ ਦੇ ਬਰਾਬਰ ਹੈ।

| ਜਾਂਚ | ਦੇਖਿਆ ਗਿਆ ਨਤੀਜਾ |
| --- | --- |
| ਰਨਟਾਈਮ | Windows x64, CPython `3.13.17` |
| ਨਿਰਭਰਤਾਵਾਂ ਦੀ ਨਵੀਂ ਮੁੜ-ਸਥਾਪਨਾ | ਐਗਜ਼ਿਟ 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | ਐਗਜ਼ਿਟ 0; `No broken requirements found.` |
| Python ਕੰਪਾਇਲੇਸ਼ਨ | ਐਗਜ਼ਿਟ 0 |
| Pytest | ਐਗਜ਼ਿਟ 0; `9 passed` |
| ਦਸਤਾਵੇਜ਼ਿਤ ਕਲਾਇੰਟ | ਐਗਜ਼ਿਟ 0; ਹੇਠਾਂ ਦੇਖੇ ਗਏ ਖੇਤਰ |
| Markdown ਲਿੰਟ | ਐਗਜ਼ਿਟ 0; CLI `0.24.2`, ਇੰਜਣ `0.42.2` |

ਦੇਖੇ ਗਏ ਕਲਾਇੰਟ ਖੇਤਰ (ਅੰਸ਼, ਪੂਰਾ ਆਉਟਪੁੱਟ ਨਹੀਂ):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

ਇਹ [ਏਕੀਕਰਨ ਟੈਸਟ](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) ਸਥਾਪਿਤ ਕਰਦੇ ਹਨ:

- ਕੈਸ਼ ਬੰਦ ਕਰਕੇ ਸਰਵਰ ਤੋਂ ਅਸਲ ਖੋਜ, ਜਿਸ ਤੋਂ ਬਾਅਦ ਕਿਸਮ-ਨਿਰਧਾਰਤ
  ਸਮਰੱਥਾ ਜਾਂਚਾਂ, ਟੂਲਾਂ, ਸਰੋਤਾਂ ਅਤੇ ਪ੍ਰੌਂਪਟਾਂ ਦੀ ਜਾਂਚ ਕੀਤੀ ਗਈ।
- ਦੋਵੇਂ ਸਹਾਇਤਾ ਵਿਸ਼ੇ ਅਤੇ ਮਨੁੱਖੀ ਸਮੀਖਿਆ ਦੇ ਨਿਸ਼ਾਨ, ਨਿਸ਼ਚਿਤ ਸਿਹਤ-ਸੰਭਾਲ ਫਿਕਸਚਰ,
  ਅਤੇ `"12.00"` ਉਮੀਦਿਤ-ਨੁਕਸਾਨ ਨਤੀਜਾ।
- ਪੰਜ ਵਿੱਤੀ ਸੀਮਾ-ਮਾਮਲੇ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਜ਼ੀਰੋ/ਅਤੇ ਪੂਰੇ ਨੁਕਸਾਨ ਦੀਆਂ ਹੱਦਾਂ, ਵੱਧ ਤੋਂ ਵੱਧ
  ਐਕਸਪੋਜ਼ਰ ਅਤੇ ਅੱਧੇ ਸੈਂਟ 'ਤੇ ਅੱਧਾ-ਉੱਪਰ ਗੋਲਾਈ ਦਾ ਵਿਹਾਰ ਸ਼ਾਮਲ ਹੈ।
- ਅਣਜਾਣ ਲਈ ਸਪਸ਼ਟ ਗਲਤੀਆਂ/ਗੁੰਮ ਫਿਕਸਚਰ ਆਰਗੂਮੈਂਟਾਂ ਅਤੇ ਚੌਦਾਂ ਅਵੈਧ
  ਵਿੱਤੀ ਮੁੱਲਾਂ ਲਈ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਗੈਰ-ਸੀਮਿਤ, ਰਿਣਾਤਮਕ, ਹੱਦ ਤੋਂ ਬਾਹਰ,
  ਵਾਧੂ ਦਸ਼ਮਲਵ-ਸ਼ੁੱਧਤਾ, ਗਲਤ ਕਿਸਮ, ਵਿਗਿਆਨਕ-ਸੰਕੇਤ ਅਤੇ ਅੰਤਲੀ ਨਵੀਂ ਲਾਈਨ ਵਾਲੇ ਇਨਪੁੱਟ ਸ਼ਾਮਲ ਹਨ।
- ਗੁੰਮ ਸਰੋਤ ਲਈ JSON-RPC `-32602`.
- ਵੱਖਰੀ ਪ੍ਰਕਿਰਿਆ ਵਜੋਂ ਪੂਰਾ ਦਸਤਾਵੇਜ਼ਿਤ ਕਲਾਇੰਟ।
- ਸ਼ੁਰੂਆਤ ਕੀਤੇ ਬਿਨਾਂ ਕੱਚੀ stdio ਖੋਜ ਅਤੇ ਸੂਚੀਆਂ **ਲਾਜ਼ਮੀ**, ਲੋੜੀਂਦੇ ਨਤੀਜੇ
  ਅਤੇ ਕੈਸ਼ ਖੇਤਰ, ਸਰਵਰ ਪਛਾਣ ਮੈਟਾਡੇਟਾ ਅਤੇ ਅਸਮਰਥਿਤ ਸੰਸਕਰਣ `-32022`.

ਕੱਚੀਆਂ ਬੇਨਤੀਆਂ ਉੱਚ-ਪੱਧਰੀ ਕਲਾਇੰਟ ਦੀ ਸੀਰੀਅਲਾਈਜ਼ੇਸ਼ਨ ਤੋਂ ਸੁਤੰਤਰ ਹਨ।
ਇਹ ਪ੍ਰੋਟੋਕੋਲ ਅਨੁਕੂਲਤਾ ਦੀ ਵਿਸਤ੍ਰਿਤ ਜਾਂਚ ਨਹੀਂ ਹੈ।

## ਸੁਤੰਤਰ Inspector CLI ਜਾਂਚ

2026-12-03 ਨੂੰ ਅਧਿਕਾਰਤ Inspector CLI ਨੇ ਸੰਸਕਰਣ `2.17.0` ਦੀ ਰਿਪੋਰਟ ਦਿੱਤੀ ਅਤੇ
ਨਵੇਂ ਸਰਵਰ ਦੇ ਟੂਲਾਂ ਨੂੰ **ਆਧੁਨਿਕ** ਮੋਡ ਵਿੱਚ ਸਫਲਤਾਪੂਰਵਕ ਸੂਚੀਬੱਧ ਕੀਤਾ ਅਤੇ ਚਲਾਇਆ।
ਸਿਰਫ਼-ਪੜ੍ਹਨ ਵਾਲੇ ਸਰੋਤ ਚੈੱਕਆਉਟ ਦੀ ਜਾਂਚ ਕੀਤੀ ਗਈ
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js ਨੇ ਰਿਪੋਰਟ ਕੀਤਾ `v26.14.0`. ਇਹ ਉਸ **ਸਰੋਤ ਤੋਂ ਬਣਾਏ CLI**,
ਦਾ ਸਬੂਤ ਹੈ, ਪ੍ਰਕਾਸ਼ਿਤ npm ਪੈਕੇਜ, ਬ੍ਰਾਊਜ਼ਰ UI ਜਾਂ Inspector ਟ੍ਰੀ ਦੇ ਆਡਿਟ ਦਾ ਨਹੀਂ।

ਦੋਵੇਂ ਕਮਾਂਡਾਂ ਦਾ ਐਗਜ਼ਿਟ ਕੋਡ ਜ਼ੀਰੋ ਸੀ। `tools/list` ਨੇ ਤਿੰਨ ਟੂਲ ਵਾਪਸ ਕੀਤੇ:
`lookup_support_article`, `get_training_case`, ਅਤੇ `estimate_demo_expected_loss`.
ਨੂੰ ਚਲਾਉਣ ਨਾਲ `estimate_demo_expected_loss` ਵਾਪਸ ਮਿਲਿਆ `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, ਅਤੇ `formula_version="demo-el-v1"`.

ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਕਮਾਂਡਾਂ ਉੱਪਰ ਦਿੱਤੇ ਉਸੇ Python ਵਾਤਾਵਰਣ ਦੀ ਵਰਤੋਂ ਕਰਦੀਆਂ ਹਨ। ਸੈੱਟ ਕਰੋ `$node` ਨੂੰ
Node ਐਗਜ਼ਿਕਿਊਟੇਬਲ ਲਈ, `$inspector` ਨੂੰ ਸਰੋਤ ਬਿਲਡ ਦੇ
`clients\cli\build\index.js`ਲਈ, ਅਤੇ `$artifacts` ਨੂੰ ਮੌਜੂਦਾ ਨਿੱਜੀ ਅਸਥਾਈ
ਡਾਇਰੈਕਟਰੀ ਲਈ, ਜਿਸ ਵਿੱਚ `inspector-client.json` ਹੋਵੇ `{}`. ਸੰਰਚਨਾ ਅਤੇ ਸਥਿਤੀ
ਉਸ ਅਸਥਾਈ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਹੀ ਰਹਿੰਦੇ ਹਨ, ਕਿਸੇ ਹੋਰ ਵਰਤੋਂਕਾਰ ਦੀ Inspector ਸੰਰਚਨਾ ਵਿੱਚ ਨਹੀਂ।

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` ਦਸ਼ਮਲਵ ਇਨਪੁੱਟਾਂ ਨੂੰ ਸਤਰਾਂ ਵਜੋਂ ਬਰਕਰਾਰ ਰੱਖਦਾ ਹੈ, ਨਾ ਕਿ
ਕੁੰਜੀ/ਮੁੱਲ ਦੇ ਜ਼ਬਰਦਸਤੀ ਰੂਪਾਂਤਰਨ 'ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ। ਹਰ ਕਮਾਂਡ ਆਪਣੀ stdio ਸਰਵਰ ਪ੍ਰਕਿਰਿਆ ਸ਼ੁਰੂ ਕਰਦੀ ਹੈ।
ਦਰਜ ਕੀਤੀ ਚਲਾਉਣ ਦੌਰਾਨ ਪੂਰੀ ਨਤੀਜਾ JSON ਫ਼ਾਈਲਾਂ ਅਤੇ ਉਨ੍ਹਾਂ ਨਾਲ ਸੰਬੰਧਿਤ
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, ਅਤੇ
`module07-inspector-loss.stderr.log` ਸੈਸ਼ਨ ਕਲਾਕ੍ਰਿਤੀ ਸਟੋਰੇਜ ਵਿੱਚ ਸੰਭਾਲੇ ਗਏ। ਪਾਰਸ ਕੀਤੇ
ਨਤੀਜਿਆਂ ਦੀ ਜਾਂਚ ਕੀਤੀ ਗਈ ਕਿ ਉਨ੍ਹਾਂ ਵਿੱਚ ਠੀਕ ਤਿੰਨ ਟੂਲ ਸਨ ਅਤੇ ਸਿੰਥੈਟਿਕ
ਉਮੀਦਿਤ-ਨੁਕਸਾਨ ਨਤੀਜਾ ਸਫਲ ਸੀ: `"12.00"`.

ਇਹ ਸਿਰਫ਼ ਸਥਾਨਕ ਸਰਵਰ ਲਈ ਵੱਖਰੇ ਕਲਾਇੰਟ ਦਾ ਸਬੂਤ ਜੋੜਦਾ ਹੈ। ਇਹ
ਬਾਹਰੀ ਏਕੀਕਰਨਾਂ, HTTP, UI ਕਾਰਜ-ਪ੍ਰਵਾਹਾਂ ਜਾਂ ਪੂਰੀ ਪ੍ਰੋਟੋਕੋਲ ਅਨੁਕੂਲਤਾ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕਰਦਾ।

## ਹੱਦਾਂ ਅਤੇ ਲਗਾਤਾਰ ਪ੍ਰਮਾਣਿਕਤਾ

**ਅਪ੍ਰਮਾਣਿਤ:** HTTP ਟ੍ਰਾਂਸਪੋਰਟ ਅਤੇ ਹੈਡਰ, ਰਿਮੋਟ OAuth/ਅਧਿਕਾਰਕਰਨ, ਕਲਾਉਡ
ਡਿਪਲੌਇਮੈਂਟ, ਬ੍ਰਾਊਜ਼ਰ ਕਾਰਜ-ਪ੍ਰਵਾਹ, EHR/ਡੇਟਾਬੇਸ ਏਕੀਕਰਨ, ਪ੍ਰਦਾਤਾ ਕਾਲਾਂ,
ਕਲੀਨੀਕੀ ਪ੍ਰਭਾਵਸ਼ੀਲਤਾ, ਜੋਖਮ-ਮਾਡਲ ਦੀ ਵੈਧਤਾ, ਪਾਲਣਾ, ਬਾਹਰੀ-ਸਰਵਰ
ਸੰਸ਼ੋਧਨ, Windows ਤੋਂ ਇਲਾਵਾ ਹੋਰ ਥਾਵਾਂ 'ਤੇ ਚਲਾਉਣਾ ਅਤੇ CPython ਤੋਂ ਇਲਾਵਾ ਹੋਰ ਰਨਟਾਈਮ ਸੰਸਕਰਣ
`3.13.17`। ਸਥਾਨਕ ਫਿਕਸਚਰ ਟੈਸਟਾਂ ਲਈ ਇਨ੍ਹਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਦੀ ਲੋੜ ਨਹੀਂ ਸੀ ਅਤੇ ਨਾ ਹੀ ਇਨ੍ਹਾਂ ਦੀ ਜਾਂਚ ਕੀਤੀ ਗਈ।

ਨਿਰਭਰਤਾਵਾਂ ਦੇ ਸਿੱਧੇ ਸੰਸਕਰਣ ਪਿੰਨ ਹਨ, ਪੂਰੀ ਟ੍ਰਾਂਜ਼ਿਟਿਵ ਲੌਕਫ਼ਾਈਲ ਨਹੀਂ।
ਭਵਿੱਖ ਵਿੱਚ ਪੈਕੇਜਾਂ ਦੀ ਉਪਲਬਧਤਾ ਅਤੇ ਸਾਫ਼ ਵਾਤਾਵਰਣ ਵਿੱਚ ਭਵਿੱਖੀ ਮੁੜ-ਸਥਾਪਨ ਲਈ ਨਵੇਂ ਸਬੂਤ ਚਾਹੀਦੇ ਹਨ।
ਇਨ੍ਹਾਂ ਜਾਂਚਾਂ ਦਾ ਪਾਸ ਹੋਣਾ ਭਵਿੱਖ ਵਿੱਚ ਨਵੀਂ ਜਾਣਕਾਰੀ ਜਾਂ ਸੁਰੱਖਿਆ ਸਥਾਪਿਤ ਨਹੀਂ ਕਰਦਾ।

ਪ੍ਰਮਾਣਿਕਤਾ ਦਾ ਇਕਰਾਰਨਾਮਾ ਇਨ੍ਹਾਂ ਨਾਲ ਬਣਦਾ ਹੈ: `requirements-test.txt`, pytest
ਉੱਪਰ ਦਿੱਤੀ ਕਮਾਂਡ ਅਤੇ ਦਸਤਾਵੇਜ਼ਿਤ ਕਲਾਇੰਟ ਕਮਾਂਡ। ਇਹ ਤਾਲਮੇਲ ਕਰਨ ਵਾਲੇ ਰੂਟ-CI ਮਾਲਕ ਨੂੰ ਦਿੱਤਾ ਗਿਆ ਸੀ; ਸਿਰਫ਼ ਇਸ ਮੋਡੀਊਲ ਦੀ ਤਬਦੀਲੀ ਰੂਟ ਵਰਕਫ਼ਲੋਜ਼ ਨੂੰ ਸੋਧਦੀ ਨਹੀਂ
ਅਤੇ ਨਾ ਹੀ ਦਾਅਵਾ ਕਰਦੀ ਹੈ ਕਿ ਉਹ ਵਰਕਫ਼ਲੋ ਚਲਾਏ ਗਏ ਹਨ।
ਅੰਗਰੇਜ਼ੀ ਤਬਦੀਲੀਆਂ ਜਿਨ੍ਹਾਂ ਲਈ ਆਮ ਸਵੈਚਾਲਿਤ ਮੁੜ-ਅਨੁਵਾਦ ਲੋੜੀਂਦਾ ਹੈ:

ਹੇਠਾਂ ਦਿੱਤੇ ਅੰਗਰੇਜ਼ੀ ਬਦਲਾਅ, ਜਿਨ੍ਹਾਂ ਲਈ ਆਮ ਸਵੈਚਾਲਿਤ ਮੁੜ-ਅਨੁਵਾਦ ਲੋੜੀਂਦਾ ਹੈ:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, ਅਤੇ
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
ਦੇ ਅਧੀਨ ਕੋਈ ਫ਼ਾਈਲ `translations/` ਜਾਂ `translated_images/` ਬਦਲੀ ਨਹੀਂ ਗਈ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->