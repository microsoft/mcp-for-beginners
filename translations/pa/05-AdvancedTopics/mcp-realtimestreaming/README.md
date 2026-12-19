# MCP ਰਾਹੀਂ ਰੀਅਲ-ਟਾਈਮ ਡਾਟਾ ਪ੍ਰੋਸੈਸ ਕਰੋ

> ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਚੱਲਣਯੋਗ ਉਦਾਹਰਨਾਂ Python ਵਰਤਦੀਆਂ ਹਨ **3.13.17** ਅਤੇ `mcp` **2.3.0** ਇਸ ਤੋਂ
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**ਪੜਾਅ 5 · ਉੱਨਤ · ਅੰਦਾਜ਼ਨ 60–120 ਮਿੰਟ**, ਸੈੱਟਅੱਪ, ਡਾਊਨਲੋਡ ਅਤੇ
ਕਲਾਊਡ ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ ਤੋਂ ਇਲਾਵਾ। ਪੂਰਾ ਕਰੋ [ਮੋਡੀਊਲ 09](../../09-CaseStudy/README.md)
ਅਤੇ ਤਿਆਰ ਕਰੋ [ਸਥਾਨਕ ਟੈਸਟ ਵਾਤਾਵਰਨ](../README.md#run-and-validate).
ਬ੍ਰੋਕਰ ਇੱਕ ਸੇਵਾ ਹੈ ਜੋ ਐਪਲੀਕੇਸ਼ਨਾਂ ਵਿਚਕਾਰ ਇਵੈਂਟ ਪ੍ਰਾਪਤ ਅਤੇ ਵੰਡਦੀ ਹੈ।
Pulsar ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਇਹ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦੀ ਹੈ ਕਿ ਖਪਤਕਾਰ ਸੁਨੇਹੇ ਕਿਵੇਂ ਸਾਂਝੇ ਕਰਦੇ ਅਤੇ ਸਵੀਕਾਰ ਕਰਦੇ ਹਨ।
ਸਰਵਰ-ਸੈਂਟ ਇਵੈਂਟਸ (SSE) ਇੱਕ ਤਰੀਕਾ ਹੈ ਜਿਸ ਨਾਲ ਸਰਵਰ HTTP ਉੱਤੇ ਇਵੈਂਟ ਭੇਜਦਾ ਹੈ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

- ਬ੍ਰੋਕਰ ਡਾਟਾ ਸਟ੍ਰੀਮਿੰਗ ਅਤੇ MCP ਜਵਾਬ ਸਟ੍ਰੀਮਿੰਗ ਵਿਚਕਾਰ ਫ਼ਰਕ ਪਛਾਣੋ।
- ਬੇਨਤੀ-ਦਾਇਰੇ ਵਾਲੀ ਪ੍ਰਗਤੀ ਨਾਲ ਸੀਮਿਤ ਇਵੈਂਟ ਬੈਚ ਪ੍ਰੋਸੈਸ ਕਰੋ।
- ਬੈਕਪ੍ਰੈਸ਼ਰ, ਰੱਦ ਕਰਨਾ, ਕ੍ਰਮ ਅਤੇ ਮੁੜ ਚਲਾਉਣ ਦੀਆਂ ਨੀਤੀਆਂ ਲਾਗੂ ਕਰੋ।
- ਟਾਸਕ ਹੈਂਡਲ, ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਅਤੇ ਬੇਨਤੀ ਪ੍ਰਗਤੀ ਵਿੱਚੋਂ ਚੋਣ ਕਰੋ, ਅਤੇ
  ਹਰੇਕ ਦੀ ਨਾਕਾਮੀ ਤੋਂ ਉਭਰੋ।
- Kafka/Pulsar ਏਕੀਕਰਨ ਨੂੰ ਇੱਕ ਅੰਤਰ-ਕਾਰਜਸ਼ੀਲ MCP ਐਂਡਪੌਇੰਟ ਦੇ ਪਿੱਛੇ ਡਿਜ਼ਾਈਨ ਕਰੋ।

## ਉਦਾਹਰਨ ਚਲਾਓ

ਸ਼ੁਰੂ ਕਰੋ `stream_observations` ਵਿੱਚ
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). ਇਹ 1-10
ਕਲਪਿਤ ਨਿਰੀਖਣਾਂ ਨੂੰ ਪ੍ਰੋਸੈਸ ਕਰਦਾ ਹੈ, ਹਰ ਇੱਕ ਤੋਂ ਬਾਅਦ ਪ੍ਰਗਤੀ ਦੱਸਦਾ ਹੈ ਅਤੇ ਅੰਤਿਮ
ਸੰਰਚਿਤ ਨਤੀਜਾ ਵਾਪਸ ਕਰਦਾ ਹੈ। ਇਹ ਕਲਪਿਤ ਮੁੱਲ ਸਪਸ਼ਟ ਟੈਸਟ ਫਿਕਸਚਰ ਹਨ,
ਬ੍ਰੋਕਰ ਫੇਲ੍ਹ ਹੋਣ ਵੇਲੇ ਵਰਤਿਆ ਜਾਣ ਵਾਲਾ ਉਤਪਾਦਨ ਬਦਲ ਨਹੀਂ।

ਇਸ ਤੋਂ `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

ਟੈਸਟ ਅਧਿਕਾਰਤ SDK ਰਾਹੀਂ ਕਾਲ ਕਰਦਾ ਹੈ, ਨਿਰੀਖਣਾਂ ਦਾ ਕ੍ਰਮ ਅਤੇ
ਤਿੰਨ ਪ੍ਰਗਤੀ ਅੱਪਡੇਟਾਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ ਅਤੇ ਅੰਤਿਮ `resultType: "complete"`.
ਕਲਾਇੰਟ ਆਉਟਪੁੱਟ ਵਿੱਚ ਤਿੰਨ ਨਿਰੀਖਣਾਂ ਵਾਲਾ ਨਤੀਜਾ ਲੱਭੋ, ਜਿਨ੍ਹਾਂ ਦੇ
ਕ੍ਰਮ ਮੁੱਲ `0`, `1`ਅਤੇ `2`ਹਨ। ਜੇ Python ਇੰਪੋਰਟ ਫੇਲ੍ਹ ਹੋਵੇ, ਤਾਂ
ਵਾਤਾਵਰਨ ਨੂੰ [ਮੋਡੀਊਲ ਸੈੱਟਅੱਪ](../README.md#run-and-validate).
ਤੋਂ ਸਰਗਰਮ ਕਰੋ। [ਕਤਾਰ ਅਡੈਪਟਰ](../../../../05-AdvancedTopics/samples/queue_transport.py) ਸੀਮਿਤ
ਇੱਕ-ਸੁਨੇਹੇ ਵਾਲੀਆਂ ਕਤਾਰਾਂ ਅਤੇ ਨਿਰਧਾਰਤ ਟ੍ਰਾਂਸਪੋਰਟ ਸਫ਼ਾਈ ਦਿਖਾਉਂਦਾ ਹੈ।

## ਤਿੰਨ ਵੱਖ-ਵੱਖ ਸਟ੍ਰੀਮਾਂ

| ਸਟ੍ਰੀਮ | ਉਦੇਸ਼ | ਮਿਆਦ |
| --- | --- | --- |
| ਬ੍ਰੋਕਰ ਟੌਪਿਕ | ਟਿਕਾਊ ਇਵੈਂਟ ਅਤੇ ਚੈੱਕਪੌਇੰਟ | MCP ਤੋਂ ਸੁਤੰਤਰ |
| ਟੂਲ ਜਵਾਬ/ਪ੍ਰਗਤੀ | ਇੱਕ ਕਾਰਵਾਈ ਦਾ ਕੰਮ ਰਿਪੋਰਟ ਕਰੋ | ਉਹ ਬੇਨਤੀ |
| `subscriptions/listen` | ਚੋਣਵੇਂ ਤੌਰ 'ਤੇ ਸਰਗਰਮ ਕੀਤੀਆਂ ਤਬਦੀਲੀ ਸੂਚਨਾਵਾਂ | ਇੱਕ POST ਸਟ੍ਰੀਮ |

ਮਨਮਾਨੀ ਟੈਲੀਮੈਟਰੀ ਨੂੰ MCP ਸਰੋਤ-ਤਬਦੀਲੀ ਸੂਚਨਾਵਾਂ ਵਜੋਂ ਨਾ ਭੇਜੋ ਅਤੇ ਨਾ ਹੀ
ਕਿਸੇ ਟੂਲ ਬੇਨਤੀ ਨੂੰ ਆਮ ਬ੍ਰੋਕਰ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਵਜੋਂ ਹਮੇਸ਼ਾ ਖੁੱਲ੍ਹਾ ਰੱਖੋ। ਸੀਮਿਤ
ਸਵਾਲ, ਸਨੈਪਸ਼ਾਟ ਜਾਂ ਐਪਲੀਕੇਸ਼ਨ ਲਈ ਢੁਕਵੇਂ ਸਰਵਰ-ਜਾਰੀ ਕਰਸਰ ਹੈਂਡਲ ਦਿਓ।
ਹੈਂਡਲਾਂ ਦੀ ਮਿਆਦ ਖ਼ਤਮ ਹੋਣਯੋਗ ਅਤੇ ਰੱਦ ਕਰਨਯੋਗ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ, ਅਤੇ ਹਰ ਵਰਤੋਂ 'ਤੇ ਅਧਿਕਾਰ ਜਾਂਚਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ।

MCP ਵਿੱਚ ਕਨੈਕਸ਼ਨ-ਵਿਆਪੀ ਸ਼ੁਰੂਆਤੀਕਰਨ ਜਾਂ ਪ੍ਰੋਟੋਕੋਲ ਸੈਸ਼ਨ ਨਹੀਂ ਹੁੰਦਾ। ਟੁੱਟੀ ਹੋਈ
ਜਵਾਬ ਸਟ੍ਰੀਮ ਆਪਣੇ ਨਾਲ ਚੱਲ ਰਹੀ ਬੇਨਤੀ ਗੁਆ ਦਿੰਦੀ ਹੈ; ਮੌਜੂਦਾ Streamable HTTP
SSE ਇਵੈਂਟ ID ਰਾਹੀਂ ਮੁੜ ਸ਼ੁਰੂ ਨਹੀਂ ਕਰਦਾ ਜਾਂ `Last-Event-ID`। ਐਪਲੀਕੇਸ਼ਨ ਕਰਸਰ
ਜਾਣ-ਬੁੱਝ ਕੇ ਮੁੜ ਚਲਾਉਣ ਦਾ ਸਹਾਰਾ ਦੇ ਸਕਦਾ ਹੈ, ਪਰ ਇਹ ਟ੍ਰਾਂਸਪੋਰਟ ਦੀ ਮੁੜ-ਸ਼ੁਰੂਆਤ ਨਹੀਂ ਹੈ।

## ਬਾਅਦ ਵਿੱਚ ਮੁੜ ਪੁੱਛੋ, ਤਬਦੀਲੀ ਹੋਣ 'ਤੇ ਮੈਨੂੰ ਦੱਸੋ, ਜਾਂ ਦੱਸੋ ਕਿ ਕੰਮ ਕਿਵੇਂ ਚੱਲ ਰਿਹਾ ਹੈ

ਜਦੋਂ ਕਲਾਇੰਟ ਸਿਰਫ਼ ਜਵਾਬ ਦੀ ਉਡੀਕ ਨਹੀਂ ਕਰ ਸਕਦਾ, ਤਾਂ ਉਹ ਤਿੰਨ ਵਿੱਚੋਂ ਇੱਕ
ਸਵਾਲ ਪੁੱਛ ਰਿਹਾ ਹੁੰਦਾ ਹੈ। MCP 2026-07-28 ਹਰ ਇੱਕ ਦਾ ਜਵਾਬ ਵੱਖਰੇ ਢੰਗ ਨਾਲ ਦਿੰਦਾ ਹੈ, ਅਤੇ ਹਰ
ਢੰਗ ਵੱਖਰੇ ਤਰੀਕੇ ਨਾਲ ਫੇਲ੍ਹ ਹੁੰਦਾ ਹੈ। ਚੋਣ ਆਪਣੇ ਸਵਾਲ ਅਨੁਸਾਰ ਕਰੋ, ਨਾ ਕਿ
“ਸਟ੍ਰੀਮਿੰਗ” ਸ਼ਬਦ ਅਨੁਸਾਰ:

| ਪੈਟਰਨ | MCP ਵਿਧੀ | ਵਰਤੀ ਜਾਣ ਵਾਲੀ ਸਟ੍ਰੀਮ | ਕੌਣ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ | ਨਾਕਾਮੀ 'ਤੇ ਕੀ ਹੁੰਦਾ ਹੈ | ਕਲਾਇੰਟ ਅੱਗੇ ਕੀ ਕਰਦਾ ਹੈ | ਲੈਬ |
| --- | --- | --- | --- | --- | --- | --- |
| **ਬਾਅਦ ਵਿੱਚ ਮੁੜ ਪੁੱਛੋ** | Tasks ਐਕਸਟੈਂਸ਼ਨ, `io.modelcontextprotocol/tasks`. ਇਹ ਬੀਟਾ ਐਕਸਟੈਂਸ਼ਨ ਹੈ ਜਿਸਨੂੰ ਤੁਸੀਂ ਚੋਣਵੇਂ ਤੌਰ 'ਤੇ ਲੈਂਦੇ ਹੋ, ਕੋਰ ਪ੍ਰੋਟੋਕੋਲ ਨਹੀਂ। ਇੱਕ ਕਾਲ ਟਾਸਕ ਹੈਂਡਲ ਵਾਪਸ ਕਰਦੀ ਹੈ; ਫਿਰ ਤੁਸੀਂ ਵਰਤਦੇ ਹੋ `tasks/get`, `tasks/update`, ਅਤੇ `tasks/cancel`. | ਕੋਈ ਸਟ੍ਰੀਮ ਖੁੱਲ੍ਹੀ ਨਹੀਂ ਰੱਖੀ ਜਾਂਦੀ। ਹਰ ਪੋਲ ਆਪਣੀ ਜਵਾਬ ਸਟ੍ਰੀਮ ਵਾਲੀ ਛੋਟੀ ਬੇਨਤੀ ਹੁੰਦੀ ਹੈ। | ਕਲਾਇੰਟ ਐਕਸਟੈਂਸ਼ਨ ਦਾ ਐਲਾਨ ਕਰਦਾ ਹੈ। ਸਰਵਰ ਹਰ ਬੇਨਤੀ ਲਈ ਫ਼ੈਸਲਾ ਕਰਦਾ ਹੈ ਕਿ ਹੈਂਡਲ ਵਾਪਸ ਕਰਨਾ ਹੈ ਜਾਂ ਨਹੀਂ। | ਕਿਸੇ ਹੋਰ ਕਾਲਰ ਦਾ `tasks/get` ਮਿਲਦਾ ਹੈ `-32602`। ਇੱਕ `tasks/cancel` ਸਵੀਕਾਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਜਦੋਂ ਟਾਸਕ ਹਾਲੇ ਵੀ `working`. | ਟਾਸਕ ID ਨੂੰ ਟਿਕਾਊ ਸਟੋਰੇਜ ਵਿੱਚ ਰੱਖੋ ਅਤੇ ਇਸ ਅੰਤਰਾਲ 'ਤੇ ਪੋਲ ਕਰੋ `pollIntervalMs` ਜਦੋਂ ਤੱਕ ਟਾਸਕ ਅੰਤਿਮ ਸਥਿਤੀ 'ਤੇ ਨਾ ਪਹੁੰਚ ਜਾਵੇ। | [Tasks ਲੈਬ](../mcp-tasks/README.md#run-the-lab) |
| **ਕੈਟਾਲੌਗ ਬਦਲਣ 'ਤੇ ਮੈਨੂੰ ਦੱਸੋ** | ਕੋਰ `subscriptions/listen`, ਜਿਵੇਂ ਕਿ `toolsListChanged` ਜਾਂ `resourceSubscriptions`ਵਰਗੇ ਫ਼ਿਲਟਰਾਂ ਨਾਲ, ਇੱਕ ਸਵੀਕ੍ਰਿਤੀ ਅਤੇ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ID ਵਾਲੀਆਂ ਸੂਚਨਾਵਾਂ। | ਸੁਣਨ ਦੀ ਬੇਨਤੀ ਦੀ ਆਪਣੀ ਲੰਬੇ ਸਮੇਂ ਤੱਕ ਖੁੱਲ੍ਹੀ ਰਹਿਣ ਵਾਲੀ ਜਵਾਬ ਸਟ੍ਰੀਮ। | ਕਲਾਇੰਟ, ਉਹ ਸੂਚਨਾ ਕਿਸਮਾਂ ਦੱਸ ਕੇ ਜੋ ਉਹ ਚਾਹੁੰਦਾ ਹੈ। | ਸਟ੍ਰੀਮ ਬਿਨਾਂ ਕਿਸੇ `subscriptions/listen` ਨਤੀਜੇ ਦੇ ਖ਼ਤਮ ਹੋ ਜਾਂਦੀ ਹੈ। ਇਸ ਦੇ ਬੰਦ ਹੋਣ ਦੌਰਾਨ ਹੋਈ ਤਬਦੀਲੀ ਮੁੜ ਨਹੀਂ ਭੇਜੀ ਜਾਂਦੀ। | ਨਵੀਂ ਬੇਨਤੀ ID ਨਾਲ ਮੁੜ ਸੁਣੋ, ਨਵੀਂ ਸਵੀਕ੍ਰਿਤੀ ਦੀ ਉਡੀਕ ਕਰੋ, ਫਿਰ ਉਸ ਡਾਟੇ ਨੂੰ ਮੁੜ ਪੜ੍ਹੋ ਜਿਸ 'ਤੇ ਤੁਸੀਂ ਨਿਰਭਰ ਕਰਦੇ ਹੋ। | [Subscriptions ਲੈਬ](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **ਮੈਨੂੰ ਦੱਸੋ ਕਿ ਇਹ ਬੇਨਤੀ ਕਿਵੇਂ ਚੱਲ ਰਹੀ ਹੈ** | ਕੋਰ `notifications/progress`, ਉਸ `progressToken` ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ ਜੋ ਬੇਨਤੀ ਨੇ `_meta`. | ਵਿੱਚ ਭੇਜਿਆ ਸੀ | ਉਸ ਇੱਕ ਬੇਨਤੀ ਦੀ ਜਵਾਬ ਸਟ੍ਰੀਮ। `progressToken`ਕਲਾਇੰਟ, ਇੱਕ | ਭੇਜ ਕੇ। ਸਰਵਰ ਫ਼ੈਸਲਾ ਕਰਦਾ ਹੈ ਕਿ ਰਿਪੋਰਟ ਕਰਨੀ ਹੈ ਜਾਂ ਨਹੀਂ। | ਪ੍ਰਗਤੀ 2 ਵਿੱਚੋਂ 2 ਤੱਕ ਪਹੁੰਚਣ ਮਗਰੋਂ ਜਵਾਬ ਗੁੰਮ ਜਾਂਦਾ ਹੈ। ਕੋਈ ਵੀ ਸਟ੍ਰੀਮ ਮੁੜ ਸ਼ੁਰੂ ਨਹੀਂ ਕਰਦਾ ਜਾਂ ਜਵਾਬ ਮੁੜ ਨਹੀਂ ਭੇਜਦਾ। | [ਨਤੀਜਾ ਜਾਣਨ ਲਈ ਮੁੜ ਪੜ੍ਹੋ, ਜਾਂ ਨਵੀਂ ਬੇਨਤੀ ID ਨਾਲ ਨਵੀਂ ਬੇਨਤੀ ਭੇਜੋ। ਲਿਖਣ ਵਾਲੀ ਕਾਰਵਾਈ ਨਾਲ ਇੱਕ ਓਪਰੇਸ਼ਨ ਕੁੰਜੀ ਭੇਜੋ।](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Subscriptions ਲੈਬ, ਕਾਲ ਸਟ੍ਰੀਮ
ਤੁਸੀਂ ਇਨ੍ਹਾਂ ਨੂੰ ਇਕੱਠੇ ਵਰਤ ਸਕਦੇ ਹੋ। Subscriptions ਲੈਬ ਸੁਣਨ ਵਾਲੀ ਸਟ੍ਰੀਮ ਖੁੱਲ੍ਹੀ ਰੱਖਦੀ ਹੈ
ਜਦੋਂ ਇਹ ਪ੍ਰਗਤੀ ਦੱਸਣ ਵਾਲੇ ਟੂਲ ਨੂੰ ਕਾਲ ਕਰਦੀ ਹੈ, ਅਤੇ ਕਲਾਇੰਟ ਦੋਹਾਂ ਨੂੰ `subscriptionId` ਅਤੇ `progressToken`.

### ਟ੍ਰੇਸ ਕੈਪਚਰ ਕਰੋ ਅਤੇ ਜਾਂਚੋ

ਹੇਠਾਂ ਦਿੱਤਾ ਹਰ ਨਾਕਾਮੀ ਟ੍ਰੇਸ ਲੈਬਾਂ ਦੇ ਆਪਣੇ ਸਰਵਰ ਕੋਡ ਦੀ ਅਸਲ ਚਾਲ ਤੋਂ ਆਉਂਦਾ ਹੈ,
ਹੱਥ ਨਾਲ ਲਿਖੀ ਉਦਾਹਰਨ ਤੋਂ ਨਹੀਂ। [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) ਚਲਾਉਂਦਾ ਹੈ
ਹਰ ਦ੍ਰਿਸ਼ ਨੂੰ ਵੱਖਰੀ Python ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ, ਹਰ ਸੁਨੇਹਾ ਦਰਜ ਕਰਦਾ ਹੈ ਅਤੇ
ਇੱਕ ਨਾਕਾਮੀ ਪੈਦਾ ਕਰਦਾ ਹੈ। `05-AdvancedTopics/mcp-realtimestreaming/traces`ਤੋਂ ਚਲਾਓ:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` ਦੋਹਾਂ ਲੈਬਾਂ ਨੂੰ ਮੁੜ ਚਲਾਉਂਦਾ ਹੈ ਅਤੇ ਨਵੀਂ ਕੈਪਚਰ ਦੀ ਸੰਭਾਲੀ ਹੋਈ
ਫਿਕਸਚਰਾਂ ਨਾਲ ਤੁਲਨਾ ਕਰਦਾ ਹੈ। ਇਹ `Checked 3 fixtures: a fresh capture of each lab matches.`
ਸਕ੍ਰਿਪਟ ਨੂੰ ਬਿਨਾਂ `--check` ਚਲਾਓ ਤਾਂ ਜੋ ਲੈਬ ਬਦਲਣ 'ਤੇ ਫਿਕਸਚਰ ਮੁੜ ਲਿਖੇ ਜਾ ਸਕਣ।
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) ਸਿਰਫ਼ ਸੰਭਾਲੇ ਹੋਏ ਫਿਕਸਚਰ ਪੜ੍ਹਦਾ ਹੈ, ਇਸ ਲਈ ਇਸਨੂੰ
ਨੈੱਟਵਰਕ ਦੀ ਲੋੜ ਨਹੀਂ। ਇਹ `Ran 19 tests` ਅਤੇ `OK`ਨਾਲ ਖ਼ਤਮ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਹਰ ਟੈਸਟ ਦਾ ਨਾਮ
ਉਸ ਦਾਅਵੇ ਮੁਤਾਬਕ ਹੈ ਜਿਸਦੀ ਇਹ ਜਾਂਚ ਕਰਦਾ ਹੈ, ਜਿਵੇਂ
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

ਹਰ ਅੰਸ਼ ਨੂੰ ਪ੍ਰਤੀ ਸੁਨੇਹਾ ਇੱਕ ਲਾਈਨ ਵਿੱਚ ਸੰਖੇਪ ਕੀਤਾ ਗਿਆ ਹੈ:

- `->` ਕਲਾਇੰਟ ਤੋਂ ਸਰਵਰ ਵੱਲ ਹੈ, `<-` ਸਰਵਰ ਤੋਂ ਕਲਾਇੰਟ ਵੱਲ ਹੈ, ਅਤੇ `XX` ਸਰਵਰ ਦਾ
  ਸੁਨੇਹਾ ਹੈ ਜਿਸਨੂੰ ਟੈਸਟ ਰੀਲੇਅ ਨੇ ਛੱਡ ਦਿੱਤਾ।
- `#` ਲਾਈਨਾਂ ਦਿਖਾਉਂਦੀਆਂ ਹਨ ਕਿ ਕਲਾਇੰਟ ਐਪ ਨੇ ਕੀ ਦੇਖਿਆ, ਜਾਂ ਲੈਬ ਨੇ ਕਿਹੜਾ ਕਦਮ ਚੁੱਕਿਆ।
- ਅੰਸ਼ਾਂ ਵਿੱਚੋਂ ਇਹ ਹਟਾਏ ਗਏ ਹਨ: `jsonrpc`, ਪ੍ਰਤੀ-ਬੇਨਤੀ `_meta` (ਪ੍ਰੋਟੋਕੋਲ ਵਰਜਨ,
  ਕਲਾਇੰਟ ਜਾਣਕਾਰੀ ਅਤੇ ਸਮਰੱਥਾਵਾਂ), ਕੈਸ਼ ਹਿੰਟ, TTL, ਟਾਸਕ ਟਾਈਮਸਟੈਂਪ,
  `isError: false`, ਸਮੱਗਰੀ `type`, ਅਤੇ ਸਰੋਤ ਦਾ `uri` ਅਤੇ `mimeType` ਵਿੱਚ
  ਪੜ੍ਹਨ ਦੇ ਨਤੀਜੇ। ਇਸ ਤੋਂ ਇਲਾਵਾ, `server/discover` ਅਤੇ `tools/list`
  ਆਦਾਨ-ਪ੍ਰਦਾਨ ਵੀ ਹਟਾਏ ਗਏ ਹਨ। ਇਨ੍ਹਾਂ ਵਿੱਚ `progressToken` ਅਤੇ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ID ਰੱਖੇ ਗਏ ਹਨ। ਫਿਕਸਚਰਾਂ
  ਵਿੱਚ ਹਰ ਸੁਨੇਹਾ ਹੈ, ਅਤੇ `test_readme_excerpts_come_from_the_fixtures`
  ਹਰ ਅੰਸ਼-ਲਾਈਨ ਦੀ ਉਨ੍ਹਾਂ ਨਾਲ ਜਾਂਚ ਕਰਦਾ ਹੈ।

### ਨਾਕਾਮੀ ਟ੍ਰੇਸ: ਬਾਅਦ ਵਿੱਚ ਮੁੜ ਪੁੱਛੋ

ਸਰੋਤ: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
ਇਸ ਤੋਂ ਕੈਪਚਰ ਕੀਤਾ ਗਿਆ [Python Tasks ਲੈਬ](../mcp-tasks/solution/python/README.md)
ਮੈਮੋਰੀ ਵਿੱਚ Streamable HTTP ਉੱਤੇ। ਹਰ `->` ਅਤੇ `<-` ਜੋੜਾ ਇੱਕ POST ਅਤੇ ਇਸਦੇ
HTTP ਜਵਾਬ ਦਾ ਹੁੰਦਾ ਹੈ। Alice ਅਤੇ Bob ਵੱਖਰੇ ਕਲਾਇੰਟ ਹਨ, ਜਿਨ੍ਹਾਂ ਦੇ ਆਪਣੇ ਬੇਅਰਰ
ਟੋਕਨ ਹਨ, ਇਸ ਲਈ ਦੋਵੇਂ ਬੇਨਤੀ ID 1 ਤੋਂ ਸ਼ੁਰੂ ਕਰਦੇ ਹਨ; `server/discover`. `<taskId>`
ਬੇਤਰਤੀਬ ਟਾਸਕ ID ਦੀ ਥਾਂ ਲੈਂਦਾ ਹੈ ਅਤੇ ਫਿਕਸਚਰ ਕਦੇ ਵੀ `Authorization`
ਹੈਡਰ ਦਰਜ ਨਹੀਂ ਕਰਦਾ।

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**ਇਹ ਕੀ ਦਿਖਾਉਂਦਾ ਹੈ:** ਟਾਸਕ ਹੈਂਡਲ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਨਹੀਂ ਹੁੰਦਾ, ਅਤੇ ਰੱਦ ਕਰਨ ਦੀ
ਸਵੀਕ੍ਰਿਤੀ ਦਾ ਮਤਲਬ ਕੰਮ ਖ਼ਤਮ ਹੋਣਾ ਨਹੀਂ ਹੈ। Bob ਨੂੰ ਇਨਕਾਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਅਤੇ Alice ਦਾ ਟਾਸਕ
ਬਣਿਆ ਰਹਿੰਦਾ ਹੈ `working` ਜਦ ਤੱਕ ਬਾਅਦ ਵਾਲਾ ਪੋਲ `cancelled`.

ਦਿਖਾਉਂਦਾ ਨਹੀਂ। ਇੱਕ `tasks/get` ਜਵਾਬ ਵਿੱਚ, `resultType: "complete"` ਜਵਾਬ ਦਾ ਹੀ ਵਰਣਨ ਕਰਦਾ ਹੈ,
ਅਤੇ `status` ਟਾਸਕ ਦਾ ਵਰਣਨ ਕਰਦਾ ਹੈ। ਇਹ ਨਿਯਮ
[Tasks specification](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [ਟਾਸਕ ਰੱਦ ਕਰਨਾ](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  “ਸਫ਼ਲ ਹੋਣ 'ਤੇ, ਸਰਵਰ **ਜ਼ਰੂਰ** ਖਾਲੀ
  ਨਤੀਜੇ ਨਾਲ ਬੇਨਤੀ ਦੀ ਸਵੀਕ੍ਰਿਤੀ ਦੇਵੇ।” ਟਾਸਕ ਦੀ ਦਿਸਣ ਵਾਲੀ ਸਥਿਤੀ "**ਹੋ ਸਕਦੀ ਹੈ** ਬਣੀ ਰਹੇ `working` (ਜਾਂ ਕੋਈ
  ਹੋਰ ਗੈਰ-ਅੰਤਿਮ ਸਥਿਤੀ) ਸਵੀਕ੍ਰਿਤੀ ਤੋਂ ਬਾਅਦ ਵੀ।” “ਰੱਦ ਕਰਨਾ
  **ਸਹਿਯੋਗਾਤਮਕ**: ਬੇਨਤੀ ਇਰਾਦੇ ਦਾ ਸੰਕੇਤ ਦਿੰਦੀ ਹੈ, ਅਤੇ ਸਰਵਰ ਫ਼ੈਸਲਾ ਕਰਦਾ ਹੈ ਕਿ ਇਸਨੂੰ
  ਕਦੋਂ ਅਤੇ ਕਿਵੇਂ ਮੰਨਣਾ ਹੈ।”
- [ਸੁਰੱਖਿਆ ਸੰਬੰਧੀ ਵਿਚਾਰ](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  “ਸਰਵਰਾਂ ਨੂੰ **ਜ਼ਰੂਰ** ਹਰੇਕ ਟਾਸਕ-ਸੰਬੰਧੀ ਬੇਨਤੀ 'ਤੇ ਪ੍ਰਮਾਣਿਕਤਾ ਅਤੇ ਅਧਿਕਾਰ ਜਾਂਚਾਂ
  ਕਰਨੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ ਤਾਂ ਜੋ ਇਹ ਯਕੀਨੀ ਬਣੇ ਕਿ ਕਲਾਇੰਟ ਨੂੰ ਕਿਸੇ
  ਟਾਸਕ ਤੱਕ ਪਹੁੰਚਣ ਦੀ ਇਜਾਜ਼ਤ ਹੈ।”
- [ਟਾਸਕ ਪੋਲਿੰਗ](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  “ਕਲਾਇੰਟਾਂ ਨੂੰ **ਚਾਹੀਦਾ ਹੈ ਕਿ ਉਹ** ਟਾਸਕ ID ਨੂੰ ਟਿਕਾਊ ਸਟੋਰੇਜ ਵਿੱਚ ਸੰਭਾਲਣ ਤਾਂ ਜੋ ਪੋਲਿੰਗ
  ਕ੍ਰੈਸ਼ ਜਾਂ ਰੀਸਟਾਰਟ ਤੋਂ ਬਾਅਦ ਮੁੜ ਸ਼ੁਰੂ ਹੋ ਸਕੇ।”

“ਅਵੈਧ ਜਾਂ ਗੈਰ-ਮੌਜੂਦ `taskId`” ਲਈ, specification ਦੇ
[ਪ੍ਰੋਟੋਕੋਲ ਗ਼ਲਤੀ ਨਿਯਮ](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
ਕਹਿੰਦੇ ਹਨ, “ਸਰਵਰਾਂ ਨੂੰ **ਜ਼ਰੂਰ** ਇਹ ਗ਼ਲਤੀ `tasks/get`ਲਈ ਵਾਪਸ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ”, ਜਿਸਦਾ ਮਤਲਬ ਹੈ `-32602`।
Specification ਕਿਸੇ ਹੋਰ ਕਾਲਰ ਦੇ ਟਾਸਕ ਲਈ ਗ਼ਲਤੀ ਪਰਿਭਾਸ਼ਿਤ ਨਹੀਂ ਕਰਦੀ। ਇਹੀ
`-32602` ਵਾਪਸ ਕਰਨਾ ਲੈਬ ਦਾ
[ਤਰੀਕਾ ਹੈ](../mcp-tasks/README.md#practice-in-this-lab), ਤਾਂ ਜੋ ਕਾਲਰ ਇਹ
ਨਾ ਜਾਣ ਸਕੇ ਕਿ ਕਿਸੇ ਹੋਰ ਦਾ ਟਾਸਕ ਮੌਜੂਦ ਹੈ ਜਾਂ ਨਹੀਂ। Specification ਇਹ ਵੀ ਦਿੰਦੀ ਹੈ ਕਿ ਕਲਾਇੰਟ
ਚਲਾਉਣ ਮਗਰੋਂ ਪੋਲਿੰਗ ਰੋਕ ਸਕਦਾ ਹੈ। `tasks/cancel`। ਜੇ ਨਤੀਜਾ ਤੁਹਾਡੇ ਲਈ ਮਹੱਤਵਪੂਰਨ ਹੈ, ਤਾਂ
ਪੋਲਿੰਗ ਜਾਰੀ ਰੱਖੋ: ਕੰਮ ਹਾਲੇ ਵੀ ਪੂਰਾ ਹੋ ਸਕਦਾ ਹੈ `completed`.

### ਨਾਕਾਮੀ ਟ੍ਰੇਸ: ਕੈਟਾਲੌਗ ਬਦਲਣ 'ਤੇ ਮੈਨੂੰ ਦੱਸੋ

ਸਰੋਤ:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
ਇਸ ਤੋਂ ਕੈਪਚਰ ਕੀਤਾ ਗਿਆ [subscriptions ਲੈਬ](../../03-GettingStarted/19-subscriptions/README.md)
ਅਧਿਕਾਰਤ SDK ਦੀਆਂ ਮੈਮੋਰੀ-ਅੰਦਰਲੀ ਸਟ੍ਰੀਮਾਂ ਉੱਤੇ, ਜੋ ਉਹੀ ਸੁਨੇਹੇ ਲਿਜਾਂਦੀਆਂ ਹਨ ਜੋ
stdio ਲਿਜਾਂਦਾ ਹੈ। `A`, `writer`, ਅਤੇ `B` ਇੱਕ ਸਰਵਰ ਨਾਲ ਜੁੜੇ ਤਿੰਨ ਕਲਾਇੰਟ ਕਨੈਕਸ਼ਨ ਹਨ ਅਤੇ
ਇੱਕ ਬੋਰਡ ਹੈ। ਬੇਨਤੀ ID SDK ਦੀਆਂ ਆਪਣੀਆਂ ਹਨ ਅਤੇ ਕੁਝ ਵੀ ਢੱਕਿਆ ਨਹੀਂ ਗਿਆ।

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**ਇਹ ਕੀ ਦਿਖਾਉਂਦਾ ਹੈ:** ਨਵੀਂ ਸੁਣਨ ਵਾਲੀ ਸਟ੍ਰੀਮ ਨੂੰ ਨਵੀਂ ID ਅਤੇ ਨਵੀਂ
ਸਵੀਕ੍ਰਿਤੀ ਮਿਲਦੀ ਹੈ, ਪਰ ਉਹ ਤਬਦੀਲੀ ਨਹੀਂ ਜੋ ਇਸ ਤੋਂ ਖੁੰਝ ਗਈ ਸੀ। ਕਲਾਇੰਟ ਨੂੰ
`Missed during disconnect` ਬਾਰੇ ਸਿਰਫ਼ ਬੋਰਡ ਨੂੰ ਮੁੜ ਪੜ੍ਹ ਕੇ ਪਤਾ ਲੱਗਦਾ ਹੈ, ਜੋ
ਸੰਸ਼ੋਧਨ 0 ਤੋਂ ਸੰਸ਼ੋਧਨ 1 'ਤੇ ਚਲਾ ਗਿਆ।

ਇਹ ਨਿਯਮ
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
ਸਫ਼ੇ ਤੋਂ ਹਨ:

- [ਸਵੀਕ੍ਰਿਤੀ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  “ਸਰਵਰ ਨੂੰ **ਜ਼ਰੂਰ** ਭੇਜਣਾ ਚਾਹੀਦਾ ਹੈ `notifications/subscriptions/acknowledged` ਨੂੰ
  ਸਬਸਕ੍ਰਿਪਸ਼ਨ ID ਵਾਲੇ ਪਹਿਲੇ ਸੁਨੇਹੇ ਵਜੋਂ `_meta` ਦੇ ਅਧੀਨ
  `io.modelcontextprotocol/subscriptionId`".
- [ਸੁਚਾਰੂ ਬੰਦ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  ਅਜਿਹਾ ਟ੍ਰਾਂਸਪੋਰਟ ਜੋ ਪੂਰਾ ਨਤੀਜਾ ਦਿੱਤੇ ਬਿਨਾਂ ਬੰਦ ਹੋ ਜਾਂਦਾ ਹੈ, ਇਹ “
  ਅਣਉਮੀਦਿਆ ਡਿਸਕਨੈਕਟ ਦਰਸਾਉਂਦਾ ਹੈ, ਜਿਸਨੂੰ ਕਲਾਇੰਟ **ਸਕਦਾ ਹੈ** ਇੱਕ ਸੰਕੇਤ ਵਜੋਂ ਲੈ ਕੇ
  ਮੁੜ ਜੁੜ ਸਕਦਾ ਹੈ।” stdio ਉੱਤੇ, “ਕਲਾਇੰਟ ਨੂੰ **ਜ਼ਰੂਰ** ਮੁੜ ਭੇਜਣਾ ਚਾਹੀਦਾ ਹੈ `subscriptions/listen` ਨੂੰ
  ਆਪਣੀਆਂ ਸਬਸਕ੍ਰਿਪਸ਼ਨਾਂ ਮੁੜ ਸਥਾਪਤ ਕਰਨ ਲਈ — ਸਰਵਰ ਮੁੜ ਕਨੈਕਸ਼ਨ ਤੋਂ ਬਾਅਦ ਕੋਈ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਸਥਿਤੀ
  ਸੰਭਾਲ ਕੇ ਨਹੀਂ ਰੱਖਦਾ।”

ਨਵੀਂ ਸਟ੍ਰੀਮ ਖੁੰਝੀ ਹੋਈ ਤਬਦੀਲੀ ਮੁੜ ਨਹੀਂ ਭੇਜਦੀ, ਇਸ ਲਈ ਨਵੀਂ
ਸਵੀਕ੍ਰਿਤੀ ਤੋਂ ਬਾਅਦ ਮੁੜ ਪੜ੍ਹਨਾ ਕਲਾਇੰਟ ਨੂੰ ਤਾਜ਼ਾ ਹਾਲਤ ਤੱਕ ਪਹੁੰਚਣ ਵਿੱਚ ਮਦਦ ਕਰਦਾ ਹੈ। ਲੈਬ ਇੱਕ
ਸਰੋਤ ਦੇ ਅੱਪਡੇਟਾਂ ਦੀ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਲੈਂਦੀ ਹੈ। `toolsListChanged`, `promptsListChanged`, ਅਤੇ
`resourcesListChanged` ਫ਼ਿਲਟਰ ਉਹੀ ਸੁਣਨ ਵਾਲੀ ਸਟ੍ਰੀਮ, ਸਵੀਕ੍ਰਿਤੀ ਅਤੇ
ਰਿਕਵਰੀ ਵਰਤਦੇ ਹਨ, ਪਰ ਇਸ ਟ੍ਰੇਸ ਵਿੱਚ ਉਨ੍ਹਾਂ ਦੀ ਜਾਂਚ ਨਹੀਂ ਹੁੰਦੀ।

### ਨਾਕਾਮੀ ਟ੍ਰੇਸ: ਮੈਨੂੰ ਦੱਸੋ ਕਿ ਇਹ ਬੇਨਤੀ ਕਿਵੇਂ ਚੱਲ ਰਹੀ ਹੈ

ਸਰੋਤ: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
subscriptions ਲੈਬ ਦੀ `import_tasks` ਅਤੇ `add_task` ਟੂਲਾਂ ਤੋਂ ਕੈਪਚਰ ਕੀਤਾ ਗਿਆ,
ਉਹੀ ਮੈਮੋਰੀ-ਅੰਦਰਲੀ ਸਟ੍ਰੀਮਾਂ ਉੱਤੇ। ਕਨੈਕਸ਼ਨ `C` ਵਿੱਚ ਪਹਿਲਾਂ ਹੀ ਸੁਣਨ ਵਾਲੀ ਸਟ੍ਰੀਮ
`listen-1` ਖੁੱਲ੍ਹੀ ਹੈ। ਰੀਲੇਅ ਦੋ ਜਵਾਬ ਛੱਡ ਦਿੰਦਾ ਹੈ: `import_tasks` ਜਵਾਬ,
ਦੋਵੇਂ ਪ੍ਰਗਤੀ ਸੂਚਨਾਵਾਂ ਤੋਂ ਬਾਅਦ, ਅਤੇ ਕੁੰਜੀ ਵਾਲੀ `add_task`ਦਾ ਜਵਾਬ। SDK ਦਾ
ਇੱਕ-ਸਕਿੰਟ ਦਾ ਟਾਈਮਆਉਟ ਫਿਰ ਇਹ ਰਿਪੋਰਟ ਕਰਦਾ ਹੈ `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**ਇਹ ਕੀ ਦਿਖਾਉਂਦਾ ਹੈ:** ਪ੍ਰਗਤੀ 2 ਵਿੱਚੋਂ 2 ਤੱਕ ਪਹੁੰਚ ਗਈ, ਪਰ ਜਵਾਬ ਕਦੇ ਨਹੀਂ ਆਇਆ, ਇਸ ਲਈ
ਤਰੱਕੀ ਨੇ ਕਲਾਇੰਟ ਨੂੰ ਦੱਸਿਆ ਕਿ ਕੰਮ ਚੱਲ ਰਿਹਾ ਸੀ, ਇਹ ਨਹੀਂ ਕਿ ਇਸਦਾ ਅੰਤ ਕਿਵੇਂ ਹੋਇਆ। ਕਲਾਇੰਟ
ਨਤੀਜਾ ਪੜ੍ਹ ਕੇ ਜਾਣਦਾ ਹੈ, ਅਤੇ ਲਿਖਣ ਦੀ ਕਾਰਵਾਈ ਨੂੰ ਨਵੀਂ ਬੇਨਤੀ ਵਜੋਂ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਦਾ ਹੈ
(ID 4, 3 ਨਹੀਂ) ਉਸੇ ਕਾਰਵਾਈ ਕੁੰਜੀ ਨਾਲ, ਜਿਸਨੂੰ ਸਰਵਰ ਦੋ ਵਾਰ ਲਾਗੂ ਨਹੀਂ ਕਰਦਾ
।

ਇਹ ਨਿਯਮ ਨਿਰਧਾਰਨ ਤੋਂ ਆਉਂਦੇ ਹਨ:

- [ਚੇਂਜਲੌਗ, ਵੱਡਾ ਬਦਲਾਅ 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "ਬੇਨਤੀ-ਦੇ-ਦਾਇਰੇ ਵਾਲੀਆਂ ਸੂਚਨਾਵਾਂ, ਜਿਵੇਂ `notifications/progress` ਅਤੇ
  `notifications/message` ਜਿਸ
  ਬੇਨਤੀ ਨਾਲ ਉਹ ਸੰਬੰਧਿਤ ਹੁੰਦੀਆਂ ਹਨ, ਉਸਦੀ ਜਵਾਬ ਸਟ੍ਰੀਮ ਉੱਤੇ ਹੀ ਜਾਰੀ ਰਹਿੰਦੀਆਂ ਹਨ, ਨਾ ਕਿ `subscriptions/listen` ਸਟ੍ਰੀਮ ਉੱਤੇ"।
- [ਚੇਂਜਲੌਗ, ਵੱਡਾ ਬਦਲਾਅ 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "ਟੁੱਟੀ ਹੋਈ ਜਵਾਬ ਸਟ੍ਰੀਮ ਚੱਲ ਰਹੀ ਬੇਨਤੀ ਗੁਆ ਦਿੰਦੀ ਹੈ; ਕਲਾਇੰਟਾਂ ਨੂੰ **ਲਾਜ਼ਮੀ ਹੈ ਕਿ**
  ਉਸਨੂੰ ਨਵੀਂ ਬੇਨਤੀ ID ਨਾਲ ਨਵੀਂ ਬੇਨਤੀ ਵਜੋਂ ਮੁੜ ਜਾਰੀ ਕਰਨ"।
- [ਤਰੱਕੀ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "ਤਰੱਕੀ ਸੂਚਨਾਵਾਂ ਨੂੰ **ਲਾਜ਼ਮੀ ਹੈ ਕਿ ਉਹ** ਪੂਰਾ ਹੋਣ ਤੋਂ ਬਾਅਦ ਬੰਦ ਹੋ ਜਾਣ"।
- [ਰੱਦ ਕਰਨਾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  stdio ਉੱਤੇ, "ਕਲਾਇੰਟ ਨੂੰ **ਲਾਜ਼ਮੀ ਹੈ ਕਿ** ਇੱਕ `notifications/cancelled`
  ਬੇਨਤੀ ID ਦਾ ਹਵਾਲਾ ਦੇਣ ਵਾਲੀ ਸੂਚਨਾ ਭੇਜੇ"। Streamable HTTP ਉੱਤੇ, "
  SSE ਜਵਾਬ ਸਟ੍ਰੀਮ ਬੰਦ ਕਰਨਾ ਹੀ ਰੱਦ ਕਰਨ ਦਾ ਸੰਕੇਤ ਹੈ"।

ਇਨ੍ਹਾਂ ਇਨ-ਮੈਮੋਰੀ ਸਟ੍ਰੀਮਾਂ ਉੱਤੇ, stdio ਵਾਂਗ, ਸੁਣਨ ਵਾਲੇ ਅੱਪਡੇਟ ਅਤੇ ਤਰੱਕੀ
ਇੱਕੋ ਚੈਨਲ ਸਾਂਝਾ ਕਰਦੇ ਹਨ; `subscriptionId` ਅਤੇ `progressToken` ਉਹਨਾਂ ਨੂੰ ਵੱਖ ਰੱਖਦੇ ਹਨ।
Streamable HTTP ਉੱਤੇ, ਤਰੱਕੀ `tools/call` POST ਦੀ ਆਪਣੀ SSE
ਜਵਾਬ ਸਟ੍ਰੀਮ ਉੱਤੇ ਜਾਂਦੀ। `-32001` Python SDK ਦਾ ਟਾਈਮਆਉਟ ਕੋਡ ਹੈ, ਨਿਰਧਾਰਨ ਦੀ ਗਲਤੀ ਨਹੀਂ:
ਚੇਂਜਲੌਗ `-32000` ਨੂੰ `-32019` ਲਾਗੂਕਰਨ-ਪਰਿਭਾਸ਼ਿਤ ਛੱਡਦਾ ਹੈ।
`operation_key` ਦਲੀਲ ਲੈਬ ਦੀ ਇੰਜੀਨੀਅਰਿੰਗ ਅਭਿਆਸ ਹੈ, ਪ੍ਰੋਟੋਕੋਲ ਦੀ
ਵਿਸ਼ੇਸ਼ਤਾ ਨਹੀਂ; ਵੇਖੋ [ਭਰੋਸੇਯੋਗਤਾ ਸਾਈਡਕਾਰ](../../08-BestPractices/reliability-sidecars/README.md).

## ਕਿਸੇ ਟੂਲ ਦੇ ਪਿੱਛੇ Kafka ਜਾਂ Pulsar ਜੋੜੋ

ਮਿਆਰੀ MCP ਸਰਵਰ ਨੂੰ ਜਨਤਕ ਇੰਟਰਫੇਸ ਵਜੋਂ ਰੱਖੋ ਅਤੇ ਅੰਦਰੂਨੀ ਤੌਰ 'ਤੇ ਬ੍ਰੋਕਰ
ਕੰਜ਼ਿਊਮਰ ਵਰਤੋ। Kafka ਲਈ, ਟੌਪਿਕ/ਪਾਰਟੀਸ਼ਨ ਅਧਿਕਾਰ,
ਕੰਜ਼ਿਊਮਰ-ਗਰੁੱਪ ਮਾਲਕੀ, ਆਫਸੈੱਟ ਕਮਿਟ, ਅਤੇ ਡੁਪਲੀਕੇਟ ਸੰਭਾਲ ਪਰਿਭਾਸ਼ਿਤ ਕਰੋ। Pulsar ਲਈ,
ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਦੀ ਕਿਸਮ, ਸਵੀਕ੍ਰਿਤੀਆਂ, ਨਕਾਰਾਤਮਕ ਸਵੀਕ੍ਰਿਤੀਆਂ, ਅਤੇ
ਮੁੜ-ਡਿਲਿਵਰੀ ਨੀਤੀ ਪਰਿਭਾਸ਼ਿਤ ਕਰੋ। ਮਾਡਲ ਵੱਲੋਂ ਦਿੱਤੇ ਟੌਪਿਕ ਜਾਂ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਨੂੰ ਮਨਜ਼ੂਰਸ਼ੁਦਾ
ਸੂਚੀ ਤੋਂ ਬਚ ਨਿਕਲਣ ਲਈ ਨਾ ਵਰਤੋ।

ਅੰਦਰੂਨੀ ਕਤਾਰਾਂ ਦੀ ਹੱਦ ਨਿਰਧਾਰਤ ਕਰੋ ਅਤੇ ਬੇਅੰਤ ਮੈਮੋਰੀ ਦੀ ਬਜਾਏ ਬੈਕਪ੍ਰੈਸ਼ਰ ਵਰਤੋ।
ਡੈੱਡਲਾਈਨਾਂ ਅਤੇ ਰੱਦ ਕਰਨ ਦੀ ਸੂਚਨਾ ਅੱਗੇ ਭੇਜੋ, ਅਤੇ ਜੀਵਨ-ਚੱਕਰ
ਸਫ਼ਾਈ ਦੌਰਾਨ ਕੰਜ਼ਿਊਮਰ ਬੰਦ ਕਰੋ। ਪ੍ਰਾਪਤੀ ਦੀ ਸਵੀਕ੍ਰਿਤੀ ਨੂੰ ਸਫਲ ਪ੍ਰੋਸੈਸਿੰਗ ਤੋਂ ਵੱਖ ਰੱਖੋ।
ਸੁਰੱਖਿਅਤ ਚੈਕਪੌਇੰਟ ਸਿਰਫ਼ ਤਦੋਂ ਦਰਜ ਕਰੋ ਜਦੋਂ ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਦੀ ਅਟੱਲ ਸ਼ਰਤ ਪੂਰੀ ਹੋ ਜਾਵੇ।
ਨਾ MCP ਅਤੇ ਨਾ ਹੀ ਕੋਈ ਬ੍ਰੋਕਰ ਆਪਣੇ ਆਪ ਕਿਸੇ ਸਾਈਡ ਇਫੈਕਟ ਨੂੰ ਬਿਲਕੁਲ ਇੱਕ ਵਾਰ ਹੋਣ ਵਾਲਾ ਬਣਾਉਂਦਾ ਹੈ।

IoT ਲਈ, ਇਵੈਂਟ ਸਮਾਂ ਵਰਤੋ ਅਤੇ ਦੇਰ ਨਾਲ ਆਉਣ ਵਾਲੀਆਂ ਰੀਡਿੰਗਾਂ ਨੂੰ ਸਹਿਣ ਕਰੋ। ਵਿੱਤੀ ਜਾਂ ਕਾਰਜਕਾਰੀ
ਫ਼ੈਸਲਿਆਂ ਲਈ, ਘੱਟ ਲੇਟੈਂਸੀ ਨੂੰ ਸਹੀਪਣ ਦੇ ਬਰਾਬਰ ਨਾ ਮੰਨੋ; ਪੁਰਾਣੇ ਡੇਟਾ ਅਤੇ
ਕ੍ਰਮ ਤੋਂ ਬਾਹਰ ਆਉਣ ਵਾਲੇ ਡੇਟਾ ਲਈ ਨੀਤੀਆਂ ਪਰਿਭਾਸ਼ਿਤ ਕਰੋ। ਵਿਸ਼ਲੇਸ਼ਣ ਲਈ, ਮੁੜ-ਚਲਾਉਣ/ਅਤੇ ਬੈਕਫ਼ਿਲ ਵਰਕਲੋਡਾਂ ਨੂੰ
ਇੰਟਰਐਕਟਿਵ ਬੇਨਤੀਆਂ ਤੋਂ ਵੱਖ ਰੱਖੋ ਅਤੇ ਸਾਂਝੇ ਕੋਟਿਆਂ ਦੀ ਰੱਖਿਆ ਕਰੋ।

## ਸੀਮਾਵਾਂ ਦੀ ਜਾਂਚ ਅਤੇ ਸਬੂਤ

ਸਿੰਥੈਟਿਕ ਨਿਰੀਖਣ ਪ੍ਰੋਡਿਊਸਰ ਦੀ ਥਾਂ ਆਪਣੇ ਨਿਯੰਤਰਣ ਹੇਠਲਾ ਬ੍ਰੋਕਰ ਵਰਤੋ, ਅਤੇ
ਸੀਮਿਤ ਟੂਲ ਇੰਟਰਫੇਸ ਕਾਇਮ ਰੱਖੋ। ਡੁਪਲੀਕੇਟ ਅਤੇ ਕ੍ਰਮ ਤੋਂ ਬਾਹਰ ਆਉਣ ਵਾਲੇ ਇਵੈਂਟਾਂ, ਕੰਜ਼ਿਊਮਰ
ਦੀ ਅਸਫਲਤਾ, ਮਿਆਦ ਪੁੱਗੇ ਕਰਸਰ, ਰੱਦ ਕਰਨ, ਅਤੇ ਭਰੀ ਹੋਈ ਅੰਦਰੂਨੀ ਕਤਾਰ ਦੀ ਜਾਂਚ ਕਰੋ। ਮਾਪੋ
ਬੇਨਤੀ ਦੀ ਲੇਟੈਂਸੀ ਦੇ ਨਾਲ-ਨਾਲ ਸ਼ੁਰੂ ਤੋਂ ਅੰਤ ਤੱਕ ਇਵੈਂਟ ਦੀ ਉਮਰ ਵੀ।

ਸਥਾਨਕ ਉਦਾਹਰਨ MCP ਸੀਮਾ ਦੀ ਜਾਂਚ ਕਰਦੀ ਹੈ; ਇਹ ਲਾਈਵ
Kafka/ਜਾਂ Pulsar ਕਨੈਕਟੀਵਿਟੀ, ਟਿਕਾਊ ਮੁੜ-ਚਲਾਉਣ, ਕਲਾਉਡ ਡਿਪਲੌਇਮੈਂਟ, ਥਰੂਪੁੱਟ, ਜਾਂ
ਪੂਰਾ ਇਵੈਂਟ-ਪ੍ਰੋਸੈਸਿੰਗ ਪਲੇਟਫਾਰਮ ਸਥਾਪਤ ਨਹੀਂ ਕਰਦੀ। ਇਹਨਾਂ ਦੀ ਜਾਂਚ ਪ੍ਰੋਵਿਜ਼ਨ ਕੀਤੇ ਬ੍ਰੋਕਰਾਂ ਨਾਲ ਕਰੋ।

ਅਸਫਲਤਾ ਟ੍ਰੇਸ ਇਨ-ਮੈਮੋਰੀ ਟ੍ਰਾਂਸਪੋਰਟਾਂ ਅਤੇ ਨਕਲੀ ਘੜੀ ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹਨ। ਇਹ ਨਹੀਂ ਦਿਖਾਉਂਦੇ
ਕਿ ਅਸਲ ਨੈੱਟਵਰਕ ਕਨੈਕਸ਼ਨ ਟੁੱਟਦਾ ਹੈ, Streamable HTTP ਦੀ ਜਵਾਬ ਸਟ੍ਰੀਮ ਵਿਚਕਾਰੋਂ
ਤਰੱਕੀ ਦੌਰਾਨ ਟੁੱਟਦੀ ਹੈ, ਜਾਂ C# Tasks ਲੈਬ।

## ਜਾਂਚੋ ਅਤੇ ਦੁਹਰਾਓ

ਕੀ ਇੱਕ ਟੂਲ ਕਾਲ ਦੀ ਤਰੱਕੀ ਸਟ੍ਰੀਮ ਇੱਕ ਟਿਕਾਊ ਬ੍ਰੋਕਰ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਹੈ?
ਨਹੀਂ। ਇਹ ਉਸ ਬੇਨਤੀ ਨਾਲ ਸੰਬੰਧਿਤ ਹੈ; ਟਿਕਾਊ ਮੁੜ-ਚਲਾਉਣਾ ਅਤੇ ਚੈਕਪੌਇੰਟ ਵੱਖਰੇ
ਐਪਲੀਕੇਸ਼ਨ ਅਤੇ ਬ੍ਰੋਕਰ ਦੇ ਮਾਮਲੇ ਹਨ। ਸਥਾਨਕ ਉਦਾਹਰਨ ਸੀਮਿਤ
ਸਿੰਥੈਟਿਕ ਬੈਚ ਨੂੰ ਪ੍ਰੋਸੈਸ ਕਰਦੀ ਹੈ, ਲਾਈਵ ਇਵੈਂਟਾਂ ਨੂੰ ਨਹੀਂ।

ਇੱਕ ਸਰਵਰ ਨੇ ਤੁਹਾਡੀ `tasks/cancel`ਨੂੰ ਸਵੀਕਾਰ ਕੀਤਾ। ਕੀ ਕੰਮ ਰੁਕ ਗਿਆ ਹੈ? ਜ਼ਰੂਰੀ ਨਹੀਂ।
ਰੱਦ ਕਰਨਾ ਸਹਿਯੋਗੀ ਹੁੰਦਾ ਹੈ, ਇਸ ਲਈ ਜੇ ਨਤੀਜਾ ਮਹੱਤਵ ਰੱਖਦਾ ਹੈ ਤਾਂ ਪੋਲ ਕਰਦੇ ਰਹੋ।
ਅਤੇ ਜੇ ਤੁਹਾਡੀ ਸੁਣਨ ਵਾਲੀ ਸਟ੍ਰੀਮ ਟੁੱਟ ਜਾਵੇ, ਤਾਂ ਮੁੜ ਸੁਣਨਾ ਸ਼ੁਰੂ ਕਰੋ ਅਤੇ ਫਿਰ ਪੜ੍ਹੋ: ਨਵੀਂ
ਸਟ੍ਰੀਮ ਉਹ ਚੀਜ਼ਾਂ ਮੁੜ ਨਹੀਂ ਚਲਾਏਗੀ ਜੋ ਤੁਸੀਂ ਗੁਆ ਦਿੱਤੀਆਂ।

## ਅੱਗੇ ਕੀ ਹੈ

**ਪਿਛਲਾ:** [ਵੈੱਬ ਖੋਜ](../web-search-mcp/README.md) ·
**ਅਗਲਾ:** [ਰੀਅਲ-ਟਾਈਮ ਵੈੱਬ ਖੋਜ](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->