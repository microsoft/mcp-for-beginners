# Python ਵਿੱਚ Tasks

ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਇਸਨੂੰ ਚਾਲੂ ਕਰੋ `io.modelcontextprotocol/tasks` ਐਕਸਟੈਂਸ਼ਨ, ਇੱਕ task handle ਸੰਭਾਲੋ,
ਦੁਬਾਰਾ ਸ਼ੁਰੂ ਕਰੋ ਅਤੇ ਉਸੇ handle ਨੂੰ ਨਤੀਜਾ ਮਿਲਣ ਤੱਕ ਪੋਲ ਕਰੋ। ਪਹਿਲਾਂ ਪੜ੍ਹੋ
[ਪਾਠ ਦੀ ਝਲਕ](../../README.md) ।

## ਪੂਰਵ-ਲੋੜਾਂ ਅਤੇ ਸੈੱਟਅੱਪ

Python 3.13.17 ਵਰਤੋ। ਇਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS ਉੱਤੇ/Linux ਉੱਤੇ, ਇਸ ਨਾਲ ਸਰਗਰਮ ਕਰੋ `source .venv/bin/activate` ਇਸ ਦੀ ਬਜਾਏ।
ਇਕੱਲੀ ਪਿਨ MCP SDK 2.3.0 ਹੈ। SQLite Python ਦੇ ਨਾਲ ਆਉਂਦਾ ਹੈ।

## ਫ਼ਾਈਲਾਂ

| ਫ਼ਾਈਲ | ਇਹ ਕੀ ਕਰਦੀ ਹੈ |
| --- | --- |
| `server.py` | ਰਿਪੋਰਟ ਸਰਵਰ। `TasksExtension` Tasks ਦਾ ਵਾਇਰ ਕਰਾਰ ਪੇਸ਼ ਕਰਦਾ ਹੈ ਅਤੇ tasks ਨੂੰ SQLite ਵਿੱਚ ਸੰਭਾਲਦਾ ਹੈ। |
| `client.py` | Tasks ਮਾਡਲ, `TaskClient`, `TasksClientExtension`, ਅਤੇ ਇੱਕ stdio ਡੈਮੋ ਜੋ task ਦੇ ਵਿਚਕਾਰ ਮੁੜ ਚਾਲੂ ਹੁੰਦਾ ਹੈ। |
| `wire_trace.py` | ਦੋ ਡੈਮੋ ਕਾਲਰਾਂ ਨਾਲ ਸਰਵਰ ਨੂੰ ਇਨ-ਮੈਮਰੀ Streamable HTTP ਉੱਤੇ ਚਲਾਉਂਦਾ ਹੈ ਅਤੇ ਵਾਇਰ ਨੂੰ ਰਿਕਾਰਡ ਕਰਦਾ ਹੈ। |
| `fixtures/wire-trace-2026-07-28.json` | ਕਮਿਟ ਕੀਤਾ ਵਾਇਰ ਟ੍ਰੇਸ। |
| `test_tasks.py` | 21 ਟੈਸਟ, ਹਰ ਇੱਕ [ਪਾਠ](../../README.md#verify-the-behavior). |

## ਚਲਾਓ

```powershell
python -W error client.py
```

ਕਲਾਇੰਟ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ `server.py` stdio ਰਾਹੀਂ ਤਿੰਨ ਵਾਰ। ਹਰ ਸਰਵਰ ਪ੍ਰਕਿਰਿਆ
ਇੱਕੋ SQLite ਫ਼ਾਈਲ ਸਾਂਝੀ ਕਰਦੀ ਹੈ, ਇਸ ਲਈ ਤੀਜੀ ਪ੍ਰਕਿਰਿਆ ਉਸ task ਨੂੰ ਮੁੜ ਜਾਰੀ ਰੱਖ ਸਕਦੀ ਹੈ ਜੋ ਦੂਜੀ
ਨੇ ਬਣਾਇਆ ਸੀ। ਕਲਾਇੰਟ ਇੱਕ JSON ਰਿਪੋਰਟ ਛਾਪਦਾ ਹੈ। ਇਸਦੀ ਤੁਲਨਾ ਕਰੋ
[ਉਮੀਦ ਕੀਤੇ ਆਉਟਪੁੱਟ](../../README.md#run-the-lab).

ਕਲਾਇੰਟ ਬਾਹਰ ਨਿਕਲਣ ਵੇਲੇ ਆਪਣੀ ਸਟੇਟ ਡਾਇਰੈਕਟਰੀ ਮਿਟਾ ਦਿੰਦਾ ਹੈ। ਇਨ੍ਹਾਂ ਨੂੰ (`.task-state`) ਕਾਇਮ ਰੱਖਣ ਲਈ
`tasks.db` ਅਤੇ `handle.json` ਤਾਂ ਜੋ ਤੁਸੀਂ ਉਹਨਾਂ ਦੀ ਜਾਂਚ ਕਰ ਸਕੋ, ਚਲਾਓ
`python -W error client.py --keep-state`.

## ਵਾਇਰ ਟ੍ਰੇਸ ਦੀ ਜਾਂਚ ਕਰੋ

```powershell
python -W error wire_trace.py --check
```

ਉਸ ਲਾਈਨ ਦੀ ਉਮੀਦ ਕਰੋ ਜੋ ਇਸ ਨਾਲ ਸ਼ੁਰੂ ਹੁੰਦੀ ਹੈ `Checked 8 exchanges` ਅਤੇ ਇਸ ਨਾਲ ਖ਼ਤਮ ਹੁੰਦੀ ਹੈ
`every request sent 2026-07-28.` ਇਹ ਜਾਂਚ ਇਹ ਵੀ ਪੁਸ਼ਟੀ ਕਰਦੀ ਹੈ ਕਿ ਹਰ
`tasks/*` ਬੇਨਤੀ ਵਿੱਚ ਇਸਦੀ task ID ਇਸ `Mcp-Name` ਹੈਡਰ ਵਿੱਚ ਸੀ।

ਫਿਕਸਚਰ SDK ਦਾ ਆਪਣਾ ਕਲਾਇੰਟ ਨਾਮ ਅਤੇ ਵਰਜਨ ਦਰਜ ਕਰਦਾ ਹੈ। ਅੱਪਗ੍ਰੇਡ ਕਰਨ ਤੋਂ ਬਾਅਦ
SDK ਨੂੰ, ਇਸ ਨਾਲ ਇਸਨੂੰ ਮੁੜ ਤਿਆਰ ਕਰੋ `python -W error wire_trace.py` ਅਤੇ
ਕਮਿਟ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ diff ਦੀ ਸਮੀਖਿਆ ਕਰੋ।

## ਪੁਸ਼ਟੀ ਕਰੋ

```powershell
python -W error -m unittest -v test_tasks
```

21 ਟੈਸਟ ਪਾਸ ਹੋਣ ਦੀ ਉਮੀਦ ਕਰੋ। ਜ਼ਿਆਦਾਤਰ ਟੈਸਟ ਨਕਲੀ ਘੜੀ ਵਾਲੇ ਇਨ-ਮੈਮਰੀ Streamable HTTP ਸਰਵਰ ਉੱਤੇ ਚੱਲਦੇ ਹਨ
ਇਸ ਲਈ ਨਾ ਕੁਝ ਰੁਕਦਾ ਹੈ ਅਤੇ ਨਾ ਹੀ ਕਿਸੇ ਪੋਰਟ ਉੱਤੇ ਸੁਣਦਾ ਹੈ।
ਰੀਸਟਾਰਟ ਟੈਸਟ ਇੱਕ ਸਰਵਰ ਅਤੇ ਕਲਾਇੰਟ ਬੰਦ ਕਰਦਾ ਹੈ, ਫਿਰ ਉਸੇ SQLite ਫ਼ਾਈਲ ਉੱਤੇ ਨਵਾਂ ਸਰਵਰ ਅਤੇ ਕਲਾਇੰਟ ਖੋਲ੍ਹਦਾ ਹੈ। ਦਸਤਾਵੇਜ਼ੀਕ੍ਰਿਤ-ਕਲਾਇੰਟ ਟੈਸਟ ਚਲਾਉਂਦਾ ਹੈ
ਨੂੰ `client.py` ਇੱਕ
ਸਬਪ੍ਰਕਿਰਿਆ ਵਜੋਂ।

ਤੁਸੀਂ ਉਹੀ ਟੈਸਟ pytest ਨਾਲ ਵੀ ਚਲਾ ਸਕਦੇ ਹੋ:

```powershell
python -m pytest -q -p no:cacheprovider
```

ਉਮੀਦ ਕਰੋ `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->