# ਚਲਾਏ ਜਾ ਸਕਣ ਵਾਲੀਆਂ ਉੱਨਤ MCP ਉਦਾਹਰਨਾਂ

ਇਹ ਨਮੂਨੇ ਇਸਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦੇ ਹਨ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python ਵਰਤੋ **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, ਅਤੇ
`azure-ai-ml` **1.35.2**, ਵਿੱਚ ਪੂਰੀ ਤਰ੍ਹਾਂ ਪਿੰਨ ਕੀਤੇ ਸੰਸਕਰਣਾਂ ਨਾਲ
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt)। ਟੈਸਟ ਵਰਤਦੇ ਹਨ `pytest` **9.2.0**.
ਕਈ ਰਾਊਂਡਾਂ ਵਾਲੀਆਂ ਬੇਨਤੀਆਂ (MRTR) ਕਲਾਇੰਟ ਵੱਲੋਂ ਕਾਰਵਾਈ ਦੁਬਾਰਾ ਅਜ਼ਮਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਸਰਵਰ ਨੂੰ ਇਨਪੁੱਟ ਦੀ ਬੇਨਤੀ ਕਰਨ ਦਿੰਦੀਆਂ ਹਨ
—ਜੋ ਜਵਾਬ ਮਿਲਦਾ ਹੈ, ਉਸ ਨਾਲ।

ਦੀ ਪਾਲਣਾ ਕਰੋ [ਮੋਡੀਊਲ ਸੈੱਟਅੱਪ](../README.md#run-and-validate) ਬਣਾਉਣ ਅਤੇ ਸਰਗਰਮ ਕਰਨ ਲਈ
ਵਰਚੁਅਲ ਵਾਤਾਵਰਨ। `05-AdvancedTopics`ਚਲਾਓ:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| ਸਰੋਤ | ਪਾਠ | ਬਾਹਰੀ ਸੇਵਾ |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) ਅਤੇ [ਕਲਾਇੰਟ](../../../../05-AdvancedTopics/samples/advanced_client.py) | ਸੰਦਰਭ ਹੈਂਡਲ, ਰੂਟਿੰਗ, ਮੀਡੀਆ, ਪ੍ਰਗਤੀ, ਸਰੋਤ, ਪ੍ਰੋਂਪਟ, MRTR | ਕੋਈ ਨਹੀਂ; ਜਨਤਕ ਸਿੰਥੈਟਿਕ ਫਿਕਸਚਰ |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | ਸਟੇਟਲੈੱਸ Streamable HTTP, Host/Origin ਜਾਂਚਾਂ | ਕੋਈ ਨਹੀਂ; ਸਿਰਫ਼ ਗਣਿਤ, ਸਥਾਨਕ ਅਤੇ ਬਿਨਾਂ ਪ੍ਰਮਾਣਿਕਤਾ ਦੇ |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | ਸੀਮਿਤ ਸਟ੍ਰੀਮ ਅਡੈਪਟਰ ਅਤੇ ਸਫ਼ਾਈ | ਕੋਈ ਨਹੀਂ; ਪ੍ਰਕਿਰਿਆ-ਅੰਦਰ SDK ਕਤਾਰਾਂ |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Sampling ਲਈ ਸਿੱਧਾ ਪ੍ਰਦਾਤਾ ਬਦਲ | ਸੰਰਚਿਤ Foundry ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | ਸਮੀਖਿਆ ਕੀਤਾ Azure ML ਜੌਬ ਅਤੇ ਰਜਿਸਟਰਡ-ਮਾਡਲ ਟੂਲ | ਸੰਰਚਿਤ ਵਰਕਸਪੇਸ, ਜੌਬ ਅਤੇ ਮਾਡਲ |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | ਸਾਂਝੇ MCP ਸਬੂਤਾਂ ਉੱਤੇ ਦੋ ਵਿਰੋਧੀ ਏਜੰਟ ਅਤੇ ਇੱਕ ਜੱਜ | ਦਿੱਤਾ ਗਿਆ ਪ੍ਰਦਾਤਾ ਕਲਾਇੰਟ |
| [ਖੋਜ ਸਰਵਰ](../../../../05-AdvancedTopics/web-search-mcp/server.py) | SerpAPI ਦੇ ਚਾਰ ਟੂਲ | ਲਾਈਵ ਚਲਾਉਣ ਲਈ SerpAPI ਕੁੰਜੀ |
| [Foundry ਬ੍ਰਿਜ](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | ਆਧੁਨਿਕ MCP ਰਾਹੀਂ ਮਨਜ਼ੂਰਸ਼ੁਦਾ ਏਜੰਟ ਫੰਕਸ਼ਨ ਕਾਲਾਂ | ਸੰਰਚਿਤ Foundry ਪ੍ਰੋਜੈਕਟ |

ਟੈਸਟ ਭੁਗਤਾਨਯੋਗ/ਕਲਾਉਡ ਪ੍ਰਦਾਤਾਵਾਂ ਨੂੰ ਉਨ੍ਹਾਂ ਦੀ ਹੱਦ ਉੱਤੇ ਮੌਕ ਕਰਦੇ ਹਨ, ਕਦੇ ਵੀ ਉਤਪਾਦਨ
ਫਾਲਬੈਕ ਵਜੋਂ ਨਹੀਂ। ਸਥਾਨਕ ਟੈਸਟ ਲਾਈਵ Azure/Foundry, SerpAPI ਜਾਂ
ਵੰਡੇ ਹੋਏ ਬ੍ਰੋਕਰਾਂ ਦੀ ਜਾਂਚ ਨਹੀਂ ਕਰਦੇ; ਇਨ੍ਹਾਂ ਲਈ ਪ੍ਰਬੰਧਿਤ ਸਰੋਤਾਂ ਅਤੇ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ। ਕੋਈ ਵੀ
ਸਫ਼ਲ ਸਥਾਨਕ ਟੈਸਟ ਕਲਾਉਡ ਅਧਿਕਾਰ ਜਾਂ ਸਮਰੱਥਾ ਦਾ ਦਾਅਵਾ ਨਹੀਂ ਹੈ।

ਸੰਦਰਭ ਸਰਵਰ ਦੀ ਪਛਾਣ ਲਾਂਚ ਕਰਨ ਵਾਲੇ OS ਵਰਤੋਂਕਾਰ ਨਾਲ ਜੁੜੀ ਹੁੰਦੀ ਹੈ; ਇਹ
ਸਿਰਫ਼ ਸਥਾਨਕ stdio ਲਈ ਢੁਕਵਾਂ ਹੈ। ਇਸਨੂੰ ਸਾਂਝੀ HTTP ਸੇਵਾ ਵਜੋਂ ਨਾ ਖੋਲ੍ਹੋ। ਵਰਤੋ
[OAuth ਉਦਾਹਰਨ](../mcp-oauth2-demo/README.md) ਅਤੇ
[ਸੁਰੱਖਿਆ ਮਾਰਗਦਰਸ਼ਨ](../mcp-security/README.md) ਸੁਰੱਖਿਅਤ ਰਿਮੋਟ ਸਰੋਤਾਂ ਲਈ।

ਅਧਾਰਭੂਤ SDK API ਲਈ, ਵੇਖੋ
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
ਅਤੇ [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

ਵਾਪਸ ਜਾਓ [ਮੋਡੀਊਲ ਸੂਚੀ](../README.md) ਪਾਠ ਅਤੇ ਉਸਦੀ ਕਸਰਤ ਚੁਣਨ ਲਈ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->