# Skills, Server Cards ਅਤੇ Events ਦੀ ਤੁਲਨਾ

> ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards ਅਤੇ Events ਅਧਿਕਾਰਕ MCP ਐਕਸਟੈਂਸ਼ਨ ਹਨ। ਇਹ ਤਿੰਨੇ
ਵਿੱਚ **ਬੀਟਾ**: "ਅਸਲ ਵਰਤੋਂ ਦਾ ਸਵਾਗਤ ਹੈ। ਤੋੜ-ਫੋੜ ਵਾਲੀਆਂ ਤਬਦੀਲੀਆਂ ਦਰਜ ਕੀਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ।” ਹਰ ਇੱਕ
ਨੂੰ ਅਕਸਰ ਉਸ ਚੀਜ਼ ਵਜੋਂ ਸਮਝ ਬੈਠਣਾ ਆਸਾਨ ਹੈ ਜੋ ਇਹ ਹੈ ਨਹੀਂ, ਅਤੇ ਇਨ੍ਹਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ ਕੁਝ ਵੀ ਕਰਨ ਦੀ ਇਜਾਜ਼ਤ
ਨਹੀਂ ਦਿੰਦਾ। ਇਹ ਪੰਨਾ ਦੱਸਦਾ ਹੈ ਕਿ ਹਰ ਇੱਕ ਕਿਹੜੀ ਚੀਜ਼ ਨੂੰ ਮਿਆਰੀ ਬਣਾਉਂਦਾ ਹੈ, ਇਸ ਦਾ ਪ੍ਰਵਾਹ
ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ ਅਤੇ ਇਹ ਕੀ ਸਾਬਤ ਨਹੀਂ ਕਰਦਾ।

ਇੱਕ ਹੋਟਲ ਦੀ ਕਲਪਨਾ ਕਰੋ। Skill ਇੱਕ ਛਪੀ ਹੋਈ ਕਾਰਵਾਈ-ਵਿਧੀ ਹੈ ਜੋ ਰਿਸੈਪਸ਼ਨ ਤੁਹਾਨੂੰ
ਦਿੰਦਾ ਹੈ, ਜਿਸ ਉੱਤੇ ਉਸ ਡੈਸਕ ਦੀ ਮੋਹਰ ਲੱਗੀ ਹੁੰਦੀ ਹੈ ਜਿਸ ਨੇ ਇਹ ਤੁਹਾਨੂੰ ਦਿੱਤੀ। Server Card ਸਾਹਮਣੇ
ਲੱਗਾ ਬੋਰਡ ਹੈ। Event ਉਹ ਫ਼ੋਨ ਕਾਲ ਹੈ ਜੋ ਪਾਰਸਲ ਆਉਣ 'ਤੇ ਡੈਸਕ ਤੁਹਾਡੇ ਕਮਰੇ ਵਿੱਚ ਕਰਦਾ ਹੈ। ਤੁਸੀਂ
ਕਾਰਵਾਈ-ਵਿਧੀ ਅਪਣਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਇਸਨੂੰ ਪੜ੍ਹੋਗੇ, ਬੋਰਡ ਨੂੰ ਡੈਸਕ 'ਤੇ ਮੌਜੂਦ ਵਿਅਕਤੀ ਨਾਲ ਮਿਲਾ ਕੇ ਜਾਂਚੋਗੇ,
ਅਤੇ ਫਿਰ ਵੀ ਖ਼ੁਦ ਫ਼ੈਸਲਾ ਕਰੋਗੇ ਕਿ ਪਾਰਸਲ ਲੈਣ ਲਈ ਹੇਠਾਂ ਜਾਣਾ ਹੈ ਜਾਂ ਨਹੀਂ।

ਐਕਸਟੈਂਸ਼ਨ ਮੂਲ ਰੂਪ ਵਿੱਚ ਬੰਦ ਹੁੰਦੇ ਹਨ। ਇੱਕ ਸਰਵਰ ਕਿਸੇ ਐਕਸਟੈਂਸ਼ਨ ਦਾ ਇਸ਼ਤਿਹਾਰ
`server/discover`ਵਿੱਚ ਦਿੰਦਾ ਹੈ, ਅਤੇ ਕਲਾਇੰਟ ਇਸਨੂੰ ਸਿਰਫ਼ ਉਦੋਂ ਵਰਤਦਾ ਹੈ ਜਦੋਂ ਇਹ ਇਸਨੂੰ ਚਾਲੂ ਕਰੇ ਅਤੇ ਉਹ
ਇਸ਼ਤਿਹਾਰ ਵੇਖੇ। ਇਸ ਲੈਬ ਵਿੱਚ ਪਿੰਨ ਕੀਤਾ Python SDK, `mcp==2.3.0`ਵਿੱਚ ਤਿੰਨਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਲਈ ਵੀ
ਬਿਲਟ-ਇਨ ਸਮਰਥਨ ਨਹੀਂ ਹੈ: ਇਸਦੇ ਸਰੋਤ ਦੀ ਖੋਜ ਕਰਨ 'ਤੇ ਕੋਈ `skills/list`,
`skills/get`, `events/list`, `events/poll`ਜਾਂ `server-card`ਨਹੀਂ ਮਿਲਦਾ। ਇਸੇ ਲਈ
ਇਸ ਪੰਨੇ ਦਾ ਇਕੱਲਾ ਚਲਾਉਣਯੋਗ ਹਿੱਸਾ Server Card ਦਾ ਵਿਕਲਪੀ ਅਭਿਆਸ ਹੈ, ਜਿਸਨੂੰ ਲੈਬ
ਹੱਥੀਂ ਲਾਗੂ ਕਰਦੀ ਹੈ।

## ਇੱਕ ਨਜ਼ਰ ਵਿੱਚ

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **ਐਕਸਟੈਂਸ਼ਨ** | `io.modelcontextprotocol/skills` | MCP Server Card, ਮੀਡੀਆ ਕਿਸਮ `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **ਪੜਾਅ** | ਬੀਟਾ, ਅੰਤਿਮ ਥਾਂ ਹਾਲੇ ਦੱਸੀ ਨਹੀਂ ਗਈ | ਬੀਟਾ, ਅੰਤਿਮ ਥਾਂ ਹਾਲੇ ਦੱਸੀ ਨਹੀਂ ਗਈ | ਬੀਟਾ, ਅੰਤਿਮ ਥਾਂ ਹਾਲੇ ਦੱਸੀ ਨਹੀਂ ਗਈ |
| **ਐਕਸਟੈਂਸ਼ਨਾਂ ਦੇ ਓਵਰਵਿਊ ਵਿੱਚ ਬੀਟਾ ਲੇਬਲ, ਜਦੋਂ ਤੋਂ** | 2026-10-29 (ਨਿਰਧਾਰਨ ਵੀ ਉਸ ਦਿਨ `specification/beta/` ਉੱਥੇ ਪਹੁੰਚਿਆ) | 2026-10-29 | 2026-11-20 (ਨਿਰਧਾਰਨ ਨੂੰ 2026-11-19 ਨੂੰ ਬੀਟਾ ਪੜਾਅ ਵਿੱਚ ਸ਼ਾਮਲ ਕੀਤਾ ਗਿਆ) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), ਅੰਤਿਮ। ਖੋਲ੍ਹਿਆ 2026-04-23 ਨੂੰ, ਮਿਲਾਇਆ 2026-09-13 ਨੂੰ। | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), ਅੰਤਿਮ। ਖੋਲ੍ਹਿਆ 2026-01-21 ਨੂੰ, ਮਿਲਾਇਆ 2026-10-06 ਨੂੰ। | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), ਅੰਤਿਮ। ਖੋਲ੍ਹਿਆ 2026-10-05 ਨੂੰ, ਮਿਲਾਇਆ 2026-11-19 ਨੂੰ। |
| **ਇਹ ਕੀ ਮਿਆਰੀ ਬਣਾਉਂਦਾ ਹੈ** | MCP ਰਾਹੀਂ Agent Skills ਦੀ ਸੇਵਾ ਦੇਣਾ: `skills/list`, `skills/get`, ਵਿਕਲਪੀ `resources/directory/read`, ਅਤੇ frontmatter ਵਾਲੀ ਇੱਕ skill ਐਂਟਰੀ, ਨਾਲ ਹੀ ਫ਼ਾਈਲ ਡਾਈਜੈਸਟਾਂ ਦਾ ਮੈਨੀਫੈਸਟ। ਫ਼ਾਈਲਾਂ ਪੜ੍ਹੀਆਂ ਜਾਂਦੀਆਂ ਹਨ `resources/read`. | ਇੱਕ JSON ਦਸਤਾਵੇਜ਼ ਜੋ ਜੁੜਨ ਤੋਂ ਪਹਿਲਾਂ ਇੱਕ ਸਰਵਰ ਦੀ ਪਛਾਣ ਅਤੇ ਕਨੈਕਸ਼ਨ ਵੇਰਵੇ ਦੱਸਦਾ ਹੈ; ਇਹ AI Catalog ਰਾਹੀਂ ਇੱਥੇ ਮਿਲਦਾ ਹੈ `/.well-known/ai-catalog.json` | ਇਨ੍ਹਾਂ ਆਰਗੂਮੈਂਟਾਂ ਨਾਲ ਉੱਪਰੀ ਸਿਸਟਮ ਦੇ ਇਵੈਂਟਾਂ ਦੀ ਗਾਹਕੀ ਲੈਣਾ: `events/list`, ਫਿਰ ਪੋਲ (`events/poll`), ਪੁਸ਼ (`events/stream`)ਜਾਂ ਵੈਬਹੁੱਕ (`events/subscribe`) ਰਾਹੀਂ ਡਿਲੀਵਰੀ, ਮੁੜ-ਸ਼ੁਰੂ ਕੀਤੇ ਜਾ ਸਕਣ ਵਾਲੇ ਕਰਸਰ ਨਾਲ |
| **ਇਸ ਦੀ ਸੇਵਾ ਕੌਣ ਦਿੰਦਾ ਹੈ** | ਤੁਹਾਡੇ MCP ਕਨੈਕਸ਼ਨ ਰਾਹੀਂ ਜੁੜਿਆ MCP ਸਰਵਰ | ਇੱਕ HTTP ਮੂਲ-ਪਤਾ ਉੱਤੇ ਸਰਵਰ ਆਪਰੇਟਰ। ਕੈਟਾਲਾਗ ਹੋਰ ਡੋਮੇਨਾਂ ਦੇ ਕਾਰਡਾਂ ਵੱਲ ਸੰਕੇਤ ਕਰ ਸਕਦਾ ਹੈ। | ਉੱਪਰੀ ਸਿਸਟਮ, ਜਿਵੇਂ ਮੇਲ ਜਾਂ ਘਟਨਾਵਾਂ, ਨਾਲ ਪੁਲ ਬਣਾਉਣ ਵਾਲਾ ਜੁੜਿਆ MCP ਸਰਵਰ |
| **ਤੁਸੀਂ ਇਸਨੂੰ ਕਦੋਂ ਪੜ੍ਹਦੇ ਹੋ** | ਇਸ ਤੋਂ ਬਾਅਦ `server/discover` ਐਕਸਟੈਂਸ਼ਨ ਦਾ ਇਸ਼ਤਿਹਾਰ ਦਿੰਦਾ ਹੈ, ਜਦੋਂ ਹੋਸਟ ਆਪਣੀ skill ਸੂਚੀ ਬਣਾਉਂਦਾ ਹੈ ਜਾਂ ਮਾਡਲ ਜਾਂ ਵਰਤੋਂਕਾਰ ਕੋਈ skill ਚੁਣਦਾ ਹੈ | ਕਿਸੇ ਰਿਮੋਟ HTTP ਸਰਵਰ ਨਾਲ ਜੁੜਨ ਤੋਂ ਪਹਿਲਾਂ, ਉਦਾਹਰਨ ਲਈ ਕਨੈਕਸ਼ਨ ਸੰਰਚਿਤ ਕਰਨ ਲਈ | ਇਸ ਤੋਂ ਬਾਅਦ `server/discover` ਐਕਸਟੈਂਸ਼ਨ ਦਾ ਇਸ਼ਤਿਹਾਰ ਦਿੰਦਾ ਹੈ, ਜਦੋਂ ਤੁਸੀਂ ਗਾਹਕੀ ਲੈਂਦੇ ਹੋ ਅਤੇ ਹਰ ਵਾਰ ਜਦੋਂ ਕੋਈ ਇਵੈਂਟ ਆਉਂਦਾ ਹੈ |
| **ਇਹ ਕੀ ਸਾਬਤ ਨਹੀਂ ਕਰਦਾ** | ਕਿ skill ਸੁਰੱਖਿਅਤ ਹੈ ਜਾਂ ਉਸੇ ਨੇ ਲਿਖੀ ਹੈ ਜਿਸ ਬਾਰੇ ਤੁਸੀਂ ਸੋਚਦੇ ਹੋ। ਡਾਈਜੈਸਟ ਸਾਬਤ ਕਰਦੇ ਹਨ ਕਿ ਫ਼ਾਈਲ ਐਂਟਰੀ ਨਾਲ ਮੇਲ ਖਾਂਦੀ ਹੈ, ਇਹ ਨਹੀਂ ਕਿ ਦੋਵਾਂ ਵਿੱਚੋਂ ਕੋਈ ਭਰੋਸੇਯੋਗ ਹੈ। Skill ਦਾ ਨਾਮ ਲੇਖਕਤਾ ਜਾਂ ਸਮਰਥਨ ਨਹੀਂ ਦਰਸਾਉਂਦਾ। | ਕੁਝ ਵੀ ਅਧਿਕਾਰਕ ਨਹੀਂ। ਕਲਾਇੰਟਾਂ ਨੂੰ ਸੁਰੱਖਿਆ ਜਾਂ ਪਹੁੰਚ-ਨਿਯੰਤਰਣ ਦੇ ਫ਼ੈਸਲਿਆਂ ਲਈ ਕਾਰਡ ਦੀ ਸਮੱਗਰੀ ਨੂੰ ਅਧਿਕਾਰਕ ਨਹੀਂ ਮੰਨਣਾ ਚਾਹੀਦਾ। ਐਕਸਟੈਂਸ਼ਨ ਸਮਰਥਨ ਹਰ ਵਰਤੋਂਕਾਰ ਲਈ ਵੱਖਰਾ ਹੋ ਸਕਦਾ ਹੈ। ਕਾਰਡ ਵਿੱਚ ਕੋਈ ਟੂਲ ਸੂਚੀਬੱਧ ਨਹੀਂ ਹੁੰਦੇ। | ਕਿ ਪੇਲੋਡ ਸੱਚਾ ਜਾਂ ਸੁਰੱਖਿਅਤ ਹੈ। ਟੂਲ ਨਤੀਜਿਆਂ ਵਾਂਗ ਪੇਲੋਡ ਵੀ ਭਰੋਸੇਯੋਗ ਨਹੀਂ ਹੁੰਦੇ। ਇਵੈਂਟ ਮਿਲਣ ਨਾਲ ਏਜੰਟ ਨੂੰ ਕਾਰਵਾਈ ਕਰਨ ਦੀ ਇਜਾਜ਼ਤ ਕਦੇ ਨਹੀਂ ਮਿਲਦੀ। |
| **ਇਸ ਵਰਗਾ ਨਹੀਂ** | ਵਿਕਰੇਤਾ ਦੀਆਂ skills, ਜਿਵੇਂ [Microsoft Foundry ਏਜੰਟਾਂ ਵਿੱਚ skills (ਪੂਰਵਦਰਸ਼ਨ)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), ਜਿਨ੍ਹਾਂ ਨੂੰ ਤੁਸੀਂ ਉਸ ਉਤਪਾਦ ਦੇ ਅੰਦਰ ਲਿਖਦੇ ਅਤੇ ਵਰਜਨ ਕਰਦੇ ਹੋ। ਸਥਾਨਕ ਫ਼ਾਈਲ-ਸਿਸਟਮ ਵਾਲੀਆਂ skills, ਜਿਨ੍ਹਾਂ ਦੀ ਨਕਲ MCP-ਸੇਵਾ ਵਾਲੀ skill ਨੂੰ ਕਰਨ ਦੇਣੀ ਹੋਸਟਾਂ ਲਈ ਮਨਾਹੀ ਹੈ। ਇੱਕ ਟੂਲ, ਜੋ ਮਾਡਲ ਨੂੰ ਹਦਾਇਤ ਦੇਣ ਦੀ ਬਜਾਏ ਸਰਵਰ ਉੱਤੇ ਚੱਲਦਾ ਹੈ। | ਰਜਿਸਟਰੀ `server.json`, ਜਿਸ ਵਿੱਚ ਪ੍ਰਕਾਸ਼ਕ ਪ੍ਰਮਾਣਿਤ ਨੇਮਸਪੇਸ ਹੇਠ MCP Registry ਵਿੱਚ ਜਮ੍ਹਾਂ ਕਰਦਾ ਹੈ। `server/discover`, ਜੋ ਹਰ ਕਨੈਕਸ਼ਨ ਲਈ ਲਾਈਵ ਹੁੰਦੀ ਹੈ। ਉਹਨਾਂ ਟੂਲਾਂ ਦਾ ਪ੍ਰਤੀ-ਵਰਤੋਂਕਾਰ ਕੈਟਾਲਾਗ ਜਿਨ੍ਹਾਂ ਨੂੰ ਤੁਹਾਨੂੰ ਕਾਲ ਕਰਨ ਦੀ ਇਜਾਜ਼ਤ ਹੈ। | `notifications/tools/list_changed` ਅਤੇ ਬਾਕੀ `list_changed` ਪਰਿਵਾਰ, ਜੋ ਸਿਰਫ਼ ਇਹ ਦੱਸਦਾ ਹੈ ਕਿ ਸੂਚੀ ਬਦਲੀ ਹੈ ਅਤੇ ਇਸ ਵਿੱਚ ਕੋਈ ਆਰਗੂਮੈਂਟ, ਪੇਲੋਡ ਜਾਂ ਕਰਸਰ ਨਹੀਂ ਹੁੰਦਾ। `notifications/resources/updated`. Tasks, ਜੋ ਕਲਾਇੰਟ ਵੱਲੋਂ ਖ਼ੁਦ ਸ਼ੁਰੂ ਕੀਤੀ ਕਾਰਵਾਈ ਦਾ ਪਤਾ ਰੱਖਦੇ ਹਨ। |
| **ਇਸ ਲੈਬ ਵਿੱਚ ਸਮਰਥਨ `mcp==2.3.0`** | ਕੋਈ ਨਹੀਂ | ਕੋਈ ਨਹੀਂ। ਇਹ ਲੈਬ ਆਪਣੇ ਕੋਡ ਨਾਲ ਕਾਰਡ ਲਿਆਉਂਦੀ ਅਤੇ ਜਾਂਚਦੀ ਹੈ। | ਕੋਈ ਨਹੀਂ |
| **ਇਸ ਲੈਬ ਵਿੱਚ** | ਇੱਥੇ ਤੁਲਨਾ ਕੀਤੀ ਹੈ, ਚਲਾਇਆ ਨਹੀਂ | ਵਿਕਲਪੀ [ਬੀਟਾ ਅਭਿਆਸ](README.md#elective-check-a-server-card-against-serverdiscover) | ਇੱਥੇ ਤੁਲਨਾ ਕੀਤੀ ਹੈ, ਚਲਾਇਆ ਨਹੀਂ |

ਰਜਿਸਟਰੀ ਸੂਚੀ, Server Card, `server/discover`, ਅਤੇ `tools/list`
ਨਾਲ-ਨਾਲ ਦੇਖਣ ਲਈ ਵੇਖੋ
[ਸਰਵਰ ਬਾਰੇ ਜਾਣਨ ਦੇ ਚਾਰ ਤਰੀਕੇ](README.md#four-ways-to-learn-about-a-server).

## ਮੂਲ-ਪਤੇ ਨਾਲ ਬੱਝੀ Skills ਖੋਜ

ਕਿਸੇ skill ਦੀ ਪਛਾਣ ਉਸ ਸਰਵਰ ਲਈ ਹੋਸਟ ਦੇ ਲੇਬਲ ਦੇ ਜੋੜੇ ਅਤੇ ਉਸ skill ਦੇ URI ਨਾਲ ਹੁੰਦੀ ਹੈ ਜਿਸ ਨੇ ਇਸ ਦੀ ਸੇਵਾ
ਕੀਤੀ। ਦੋ ਸਰਵਰ ਦੋਵੇਂ
`skill://refunds/SKILL.md`ਦੇ ਸਕਦੇ ਹਨ, ਅਤੇ ਉਹ ਦੋ ਅਸੰਬੰਧਿਤ skills ਹਨ।

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. ਸਰਵਰ ਇਹ ਘੋਸ਼ਿਤ ਕਰਦਾ ਹੈ `resources` ਅਤੇ `io.modelcontextprotocol/skills` ਵਿੱਚ
   `server/discover`. ਕਲਾਇੰਟ ਕਾਲ ਕਰਦੇ ਹਨ `skills/list` ਅਤੇ `skills/get` ਸਿਰਫ਼ ਉਸ ਤੋਂ ਬਾਅਦ ਜਦੋਂ
   ਉਹ ਇਹ ਘੋਸ਼ਣਾ ਵੇਖਦੇ ਹਨ।
2. `skills/list` ਹਰ skill ਦਾ frontmatter ਅਤੇ ਇਸ ਦੀਆਂ
   ਫ਼ਾਈਲਾਂ ਦਾ SHA-256 ਡਾਈਜੈਸਟਾਂ ਅਤੇ ਆਕਾਰਾਂ ਸਮੇਤ ਪੂਰਾ ਮੈਨੀਫੈਸਟ ਵਾਪਸ ਕਰਦਾ ਹੈ। ਜਦੋਂ ਹੋਸਟ ਕੋਲ ਸਿਰਫ਼ URI ਹੋਵੇ,
   `skills/get` ਉਹ ਇੱਕ ਐਂਟਰੀ ਵਾਪਸ ਕਰਦਾ ਹੈ। ਅਣਜਾਣ URI `-32602`.
3. ਵਾਪਸ ਕਰਦਾ ਹੈ। ਜਦੋਂ ਹੋਸਟ ਸੂਚੀਬੱਧ ਫ਼ਾਈਲ ਪੜ੍ਹਦਾ ਹੈ, ਤਾਂ ਉਸਨੂੰ ਆਕਾਰ ਅਤੇ ਡਾਈਜੈਸਟ ਦੀ ਤਸਦੀਕ ਲਾਜ਼ਮੀ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ, ਅਤੇ
   ਉਸ ਸਮੱਗਰੀ ਦੀ ਵਰਤੋਂ ਨਹੀਂ ਕਰਨੀ ਚਾਹੀਦੀ ਜੋ ਮੇਲ ਨਹੀਂ ਖਾਂਦੀ। ਉਸਨੂੰ
   `SKILL.md` frontmatter ਦੀ ਐਂਟਰੀ ਨਾਲ ਤੁਲਨਾ ਵੀ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ।
4. ਹੋਸਟਾਂ ਨੂੰ skill ਦੀ ਸਮੱਗਰੀ ਮਾਡਲ ਸੰਦਰਭ ਵਿੱਚ ਦਾਖ਼ਲ ਹੋਣ ਵੇਲੇ ਉਸਦੇ ਮੂਲ ਸਰਵਰ ਨਾਲ ਟੈਗ ਕਰਨੀ ਲਾਜ਼ਮੀ ਹੈ, ਅਤੇ ਸਰਵਰਾਂ ਦੀ ਪਛਾਣ ਹੋਸਟ ਵੱਲੋਂ ਦਿੱਤੇ ਲੇਬਲ ਨਾਲ
   ਕਰਨੀ ਲਾਜ਼ਮੀ ਹੈ,
   ਨਾਲ ਨਹੀਂ `serverInfo.name`.
5. ਜੇ ਹੋਸਟ ਮਨਜ਼ੂਰੀ ਨੂੰ ਸੰਭਾਲ ਕੇ ਰੱਖਦਾ ਹੈ, ਤਾਂ ਉਸਨੂੰ ਇਸਨੂੰ ਐਂਟਰੀ ਦੇ ਹਰ `uri` ਅਤੇ
   `digest` ਨਾਲ ਬੰਨ੍ਹਣਾ ਲਾਜ਼ਮੀ ਹੈ। ਵੱਖਰਾ ਸਮੂਹ ਹੋਣ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਮਨਜ਼ੂਰੀ ਰੱਦ ਹੋ ਗਈ ਹੈ, ਅਤੇ
   ਲੋਡ ਕਰਨ ਜਾਂ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਹੋਸਟ ਨੂੰ ਮੁੜ ਪੁੱਛਣਾ ਲਾਜ਼ਮੀ ਹੈ।

ਖੋਜ ਇਜਾਜ਼ਤ ਨਹੀਂ ਹੁੰਦੀ। ਹੋਸਟਾਂ ਨੂੰ skill ਦੀ ਸਮੱਗਰੀ ਨੂੰ ਭਰੋਸੇਯੋਗ ਨਾ ਮੰਨਿਆ ਜਾਣ ਵਾਲਾ ਇਨਪੁੱਟ
ਮੰਨਣਾ ਲਾਜ਼ਮੀ ਹੈ ਅਤੇ ਇਸਨੂੰ ਹੋਰ ਸੰਦਰਭ ਨਾਲੋਂ ਉੱਚ ਅਧਿਕਾਰ ਵਾਲਾ ਨਹੀਂ ਮੰਨਣਾ ਚਾਹੀਦਾ। ਹੋਸਟ-ਪਾਸੇ ਕੋਡ
ਚਲਾਉਣ ਅਤੇ `allowed-tools` ਖੇਤਰ ਲਈ ਹਰ skill ਦੀ ਸਪਸ਼ਟ ਮਨਜ਼ੂਰੀ ਲਾਜ਼ਮੀ ਹੈ।
ਨਿਰਧਾਰਨ ਹੋਸਟਾਂ ਨੂੰ ਮਨਜ਼ੂਰੀ ਮਿਲਣ ਤੱਕ ਲੋਡ ਕਰਨਾ ਰੋਕਣ ਦੀ ਇਜਾਜ਼ਤ ਦਿੰਦਾ ਹੈ; ਇਸ ਲੈਬ ਦਾ ਤਰੀਕਾ ਹੈ
ਇਹ ਕਰਨਾ, ਅਤੇ ਜਦੋਂ ਵੀ ਮੈਨੀਫੈਸਟ ਬਦਲੇ ਤਾਂ ਮੁੜ ਪੁੱਛਣਾ।

ਇਹ [Skills ਦਾ ਵਿਕਲਪੀ ਅਭਿਆਸ](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
ਦਰਜ ਕੀਤੇ ਸਨੈਪਸ਼ਾਟਾਂ ਦੇ ਮੁਕਾਬਲੇ ਹਰ ਨੰਬਰ ਵਾਲੇ ਕਦਮ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ
`SkillsElectiveTests` ਵਿੱਚ
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
ਇਸ ਲੈਬ ਵਿੱਚ ਕੋਈ ਲਾਈਵ `skills/list` ਸਰਵਰ ਨਹੀਂ ਹੈ।

## ਜਨਤਕ Server Card ਪ੍ਰਾਪਤੀ

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. ਡੋਮੇਨ-ਪੱਧਰੀ ਖੋਜ ਕਰਨ ਵਾਲੇ ਕਲਾਇੰਟਾਂ ਨੂੰ ਕੋਸ਼ਿਸ਼ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ
   `/.well-known/ai-catalog.json`.
2. Server Card ਐਂਟਰੀ ਵਿੱਚ ਇੱਕ `identifier`, ਇੱਕ `type` ਦਾ
   `application/mcp-server-card+json`, ਅਤੇ ਹੇਠ ਲਿਖਿਆਂ ਵਿੱਚੋਂ ਬਿਲਕੁਲ ਇੱਕ ਹੁੰਦਾ ਹੈ `url` ਜਾਂ `data`.
3. ਕਲਾਇੰਟ ਨੂੰ ਭੇਜਣਾ ਚਾਹੀਦਾ ਹੈ `Accept: application/mcp-server-card+json` ਜਦੋਂ ਇਹ
   ਕਾਰਡ ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ। ਸਰਵਰ ਆਪਣਾ ਕਾਰਡ ਇੱਥੇ ਰੱਖ ਸਕਦਾ ਹੈ
   `<streamable-http-url>/server-card`.
4. ਉਤਪਾਦਨ ਵਿੱਚ ਹੋਸਟ ਕੀਤੇ ਕਾਰਡਾਂ ਲਈ HTTPS ਲਾਜ਼ਮੀ ਹੈ। HTTP ਸਿਰਫ਼ ਸਥਾਨਕ ਵਿਕਾਸ
   ਲਈ ਹੈ, ਇਸੇ ਕਰਕੇ ਵਿਕਲਪੀ ਅਭਿਆਸ `127.0.0.1`.
5. ਕਲਾਇੰਟਾਂ ਨੂੰ Server Card ਦੇ ਦਾਅਵਿਆਂ ਦੀ ਲਾਈਵ ਕਨੈਕਸ਼ਨ ਨਾਲ ਜਾਂਚ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ ਅਤੇ
   ਜਿੱਥੇ ਦੋਵੇਂ ਵੱਖਰੇ ਹੋਣ, ਉੱਥੇ ਰਨਟਾਈਮ ਦੇ ਮੁੱਲਾਂ ਨੂੰ ਤਰਜੀਹ ਦੇਣੀ ਚਾਹੀਦੀ ਹੈ। ਕਲਾਇੰਟਾਂ ਨੂੰ ਕਾਰਡ
   ਦੀ ਸਮੱਗਰੀ ਨੂੰ ਸੁਰੱਖਿਆ ਜਾਂ ਪਹੁੰਚ-ਨਿਯੰਤਰਣ ਦੇ ਫ਼ੈਸਲਿਆਂ ਲਈ ਅਧਿਕਾਰਕ ਨਹੀਂ ਮੰਨਣਾ ਚਾਹੀਦਾ।

ਖੋਜ ਇਜਾਜ਼ਤ ਨਹੀਂ ਹੁੰਦੀ। ਕਾਰਡ ਜਨਤਕ, ਪਹਿਲਾਂ ਤੋਂ ਦਿੱਤਾ ਵੇਰਵਾ ਹੈ। ਇਸ ਵਿੱਚ
ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਨਹੀਂ ਹੁੰਦੀ, ਇਹ ਪ੍ਰਤੀ-ਵਰਤੋਂਕਾਰ ਨਹੀਂ ਹੁੰਦਾ, ਅਤੇ ਐਕਸਟੈਂਸ਼ਨ ਸਮਰਥਨ
ਵਿੱਚ ਤੈਅ ਹੁੰਦਾ ਹੈ `server/discover`.

## ਉੱਪਰੀ ਸਿਸਟਮ ਦੇ Events ਦੀ ਡਿਲੀਵਰੀ

ਇਹ ਕ੍ਰਮ ਪੋਲ ਰਾਹੀਂ ਡਿਲੀਵਰੀ ਦਿਖਾਉਂਦਾ ਹੈ। ਪੁਸ਼ ਅਤੇ ਵੈਬਹੁੱਕ ਵੀ ਉਹੀ
ਘਟਨਾ-ਰੂਪ ਡਿਲੀਵਰ ਕਰਦੇ ਹਨ।

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. ਕਲਾਇੰਟ ਨੂੰ `events/*` ਬੇਨਤੀਆਂ ਅਜਿਹੇ ਸਰਵਰ ਨੂੰ ਨਹੀਂ ਭੇਜਣੀਆਂ ਚਾਹੀਦੀਆਂ ਜਿਸ ਨੇ ਐਕਸਟੈਂਸ਼ਨ ਦਾ
   ਇਸ਼ਤਿਹਾਰ ਨਾ ਦਿੱਤਾ ਹੋਵੇ।
2. `events/list` ਹਰ ਇਵੈਂਟ ਕਿਸਮ ਦਾ ਵੇਰਵਾ ਦਿੰਦਾ ਹੈ। ਕਲਾਇੰਟ ਇੱਕ ਨਾਮ
   ਅਤੇ ਆਰਗੂਮੈਂਟਾਂ ਨਾਲ ਗਾਹਕੀ ਲੈਂਦਾ ਹੈ, ਅਤੇ `null` ਕਰਸਰ ਦਾ ਮਤਲਬ ਹੈ “ਹੁਣ ਤੋਂ ਸ਼ੁਰੂ ਕਰੋ”।
3. ਹਰ ਘਟਨਾ `{eventId, name, timestamp, data, cursor}`ਹੁੰਦੀ ਹੈ। ਕਲਾਇੰਟ
   ਕਰਸਰ ਸੰਭਾਲਦਾ ਹੈ ਅਤੇ ਉੱਥੋਂ ਮੁੜ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ।
4. `truncated: true` ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਕੁਝ ਇਵੈਂਟ ਛੁੱਟ ਗਏ ਹੋ ਸਕਦੇ ਹਨ। ਕਲਾਇੰਟਾਂ ਨੂੰ
   ਇਸਨੂੰ ਇੱਕ ਖਾਲੀਪਣ ਮੰਨਣਾ ਅਤੇ ਨਵਾਂ ਕਰਸਰ ਸੰਭਾਲਣਾ ਚਾਹੀਦਾ ਹੈ।
5. ਪੇਲੋਡਾਂ ਨੂੰ ਟੂਲ ਨਤੀਜਿਆਂ ਜਿੰਨੀ ਹੀ ਸਾਵਧਾਨੀ ਨਾਲ ਸੰਭਾਲਣਾ ਲਾਜ਼ਮੀ ਹੈ, ਅਤੇ
   ਮਾਡਲ ਤੱਕ ਪਹੁੰਚਣ ਤੋਂ ਪਹਿਲਾਂ ਕਲਾਇੰਟਾਂ ਨੂੰ ਇਨ੍ਹਾਂ ਨੂੰ ਸਾਫ਼ ਕਰਨਾ ਜਾਂ ਸੈਂਡਬਾਕਸ ਵਿੱਚ ਰੱਖਣਾ ਚਾਹੀਦਾ ਹੈ।

ਖੋਜ ਇਜਾਜ਼ਤ ਨਹੀਂ ਹੁੰਦੀ। ਇਵੈਂਟ ਮਿਲਣ ਨਾਲ ਏਜੰਟ ਨੂੰ
ਕਾਰਵਾਈ ਕਰਨ ਦਾ ਅਧਿਕਾਰ ਨਹੀਂ ਮਿਲਦਾ। ਇਸ ਤੋਂ ਬਾਅਦ ਦੀਆਂ ਟੂਲ ਕਾਲਾਂ ਆਮ MCP ਅਧਿਕਾਰ-ਜਾਂਚ ਰਾਹੀਂ ਹੁੰਦੀਆਂ ਹਨ, ਅਤੇ
ਇਸ ਲੈਬ ਵਰਗੇ ਹੋਸਟ ਵਿੱਚ ਉਸੇ ਟੂਲ-ਮਨਜ਼ੂਰੀ ਦਰਵਾਜ਼ੇ ਰਾਹੀਂ।

> [!NOTE]
> ਇਹ ਤਿੰਨੇ ਪ੍ਰਵਾਹ ਬੀਟਾ ਅਤੇ ਵਿਕਲਪੀ ਹਨ। ਲੈਬ ਪੂਰੀ ਕਰਨ ਲਈ ਤੁਹਾਨੂੰ ਇਨ੍ਹਾਂ ਦੀ ਲੋੜ ਨਹੀਂ।
> ਕਿਸੇ ਵੀ ਉੱਤੇ ਕੰਮ ਸ਼ੁਰੂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਮੌਜੂਦਾ ਪੜਾਅ ਲਈ [ਐਕਸਟੈਂਸ਼ਨਾਂ ਦਾ ਓਵਰਵਿਊ](https://modelcontextprotocol.io/extensions/overview)
> ਵੇਖੋ।

## ਸਰੋਤ ਦੀ ਪੁਸ਼ਟੀ

ਪੜਾਅ ਅਤੇ ਪੜਾਅ ਦੀਆਂ ਤਾਰੀਖਾਂ:

- [ਐਕਸਟੈਂਸ਼ਨਾਂ ਦਾ ਓਵਰਵਿਊ](https://modelcontextprotocol.io/extensions/overview),
  ਹਰ ਪੜਾਅ ਦੇ ਲੇਬਲ ਅਤੇ ਬੀਟਾ ਵੇਰਵੇ ਦਾ ਸਰੋਤ ਹੈ। ਇਸਦਾ ਇਤਿਹਾਸ
  `modelcontextprotocol/modelcontextprotocol` ਲੇਬਲਾਂ ਦੀਆਂ ਤਾਰੀਖਾਂ ਦਿੰਦਾ ਹੈ:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills ਅਤੇ Server
  Cards) ਅਤੇ `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  “Skills ਨਿਰਧਾਰਨ ਨੂੰ ਨਿਰਧਾਰਨ/ਬੀਟਾ/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  “Events ਐਕਸਟੈਂਸ਼ਨ ਨਿਰਧਾਰਨ ਨੂੰ ਬੀਟਾ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰੋ”, 2026-11-19।
- SEP ਪੁਲ ਬੇਨਤੀਆਂ ਦੀਆਂ ਤਾਰੀਖਾਂ GitHub ਤੋਂ ਲਈਆਂ ਗਈਆਂ ਹਨ:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  ਅਤੇ [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

ਪ੍ਰਵਾਹ ਅਤੇ ਨਿਯਮ:

- Skills:
  [ਓਵਰਵਿਊ](https://modelcontextprotocol.io/extensions/skills/overview) ਅਤੇ
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (ਸਮਰੱਥਾ ਗੱਲਬਾਤ L35-67, skill URI L196-205, ਇਕਸਾਰਤਾ L476-512,
  ਸੁਰੱਖਿਆ ਸੰਬੰਧੀ ਵਿਚਾਰ L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) ਅਤੇ
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31, ਕੈਟਾਲਾਗ ਐਂਟਰੀਆਂ L33-43, ਕਲਾਇੰਟ ਪ੍ਰਵਾਹ L102-126,
  ਇਕਸਾਰਤਾ L146-179, ਹੋਸਟ ਕੀਤੀ ਥਾਂ L181-200, ਟ੍ਰਾਂਸਪੋਰਟ ਸੁਰੱਖਿਆ
  L287-290).
- Events:
  [ਓਵਰਵਿਊ](https://modelcontextprotocol.io/extensions/events/overview) ਅਤੇ
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (ਜਾਣ-ਪਛਾਣ L11-17, ਵਿਕਲਪੀ ਰਸਤਾ L78, ਪੋਲ ਕਰਸਰ L281, ਖਾਲੀਪਣ L689,
  ਭਰੋਸੇਯੋਗ ਨਾ ਮੰਨੇ ਜਾਣ ਵਾਲੇ ਪੇਲੋਡ L823-831, ਅਧਿਕਾਰ L837-843).
- ਵਿਕਰੇਤਾ ਦੀਆਂ skills:
  [Microsoft Foundry ਏਜੰਟਾਂ ਨਾਲ skills ਵਰਤੋ (ਪੂਰਵਦਰਸ਼ਨ)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  ਕੀ ਇਹ ਵਿਸ਼ੇਸ਼ਤਾ MCP-ਸੇਵਾ ਵਾਲੀਆਂ skills ਵਰਤ ਸਕਦੀ ਹੈ, ਇਹ ਅਣਪ੍ਰਮਾਣਿਤ ਹੈ।
- SDK ਸਮਰਥਨ: ਇੰਸਟਾਲ ਕੀਤੇ `mcp==2.3.0` ਪੈਕੇਜ ਵਿੱਚ ਉਪਰੋਕਤ ਵਿਧੀ
  ਨਾਵਾਂ ਅਤੇ ਐਕਸਟੈਂਸ਼ਨ ਪਛਾਣਕਰਤਾਵਾਂ ਦੀ ਖੋਜ ਕਰਨ 'ਤੇ ਕੋਈ ਮੇਲ ਨਹੀਂ ਮਿਲਿਆ।

ਵਾਪਸ ਜਾਓ [ਲੈਬ](README.md) ਜਾਂ [ਭਾਈਚਾਰੇ ਦੇ ਯੋਗਦਾਨ](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->