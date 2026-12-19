# ਬਹੁ-ਦੌਰੀ ਉਪਭੋਗਤਾ ਇਨਪੁੱਟ

ਇਸ ਪਾਠ ਦਾ ਟੀਚਾ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਮੂਲ ਟੂਲ ਬੇਨਤੀ ਨੂੰ ਖੁੱਲ੍ਹਾ ਰੱਖੇ ਬਿਨਾਂ, ਉਪਭੋਗਤਾ ਨੂੰ ਨੋਟ ਦੀ ਸ਼ੈਲੀ ਚੁਣਨ ਲਈ ਕਹੋ
ਖੋਲ੍ਹੋ। ਸਰਵਰ ਵਾਪਸ ਕਰਦਾ ਹੈ `input_required`; ਕਲਾਇੰਟ ਫ਼ੈਸਲਾ ਲੈਂਦਾ ਹੈ ਅਤੇ
ਨਵੀਂ ਬੇਨਤੀ ID ਨਾਲ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਦਾ ਹੈ। ਟੂਲ ਸਿਰਫ਼ ਟੈਕਸਟ ਦੀ ਝਲਕ ਦਿਖਾਉਂਦਾ ਹੈ: ਇਹ
ਮਾਡਲ ਨਹੀਂ ਚਲਾਉਂਦਾ, ਫ਼ਾਈਲ ਸੇਵ ਨਹੀਂ ਕਰਦਾ ਅਤੇ ਅਸਲ-ਦੁਨੀਆ ਦੀ ਕੋਈ ਕਾਰਵਾਈ ਨਹੀਂ ਕਰਦਾ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

- ਹਰ ਬੇਨਤੀ ਦੀਆਂ ਕਲਾਇੰਟ ਸਮਰੱਥਾਵਾਂ ਵਿੱਚ ਫਾਰਮ ਰਾਹੀਂ ਜਾਣਕਾਰੀ ਮੰਗਣ ਦੀ ਸਮਰੱਥਾ ਦੱਸੋ।
- ਪਛਾਣੋ `input_required`, `inputRequests`, ਅਤੇ ਸੁਰੱਖਿਅਤ `requestState`.
- ਸਥਿਤੀ ਨੂੰ ਬਿਨਾਂ ਬਦਲਾਅ ਦੇ ਵਾਪਸ ਭੇਜੋ, ਨਾਲ `inputResponses` ਅਤੇ ਨਵੀਂ JSON-RPC ID।
- ਸਵੀਕਾਰ ਕਰਨਾ, ਇਨਕਾਰ ਕਰਨਾ, ਰੱਦ ਕਰਨਾ, ਗ਼ਲਤ ਜਵਾਬਾਂ ਅਤੇ ਮਿਆਦ ਪੁੱਗੀ ਸਥਿਤੀ ਨੂੰ ਸੰਭਾਲੋ।
- ਦੁਹਰਾਈ ਰੋਕਣ ਦਾ ਦਾਅਵਾ ਕੀਤੇ ਬਿਨਾਂ ਜਾਂ ਉਪਭੋਗਤਾ ਇਨਪੁੱਟ ਨੂੰ ਅਧਿਕਾਰ ਸਮਝੇ ਬਿਨਾਂ, ਜਾਰੀ ਕਾਰਵਾਈ ਨੂੰ ਉਸਦੇ ਕਾਲਰ ਅਤੇ ਆਰਗੂਮੈਂਟਾਂ ਨਾਲ ਜੋੜੋ
  ।
- ਇਨਕਾਰ ਕਰੋ `resultType` ਜਿਸ ਨੂੰ ਤੁਹਾਡਾ ਕਲਾਇੰਟ ਨਹੀਂ ਪਛਾਣਦਾ, ਉਸਨੂੰ ਪੂਰਾ ਹੋਇਆ ਮੰਨਣ ਦੀ ਬਜਾਏ
  ।
- URL-ਮੋਡ ਰਾਹੀਂ ਗੁਪਤ ਜਾਣਕਾਰੀ ਲਵੋ: ਸਹੀ ਮੰਜ਼ਿਲ ਦਿਖਾਓ, ਸਹਿਮਤੀ ਮੰਗੋ
  ਪਹਿਲਾਂ ਤੋਂ ਕਦੇ ਨਾ ਲਵੋ, ਅਤੇ ਨਤੀਜੇ ਲਈ ਮੂਲ ਬੇਨਤੀ ਮੁੜ ਭੇਜੋ।

## ਪੂਰਵ-ਲੋੜਾਂ

ਪੂਰਾ ਕਰੋ [ਕਲਾਇੰਟ ਪਾਠ](../02-client/README.md) ਅਤੇ
[ਸਟੇਟਲੈੱਸ ਬੇਨਤੀਆਂ](../17-stateless-core/README.md)। ਕੋਈ ਇੱਕ ਇੰਪਲੀਮੈਂਟੇਸ਼ਨ ਚੁਣੋ:

| ਭਾਸ਼ਾ | ਰਨਟਾਈਮ | ਨਿਰਧਾਰਤ SDK | ਹਦਾਇਤਾਂ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python ਹੱਲ](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | ਮੋਡਿਊਲਰ ਪੈਕੇਜ 2.4.0; Node ਐਡੈਪਟਰ 2.1.2 | [TypeScript ਹੱਲ](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` ਅਤੇ ASP.NET Core ਇੰਟੀਗ੍ਰੇਸ਼ਨ 2.4.1 | [C# ਹੱਲ](solution/dotnet/README.md) |

ਕਿਸੇ ਕਲਾਊਡ ਸਰੋਤ ਜਾਂ ਮਾਡਲ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ। ਇਹ ਰਿਪੋਜ਼ਟਰੀ ਲਈ ਨਿਰਧਾਰਤ ਸੰਸਕਰਣ ਹਨ
ਨਾ ਕਿ ਸਮਰਥਨ ਦੇਣ ਵਾਲੇ ਸਭ ਤੋਂ ਪਹਿਲੇ ਰਿਲੀਜ਼; ਵੇਖੋ
[ਸਮਰਥਨ-ਸੀਮਾ ਸਾਰਣੀ](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java ਵਿੱਚ ਸਿਰਫ਼ URL-ਮੋਡ ਕਲਾਇੰਟ ਹੈ; ਵੇਖੋ
[ਸਮਾਨਤਾ ਅਭਿਆਸ (Java)](#parity-exercise-java)। Rust ਇੱਥੇ ਲਾਗੂ ਨਹੀਂ ਕੀਤਾ ਗਿਆ;
ਇਸ ਦੀ ਗੈਰਮੌਜੂਦਗੀ SDK ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ-ਸੀਮਾ ਦਾ ਸਬੂਤ ਨਹੀਂ ਹੈ।

## ਅਦਲਾ-ਬਦਲੀ ਚਲਾਓ ਅਤੇ ਵੇਖੋ

ਆਪਣੀ ਭਾਸ਼ਾ ਦੀ README ਦੀ ਪਾਲਣਾ ਕਰੋ। ਕਲਾਇੰਟ ਮੂਲ ਰੂਪ ਵਿੱਚ ਅਸਲ STDIO ਸਰਵਰ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ।
HTTP ਲਈ, ਸਰਵਰ ਸ਼ੁਰੂ ਕਰੋ `--http`ਫਿਰ ਕਲਾਇੰਟ ਨੂੰ ਦਿਓ
`--url http://127.0.0.1:8018/mcp` ।

| ਪੜਾਅ | ਅਸਲ ਵਿਹਾਰ |
| --- | --- |
| ਇਨਪੁੱਟ ਤੋਂ ਪਹਿਲਾਂ | ਕਲਾਇੰਟ ਕਾਲ ਕਰਦਾ ਹੈ `preview_note` ਨਾਲ `topic: "MCP"` ਅਤੇ ਫਾਰਮ ਰਾਹੀਂ ਜਾਣਕਾਰੀ ਮੰਗਣ ਦੀ ਸਮਰੱਥਾ ਦਾ ਮੈਟਾਡਾਟਾ। |
| ਇਨਪੁੱਟ ਲੋੜੀਂਦੀ ਹੈ | ਸਰਵਰ ਉਸ ਬੇਨਤੀ ਨੂੰ ਪੂਰਾ ਕਰਦਾ ਹੈ `resultType: "input_required"`, ਇੱਕ `style` ਇਨਪੁੱਟ ਬੇਨਤੀ, ਜਿਸਦੀ ਵਿਧੀ ਹੈ `elicitation/create`, ਅਤੇ ਸੁਰੱਖਿਅਤ ਜਾਰੀ-ਕਾਰਵਾਈ ਸਥਿਤੀ। |
| ਉਪਭੋਗਤਾ ਦਾ ਫ਼ੈਸਲਾ | ਕਲਾਇੰਟ ਪੁੱਛਦਾ ਹੈ `brief`, `detailed`, `decline`, ਜਾਂ `cancel`। ਨਾ-ਪਛਾਣਿਆ ਇਨਪੁੱਟ ਮਨਜ਼ੂਰੀ ਨਹੀਂ ਹੁੰਦਾ। ਸਰਵਰ ਵੱਲੋਂ ਕਲਾਇੰਟ ਨੂੰ ਕੋਈ ਬੇਨਤੀ ਨਹੀਂ ਭੇਜੀ ਜਾਂਦੀ। |
| ਮੁੜ ਕੋਸ਼ਿਸ਼ | ਕਲਾਇੰਟ ਉਹੀ ਆਰਗੂਮੈਂਟਾਂ ਨਾਲ ਉਹੀ ਟੂਲ ਕਾਲ ਕਰਦਾ ਹੈ, ਨਵੀਂ JSON-RPC ID, ਬਿਲਕੁਲ ਉਹੀ `requestState`, ਅਤੇ `inputResponses.style`। ਸਾਰਾ ਲੋੜੀਂਦਾ ਮੈਟਾਡਾਟਾ ਮੁੜ ਭੇਜਿਆ ਜਾਂਦਾ ਹੈ। |
| ਮੁਕੰਮਲਤਾ | ਸਰਵਰ ਸਥਿਤੀ ਅਤੇ ਜਵਾਬ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ, ਫਿਰ ਵਾਪਸ ਕਰਦਾ ਹੈ `resultType: "complete"`। ਸਵੀਕਾਰ ਕਰਨ ਨਾਲ `brief` ਮਿਲਦਾ ਹੈ `brief note about MCP`; ਇਨਕਾਰ ਜਾਂ/ਰੱਦ ਕਰਨ ਨਾਲ ਨੋਟ ਤੋਂ ਬਿਨਾਂ ਗ਼ਲਤੀ ਨਤੀਜਾ ਮਿਲਦਾ ਹੈ। |

Python ਅਤੇ TypeScript ਦੋਵੇਂ ਕਾਲਾਂ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਦਿਖਾਉਂਦੇ ਹਨ। C# ਆਪਣੇ SDK ਦਾ
ਜਾਣਕਾਰੀ ਮੰਗਣ ਵਾਲਾ ਹੈਂਡਲਰ ਅਤੇ ਆਟੋਮੈਟਿਕ ਮੁੜ-ਕੋਸ਼ਿਸ਼ ਵਰਤਦਾ ਹੈ; ਵਾਇਰ ਟੈਸਟ ਨਵੀਂ ID,
ਬਿਨਾਂ ਬਦਲੀ ਸਥਿਤੀ, ਆਰਗੂਮੈਂਟਾਂ ਅਤੇ ਇਨਪੁੱਟ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦੇ ਹਨ, ਇਹਨਾਂ ਨੂੰ ਮੰਨ ਕੇ ਨਹੀਂ ਚਲਦੇ।

ਉਸ ਸਮਰੱਥਾ ਤੋਂ ਬਿਨਾਂ ਫਾਰਮ ਇਨਪੁੱਟ ਮੰਗਣ 'ਤੇ ਇਹ ਵਾਪਸ ਕਰਦਾ ਹੈ `-32021`। Python ਅਤੇ C#
ਹਰ ਟੂਲ ਕਾਲ 'ਤੇ ਇਸਦੀ ਸਪਸ਼ਟ ਜਾਂਚ ਕਰਦੇ ਹਨ। TypeScript ਦਾ ਜਾਣਕਾਰੀ ਮੰਗਣ ਵਾਲਾ ਸਹਾਇਕ ਜਾਂਚਦਾ ਹੈ
ਇਨਪੁੱਟ ਬੇਨਤੀ ਵਾਪਸ ਕਰਦੇ ਸਮੇਂ ਵੀ, ਜਿਸ ਵਿੱਚ ਗੁੰਮ ਜਵਾਬ ਤੋਂ ਬਾਅਦ ਦੁਬਾਰਾ ਪੁੱਛਣਾ ਸ਼ਾਮਲ ਹੈ।
ਇਸ ਲਈ ਪਹਿਲਾਂ ਹੀ ਪੂਰੀ ਹੋ ਚੁੱਕੀ ਝਲਕ ਵਾਪਸ ਕਰਨ ਵਾਸਤੇ ਜਾਣਕਾਰੀ ਮੰਗਣ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ। ਤਿੰਨੇ
SDK ਕਲਾਇੰਟ ਮੁੜ ਕੋਸ਼ਿਸ਼ਾਂ 'ਤੇ ਵੀ ਫਾਰਮ ਸਮਰੱਥਾ ਦੱਸਦੇ ਰਹਿੰਦੇ ਹਨ।

### ਜਾਂਚੋ `resultType` ਕੋਈ ਕਾਰਵਾਈ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ

ਦ [ਮੁੱਢਲਾ ਪ੍ਰੋਟੋਕੋਲ](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
ਨਤੀਜਿਆਂ ਲਈ ਤਿੰਨ ਨਿਯਮ ਨਿਰਧਾਰਤ ਕਰਦਾ ਹੈ:

- ਨਤੀਜੇ ਵਿੱਚ **ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ** ਸ਼ਾਮਲ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ `resultType`। 2026-07-28 ਰੀਵਿਜ਼ਨ ਵਾਲਾ ਸਰਵਰ
  ਜੇ ਇਹ ਛੱਡ ਦੇਵੇ ਤਾਂ ਉਸਨੇ ਅਵੈਧ ਨਤੀਜਾ ਭੇਜਿਆ ਹੈ।
- ਅਜਿਹਾ `resultType` ਮੁੱਲ ਜਿਸਨੂੰ ਕਲਾਇੰਟ ਨਹੀਂ ਪਛਾਣਦਾ **ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ** ਅਵੈਧ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ।
  ਸਮਰਥਿਤ ਸਮੂਹ ਵਿੱਚ ਮੁੱਖ ਮੁੱਲ `complete` ਅਤੇ
  `input_required`ਸ਼ਾਮਲ ਹਨ, ਨਾਲ ਹੀ ਉਹ ਮੁੱਲ ਜੋ ਇਸ਼ਤਿਹਾਰਿਤ ਐਕਸਟੈਂਸ਼ਨਾਂ ਰਾਹੀਂ ਆਉਂਦੇ ਹਨ
  ਸਮਰੱਥਾਵਾਂ। ਇਹ ਕਲਾਇੰਟ ਕੋਈ ਸਮਰੱਥਾ ਨਹੀਂ ਦੱਸਦਾ।
- ਕਲਾਇੰਟਾਂ ਨੂੰ **ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ** ਗੈਰ-ਮੌਜੂਦ ਨੂੰ `resultType` ਸਿਰਫ਼ `complete` ਇਸ ਹਾਲਤ ਵਿੱਚ
  ਮੰਨਣਾ ਚਾਹੀਦਾ ਹੈ
  ਪੁਰਾਣੇ ਪ੍ਰੋਟੋਕੋਲ ਰੀਵਿਜ਼ਨਾਂ ਵਾਲੇ ਸਰਵਰਾਂ ਨਾਲ ਪਿਛੜੀ ਅਨੁਕੂਲਤਾ ਲਈ, ਜੋ ਇਹ ਫ਼ੀਲਡ ਨਹੀਂ ਭੇਜਦੇ।

Python SDK, 2026-07-28 `resultType` ਕਨੈਕਸ਼ਨ 'ਤੇ ਬਿਨਾਂ
ਦੇ ਟੂਲ ਨਤੀਜੇ ਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ, ਪਰ ਅਣਜਾਣ ਸਤਰ ਜਿਵੇਂ `"mystery"`ਨੂੰ ਸਵੀਕਾਰ ਕਰ ਲੈਂਦਾ ਹੈ। Python
ਕਲਾਇੰਟ ਇਸ ਘਾਟ ਨੂੰ ਇੱਕ ਛੋਟੀ `known()` ਜਾਂਚ ਨਾਲ ਪੂਰਾ ਕਰਦੇ ਹਨ ਜੋ ਨਤੀਜਾ ਦਿਖਾਉਣ ਦੀ ਬਜਾਏ
ਗ਼ਲਤੀ ਪੈਦਾ ਕਰਦੀ ਹੈ। `test_result_type.py` ਅਸਲ ਸਰਵਰ ਦੇ ਖ਼ਿਲਾਫ਼ ਦੋਵੇਂ ਮਾਮਲਿਆਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ
।

## ਜਾਰੀ-ਕਾਰਵਾਈ ਦੀ ਸਥਿਤੀ ਸੁਰੱਖਿਅਤ ਕਰੋ

> [!WARNING]
> HTTP ਮੋਡ ਵਿੱਚ ਸਿਖਲਾਈ ਲਈ ਜਨਤਕ ਪਛਾਣਾਂ ਵਰਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ `Bearer local-alice` ਅਤੇ
> `Bearer local-bob`। ਇਹ ਉਤਪਾਦਨ-ਪੱਧਰੀ ਪ੍ਰਮਾਣੀਕਰਨ ਨਹੀਂ ਹਨ: ਕੋਈ ਹੋਰ ਸਥਾਨਕ
> ਉਪਭੋਗਤਾ ਕਿਸੇ ਵੀ ਪਛਾਣ ਦਾ ਰੂਪ ਧਾਰ ਸਕਦਾ ਹੈ। ਲਿਸਨਰ ਸਿਰਫ਼ ਲੂਪਬੈਕ 'ਤੇ ਬਾਈਂਡ ਹੁੰਦੇ ਹਨ, Host ਨੂੰ ਸੀਮਿਤ ਕਰਦੇ ਹਨ,
> ਅਤੇ ਬ੍ਰਾਊਜ਼ਰ Origin ਹੈਡਰ ਰੱਦ ਕਰਦੇ ਹਨ। ਇਨ੍ਹਾਂ ਨੂੰ ਬਾਹਰਲੇ ਨੈੱਟਵਰਕ ਲਈ ਖੋਲ੍ਹੋ ਜਾਂ ਟਨਲ ਨਾ ਕਰੋ।

ਸਰਵਰ ਇਸ ਸਥਾਨਕ ਹੱਦ 'ਤੇ ਪਛਾਣ ਤੈਅ ਕਰਦਾ ਹੈ, ਕਦੇ ਵੀ `clientInfo`
ਜਾਂ ਟੂਲ ਆਰਗੂਮੈਂਟ ਤੋਂ ਨਹੀਂ। STDIO ਪ੍ਰਕਿਰਿਆ ਦੀ ਹੱਦ ਵਰਤਦਾ ਹੈ ਅਤੇ `local-process`.
ਉਤਪਾਦਨ ਤੈਨਾਤੀਆਂ ਲਈ ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਪ੍ਰਮਾਣਿਤ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਅਤੇ ਹਰ ਕਾਲ ਲਈ
ਅਧਿਕਾਰ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।

| ਇੰਪਲੀਮੈਂਟੇਸ਼ਨ | ਸਥਿਤੀ ਦੀ ਸੁਰੱਖਿਆ |
| --- | --- |
| Python | `RequestStateSecurity` ਬੇਤਰਤੀਬ ਪ੍ਰਕਿਰਿਆ-ਸਥਾਨਕ ਕੁੰਜੀ, ਮਿਆਦ-ਪੁੱਗਣ, SDK ਬੇਨਤੀ-ਬਾਈਂਡਿੰਗ ਅਤੇ ਕਾਲਰ-ਬਾਈਂਡਿੰਗ ਕਾਲਬੈਕ ਨਾਲ। |
| TypeScript | `createRequestStateCodec` ਬੇਤਰਤੀਬ ਕੁੰਜੀ ਅਤੇ ਮਿਆਦ-ਪੁੱਗਣ ਨਾਲ; ਹਸਤਾਖਰਿਤ ਵਿਧੀ/ਕਾਲਰ-ਬਾਈਂਡਿੰਗ ਅਤੇ ਸੁਰੱਖਿਅਤ ਟੂਲ/ਵਿਸ਼ਾ ਮੁੱਲਾਂ ਦੀ ਮੁੜ ਕੋਸ਼ਿਸ਼ 'ਤੇ ਜਾਂਚ ਹੁੰਦੀ ਹੈ। ਟੋਕਨ ਹਸਤਾਖਰਿਤ ਹੈ, **ਏਨਕ੍ਰਿਪਟ ਕੀਤਾ ਹੋਇਆ ਨਹੀਂ**. |
| C# | ASP.NET Core ਦੀ ਅਸਥਾਈ, ਸਮਾਂ-ਸੀਮਿਤ ਡਾਟਾ ਸੁਰੱਖਿਆ; ਸੁਰੱਖਿਅਤ ਕਾਲਰ, ਵਿਧੀ, ਟੂਲ ਅਤੇ ਵਿਸ਼ੇ ਦੀ ਮੁੜ ਕੋਸ਼ਿਸ਼ 'ਤੇ ਜਾਂਚ। ਉਪਭੋਗਤਾ ਦੇ ਪ੍ਰੋਫ਼ਾਈਲ ਵਿੱਚ ਕੋਈ ਕੁੰਜੀ ਨਹੀਂ ਲਿਖੀ ਜਾਂਦੀ। |

ਸਥਿਤੀ ਦਸ ਮਿੰਟਾਂ ਬਾਅਦ ਮਿਆਦ ਪੁੱਗ ਜਾਂਦੀ ਹੈ। ਟੈਸਟ `SAMPLE_STATE_TTL_SECONDS=1` ਨੂੰ
ਲੰਮਾ ਇੰਤਜ਼ਾਰ ਕੀਤੇ ਬਿਨਾਂ ਮਿਆਦ-ਪੁੱਗਣ ਦੀ ਜਾਂਚ ਕਰਨ ਲਈ ਸੈੱਟ ਕਰਦੇ ਹਨ। ਮੁੜ ਚਾਲੂ ਕਰਨ 'ਤੇ ਸਾਰੀਆਂ ਇੰਪਲੀਮੈਂਟੇਸ਼ਨਾਂ ਆਪਣੀਆਂ ਕੁੰਜੀਆਂ ਗੁਆ ਦਿੰਦੀਆਂ ਹਨ।
ਅਸਲ ਬਹੁ-ਇੰਸਟੈਂਸ ਤੈਨਾਤੀ ਲਈ ਸੁਰੱਖਿਅਤ ਢੰਗ ਨਾਲ ਸਾਂਝੀਆਂ ਕੀਤੀਆਂ ਕੁੰਜੀਆਂ ਅਤੇ
ਇਕਸਾਰ ਪਛਾਣ-ਹੱਦ ਦੀ ਲੋੜ ਹੈ।

ਟੋਕਨਾਂ ਨੂੰ ਕਲਾਇੰਟਾਂ ਲਈ ਅਪਾਰਦਰਸ਼ੀ ਰੱਖੋ ਅਤੇ ਉਨ੍ਹਾਂ ਵਿੱਚ ਗੁਪਤ ਜਾਣਕਾਰੀ ਨਾ ਪਾਓ। ਅਖੰਡਤਾ ਅਤੇ
ਮਿਆਦ-ਪੁੱਗਣ ਟੋਕਨ ਨੂੰ ਇਕ-ਵਾਰੀ ਵਰਤੋਂ ਵਾਲਾ ਨਹੀਂ ਬਣਾਉਂਦੀਆਂ। ਟੈਸਟ ਜਾਣ-ਬੁੱਝ ਕੇ ਇੱਕ ਵੈਧ
ਜਾਰੀ-ਕਾਰਵਾਈ ਨੂੰ ਦੁਬਾਰਾ ਵਰਤਦਾ ਹੈ ਅਤੇ ਉਹੀ ਨੁਕਸਾਨ-ਰਹਿਤ ਝਲਕ ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ। ਕੋਈ ਬਦਲਾਅ ਕਰਨ ਵਾਲੇ ਟੂਲ ਨੂੰ
ਟਿਕਾਊ, ਕਾਲਰ-ਬੱਧ ਆਈਡੈਂਪੋਟੈਂਸੀ ਜਾਂ ਲੈਣ-ਦੇਣ-ਅਧਾਰਿਤ ਨੌਂਸ ਖਪਤ ਦੀ ਲੋੜ ਹੋਵੇਗੀ।
ਇਨਪੁੱਟ ਦੀ ਜਾਂਚ ਅਤੇ ਉਪਭੋਗਤਾ ਦੀ ਸਹਿਮਤੀ, ਅਧਿਕਾਰ ਦੀ ਥਾਂ ਨਹੀਂ ਲੈਂਦੇ।

## ਵਿਹਾਰ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ

ਹਰ ਭਾਸ਼ਾ ਆਪਣੇ ਅਸਲ SDK ਸਰਵਰ ਦੇ ਖ਼ਿਲਾਫ਼ ਉਹੀ ਪੰਜ ਟੈਸਟ ਚਲਾਉਂਦੀ ਹੈ। ਇਹ ਜਾਂਚਦੇ ਹਨ
ਦੋਵੇਂ ਟ੍ਰਾਂਸਪੋਰਟ, ਅਸਲ SDK ਕਲਾਇੰਟ, ਘੋਸ਼ਿਤ ਸਮਰੱਥਾਵਾਂ, ਸਵੀਕਾਰ ਕਰਨਾ/ਇਨਕਾਰ ਕਰਨਾ/
ਰੱਦ ਕਰਨਾ, ਅਵੈਧ ਸ਼ੈਲੀਆਂ, ਗੁੰਮ ਜਵਾਬ, ਛੇੜਛਾੜ, ਕਾਲਰ/ਵਿਸ਼ੇ ਵਿੱਚ ਬਦਲਾਅ,
ਮਿਆਦ-ਪੁੱਗਣ ਅਤੇ ਸੁਰੱਖਿਅਤ ਮੁੜ ਵਰਤੋਂ। HTTP ਫਾਰਵਰਡਿੰਗ ਰਿਕਾਰਡਰ SDK ਕਲਾਇੰਟ ਦੀ
ਨਵੀਂ ਮੁੜ-ਕੋਸ਼ਿਸ਼ ID ਅਤੇ ਸਹੀ ਸਥਿਤੀ ਵਾਪਸੀ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ। ਟੈਸਟ ਸਿਰਫ਼
ਟੈਸਟ ਵੱਲੋਂ ਸ਼ੁਰੂ ਕੀਤੇ ਕਲਾਇੰਟ ਨੂੰ ਨਿਰਧਾਰਤ ਜਵਾਬ ਦਿੰਦੇ ਹਨ; ਆਮ ਕਲਾਇੰਟ ਉਪਭੋਗਤਾ ਦੀ ਚੋਣ ਦੀ ਉਡੀਕ ਕਰਦਾ ਹੈ।

ਹਰ ਸਰਵਰ ਲੱਭਣ ਅਤੇ ਸੂਚੀਬੱਧ ਕਰਨ ਲਈ ਆਧੁਨਿਕ ਮੋਡ ਵਿੱਚ Inspector 2.18.0 ਵਰਤੋ `preview_note`.
। ਰਿਕਾਰਡ ਕੀਤੀ Inspector 2.17.0 ਜਾਂਚ ਵਿੱਚ **ਟੂਲ ਖੋਜ**, ਦੀ ਜਾਂਚ ਹੋਈ ਸੀ,
ਨਾ ਕਿ ਇੰਟਰਐਕਟਿਵ MRTR ਮੁਕੰਮਲਤਾ; ਪੂਰੇ ਇਨਪੁੱਟ ਅਦਾਨ-ਪ੍ਰਦਾਨ ਲਈ SDK ਕਲਾਇੰਟ ਜਾਂ ਟੈਸਟ ਵਰਤੋ।

HTTP ਟੈਸਟ ਸਿਰਫ਼ ਸਰਵਰ ਦੇ ਅਸਲ `server/discover`
ਬੇਨਤੀ ਦਾ ਜਵਾਬ ਦੇਣ ਤੋਂ ਬਾਅਦ ਸ਼ੁਰੂ ਹੁੰਦੇ ਹਨ। ਸਾਂਝਾ `readiness.py` ਸਹਾਇਕ 20
ਸਕਿੰਟਾਂ ਤੱਕ ਬੈਕਆਫ਼ ਨਾਲ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਦਾ ਹੈ, ਫਿਰ ਆਖ਼ਰੀ ਗ਼ਲਤੀ ਨਾਲ ਅਸਫਲ ਹੁੰਦਾ ਹੈ, ਤਾਂ ਜੋ ਹੌਲੀ ਮਸ਼ੀਨ ਕਾਰਨ
ਗ਼ਲਤ ਅਸਫਲਤਾ ਨਾ ਹੋਵੇ। ਸਰਵਰ ਆਪਣਾ URL ਛਾਪਣ ਤੋਂ ਪਹਿਲਾਂ ਵੀ ਲਿਸਨ ਕਰਨਾ ਸ਼ੁਰੂ ਕਰ ਦਿੰਦੇ ਹਨ।

## ਪ੍ਰਮਾਣ-ਪੱਤਰ ਉਜਾਗਰ ਕੀਤੇ ਬਿਨਾਂ ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਪੁੱਛੋ

ਫਾਰਮ ਇਉਂ ਹੈ ਜਿਵੇਂ ਰਿਸੈਪਸ਼ਨਿਸਟ ਦਾ ਸਵਾਲ ਉੱਚੀ ਆਵਾਜ਼ ਵਿੱਚ ਜਵਾਬ ਦੇਣਾ: ਰਿਸੈਪਸ਼ਨਿਸਟ
ਤੁਹਾਡਾ ਜਵਾਬ ਸੁਣ ਕੇ ਅੱਗੇ ਪਹੁੰਚਾ ਦਿੰਦਾ ਹੈ। URL ਮੋਡ ਇਉਂ ਹੈ ਜਿਵੇਂ ਰਿਸੈਪਸ਼ਨਿਸਟ ਤੁਹਾਨੂੰ
ਬੈਂਕ ਦੇ ਨਿੱਜੀ ਬੂਥ ਵੱਲ ਭੇਜਦਾ ਹੈ। ਤੁਸੀਂ ਉਸ
ਬੂਥ ਵਿੱਚ ਆਪਣਾ PIN ਟਾਈਪ ਕਰਦੇ ਹੋ ਅਤੇ ਰਿਸੈਪਸ਼ਨਿਸਟ ਇਸਨੂੰ ਕਦੇ ਨਹੀਂ ਸੁਣਦਾ। ਵਾਪਸ ਆਉਣ 'ਤੇ,
ਰਿਸੈਪਸ਼ਨਿਸਟ ਬੈਂਕ ਨੂੰ ਮੁੜ ਪੁੱਛਦਾ ਹੈ ਅਤੇ ਬੈਂਕ ਦੱਸਦਾ ਹੈ ਕਿ ਤੁਸੀਂ ਕੰਮ ਪੂਰਾ ਕੀਤਾ ਜਾਂ ਨਹੀਂ।

ਇਸ ਲੈਬ ਵਿੱਚ, ਰਿਸੈਪਸ਼ਨਿਸਟ MCP ਕਲਾਇੰਟ ਹੈ, ਬੂਥ ਸਰਵਰ ਵੱਲੋਂ ਹੋਸਟ ਕੀਤਾ ਇੱਕ ਛੋਟਾ ਪੰਨਾ ਹੈ
ਜੋ ਚੱਲਦਾ ਹੈ `127.0.0.1`'ਤੇ, ਅਤੇ ਦੁਬਾਰਾ ਪੁੱਛਣਾ ਮੂਲ ਟੂਲ ਕਾਲ ਦੀ
ਮੁੜ ਕੋਸ਼ਿਸ਼ ਹੈ। `demo_forecast` ਟੂਲ ਨੂੰ ਬਣਾਵਟੀ ਪੂਰਵ-ਅਨੁਮਾਨ ਵਾਪਸ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਇੱਕ ਬਣਾਵਟੀ API ਕੁੰਜੀ
ਦੀ ਲੋੜ ਹੈ। ਕੁੰਜੀ ਕਲਾਇੰਟ, ਇਸਦੇ ਲੌਗਾਂ ਜਾਂ ਕਿਸੇ ਮਾਡਲ ਤੱਕ ਨਹੀਂ ਪਹੁੰਚਦੀ।
ਇਹ ਹਿੱਸਾ ਸਿਰਫ਼ Python ਵਿੱਚ ਲਾਗੂ ਕੀਤਾ ਗਿਆ ਹੈ।

### ਫਾਰਮ ਮੋਡ ਜਾਂ URL ਮੋਡ ਚੁਣੋ

| | ਫਾਰਮ ਮੋਡ (`preview_note`) | URL ਮੋਡ (`demo_forecast`) |
| --- | --- | --- |
| ਸਰਵਰ ਭੇਜਦਾ ਹੈ | `mode: "form"`, `message`, ਅਤੇ `requestedSchema` | `mode: "url"`, `message`, ਅਤੇ `url`; ਕੋਈ ਫ਼ੀਲਡ ਨਹੀਂ |
| ਵਿਅਕਤੀ ਜਵਾਬ ਦਿੰਦਾ ਹੈ | ਕਲਾਇੰਟ ਦੇ ਆਪਣੇ UI ਵਿੱਚ | ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਸਰਵਰ ਦੇ ਪੰਨੇ 'ਤੇ |
| ਕਲਾਇੰਟ ਵਾਪਸ ਭੇਜਦਾ ਹੈ | `accept` ਨਾਲ `content`, `decline`, ਜਾਂ `cancel` | `accept` (ਸਿਰਫ਼ ਸਹਿਮਤੀ), `decline`, ਜਾਂ `cancel`; ਕੋਈ ਸਮੱਗਰੀ ਨਹੀਂ |
| ਜਵਾਬ ਕੌਣ ਵੇਖਦਾ ਹੈ | ਪਹਿਲਾਂ ਕਲਾਇੰਟ, ਫਿਰ ਸਰਵਰ | ਸਿਰਫ਼ ਸਰਵਰ |
| ਇਸ ਲਈ ਵਰਤੋ | ਗੈਰ-ਸੰਵੇਦਨਸ਼ੀਲ ਚੋਣਾਂ, ਜਿਵੇਂ ਨੋਟ ਦੀ ਸ਼ੈਲੀ | ਪਾਸਵਰਡ, API ਕੁੰਜੀਆਂ, ਪਹੁੰਚ ਟੋਕਨ, ਭੁਗਤਾਨ ਪ੍ਰਮਾਣ-ਪੱਤਰ |
| ਕਲਾਇੰਟ ਦੀ ਸਹਿਮਤੀ | `elicitation.form` (ਇੱਕ ਖਾਲੀ `elicitation` ਆਬਜੈਕਟ ਦਾ ਮਤਲਬ ਵੀ ਫਾਰਮ ਹੀ ਹੈ) | `elicitation.url` |

> [!IMPORTANT]
> ਸਰਵਰ **ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ ਨਹੀਂ** ਪਾਸਵਰਡ, API ਕੁੰਜੀਆਂ, ਪਹੁੰਚ
> ਟੋਕਨ ਜਾਂ ਭੁਗਤਾਨ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਮੰਗਣ ਲਈ ਫਾਰਮ ਮੋਡ ਵਰਤਣੇ ਚਾਹੀਦੇ, ਅਤੇ **ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ** ਇਨ੍ਹਾਂ ਲਈ URL ਮੋਡ ਵਰਤਣਾ ਚਾਹੀਦਾ ਹੈ
> ([ਜਾਣਕਾਰੀ ਮੰਗਣਾ: ਉਪਭੋਗਤਾ ਨਾਲ ਗੱਲਬਾਤ ਦਾ ਮਾਡਲ](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> ਕਦੇ ਵੀ ਫਾਰਮ ਵਿੱਚ ਪਾਸਵਰਡ ਫ਼ੀਲਡ ਨਾ ਜੋੜੋ, ਭਾਵੇਂ ਸਿਰਫ਼ ਡੈਮੋ ਲਈ ਹੀ ਕਿਉਂ ਨਾ ਹੋਵੇ।

### ਅਦਾਨ-ਪ੍ਰਦਾਨ ਦੀ ਪਾਲਣਾ ਕਰੋ

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **ਸਹਿਮਤੀ ਦਿਓ.** ਕਲਾਇੰਟ ਘੋਸ਼ਿਤ ਕਰਦਾ ਹੈ
   `{"elicitation": {"form": {}, "url": {}}}` ਹਰ ਬੇਨਤੀ ਦੇ
   `_meta["io.modelcontextprotocol/clientCapabilities"]`ਵਿੱਚ। ਸਰਵਰ **ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ ਨਹੀਂ**
   ਅਜਿਹਾ ਮੋਡ ਭੇਜਣਾ ਚਾਹੀਦਾ ਜਿਸਦਾ ਕਲਾਇੰਟ ਸਮਰਥਨ ਨਹੀਂ ਕਰਦਾ
   ([ਸਮਰੱਥਾਵਾਂ](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   ਇਸ ਤੋਂ ਬਿਨਾਂ `url`ਸਰਵਰ ਗ਼ਲਤੀ ਵਾਪਸ ਕਰਦਾ ਹੈ `-32021` ਨਾਲ
   `data.requiredCapabilities` ਅਤੇ ਕੋਈ ਲਿੰਕ ਨਹੀਂ ਬਣਾਉਂਦਾ। ਫਾਰਮ ਦਾ ਵਿਕਲਪ ਨਹੀਂ ਹੈ,
   ਕਿਉਂਕਿ ਗੁਪਤ ਜਾਣਕਾਰੀ ਲਈ ਫਾਰਮ ਮੋਡ ਨਹੀਂ ਵਰਤਿਆ ਜਾ ਸਕਦਾ। Python SDK ਜਦੋਂ ਵੀ ਤੁਸੀਂ ਕੋਈ
   ਦਿੰਦੇ ਹੋ, ਦੋਵੇਂ ਮੋਡਾਂ ਦਾ ਇਸ਼ਤਿਹਾਰ ਕਰਦਾ ਹੈ `elicitation_callback`ਇਸ ਲਈ `url_client.py` ਰੱਦ ਕਰਦਾ ਹੈ
   ਉਹ ਫਾਰਮ ਬੇਨਤੀਆਂ ਜਿਨ੍ਹਾਂ ਨੂੰ ਇਹ ਦਿਖਾਉਂਦਾ ਨਹੀਂ।
2. **ਅਪਾਰਦਰਸ਼ੀ ਢੰਗ ਨਾਲ ਜੋੜੋ.** ਲਿੰਕ ਦਾ ਅੰਤ 32 ਅੱਖਰਾਂ ਦੀ ਬੇਤਰਤੀਬ ID ਨਾਲ ਹੁੰਦਾ ਹੈ। ਇਸ ਵਿੱਚ
   ਕੋਈ ਉਪਭੋਗਤਾ ਨਾਮ, ਸ਼ਹਿਰ ਜਾਂ ਕੁੰਜੀ ਨਹੀਂ ਹੁੰਦੀ। ਸਰਵਰ ਮਾਲਕ ਅਤੇ ਮਿਆਦ-ਪੁੱਗਣ ਨੂੰ ਆਪਣੀ
   ਮੈਮੋਰੀ ਵਿੱਚ ਰੱਖਦਾ ਹੈ ਅਤੇ ਉਹੀ ID `requestState`ਵਿੱਚ ਪਾਉਂਦਾ ਹੈ, ਜੋ `MCPServer` ਇਸ ਤਰ੍ਹਾਂ ਸੀਲ ਕਰਦਾ ਹੈ ਕਿ
   ਕਲਾਇੰਟ ਇਸਨੂੰ ਪੜ੍ਹ ਜਾਂ ਬਦਲ ਨਹੀਂ ਸਕਦਾ।
3. **ਸਹਿਮਤੀ ਮੰਗੋ.** ਕਲਾਇੰਟ ਦਿਖਾਉਂਦਾ ਹੈ ਕਿ ਕਿਹੜਾ ਸਰਵਰ ਪੁੱਛ ਰਿਹਾ ਹੈ, ਕਾਰਨ ਕੀ ਹੈ,
   ਪੂਰਾ URL ਅਤੇ ਹਾਈਲਾਈਟ ਕੀਤਾ ਹੋਸਟ, ਨਾਲ ਹੀ Punycode, ਟੈਕਸਟ
   ਤੋਂ ਪਹਿਲਾਂ, `@`ਅਤੇ ਗੈਰ-HTTPS ਪੰਨਿਆਂ ਲਈ ਚੇਤਾਵਨੀਆਂ। ਸਿਰਫ਼ `open` ਬ੍ਰਾਊਜ਼ਰ ਖੋਲ੍ਹਦਾ ਹੈ; ਹੋਰ ਕੋਈ ਵੀ
   ਜਵਾਬ ਰੱਦ ਕਰਨਾ ਹੁੰਦਾ ਹੈ। ਕਲਾਇੰਟ ਕਦੇ ਵੀ URL ਜਾਂ ਇਸਦਾ ਮੈਟਾਡਾਟਾ ਪ੍ਰਾਪਤ ਨਹੀਂ ਕਰਦਾ।
4. **ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਪੂਰਾ ਕਰੋ.** ਪੰਨਾ ਕੁੰਜੀ ਸਿਰਫ਼ ਉਸੇ ਵਿਅਕਤੀ ਤੋਂ ਸਵੀਕਾਰ ਕਰਦਾ ਹੈ
   ਜਿਸਨੇ ਬੇਨਤੀ ਸ਼ੁਰੂ ਕੀਤੀ, ਸਿਰਫ਼ ਆਪਣੇ ਹੀ ਮੂਲ ਤੋਂ ਅਤੇ ਸਿਰਫ਼ ਇੱਕ ਵਾਰ।
5. **ਨਤੀਜੇ ਲਈ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰੋ.** `accept` ਦਾ ਮਤਲਬ ਹੈ “ਮੈਂ ਸਹਿਮਤ ਹਾਂ,” ਨਾ ਕਿ “ਮੈਂ ਪੂਰਾ ਕਰ ਲਿਆ ਹੈ।”
   ਕਲਾਇੰਟ ਮੂਲ `tools/call` ਨੂੰ ਨਵੀਂ JSON-RPC ID ਨਾਲ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਦਾ ਹੈ,
   ਉਹੀ ਆਰਗੂਮੈਂਟਾਂ, ਬਿਲਕੁਲ ਉਹੀ `requestState`ਅਤੇ `inputResponses.connect`.
   ਸਰਵਰ ਆਪਣੇ ਸਟੋਰ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ। ਜੇ ਪੰਨੇ 'ਤੇ ਕੰਮ ਪੂਰਾ ਨਹੀਂ ਹੋਇਆ, ਤਾਂ ਸਰਵਰ
   ਉਸੇ ਲਿੰਕ ਨਾਲ ਇੱਕ ਹੋਰ `input_required` ਵਾਪਸ ਕਰਦਾ ਹੈ ਅਤੇ ਕਲਾਇੰਟ
   ਦੁਬਾਰਾ ਸਹਿਮਤੀ ਨਹੀਂ ਮੰਗਦਾ
   ([URL ਮੋਡ ਬੇਨਤੀਆਂ](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

ਰੀਵਿਜ਼ਨ 2026-07-28 ਨੇ ਹਟਾ ਦਿੱਤਾ `notifications/elicitation/complete` ਅਤੇ
`elicitationId` ਫ਼ੀਲਡ। ਕਲਾਇੰਟ ਮੂਲ
ਬੇਨਤੀ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਕੇ ਨਤੀਜਾ ਜਾਣਦਾ ਹੈ, ਅਤੇ ਮੁੜ ਕੋਸ਼ਿਸ਼ਾਂ ਨੂੰ ਜੋੜਨ ਵਾਲੇ ਸਰਵਰ ਆਪਣਾ ਪਛਾਣਕਰਤਾ
`requestState` ([ਤਬਦੀਲੀ-ਸੂਚੀ ਦੀ ਐਂਟਰੀ 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
ਵੱਲੋਂ ਭੇਜਦੇ ਹਨ। ਪੂਰਾ ਹੋਣ ਦੀ ਸੂਚਨਾ ਦੀ ਉਡੀਕ ਨਾ ਕਰੋ।

### URL-ਮੋਡ ਲੈਬ ਚਲਾਓ

ਵਿੱਚ `solution/python`, ਨਾਲ
[Python ਹੱਲ](solution/python/README.md) ਸਰਗਰਮ ਹੋਣ 'ਤੇ:

```powershell
python -W error url_client.py
```

ਟਾਈਪ ਕਰੋ `open`. ਤੁਹਾਡਾ ਡਿਫ਼ਾਲਟ ਬ੍ਰਾਊਜ਼ਰ ਪੰਨਾ ਖੋਲ੍ਹਦਾ ਹੈ। ਇਸ ਤਰ੍ਹਾਂ ਸਾਈਨ ਇਨ ਕਰੋ: `local-process`,
ਇੱਕ ਮਨਘੜਤ ਕੁੰਜੀ ਦਾਖਲ ਕਰੋ, ਜਿਵੇਂ `demo-key-12345` (8-64 ਅੱਖਰ, ਅੰਕ, ਹਾਈਫਨ ਜਾਂ
ਅੰਡਰਸਕੋਰ), ਅਤੇ ਚੁਣੋ **Connect**. ਟਰਮੀਨਲ 'ਤੇ ਵਾਪਸ ਜਾਓ ਅਤੇ Enter ਦਬਾਓ।
ਹਰ ਵਾਰ ਚਲਾਉਣ 'ਤੇ ਪੋਰਟ ਅਤੇ ਲਿੰਕ ID ਵੱਖਰੀ ਹੁੰਦੀ ਹੈ:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

ਜੇ ਤੁਸੀਂ ਪੂਰਾ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ Enter ਦਬਾਉਂਦੇ ਹੋ, ਤਾਂ ਤੁਹਾਨੂੰ ਦੂਜੀ
`input_required` ਲਾਈਨ ਅਤੇ `The server says the browser step isn't finished yet.`
ਦੁਬਾਰਾ ਚਲਾਓ ਅਤੇ ਟਾਈਪ ਕਰੋ `decline` ਇੱਕ ਸਪਸ਼ਟ ਗੈਰ-ਸਫਲਤਾ ਨਤੀਜਾ ਵੇਖਣ ਲਈ:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

ਇਸ ਦੀ ਵਰਤੋਂ ਕਰੋ `--no-browser` ਬ੍ਰਾਊਜ਼ਰ ਖੋਲ੍ਹਣ ਦੀ ਬਜਾਏ URL ਦਿਖਾਉਣ ਲਈ। HTTP ਲਈ,
ਚਲਾਓ `python -W error url_server.py --http` ਇੱਕ ਟਰਮੀਨਲ ਵਿੱਚ ਅਤੇ
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` ਦੂਜੇ ਵਿੱਚ।
ਕਲਾਇੰਟ ਭੇਜਦਾ ਹੈ `Bearer local-alice`, ਇਸ ਲਈ ਪੰਨੇ 'ਤੇ ਇਸ ਤਰ੍ਹਾਂ ਸਾਈਨ ਇਨ ਕਰੋ: `local-alice`.
ਇਹ ਸਿਖਲਾਈ ਵਾਲੇ ਸਾਈਨ-ਇਨ ਜਨਤਕ ਹਨ; ਅਸਲੀ ਪੰਨਾ ਆਪਣਾ ਸਾਈਨ-ਇਨ ਵਰਤਦਾ ਹੈ, ਜਿਵੇਂ
OpenID Connect ਸੈਸ਼ਨ।

### ਲੈਬ ਸੁਰੱਖਿਆ ਨਿਯਮਾਂ ਦੀ ਪਾਲਣਾ ਕਿਵੇਂ ਕਰਦੀ ਹੈ

ਸਾਰੇ ਨਿਯਮ ਇਸ ਤੋਂ ਲਏ ਗਏ ਹਨ
[ਇਲਿਸਿਟੇਸ਼ਨ ਪੰਨੇ](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
ਜਦੋਂ ਤੱਕ ਹੋਰ ਨਹੀਂ ਦੱਸਿਆ ਗਿਆ।

| ਨਿਯਮ | ਲਾਜ਼ਮੀਪਣ | ਇਸ ਲੈਬ ਵਿੱਚ |
| --- | --- | --- |
| ਦਿਖਾਓ ਕਿ ਜਾਣਕਾਰੀ ਕਿਹੜਾ ਸਰਵਰ ਮੰਗ ਰਿਹਾ ਹੈ | ਕਲਾਇੰਟ **MUST** | ਪ੍ਰੋਂਪਟ ਸਰਵਰ ਅਤੇ ਉਸਦਾ ਟ੍ਰਾਂਸਪੋਰਟ ਦੱਸਦਾ ਹੈ। |
| ਇਨਕਾਰ ਕਰਨ ਅਤੇ ਰੱਦ ਕਰਨ ਦੇ ਸਪਸ਼ਟ ਵਿਕਲਪ ਦਿਓ | ਕਲਾਇੰਟ **MUST** | `decline` ਅਤੇ `cancel` ਪ੍ਰੋਂਪਟ 'ਤੇ; `cancel` ਉਡੀਕ ਦੌਰਾਨ। |
| URL ਜਾਂ ਇਸਦੇ ਮੈਟਾਡਾਟਾ ਨੂੰ ਪਹਿਲਾਂ ਤੋਂ ਪ੍ਰਾਪਤ ਨਾ ਕਰੋ | ਕਲਾਇੰਟ **MUST NOT** | ਕਲਾਇੰਟ ਕਦੇ ਵੀ ਪੰਨੇ ਨਾਲ ਕਨੈਕਟ ਨਹੀਂ ਕਰਦਾ; ਟੈਸਟ ਪੰਨੇ ਦੀ ਹਰ ਬੇਨਤੀ ਗਿਣਦੇ ਹਨ। |
| ਸਪਸ਼ਟ ਸਹਿਮਤੀ ਤੋਂ ਬਿਨਾਂ URL ਨਾ ਖੋਲ੍ਹੋ | ਕਲਾਇੰਟ **MUST NOT** | ਸਿਰਫ਼ `open` ਬ੍ਰਾਊਜ਼ਰ ਖੋਲ੍ਹਦਾ ਹੈ। |
| ਸਹਿਮਤੀ ਤੋਂ ਪਹਿਲਾਂ ਪੂਰਾ URL ਦਿਖਾਓ | ਕਲਾਇੰਟ **MUST** | `Full URL:` ਲਾਈਨ, ਜਿਸ ਵਿੱਚ ਗੈਰ-ASCII ਅੱਖਰਾਂ ਨੂੰ ਐਸਕੇਪ ਕੀਤਾ ਗਿਆ ਹੋਵੇ। |
| ਡੋਮੇਨ ਨੂੰ ਉਭਾਰੋ; Punycode ਬਾਰੇ ਚੇਤਾਵਨੀ ਦਿਓ | ਕਲਾਇੰਟ **SHOULD** | `Destination: >>> host <<<` ਅਤੇ ਚੇਤਾਵਨੀਆਂ। |
| URL ਇਸ ਤਰ੍ਹਾਂ ਖੋਲ੍ਹੋ ਕਿ ਕਲਾਇੰਟ ਅਤੇ ਮਾਡਲ ਸਮੱਗਰੀ ਜਾਂ ਇਨਪੁੱਟ ਨਾ ਵੇਖ ਸਕਣ | ਕਲਾਇੰਟ **MUST** | ਸਿਸਟਮ ਬ੍ਰਾਊਜ਼ਰ ਇਸਨੂੰ ਖੋਲ੍ਹਦਾ ਹੈ; ਕਲਾਇੰਟ ਕਦੇ ਵੀ ਪੰਨਾ ਨਹੀਂ ਪੜ੍ਹਦਾ। |
| URL ਵਿੱਚ ਅੰਤ-ਉਪਭੋਗਤਾ ਦਾ ਡੇਟਾ ਜਾਂ ਪਹਿਲਾਂ ਤੋਂ ਪ੍ਰਮਾਣਿਤ ਪਹੁੰਚ ਨਾ ਹੋਵੇ | ਸਰਵਰ **MUST NOT** | ਲਿੰਕ ਵਿੱਚ ਸਿਰਫ਼ ਇੱਕ ਬੇਤਰਤੀਬ ID ਹੁੰਦੀ ਹੈ; ਪੰਨੇ ਲਈ ਫਿਰ ਵੀ ਸਾਈਨ ਇਨ ਲਾਜ਼ਮੀ ਹੈ। |
| ਕਦਮ ਪੂਰਾ ਕਰਨ ਵਾਲਾ ਉਪਭੋਗਤਾ ਉਹੀ ਹੋਵੇ ਜਿਸਨੇ ਇਸਨੂੰ ਸ਼ੁਰੂ ਕੀਤਾ ਸੀ | ਸਰਵਰ **MUST** | ਪੰਨੇ ਦਾ ਸਾਈਨ-ਇਨ ਉਸ ਕਾਲਰ ਨਾਲ ਮੇਲ ਖਾਣਾ ਚਾਹੀਦਾ ਹੈ ਜਿਸਨੇ ਲਿੰਕ ਬਣਾਇਆ ਸੀ। |
| ਇਲਿਸਿਟੇਸ਼ਨ ਨੂੰ ਕਲਾਇੰਟ ਅਤੇ ਉਪਭੋਗਤਾ ਦੀ ਪਛਾਣ ਨਾਲ ਬੰਨ੍ਹੋ | ਸਰਵਰ **MUST** | ਲਿੰਕ ਅਤੇ ਸੀਲਬੰਦ `requestState` ਕਾਲਰ ਨਾਲ ਬੰਨ੍ਹੇ ਹੋਏ ਹਨ। |
| ਕ੍ਰੈਡੈਂਸ਼ਲ ਕਲਾਇੰਟ ਰਾਹੀਂ ਨਹੀਂ ਲੰਘਦੇ; ਸਰਵਰ ਉਹਨਾਂ ਨੂੰ ਕਲਾਇੰਟ ਨੂੰ ਨਹੀਂ ਭੇਜਦਾ | **MUST** ([OAuth ਫ਼ਲੋਜ਼ ਵਾਲਾ ਭਾਗ](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | ਟੂਲ ਦਾ ਨਤੀਜਾ ਸਿਰਫ਼ ਇਹ ਦੱਸਦਾ ਹੈ ਕਿ ਕੁੰਜੀ ਸਰਵਰ 'ਤੇ ਹੀ ਰਹੀ। |
| ਇਨਕਾਰ ਅਤੇ ਰੱਦ ਕਰਨ ਦੀ ਸਥਿਤੀ ਸੰਭਾਲੋ | ਸਰਵਰ **MUST** | ਸਰਵਰ ਲਿੰਕ ਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ ਅਤੇ ਇੱਕ ਗਲਤੀ ਨਤੀਜਾ ਵਾਪਸ ਕਰਦਾ ਹੈ। |
| ਵਿਕਾਸ ਤੋਂ ਬਾਹਰ HTTPS ਵਰਤੋ | ਸਰਵਰ **SHOULD** | ਲੂਪਬੈਕ HTTP ਸਿਰਫ਼ ਇਸ ਲੈਬ ਲਈ ਹੈ। |

ਇਹ ਚੋਣਾਂ ਅਭਿਆਸ ਲਈ ਹਨ, ਪ੍ਰੋਟੋਕੋਲ ਦੇ ਨਿਯਮ ਨਹੀਂ: ਹਰ ਲਿੰਕ ਇੱਕ ਵਾਰ ਕੰਮ ਕਰਦਾ ਹੈ ਅਤੇ
ਦਸ ਮਿੰਟਾਂ ਬਾਅਦ ਬੇਨਤੀ ਦੀ ਸਥਿਤੀ ਨਾਲ ਮਿਆਦ ਪੁੱਗ ਜਾਂਦੀ ਹੈ, ਅਤੇ ਪੰਨਾ ਜਾਂਚਦਾ ਹੈ `Host`
ਅਤੇ `Origin` ਅਤੇ ਭੇਜਦਾ ਹੈ `no-store` ਅਤੇ ਇੱਕ ਪਾਬੰਦੀਸ਼ੁਦਾ Content Security Policy।
URL ਮੋਡ ਤੀਜੀ-ਧਿਰ ਦੀ ਸੇਵਾ ਨਾਲ ਕਨੈਕਟ ਕਰਦਾ ਹੈ; ਇਹ MCP ਸਰਵਰ ਵਿੱਚ ਸਾਈਨ-ਇਨ ਨਹੀਂ ਹੈ।
ਸਰਵਰਾਂ ਨੂੰ **MUST NOT** ਆਪਣੇ ਉਪਭੋਗਤਾਵਾਂ ਨੂੰ ਅਧਿਕਾਰਤ ਕਰਨ ਲਈ URL ਮੋਡ 'ਤੇ ਨਿਰਭਰ ਕਰਨਾ ਚਾਹੀਦਾ।

### URL ਮੋਡ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ

ਵਿੱਚ `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

ਇਹ ਉਮੀਦ ਕਰੋ `Ran 27 tests` ਅਤੇ `OK`. ਟੈਸਟ ਇੰਜੈਕਟ ਕੀਤੇ callbacks ਰਾਹੀਂ ਵਿਅਕਤੀ ਦੀ ਤਰਫ਼ੋਂ ਜਵਾਬ ਦਿੰਦੇ ਹਨ
ਅਤੇ ਸਥਾਨਕ HTTP ਕਲਾਇੰਟ ਨਾਲ ਬ੍ਰਾਊਜ਼ਰ ਵਾਂਗ ਕੰਮ ਕਰਦੇ ਹਨ, ਇਸ ਲਈ ਕੋਈ ਅਸਲੀ ਬ੍ਰਾਊਜ਼ਰ
ਨਹੀਂ ਖੁੱਲ੍ਹਦਾ।

| ਕੀ ਸਾਬਤ ਹੁੰਦਾ ਹੈ | ਵਿੱਚ ਟੈਸਟ `test_url_mode.py` ਜਦੋਂ ਤੱਕ ਹੋਰ ਨਹੀਂ ਦੱਸਿਆ ਗਿਆ |
| --- | --- |
| ਸਥਾਨਕ ਚੋਣ-ਸਹਿਮਤੀ | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| ਸਹੀ ਮੰਜ਼ਿਲ ਅਤੇ ਸਹਿਮਤੀ | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| ਪਹਿਲਾਂ ਤੋਂ ਪ੍ਰਾਪਤੀ ਨਹੀਂ | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| ਅਪਾਰਦਰਸ਼ੀ ਸਹਸੰਬੰਧ | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| ਰਾਜ਼ ਕਲਾਇੰਟ ਤੋਂ ਬਾਹਰ ਰਹਿੰਦਾ ਹੈ | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| ਨਤੀਜੇ ਲਈ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼; ਕੋਈ `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| ਫਾਰਮ ਬਨਾਮ URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| ਇਨਕਾਰ ਇੱਕ ਸਪਸ਼ਟ ਗੈਰ-ਸਫਲਤਾ ਹੈ | `test_decline_discards_the_link_and_a_replay_starts_over` |
| ਉਹੀ ਉਪਭੋਗਤਾ ਸ਼ੁਰੂ ਕਰਦਾ ਅਤੇ ਪੂਰਾ ਕਰਦਾ ਹੈ | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| ਅਣਜਾਣ `resultType` ਅਵੈਧ ਹੈ | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### ਸਮਾਨਤਾ ਅਭਿਆਸ (Java)

URL-ਮੋਡ ਕਲਾਇੰਟ ਨੂੰ Java SDK ਦੇ ਆਧੁਨਿਕ API ਲਈ ਪੋਰਟ ਕਰੋ
(`io.modelcontextprotocol.modern`). ਇੱਕ ਹੱਲਸ਼ੁਦਾ ਉਦਾਹਰਨ ਇੱਥੇ ਹੈ
[Java URL-ਮੋਡ ਕਲਾਇੰਟ](solution/java/README.md). ਇਹ ਸਿਰਫ਼ ਕਲਾਇੰਟ ਹੈ; ਇਹ ਗੱਲ ਕਰਦਾ ਹੈ
Python ਨਾਲ `url_server.py`.

1. ਹਰ ਬੇਨਤੀ ਦੀਆਂ ਕਲਾਇੰਟ ਸਮਰੱਥਾਵਾਂ ਵਿੱਚ `elicitation.url` ਦਾ ਇਸ਼ਤਿਹਾਰ ਦਿਓ।
2. ਜਦੋਂ ਕੋਈ ਟੂਲ ਵਾਪਸ ਕਰਦਾ ਹੈ `input_required` URL-ਮੋਡ ਬੇਨਤੀ ਨਾਲ, ਤਾਂ ਇਹ ਦਿਖਾਓ
   ਸਰਵਰ ਦਾ ਨਾਮ, ਪੂਰਾ URL ਅਤੇ ਹੋਸਟ, ਫਿਰ ਪੜ੍ਹੋ `open`, `decline`, ਜਾਂ
   `cancel`.
3. URL ਸਿਰਫ਼ ਇਸ ਤੋਂ ਬਾਅਦ ਖੋਲ੍ਹੋ `open`, ਨਾਲ `java.awt.Desktop.browse` ਜਾਂ ਇਸਨੂੰ
   ਦਿਖਾਓ। ਕਲਾਇੰਟ ਵੱਲੋਂ ਇਸਨੂੰ ਕੋਈ HTTP ਬੇਨਤੀ ਨਾ ਭੇਜੋ।
4. ਮੂਲ ਨੂੰ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰੋ `tools/call` ਨਵੀਂ ਬੇਨਤੀ ID, ਉਹੀ
   ਆਰਗੂਮੈਂਟਾਂ, ਬਿਲਕੁਲ ਉਹੀ `requestState`, ਅਤੇ `inputResponses.connect`.
5. ਕਿਸੇ ਵੀ `resultType` ਤੋਂ ਇਲਾਵਾ `complete` ਜਾਂ `input_required`.
6. ਇਸ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰੋ `url_server.py --http` ਅਤੇ ਜਾਂਚੋ ਕਿ ਇਹ ਉਹੀ
   `complete:` ਅਤੇ `error: decline:` ਲਾਈਨਾਂ ਛਾਪਦਾ ਹੈ ਜੋ Python ਕਲਾਇੰਟ ਛਾਪਦਾ ਹੈ।

ਹੱਲਸ਼ੁਦਾ ਉਦਾਹਰਨ ਵਿੱਚ 4 JUnit ਟੈਸਟ ਹਨ, ਅਤੇ `parity_check.py` 6 ਦ੍ਰਿਸ਼ ਚਲਾਉਂਦਾ ਹੈ
ਜੋ Java ਅਤੇ Python ਦੇ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟਾਂ ਦੀ ਲਾਈਨ-ਦਰ-ਲਾਈਨ ਤੁਲਨਾ ਕਰਦੇ ਹਨ। ਇੱਕ ਘਾਟ ਬਾਕੀ ਹੈ:
Java SDK 2.2.0 ਬਿਨਾਂ `resultType` ਦੇ ਨਤੀਜੇ ਨੂੰ ਸਵੀਕਾਰ ਕਰਦਾ ਹੈ `complete`, ਭਾਵੇਂ ਉਹ
2026-07-28 ਸਰਵਰ ਤੋਂ ਹੋਵੇ, ਅਤੇ ਇੱਕ ਸਮਾਨਤਾ ਟੈਸਟ ਇਸਨੂੰ ਦਰਜ ਕਰਦਾ ਹੈ। ਅਸਲੀ ਬ੍ਰਾਊਜ਼ਰ ਖੋਲ੍ਹਣਾ
**UNVERIFIED**; ਆਟੋਮੈਟਿਕ ਜਾਂਚਾਂ ਵਰਤਦੀਆਂ ਹਨ `--no-browser`.

## ਇਹ ਕਿਸਦੀ ਥਾਂ ਲੈਂਦਾ ਹੈ

ਇਲਿਸਿਟੇਸ਼ਨ ਮੌਜੂਦਾ
[MRTR ਪੈਟਰਨ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
ਇਹ ਬਰਤਰਫ਼ ਕੀਤੇ Sampling ਜਾਂ Roots payloads ਨੂੰ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੇ API ਵਿੱਚ ਨਹੀਂ ਬਦਲਦਾ।
ਮਾਡਲ ਜਨਰੇਸ਼ਨ ਲਈ ਮੌਜੂਦਾ ਵਰਤੋ
[ਸਿੱਧੇ-ਪ੍ਰਦਾਤਾ ਕਲਾਇੰਟ](../03-llm-client/README.md) ਜਾਂ
[ਸਿੱਧੇ ਮਾਡਲ ਨੂੰ ਕਾਲ ਕਰੋ (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
ਸੰਦਰਭ ਲਈ ਵਰਤੋ [ਮਨਜ਼ੂਰਸ਼ੁਦਾ ਦਸਤਾਵੇਜ਼ ਆਰਗੂਮੈਂਟ](../17-stateless-core/README.md).
ਵੇਖੋ [ਜਿੱਥੇ ਪਾਠ 3.14 ਨੇ](../14-sampling/README.md) ਅਤੇ
[ਬਰਤਰਫ਼ ਰਜਿਸਟਰੀ](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## ਸਰੋਤ ਦੀ ਉਤਪੱਤੀ

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  ਅਤੇ `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR ਗਾਈਡ](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  ਅਤੇ `packages/server/src/server/requestStateCodec.ts`
  ([ਸਰੋਤ](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  ਅਤੇ `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([ਸਰੋਤ](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URL ਮੋਡ ਸਥਾਪਤ ਕੀਤੇ ਹੋਏ `mcp==2.3.0` ਟਾਈਪਾਂ `ElicitRequestURLParams` ਅਤੇ
  `InputRequiredResult` (`mcp_types/_types.py`). ਕਲਾਇੰਟ ਸਮਰੱਥਾ ਆਉਂਦੀ ਹੈ
  ਤੋਂ `ClientSession` (`mcp/client/session.py`), ਜੋ ਫਾਰਮ ਅਤੇ URL ਮੋਡਾਂ ਦਾ ਐਲਾਨ ਇਕੱਠੇ ਕਰਦਾ ਹੈ
  ਜਦੋਂ ਵੀ ਕੋਈ `elicitation_callback` ਸੈੱਟ ਹੋਵੇ।
- ਵਿਸ਼ੇਸ਼ਤਾ: [ਇਲਿਸਿਟੇਸ਼ਨ](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [ਬਹੁ-ਰਾਊਂਡ-ਟ੍ਰਿਪ ਬੇਨਤੀਆਂ (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` ਨਿਯਮ](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  ਅਤੇ [ਤਬਦੀਲੀ-ਸੂਚੀ](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

ਦਰਜ ਕੀਤੇ ਰਨ ਅਤੇ ਸੀਮਾਵਾਂ ਇੱਥੇ ਹਨ [ਮਾਈਗ੍ਰੇਸ਼ਨ ਰਿਪੋਰਟ](../../working/mcp-2026-07-28-migration.md).
ਵਾਪਸ ਜਾਓ [ਮੋਡੀਊਲ ਸਿੱਖਣ ਮਾਰਗ](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->