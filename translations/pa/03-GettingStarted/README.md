# ਸ਼ੁਰੂਆਤ ਕਰਨਾ

ਇਹ ਪਾਠ ਇਸ ਲਈ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![ਆਪਣਾ ਪਹਿਲਾ MCP ਸਰਵਰ ਬਣਾਓ](../../../translated_images/pa/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(ਇਸ ਪਾਠ ਦਾ ਵੀਡੀਓ ਦੇਖਣ ਲਈ ਉੱਪਰ ਦਿੱਤੀ ਤਸਵੀਰ 'ਤੇ ਕਲਿੱਕ ਕਰੋ)_

## ਤੁਹਾਡੀ ਸਿੱਖਣ ਦੀ ਯੋਜਨਾ

ਪਹਿਲਾਂ ਪੂਰਾ ਕਰੋ [ਮੂਲ ਧਾਰਨਾਵਾਂ](../01-CoreConcepts/README.md)। ਫਿਰ ਇਹਨਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ
ਪਾਠਾਂ ਨੂੰ ਕ੍ਰਮਵਾਰ ਪੂਰਾ ਕਰੋ। ਇੱਕ **ਸਰਵਰ** ਟੂਲ ਜਾਂ ਡਾਟਾ ਉਪਲਬਧ ਕਰਵਾਉਂਦਾ ਹੈ; ਇੱਕ **ਕਲਾਇੰਟ** ਇਸ ਨਾਲ ਜੁੜਦਾ ਹੈ
। ਇੱਕ ਵੱਡਾ ਭਾਸ਼ਾਈ ਮਾਡਲ (LLM) ਪਹਿਲੇ ਦੋ ਪਾਠਾਂ ਲਈ ਵਿਕਲਪਿਕ ਹੈ।
Stdio ਦਾ ਅਰਥ ਹੈ ਮਿਆਰੀ ਇਨਪੁੱਟ ਅਤੇ ਆਉਟਪੁੱਟ: ਉਹ ਸਟ੍ਰੀਮਾਂ ਜਿਨ੍ਹਾਂ ਦੀ ਵਰਤੋਂ ਹੋਸਟ ਅਦਲਾ-ਬਦਲੀ ਲਈ ਕਰਦਾ ਹੈ
ਸਥਾਨਕ ਸਰਵਰ ਪ੍ਰਕਿਰਿਆ ਨਾਲ ਸੁਨੇਹਿਆਂ ਦੀ।

1. [ਆਪਣਾ ਪਹਿਲਾ ਸਰਵਰ ਬਣਾਓ](01-first-server/README.md).
2. [ਇੱਕ ਕਲਾਇੰਟ ਬਣਾਓ](02-client/README.md).
3. [ਆਪਣੇ ਕਲਾਇੰਟ ਵਿੱਚ ਇੱਕ LLM ਸ਼ਾਮਲ ਕਰੋ](03-llm-client/README.md).
4. [Visual Studio Code ਵਿੱਚ ਸਰਵਰ ਦੀ ਵਰਤੋਂ ਕਰੋ](04-vscode/README.md).
5. [ਸਥਾਨਕ stdio ਟ੍ਰਾਂਸਪੋਰਟ ਦੀ ਵਰਤੋਂ ਕਰੋ](05-stdio-server/README.md).
6. [Streamable HTTP ਦੀ ਵਰਤੋਂ ਕਰੋ](06-http-streaming/README.md).
7. [ਸਰਵਰ ਦੀ ਜਾਂਚ ਅਤੇ ਡੀਬੱਗ ਕਰੋ](13-mcp-inspector/README.md).

ਅੱਗੇ, ਅਧਿਐਨ ਕਰੋ [MCP ਸੁਰੱਖਿਆ](../02-Security/README.md), ਫਿਰ
[ਸਧਾਰਨ ਪ੍ਰਮਾਣੀਕਰਨ](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md), ਅਤੇ
[Microsoft Entra ਸੁਰੱਖਿਆ](../05-AdvancedTopics/mcp-security-entra/README.md).
ਇੱਥੇ ਵਾਪਸ ਆਓ [ਟੈਸਟਿੰਗ](08-testing/README.md) ਅਤੇ
[ਤੈਨਾਤੀ](09-deployment/README.md), ਫਿਰ ਅੱਗੇ ਵਧੋ
[ਵਿਹਾਰਕ ਲਾਗੂਕਰਨ](../04-PracticalImplementation/README.md).

### ਵਿਕਲਪਿਕ ਰਾਹ

ਖੋਜੋ [Microsoft Foundry Toolkit](07-aitk/README.md) ਜਾਂ
[ਹੋਰ MCP ਹੋਸਟ](12-mcp-hosts/README.md) ਜਦੋਂ ਤੁਸੀਂ ਸਥਾਨਕ ਸਰਵਰ ਚਲਾ ਸਕੋ।
ਮੂਲ ਸਿੱਖਣ ਦੀ ਯਾਤਰਾ ਤੋਂ ਬਾਅਦ, ਅਜ਼ਮਾਓ [ਸਰਵਰ ਦੀ ਉੱਨਤ ਵਰਤੋਂ](10-advanced/README.md),
[ਸਟੇਟਲੈੱਸ ਬੇਨਤੀਆਂ ਅਤੇ ਸਪਸ਼ਟ ਹੈਂਡਲ](17-stateless-core/README.md),
[ਕਈ ਦੌਰਾਂ ਵਾਲਾ ਯੂਜ਼ਰ ਇਨਪੁੱਟ](18-multi-round-trip/README.md) (ਇਸ ਸਮੇਤ
URL ਮੋਡ: ਪ੍ਰਮਾਣ-ਪੱਤਰ ਪ੍ਰਗਟ ਕੀਤੇ ਬਿਨਾਂ ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਪੁੱਛੋ),
[ਸਬਸਕ੍ਰਿਪਸ਼ਨਾਂ ਅਤੇ ਤਬਦੀਲੀ ਦੇ ਇਵੈਂਟ](19-subscriptions/README.md),
[ਨਵੰਬਰ ਵਾਲੇ ਪੀਅਰ ਨੂੰ ਮਾਈਗ੍ਰੇਟ ਕਰੋ ਅਤੇ ਸਾਬਤ ਕਰੋ ਕਿ ਕਿਹੜਾ ਪ੍ਰੋਟੋਕੋਲ ਚੱਲਿਆ](20-migrate-legacy-peer/README.md), ਜਾਂ
[MCP Apps](15-mcp-apps/README.md)। ਇਹ ਸ਼ੁਰੂਆਤੀ ਪਾਠਕ੍ਰਮ ਤੋਂ ਅੱਗੇ ਦੇ ਵਿਸ਼ੇ ਹਨ।

ਇਕੱਲੇ Sampling ਡੈਮੋ ਹਟਾ ਦਿੱਤੇ ਗਏ ਹਨ। ਵੇਖੋ
[ਪਾਠ 3.14 ਕਿੱਥੇ ਗਿਆ](14-sampling/README.md): 3.18 ਵਿੱਚ ਕਿਸੇ ਯੂਜ਼ਰ ਨੂੰ ਪੁੱਛੋ, ਜਾਂ ਕਾਲ ਕਰੋ
5.6 ਵਿੱਚ ਸਿੱਧਾ ਇੱਕ ਮਾਡਲ।

**ਵਿਕਲਪਿਕ – ਕਲਾਊਡ ਲੋੜੀਂਦਾ ਹੈ:** [Foundry Toolbox ਕੀ ਹੈ?](16-foundry-toolbox/README.md)
Microsoft Foundry toolbox ਵਿੱਚਲੇ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਦਿੰਦਾ ਹੈ। ਇਸ ਲਈ Azure ਦੇ (ਭੁਗਤਾਨਯੋਗ ਸਰੋਤ)
ਚਾਹੀਦੇ ਹਨ ਅਤੇ ਇਹ ਮੁਫ਼ਤ ਸ਼ੁਰੂਆਤੀ ਪਾਠਕ੍ਰਮ ਦਾ ਹਿੱਸਾ ਨਹੀਂ ਹੈ।

Model Context Protocol (MCP) ਇੱਕ ਖੁੱਲ੍ਹਾ ਪ੍ਰੋਟੋਕੋਲ ਹੈ ਜੋ ਮਿਆਰੀ ਬਣਾਉਂਦਾ ਹੈ ਕਿ ਐਪਲੀਕੇਸ਼ਨਾਂ LLMs ਨੂੰ ਸੰਦਰਭ ਕਿਵੇਂ ਦਿੰਦੀਆਂ ਹਨ। MCP ਨੂੰ AI ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ USB-C ਪੋਰਟ ਵਾਂਗ ਸਮਝੋ—ਇਹ AI ਮਾਡਲਾਂ ਨੂੰ ਵੱਖ-ਵੱਖ ਡਾਟਾ ਸਰੋਤਾਂ ਅਤੇ ਟੂਲਾਂ ਨਾਲ ਜੋੜਨ ਦਾ ਇੱਕ ਮਿਆਰੀ ਤਰੀਕਾ ਦਿੰਦਾ ਹੈ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਸ ਪਾਠ ਦੇ ਅੰਤ ਤੱਕ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:

- MCP ਲਈ ਵਿਕਾਸ ਵਾਤਾਵਰਨ ਸੈੱਟ ਅੱਪ ਕਰੋ,#, Java, Python, TypeScript ਅਤੇ JavaScript ਵਿੱਚ
- ਖਾਸ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਵਾਲੇ ਬੁਨਿਆਦੀ MCP ਸਰਵਰ ਬਣਾਓ ਅਤੇ ਤੈਨਾਤ ਕਰੋ (ਸਰੋਤ, ਪ੍ਰੌਂਪਟ ਅਤੇ ਟੂਲ)
- MCP ਸਰਵਰਾਂ ਨਾਲ ਜੁੜਨ ਵਾਲੀਆਂ ਹੋਸਟ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਓ
- MCP ਲਾਗੂਕਰਨਾਂ ਦੀ ਜਾਂਚ ਅਤੇ ਡੀਬੱਗ ਕਰੋ
- ਆਮ ਸੈੱਟਅੱਪ ਸਮੱਸਿਆਵਾਂ ਅਤੇ ਉਨ੍ਹਾਂ ਦੇ ਹੱਲ ਸਮਝੋ
- ਆਪਣੇ MCP ਲਾਗੂਕਰਨਾਂ ਨੂੰ ਪ੍ਰਸਿੱਧ LLM ਸੇਵਾਵਾਂ ਨਾਲ ਜੋੜੋ

## ਆਪਣਾ MCP ਵਾਤਾਵਰਨ ਸੈੱਟ ਅੱਪ ਕਰਨਾ

MCP ਨਾਲ ਕੰਮ ਸ਼ੁਰੂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਆਪਣੇ ਵਿਕਾਸ ਵਾਤਾਵਰਨ ਨੂੰ ਤਿਆਰ ਕਰਨਾ ਅਤੇ ਬੁਨਿਆਦੀ ਕਾਰਜ-ਪ੍ਰਵਾਹ ਸਮਝਣਾ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਇਹ ਭਾਗ ਤੁਹਾਨੂੰ ਸ਼ੁਰੂਆਤੀ ਸੈੱਟਅੱਪ ਦੇ ਕਦਮਾਂ ਵਿੱਚੋਂ ਲੰਘਾਏਗਾ, ਤਾਂ ਜੋ MCP ਨਾਲ ਸੁਚਾਰੂ ਸ਼ੁਰੂਆਤ ਯਕੀਨੀ ਬਣੇ।

### ਪੂਰਵ-ਲੋੜਾਂ

MCP ਵਿਕਾਸ ਵਿੱਚ ਡੁੱਬਣ ਤੋਂ ਪਹਿਲਾਂ, ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਹਾਡੇ ਕੋਲ ਇਹ ਹਨ:

- **ਵਿਕਾਸ ਵਾਤਾਵਰਨ**: ਤੁਹਾਡੀ ਚੁਣੀ ਹੋਈ ਭਾਸ਼ਾ ਲਈ (C#, Java, Python, TypeScript ਜਾਂ JavaScript)
- **IDE/ਐਡੀਟਰ**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm ਜਾਂ ਕੋਈ ਵੀ ਆਧੁਨਿਕ ਕੋਡ ਐਡੀਟਰ
- **ਪੈਕੇਜ ਮੈਨੇਜਰ**: NuGet, Maven/Gradle, pip ਜਾਂ npm/yarn
- **API ਕੁੰਜੀਆਂ**: ਸਿਰਫ਼ ਉਨ੍ਹਾਂ ਉਦਾਹਰਣਾਂ ਲਈ ਜੋ ਕਿਸੇ ਬਾਹਰੀ AI ਸੇਵਾ ਨੂੰ ਕਾਲ ਕਰਦੀਆਂ ਹਨ; ਪਹਿਲੇ
  ਸਥਾਨਕ ਸਰਵਰ ਅਤੇ ਕਲਾਇੰਟ ਲਈ ਇਹਨਾਂ ਦੀ ਲੋੜ ਨਹੀਂ। ਕੁੰਜੀਆਂ ਨੂੰ ਸੋਰਸ ਕੰਟਰੋਲ ਤੋਂ ਬਾਹਰ ਰੱਖੋ।


### ਅਧਿਕਾਰਤ SDKs

ਆਉਣ ਵਾਲੇ ਅਧਿਆਵਾਂ ਵਿੱਚ ਤੁਸੀਂ Python, TypeScript,
Java ਅਤੇ .NET ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਬਣੇ ਹੱਲ ਦੇਖੋਗੇ। ਇੱਥੇ ਅਧਿਕਾਰਤ SDKs ਹਨ।

MCP ਲਈ SDK ਸਹਾਇਤਾ `2026-07-28` ਹਰੇਕ ਭਾਸ਼ਾ ਲਈ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਜਾਰੀ ਹੋ ਰਹੀ ਹੈ।
ਕੋਈ ਉਦਾਹਰਣ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ, ਇਸਦੇ ਪੈਕੇਜ ਵਰਜਨ ਅਤੇ SDK ਦੇ ਰਿਲੀਜ਼ ਨੋਟਸ ਵਿੱਚ
ਸਮਰਥਿਤ ਪ੍ਰੋਟੋਕੋਲ ਰੀਵਿਜ਼ਨਾਂ ਦੀ ਜਾਂਚ ਕਰੋ। ਵੇਖੋ
[ਅਧਿਕਾਰਤ SDK ਸੂਚੀ](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoft ਦੇ ਸਹਿਯੋਗ ਨਾਲ ਸੰਭਾਲਿਆ ਜਾਂਦਾ ਹੈ
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Spring AI ਦੇ ਸਹਿਯੋਗ ਨਾਲ ਸੰਭਾਲਿਆ ਜਾਂਦਾ ਹੈ
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - ਅਧਿਕਾਰਤ TypeScript ਲਾਗੂਕਰਨ
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - ਅਧਿਕਾਰਤ Python ਲਾਗੂਕਰਨ (`MCPServer`, ਜਿਸਨੂੰ ਕਿਹਾ ਜਾਂਦਾ ਸੀ `FastMCP` SDK 2.x ਤੋਂ ਪਹਿਲਾਂ)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - ਅਧਿਕਾਰਤ Kotlin ਲਾਗੂਕਰਨ
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Loopwork AI ਦੇ ਸਹਿਯੋਗ ਨਾਲ ਸੰਭਾਲਿਆ ਜਾਂਦਾ ਹੈ
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - ਅਧਿਕਾਰਤ Rust ਲਾਗੂਕਰਨ
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) - ਅਧਿਕਾਰਤ Go ਲਾਗੂਕਰਨ

## ਆਪਣੀ ਸਮਝ ਦੀ ਜਾਂਚ ਕਰੋ

1. MCP ਕਲਾਇੰਟ ਅਤੇ MCP ਸਰਵਰ ਵਿੱਚ ਕੀ ਫ਼ਰਕ ਹੈ?
2. ਕਿਹੜਾ ਟ੍ਰਾਂਸਪੋਰਟ ਸਥਾਨਕ ਸਰਵਰ ਨੂੰ ਸਬ-ਪ੍ਰੋਸੈੱਸ ਵਜੋਂ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ?
3. ਦੂਜੇ ਯੂਜ਼ਰਾਂ ਲਈ ਸਰਵਰ ਉਪਲਬਧ ਕਰਵਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਤੁਹਾਨੂੰ ਕੀ ਪੜ੍ਹਨਾ ਚਾਹੀਦਾ ਹੈ?

ਇੱਕ MCP ਕਲਾਇੰਟ ਸਰਵਰ ਨਾਲ ਜੁੜਦਾ ਹੈ, ਜੋ ਟੂਲਾਂ ਵਰਗੀਆਂ ਸਮਰੱਥਾਵਾਂ ਉਪਲਬਧ ਕਰਵਾਉਂਦਾ ਹੈ।
stdio ਟ੍ਰਾਂਸਪੋਰਟ ਇੱਕ ਸਥਾਨਕ ਸਬ-ਪ੍ਰੋਸੈੱਸ ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ। ਸਰਵਰ ਨੂੰ
ਦੂਜਿਆਂ ਲਈ ਉਪਲਬਧ ਕਰਵਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਸੁਰੱਖਿਆ ਵਾਲਾ ਪੜਾਅ ਪੜ੍ਹੋ।

## ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ

- ਭਾਸ਼ਾ-ਵਿਸ਼ੇਸ਼ SDKs ਨਾਲ MCP ਵਿਕਾਸ ਵਾਤਾਵਰਨ ਸੈੱਟ ਅੱਪ ਕਰਨਾ ਸੌਖਾ ਹੈ
- MCP ਸਰਵਰ ਬਣਾਉਣ ਵਿੱਚ ਸਪਸ਼ਟ ਸਕੀਮਾਵਾਂ ਵਾਲੇ ਟੂਲ ਬਣਾਉਣਾ ਅਤੇ ਰਜਿਸਟਰ ਕਰਨਾ ਸ਼ਾਮਲ ਹੈ
- MCP ਕਲਾਇੰਟ ਵਧੀਆਂ ਸਮਰੱਥਾਵਾਂ ਦੀ ਵਰਤੋਂ ਲਈ ਸਰਵਰਾਂ ਅਤੇ ਮਾਡਲਾਂ ਨਾਲ ਜੁੜਦੇ ਹਨ
- ਭਰੋਸੇਯੋਗ MCP ਲਾਗੂਕਰਨਾਂ ਲਈ ਟੈਸਟਿੰਗ ਅਤੇ ਡੀਬੱਗਿੰਗ ਜ਼ਰੂਰੀ ਹਨ
- ਤੈਨਾਤੀ ਦੇ ਵਿਕਲਪ ਸਥਾਨਕ ਵਿਕਾਸ ਤੋਂ ਲੈ ਕੇ ਕਲਾਊਡ-ਆਧਾਰਿਤ ਹੱਲਾਂ ਤੱਕ ਹਨ

## ਅਭਿਆਸ

ਸਾਡੇ ਕੋਲ ਨਮੂਨਿਆਂ ਦਾ ਇੱਕ ਸੈੱਟ ਹੈ ਜੋ ਇਸ ਭਾਗ ਦੇ ਸਾਰੇ ਅਧਿਆਵਾਂ ਵਿੱਚ ਦਿੱਤੀਆਂ ਕਸਰਤਾਂ ਦੇ ਨਾਲ ਹੈ। ਇਸ ਤੋਂ ਇਲਾਵਾ, ਹਰ ਅਧਿਆਇ ਵਿੱਚ ਆਪਣੇ ਅਭਿਆਸ ਅਤੇ ਅਸਾਈਨਮੈਂਟ ਵੀ ਹਨ

- [Java ਕੈਲਕੁਲੇਟਰ](./samples/java/calculator/README.md)
- [.NET ਕੈਲਕੁਲੇਟਰ](./samples/csharp/README.md)
- [JavaScript ਕੈਲਕੁਲੇਟਰ](./samples/javascript/README.md)
- [TypeScript ਕੈਲਕੁਲੇਟਰ](./samples/typescript/README.md)
- [Python ਕੈਲਕੁਲੇਟਰ](./samples/python/README.md)

## ਵਾਧੂ ਸਰੋਤ

- [Azure 'ਤੇ Model Context Protocol ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਏਜੰਟ ਬਣਾਓ](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## ਅੱਗੇ ਕੀ

ਪਹਿਲੇ ਪਾਠ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ: [ਆਪਣਾ ਪਹਿਲਾ MCP ਸਰਵਰ ਬਣਾਉਣਾ](01-first-server/README.md)

Inspector ਤੋਂ ਬਾਅਦ, ਸੁਰੱਖਿਆ ਅਤੇ ਟੈਸਟਿੰਗ ਪੜਾਵਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ
[ਤੁਹਾਡੀ ਸਿੱਖਣ ਦੀ ਯੋਜਨਾ](#your-learning-path) Module 4 ਵੱਲ ਅੱਗੇ ਵਧਣ ਤੋਂ ਪਹਿਲਾਂ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->