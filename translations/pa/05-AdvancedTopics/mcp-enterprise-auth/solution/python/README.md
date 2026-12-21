# Python ਵਿੱਚ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਪ੍ਰਮਾਣੀਕਰਨ

> ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਯੂਜ਼ਰ ਡੈਲੀਗੇਸ਼ਨ, ਕਲਾਇੰਟ ਕ੍ਰੈਡੈਂਸ਼ਲਜ਼ ਐਕਸਟੈਂਸ਼ਨ, ਅਤੇ Enterprise-Managed
Authorization ਨੂੰ ਇੱਕ ਸਥਾਨਕ IdP, ਇੱਕ ਸਥਾਨਕ MCP authorization server, ਅਤੇ ਦੋ
ਸਥਾਨਕ MCP servers ਦੇ ਵਿਰੁੱਧ ਚਲਾਓ। ਪਹਿਲਾਂ [ਪਾਠ ਦੀ ਰੂਪਰੇਖਾ](../../README.md) ਪੜ੍ਹੋ।

> [!CAUTION]
> ਇਹ ਸਿਖਲਾਈ ਲਈ ਬਣਾਏ ਉਦਾਹਰਨ ਹਨ, ਉਤਪਾਦਨ ਕੋਡ ਨਹੀਂ। ਇਹ ਮੈਮੋਰੀ ਵਿੱਚ ਬਣਾਈਆਂ
> ਅਸਥਾਈ ES256 ਕੁੰਜੀਆਂ ਨਾਲ ਟੋਕਨਾਂ ਉੱਤੇ ਦਸਤਖ਼ਤ ਕਰਦੇ ਹਨ, ਇੱਕ ਨਿਸ਼ਚਿਤ ਘੜੀ ਵਰਤਦੇ ਹਨ, ਅਤੇ
> "HTTP" ਬੇਨਤੀਆਂ ਨੂੰ ਫੰਕਸ਼ਨ ਕਾਲਾਂ ਰਾਹੀਂ ਭੇਜਦੇ ਹਨ। ਇਹ JWKS ਪ੍ਰਕਾਸ਼ਿਤ ਨਹੀਂ ਕਰਦੇ, ਕੁੰਜੀਆਂ
> ਘੁਮਾਉਂਦੇ ਨਹੀਂ, ਸੀਕ੍ਰੇਟ ਸੁਰੱਖਿਅਤ ਢੰਗ ਨਾਲ ਸਟੋਰ ਨਹੀਂ ਕਰਦੇ, ਅਤੇ ਸਾਕਟ ਨਹੀਂ ਖੋਲ੍ਹਦੇ। ਅਸਲ ਡਿਪਲੌਇਮੈਂਟਾਂ ਵਿੱਚ ਆਪਣੇ ਪਛਾਣ ਪ੍ਰਦਾਤਾ ਅਤੇ
> MCP SDK ਦੀ OAuth ਸਹਾਇਤਾ ਵਰਤੋ।

## ਪੂਰਵ-ਲੋੜਾਂ ਅਤੇ ਸੈੱਟਅੱਪ

Python 3.13.17 ਵਰਤੋ। ਇਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS ਉੱਤੇ/Linux ਵਿੱਚ, ਇਸ ਨਾਲ ਸਰਗਰਮ ਕਰੋ `source .venv/bin/activate` ਇਸ ਦੀ ਥਾਂ।
ਇਕੱਲੀ ਨਿਰਧਾਰਤ ਨਿਰਭਰਤਾ MCP SDK 2.3.0 ਹੈ। ਇਹ PyJWT ਅਤੇ `cryptography`ਵੀ ਸਥਾਪਤ ਕਰਦਾ ਹੈ, ਜਿਨ੍ਹਾਂ ਨੂੰ
ਉਦਾਹਰਨਾਂ ਟੋਕਨਾਂ ਉੱਤੇ ਦਸਤਖ਼ਤ ਕਰਨ ਲਈ ਵਰਤਦੀਆਂ ਹਨ। pytest ਨਾਲ ਟੈਸਟ ਚਲਾਉਣ ਲਈ, ਇਹ ਵੀ ਸਥਾਪਤ ਕਰੋ
`"pytest>=9.2.0,<10"`। ਸਟੈਂਡਰਡ ਲਾਇਬ੍ਰੇਰੀ ਦਾ `unittest` ਰਨਰ ਵੀ ਕੰਮ ਕਰਦਾ ਹੈ।

## ਚਲਾਓ

```powershell
python -W error demo.py
```

ਡੈਮੋ ਅੱਠ ਦ੍ਰਿਸ਼ ਚਲਾਉਂਦਾ ਹੈ ਅਤੇ ਇੱਕ JSON ਰਿਪੋਰਟ ਪ੍ਰਿੰਟ ਕਰਦਾ ਹੈ। ਰਿਪੋਰਟ ਵਿੱਚ ਕਦੇ ਵੀ
ਟੋਕਨ ਨਹੀਂ ਹੁੰਦਾ। ਇਸ ਨਾਲ ਤੁਲਨਾ ਕਰੋ
[ਉਮੀਦ ਕੀਤੇ ਆਉਟਪੁੱਟ](../../README.md#expected-output).

ਵਿੱਚ HTTP ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਮੁੜ ਬਣਾਉਣ ਲਈ `../../transcripts`ਚਲਾਓ:

```powershell
python -W error demo.py --write-transcripts
```

ਇੱਕ ਟੈਸਟ ਕਮਿਟ ਕੀਤੇ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟਾਂ ਦੀ ਤਾਜ਼ਾ ਆਉਟਪੁੱਟ ਨਾਲ ਤੁਲਨਾ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਜਦੋਂ ਵੀ ਤੁਸੀਂ ਕੋਈ ਉਦਾਹਰਨ ਬਦਲੋ,
ਉਹਨਾਂ ਨੂੰ ਮੁੜ ਬਣਾਓ।

## ਪੁਸ਼ਟੀ ਕਰੋ

```powershell
python -W error -m pytest -q
```

ਜਾਂ, pytest ਤੋਂ ਬਿਨਾਂ:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

33 ਟੈਸਟ ਪਾਸ ਹੋਣ ਦੀ ਉਮੀਦ ਹੈ। ਇਹਨਾਂ ਨੂੰ ਨੈੱਟਵਰਕ ਦੀ ਲੋੜ ਨਹੀਂ: ਇੱਕ ਟੈਸਟ ਸਾਕਟਾਂ ਨੂੰ ਅਸਮਰੱਥ ਕਰਦਾ ਹੈ ਅਤੇ
ਹਰ ਦ੍ਰਿਸ਼ ਚਲਾਉਂਦਾ ਹੈ। ਹਰ ਟੈਸਟ ਦੇ ਅੰਤ ਵਿੱਚ ਇੱਕ ਆਡਿਟ ਹੁੰਦਾ ਹੈ, ਜੋ ਜਾਰੀ ਕੀਤੇ ਜਾਂ
ਸਵੀਕਾਰ ਕੀਤੇ ਹਰੇਕ ਟੋਕਨ ਦੀ ਸੰਰਚਨਾ ਤੋਂ ਲਈਆਂ ਹੱਦਾਂ ਨਾਲ ਜਾਂਚ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਜੇ ਕੋਈ ਪ੍ਰਵਾਹ
ਪਹੁੰਚ ਵਧਾਉਂਦਾ ਹੈ ਤਾਂ ਉਸ ਨੂੰ ਚਲਾਉਣ ਵਾਲਾ ਟੈਸਟ ਫੇਲ੍ਹ ਹੋ ਜਾਂਦਾ ਹੈ। ਵੇਖੋ
[ਵਿਹਾਰ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ](../../README.md#verify-the-behavior) ਇਹ ਜਾਣਨ ਲਈ ਕਿ ਟੈਸਟ ਕਿਹੜੇ
ਮਾਪਦੰਡ ਨਾਲ ਸੰਬੰਧਿਤ ਹਨ।

## ਇਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਕੀ ਹੈ

| ਫ਼ਾਈਲ | ਇਹ ਕੀ ਕਰਦੀ ਹੈ |
| --- | --- |
| `idp.py` | Enterprise IdP। ਯੂਜ਼ਰਾਂ ਨੂੰ ਸਾਈਨ ਇਨ ਕਰਵਾਉਂਦਾ ਹੈ, ਫਿਰ ਇੱਕ ID token ਨੂੰ ID-JAG (RFC 8693) ਵਿੱਚ ਬਦਲਦਾ ਹੈ, ਜੋ ਗਰੁੱਪ ਨੀਤੀ ਦੇ ਅਧੀਨ ਹੁੰਦਾ ਹੈ। |
| `authorization_server.py` | pathful issuer ਵਾਲਾ MCP authorization server। ਇਹ ਸਮਰਥਨ ਕਰਦਾ ਹੈ `authorization_code` PKCE ਦੇ ਨਾਲ, `refresh_token`, `client_credentials`ਅਤੇ ID-JAGs ਲਈ JWT bearer grant ਦਾ। ਸੰਰਚਨਾ ਨਾ ਹੋਣ ਤੱਕ refresh tokens ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕਰਦਾ ਹੈ। |
| `resource_server.py` | MCP server ਦੀ HTTP ਪਰਤ। ਜਾਂਚਦੀ ਹੈ `typ`, `iss`, `aud`, scope, ਅਤੇ `Mcp-Method` ਅਤੇ `Mcp-Name` headers, ਅਤੇ ਸੁਰੱਖਿਅਤ ਸਰੋਤ ਦਾ metadata ਦਿੰਦੀ ਹੈ। |
| `discovery.py` | SEP-2351 ਦੇ ਕ੍ਰਮ ਵਿੱਚ metadata URLs ਬਣਾਉਂਦਾ ਹੈ ਅਤੇ metadata ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ `issuer`. |
| `client.py` | ਤਿੰਨ ਕਲਾਇੰਟ: ਯੂਜ਼ਰ ਡੈਲੀਗੇਸ਼ਨ, ਸੇਵਾ, ਅਤੇ EMA agent। ਨਾਲ ਹੀ RFC 9207 ਜਾਂਚ, extension negotiation, fallback, ਅਤੇ issuer ਅਨੁਸਾਰ ਕੁੰਜੀਬੱਧ credentials। |
| `world.py` | ਸਾਰੇ ਪੱਖਾਂ ਨੂੰ ਇੱਕ ਇਨ-ਮੈਮੋਰੀ ਸੰਸਾਰ ਵਿੱਚ ਜੋੜਦਾ ਹੈ, host ਅਤੇ path ਅਨੁਸਾਰ ਬੇਨਤੀਆਂ ਭੇਜਦਾ ਹੈ, ਅਤੇ ਆਪਣੇ ਕਬਜ਼ੇ ਵਿੱਚ ਨਾ ਹੋਣ ਵਾਲੇ ਕਿਸੇ ਵੀ host ਨੂੰ ਇਨਕਾਰ ਕਰਦਾ ਹੈ। |
| `tokens.py` | ਸਿਰਫ਼ ਸਿਖਲਾਈ ਲਈ JWT ਦਸਤਖ਼ਤ ਅਤੇ ਤਸਦੀਕ ਕਰਨ ਵਾਲੇ ਸਹਾਇਕ। |
| `wire.py` | HTTP-ਆਕਾਰ ਵਾਲੀਆਂ ਬੇਨਤੀ ਅਤੇ ਜਵਾਬ ਦੀਆਂ ਛੋਟੀਆਂ ਕਿਸਮਾਂ। |
| `asgi.py` | ਇੱਕ ASGI adapter, ਜਿਸ ਰਾਹੀਂ MCP SDK ਦੇ OAuth providers ਉਦਾਹਰਨਾਂ ਨੂੰ ਉਸੇ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਕਾਲ ਕਰ ਸਕਦੇ ਹਨ। |
| `demo.py` | ਦ੍ਰਿਸ਼ ਚਲਾਉਂਦਾ ਹੈ, ਰਿਪੋਰਟ ਪ੍ਰਿੰਟ ਕਰਦਾ ਹੈ, ਅਤੇ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਰੈਂਡਰ ਕਰਦਾ ਹੈ। |
| `test_enterprise_auth.py` | ਟੈਸਟ। |

## ਕੋਈ ਵੱਖਰੀ ਉਦਾਹਰਨ ਸੈਟਿੰਗ ਅਜ਼ਮਾਓ

`world.build_world()` ਕੀਵਰਡ ਆਰਗੂਮੈਂਟ ਲੈਂਦਾ ਹੈ, ਜੋ ਇੱਕ ਸਮੇਂ ਵਿੱਚ ਇੱਕ ਚੀਜ਼ ਬਦਲਦੇ ਹਨ।
ਉਦਾਹਰਨ ਲਈ, authorization server ਦੇ metadata ਵਿੱਚ ID-JAG ਪ੍ਰੋਫ਼ਾਈਲ ਬੰਦ ਕਰੋ
ਅਤੇ EMA agent ਨੂੰ fallback client ਦਿਓ। ਇਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚੋਂ:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

ਉਮੀਦ ਕੀਤਾ ਆਉਟਪੁੱਟ:

```text
200 ['fallback:authorization_code']
```

ਦੇ ਬਿਨਾਂ `fallback=`agent `ExtensionUnavailable` ਭੇਜਣ ਤੋਂ ਪਹਿਲਾਂ ਹੀ
ਕਿਸੇ ਵੀ token request ਨੂੰ ਭੇਜਣ ਤੋਂ ਪਹਿਲਾਂ ਉੱਠਦਾ ਹੈ। ਹੋਰ ਸੈਟਿੰਗਾਂ ਲਈ `build_world` ਵਿੱਚ `world.py` ਵੇਖੋ, ਜਿਵੇਂ ਕਿ
ਜਿਵੇਂ `metadata_location`, `issue_refresh_tokens`, `include_iss`, ਅਤੇ
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->