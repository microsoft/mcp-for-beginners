# Python ਵਿੱਚ ਨਵੰਬਰ ਪੀਅਰ ਨੂੰ ਮਾਈਗਰੇਟ ਕਰੋ

> ਇਹ ਪਾਠ ਇਸ ਲਈ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਪੁਰਾਣੇ ਅਤੇ ਨਵੇਂ MCP ਪੀਅਰਾਂ ਦੀ ਜਾਂਚ ਕਰੋ, ਅਤੇ 2025-11-25 ਵੱਲ ਸਿਰਫ਼ ਉਦੋਂ ਵਾਪਸ ਜਾਓ ਜਦੋਂ ਤੁਸੀਂ ਇਸ ਦੀ ਇਜਾਜ਼ਤ ਦਿੰਦੇ ਹੋ
ਅਤੇ ਵਾਇਰ ਤੋਂ ਸਾਬਤ ਕਰੋ ਕਿ ਕਿਹੜਾ ਰਿਵਿਜ਼ਨ ਚੱਲਿਆ। ਪਹਿਲਾਂ
[ਪਾਠ ਦੀ ਜਾਣ-ਪਛਾਣ](../../README.md) ਪੜ੍ਹੋ।

## ਪੂਰਵ-ਲੋੜਾਂ ਅਤੇ ਸੈੱਟਅੱਪ

Python 3.13.17 ਵਰਤੋ। ਇਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS ਉੱਤੇ/Linux ਉੱਤੇ, ਇਸ ਨਾਲ ਸਰਗਰਮ ਕਰੋ `source .venv/bin/activate` ਦੀ ਬਜਾਏ। ਇਕੱਲੀ
ਪਿੰਨ MCP SDK 2.3.0 ਹੈ। ਟੈਸਟ ਇਹ ਵੀ ਵਰਤਦੇ ਹਨ `jsonschema`, ਜਿਸ ਉੱਤੇ SDK ਪਹਿਲਾਂ ਹੀ
ਨਿਰਭਰ ਕਰਦਾ ਹੈ। ਇਨ੍ਹਾਂ ਨੂੰ pytest ਨਾਲ ਚਲਾਉਣ ਲਈ ਇਹ ਵੀ ਇੰਸਟਾਲ ਕਰੋ `"pytest>=9.2.0,<10"` ।

## ਇਸ ਫੋਲਡਰ ਵਿੱਚ ਕੀ ਹੈ

| ਫ਼ਾਈਲ | ਭੂਮਿਕਾ |
| --- | --- |
| `modern_peer.py` | ਮਾਈਗਰੇਟ ਕੀਤਾ ਸਰਵਰ। `MCPServer` SDK 2.3.0 ਤੋਂ 2026-07-28 ਦੀ ਸੇਵਾ ਦਿੰਦਾ ਹੈ ਅਤੇ ਹਾਲੇ ਵੀ ਇੱਕ `initialize` ਹੈਂਡਸ਼ੇਕ ਸਵੀਕਾਰ ਕਰਦਾ ਹੈ। |
| `legacy_peer.py` | ਇੱਕ ਫ੍ਰੋਜ਼ਨ 2025-11-25 ਸਰਵਰ। `--discover-error` ਚੁਣਦਾ ਹੈ ਕਿ ਇਹ ਕਿਵੇਂ ਜਵਾਬ ਦਿੰਦਾ ਹੈ `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, ਜਾਂ `silent`. |
| `broken_peer.py` | ਇੱਕ ਅਜਿਹਾ ਪੀਅਰ ਜੋ ਕਦੇ ਜਵਾਬ ਨਹੀਂ ਦਿੰਦਾ (`--mode silent`) ਜਾਂ ਗੈਰ-JSON ਲਿਖਦਾ ਹੈ (`--mode garbage`). |
| `auth_error_peer.py` | ਇੱਕ ਸਖ਼ਤ 2026-07-28 ਪੀਅਰ, ਜੋ ਕਾਲਾਂ ਨੂੰ -32010 ਨਾਲ ਰੱਦ ਕਰਦਾ ਹੈ ਜਦ ਤੱਕ `WEATHER_TOKEN=let-me-in` ਸੈੱਟ ਨਾ ਹੋਵੇ। `--guard-discover` ਜਾਂਚ ਨੂੰ ਵੀ ਰੱਦ ਕਰਦਾ ਹੈ। |
| `http_peer.py` | ਇੱਕ ਸਥਾਨਕ Streamable HTTP ਪੀਅਰ, ਜੋ ਜਾਂਚ ਦੇ ਜਵਾਬ ਵਿੱਚ 401, 403 ਜਾਂ ਖਾਲੀ 400 ਦਿੰਦਾ ਹੈ। ਸਿਰਫ਼ ਟੈਸਟਾਂ ਲਈ। |
| `frozen_wire.py` | ਫ੍ਰੋਜ਼ਨ ਪੀਅਰਾਂ ਲਈ ਸਟੈਂਡਰਡ-ਲਾਇਬ੍ਰੇਰੀ JSON-RPC ਸਹਾਇਕ। ਇਹ SDK ਇੰਪੋਰਟ ਨਹੀਂ ਕਰਦੇ, ਇਸ ਲਈ ਅੱਪਗ੍ਰੇਡ ਇਨ੍ਹਾਂ ਦੇ ਬਾਈਟ ਨਹੀਂ ਬਦਲ ਸਕਦਾ। |
| `probe_client.py` | ਕਲਾਇੰਟ: ਇੱਕ ਰਿਕਾਰਡਿੰਗ ਟ੍ਰਾਂਸਪੋਰਟ, ਫਾਲਬੈਕ ਨੀਤੀ, ਅਤੇ `prove_revision`. |
| `observe_learn.py` | ਵਿਕਲਪਿਕ, ਸਪਸ਼ਟ `--live` ਜਨਤਕ Learn ਐਂਡਪੌਇੰਟ ਦਾ ਨਿਰੀਖਣ: ਖੋਜ ਜਾਂ ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਚੁਣੀ ਗਈ ਪੁਰਾਤਨ ਕੈਟਾਲਾਗ ਸੂਚੀ, ਕਦੇ ਵੀ ਟੂਲ ਕਾਲ ਨਹੀਂ। |
| `traces/*.jsonl` | ਪਹਿਲਾਂ, ਬਾਅਦ ਅਤੇ ਫਾਲਬੈਕ ਦੇ ਟ੍ਰੇਸ ਕਮਿਟ ਕੀਤੇ ਹੋਏ ਹਨ। |
| `test_migration.py` | 25 ਆਫ਼ਲਾਈਨ ਟੈਸਟ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਮਿਤੀ ਵਾਲੇ ਰਿਮੋਟ ਸਬੂਤ ਦੀ ਵਿਆਖਿਆ ਵੀ ਸ਼ਾਮਲ ਹੈ। |

## ਚਲਾਓ

ਹਰੇਕ ਪੀਅਰ ਅਜ਼ਮਾਓ। ਜਾਂਚ ਦਾ ਮੂਲ ਟਾਈਮਆਉਟ 10 ਸਕਿੰਟ ਹੈ, ਕਿਉਂਕਿ ਠੰਢਾ
`MCPServer` ਚਾਲੂ ਹੋਣ ਵਿੱਚ ਕੁਝ ਸਕਿੰਟ ਲੈ ਸਕਦਾ ਹੈ।

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

ਉਮੀਦ ਕੀਤਾ ਆਉਟਪੁੱਟ, ਇਸ ਕ੍ਰਮ ਵਿੱਚ:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)

PermissionDeniedError: server/discover was refused with -32010: Permission denied: set WEATHER_TOKEN
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (no reply to server/discover within 1s)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

ਦੂਜੀਆਂ ਅਤੇ ਚੌਥੀਆਂ ਕਮਾਂਡਾਂ ਕੋਡ 1 ਨਾਲ ਬੰਦ ਹੁੰਦੀਆਂ ਹਨ। ਜੋੜੋ `--trace my-run.jsonl` ਕਿਸੇ ਵੀ ਕਮਾਂਡ ਨਾਲ
ਤਾਂ ਜੋ ਇਸ ਦਾ JSON Lines ਟ੍ਰੇਸ ਬਣਿਆ ਰਹੇ।

ਕਮਿਟ ਕੀਤੇ ਟ੍ਰੇਸ ਮੁੜ ਲਿਖਣ ਲਈ ਚਲਾਓ `python -W error probe_client.py --record-traces`.
ਆਉਟਪੁੱਟ ਬਾਈਟ-ਸਥਿਰ ਹੈ, ਇਸ ਲਈ `git diff traces` ਖਾਲੀ ਰਹਿੰਦਾ ਹੈ, ਜਦ ਤੱਕ SDK ਜਾਂ ਕੋਈ
ਪੀਅਰ ਵਾਇਰ ਉੱਤੇ ਭੇਜੀ ਜਾਣ ਵਾਲੀ ਚੀਜ਼ ਨਾ ਬਦਲੇ।

ਵਿਕਲਪਿਕ [ਰਿਮੋਟ ਨਿਰੀਖਣ](../../remote-observations/README.md) ਦੀ ਤੁਲਨਾ ਕਰਦਾ ਹੈ
ਫ੍ਰੋਜ਼ਨ ਪੀਅਰਾਂ ਨਾਲ ਇੱਕ ਮਿਤੀ ਵਾਲੇ ਜਨਤਕ ਐਂਡਪੌਇੰਟ ਦੀ। ਇਸ ਦੀਆਂ ਨੈੱਟਵਰਕ ਕਮਾਂਡਾਂ ਲਈ ਲੋੜ ਹੈ
`--live`; ਹੇਠਾਂ ਦਿੱਤਾ ਕੋਈ ਵੀ ਟੈਸਟ ਉਸ ਸੇਵਾ ਨਾਲ ਸੰਪਰਕ ਨਹੀਂ ਕਰਦਾ।

## ਜਾਂਚੋ

```powershell
python -W error -m unittest -v test_migration
```

ਜਾਂ, pytest ਇੰਸਟਾਲ ਹੋਣ 'ਤੇ, `python -m pytest -q`। ਉਮੀਦ ਕਰੋ
`Ran 25 tests` ਅਤੇ `OK`।
ਟੈਸਟ ਸੂਟ ਨੂੰ ਲਗਭਗ 20–60 ਸਕਿੰਟ ਲੱਗਦੇ ਹਨ, ਜ਼ਿਆਦਾਤਰ ਪੀਅਰ ਪ੍ਰਕਿਰਿਆਵਾਂ ਸ਼ੁਰੂ ਕਰਨ ਵਿੱਚ। ਹਰ ਪੀਅਰ
ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚੱਲਦਾ ਹੈ, ਇਸ ਲਈ ਨੈੱਟਵਰਕ ਦੀ ਲੋੜ ਨਹੀਂ। ਚੁੱਪ ਪੀਅਰ ਦੀ ਉਡੀਕ ਕਰਨ ਵਾਲੇ ਟੈਸਟ
0.5-ਸਕਿੰਟ ਦਾ ਟਾਈਮਆਉਟ ਵਰਤਦੇ ਹਨ ਜੋ ਟੈਸਟ ਵਿੱਚ ਪਾਸ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਕੋਈ ਸਲੀਪ ਨਹੀਂ ਕਰਦਾ।

| ਟੈਸਟ | ਇਹ ਕੀ ਸਾਬਤ ਕਰਦਾ ਹੈ |
| --- | --- |
| `test_discover_success_runs_modern` | (a) ਇੱਕ `DiscoverResult` 2026-07-28 ਚੁਣਦਾ ਹੈ, ਅਤੇ ਟੂਲ ਵਰਤਣ ਤੋਂ ਪਹਿਲਾਂ ਇਕੱਲੀ ਬੇਨਤੀ ਇਹ ਹੈ `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) ਪਛਾਣਿਆ ਹੋਇਆ `-32022` ਨਾਲ `data.supported` ਇੱਕ ਵਾਰ ਸਾਂਝੇ ਵਰਜਨ 'ਤੇ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਦਾ ਹੈ ਅਤੇ ਕਦੇ ਵੀ ਇਹ ਨਹੀਂ ਭੇਜਦਾ `initialize`। ਇਹ SDK ਪੀਅਰ ਅਤੇ ਸਖ਼ਤ ਪੀਅਰ ਦੋਵਾਂ ਉੱਤੇ ਚੱਲਦਾ ਹੈ। |
| `test_no_mutual_version_never_falls_back` | (b) ਇੱਕ `-32022` ਜਿਸ ਦਾ ਕੋਈ ਸਾਂਝਾ ਵਰਜਨ ਨਹੀਂ, ਇਹ ਗਲਤੀ ਦਿੰਦਾ ਹੈ `NoMutualVersionError`, ਫਾਲਬੈਕ ਨਹੀਂ ਕਰਦਾ। |
| `test_other_modern_errors_never_fall_back` | `-32020` ਅਤੇ `-32021` ਸਾਬਤ ਕਰਦੇ ਹਨ ਕਿ ਪੀਅਰ ਆਧੁਨਿਕ ਹੈ, ਇਸ ਲਈ ਇਹ ਕਦੇ ਫਾਲਬੈਕ ਸ਼ੁਰੂ ਨਹੀਂ ਕਰਦੇ। |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 ਅਤੇ ਗੈਰ-ਖੋਜ ਨਤੀਜਾ—ਸਾਰੇ ਫਾਲਬੈਕ ਕਰਦੇ ਹਨ, ਇਸ ਲਈ ਫਾਲਬੈਕ ਸਿਰਫ਼ ਇੱਕ ਗਲਤੀ ਕੋਡ ਉੱਤੇ ਨਿਰਭਰ ਨਹੀਂ ਹੈ। |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) ਦਿੱਤੇ ਗਏ ਟਾਈਮਆਉਟ ਦੇ ਅੰਦਰ ਜਵਾਬ ਨਾ ਮਿਲਣ 'ਤੇ, ਇਜਾਜ਼ਤ ਹੋਣ ਤੇ ਫਾਲਬੈਕ ਹੁੰਦਾ ਹੈ; ਨਹੀਂ ਤਾਂ ਇਸ ਨੂੰ ਰੱਦ ਕਰ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ। |
| `test_dead_peer_fails_within_the_bound` | ਜੋ ਪੀਅਰ ਨਾ ਜਾਂਚ ਦਾ ਜਵਾਬ ਦਿੰਦਾ ਹੈ, ਨਾ ਹੀ `initialize` ਨਿਰਧਾਰਤ ਸਮੇਂ ਅੰਦਰ ਅਸਫਲ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਟ੍ਰੇਸ ਅਪ੍ਰਮਾਣਿਤ ਰਹਿੰਦਾ ਹੈ। |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | ਚੁੱਪਚਾਪ ਡਾਊਨਗ੍ਰੇਡ ਹੋਣਾ ਅਸਫਲਤਾ ਹੈ: 2026-07-28 ਲਾਜ਼ਮੀ ਕਰਨ ਵਾਲਾ ਕਲਾਇੰਟ ਇਹ ਗਲਤੀ ਦਿੰਦਾ ਹੈ `DowngradeRefusedError`, ਅਤੇ `require_modern` ਇਹ ਗਲਤੀ ਦਿੰਦਾ ਹੈ `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` ਕੋਈ ਜਾਂਚ ਨਹੀਂ ਭੇਜਦਾ। ਪੁਰਾਣਾ ਪੀਅਰ ਚਲਦਾ ਹੈ `tools/call`, ਫਿਰ SDK ਜਵਾਬ ਰੱਦ ਕਰਦਾ ਹੈ ਅਤੇ ਟ੍ਰੇਸ ਗਾਰਡ ਇਸ ਨੂੰ ਫੜ ਲੈਂਦਾ ਹੈ। |
| `test_permission_error_on_the_probe_never_falls_back` | ਜਾਂਚ ਦੌਰਾਨ -32010 ਅਨੁਮਤੀ ਗਲਤੀ ਕਦੇ ਵੀ ਇਹ ਸ਼ੁਰੂ ਨਹੀਂ ਕਰਦੀ `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | ਆਧੁਨਿਕ ਯੁੱਗ ਵਿੱਚ ਰੱਦ ਕੀਤੀ ਕਾਲ ਅਸਫਲਤਾ ਹੈ, ਡਾਊਨਗ੍ਰੇਡ ਕਰਨ ਦਾ ਕਾਰਨ ਨਹੀਂ। ਟੋਕਨ ਨਾਲ ਉਹੀ ਕਾਲ ਸਫਲ ਹੁੰਦੀ ਹੈ। |
| `test_http_401_and_403_never_trigger_downgrade` | ਜਾਂਚ ਦੌਰਾਨ HTTP 401 ਅਤੇ 403 ਇਹ ਗਲਤੀ ਦਿੰਦੇ ਹਨ `PermissionDeniedError` ਭਾਵੇਂ ਪੁਰਾਤਨ ਮੋਡ ਦੀ ਇਜਾਜ਼ਤ ਹੋਵੇ। |
| `test_http_empty_400_falls_back_only_when_allowed` | ਖਾਲੀ HTTP 400 ਪੁਰਾਤਨਤਾ ਦਾ ਸਬੂਤ ਹੈ, ਇਸ ਲਈ ਸਿਰਫ਼ ਇਜਾਜ਼ਤ ਹੋਣ 'ਤੇ ਹੀ ਫਾਲਬੈਕ ਕਰਦਾ ਹੈ। |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | ਦੱਸਦਾ ਹੈ ਕਿ ਲੈਬ ਦੀ ਨੀਤੀ ਹੋਰ ਸਖ਼ਤ ਕਿਉਂ ਹੈ: SDK 2.3.0 `mode="auto"` ਸਿਰਫ਼ 401 ਮਿਲਣ 'ਤੇ ਡਾਊਨਗ੍ਰੇਡ ਕਰਦਾ ਹੈ। |
| `test_structured_content_matches_the_output_schema` | `structuredContent` ਇਸ਼ਤਿਹਾਰ ਕੀਤੀ ਸਕੀਮਾ ਦੇ ਮੁਤਾਬਕ ਜਾਂਚਦਾ ਹੈ `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | ਨਕਾਰਾਤਮਕ ਮਾਮਲਾ। ਸਕੀਮਾ ਤੋੜਨ ਵਾਲੀ ਸਮੱਗਰੀ ਦੋਵਾਂ ਯੁੱਗਾਂ ਵਿੱਚ ਰੱਦ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। |
| `test_unsupported_feature_is_reported_not_failed` | ਗੁੰਮ ਸਮਰੱਥਾ ਜਾਂ ਟੂਲ ਦੀ ਰਿਪੋਰਟ ਇਸ ਤਰ੍ਹਾਂ ਕੀਤੀ ਜਾਂਦੀ ਹੈ `unsupported` ਅਤੇ ਕੁਝ ਵੀ ਨਹੀਂ ਭੇਜਦਾ। |
| `test_committed_traces_prove_old_and_new` | ਕਮਿਟ ਕੀਤੇ ਟ੍ਰੇਸ ਸਾਬਤ ਕਰਦੇ ਹਨ ਕਿ 2025-11-25 (ਪਹਿਲਾਂ), 2026-07-28 (ਬਾਅਦ), ਅਤੇ ਜਾਣ-ਬੁੱਝ ਕੇ ਕੀਤਾ ਫਾਲਬੈਕ। |
| `test_fresh_captures_match_the_committed_traces` | ਨਵਾਂ ਕੈਪਚਰ ਕਮਿਟ ਕੀਤੇ ਟ੍ਰੇਸ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ, ਇਸ ਲਈ ਵਾਇਰ ਵਿੱਚ ਚੁੱਪਚਾਪ ਹੋਇਆ ਬਦਲਾਅ CI ਨੂੰ ਫੇਲ੍ਹ ਕਰਦਾ ਹੈ। |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` ਇੱਕ `float` ਪੈਰਾਮੀਟਰ ਰਜਿਸਟਰ ਕਰਨ 'ਤੇ ਇਹ ਗਲਤੀ ਦਿੰਦਾ ਹੈ `InvalidSignature` ਜਦੋਂ ਤੁਸੀਂ ਟੂਲ ਰਜਿਸਟਰ ਕਰਦੇ ਹੋ। |
| `test_observer_refuses_legacy_without_sending_initialize` | ਆਧੁਨਿਕ ਨਿਰੀਖਣ ਅਸਫਲ ਹੋਣ 'ਤੇ ਪੁਰਾਤਨ ਹੈਂਡਸ਼ੇਕ ਚੁੱਪਚਾਪ ਸ਼ੁਰੂ ਨਹੀਂ ਹੁੰਦਾ। |
| `test_explicit_legacy_observer_lists_without_calling_tools` | ਵੱਖਰਾ ਪੁਰਾਤਨ-ਮੋਡ ਵਿਕਲਪ ਸਾਂਝਾ ਕੀਤਾ ਰਿਵਿਜ਼ਨ ਦਰਜ ਕਰਦਾ ਹੈ ਅਤੇ ਟੂਲ ਚਲਾਏ ਬਿਨਾਂ ਕੈਟਾਲਾਗ ਪੰਨੇ ਦੀ ਸੂਚੀ ਦਿੰਦਾ ਹੈ। |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 ਅਤੇ 403 ਸਫਲ ਅਨੁਕੂਲਤਾ ਨਿਰੀਖਣ ਨਹੀਂ, ਸਗੋਂ ਗਲਤੀਆਂ ਹੀ ਰਹਿੰਦੇ ਹਨ। |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | ਛੱਡਣ ਨਾਲ `--live` ਕਿਸੇ ਵੀ ਨੈੱਟਵਰਕ ਕਨੈਕਸ਼ਨ ਜਾਂ ਆਉਟਪੁੱਟ ਫ਼ਾਈਲ ਤੋਂ ਪਹਿਲਾਂ ਹੀ ਅਸਫਲਤਾ ਹੁੰਦੀ ਹੈ। |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | ਮਿਤੀ ਵਾਲੇ Learn ਕੈਪਚਰ ਜੁਲਾਈ ਦੇ ਵਾਇਰ-ਸਬੂਤ ਮਾਪਦੰਡ ਨੂੰ ਪੂਰਾ ਨਹੀਂ ਕਰ ਸਕਦੇ। |

ਫੋਲਡਰ ਦੀ ਕੰਪਾਇਲੇਸ਼ਨ ਜਾਂਚ ਕਰਨ ਲਈ ਚਲਾਓ `python -m compileall -q .`.

ਵਾਪਸ ਜਾਓ [ਪਾਠ ਦੀ ਜਾਣ-ਪਛਾਣ](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->