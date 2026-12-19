# Python ਵਿੱਚ ਸਬਸਕ੍ਰਿਪਸ਼ਨਾਂ

ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਬੋਰਡ ਦੀਆਂ ਤਬਦੀਲੀਆਂ ਸੁਣੋ, ਹਰ ਇਵੈਂਟ 'ਤੇ ਮੁੜ ਡਾਟਾ ਲਵੋ, ਅਤੇ ਸਰਵਰ ਦੇ
ਸਟ੍ਰੀਮ ਬੰਦ ਕਰਨ ਤੋਂ ਬਾਅਦ ਮੁੜ ਸੰਭਲੋ। ਪੜ੍ਹੋ [ਪਾਠ ਦਾ ਸੰਖੇਪ](../../README.md) ਪਹਿਲਾਂ।

## ਪੂਰਵ-ਲੋੜਾਂ ਅਤੇ ਸੈੱਟਅੱਪ

Python 3.13.17 ਵਰਤੋ। ਇਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS ਉੱਤੇ/Linux ਉੱਤੇ, ਇਸ ਨਾਲ ਐਕਟੀਵੇਟ ਕਰੋ `source .venv/bin/activate` ਦੀ ਬਜਾਏ।
ਇਕੱਲੀ ਨਿਰਧਾਰਤ ਨਿਰਭਰਤਾ MCP SDK 2.3.0 ਹੈ।

## ਚਲਾਓ

```powershell
python -W error client.py
```

ਕਲਾਇੰਟ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ `server.py` stdio ਰਾਹੀਂ, ਇੱਕ ਸਬਸਕ੍ਰਿਪਸ਼ਨ
ਲਾਈਫਸਾਈਕਲ ਵਿੱਚੋਂ ਲੰਘਦਾ ਹੈ ਅਤੇ JSON ਰਿਪੋਰਟ ਪ੍ਰਿੰਟ ਕਰਦਾ ਹੈ। ਇਸਦੀ ਤੁਲਨਾ ਕਰੋ
[ਉਮੀਦ ਕੀਤੇ ਆਉਟਪੁੱਟ ਨਾਲ](../../README.md#run-the-lab).

## ਜਾਂਚੋ

```powershell
python -W error -m unittest -v test_subscriptions
```

14 ਟੈਸਟ ਪਾਸ ਹੋਣ ਦੀ ਉਮੀਦ ਕਰੋ। ਜ਼ਿਆਦਾਤਰ ਇਨ-ਪ੍ਰੋਸੈਸ ਸਰਵਰ ਨਾਲ ਸਿੱਧੇ ਜੁੜਦੇ ਹਨ।
ਟ੍ਰਾਂਸਪੋਰਟ-ਖੋਹ ਟੈਸਟ ਇਸ ਦੀ ਬਜਾਏ SDK ਦੇ JSON-RPC ਡਿਸਪੈਚਰ ਨੂੰ ਮੈਮੋਰੀ
ਸਟ੍ਰੀਮਾਂ ਰਾਹੀਂ ਚਲਾਉਂਦਾ ਹੈ, ਪੂਰਾ ਹੋਣ ਦਾ ਨਤੀਜਾ ਦਿੱਤੇ ਬਿਨਾਂ ਸਰਵਰ ਦਾ ਆਉਟਪੁੱਟ ਬੰਦ ਕਰਦਾ ਹੈ, ਅਤੇ ਇੱਕ
ਨਵਾਂ ਕਨੈਕਸ਼ਨ ਖੋਲ੍ਹਦਾ ਹੈ। ਇਹ ਜਾਂਚਦਾ ਹੈ `SubscriptionLost`, ਮੁੜ ਸੁਣਨਾ, ਇੱਕ ਤਾਜ਼ਾ ਸਨੈਪਸ਼ਾਟ
ਕਿਸੇ ਛੁੱਟੀ ਹੋਈ ਤਬਦੀਲੀ ਤੋਂ ਬਾਅਦ, ਇਵੈਂਟਾਂ ਨੂੰ ਮੁੜ ਨਾ ਚਲਾਉਣਾ, ਅਤੇ ਨਵੇਂ ਇਵੈਂਟਾਂ ਦੀ ਡਿਲਿਵਰੀ।
ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਵਾਲੇ ਟੈਸਟ ਸਰਵਰ ਨੂੰ ਇਸ ਰਾਹੀਂ ਭੇਜਦੇ ਹਨ `recording_relay` ਵੱਲੋਂ
`wire_recorder.py`ਪਹਿਲਾ `add_task` ਜਵਾਬ ਛੱਡ ਦਿੰਦੇ ਹਨ, ਅਤੇ ਇਸ ਨਾਲ ਜਾਂ ਇਸ ਤੋਂ ਬਿਨਾਂ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਦੇ ਹਨ
ਇੱਕ `operation_key`। ਦਸਤਾਵੇਜ਼ੀ ਕਲਾਇੰਟ ਟੈਸਟ stdio ਕਲਾਇੰਟ ਨੂੰ ਇੱਕ
ਸਬਪ੍ਰੋਸੈੱਸ ਵਜੋਂ `--record`ਨਾਲ ਚਲਾਉਂਦਾ ਹੈ, ਫਿਰ ਦਰਜ ਕੀਤੇ ਟ੍ਰੇਸ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ।

## ਵਾਇਰ ਟ੍ਰੇਸ ਦਰਜ ਕਰੋ

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

ਕਿਸੇ ਵੀ ਭਾਸ਼ਾ ਵਿੱਚ, ਕਿਸੇ ਵੀ stdio ਸਰਵਰ ਦਾ ਟ੍ਰੇਸ ਦਰਜ ਕਰਨ ਲਈ, ਰਿਕਾਰਡਰ ਨੂੰ ਉਸਦੀ
ਕਮਾਂਡ ਦੇ ਅੱਗੇ ਰੱਖੋ: `python wire_recorder.py --out trace.jsonl -- <server command>`.
ਵੇਖੋ [ਲਿਸਨ ਸਟ੍ਰੀਮ ਅਤੇ ਕਾਲ ਸਟ੍ਰੀਮ ਵਿੱਚ ਫ਼ਰਕ ਪਛਾਣੋ](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->