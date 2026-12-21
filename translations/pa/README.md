# ਮਾਡਲ ਸੰਦਰਭ ਪ੍ਰੋਟੋਕੋਲ (MCP) ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ

![MCP-for-beginners](../../translated_images/pa/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub ਯੋਗਦਾਨਕਰਤਾ](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub ਮੁੱਦੇ](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub ਪੁੱਲ ਬੇਨਤੀਆਂ](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![PRs ਦਾ ਸਵਾਗਤ ਹੈ](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP ਟੌਪਲਿਸਟ](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub ਦੇਖਣ ਵਾਲੇ](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub ਫੋਰਕ](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub ਸਟਾਰ](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

ਇਹ ਓਪਨ-ਸੋਰਸ ਪਾਠਕ੍ਰਮ ਮਾਡਲ ਸੰਦਰਭ ਪ੍ਰੋਟੋਕੋਲ ਦੇ ਬੁਨਿਆਦੀ ਸਿਧਾਂਤਾਂ ਨਾਲ ਜਾਣੂ ਕਰਵਾਉਂਦਾ ਹੈ (MCP) .NET ਵਿੱਚ ਅਸਲ-ਦੁਨੀਆ ਦੀਆਂ, ਵੱਖ-ਵੱਖ ਭਾਸ਼ਾਵਾਂ ਵਾਲੀਆਂ ਉਦਾਹਰਨਾਂ ਰਾਹੀਂ (C#), Java, TypeScript, JavaScript, Rust, ਅਤੇ Python। ਇਹ ਡਿਵੈਲਪਰਾਂ ਲਈ ਤਿਆਰ ਕੀਤਾ ਗਿਆ ਹੈ ਅਤੇ ਪਹਿਲੇ ਬੇਨਤੀ-ਆਧਾਰਿਤ ਸਰਵਰ ਤੋਂ ਲੈ ਕੇ ਖੋਜ, ਅਧਿਕਾਰ ਪ੍ਰਦਾਨ ਕਰਨ, ਜਾਂਚ, ਡਿਪਲੌਇਮੈਂਟ, ਰੂਟਿੰਗ ਅਤੇ ਸਕੇਲਿੰਗ ਤੱਕ, ਮੋਡੀਊਲਰ, ਸਕੇਲੇਬਲ ਅਤੇ ਸੁਰੱਖਿਅਤ AI ਵਰਕਫਲੋ ਬਣਾਉਣ ਦੀਆਂ ਵਿਹਾਰਕ ਤਕਨੀਕਾਂ 'ਤੇ ਕੇਂਦ੍ਰਿਤ ਹੈ।

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

- MCP ਹੋਸਟਾਂ, ਕਲਾਇੰਟਾਂ, ਸਰਵਰਾਂ ਅਤੇ ਉਨ੍ਹਾਂ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਬਾਰੇ ਸਮਝਾਓ।
- ਸਮਝਾਓ ਕਿ MCP ਦਾ ਸਟੇਟਲੈੱਸ, ਬੇਨਤੀ-ਆਧਾਰਿਤ ਮਾਡਲ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ: ਸੈਸ਼ਨ ਸੈੱਟ ਅੱਪ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ, ਸਰਵਰ ਆਪਣਾ ਵੇਰਵਾ ਦਿੰਦੇ ਹਨ `server/discover`ਨਾਲ, ਅਤੇ ਹਰ ਬੇਨਤੀ ਆਪਣਾ ਮੈਟਾਡਾਟਾ ਨਾਲ ਲੈ ਕੇ ਆਉਂਦੀ ਹੈ।
- MCP ਸਰਵਰ ਬਣਾਓ ਅਤੇ ਜਾਂਚੋ, ਅਤੇ ਕਲਾਇੰਟ ਕਨੈਕਟ ਕਰੋ।
- MCP ਐਪਲੀਕੇਸ਼ਨਾਂ ਵਿੱਚ ਸੁਰੱਖਿਆ ਅਭਿਆਸ ਲਾਗੂ ਕਰੋ।
- ਵਿਹਾਰਕ ਪ੍ਰੋਜੈਕਟਾਂ ਵਿੱਚ MCP ਵਰਤੋ ਅਤੇ ਉੱਨਤ ਪੈਟਰਨਾਂ ਦੀ ਪੜਚੋਲ ਕਰੋ।

## ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ

ਤੁਹਾਨੂੰ ਪ੍ਰੋਗਰਾਮਿੰਗ ਦਾ ਮੁੱਢਲਾ ਗਿਆਨ, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/), ਅਤੇ [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/)ਦੀ ਲੋੜ ਹੋਵੇਗੀ, ਜਿਸ ਵਿੱਚ npm ਸ਼ਾਮਲ ਹੈ।

1. ਰਿਪੋਜ਼ਟਰੀ ਕਲੋਨ ਕਰੋ ਅਤੇ ਇਸਨੂੰ VS Code ਵਿੱਚ ਖੋਲ੍ਹੋ:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   ਅਨੁਵਾਦਾਂ ਤੋਂ ਬਿਨਾਂ ਡਾਊਨਲੋਡ ਕਰਨ ਲਈ, ਇੱਥੇ ਦਿੱਤੀਆਂ sparse-checkout ਹਦਾਇਤਾਂ ਵਰਤੋ [ਬਹੁ-ਭਾਸ਼ਾਈ ਸਹਾਇਤਾ](#multi-language-support).
2. ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ ਬਣਾਓ [TypeScript ਦਾ ਪਹਿਲਾ-ਸਰਵਰ ਨਮੂਨਾ](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. ਚਲਾਓ `npm run inspector` ਜਿਵੇਂ ਨਮੂਨੇ ਵਿੱਚ ਦੱਸਿਆ ਗਿਆ ਹੈ। ਪੈਚ ਕੀਤਾ Inspector 2.18.0 ਰੀਲੀਜ਼ ਵਰਤੋ, ਆਧੁਨਿਕ ਪ੍ਰੋਟੋਕੋਲ ਚੁਣੋ, ਕਨੈਕਟ ਕਰੋ, ਅਤੇ ਚਲਾਓ `add` ਨਾਲ `1` ਅਤੇ `2`; ਨਤੀਜਾ ਇਹ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ `3`। [Inspector ਗਾਈਡ](./03-GettingStarted/13-mcp-inspector/README.md) ਇਸ ਟੂਲ ਅਤੇ 2.17.0 ਸੁਰੱਖਿਆ ਸਲਾਹ ਬਾਰੇ ਦੱਸਦੀ ਹੈ।

   ਜੇ Inspector ਪੈਕੇਜ ਤੁਹਾਡੀ ਰਜਿਸਟਰੀ ਤੋਂ ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ [ਸਰੋਤ ਤੋਂ ਬਣਾਉਣ ਦੀਆਂ ਹਦਾਇਤਾਂ](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)ਦੀ ਪਾਲਣਾ ਕਰੋ, ਫਿਰ ਨਮੂਨਾ ਡਾਇਰੈਕਟਰੀ ਤੋਂ ਇਹ ਕਮਾਂਡ ਚਲਾਓ ਅਤੇ `<inspector-cli-path>` ਦੀ ਥਾਂ ਬਣੇ ਹੋਏ CLI ਦਾ ਪਾਥ ਦਿਓ:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. ਅੱਗੇ ਵਧੋ [ਪਹਿਲੇ-ਸਰਵਰ ਪਾਠ](./03-GettingStarted/01-first-server/README.md) ਅਤੇ [ਸਿੱਖਣ ਦੀ ਯਾਤਰਾ](#your-learning-journey)। ਹੋਰ ਭਾਸ਼ਾ ਵਰਤਣ ਲਈ, ਇੱਕ ਚੁਣੋ [ਕੈਲਕੂਲੇਟਰ ਨਮੂਨਾ](#basic-mcp-calculator-samples), ਜਿਵੇਂ [Python ਕੈਲਕੂਲੇਟਰ](./03-GettingStarted/samples/python/README.md).

## MCP ਸੰਸਕਰਣ

ਇਹ ਪਾਠਕ੍ਰਮ ਇਸਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)। MCP ਵਿੱਚ ਪ੍ਰੋਟੋਕੋਲ ਸੰਸਕਰਣ ਤਾਰੀਖ਼ ਅਨੁਸਾਰ ਹੁੰਦੇ ਹਨ; ਵੇਖੋ [ਨਿਰਧਾਰਨ ਸੰਸਕਰਣ ਨਿਰਧਾਰਣ](https://modelcontextprotocol.io/specification/versioning) ਅਤੇ [MCP ਵਿੱਚ ਕੀ ਬਦਲਿਆ ਹੈ](./01-CoreConcepts/mcp-2026-07-28.md) ਹੋਰ ਜਾਣਕਾਰੀ ਲਈ।

ਸੰਸਕਰਣ `2026-07-28` ਨੂੰ ਹਟਾਉਂਦਾ ਹੈ `initialize` ਹੈਂਡਸ਼ੇਕ ਅਤੇ `Mcp-Session-Id` ਪ੍ਰੋਟੋਕੋਲ ਸੈਸ਼ਨ। ਟੂਲ ਕਾਲ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਸੈਸ਼ਨ ਖੋਲ੍ਹਣ ਦੀ ਲੋੜ ਨਹੀਂ: ਹਰ ਬੇਨਤੀ ਵਿੱਚ ਪ੍ਰੋਟੋਕੋਲ ਸੰਸਕਰਣ ਅਤੇ ਕਲਾਇੰਟ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਸ਼ਾਮਲ ਹੁੰਦੀਆਂ ਹਨ, ਅਤੇ ਕਲਾਇੰਟ ਇਹ ਜਾਣਨ ਲਈ ਪਹਿਲਾਂ `server/discover` ਕਾਲ ਕਰ ਸਕਦਾ ਹੈ ਕਿ ਸਰਵਰ ਕਿਹੜੀਆਂ ਚੀਜ਼ਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ। ਐਪਲੀਕੇਸ਼ਨਾਂ ਆਪਣੀ ਸਥਿਤੀ ਫਿਰ ਵੀ ਰੱਖ ਸਕਦੀਆਂ ਹਨ; MCP ਨੂੰ ਸਿਰਫ਼ ਪ੍ਰੋਟੋਕੋਲ ਰਾਹੀਂ ਇਹ ਲਿਜਾਣ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ। ਪੁਰਾਣਾ ਵਿਹਾਰ ਜਾਣ-ਬੁੱਝ ਕੇ ਰੱਖਣ ਵਾਲੇ ਪਾਠਾਂ ਨੂੰ legacy ਵਜੋਂ ਦਰਸਾਇਆ ਗਿਆ ਹੈ।

## ਮੌਜੂਦਾ ਸਥਿਤੀ

4 ਦਸੰਬਰ, 2026 ਤੱਕ, ਮੋਡੀਊਲ 00-12 ਦੇ ਪਾਠ ਅਤੇ ਪਹਿਲੀ-ਧਿਰ ਦੇ ਨਮੂਨੇ MCP ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦੇ ਹਨ `2026-07-28`। ਪਾਠਾਂ ਵਿੱਚ ਜਿਨ੍ਹਾਂ ਬਾਹਰੀ ਸਰਵਰਾਂ, ਹੋਸਟਾਂ ਅਤੇ ਪ੍ਰਦਾਤਾਵਾਂ ਦਾ ਜ਼ਿਕਰ ਹੈ, ਉਹ ਹੋਰ ਸੋਧਾਂ ਦਾ ਸਮਰਥਨ ਕਰ ਸਕਦੇ ਹਨ।

- **ਸਵੈਚਾਲਿਤ ਜਾਂਚਾਂ:** ਦੀ [ਨਮੂਨਾ ਪ੍ਰਮਾਣਿਕਤਾ ਵਰਕਫਲੋ](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([ਪਰਿਭਾਸ਼ਾ](../../.github/workflows/samples-ci.yml)) ਨੇ `main` ਕਮਿਟ 'ਤੇ 60 ਜੌਬਾਂ ਪਾਸ ਕੀਤੀਆਂ `7977ad14`; ਇੱਕ ਸ਼ਰਤੀਆ ਜੌਬ ਛੱਡ ਦਿੱਤੀ ਗਈ ਸੀ। ਇਸ ਵਿੱਚ Rust, Java, JavaScript ਅਤੇ TypeScript, .NET, ਅਤੇ Python ਸ਼ਾਮਲ ਹਨ। ਕੁਝ ਜੌਬਾਂ ਸਾਂਝੇ ਟੈਸਟ ਸੂਟ ਹਨ ਜੋ ਕਈ ਨਮੂਨਿਆਂ ਦੀ ਜਾਂਚ ਕਰਦੇ ਹਨ। ਬਾਅਦ ਦੀਆਂ ਤਬਦੀਲੀਆਂ ਨੂੰ ਉਨ੍ਹਾਂ ਦੀਆਂ ਆਪਣੀਆਂ ਪੁੱਲ ਬੇਨਤੀਆਂ ਵਿੱਚ ਪ੍ਰਮਾਣਿਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।
- **ਜਾਂਚਾਂ ਕੀ ਸਾਬਤ ਨਹੀਂ ਕਰਦੀਆਂ:** ਇਹ ਆਫ਼ਲਾਈਨ ਬਿਲਡ ਅਤੇ ਟੈਸਟ ਚਲਾਉਂਦੀਆਂ ਹਨ। ਇਹ ਪਾਠਾਂ ਦੇ ਹਰ ਕੋਡ ਸਨਿੱਪਟ ਨੂੰ ਨਹੀਂ ਚਲਾਉਂਦੀਆਂ ਅਤੇ ਨਾ ਹੀ ਲਾਈਵ ਮਾਡਲ ਜਾਂ ਕਲਾਉਡ ਪ੍ਰਦਾਤਾਵਾਂ, ਸਾਈਨ-ਇਨ ਪ੍ਰਵਾਹਾਂ ਜਾਂ ਗ੍ਰਾਫ਼ਿਕਲ ਟੂਲਾਂ ਦੀ ਜਾਂਚ ਕਰਦੀਆਂ ਹਨ। ਆਪਣੇ ਖਾਤਿਆਂ ਜਾਂ ਸਰੋਤਾਂ ਦੀ ਲੋੜ ਵਾਲੇ ਕਦਮਾਂ ਲਈ ਹਰ ਪਾਠ ਦੀਆਂ ਪੂਰਵ-ਲੋੜਾਂ ਵੇਖੋ।
- **ਵੇਰਵੇ ਅਤੇ ਇਤਿਹਾਸ:** ਇਹ [ਤਬਦੀਲੀ-ਸੂਚੀ](./changelog.md) ਪਾਠਕ੍ਰਮ ਦੀਆਂ ਤਬਦੀਲੀਆਂ ਨੂੰ ਤਾਰੀਖ਼ ਅਨੁਸਾਰ ਦਰਜ ਕਰਦੀ ਹੈ। [ਸੁਧਾਰ ਰਿਪੋਰਟ](./REMEDIATION_REPORT.md) ਪ੍ਰਮਾਣਿਕਤਾ ਦਾ ਦਾਇਰਾ ਅਤੇ ਬਾਕੀ ਰਹਿ ਗਈਆਂ ਕਮੀਆਂ ਦਰਜ ਕਰਦੀ ਹੈ, ਅਤੇ [ਆਡਿਟ ਰਿਪੋਰਟ](./AUDIT_REPORT.md) 2 ਦਸੰਬਰ ਦੀ ਇਤਿਹਾਸਕ ਬੇਸਲਾਈਨ ਹੈ।
- **ਅਨੁਵਾਦ:** ਸਿਰਫ਼ ਅੰਗਰੇਜ਼ੀ ਫ਼ਾਈਲਾਂ ਹੱਥੀਂ ਅੱਪਡੇਟ ਕੀਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ। ਅਨੁਵਾਦਿਤ ਕਾਪੀਆਂ ਆਪਣੇ ਆਪ ਬਣਦੀਆਂ ਹਨ ਅਤੇ ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ ਹੋਈਆਂ ਹਾਲੀਆ ਤਬਦੀਲੀਆਂ ਤੋਂ ਪਿੱਛੇ ਰਹਿ ਜਾਣ।

## ਤੁਹਾਡੀ ਸਿੱਖਣ ਦੀ ਯਾਤਰਾ

ਇਨ੍ਹਾਂ ਪੜਾਵਾਂ ਨੂੰ ਕ੍ਰਮਵਾਰ ਪੂਰਾ ਕਰੋ, ਜਾਂ ਵਿਸ਼ਾ ਚੁਣਨ ਲਈ ਪਾਠਕ੍ਰਮ ਸਾਰਣੀ ਵਰਤੋ।

1. **ਸਮਝੋ:** ਇਸ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ [ਜਾਣ-ਪਛਾਣ](./00-Introduction/README.md) ਅਤੇ [ਮੁੱਖ ਸੰਕਲਪ](./01-CoreConcepts/README.md).
2. **ਬਣਾਓ:** ਬਣਾਓ [ਪਹਿਲਾ ਸਰਵਰ](./03-GettingStarted/01-first-server/README.md), [ਕਲਾਇੰਟ](./03-GettingStarted/02-client/README.md)ਅਤੇ [LLM ਕਲਾਇੰਟ](./03-GettingStarted/03-llm-client/README.md)। ਫਿਰ ਪੜਚੋਲ ਕਰੋ [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)ਅਤੇ [Inspector](./03-GettingStarted/13-mcp-inspector/README.md)। ਚਾਹੋ ਤਾਂ ਅਜ਼ਮਾਓ [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) ਅਤੇ ਹੋਰ [MCP ਹੋਸਟ](./03-GettingStarted/12-mcp-hosts/README.md).
3. **ਸੁਰੱਖਿਅਤ ਕਰੋ:** ਪੜ੍ਹੋ [ਸੁਰੱਖਿਆ](./02-Security/README.md), [ਸਧਾਰਨ ਪ੍ਰਮਾਣੀਕਰਨ](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)ਅਤੇ [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **ਲਾਗੂ ਕਰੋ:** ਪੜਚੋਲ ਕਰੋ [ਜਾਂਚ](./03-GettingStarted/08-testing/README.md), [ਡਿਪਲੌਇਮੈਂਟ](./03-GettingStarted/09-deployment/README.md), [ਵਿਹਾਰਕ ਲਾਗੂਕਰਨ](./04-PracticalImplementation/README.md), [ਸਭ ਤੋਂ ਵਧੀਆ ਅਭਿਆਸ](./08-BestPractices/README.md)ਅਤੇ [ਕੇਸ ਅਧਿਐਨ](./09-CaseStudy/README.md).
5. **ਹੋਰ ਅੱਗੇ ਵਧੋ:** ਬਾਕੀ ਵਿੱਚੋਂ ਚੁਣੋ [ਉੱਨਤ ਵਿਸ਼ੇ](./05-AdvancedTopics/README.md), [ਕਮਿਊਨਿਟੀ ਯੋਗਦਾਨ](./06-CommunityContributions/README.md), [ਸ਼ੁਰੂਆਤੀ ਅਪਣਾਉਣ ਦੇ ਪਾਠ](./07-LessonsfromEarlyAdoption/README.md), [ਵਰਕਸ਼ਾਪ](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [ਡਾਟਾਬੇਸ ਲੈਬਾਂ](./11-MCPServerHandsOnLabs/README.md)ਅਤੇ [ਟੂਲਿੰਗ](./12-tooling/README.md)। ਚਾਹੋ ਤਾਂ ਪੜਚੋਲ ਕਰੋ [ਉੱਨਤ ਸਰਵਰ ਵਰਤੋਂ](./03-GettingStarted/10-advanced/README.md), [MRTR ਐਲੀਸੀਟੇਸ਼ਨ](./05-AdvancedTopics/mcp-protocol-features/README.md)ਅਤੇ [MCP ਐਪਾਂ](./03-GettingStarted/15-mcp-apps/README.md).

## ਪੂਰਾ ਪਾਠਕ੍ਰਮ

ਸਮਾਂ ਅੰਦਾਜ਼ਨ ਯੋਜਨਾਬੰਦੀ ਲਈ ਹੈ, ਮਾਪਿਆ ਹੋਇਆ ਸਮਾਂ ਨਹੀਂ; ਇਸ ਵਿੱਚ ਸੈੱਟਅੱਪ, ਡਾਊਨਲੋਡ ਅਤੇ ਕਲਾਉਡ ਦੀ ਵਿਵਸਥਾ ਸ਼ਾਮਲ ਨਹੀਂ। ਸੂਚਕਾਂਕ ਸਿਰਫ਼ ਨੈਵੀਗੇਸ਼ਨ ਲਈ ਹਨ, ਵਾਧੂ ਸਮੇਂ ਵਾਲੇ ਪਾਠ ਨਹੀਂ। **ਸ਼ੁਰੂਆਤੀ** ਦਾ ਮਤਲਬ ਹੈ ਕਿ MCP ਦਾ ਕੋਈ ਤਜਰਬਾ ਨਹੀਂ; **ਮੱਧਵਰਤੀ** ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਤੁਸੀਂ ਇੱਕ ਸਥਾਨਕ ਟੂਲ ਬਣਾ ਸਕਦੇ ਹੋ; **ਉੱਨਤ** ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਤੁਸੀਂ ਇਸਨੂੰ ਸੁਰੱਖਿਅਤ ਅਤੇ ਜਾਂਚ ਸਕਦੇ ਹੋ। ਹਰ ਲਿੰਕ ਕੀਤਾ ਪਾਠ ਆਪਣੀਆਂ ਪੂਰਵ-ਲੋੜਾਂ ਦਿੰਦਾ ਹੈ।

| ਮੋਡੀਊਲ | ਵਿਸ਼ਾ | ਵੇਰਵਾ | ਲਿੰਕ | ਪੱਧਰ | ਅੰਦਾਜ਼ਨ ਸਮਾਂ |
|--------|-------|-------------|------|-------|----------------|
| 00 | MCP ਦੀ ਜਾਣ-ਪਛਾਣ | ਮਾਡਲ ਸੰਦਰਭ ਪ੍ਰੋਟੋਕੋਲ ਅਤੇ AI ਪਾਈਪਲਾਈਨਾਂ ਵਿੱਚ ਇਸ ਦੀ ਮਹੱਤਤਾ ਬਾਰੇ ਜਾਣਕਾਰੀ | [ਹੋਰ ਪੜ੍ਹੋ](./00-Introduction/README.md) | ਸ਼ੁਰੂਆਤੀ | 20–40 ਮਿੰਟ |
| 0.1 | MCP ਸ਼ਬਦਾਵਲੀ | ਹੋਸਟਾਂ, ਕਲਾਇੰਟਾਂ, ਸਰਵਰਾਂ, ਖੋਜ, ਅਧਿਕਾਰ ਪ੍ਰਦਾਨ ਕਰਨ ਅਤੇ ਹੋਰ ਮੁੱਖ ਸ਼ਬਦਾਂ ਦੀ ਸੌਖੀ ਭਾਸ਼ਾ ਵਿੱਚ ਪਰਿਭਾਸ਼ਾ | [ਸ਼ਬਦਾਵਲੀ](./00-Introduction/glossary.md) | ਸ਼ੁਰੂਆਤੀ | ਹਵਾਲਾ |
| 01 | ਮੁੱਖ ਸੰਕਲਪਾਂ ਦੀ ਵਿਆਖਿਆ | MCP ਦੇ ਮੁੱਖ ਸੰਕਲਪਾਂ ਦੀ ਵਿਸਤ੍ਰਿਤ ਪੜਚੋਲ | [ਹੋਰ ਪੜ੍ਹੋ](./01-CoreConcepts/README.md) | ਸ਼ੁਰੂਆਤੀ | 20–40 ਮਿੰਟ |
| 1.1 | MCP ਵਿੱਚ ਕੀ ਬਦਲਿਆ ਹੈ (2026-07-28) | ਮੌਜੂਦਾ ਨਿਰਧਾਰਨ ਵਿੱਚ ਸਟੇਟਲੈੱਸ ਪ੍ਰੋਟੋਕੋਲ, Extensions ਫਰੇਮਵਰਕ ਅਤੇ ਫੀਚਰਾਂ ਨੂੰ ਰੱਦ ਕਰਨ ਬਾਰੇ ਜਾਣਕਾਰੀ | [ਗਾਈਡ](./01-CoreConcepts/mcp-2026-07-28.md) | ਸ਼ੁਰੂਆਤੀ | 20–40 ਮਿੰਟ |
| 02 | MCP ਵਿੱਚ ਸੁਰੱਖਿਆ | ਸੁਰੱਖਿਆ ਖ਼ਤਰੇ ਅਤੇ ਸਭ ਤੋਂ ਵਧੀਆ ਅਭਿਆਸ; ਐਂਟਰਪ੍ਰਾਈਜ਼ ਜਾਂਚ-ਸੂਚੀਆਂ ਵਿਕਲਪਿਕ ਹਨ | [ਹੋਰ ਪੜ੍ਹੋ](./02-Security/README.md) | ਸ਼ੁਰੂਆਤੀ | 20–40 ਮਿੰਟ |
| 2.1 | CIMD ਅਤੇ DCR ਅਧਿਕਾਰ ਪ੍ਰਦਾਨ ਕਰਨਾ | ਸੁਰੱਖਿਅਤ MCP ਸਰਵਰ ਰਾਹੀਂ ਤਰਜੀਹੀ CIMD ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਦੀ ਤੁਲਨਾ ਰੱਦ ਕੀਤੇ DCR ਬੈਕਅੱਪ ਨਾਲ ਕਰੋ | [ਨਮੂਨਾ](./02-Security/samples/cimd-dcr-auth/README.md) | ਉੱਨਤ | 60–120 ਮਿੰਟ |
| 03 | MCP ਨਾਲ ਸ਼ੁਰੂਆਤ | ਵਾਤਾਵਰਨ ਸੈੱਟਅੱਪ, ਮੁੱਢਲੇ ਸਰਵਰ/ਕਲਾਇੰਟ, ਏਕੀਕਰਨ | [ਹੋਰ ਪੜ੍ਹੋ](./03-GettingStarted/README.md) | ਸ਼ੁਰੂਆਤੀ | ਨੈਵੀਗੇਸ਼ਨ |
| 3.1 | ਪਹਿਲਾ ਸਰਵਰ | ਆਪਣਾ ਪਹਿਲਾ MCP ਸਰਵਰ ਬਣਾਓ | [ਗਾਈਡ](./03-GettingStarted/01-first-server/README.md) | ਸ਼ੁਰੂਆਤੀ | 45–90 ਮਿੰਟ |
| 3.2 | ਪਹਿਲਾ ਕਲਾਇੰਟ | ਇੱਕ ਮੁੱਢਲਾ MCP ਕਲਾਇੰਟ ਵਿਕਸਿਤ ਕਰੋ | [ਗਾਈਡ](./03-GettingStarted/02-client/README.md) | ਸ਼ੁਰੂਆਤੀ | 45–90 ਮਿੰਟ |
| 3.3 | LLM ਵਾਲਾ ਕਲਾਇੰਟ | ਵੱਡੇ ਭਾਸ਼ਾਈ ਮਾਡਲ ਏਕੀਕ੍ਰਿਤ ਕਰੋ | [ਗਾਈਡ](./03-GettingStarted/03-llm-client/README.md) | ਸ਼ੁਰੂਆਤੀ | 45–90 ਮਿੰਟ |
| 3.4 | VS Code ਏਕੀਕਰਨ | VS Code ਵਿੱਚ MCP ਸਰਵਰ ਵਰਤੋ | [ਗਾਈਡ](./03-GettingStarted/04-vscode/README.md) | ਸ਼ੁਰੂਆਤੀ | 45–90 ਮਿੰਟ |
| 3.5 | stdio ਸਰਵਰ | stdio ਟ੍ਰਾਂਸਪੋਰਟ ਵਰਤ ਕੇ ਸਰਵਰ ਬਣਾਓ | [ਗਾਈਡ](./03-GettingStarted/05-stdio-server/README.md) | ਸ਼ੁਰੂਆਤੀ | 45–90 ਮਿੰਟ |
| 3.6 | HTTP ਸਟ੍ਰੀਮਿੰਗ | MCP ਵਿੱਚ HTTP ਸਟ੍ਰੀਮਿੰਗ ਲਾਗੂ ਕਰੋ | [ਗਾਈਡ](./03-GettingStarted/06-http-streaming/README.md) | ਸ਼ੁਰੂਆਤੀ | 45–90 ਮਿੰਟ |
| 3.7 | Microsoft Foundry Toolkit | MCP ਨਾਲ Microsoft Foundry Toolkit ਵਰਤੋ | [ਗਾਈਡ](./03-GettingStarted/07-aitk/README.md) | ਸ਼ੁਰੂਆਤੀ | 45–90 ਮਿੰਟ |
| 3.8 | ਜਾਂਚ | ਆਪਣੇ MCP ਸਰਵਰ ਦੇ ਲਾਗੂਕਰਨ ਦੀ ਜਾਂਚ ਕਰੋ | [ਗਾਈਡ](./03-GettingStarted/08-testing/README.md) | ਮੱਧਵਰਤੀ | 45–90 ਮਿੰਟ |
| 3.9 | ਡਿਪਲੌਇਮੈਂਟ | MCP ਸਰਵਰਾਂ ਨੂੰ ਪ੍ਰੋਡਕਸ਼ਨ ਵਿੱਚ ਡਿਪਲੌਇ ਕਰੋ | [ਗਾਈਡ](./03-GettingStarted/09-deployment/README.md) | ਮੱਧਵਰਤੀ | 60–120 ਮਿੰਟ |
| 3.10 | ਉੱਨਤ ਸਰਵਰ ਵਰਤੋਂ | ਉੱਨਤ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦੀ ਵਰਤੋਂ ਅਤੇ ਬਿਹਤਰ ਆਰਕੀਟੈਕਚਰ ਲਈ ਉੱਨਤ ਸਰਵਰ ਵਰਤੋ | [ਗਾਈਡ](./03-GettingStarted/10-advanced/README.md) | ਉੱਨਤ | 60–120 ਮਿੰਟ |
| 3.11 | ਸਧਾਰਨ ਪ੍ਰਮਾਣੀਕਰਨ | ਇੱਕ ਅਧਿਆਇ ਜੋ ਸ਼ੁਰੂ ਤੋਂ ਪ੍ਰਮਾਣੀਕਰਨ ਅਤੇ RBAC ਬਾਰੇ ਦੱਸਦਾ ਹੈ | [ਗਾਈਡ](./03-GettingStarted/11-simple-auth/README.md) | ਮੱਧਵਰਤੀ | 60–120 ਮਿੰਟ |
| 3.12 | MCP ਹੋਸਟ | Claude Desktop, Cursor, Cline ਅਤੇ ਹੋਰ MCP ਹੋਸਟਾਂ ਦੀ ਸੰਰਚਨਾ ਕਰੋ | [ਗਾਈਡ](./03-GettingStarted/12-mcp-hosts/README.md) | ਸ਼ੁਰੂਆਤੀ | 45–90 ਮਿੰਟ |
| 3.13 | MCP Inspector | Inspector ਟੂਲ ਨਾਲ MCP ਸਰਵਰਾਂ ਦੀ ਡੀਬੱਗਿੰਗ ਅਤੇ ਜਾਂਚ ਕਰੋ | [ਗਾਈਡ](./03-GettingStarted/13-mcp-inspector/README.md) | ਸ਼ੁਰੂਆਤੀ | 30–45 ਮਿੰਟ |
| 3.14 | ਕਿਸੇ ਵਰਤੋਂਕਾਰ ਜਾਂ ਮਾਡਲ ਨੂੰ ਪੁੱਛੋ (ਤਬਦੀਲ ਕੀਤਾ ਗਿਆ) | ਪੁਰਾਣੇ ਬੁੱਕਮਾਰਕਾਂ ਲਈ ਰੱਖਿਆ ਗਿਆ: 3.18 ਵਿੱਚ ਵਰਤੋਂਕਾਰ ਨੂੰ ਪੁੱਛੋ, 5.6 ਜਾਂ 3.3 ਵਿੱਚ ਮਾਡਲ ਨੂੰ ਪੁੱਛੋ | [ਹੁਣ ਕਿੱਥੇ ਜਾਣਾ ਹੈ](./03-GettingStarted/14-sampling/README.md) | ਹਵਾਲਾ | 5 ਮਿੰਟ |
| 3.15 | MCP ਐਪਾਂ | MCP ਐਪਾਂ ਬਣਾਓ | [ਗਾਈਡ](./03-GettingStarted/15-mcp-apps/README.md) | ਉੱਨਤ | 60–120 ਮਿੰਟ |
| 3.16 | Foundry Toolbox ਕੀ ਹੈ? | **ਵਿਕਲਪਿਕ – ਕਲਾਉਡ ਲੋੜੀਂਦਾ ਹੈ.** MCP Inspector ਅਤੇ Python ਨਾਲ Microsoft Foundry toolbox ਵਿੱਚ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਵੇਖੋ; Azure ਦੇ (ਭੁਗਤਾਨਯੋਗ ਸਰੋਤ) | [ਗਾਈਡ](./03-GettingStarted/16-foundry-toolbox/README.md) | ਮੱਧਵਰਤੀ | 30–45 ਮਿੰਟ |
| 3.17 | ਸਟੇਟਲੈੱਸ ਬੇਨਤੀਆਂ ਅਤੇ ਸਪਸ਼ਟ ਹੈਂਡਲ | ਖੋਜ, ਮੈਟਾਡਾਟਾ, ਕਾਲਰ ਨਾਲ ਬੱਝੀਆਂ ਬਾਸਕਟਾਂ ਅਤੇ ਰਾਊਂਡ-ਰੌਬਿਨ ਰੂਟਿੰਗ ਦੇ ਪਿੱਛੇ ਦੋ ਰੈਪਲਿਕਾਵਾਂ; Python, TypeScript, C#ਅਤੇ ਕੋਰ ਐਕਸਚੇਂਜ ਦੇ Java ਅਤੇ Rust ਪੋਰਟ | [ਗਾਈਡ](./03-GettingStarted/17-stateless-core/README.md) | ਦਰਮਿਆਨਾ | 45–60 ਮਿੰਟ |
| 3.18 | ਕਈ ਰਾਊਂਡ-ਟ੍ਰਿਪ ਵਾਲਾ ਯੂਜ਼ਰ ਇਨਪੁੱਟ | Elicitation, ਸਪਸ਼ਟ ਸਹਿਮਤੀ, ਸੁਰੱਖਿਅਤ continuation state ਅਤੇ ਸੁਰੱਖਿਅਤ ਰੀਟ੍ਰਾਈ; URL ਮੋਡ ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਦਿਖਾਏ ਬਿਨਾਂ ਪੁੱਛਦਾ ਹੈ; Python, TypeScript, C#ਅਤੇ Java URL-ਮੋਡ ਸਮਾਨਤਾ ਕਲਾਇੰਟ | [ਗਾਈਡ](./03-GettingStarted/18-multi-round-trip/README.md) | ਦਰਮਿਆਨਾ | 45–60 ਮਿੰਟ |
| 3.19 | ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਅਤੇ ਬਦਲਾਅ ਇਵੈਂਟ | ਬਦਲਾਵਾਂ ਨੂੰ ਸੁਣੋ, ਪੁਸ਼ਟੀ ਕਰੋ, ਫਿਲਟਰ ਲਗਾਓ, ਸਟ੍ਰੀਮ ਟੁੱਟਣ ਤੋਂ ਬਾਅਦ ਮੁੜ ਸੁਣੋ ਅਤੇ ਓਪਰੇਸ਼ਨ ਕੁੰਜੀ ਨਾਲ ਰੀਟ੍ਰਾਈ ਨੂੰ ਡੁਪਲੀਕੇਟ ਹੋਣ ਤੋਂ ਰੋਕੋ; Python | [ਗਾਈਡ](./03-GettingStarted/19-subscriptions/README.md) | ਦਰਮਿਆਨਾ | 30–45 ਮਿੰਟ |
| 3.20 | ਨਵੰਬਰ ਵਾਲੇ ਪੀਅਰ ਵੱਲ ਮਾਈਗ੍ਰੇਟ ਕਰੋ | ਪੁਰਾਣੇ ਅਤੇ ਨਵੇਂ ਪੀਅਰ ਦੀ ਜਾਂਚ ਕਰੋ, ਸਿਰਫ਼ ਇਜਾਜ਼ਤ ਹੋਣ 'ਤੇ ਫਾਲਬੈਕ ਕਰੋ ਅਤੇ ਅਧਿਕਾਰ ਗਲਤੀ ਆਉਣ 'ਤੇ ਕਦੇ ਨਹੀਂ; ਵਾਇਰ ਟ੍ਰੇਸ ਨਾਲ ਸਾਬਤ ਕਰੋ ਕਿ ਕਿਹੜਾ ਰਿਵਿਜ਼ਨ ਚੱਲਿਆ; Python ਲੈਬ, Python, TypeScript, C ਲਈ ਮਾਈਗ੍ਰੇਸ਼ਨ ਕਾਰਡਾਂ ਸਮੇਤ#Java ਅਤੇ Rust | [ਗਾਈਡ](./03-GettingStarted/20-migrate-legacy-peer/README.md) | ਉੱਨਤ | 60–75 ਮਿੰਟ |
| 04 | ਅਮਲੀ ਲਾਗੂਕਰਨ | SDK, ਡੀਬੱਗਿੰਗ, ਟੈਸਟਿੰਗ, ਮੁੜ ਵਰਤਣਯੋਗ ਪ੍ਰੌਂਪਟ ਟੈਂਪਲੇਟ | [ਹੋਰ ਪੜ੍ਹੋ](./04-PracticalImplementation/README.md) | ਦਰਮਿਆਨਾ | 60–120 ਮਿੰਟ |
| 4.1 | ਪੇਜੀਨੇਸ਼ਨ | ਕਰਸਰ-ਅਧਾਰਿਤ ਪੇਜੀਨੇਸ਼ਨ ਨਾਲ ਵੱਡੇ ਨਤੀਜਾ-ਸਮੂਹ ਸੰਭਾਲੋ | [ਗਾਈਡ](./04-PracticalImplementation/pagination/README.md) | ਦਰਮਿਆਨਾ | 45–90 ਮਿੰਟ |
| 4.2 | ਕੈਸ਼ਿੰਗ | ਕਿਰਾਏਦਾਰ ਦਾ ਡੇਟਾ ਸਾਂਝਾ ਕੀਤੇ ਬਿਨਾਂ ਕੈਟਾਲੌਗ ਕੈਸ਼ ਕਰੋ: `ttlMs`, `cacheScope`ਹਰ ਅਧਿਕਾਰ ਸੰਦਰਭ ਲਈ ਨਿੱਜੀ ਕੈਸ਼ ਅਤੇ ਬਦਲਾਅ ਹੋਣ 'ਤੇ ਅਵੈਧਕਰਨ | [ਗਾਈਡ](./04-PracticalImplementation/caching/README.md) | ਦਰਮਿਆਨਾ | 30–45 ਮਿੰਟ |
| 05 | MCP ਦੇ ਉੱਨਤ ਵਿਸ਼ੇ | ਮਲਟੀਮੋਡਲ AI, ਸਕੇਲਿੰਗ, ਐਂਟਰਪ੍ਰਾਈਜ਼ ਵਰਤੋਂ | [ਹੋਰ ਪੜ੍ਹੋ](./05-AdvancedTopics/README.md) | ਉੱਨਤ | ਨੈਵੀਗੇਸ਼ਨ |
| 5.1 | Azure ਏਕੀਕਰਨ | Azure ਨਾਲ MCP ਏਕੀਕਰਨ | [ਗਾਈਡ](./05-AdvancedTopics/mcp-integration/README.md) | ਉੱਨਤ | 60–120 ਮਿੰਟ |
| 5.2 | ਮਲਟੀਮੋਡੈਲਿਟੀ | ਕਈ ਮੋਡੈਲਿਟੀਆਂ ਨਾਲ ਕੰਮ ਕਰਨਾ | [ਗਾਈਡ](./05-AdvancedTopics/mcp-multi-modality/README.md) | ਉੱਨਤ | 60–120 ਮਿੰਟ |
| 5.3 | OAuth2 ਡੈਮੋ | OAuth2 ਪ੍ਰਮਾਣੀਕਰਨ ਲਾਗੂ ਕਰੋ | [ਗਾਈਡ](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | ਦਰਮਿਆਨਾ | 60–120 ਮਿੰਟ |
| 5.4 | ਸਪਸ਼ਟ ਸੰਦਰਭ | ਆਰਗੂਮੈਂਟ, ਰਿਸੋਰਸ URI ਅਤੇ ਸਰਵਰ ਵੱਲੋਂ ਬਣਾਏ ਹੈਂਡਲ ਵਰਤੋ; ਪੁਰਾਣੇ Roots ਨੂੰ MCP ਵਿੱਚ ਬਰਤਰਫ਼ ਕੀਤਾ ਗਿਆ ਹੈ `2026-07-28` | [ਗਾਈਡ](./05-AdvancedTopics/mcp-root-contexts/README.md) | ਉੱਨਤ | 60–120 ਮਿੰਟ |
| 5.5 | ਰੂਟਿੰਗ | MCP ਰੂਟਿੰਗ ਰਣਨੀਤੀਆਂ | [ਗਾਈਡ](./05-AdvancedTopics/mcp-routing/README.md) | ਉੱਨਤ | 60–120 ਮਿੰਟ |
| 5.6 | ਮਾਡਲ ਨੂੰ ਸਿੱਧਾ ਕਾਲ ਕਰੋ | ਲਾਗਤ ਸੀਮਾਵਾਂ ਅਤੇ ਵੱਖਰੀ ਸਹਿਮਤੀ ਨਾਲ ਮਾਡਲ ਪ੍ਰਦਾਤਾ ਤੋਂ ਸਿੱਧਾ ਜਨਰੇਟ ਕਰੋ; ਪੁਰਾਣੇ Sampling ਨੂੰ MCP ਵਿੱਚ ਬਰਤਰਫ਼ ਕੀਤਾ ਗਿਆ ਹੈ `2026-07-28` | [ਗਾਈਡ](./05-AdvancedTopics/mcp-sampling/README.md) | ਉੱਨਤ | 60–120 ਮਿੰਟ |
| 5.7 | ਸਕੇਲਿੰਗ | MCP ਲਾਗੂਕਰਨਾਂ ਨੂੰ ਸਕੇਲ ਕਰੋ | [ਗਾਈਡ](./05-AdvancedTopics/mcp-scaling/README.md) | ਉੱਨਤ | 60–120 ਮਿੰਟ |
| 5.8 | ਸੁਰੱਖਿਆ | ਉੱਨਤ ਸੁਰੱਖਿਆ ਵਿਚਾਰ | [ਗਾਈਡ](./05-AdvancedTopics/mcp-security/README.md) | ਉੱਨਤ | 60–120 ਮਿੰਟ |
| 5.9 | ਵੈੱਬ ਖੋਜ | ਵੈੱਬ ਖੋਜ ਸਮਰੱਥਾਵਾਂ ਲਾਗੂ ਕਰੋ | [ਗਾਈਡ](./05-AdvancedTopics/web-search-mcp/README.md) | ਉੱਨਤ | 60–120 ਮਿੰਟ |
| 5.10 | ਰੀਅਲਟਾਈਮ ਸਟ੍ਰੀਮਿੰਗ | ਰੀਅਲਟਾਈਮ ਸਟ੍ਰੀਮਿੰਗ ਕਾਰਜਕੁਸ਼ਲਤਾ ਬਣਾਓ | [ਗਾਈਡ](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | ਉੱਨਤ | 60–120 ਮਿੰਟ |
| 5.11 | ਰੀਅਲਟਾਈਮ ਖੋਜ | ਰੀਅਲਟਾਈਮ ਖੋਜ ਲਾਗੂ ਕਰੋ | [ਗਾਈਡ](./05-AdvancedTopics/mcp-realtimesearch/README.md) | ਉੱਨਤ | 60–120 ਮਿੰਟ |
| 5.12 | Entra ID ਪ੍ਰਮਾਣੀਕਰਨ | Microsoft Entra ID ਨਾਲ ਪ੍ਰਮਾਣੀਕਰਨ | [ਗਾਈਡ](./05-AdvancedTopics/mcp-security-entra/README.md) | ਦਰਮਿਆਨਾ | 60–120 ਮਿੰਟ |
| 5.13 | Foundry ਏਕੀਕਰਨ | Microsoft Foundry ਨਾਲ ਏਕੀਕ੍ਰਿਤ ਕਰੋ | [ਗਾਈਡ](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | ਉੱਨਤ | 60–120 ਮਿੰਟ |
| 5.14 | ਸੰਦਰਭ ਇੰਜੀਨੀਅਰਿੰਗ | ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਸੰਦਰਭ ਇੰਜੀਨੀਅਰਿੰਗ ਦੀਆਂ ਤਕਨੀਕਾਂ | [ਗਾਈਡ](./05-AdvancedTopics/mcp-contextengineering/README.md) | ਉੱਨਤ | 60–120 ਮਿੰਟ |
| 5.15 | MCP ਕਸਟਮ ਟ੍ਰਾਂਸਪੋਰਟ | ਕਸਟਮ ਟ੍ਰਾਂਸਪੋਰਟ ਲਾਗੂਕਰਨ | [ਗਾਈਡ](./05-AdvancedTopics/mcp-transport/README.md) | ਉੱਨਤ | 60–120 ਮਿੰਟ |
| 5.16 | ਪ੍ਰੋਟੋਕੋਲ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ | ਤਰੱਕੀ ਸੂਚਨਾਵਾਂ, ਰੱਦ ਕਰਨਾ, ਰਿਸੋਰਸ ਟੈਂਪਲੇਟ | [ਗਾਈਡ](./05-AdvancedTopics/mcp-protocol-features/README.md) | ਉੱਨਤ | 60–120 ਮਿੰਟ |
| 5.17 | ਵਿਰੋਧੀ ਬਹੁ-ਏਜੰਟ ਤਰਕ-ਵਿਚਾਰ | ਸਾਂਝੇ MCP ਟੂਲਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਦੋ ਏਜੰਟ ਉਲਟ ਪੱਖਾਂ ਦੀ ਦਲੀਲ ਦਿੰਦੇ ਹਨ, ਜਿਸਦਾ ਮੁਲਾਂਕਣ ਜੱਜ ਏਜੰਟ ਕਰਦਾ ਹੈ | [ਗਾਈਡ](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | ਉੱਨਤ | 60–120 ਮਿੰਟ |
| 5.18 | Foundry Toolbox ਨਾਲ ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ | **ਵਿਕਲਪਿਕ – ਕਲਾਉਡ ਲੋੜੀਂਦਾ.** Foundry toolbox ਵਰਤਣ ਵਾਲਾ Python ਜਾਂ .NET ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ, ਕਾਲਰ-ਪਾਸੇ ਮਨਜ਼ੂਰੀ ਜਾਂਚ, ਵਰਜਨ ਪਿਨਿੰਗ ਅਤੇ ਟੂਲ ਖੋਜ ਸਮੇਤ; Azure ਲੋੜੀਂਦਾ ਹੈ (ਭੁਗਤਾਨਯੋਗ ਸਰੋਤ) | [ਗਾਈਡ](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | ਉੱਨਤ | 60–90 ਮਿੰਟ |
| 5.19 | ਬੀਟਾ ਐਕਸਟੈਂਸ਼ਨ | **ਚੋਣਵਾਂ.** ਜੀਵਨ-ਚੱਕਰ ਦੇ ਪੜਾਅ ਅਨੁਸਾਰ Skills, Server Cards ਅਤੇ Events ਦੀ ਤੁਲਨਾ ਕਰੋ; ਸਥਾਨਕ poll-mode Events ਫਿਕਸਚਰ ਚਲਾਓ | [ਗਾਈਡ](./05-AdvancedTopics/mcp-beta-extensions/README.md) | ਉੱਨਤ | 45–60 ਮਿੰਟ |
| 5.20 | Tasks ਐਕਸਟੈਂਸ਼ਨ | ਵਾਅਦਾ ਨਹੀਂ, ਸਗੋਂ ਟਾਸਕ ਵਾਪਸ ਕਰੋ: ਚੋਣ-ਅਧਾਰਿਤ ਬਣਾਓ, ਪੋਲ ਕਰੋ, ਇਨਪੁੱਟ ਦਿਓ, ਰੱਦ ਕਰੋ ਅਤੇ ਮੁੜ ਚਾਲੂ ਹੋਣ ਤੋਂ ਬਾਅਦ ਜਾਰੀ ਰੱਖੋ (ਬੀਟਾ ਐਕਸਟੈਂਸ਼ਨ); Python, C# | [ਗਾਈਡ](./05-AdvancedTopics/mcp-tasks/README.md) | ਉੱਨਤ | 60–75 ਮਿੰਟ |
| 5.21 | ਗੇਟਵੇ ਨੀਤੀ | ਉਸ ਬੇਨਤੀ ਨੂੰ ਅਧਿਕਾਰਿਤ ਕਰੋ ਜਿਸਨੂੰ ਗੇਟਵੇ ਅਸਲ ਵਿੱਚ ਅੱਗੇ ਭੇਜਦਾ ਹੈ: ਰੂਟਿੰਗ ਅਤੇ `Mcp-Param-*` ਹੈਡਰਾਂ ਦੀ ਬਾਡੀ ਨਾਲ ਤੁਲਨਾ ਕਰੋ, ਟੋਕਨ ਤੋਂ ਅਧਿਕਾਰ ਦਿਓ, ਸਕੋਪ ਵਧਾਓ, W3C ਟ੍ਰੇਸ ਸੰਦਰਭ ਅੱਗੇ ਭੇਜੋ ਅਤੇ ਗੁੰਮ ਹੋਈਆਂ ਲਿਖਤਾਂ ਨੂੰ ਸੁਰੱਖਿਅਤ ਢੰਗ ਨਾਲ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰੋ; Python, TypeScript; ਵਿਕਲਪਿਕ APIM ਨੀਤੀ | [ਗਾਈਡ](./05-AdvancedTopics/mcp-gateway-policy/README.md) | ਉੱਨਤ | 75–90 ਮਿੰਟ |
| 5.22 | ਐਂਟਰਪ੍ਰਾਈਜ਼ ਪ੍ਰਮਾਣੀਕਰਨ (ਚੋਣਵਾਂ) | ਇਹ ਟੋਕਨ ਕਿਸਨੇ ਜਾਰੀ ਕੀਤਾ ਅਤੇ ਕਿਸ ਲਈ? ਯੂਜ਼ਰ ਡੈਲੀਗੇਸ਼ਨ, ਕਲਾਇੰਟ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ (M2M) ਅਤੇ Enterprise-Managed Authorization ID-JAG ਐਕਸਚੇਂਜ ਦੀ ਜਾਰੀਕਰਤਾ ਅਤੇ ਦਰਸ਼ਕ ਅਨੁਸਾਰ ਤੁਲਨਾ ਕਰੋ; ਸਿਰਫ਼ ਸਥਾਨਕ ਜਾਰੀਕਰਤਾ ਵਰਤੋ; Python, TypeScript | [ਗਾਈਡ](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | ਉੱਨਤ | 60–90 ਮਿੰਟ |
| 06 | ਭਾਈਚਾਰਕ ਯੋਗਦਾਨ | MCP ਇਕੋਸਿਸਟਮ ਵਿੱਚ ਯੋਗਦਾਨ ਕਿਵੇਂ ਪਾਉਣਾ ਹੈ | [ਗਾਈਡ](./06-CommunityContributions/README.md) | ਦਰਮਿਆਨਾ | 20–40 ਮਿੰਟ |
| 6.1 | ਖੋਜ ਭਰੋਸੇ ਦੇ ਬਰਾਬਰ ਨਹੀਂ | ਰਜਿਸਟਰੀ ਸੂਚੀ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ, ਟੂਲ ਪਰਿਭਾਸ਼ਾਵਾਂ ਪਿਨ ਕਰੋ ਅਤੇ ਖੋਜ ਨੂੰ ਇਜਾਜ਼ਤ ਤੋਂ ਵੱਖ ਰੱਖੋ | [ਗਾਈਡ](./06-CommunityContributions/discover-vs-trust/README.md) | ਦਰਮਿਆਨਾ | 45–60 ਮਿੰਟ |
| 07 | ਸ਼ੁਰੂਆਤੀ ਅਪਣਾਉਣ ਤੋਂ ਸਿੱਖਿਆ | ਅਸਲ-ਦੁਨੀਆ ਦੇ ਲਾਗੂਕਰਨ ਦੀਆਂ ਕਹਾਣੀਆਂ | [ਗਾਈਡ](./07-LessonsfromEarlyAdoption/README.md) | ਦਰਮਿਆਨਾ | 20–40 ਮਿੰਟ |
| 7.1 | Microsoft MCP ਸਰਵਰ | Microsoft MCP ਸਰਵਰ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਵੇਖੋ | [ਗਾਈਡ](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | ਦਰਮਿਆਨਾ | 20–40 ਮਿੰਟ |
| 08 | MCP ਲਈ ਸਭ ਤੋਂ ਵਧੀਆ ਅਮਲ | ਕਾਰਗੁਜ਼ਾਰੀ, ਖ਼ਰਾਬੀ-ਸਹਿਣਸ਼ੀਲਤਾ, ਲਚਕੀਲਾਪਣ | [ਗਾਈਡ](./08-BestPractices/README.md) | ਦਰਮਿਆਨਾ | 20–40 ਮਿੰਟ |
| 8.1 | ਭਰੋਸੇਯੋਗਤਾ ਸਾਈਡਕਾਰ | ਭਰੋਸੇਯੋਗਤਾ ਦੇ ਪੈਟਰਨ ਵੇਖੋ | [ਗਾਈਡ](./08-BestPractices/reliability-sidecars/README.md) | ਦਰਮਿਆਨਾ | 60–120 ਮਿੰਟ |
| 8.2 | ਟੂਲ ਡਿਜ਼ਾਈਨ | ਅਜਿਹੇ ਟੂਲ ਡਿਜ਼ਾਈਨ ਕਰੋ ਜਿਨ੍ਹਾਂ ਨੂੰ ਮਾਡਲ ਚੁਣ ਸਕੇ ਅਤੇ ਕਲਾਇੰਟ ਭਰੋਸੇਯੋਗ ਮੰਨੇ: ਸੰਰਚਿਤ ਨਤੀਜੇ, ਸਕੀਮਾ ਸੀਮਾਵਾਂ, ਪਿਨ ਕੀਤੀਆਂ ਪਰਿਭਾਸ਼ਾਵਾਂ | [ਗਾਈਡ](./08-BestPractices/tool-design/README.md) | ਦਰਮਿਆਨਾ | 60–90 ਮਿੰਟ |
| 09 | MCP ਕੇਸ ਅਧਿਐਨ | ਅਮਲੀ ਲਾਗੂਕਰਨ ਦੀਆਂ ਉਦਾਹਰਨਾਂ | [ਗਾਈਡ](./09-CaseStudy/README.md) | ਦਰਮਿਆਨਾ | 20–40 ਮਿੰਟ |
| 9.1 | ਦਸਤਾਵੇਜ਼ੀਕਰਨ MCP ਕੇਸ ਅਧਿਐਨ | ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਸਰਵਰ ਦਾ ਦ੍ਰਿਸ਼ ਵੇਖੋ | [ਗਾਈਡ](./09-CaseStudy/docs-mcp/README.md) | ਦਰਮਿਆਨਾ | 45–90 ਮਿੰਟ |
| 10 | ਹੱਥ-ਅਜ਼ਮਾਈ ਵਰਕਸ਼ਾਪ | Microsoft Foundry Toolkit ਨਾਲ MCP ਸਰਵਰ ਬਣਾਉਣਾ | [ਵਰਕਸ਼ਾਪ](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | ਦਰਮਿਆਨਾ | ਨੈਵੀਗੇਸ਼ਨ |
| 10.1 | ਮਾਡਲ ਅਤੇ ਏਜੰਟ | ਮਾਡਲ ਅਤੇ ਏਜੰਟ ਵੇਖੋ | [ਲੈਬ 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | ਦਰਮਿਆਨਾ | 45–90 ਮਿੰਟ |
| 10.2 | ਬ੍ਰਾਊਜ਼ਰ ਏਜੰਟ | ਬ੍ਰਾਊਜ਼ਰ ਏਜੰਟ ਕਨੈਕਟ ਕਰੋ | [ਲੈਬ 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | ਦਰਮਿਆਨਾ | 45–90 ਮਿੰਟ |
| 10.3 | ਮੌਸਮ ਸਰਵਰ | ਮੌਸਮ ਸਰਵਰ ਬਣਾਓ | [ਲੈਬ 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | ਦਰਮਿਆਨਾ | 45–90 ਮਿੰਟ |
| 10.4 | ਵਿਕਾਸ ਕਾਰਜ-ਪ੍ਰਵਾਹ | Git ਅਤੇ ਐਡੀਟਰ ਦੇ ਕਾਰਜ-ਪ੍ਰਵਾਹ ਨੂੰ ਸਵੈਚਾਲਿਤ ਕਰੋ | [ਲੈਬ 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | ਦਰਮਿਆਨਾ | 45–90 ਮਿੰਟ |
| 11 | MCP ਸਰਵਰ ਡੇਟਾਬੇਸ ਏਕੀਕਰਨ | PostgreSQL ਏਕੀਕਰਨ ਲਈ 13 ਲੈਬਾਂ ਵਾਲਾ ਵਿਆਪਕ ਹੱਥ-ਅਜ਼ਮਾਈ ਸਿੱਖਣ ਮਾਰਗ | [ਲੈਬਾਂ](./11-MCPServerHandsOnLabs/README.md) | ਉੱਨਤ | ਨੈਵੀਗੇਸ਼ਨ |
| 11.1 | ਜਾਣ-ਪਛਾਣ | ਡੇਟਾਬੇਸ ਏਕੀਕਰਨ ਅਤੇ ਰਿਟੇਲ ਐਨਾਲਿਟਿਕਸ ਵਰਤੋਂ-ਮਾਮਲੇ ਨਾਲ MCP ਦੀ ਸੰਖੇਪ ਜਾਣਕਾਰੀ | [ਲੈਬ 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | ਉੱਨਤ | ਹਰ ਇੱਕ 45–90 ਮਿੰਟ |
| 11.2 | ਕੋਰ ਆਰਕੀਟੈਕਚਰ | MCP ਸਰਵਰ ਆਰਕੀਟੈਕਚਰ, ਡੇਟਾਬੇਸ ਪਰਤਾਂ ਅਤੇ ਸੁਰੱਖਿਆ ਪੈਟਰਨਾਂ ਨੂੰ ਸਮਝਣਾ | [ਲੈਬ 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | ਉੱਨਤ | ਹਰ ਇੱਕ 45–90 ਮਿੰਟ |
| 11.3 | ਸੁਰੱਖਿਆ ਅਤੇ ਬਹੁ-ਕਿਰਾਏਦਾਰੀ | Row Level Security, ਪ੍ਰਮਾਣੀਕਰਨ ਅਤੇ ਬਹੁ-ਕਿਰਾਏਦਾਰ ਡੇਟਾ ਪਹੁੰਚ | [ਲੈਬ 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | ਉੱਨਤ | ਹਰ ਇੱਕ 45–90 ਮਿੰਟ |
| 11.4 | ਵਾਤਾਵਰਣ ਸੈੱਟਅੱਪ | ਵਿਕਾਸ ਵਾਤਾਵਰਣ, Docker ਅਤੇ Azure ਸਰੋਤ ਸੈੱਟ ਅੱਪ ਕਰਨਾ | [ਲੈਬ 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | ਉੱਨਤ | ਹਰ ਇੱਕ 45–90 ਮਿੰਟ |
| 11.5 | ਡੇਟਾਬੇਸ ਡਿਜ਼ਾਈਨ | PostgreSQL ਸੈੱਟਅੱਪ, ਰਿਟੇਲ ਸਕੀਮਾ ਡਿਜ਼ਾਈਨ ਅਤੇ ਨਮੂਨਾ ਡੇਟਾ | [ਲੈਬ 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | ਉੱਨਤ | ਹਰ ਇੱਕ 45–90 ਮਿੰਟ |
| 11.6 | MCP ਸਰਵਰ ਲਾਗੂਕਰਨ | ਡੇਟਾਬੇਸ ਏਕੀਕਰਨ ਨਾਲ ਸਰਵਰ ਬਣਾਉਣਾ | [ਲੈਬ 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | ਉੱਨਤ | ਹਰ ਇੱਕ 45–90 ਮਿੰਟ |
| 11.7 | ਟੂਲ ਵਿਕਾਸ | ਡੇਟਾਬੇਸ ਪੁੱਛਗਿੱਛ ਟੂਲ ਅਤੇ ਸਕੀਮਾ ਇੰਟ੍ਰੋਸਪੈਕਸ਼ਨ ਬਣਾਉਣਾ | [ਲੈਬ 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | ਉੱਨਤ | ਹਰ ਇੱਕ 45–90 ਮਿੰਟ |
| 11.8 | ਸੈਮੈਂਟਿਕ ਖੋਜ | Azure OpenAI ਅਤੇ pgvector ਨਾਲ ਵੈਕਟਰ ਐਮਬੈਡਿੰਗ ਲਾਗੂ ਕਰਨਾ | [ਲੈਬ 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | ਉੱਨਤ | ਹਰ ਇੱਕ 45–90 ਮਿੰਟ |
| 11.9 | ਟੈਸਟਿੰਗ ਅਤੇ ਡੀਬੱਗਿੰਗ | ਟੈਸਟਿੰਗ ਰਣਨੀਤੀਆਂ, ਡੀਬੱਗਿੰਗ ਟੂਲ ਅਤੇ ਪੁਸ਼ਟੀਕਰਨ ਦੇ ਤਰੀਕੇ | [ਲੈਬ 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | ਉੱਨਤ | ਹਰ ਇੱਕ 45–90 ਮਿੰਟ |
| 11.10 | VS Code ਏਕੀਕਰਨ | VS Code MCP ਏਕੀਕਰਨ ਅਤੇ AI Chat ਦੀ ਵਰਤੋਂ ਸੰਰਚਿਤ ਕਰਨਾ | [ਲੈਬ 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | ਉੱਨਤ | ਹਰ ਇੱਕ 45–90 ਮਿੰਟ |
| 11.11 | ਤਾਇਨਾਤੀ ਰਣਨੀਤੀਆਂ | Docker ਤਾਇਨਾਤੀ, Azure Container Apps ਅਤੇ ਸਕੇਲਿੰਗ ਬਾਰੇ ਵਿਚਾਰ | [ਲੈਬ 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | ਉੱਨਤ | ਹਰ ਇੱਕ 45–90 ਮਿੰਟ |
| 11.11a | ਦੋ ਅਸਲ ਰੈਪਲਿਕਾਵਾਂ | **ਚੋਣਵਾਂ.** ਸਾਂਝੇ ਸਟੋਰ ਨਾਲ ਦੋ ਰੈਪਲਿਕਾ ਪ੍ਰਕਿਰਿਆਵਾਂ 'ਤੇ ਇੱਕੋ ਕਾਲ ਚਲਾਓ, ਇੱਕ ਨੂੰ ਰੀਸਾਈਕਲ ਕਰੋ, ਸੁਰੱਖਿਅਤ ਢੰਗ ਨਾਲ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰੋ ਅਤੇ ਟ੍ਰੇਸ ਜੋੜੋ; ਬਜਟ-ਸੀਮਿਤ Azure ਟੈਂਪਲੇਟ ਵਿਕਲਪਿਕ | [ਗਾਈਡ](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | ਉੱਨਤ | 45–60 ਮਿੰਟ |
| 11.12 | ਨਿਗਰਾਨੀ | Application Insights, ਲੌਗਿੰਗ, ਕਾਰਗੁਜ਼ਾਰੀ ਨਿਗਰਾਨੀ | [ਲੈਬ 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | ਉੱਨਤ | ਹਰ ਇੱਕ 45–90 ਮਿੰਟ |
| 11.13 | ਸਭ ਤੋਂ ਵਧੀਆ ਅਮਲ | ਕਾਰਗੁਜ਼ਾਰੀ ਅਨੁਕੂਲਨ, ਸੁਰੱਖਿਆ ਮਜ਼ਬੂਤੀ ਅਤੇ ਉਤਪਾਦਨ ਲਈ ਸੁਝਾਅ | [ਲੈਬ 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | ਉੱਨਤ | ਹਰ ਇੱਕ 45–90 ਮਿੰਟ |
| 12 | ਟੂਲਿੰਗ | MCP ਸਰਵਰਾਂ ਨੂੰ ਹੋਸਟ ਐਪਲੀਕੇਸ਼ਨਾਂ ਨਾਲ ਕਨੈਕਟ ਕਰੋ | [ਗਾਈਡ](./12-tooling/README.md) | ਦਰਮਿਆਨਾ | 20–40 ਮਿੰਟ |
| 12.1 | Copilot ਐਪ | Copilot ਐਪ ਵਿੱਚ MCP ਸਰਵਰ ਵਰਤੋ | [ਗਾਈਡ](./12-tooling/01-copilot-app/README.md) | ਦਰਮਿਆਨਾ | 45–90 ਮਿੰਟ |

## ਨਮੂਨਾ ਕੋਡ ਪ੍ਰੋਜੈਕਟ

ਸ਼ੁਰੂ ਕਰਨ ਲਈ ਕੈਲਕੁਲੇਟਰ ਨਮੂਨਾ ਚੁਣੋ, ਫਿਰ ਅਮਲੀ ਲਾਗੂਕਰਨ ਵੇਖੋ।

### ਬੁਨਿਆਦੀ MCP ਕੈਲਕੁਲੇਟਰ ਨਮੂਨੇ

| ਭਾਸ਼ਾ | ਵੇਰਵਾ | ਲਿੰਕ |
|----------|-------------|------|
| C# | MCP ਸਰਵਰ ਉਦਾਹਰਨ | [ਕੋਡ ਵੇਖੋ](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP ਕੈਲਕੁਲੇਟਰ | [ਕੋਡ ਵੇਖੋ](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP ਡੈਮੋ | [ਕੋਡ ਵੇਖੋ](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP ਸਰਵਰ | [ਕੋਡ ਵੇਖੋ](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP ਉਦਾਹਰਨ | [ਕੋਡ ਵੇਖੋ](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP ਉਦਾਹਰਨ | [ਕੋਡ ਵੇਖੋ](./03-GettingStarted/samples/rust/README.md) |

### ਉੱਨਤ MCP ਲਾਗੂਕਰਨ

| ਭਾਸ਼ਾ | ਵੇਰਵਾ | ਲਿੰਕ |
|----------|-------------|------|
| C# | ਉੱਨਤ ਨਮੂਨਾ | [ਕੋਡ ਵੇਖੋ](./04-PracticalImplementation/samples/csharp/README.md) |
| Java with Spring | ਕੰਟੇਨਰ ਐਪ ਦੀ ਉਦਾਹਰਨ | [ਕੋਡ ਵੇਖੋ](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | ਉੱਨਤ ਨਮੂਨਾ | [ਕੋਡ ਵੇਖੋ](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | ਜਟਿਲ ਲਾਗੂਕਰਨ | [ਕੋਡ ਵੇਖੋ](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | ਕੰਟੇਨਰ ਨਮੂਨਾ | [ਕੋਡ ਵੇਖੋ](./04-PracticalImplementation/samples/typescript/README.md) |

## ਜ਼ਰੂਰੀ ਪਿਛੋਕੜ

MCP ਇੱਕ ਪ੍ਰੋਟੋਕੋਲ ਹੈ: ਜਾਣਕਾਰੀ ਦੇ ਆਦਾਨ-ਪ੍ਰਦਾਨ ਲਈ ਸਾਂਝੇ ਨਿਯਮਾਂ ਦਾ ਸਮੂਹ। ਇੱਕ MCP **ਹੋਸਟ** ਉਹ ਐਪਲੀਕੇਸ਼ਨ ਹੁੰਦੀ ਹੈ ਜੋ ਮਾਡਲ ਨਾਲ ਸੰਚਾਰ ਦਾ ਪ੍ਰਬੰਧ ਕਰਦੀ ਹੈ ਅਤੇ ਹਰ MCP ਲਈ ਇੱਕ MCP **ਕਲਾਇੰਟ** ਬਣਾਉਂਦੀ ਹੈ। ਹਰ MCP **ਸਰਵਰ** ਨਾਲ ਜੁੜਦੀ ਹੈ। ਹਰ ਕਲਾਇੰਟ ਸਿਰਫ਼ ਇੱਕ ਸਰਵਰ ਨਾਲ ਸੰਚਾਰ ਕਰਦਾ ਹੈ। ਸਰਵਰ ਟੂਲਾਂ, ਸਰੋਤਾਂ ਅਤੇ ਪ੍ਰੌਂਪਟਾਂ ਵਰਗੀਆਂ ਸਮਰੱਥਾਵਾਂ ਉਪਲਬਧ ਕਰਾਉਂਦੇ ਹਨ। ਮਾਡਲ ਖੁਦ MCP ਕਲਾਇੰਟ ਨਹੀਂ ਹੁੰਦਾ।

## ਮਦਦ ਅਤੇ ਸਰੋਤ

- ਵਿਜ਼ੂਅਲ ਨਕਸ਼ੇ ਅਤੇ ਸਿੱਖਣ ਦੇ ਸੁਝਾਏ ਰਸਤੇ ਲਈ [ਅਧਿਐਨ ਗਾਈਡ](./study_guide.md) ਦੀ ਵਰਤੋਂ ਕਰੋ, ਅਣਜਾਣ ਸ਼ਬਦਾਂ ਲਈ [ਸ਼ਬਦਾਵਲੀ](./00-Introduction/glossary.md) ਅਤੇ ਪਾਠਕ੍ਰਮ ਦੇ ਅੱਪਡੇਟਾਂ ਲਈ [ਬਦਲਾਅ-ਸੂਚੀ](./changelog.md) ਵੇਖੋ।
- MCP ਬਾਰੇ ਚਰਚਾ ਕਰਨ ਲਈ [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) ਨਾਲ ਜੁੜੋ, ਜਾਂ ਉਤਪਾਦ ਬਾਰੇ ਸੁਝਾਅ ਅਤੇ ਗ਼ਲਤੀਆਂ ਸਾਂਝੀਆਂ ਕਰਨ ਲਈ [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum) ’ਤੇ ਜਾਓ।
- MCP [ਦਸਤਾਵੇਜ਼](https://modelcontextprotocol.io/) ਅਤੇ [MCP ਭਾਈਚਾਰੇ](https://modelcontextprotocol.io/community/communication).

### ਬਹੁ-ਭਾਸ਼ਾਈ ਸਹਾਇਤਾ

#### ਅਨੁਵਾਦਾਂ ਦਾ ਪ੍ਰਬੰਧਨ [Co-op Translator ਰਾਹੀਂ](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[ਅਰਬੀ](../ar/README.md) | [ਬੰਗਾਲੀ](../bn/README.md) | [ਬੁਲਗਾਰੀਆਈ](../bg/README.md) | [ਬਰਮੀ (ਮਿਆਂਮਾਰ)](../my/README.md) | [ਚੀਨੀ (ਸਰਲ)](../zh-CN/README.md) | [ਚੀਨੀ (ਰਵਾਇਤੀ, ਹਾਂਗਕਾਂਗ)](../zh-HK/README.md) | [ਚੀਨੀ (ਰਵਾਇਤੀ, ਮਕਾਉ)](../zh-MO/README.md) | [ਚੀਨੀ (ਰਵਾਇਤੀ, ਤਾਈਵਾਨ)](../zh-TW/README.md) | [ਕਰੋਏਸ਼ੀਆਈ](../hr/README.md) | [ਚੈੱਕ](../cs/README.md) | [ਡੈਨਿਸ਼](../da/README.md) | [ਡੱਚ](../nl/README.md) | [ਇਸਟੋਨੀਆਈ](../et/README.md) | [ਫਿਨਿਸ਼](../fi/README.md) | [ਫ਼ਰਾਂਸੀਸੀ](../fr/README.md) | [ਜਰਮਨ](../de/README.md) | [ਯੂਨਾਨੀ](../el/README.md) | [ਇਬਰਾਨੀ](../he/README.md) | [ਹਿੰਦੀ](../hi/README.md) | [ਹੰਗਰੀਆਈ](../hu/README.md) | [ਇੰਡੋਨੇਸ਼ੀਆਈ](../id/README.md) | [ਇਤਾਲਵੀ](../it/README.md) | [ਜਪਾਨੀ](../ja/README.md) | [ਕੰਨੜ](../kn/README.md) | [ਖਮੇਰ](../km/README.md) | [ਕੋਰੀਆਈ](../ko/README.md) | [ਲਿਥੁਆਨੀਆਈ](../lt/README.md) | [ਮਲਯ](../ms/README.md) | [ਮਲਿਆਲਮ](../ml/README.md) | [ਮਰਾਠੀ](../mr/README.md) | [ਨੇਪਾਲੀ](../ne/README.md) | [ਨਾਈਜੀਰੀਅਨ ਪਿਜਿਨ](../pcm/README.md) | [ਨਾਰਵੇਜੀਆਈ](../no/README.md) | [ਫ਼ਾਰਸੀ (ਫ਼ਾਰਸੀ)](../fa/README.md) | [ਪੋਲਿਸ਼](../pl/README.md) | [ਪੁਰਤਗਾਲੀ (ਬ੍ਰਾਜ਼ੀਲ)](../pt-BR/README.md) | [ਪੁਰਤਗਾਲੀ (ਪੁਰਤਗਾਲ)](../pt-PT/README.md) | [ਪੰਜਾਬੀ (ਗੁਰਮੁਖੀ)](./README.md) | [ਰੋਮਾਨੀਆਈ](../ro/README.md) | [ਰੂਸੀ](../ru/README.md) | [ਸਰਬੀਆਈ (ਸਿਰਿਲਿਕ)](../sr/README.md) | [ਸਲੋਵਾਕ](../sk/README.md) | [ਸਲੋਵੇਨੀਆਈ](../sl/README.md) | [ਸਪੇਨੀ](../es/README.md) | [ਸਵਾਹਿਲੀ](../sw/README.md) | [ਸਵੀਡਿਸ਼](../sv/README.md) | [ਟੈਗਾਲੋਗ (ਫ਼ਿਲੀਪੀਨੋ)](../tl/README.md) | [ਤਮਿਲ](../ta/README.md) | [ਤੇਲਗੂ](../te/README.md) | [ਥਾਈ](../th/README.md) | [ਤੁਰਕੀ](../tr/README.md) | [ਯੂਕਰੇਨੀਆਈ](../uk/README.md) | [ਉਰਦੂ](../ur/README.md) | [ਵੀਅਤਨਾਮੀ](../vi/README.md)

> **ਸਥਾਨਕ ਤੌਰ ’ਤੇ ਕਲੋਨ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹੋ??**
>
> ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ 50 ਤੋਂ ਵੱਧ ਭਾਸ਼ਾਵਾਂ ਦੇ ਅਨੁਵਾਦ ਸ਼ਾਮਲ ਹਨ, ਜਿਸ ਨਾਲ ਡਾਊਨਲੋਡ ਦਾ ਆਕਾਰ ਕਾਫ਼ੀ ਵੱਧ ਜਾਂਦਾ ਹੈ। ਅਨੁਵਾਦਾਂ ਤੋਂ ਬਿਨਾਂ ਕਲੋਨ ਕਰਨ ਲਈ sparse checkout ਵਰਤੋ:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> ਇਸ ਨਾਲ ਤੁਹਾਨੂੰ ਕੋਰਸ ਪੂਰਾ ਕਰਨ ਲਈ ਲੋੜੀਂਦੀ ਹਰ ਚੀਜ਼ ਬਹੁਤ ਤੇਜ਼ੀ ਨਾਲ ਡਾਊਨਲੋਡ ਹੋ ਜਾਵੇਗੀ।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 ਸਿੱਖਣ ਵਾਲੇ ਭਾਈਚਾਰੇ ਵਿੱਚ ਯੋਗਦਾਨ

ਤੁਹਾਡੇ ਵਰਗੇ ਸਿੱਖਣ ਵਾਲਿਆਂ ਦੇ ਯੋਗਦਾਨ ਨਾਲ ਇਹ ਪਾਠਕ੍ਰਮ ਹੋਰ ਮਜ਼ਬੂਤ ਬਣਦਾ ਹੈ! ਭਾਵੇਂ ਤੁਸੀਂ ਕੋਈ ਟਾਈਪੋ ਠੀਕ ਕਰ ਰਹੇ ਹੋਵੋ, ਹੋਰ ਸਪਸ਼ਟ ਵਿਆਖਿਆ ਦਾ ਸੁਝਾਅ ਦੇ ਰਹੇ ਹੋਵੋ ਜਾਂ ਨਵੀਂ ਉਦਾਹਰਨ ਜੋੜ ਰਹੇ ਹੋਵੋ, ਤੁਹਾਡਾ ਯੋਗਦਾਨ ਹੋਰ ਨਵੇਂ ਸਿੱਖਣ ਵਾਲਿਆਂ ਨੂੰ ਕਾਮਯਾਬ ਹੋਣ ਵਿੱਚ ਮਦਦ ਕਰਦਾ ਹੈ।

Microsoft Valued Professional ਦਾ ਧੰਨਵਾਦ [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) ਕੋਡ ਨਮੂਨੇ ਦੇਣ ਲਈ।

ਯੋਗਦਾਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਸੁਆਗਤਯੋਗ ਅਤੇ ਸਹਾਇਕ ਬਣਾਉਣ ਲਈ ਤਿਆਰ ਕੀਤਾ ਗਿਆ ਹੈ। ਜ਼ਿਆਦਾਤਰ ਯੋਗਦਾਨਾਂ ਲਈ Contributor License Agreement (CLA)ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ, ਪਰ ਸਵੈਚਾਲਿਤ ਟੂਲ ਤੁਹਾਨੂੰ ਇਸ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਆਸਾਨੀ ਨਾਲ ਰਾਹ ਦਿਖਾਉਣਗੇ।

## 📜 ਓਪਨ-ਸੋਰਸ ਸਿੱਖਿਆ

ਇਹ ਪੂਰਾ ਪਾਠਕ੍ਰਮ MIT [ਲਾਇਸੰਸ](../../LICENSE)ਅਧੀਨ ਉਪਲਬਧ ਹੈ, ਜਿਸਦਾ ਮਤਲਬ ਹੈ ਕਿ ਤੁਸੀਂ ਇਸਨੂੰ ਖੁੱਲ੍ਹੇ ਤੌਰ ’ਤੇ ਵਰਤ, ਸੋਧ ਅਤੇ ਸਾਂਝਾ ਕਰ ਸਕਦੇ ਹੋ। ਇਹ ਹਰ ਥਾਂ ਦੇ ਡਿਵੈਲਪਰਾਂ ਲਈ MCP ਗਿਆਨ ਪਹੁੰਚਯੋਗ ਬਣਾਉਣ ਦੇ ਸਾਡੇ ਮਿਸ਼ਨ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ।
## 🤝 ਯੋਗਦਾਨ ਦੇ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼

ਇਹ ਪ੍ਰੋਜੈਕਟ ਯੋਗਦਾਨਾਂ ਅਤੇ ਸੁਝਾਵਾਂ ਦਾ ਸੁਆਗਤ ਕਰਦਾ ਹੈ। ਜ਼ਿਆਦਾਤਰ ਯੋਗਦਾਨਾਂ ਲਈ ਤੁਹਾਨੂੰ
Contributor License Agreement (CLA) ਨਾਲ ਸਹਿਮਤ ਹੋਣਾ ਪਵੇਗਾ, ਜਿਸ ਵਿੱਚ ਤੁਸੀਂ ਘੋਸ਼ਣਾ ਕਰਦੇ ਹੋ ਕਿ ਤੁਹਾਨੂੰ ਆਪਣੇ ਯੋਗਦਾਨ ਦੀ ਵਰਤੋਂ ਦੇ ਅਧਿਕਾਰ ਸਾਨੂੰ ਦੇਣ ਦਾ ਹੱਕ ਹੈ ਅਤੇ ਤੁਸੀਂ ਅਸਲ ਵਿੱਚ ਇਹ ਅਧਿਕਾਰ ਦਿੰਦੇ ਹੋ
। ਵੇਰਵਿਆਂ ਲਈ ਇੱਥੇ ਜਾਓ <https://cla.opensource.microsoft.com>.

ਜਦੋਂ ਤੁਸੀਂ ਪੁੱਲ ਰਿਕਵੈਸਟ ਸਪੁਰਦ ਕਰਦੇ ਹੋ, ਤਾਂ CLA ਬੌਟ ਆਪਣੇ ਆਪ ਪਤਾ ਲਗਾਏਗਾ ਕਿ ਕੀ ਤੁਹਾਨੂੰ
CLA ਦੇਣਾ ਲੋੜੀਂਦਾ ਹੈ ਅਤੇ PR ਨੂੰ ਉਚਿਤ ਤਰੀਕੇ ਨਾਲ ਚਿੰਨ੍ਹਿਤ ਕਰੇਗਾ (ਜਿਵੇਂ ਕਿ ਸਥਿਤੀ ਜਾਂਚ, ਟਿੱਪਣੀ)। ਬੱਸ
ਬੌਟ ਵੱਲੋਂ ਦਿੱਤੀਆਂ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ। ਸਾਡੇ CLA ਦੀ ਵਰਤੋਂ ਕਰਨ ਵਾਲੇ ਸਾਰੇ ਰਿਪੋਜ਼ ਲਈ ਤੁਹਾਨੂੰ ਇਹ ਸਿਰਫ਼ ਇੱਕ ਵਾਰ ਕਰਨਾ ਪਵੇਗਾ।

ਇਸ ਪ੍ਰੋਜੈਕਟ ਨੇ [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/).
ਨੂੰ ਅਪਣਾਇਆ ਹੈ। ਹੋਰ ਜਾਣਕਾਰੀ ਲਈ ਵੇਖੋ [Code of Conduct FAQ](https://opensource.microsoft.com/codeofconduct/faq/) ਜਾਂ
ਸੰਪਰਕ ਕਰੋ [opencode@microsoft.com](mailto:opencode@microsoft.com) ਹੋਰ ਸਵਾਲਾਂ ਜਾਂ ਟਿੱਪਣੀਆਂ ਲਈ।

---

*ਕੀ ਤੁਸੀਂ ਆਪਣਾ MCP ਸਫ਼ਰ ਸ਼ੁਰੂ ਕਰਨ ਲਈ ਤਿਆਰ ਹੋ? ਇੱਥੋਂ ਸ਼ੁਰੂ ਕਰੋ [ਮੋਡੀਊਲ 00 - MCP ਨਾਲ ਜਾਣ-ਪਛਾਣ](./00-Introduction/README.md) ਅਤੇ Model Context Protocol ਵਿਕਾਸ ਦੀ ਦੁਨੀਆ ਵਿੱਚ ਆਪਣੇ ਪਹਿਲੇ ਕਦਮ ਚੁੱਕੋ!*



## 🎒 ਹੋਰ ਕੋਰਸ
ਸਾਡੀ ਟੀਮ ਹੋਰ ਕੋਰਸ ਵੀ ਤਿਆਰ ਕਰਦੀ ਹੈ! ਇਹ ਵੇਖੋ:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / ਏਜੰਟ
[![ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ AI ਏਜੰਟ](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### ਜਨਰੇਟਿਵ AI ਲੜੀ
[![ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ ਜਨਰੇਟਿਵ AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ਜਨਰੇਟਿਵ AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![ਜਨਰੇਟਿਵ AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![ਜਨਰੇਟਿਵ AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### ਬੁਨਿਆਦੀ ਸਿੱਖਿਆ
[![ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ ਡਾਟਾ ਸਾਇੰਸ](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ ਸਾਈਬਰ ਸੁਰੱਖਿਆ](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ ਵੈੱਬ ਵਿਕਾਸ](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ XR ਵਿਕਾਸ](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot ਲੜੀ
[![AI ਨਾਲ ਜੋੜੀ ਪ੍ਰੋਗਰਾਮਿੰਗ ਲਈ Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C ਲਈ Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot ਐਡਵੈਂਚਰ](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->