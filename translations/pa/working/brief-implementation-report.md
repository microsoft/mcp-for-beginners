# ਉਤਪਾਦਨ-ਅੰਤਰ ਸੰਖੇਪ: ਲਾਗੂਕਰਨ ਰਿਪੋਰਟ

ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ਰਿਪੋਰਟ ਦੀ ਮਿਤੀ:** 2026-12-05.
**ਸੰਖੇਪ:** "MCP for Beginners: ਮੌਜੂਦਾ ਕੋਰਸ ਉਤਪਾਦਨ ਲਈ ਕਿੱਥੇ ਅਧੂਰਾ ਰਹਿ ਜਾਂਦਾ ਹੈ",
ਜਾਂਚਿਆ ਗਿਆ `063e064` ਸਥਿਰ ਸੋਧ 2026-07-28 ਦੇ ਮੁਕਾਬਲੇ।
**ਬ੍ਰਾਂਚ ਦਾ ਆਧਾਰ:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**ਦਾਇਰਾ:** ਮੋਡੀਊਲ 00–12 ਦੇ ਅੰਗਰੇਜ਼ੀ ਸਰੋਤ, ਰੂਟ ਦਸਤਾਵੇਜ਼ ਅਤੇ CI। ਇਸ ਅਧੀਨ ਕੋਈ ਫ਼ਾਈਲ
`translations/` ਜਾਂ `translated_images/` ਸੰਪਾਦਿਤ ਨਹੀਂ ਕੀਤੀ ਗਈ।

> [!NOTE]
> ਇਹ ਰਿਪੋਰਟ ਖੁੱਲ੍ਹੇ ਅੰਤਰਾਂ ਬਾਰੇ ਬਿਆਨਾਂ ਦੀ ਥਾਂ ਲੈਂਦੀ ਹੈ
> [2026-07-28 ਮਾਈਗ੍ਰੇਸ਼ਨ ਸੂਚੀ](mcp-2026-07-28-migration.md) ਜਿੱਥੇ ਦੋਵੇਂ
> ਵੱਖਰੇ ਹਨ। ਉਹ ਸੂਚੀ ਮਿਤੀ-ਅੰਕਿਤ ਆਡਿਟ ਇਤਿਹਾਸ ਵਜੋਂ ਜਿਉਂ ਦੀ ਤਿਉਂ ਰੱਖੀ ਗਈ ਹੈ।

## ਨਤੀਜਿਆਂ ਨੂੰ ਕਿਵੇਂ ਪੜ੍ਹਨਾ ਹੈ

**ਗੁੰਮ ਕਲਾਇੰਟ/ਸਰਵਰ ਗੇਟ ਹੁਣ ਲਾਗੂ ਕੀਤਾ ਗਿਆ ਹੈ.** ਯੋਜਨਾ ਦਾ ਮਿਲਾਨ
5 ਦਸੰਬਰ ਨੂੰ ਪਤਾ ਲੱਗਾ ਕਿ ਮੂਲ ਗੇਟ ਸਿਰਫ਼ ਸਰਵਰਾਂ ਦੀ ਜਾਂਚ ਕਰਦਾ ਸੀ। ਅਗਲਾ ਕੰਮ
ਸਾਰੇ 32 ਲਾਜ਼ਮੀ ਅੱਪਸਟ੍ਰੀਮ ਕਲਾਇੰਟ ਦ੍ਰਿਸ਼ ਅਤੇ ਇੱਕ ਨੈਗੇਟਿਵ ਕਲਾਇੰਟ ਜੋੜਦਾ ਹੈ, ਅਤੇ
ਸਬੂਤ ਸੰਭਾਲ ਕੇ ਰੱਖਦਾ ਹੈ। 36 ਮੈਟ੍ਰਿਕਸ ਕਤਾਰਾਂ ਹੇਠਾਂ ਦਿੱਤੇ ਸਿੱਖਿਆਤਮਕ/ਫਿਕਸਚਰ
ਮਾਪਦੰਡਾਂ ਅਨੁਸਾਰ OK ਹਨ, ਉਤਪਾਦਨ-ਤਿਆਰੀ ਦਾ ਪ੍ਰਮਾਣੀਕਰਨ ਨਹੀਂ। ਪੰਜ ਮਿਆਰੀ
ਸਰਵਰ ਅਸਫਲਤਾਵਾਂ ਠੀਕ ਕੀਤੀਆਂ ਗਈਆਂ; **29 ਨੂੰ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਇਸ ਤਰ੍ਹਾਂ ਦਰਜ ਕੀਤਾ ਗਿਆ ਹੈ ਕਿ ਉਹ
ਪਾਠ ਦੇ ਦਾਇਰੇ ਵਿੱਚ ਲਾਗੂ ਨਹੀਂ**.

- **ਜਾਂਚਿਆ ਗਿਆ** ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਚੈੱਕ-ਇਨ ਕੀਤਾ ਟੈਸਟ ਵਿਹਾਰ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ ਅਤੇ ਹੇਠਾਂ ਦਿੱਤੇ
  ਵਾਤਾਵਰਣ ਵਿੱਚ ਪਾਸ ਹੋਇਆ।
- **ਸਿਖਾਇਆ ਗਿਆ** ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਪਾਠ ਨਿਯਮ ਦੀ ਵਿਆਖਿਆ ਕਰਦਾ ਹੈ, ਪਰ ਕੋਰਸ ਦੇ ਕਿਸੇ ਨਮੂਨੇ ਵਿੱਚ ਇਸ ਲਈ
  ਚੱਲਣਯੋਗ ਸਤਹ ਨਹੀਂ ਹੈ। ਕਾਰਨ ਦਿੱਤਾ ਗਿਆ ਹੈ।
- **ਅਣਪੜਤਾਲਿਆ** ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਜਾਂਚ ਨਹੀਂ ਚਲਾਈ ਗਈ, ਅਤੇ ਕਾਰਨ ਦਿੱਤਾ ਗਿਆ ਹੈ।
- ਅੰਤਰ ਮੈਟ੍ਰਿਕਸ ਵਿੱਚ OK ਸਥਿਤੀ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਸੰਖੇਪ ਵਿੱਚ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਕਾਰਵਾਈ
  ਕੀਤੀ ਗਈ ਅਤੇ ਇਸ ਦਾ ਫਿਕਸਚਰ ਜਾਂ ਟੈਸਟ ਪਾਸ ਹੋਇਆ। ਇਹ ਕੋਰਸ ਦੇ ਹਰ
  ਲਾਗੂਕਰਨ ਨੂੰ ਪ੍ਰਮਾਣਿਤ ਨਹੀਂ ਕਰਦਾ।

## ਵਾਤਾਵਰਣ

| ਟੂਲ | ਵਰਤਿਆ ਸੰਸਕਰਣ | ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਟੀਚਾ |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (ਬਿਲਡ ਮਸ਼ੀਨ 'ਤੇ ਉਪਲਬਧ ਨਹੀਂ; ਬਿਲਕੁਲ ਇਸ ਪੈਚ ਲਈ ਅਣਪੜਤਾਲਿਆ) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| ਅੱਪਸਟ੍ਰੀਮ ਅਨੁਕੂਲਤਾ | `@modelcontextprotocol/conformance@0.2.0-alpha.12` ਇੱਥੇ `c37eec8` | ਵੇਖੋ [ਅਨੁਕੂਲਤਾ ਪਿੰਨ](#open-decisions-and-defaults) |

ਸਾਰੇ ਸਥਾਨਕ ਰਨ Windows 11 'ਤੇ ਕੀਤੇ ਗਏ। ਪੈਕੇਜ ਰੀਸਟੋਰ ਇੱਕ ਅੰਦਰੂਨੀ ਮਿਰਰ ਰਾਹੀਂ ਕੀਤੇ ਗਏ, ਇਸ ਲਈ
ਜਨਤਕ npm ਜਾਂ PyPI ਰੀਸਟੋਰ ਅਣਪੜਤਾਲਿਆ ਹੈ।

ਉੱਪਰ ਦਿੱਤਾ ਸਥਾਨਕ ਵਾਤਾਵਰਣ ਇਸ ਤੋਂ ਵੱਖਰਾ ਹੈ
[ਦੇਖੇ ਗਏ GitHub Actions ਰਨਾਂ](#observed-github-actions)ਤੋਂ।
[ਮਿਤੀ-ਅੰਕਿਤ ਰਿਮੋਟ ਨਿਰੀਖਣਾਂ](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
ਵਿੱਚ ਉਹੀ Python ਕਲਾਇੰਟ ਵਰਤਿਆ ਗਿਆ, ਬਿਨਾਂ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਜਾਂ ਟੂਲ ਕਾਲਾਂ ਦੇ।

## ਭਾਗ 10 ਨੂੰ ਦੁਹਰਾਉਣਾ

| ਕਮਾਂਡ | ਨਤੀਜਾ |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 ਟੈਸਟ OK, ਜਿਸ ਵਿੱਚ localhost/127.0.0.1 Origin ਦੀ ਸਵੀਕ੍ਰਿਤੀ ਅਤੇ ਬਾਹਰੀ-Origin ਦੀ ਰੱਦਗੀ ਸ਼ਾਮਲ ਹੈ |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 ਟੈਸਟ OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 ਪਾਸ |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 ਪਾਸ |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 ਪਾਸ |

ਰਿਮੋਟ-ਨਿਰੀਖਣ ਬਦਲਾਵਾਂ ਤੋਂ ਬਾਅਦ 5 ਦਸੰਬਰ ਨੂੰ ਸਾਰੀਆਂ ਪੰਜ ਕਮਾਂਡਾਂ ਮੁੜ ਚਲਾਈਆਂ ਗਈਆਂ।
loopback-Origin ਬਦਲਾਅ ਤੋਂ ਬਾਅਦ, 3.17 ਪ੍ਰੋਟੋਕੋਲ ਟੈਸਟ ਅਤੇ ਦੋਵੇਂ ਅੱਪਸਟ੍ਰੀਮ
ਸਰਵਰ ਰਨ ਮੁੜ ਚਲਾਏ ਗਏ: ਪਾਠ ਸਰਵਰ ਵਿੱਚ 29 ਜਾਣੀਆਂ, 0 ਅਣਉਮੀਦ ਅਤੇ 0 ਪੁਰਾਣੀਆਂ
ਬੇਸਲਾਈਨ ਜਾਂਚਾਂ ਹਨ, ਅਤੇ ਰੈਫ਼ਰੈਂਸ ਫਿਕਸਚਰ ਬਿਨਾਂ ਕਿਸੇ ਬੇਸਲਾਈਨ ਦੇ ਸਾਰੇ 37 ਲਾਜ਼ਮੀ ਦ੍ਰਿਸ਼ ਪਾਸ ਕਰਦਾ ਹੈ।
ਵਿਸਤ੍ਰਿਤ ਮਾਈਗ੍ਰੇਸ਼ਨ ਸੂਟ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਪਾਸ ਹੋਇਆ **25 ਟੈਸਟ,
21 ਸਬਟੈਸਟ**; ਇਸ ਦੇ ਪੰਜ ਨਿਰੀਖਣ ਟੈਸਟ ਸਿਰਫ਼ loopback ਜਾਂ ਜੰਮੇ ਹੋਏ ਫ੍ਰੇਮ ਵਰਤਦੇ ਹਨ।

3.18 HTTP readiness probe ਹੁਣ ਪਹਿਲੇ ਠੰਢੇ ਰਨ 'ਤੇ ਸਮਾਂ ਸਮਾਪਤ ਨਹੀਂ ਕਰਦਾ। ਸੁਧਾਰ
ਇਸ ਵਿੱਚ ਹੈ [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
ਕਿਸੇ ਦਾਅਵੇ ਨੂੰ ਕਮਜ਼ੋਰ ਨਹੀਂ ਕੀਤਾ ਗਿਆ।

### ਨਮੂਨਾ CI ਅਤੇ ਭਾਸ਼ਾ ਸੂਟ

ਨਮੂਨਾ ਰਨਰ [`samples_ci.py`](../../../.github/scripts/samples_ci.py)ਹੈ, ਜਿਸਨੂੰ ਚਲਾਉਂਦਾ ਹੈ
। [`samples.json`](../../../.github/samples.json)ਇਸ ਦੇ ਆਪਣੇ ਯੂਨਿਟ ਟੈਸਟ ਪਾਸ ਹਨ (55 OK,
ਇਸ ਵਿੱਚ ਰਿਮੋਟ ਕੈਪਚਰ ਬਦਲਣ 'ਤੇ ਔਫ਼ਲਾਈਨ ਮਾਈਗ੍ਰੇਸ਼ਨ ਸੂਟ ਦੀ ਚੋਣ ਵੀ ਸ਼ਾਮਲ ਹੈ).
ਇਹ ਹਰ ਸੂਟ ਦੇ ਵੱਖਰੇ ਨਤੀਜੇ ਹਨ, ਪੂਰੇ ਕੋਰਸ ਦੀ ਪਾਸ ਦਰ ਨਹੀਂ।

| ਈਕੋਸਿਸਟਮ | ਨਤੀਜਾ | ਨਹੀਂ ਚਲਾਇਆ, ਅਤੇ ਕਾਰਨ |
| --- | --- | --- |
| npm (TypeScript) | ਪਾਸ | ਕੋਈ ਨਹੀਂ |
| pip (Python) | ਪਾਸ | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` ਅਣਪੜਤਾਲਿਆ (AI Toolkit ਹੋਸਟ ਦੀ ਲੋੜ ਹੈ)। ਮੋਡੀਊਲ 05 ਦੀ ਸੂਟ ਕਮਾਂਡ ਪਾਸ ਹੁੰਦੀ ਹੈ (33 ਪਾਸ), ਪਰ ਇਸ ਦੀ CI ਇੰਸਟਾਲੇਸ਼ਨ ਅਣਪੜਤਾਲੀ ਹੈ ਕਿਉਂਕਿ ਮਿਰਰ ਪਿੱਛੇ ਹੈ `openai==3.61.0`, ਇੱਕ ਅੱਪਸਟ੍ਰੀਮ Dependabot ਪਿੰਨ |
| NuGet (.NET) | ਪਾਸ | ਕੋਈ ਨਹੀਂ |
| Maven (Java) | ਪਾਸ | ਕੋਈ ਨਹੀਂ |
| Cargo (Rust) | ਪਾਸ | `03-llm-client` ਅਤੇ `06-http-streaming` HTTP ਸਰਵਰ ਲਈ C ਕੰਪਾਈਲਰ ਦੀ ਲੋੜ ਹੈ `ring`/`aws-lc-sys`; ਇਸ ਮਸ਼ੀਨ 'ਤੇ ਅਣਪੜਤਾਲਿਆ |
| ਅੱਪਸਟ੍ਰੀਮ ਅਨੁਕੂਲਤਾ | ਅਗਲੇ ਸਥਾਨਕ ਰਨ: 32 ਲਾਜ਼ਮੀ ਕਲਾਇੰਟ ਦ੍ਰਿਸ਼ ਪਾਸ (402 ਜਾਂਚਾਂ); 37 ਲਾਜ਼ਮੀ ਫਿਕਸਚਰ-ਸਰਵਰ ਦ੍ਰਿਸ਼ ਪਾਸ; ਦੋਵੇਂ ਨੈਗੇਟਿਵ ਕੰਟਰੋਲ ਬਿਲਕੁਲ ਉਮੀਦ ਮੁਤਾਬਕ ਫੇਲ੍ਹ; ਮਿਆਰੀ ਸਰਵਰ ਵਿੱਚ 29 ਜਾਣੀਆਂ, 0 ਅਣਉਮੀਦ, 0 ਪੁਰਾਣੀਆਂ ਅਸਫਲਤਾਵਾਂ | ਪਹਿਲਾਂ ਦੇ GitHub Actions `def2bac38` ਵਿੱਚ ਸਿਰਫ਼ ਸਰਵਰ ਅਤੇ 34 ਮਿਆਰੀ ਅਸਫਲਤਾਵਾਂ ਸ਼ਾਮਲ ਸਨ; ਇਹ ਅਗਲੇ ਕੰਮ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕਰਦਾ |

ਇੱਕ ਸਾਦਾ `pytest` ਵਿੱਚ `05-AdvancedTopics` ਲੈਬ ਫੋਲਡਰ ਇਕੱਠੇ ਕਰਨ ਲਈ ਪਹਿਲਾਂ
ਨੂੰ ਮੁੜ-ਮੁੜ `client.py` ਅਤੇ `server.py` ਨਾਂ ਇਕ-ਦੂਜੇ ਨਾਲ ਟਕਰਾਉਂਦੇ ਸਨ।
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) ਹੁਣ ਇਸਨੂੰ ਸੀਮਿਤ ਕਰਦਾ ਹੈ
ਮੋਡੀਊਲ ਸੂਟ ਤੱਕ, ਜੋ CI ਕਮਾਂਡ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ। ਲੈਬਾਂ ਦੀਆਂ ਆਪਣੀਆਂ
`unittest` ਕਮਾਂਡਾਂ ਹਨ।

### ਦੇਖੇ ਗਏ GitHub Actions

ਦੀ [ਅਨੁਕੂਲਤਾ ਰਨ](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
ਸਫਲਤਾਪੂਰਵਕ ਪੂਰੀ ਹੋਈ **2026-12-05 ਨੂੰ 01:58:02 UTC ਵਜੇ** ਲਈ
`def2bac38bfe60a1c4e59e6d28f708eaef134846`। ਇਸ ਦੇ ਲੌਗ ਦਿਖਾਉਂਦੇ ਹਨ:

- ਮਿਆਰੀ ਸਰਵਰ: ਬੇਸਲਾਈਨ ਵਿੱਚ 34 ਜਾਣੀਆਂ ਅਸਫਲਤਾਵਾਂ, 0 ਅਣਉਮੀਦ, 0 ਪੁਰਾਣੀਆਂ।
- ਫਿਕਸਚਰ ਸਰਵਰ: ਕੋਈ ਲਾਜ਼ਮੀ ਜਾਂਚ ਫੇਲ੍ਹ ਨਹੀਂ ਹੋਈ।
- ਨੈਗੇਟਿਵ ਫਿਕਸਚਰ: ਬਿਲਕੁਲ ਉਮੀਦ ਕੀਤੀਆਂ ਤਿੰਨ ਸੰਸਕਰਣ ਜਾਂਚਾਂ 'ਤੇ exit 1।

ਦੀ [ਨਮੂਨਾ CI ਰਨ](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
ਉਸੇ ਸੋਧ ਲਈ ਸਫਲਤਾਪੂਰਵਕ ਪੂਰੀ ਹੋਈ **2026-12-05 ਨੂੰ 02:08:12 UTC ਵਜੇ**:
ਸਾਰੀਆਂ **58 ਜੌਬਾਂ** ਸਫਲ ਹੋਈਆਂ (ਚੋਣ ਸਮੇਤ 57 ਨਮੂਨਾ ਜੌਬਾਂ)। ਇਸ ਵਿੱਚ ਸ਼ਾਮਲ ਹਨ
TypeScript auth ਟੈਸਟ, wire ਡਰਾਈਵਰ, Python/.NET ਕਾਂਟ੍ਰੈਕਟ ਅਤੇ Java/Rust ਸੂਟ।
ਵਰਕਫ਼ਲੋ ਇਸ 'ਤੇ ਚੱਲਿਆ `ubuntu-24.04`; ਪਾਠ 3.20 ਦੀਆਂ ਪੰਜ ਭਾਸ਼ਾ ਜੌਬਾਂ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ
ਨਵੇਂ ਔਫ਼ਲਾਈਨ ਰਿਮੋਟ-ਨਿਰੀਖਣ ਟੈਸਟ ਸ਼ਾਮਲ ਹਨ, ਪਾਸ ਹੋਏ। ਇਹ ਵਰਕਫ਼ਲੋ-ਜੌਬ ਦੇ
ਨਤੀਜੇ ਹਨ, ਪੂਰੇ ਕੋਰਸ ਦੇ ਟੈਸਟ-ਕੇਸਾਂ ਦੀ ਪਾਸ ਦਰ ਨਹੀਂ।

ਇਹ ਰਨ ਇੱਥੇ ਦਿੱਤੇ ਪੁਰਾਣੇ ਸਬੂਤਾਂ ਦੀ ਥਾਂ ਲੈਂਦੇ ਹਨ `da9ffd081`, ਰਿਪੋਰਟ ਦੀ
ਪਹਿਲਾਂ ਵਾਲੀ ਲੰਬਿਤ-Linux-ਪੜਤਾਲ ਚੇਤਾਵਨੀ ਸਮੇਤ। ਇਹ ਸਿਰਫ਼ ਦਰਸਾਈ ਸੋਧ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦੇ ਹਨ;
ਨਾ ਕੋਈ ਕਤਾਰਬੱਧ ਜੌਬ ਅਤੇ ਨਾ ਹੀ ਪੁਰਾਣੀ ਸੋਧ ਦੀ ਪਾਸ ਸਥਿਤੀ ਨਵੀਂ ਕਮਿਟ ਨੂੰ ਪ੍ਰਮਾਣਿਤ ਕਰਦੀ ਹੈ।

### ਅਨੁਕੂਲਤਾ ਅਗਲਾ ਕੰਮ, 5 ਦਸੰਬਰ

ਨਵੇਂ [ਕਲਾਇੰਟ ਗੇਟ](../.github/conformance/README.md#sdk-client-and-negative-client)
ਦੀ ਕੋਈ ਅਸਫਲਤਾ ਬੇਸਲਾਈਨ ਨਹੀਂ ਹੈ। ਸਾਰੇ 32 ਲਾਜ਼ਮੀ ਦ੍ਰਿਸ਼ ਪਾਸ ਹਨ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ
issuer-ਨੈਗੇਟਿਵ ਮਾਮਲੇ, scope step-up, metadata, header mirroring ਅਤੇ MRTR ਸ਼ਾਮਲ ਹਨ।
ਸੱਤ ਹੋਰ ਜਾਣਕਾਰੀ-ਮਾਤਰ ਦ੍ਰਿਸ਼ ਇਸ ਡਰਾਈਵਰ ਵੱਲੋਂ ਅਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਅਸਮਰਥਿਤ ਹਨ,
ਅਤੇ ਉਨ੍ਹਾਂ ਦੀਆਂ ਅੱਪਸਟ੍ਰੀਮ ਅਸਫਲਤਾਵਾਂ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਸੰਭਾਲੀਆਂ ਗਈਆਂ ਹਨ।

ਗੁੰਮ-metadata ਕਲਾਇੰਟ ਸਿਰਫ਼
`request-metadata:sep-2575-client-populates-meta`'ਤੇ ਫੇਲ੍ਹ ਹੁੰਦਾ ਹੈ। ਸੱਤ ਰਨਰ ਟੈਸਟ
ਗੁੰਮ ਨਤੀਜਿਆਂ, ਅਣਉਮੀਦ ਪਾਸਾਂ ਅਤੇ ਗਲਤ ਅਸਫਲਤਾਵਾਂ ਦੀ ਜਾਂਚ ਕਰਦੇ ਹਨ। ਦੋ ਅਸਲ-gateway ਟੈਸਟ
ਠੀਕ ਕੀਤੀ subscription stream ਅਤੇ identity metadata ਦੀ ਜਾਂਚ ਕਰਦੇ ਹਨ। ਸਾਰੀਆਂ ਪੰਜ §10
ਕਮਾਂਡਾਂ ਬਦਲਾਵਾਂ ਤੋਂ ਬਾਅਦ ਵੀ ਦਰਜ ਕੀਤੀਆਂ ਪਾਸ ਗਿਣਤੀਆਂ ਕਾਇਮ ਰੱਖਦੀਆਂ ਹਨ।

buffered listen ਜਵਾਬ ਠੀਕ ਕਰਨ
replica version metadata ਜੋੜਨ ਅਤੇ 3.17 HTTP ਭਾਸ਼ਾ ਪੋਰਟਾਂ ਵਿੱਚ ਸਿਰਫ਼ loopback Origins ਦੀ ਆਗਿਆ ਦੇਣ ਤੋਂ ਬਾਅਦ ਮਿਆਰੀ ਬੇਸਲਾਈਨ 34 ਤੋਂ ਘਟ ਕੇ 29 ਹੋ ਗਈ।
।
ਹਰ ਬਾਕੀ ਐਂਟਰੀ ਨੂੰ ਲੇਬਲ ਦਿੱਤਾ ਗਿਆ ਹੈ `not implemented in lesson scope`;
ਦੋ-ਟੂਲ ਬਾਸਕਟ ਨਮੂਨਾ ਉਹ ਅੱਪਸਟ੍ਰੀਮ ਫਿਕਸਚਰ ਸਮਰੱਥਾਵਾਂ ਨਹੀਂ ਦਿਖਾਉਂਦਾ।
ਵੱਖਰੇ ਤੌਰ 'ਤੇ, ਪੂਰਾ ਰੈਫ਼ਰੈਂਸ ਫਿਕਸਚਰ ਬਿਨਾਂ ਬੇਸਲਾਈਨ ਦੇ ਸਾਰੇ 37 ਲਾਜ਼ਮੀ ਸਰਵਰ ਦ੍ਰਿਸ਼ ਪਾਸ ਕਰਦਾ ਹੈ।
ਫਿਕਸਚਰ ਦਾ ਇਹ ਨਤੀਜਾ ਪਾਠ ਦੇ ਨਮੂਨੇ ਨੂੰ ਪ੍ਰਮਾਣਿਤ ਨਹੀਂ ਕਰਦਾ।

ਪਿੰਨ ਕੀਤਾ `json-schema-ref-no-deref` ਕਲਾਇੰਟ ਮੌਕ ਲਈ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ
ਚੁਣਿਆ ਹੋਇਆ ਪੁਰਾਣਾ lifecycle ਲਾਜ਼ਮੀ ਹੈ। ਇਸ ਦਾ ਪਾਸ ਹੋਣਾ ਸੁਰੱਖਿਅਤ `$ref` ਹੈਂਡਲਿੰਗ ਸਾਬਤ ਕਰਦਾ ਹੈ, ਜੁਲਾਈ ਵਾਲਾ wire
ਸਮਰਥਨ ਨਹੀਂ। ਡਰਾਈਵਰ ਇਸ ਅਪਵਾਦ ਨੂੰ ਹੋਰ wire ਸਬੂਤਾਂ ਨਾਲ ਦਰਜ ਕਰਦਾ ਹੈ।

## ਅੱਪਡੇਟ ਕੀਤਾ ਅੰਤਰ ਮੈਟ੍ਰਿਕਸ

ਹਰ ਕਤਾਰ ਵਿੱਚ ਖੇਤਰ ਲਈ ਸੰਖੇਪ ਦੀ ਮੂਲ ਸ਼ਬਦਾਵਲੀ ਰੱਖੀ ਗਈ ਹੈ। ਸੰਖੇਪ ਵਿੱਚ ਲਾਈਨ ਨੰਬਰ
ਜਾਂਚੀ ਗਈ ਕਮਿਟ ਨਾਲ ਸਬੰਧਤ ਹਨ।

| ਵਿਸ਼ੇਸ਼ਤਾ ਖੇਤਰ | ਪਹਿਲਾਂ | ਹੁਣ | ਸਬੂਤ | ਬਾਕੀ ਰਹਿੰਦਾ ਅੰਤਰ ਜਾਂ ਰੁਕਾਵਟ |
| --- | --- | --- | --- | --- |
| ਆਧੁਨਿਕ ਬੇਨਤੀ ਲਿਫ਼ਾਫ਼ਾ ਅਤੇ ਸੰਸਕਰਣ ਗਲਤੀਆਂ | OK | OK | ਵਿਆਖਿਆ-ਸਹਿਤ ਲਿਫ਼ਾਫ਼ਾ [ਪਹਿਲੇ ਸਰਵਰ](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) ਜਾਂਚਾਂ `-32022` ਨਾਲ `supported`/`requested` | ਕੋਈ ਨਹੀਂ |
| ਕੀ ਕਲਾਇੰਟ ਨੂੰ ਪਹਿਲਾਂ ਖੋਜ ਕਰਨੀ ਲਾਜ਼ਮੀ ਹੈ? | ਗਲਤ | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) ਹੁਣ ਕਹਿੰਦਾ ਹੈ "ਇਹ ਕਲਾਇੰਟ ਪਹਿਲਾਂ ਖੋਜ ਕਰਦਾ ਹੈ" ਅਤੇ ਦੋ ਵੈਧ ਪਹਿਲੀਆਂ ਬੇਨਤੀਆਂ ਦਿਖਾਉਂਦਾ ਹੈ; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) ਭੇਜਦਾ ਹੈ `tools/list` ਪੰਜ ਭਾਸ਼ਾਵਾਂ ਵਿੱਚ ਪਹਿਲੀ ਆਧੁਨਿਕ ਬੇਨਤੀ ਵਜੋਂ | ਕੋਈ ਨਹੀਂ |
| ਪਛਾਣ ਖੇਤਰ ਬਨਾਮ ਪ੍ਰਮਾਣੀਕਰਨ | ਅਸੰਗਤ | OK | [Security](../02-Security/README.md) ਅਤੇ [Core Concepts](../01-CoreConcepts/README.md) ਇਸ ਗੱਲ 'ਤੇ ਸਹਿਮਤ ਹਨ: ਪਛਾਣ SHOULD ਹੈ ਅਤੇ ਨਮੂਨੇ ਦੀ ਰਵਾਇਤ ਹੈ। [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | ਕੋਈ ਨਹੀਂ |
| Stdio ਅਨੁਕੂਲਤਾ ਅਤੇ fallback | ਉੱਪਰੀ | OK | ਜੰਮੇ ਹੋਏ peers [ਪਾਠ 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 ਟੈਸਟ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਰਿਮੋਟ-ਨਿਰੀਖਣ ਸੁਰੱਖਿਆ ਉਪਾਅ ਸ਼ਾਮਲ ਹਨ) ਨਾਲ TypeScript, C#, Rust ਅਤੇ Java ਪੋਰਟ। ਅਨੁਮਤੀ ਗਲਤੀਆਂ ਨੂੰ fallback ਤੋਂ ਵੱਖ ਰੱਖਿਆ ਜਾਂਦਾ ਹੈ | ਰਿਮੋਟ ਨਿਰੀਖਣ hosted July ਸਮਰਥਨ ਨੂੰ ਪ੍ਰਮਾਣਿਤ ਨਹੀਂ ਕਰਦੇ |
| ਕੋਈ sessions ਨਹੀਂ; ਸਰਵਰ ਵੱਲੋਂ ਜਾਰੀ ਕੀਤੇ handles | OK | OK | ਵਿੱਚ "Claim ticket" ਸ਼ਬਦਾਵਲੀ [3.17](../03-GettingStarted/17-stateless-core/README.md); ਕਾਲਰ A ਦਾ handle ਕਾਲਰ B ਲਈ ਰੱਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | ਕੋਈ ਨਹੀਂ |
| ਲਾਜ਼ਮੀ HTTP headers ਅਤੇ ਪੁਰਾਣਾ GET | OK | OK | ਨੈਗੇਟਿਵ header ਮਾਮਲੇ ਮੁੜ ਵਰਤੇ ਗਏ [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), ਸਮੇਤ `test_tools_list_without_mcp_name_passes` | ਕੋਈ ਨਹੀਂ |
| ਕਸਟਮ ਪੈਰਾਮੀਟਰ mirroring ਅਤੇ gateway ਨੀਤੀ | ਉੱਪਰੀ | OK | [Gateway lab](../05-AdvancedTopics/mcp-gateway-policy/README.md): ਵਿਆਖਿਆ-ਸਹਿਤ ਗੈਰ-ਗੁਪਤ `region`, ਵੈਧ/ਅਵੈਧ annotations, body mismatch; Python (44 ਟੈਸਟ) ਅਤੇ [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | ਵਿਕਲਪਿਕ APIM ਨੀਤੀ ਕਿਸੇ ਲਾਈਵ gateway 'ਤੇ ਲਾਗੂ ਨਹੀਂ ਕੀਤੀ ਗਈ (ਅਣਪੜਤਾਲਿਆ; ਕੋਈ ਭੁਗਤਾਨਸ਼ੁਦਾ ਸਰੋਤ ਨਹੀਂ) |
| SSE ਜਵਾਬ ਗੁੰਮ ਹੋਣਾ, ਮੁੜ ਕੋਸ਼ਿਸ਼ਾਂ | ਉੱਪਰੀ | OK | Gateway ਦੇ dropped-response ਟੈਸਟ (ਨਵੀਂ ਬੇਨਤੀ ID ਲਿਖਤ ਨੂੰ ਦੁਹਰਾਉਂਦੀ ਨਹੀਂ); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [ਰੀਅਲਟਾਈਮ ਟ੍ਰੇਸ](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | ਰੀਅਲਟਾਈਮ ਟ੍ਰੇਸ ਇਨ-ਮੈਮਰੀ ਟ੍ਰਾਂਸਪੋਰਟ ਵਰਤਦੇ ਹਨ |
| Subscriptions ਬਨਾਮ ਬੇਨਤੀ ਸੂਚਨਾਵਾਂ | ਉੱਪਰੀ | OK | [ਪਾਠ 3.19](../03-GettingStarted/19-subscriptions/README.md): ack, filter, subscription ID, sever ਅਤੇ ਮੁੜ ਸੁਣਨਾ, `test_graceful_close_then_relisten_and_refetch`; [wire recorder](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | ਸਿਰਫ਼ Python |
| ਕੈਸ਼ ਖੇਤਰ ਅਤੇ ਸਥਿਰ tools ਕ੍ਰਮ | OK | OK | 3.17 ਜਾਂਚਾਂ; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | ਕੋਈ ਨਹੀਂ |
| ਨਿੱਜੀ ਕੈਸ਼, ਪੰਨਾ-ਵੰਡ, prompt-cache ਦੀ ਲਾਗਤ | ਉੱਪਰੀ | OK | [Caching lab](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: ਠੰਢੇ/ਗਰਮ/ਮਿਆਦ ਪੁੱਗੇ ਗਿਣਤੀ-ਨਤੀਜੇ, ਵੱਖਰੇ cursors, ਕਾਲਰ ਬਦਲਾਅ, ਇੱਕ `listChanged` invalidation, MRTR ਕਦੇ ਕੈਸ਼ ਨਹੀਂ ਹੁੰਦਾ, prompt-prefix ਸਥਿਰਤਾ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਮਾਪੀ ਜਾਂਦੀ ਹੈ); [TypeScript ਪੋਰਟ](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Prompt-prefix ਸਥਿਰਤਾ ਬਾਈਟਾਂ ਵਿੱਚ ਮਾਪੀ ਜਾਂਦੀ ਹੈ, provider cache hits ਵਿੱਚ ਨਹੀਂ |
| ਸਰੋਤ ਅਤੇ ਰਾਖਵੇਂ ਤਰੁੱਟੀਆਂ | ਠੀਕ | ਠੀਕ | ਵਿੱਚ ਤਰੁੱਟੀਆਂ ਦੀ ਤੁਰੰਤ ਸੰਦਰਭ-ਸੂਚੀ [2026-07-28 ਦੀ ਗਾਈਡ](../01-CoreConcepts/mcp-2026-07-28.md) ਵਿੱਚ ਸ਼ਾਮਲ ਹਨ `-32021`, ਪੁਰਾਣਾ ਸਰਵਰ `-32002` ਅਤੇ ਰਾਖਵੀਂ ਰੇਂਜ | ਕੋਈ ਨਹੀਂ |
| ਹਟਾਏ ਗਏ ਤਰੀਕੇ ਅਤੇ ਅਪ੍ਰਚਲਿਤ Logging | ਠੀਕ | ਠੀਕ | ਸੰਦਰਭ ਕਾਰਡ ਉੱਤੇ ਲੌਗ-ਪੱਧਰ ਬਾਰੇ ਨੋਟ; `ping` ਅਤੇ `logging/setLevel` ਵਾਪਸ `404` ਨਾਲ `-32601` ਵਿੱਚ [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | ਕੋਈ ਨਹੀਂ |
| MCP ਹੌਪ ਉੱਤੇ ਟ੍ਰੇਸ ਪ੍ਰਸਾਰਣ | ਉੱਪਰੀ | ਠੀਕ | W3C `traceparent`/`tracestate`/`baggage` ਗੇਟਵੇ ਟੈਸਟਾਂ ਵਿੱਚ ਪੁਸ਼ਟੀਕਰਨ; ਦੋ ਪ੍ਰਕਿਰਿਆਵਾਂ ਵਿੱਚ ਆਪਸ ਵਿੱਚ ਜੁੜੇ ਟ੍ਰੇਸ [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | ਕੋਈ exporter ਬੈਕਐਂਡ ਨਹੀਂ ਚਲਾਇਆ ਜਾਂਦਾ |
| MRTR ਅਤੇ `resultType` | ਠੀਕ | ਠੀਕ | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) ਅਣਜਾਣ ਮੁੱਲ ਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ ਅਤੇ "ਗੈਰਹਾਜ਼ਰ ਦਾ ਮਤਲਬ ਪੂਰਾ ਹੈ" ਨੂੰ ਪੁਰਾਣੇ ਪੀਅਰਾਂ ਤੱਕ ਸੀਮਿਤ ਰੱਖਦਾ ਹੈ | ਕੋਈ ਨਹੀਂ |
| URL-ਮੋਡ elicitation | ਉੱਪਰੀ | ਠੀਕ | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): ਸਹੀ ਮੰਜ਼ਿਲ, ਸਹਿਮਤੀ, ਪਹਿਲਾਂ ਤੋਂ ਪ੍ਰਾਪਤੀ ਨਹੀਂ, ਫ੍ਰੇਮਾਂ ਵਿੱਚ ਕੋਈ ਰਾਜ਼ ਨਹੀਂ, ਨਤੀਜੇ ਲਈ ਮੁੜ ਕੋਸ਼ਿਸ਼, ਕੋਈ ਨਹੀਂ `elicitation/complete`; Java ਸਮਾਨਤਾ [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | ਕੋਈ ਬ੍ਰਾਊਜ਼ਰ ਸ਼ੁਰੂ ਨਹੀਂ ਹੁੰਦਾ; ਮੰਜ਼ਿਲ loopback fixture ਹੈ |
| Roots/ਅਨੁਕੂਲਤਾ ਸੰਕਲਪ ਵਜੋਂ Sampling | ਠੀਕ | ਠੀਕ | [3.14](../03-GettingStarted/14-sampling/README.md) ਆਪਣਾ URL ਅਤੇ redirect ਬਰਕਰਾਰ ਰੱਖਦਾ ਹੈ; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) ਸਪਸ਼ਟ ਆਰਗੂਮੈਂਟਾਂ ਨੂੰ ਪਹਿਲ ਦਿੰਦਾ ਹੈ; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) "ਮਾਡਲ ਨੂੰ ਸਿੱਧਾ ਕਾਲ ਕਰੋ" ਹੈ | ਕੋਈ ਨਹੀਂ |
| ਆਮ extension ਗੱਲਬਾਤ | ਉੱਪਰੀ | ਠੀਕ | ਵਿੱਚ extension ਸਮੇਤ ਅਤੇ ਬਿਨਾਂ extension ਦੇ ਇੱਕੋ ਬੇਨਤੀ [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) ਅਤੇ [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); EMA ਦਾ ਅਸਮਰਥਨ fallback | ਕੋਈ ਨਹੀਂ |
| Extension ਜਾਰੀ ਕਰਨ ਦੀ ਨੀਤੀ | ਪੁਰਾਣੀ | ਠੀਕ | 2026-07-28 ਦੀ ਗਾਈਡ ਵਿੱਚ Experimental, Beta ਅਤੇ Stable, ਅਤੇ package ਬਨਾਮ wire ਬਨਾਮ host ਸਮਰਥਨ [2026-07-28 ਦੀ ਗਾਈਡ](../01-CoreConcepts/mcp-2026-07-28.md) | ਕੋਈ ਨਹੀਂ |
| Async Tasks | ਉੱਪਰੀ | ਠੀਕ | [Tasks ਲੈਬ](../05-AdvancedTopics/mcp-tasks/README.md): ਚੋਣਵਾਂ ਸਰਗਰਮ ਕਰਨਾ, ਤੁਰੰਤ ਬਨਾਮ task, ਮੁੜ ਸ਼ੁਰੂ ਕਰਨਾ, jitter ਨਾਲ polling, `tasks/update`, ਅੰਤਿਮ ਨਤੀਜਾ, ਰੱਦ ਕਰਨ ਦਾ ਇਰਾਦਾ, ਗਲਤ ਕਾਲਰ; Python (21 ਟੈਸਟ) ਅਤੇ C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਇੱਥੇ ਨਿਰਧਾਰਤ ਹੈ `ext-tasks@cc9aaac`; ਕੋਈ TypeScript ਜਾਂ Rust Tasks ਲੈਬ ਨਹੀਂ |
| MCP Apps | ਠੀਕ | ਠੀਕ | ਵਿੱਚ UI ਤੋਂ ਬਿਨਾਂ host ਨਾਲ ਤੁਲਨਾ [3.15](../03-GettingStarted/15-mcp-apps/README.md) | ਕੋਈ ਨਹੀਂ |
| Enterprise ਪ੍ਰਬੰਧਿਤ auth ਅਤੇ M2M extension | ਗੈਰਮੌਜੂਦ | ਠੀਕ | [Enterprise ਵਿਕਲਪੀ ਵਿਸ਼ਾ](../05-AdvancedTopics/mcp-enterprise-auth/README.md): ਸੱਤ HTTP transcript, Python (33 ਟੈਸਟ) ਅਤੇ TypeScript (13); ਤਿੰਨ ਵੱਖਰੇ ਦਰਸ਼ਕ-ਵਰਗ, ਗਲਤ ਦਰਸ਼ਕ ਨੂੰ ਰੱਦ ਕਰਨਾ ਅਤੇ ਅਸਮਰਥਨ fallback | ਸਿਰਫ਼ ਸਥਾਨਕ issuers: ਅਸਲੀ Entra ਅਤੇ Okta, SAML assertions ਅਤੇ fixture ਦਾ `server/discover` ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਹੋਈ |
| Skills, Server Cards, Events | ਗੈਰਮੌਜੂਦ | ਠੀਕ | [ਤੁਲਨਾ ਪੰਨਾ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) ਪੜਾਅ ਅਤੇ ਮਿਤੀ ਸਮੇਤ; ਇੱਕ ਸੀਮਿਤ ਵਿਕਲਪੀ ਵਿਸ਼ਾ [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 ਟੈਸਟ)ਵਿੱਚ; ਕਾਰਡ ਅਤੇ skill ਜਾਂਚਾਂ [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills ਦੀ ਜਾਂਚ ਸਿਰਫ਼ host ਪਾਸੇ ਹੁੰਦੀ ਹੈ |
| OAuth, resource metadata, CIMD/DCR | ਠੀਕ | ਠੀਕ | ਵਿੱਚ ਦਰਜ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਕ੍ਰਮ [ਸੁਰੱਖਿਆ](../02-Security/README.md); DCR fallback ਟੈਸਟ ਬਰਕਰਾਰ ਰੱਖਿਆ ਗਿਆ ਹੈ | ਕੋਈ ਨਹੀਂ |
| RFC 9207 ਦੇ mix-up ਜਾਂਚਾਂ | ਠੀਕ | ਠੀਕ | ਪਾਠ-ਸਮੱਗਰੀ ਇਸ ਨਾਲ ਜੋੜਦੀ ਹੈ `flow.test.ts` ਕੇਸ ਅਤੇ ਤਿੰਨ issuers ਦੇ ਨਾਮ ਦਿੰਦੀ ਹੈ | ਕੋਈ ਨਹੀਂ |
| Scopes ਅਤੇ step-up | ਉੱਪਰੀ | ਠੀਕ | scopes ਦਾ ਮਿਲਾਪ, ਸੀਮਿਤ ਮੁੜ-ਕੋਸ਼ਿਸ਼ਾਂ, ਇਨਕਾਰ ਨਾਲ ਮੌਜੂਦਾ ਪਹੁੰਚ ਬਰਕਰਾਰ: ਗੇਟਵੇ step-up ਟੈਸਟ | ਕੋਈ PKCE ਬ੍ਰਾਊਜ਼ਰ ਪ੍ਰਵਾਹ ਨਹੀਂ (ਪੁਸ਼ਟੀ ਨਹੀਂ ਹੋਈ) |
| Refresh tokens ਅਤੇ path-ਅਧਾਰਿਤ issuer ਖੋਜ | ਉੱਪਰੀ | ਠੀਕ | Enterprise ਟੈਸਟਾਂ ਵਿੱਚ path ਵਾਲੇ issuer ਦੀ ਖੋਜ ਦਾ ਕ੍ਰਮ ਅਤੇ ਰੱਦ ਕੀਤਾ refresh token; ਦੋਵਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ ਪਹੁੰਚ ਦਾ ਘੇਰਾ ਨਹੀਂ ਵਧਾਉਂਦਾ | ਕੋਈ ਨਹੀਂ |
| Token passthrough, deputy, SSRF, handle ਚੋਰੀ | ਠੀਕ | ਠੀਕ | ਵਿੱਚ ਆਧੁਨਿਕ endpoints ਲਈ "State-handle hijacking" [ਸੁਰੱਖਿਆ](../02-Security/README.md) | ਕੋਈ ਨਹੀਂ |
| Tool poisoning, injected tool output, supply chain | ਉੱਪਰੀ | ਠੀਕ | ਵਿੱਚ offline gate [ਖੋਜ ਬਨਾਮ ਭਰੋਸਾ](../06-CommunityContributions/discover-vs-trust/README.md): ਬਦਲੇ ਵੇਰਵੇ ਲਈ ਨਵੀਂ ਮਨਜ਼ੂਰੀ ਲਾਜ਼ਮੀ ਹੈ, ਆਉਟਪੁੱਟ ਡਾਟਾ ਹੀ ਰਹਿੰਦੀ ਹੈ; tool-design ਜਾਂਚਾਂ | ਕੋਈ ਨਹੀਂ |
| Registry/ਖੋਜ/ਪ੍ਰਕਾਸ਼ਨ | ਉੱਪਰੀ | ਠੀਕ | ਸਥਾਨਕ `server.json` ਨਿਰਧਾਰਤ schema ਦੇ ਮੁਤਾਬਕ ਜਾਂਚਿਆ; package ਪਛਾਣ ਅਤੇ namespace ਦਾ ਮਿਲਾਨ ਕੀਤਾ; ਕੋਈ ਜਨਤਕ ਸਬਮਿਸ਼ਨ ਨਹੀਂ | ਕੋਈ ਨਹੀਂ |
| Inspector, contracts ਅਤੇ regression | ਉੱਪਰੀ | ਠੀਕ | [`conformance.yml`](../../../.github/workflows/conformance.yml) ਹੁਣ ਇਸ ਵਿੱਚ SDK client ਦੇ 32 ਲਾਜ਼ਮੀ ਦ੍ਰਿਸ਼ ਅਤੇ fixture-server ਦੇ 37 ਲਾਜ਼ਮੀ ਦ੍ਰਿਸ਼, ਸੰਭਾਲੇ wire records, ਅਤੇ ਦੋਵਾਂ ਭੂਮਿਕਾਵਾਂ ਲਈ ਸਟੀਕ-ਅਸਫਲਤਾ ਵਾਲੇ ਨਕਾਰਾਤਮਕ ਨਿਯੰਤਰਣ ਸ਼ਾਮਲ ਹਨ; [ਅਗਲੇ ਨਤੀਜੇ](#conformance-follow-up-december-5) | ਮਿਆਰੀ server 29 ਜਾਂਚਾਂ ਨੂੰ ਇਸ ਲੇਬਲ ਨਾਲ ਬਰਕਰਾਰ ਰੱਖਦਾ ਹੈ `not implemented in lesson scope`; fixture ਦਾ ਸਾਫ਼ ਨਤੀਜਾ ਇਸ ਨੂੰ ਪ੍ਰਮਾਣਿਤ ਨਹੀਂ ਕਰਦਾ। ਇੱਕ upstream client mock ਨੂੰ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਪੁਰਾਣਾ ਦੱਸਿਆ ਗਿਆ ਹੈ; ਇਸ driver ਵੱਲੋਂ ਸੱਤ ਜਾਣਕਾਰੀਮੂਲਕ ਦ੍ਰਿਸ਼ਾਂ ਦਾ ਸਮਰਥਨ ਨਹੀਂ ਹੈ। Inspector 2.17.0 ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਹੋਈ |
| ਵੱਡੇ ਪੱਧਰ ਉੱਤੇ ਚਲਾਉਣਾ, serverless ਅਤੇ ਲਾਗਤ/ਵਿਲੰਬ | ਉੱਪਰੀ | ਠੀਕ | [ਦੋ replicas ਵਾਲੀ ਲੈਬ](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): ਵੱਖਰੀਆਂ ਪ੍ਰਕਿਰਿਆਵਾਂ, ਸਾਂਝਾ store, ਮੁੜ ਵਰਤਿਆ replica, ਵਿਲੰਬ ਅਤੇ ਆਪਸ ਵਿੱਚ ਜੁੜੇ ਟ੍ਰੇਸ (7 ਟੈਸਟ) | ACA ਤੈਨਾਤੀ ਇੱਕ ਵਿਕਲਪੀ ਵਿਸ਼ਾ ਹੈ, ਚਲਾਈ ਨਹੀਂ ਗਈ (ਪੁਸ਼ਟੀ ਨਹੀਂ ਹੋਈ; ਭੁਗਤਾਨਯੋਗ) |
| Tool ਡਿਜ਼ਾਈਨ ਅਤੇ ਸੰਰਚਿਤ ਨਤੀਜੇ | ਉੱਪਰੀ | ਠੀਕ | [Tool ਡਿਜ਼ਾਈਨ](../08-BestPractices/tool-design/README.md) (37 ਟੈਸਟ): array ਅਤੇ scalar ਆਉਟਪੁੱਟ, schema ਅਸਫਲਤਾ, ਸੀਮਿਤ ਸੰਯੋਜਨ, ਸਿਰਫ਼ ਸਥਾਨਕ `$ref` | ਮਾਡਲ ਦੀ tool ਚੋਣ ਇੱਕ ਨਿਰਧਾਰਤ stub ਵਰਤਦੀ ਹੈ, ਚੱਲਦਾ ਮਾਡਲ ਨਹੀਂ |
| ਖਾਲੀ pagination cursor | ਠੀਕ | ਠੀਕ | ਵਿੱਚ ਖਾਲੀ ਅਤੇ ਛੱਡੇ ਗਏ cursors ਦੀ ਵੱਖ-ਵੱਖ ਜਾਂਚ ਕੀਤੀ ਗਈ [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | ਕੋਈ ਨਹੀਂ |
| ਭਾਸ਼ਾਵਾਂ ਵਿਚਕਾਰ ਮਾਈਗ੍ਰੇਸ਼ਨ | ਅਸੰਗਤ | ਠੀਕ | ਇੱਕ [ਸਾਂਝਾ wire transcript](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [ਕਾਰਡ](../../../03-GettingStarted/20-migrate-legacy-peer/cards) ਹਰ ਭਾਸ਼ਾ ਲਈ; [ਸਮਰੱਥਾ ਮੈਟ੍ਰਿਕਸ](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) ਨਾਲ [ਮਿਤੀ-ਲੱਗੀਆਂ Learn ਕੈਪਚਰਾਂ](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) ਅਤੇ ਇੱਕ ਅਜਿਹੀ ਆਧੁਨਿਕ ਜਾਂਚ ਜਿਸ ਦੇ ਅਸਮਰਥਿਤ ਹੋਣ ਦੀ ਉਮੀਦ ਹੈ | Go ਅਤੇ Ruby ਸਿਰਫ਼ ਹਵਾਲਾ ਨੋਟ ਹਨ; Foundry hosted revisions ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਹੋਈ |
| ਯੋਗਦਾਨਕਰਤਾ ਮਾਰਗਦਰਸ਼ਨ ਅਤੇ ਸਬੂਤਾਂ ਦੀ ਤਾਜ਼ਗੀ | ਪੁਰਾਣਾ | ਠੀਕ | [AGENTS.md](../AGENTS.md) 00–12, C ਦੇ# 2.4.1 ਕਤਾਰ ਅਤੇ ਸਪਸ਼ਟ supersession ਨਿਯਮ ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ | ਕੋਈ ਨਹੀਂ |

## ਨਿਯਮਕ ਜਾਂਚ-ਸੂਚੀ ਦੀ ਕਵਰੇਜ

| ਜਾਂਚ-ਸੂਚੀ ਆਈਟਮ | ਪਾਠ | ਟੈਸਟ | ਨਤੀਜਾ |
| --- | --- | --- | --- |
| M1 ਕੋਈ sessions ਨਹੀਂ; handles ਅਧਿਕਾਰ ਨਹੀਂ ਹੁੰਦੇ | [3.17](../03-GettingStarted/17-stateless-core/README.md), [ਸੁਰੱਖਿਆ](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (ਕਾਲਰ B ਨੂੰ ਕਾਲਰ A ਦਾ handle ਵਰਤਣ ਤੋਂ ਰੋਕਿਆ ਗਿਆ); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | ਜਾਂਚਿਆ ਗਿਆ |
| M2 ਕੋਈ initialize ਨਹੀਂ; ਹਰ ਬੇਨਤੀ ਲਈ `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [ਪਹਿਲਾ server](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | ਜਾਂਚਿਆ ਗਿਆ |
| M3 `server/discover`; stdio ਜਾਂਚ ਦੇ ਨਿਯਮ | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) ਅਤੇ ports | ਜਾਂਚਿਆ ਗਿਆ |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | ਜਾਂਚਿਆ ਗਿਆ (Python) |
| M5 ਕੋਈ `ping`/`logging/setLevel`; ਹਰ ਬੇਨਤੀ ਲਈ `logLevel` | [2026-07-28 ਦੀ ਗਾਈਡ](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | ਜਾਂਚਿਆ ਗਿਆ |
| M6 Tasks ਚੋਣਵਾਂ ਸਰਗਰਮ; ਪ੍ਰਾਪਤ ਕਰੋ/ਅੱਪਡੇਟ/ਰੱਦ ਕਰੋ | [Tasks ਲੈਬ](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | ਜਾਂਚਿਆ ਗਿਆ |
| M7 MRTR `input_required`, ਨਵੀਂ ID, ਅਪਾਰਦਰਸ਼ੀ ਬੱਝੀ ਹੋਈ state | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | ਜਾਂਚਿਆ ਗਿਆ |
| M8 `resultType`; ਅਣਜਾਣ ਨੂੰ ਰੱਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ; ਗੈਰਹਾਜ਼ਰ ਸਿਰਫ਼ ਪੁਰਾਣੇ peers ਲਈ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | ਜਾਂਚਿਆ ਗਿਆ |
| M9 SSE ਮੁੜ ਸ਼ੁਰੂ ਨਹੀਂ ਹੁੰਦਾ; ਨਵੀਂ ID; ਐਪ-ਪੱਧਰ ਦੀ replay ਸੁਰੱਖਿਆ | [ਗੇਟਵੇ ਲੈਬ](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecars](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | ਜਾਂਚਿਆ ਗਿਆ |
| m1 Extension ਗੱਲਬਾਤ | [Tasks ਲੈਬ](../05-AdvancedTopics/mcp-tasks/README.md), [Beta ਵਿਕਲਪੀ ਵਿਸ਼ਾ](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | ਜਾਂਚਿਆ ਗਿਆ |
| m2 ਵਿੱਚ W3C trace keys `_meta` | [ਗੇਟਵੇ ਲੈਬ](../05-AdvancedTopics/mcp-gateway-policy/README.md), [ਦੋ replicas](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | ਜਾਂਚਿਆ ਗਿਆ |
| m3 ਨਿਰਧਾਰਤ `tools/list` ਕ੍ਰਮ | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | ਜਾਂਚਿਆ ਗਿਆ |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; ਪ੍ਰਮਾਣ-ਪੱਤਰ ਨਹੀਂ | [ਗੇਟਵੇ ਲੈਬ](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | ਜਾਂਚਿਆ ਗਿਆ |
| m5 `ttlMs`/`cacheScope`; ਨਿੱਜੀ caches; TTL ਦਾ ਮਤਲਬ polling ਨਹੀਂ | [Caching ਲੈਬ](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | ਜਾਂਚਿਆ ਗਿਆ |
| m6 ਗੈਰਹਾਜ਼ਰ resource `-32602`; ਪੁਰਾਣਾ ਸਵੀਕਾਰੋ `-32002` | [2026-07-28 ਦੀ ਗਾਈਡ](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` ਜਾਂਚਿਆ ਗਿਆ; ਸਵੀਕਾਰ ਕਰਨਾ `-32002` ਸਿਖਾਇਆ ਜਾਂਦਾ ਹੈ (ਕੋਈ ਪੁਰਾਣਾ resource server fixture ਨਹੀਂ) |
| m7 RFC 9207 `iss` | [ਸੁਰੱਖਿਆ](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; enterprise ਟੈਸਟ | ਜਾਂਚਿਆ ਗਿਆ |
| m8 DCR `application_type` | [ਸੁਰੱਖਿਆ](../02-Security/README.md), [enterprise transcript 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR ਟੈਸਟ; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | ਜਾਂਚਿਆ ਗਿਆ |
| m9 Issuer ਮੁਤਾਬਕ ਕੁੰਜੀਬੱਧ ਪ੍ਰਮਾਣ-ਪੱਤਰ | [ਸੁਰੱਖਿਆ](../02-Security/README.md) | `flow.test.ts`; enterprise Python ਅਤੇ TypeScript ਟੈਸਟ | ਜਾਂਚਿਆ ਗਿਆ |
| m10 JSON Schema 2020-12; ਕੋਈ ਵੀ JSON ਮੁੱਲ; ਨੈੱਟਵਰਕ ਨਹੀਂ `$ref`; ਸੀਮਿਤ ਸੰਯੋਜਨ | [ਟੂਲ ਡਿਜ਼ਾਈਨ](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); 3.20 ਆਉਟਪੁੱਟ-ਸਕੀਮਾ ਜਾਂਚਾਂ | ਜਾਂਚਿਆ |
| m11 ਨਹੀਂ `elicitation/complete`; ਸੰਵੇਦਨਸ਼ੀਲ ਇਨਪੁੱਟ ਲਈ URL ਮੋਡ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | ਜਾਂਚਿਆ |
| m12 ਗਲਤੀ ਵੰਡ | [2026-07-28 ਦੀ ਗਾਈਡ](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` ਗੇਟਵੇ, `-32021` Tasks, `-32022` 3.17 | ਜਾਂਚਿਆ; “ਕਦੇ ਵੀ ਜਾਰੀ ਨਾ ਕਰੋ `-32002` ਜਾਂ `-32042`” ਸਿਖਾਇਆ ਜਾਂਦਾ ਹੈ |
| D1 ਰੂਟਸ, ਸੈਂਪਲਿੰਗ, ਪ੍ਰੋਟੋਕੋਲ ਲੌਗਿੰਗ | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | ਬਦਲਾਂ ਦੀ ਜਾਂਚ ਕੀਤੀ ਗਈ: ਇਸ ਵਿੱਚ ਸਪਸ਼ਟ ਹੈਂਡਲ ਇਨਕਾਰ `test_advanced.py`; ਹਰ ਬੇਨਤੀ ਲਈ `logLevel` ਵਿੱਚ [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | ਬਦਲਾਂ ਦੀ ਜਾਂਚ ਕੀਤੀ ਗਈ; 2027-07-28 ਦੀ ਯੋਗਤਾ ਮਿਤੀ ਸਿਖਾਈ ਜਾਂਦੀ ਹੈ, ਹਟਾਉਣ ਦਾ ਵਾਅਦਾ ਨਹੀਂ |
| D2 ਪੁਰਾਣਾ HTTP+SSE | [2026-07-28 ਦੀ ਗਾਈਡ](../01-CoreConcepts/mcp-2026-07-28.md) | ਪੁਰਾਣਾ ਸਾਦਾ `404` ਵਿੱਚ `05-AdvancedTopics/tests/conftest.py` | ਜਾਂਚਿਆ |
| D3 ਸੈਂਪਲਿੰਗ `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | ਕੋਈ ਨਹੀਂ | ਸਿਖਾਇਆ ਜਾਂਦਾ ਹੈ: ਮੌਜੂਦਾ ਕੋਈ ਸੈਂਪਲ Sampling ਨਹੀਂ ਭੇਜਦਾ |
| D4 ਸਿਰਫ਼ DCR ਅਨੁਕੂਲਤਾ | [ਸੁਰੱਖਿਆ](../02-Security/README.md) | DCR ਫਾਲਬੈਕ ਜਾਂਚ ਬਰਕਰਾਰ | ਜਾਂਚਿਆ |
| PR 2710 ਅੰਕੀ ਹੱਦਾਂ | [2026-07-28 ਦੀ ਗਾਈਡ](../01-CoreConcepts/mcp-2026-07-28.md) | ਕੋਈ ਨਹੀਂ | ਸਿਖਾਇਆ ਜਾਂਦਾ ਹੈ: ਸਕੀਮਾ ਜਨਰੇਟਰ ਦਾ ਸੁਧਾਰ, ਜਿਸਦਾ ਰਨਟਾਈਮ ਉੱਤੇ ਕੋਈ ਅਸਰ ਨਹੀਂ |
| SEP-2596 ਜੀਵਨ-ਚੱਕਰ, SEP-1850 ਪ੍ਰਕਿਰਿਆ | [2026-07-28 ਦੀ ਗਾਈਡ](../01-CoreConcepts/mcp-2026-07-28.md) | ਕੋਈ ਨਹੀਂ | RPCs ਵਜੋਂ ਨਹੀਂ, ਸਗੋਂ ਪ੍ਰਕਿਰਿਆ ਵਜੋਂ ਸਿਖਾਇਆ ਜਾਂਦਾ ਹੈ |
| SEP-2207 ਰਿਫ੍ਰੈਸ਼ ਟੋਕਨ | [ਐਂਟਰਪ੍ਰਾਈਜ਼ ਵਿਕਲਪੀ ਪਾਠ](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | ਰੱਦ ਕੀਤੀ ਰਿਫ੍ਰੈਸ਼ ਟੋਕਨ ਜਾਂਚ | ਜਾਂਚਿਆ |
| SEP-2350 ਸਕੋਪ ਇਕੱਠਾ ਕਰਨਾ | [ਗੇਟਵੇ ਲੈਬ](../05-AdvancedTopics/mcp-gateway-policy/README.md) | ਸਟੈਪ-ਅੱਪ ਜਾਂਚਾਂ | ਜਾਂਚਿਆ |
| SEP-2351 AS ਮੈਟਾਡਾਟਾ ਕ੍ਰਮ | [ਐਂਟਰਪ੍ਰਾਈਜ਼ ਵਿਕਲਪੀ ਪਾਠ](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | ਪਾਥ ਵਾਲੇ issuer ਦੀ ਜਾਂਚ | ਜਾਂਚਿਆ |
| PR 2463 ਸੂਚੀ = ਅਧਿਕਾਰਤ ਸੈੱਟ, ਖਾਲੀ ਹੋ ਸਕਦੀ ਹੈ | [2026-07-28 ਦੀ ਗਾਈਡ](../01-CoreConcepts/mcp-2026-07-28.md), [ਕੈਸ਼ਿੰਗ ਲੈਬ](../04-PracticalImplementation/caching/README.md) | ਵਿੱਚ ਕਾਲਰ ਬਦਲਾਅ `test_caching.py` | ਸਿਖਾਇਆ ਜਾਂਦਾ ਹੈ; ਹਰ ਕਾਲਰ ਦੀਆਂ ਸੂਚੀਆਂ ਦੀ ਜਾਂਚ ਹੁੰਦੀ ਹੈ, ਪਰ ਖਾਲੀ ਅਧਿਕਾਰਤ ਸੂਚੀ ਦੀ ਨਹੀਂ |
| ਪੇਜੀਨੇਸ਼ਨ: ਖਾਲੀ ਕਰਸਰ, ਇੱਕ ਸਕੋਪ, ਜਿਟਰ/ਬੈਕਆਫ਼ | [ਪੇਜੀਨੇਸ਼ਨ](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | ਜਾਂਚਿਆ |
| ਰੱਦ ਕਰਨਾ ਅਤੇ HTTP ਫ੍ਰੇਮਿੰਗ | [ਪ੍ਰੋਟੋਕੋਲ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` ਖਾਲੀ) | ਜਾਂਚਿਆ |
| SSE ਕੀਪ-ਅਲਾਈਵ, `X-Accel-Buffering: no` | [ਪ੍ਰੋਟੋਕੋਲ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | ਜਾਂਚਿਆ |
| stdio ਜੀਵਨ-ਚੱਕਰ, ਬੰਦ ਕਰਨਾ, ਬੇਨਤੀ-ID ਦੀ ਵਿਲੱਖਣਤਾ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [ਰੀਅਲਟਾਈਮ](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin ਬੰਦ ਹੋਣ ਦੀਆਂ ਜਾਂਚਾਂ; ਬੇਨਤੀ-ID ਜਾਂਚ [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | ਜਾਂਚਿਆ |
| ਫਾਰਮਾਂ ਵਿੱਚ ਕੋਈ ਗੁਪਤ ਜਾਣਕਾਰੀ ਨਹੀਂ; Roots ਲਾਗੂ ਨਹੀਂ ਕਰਦੇ; completions ਦੀ ਹੱਦ 100 ਹੈ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | ਫ੍ਰੇਮ ਵਿੱਚ ਗੁਪਤ ਜਾਣਕਾਰੀ ਵਾਲੀਆਂ ਜਾਂਚਾਂ `test_url_mode.py` | ਫਾਰਮਾਂ ਦੀ ਜਾਂਚ ਹੋਈ; 100 ਦੀ ਹੱਦ ਸਿਖਾਈ ਜਾਂਦੀ ਹੈ (ਕੋਈ ਕੋਰਸ ਸੈਂਪਲ completion ਲਾਗੂ ਨਹੀਂ ਕਰਦਾ) |
| SEP-2484 ਇੱਕ SEP ਗੇਟ ਹੈ | [Conformance README](../.github/conformance/README.md) | ਕੋਈ ਨਹੀਂ | ਸਿਖਾਇਆ ਜਾਂਦਾ ਹੈ |
| ਐਕਸਟੈਂਸ਼ਨ: Apps (ਸਥਿਰ) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | ਮੌਜੂਦਾ Apps ਹੋਸਟ ਪ੍ਰੋਜੈਕਟ | UI ਤੋਂ ਬਿਨਾਂ ਹੋਸਟ ਨਾਲ ਤੁਲਨਾ ਕਰਕੇ ਸਿਖਾਇਆ ਜਾਂਦਾ ਹੈ |
| ਐਕਸਟੈਂਸ਼ਨ: EMA, Client Credentials (ਸਥਿਰ) | [ਐਂਟਰਪ੍ਰਾਈਜ਼ ਵਿਕਲਪੀ ਪਾਠ](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | ਜਾਂਚਿਆ (ਸਥਾਨਕ issuers) |
| ਐਕਸਟੈਂਸ਼ਨ: Tasks (ਬੀਟਾ) | [Tasks ਲੈਬ](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` ਟਾਸਕ ID ਹੈ; ਰੱਦ ਕਰਨਾ ਪੂਰਾ ਹੋਣਾ ਨਹੀਂ ਹੈ | ਜਾਂਚਿਆ |
| ਐਕਸਟੈਂਸ਼ਨ: Skills, Server Cards, Events (ਬੀਟਾ) | [ਤੁਲਨਾ ਪੰਨਾ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | ਜਾਂਚਿਆ (ਵਿਕਲਪੀ ਪਾਠ) |
| ਐਕਸਟੈਂਸ਼ਨ: Experimental | [ਤੁਲਨਾ ਪੰਨਾ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | ਕੋਈ ਨਹੀਂ | ਸਿਖਾਇਆ ਜਾਂਦਾ ਹੈ: ਰਿਵਿਜ਼ਨ ਪਿੰਨ ਕਰੋ, ਸਿਰਫ਼ ਵਿਕਲਪੀ ਪਾਠ |

## ਤਬਦੀਲੀਆਂ ਦਾ ਸਾਰ

| ਸੰਖੇਪ ਭਾਗ | ਆਈਟਮ | ਕੀ ਬਦਲਿਆ | ਫ਼ਾਈਲਾਂ | ਜਾਂਚਾਂ | ਨਤੀਜਾ |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | ਖਾਲੀ ਥਾਂ 1: ਨਿੱਜੀ ਕੈਸ਼ਿੰਗ | ਦੋ-ਪ੍ਰਿੰਸੀਪਲ ਕੈਸ਼ ਕਲਾਇੰਟ; ਇੱਕ `listChanged` ਅਵੈਧਤਾ; MRTR ਕਦੇ ਕੈਸ਼ ਨਹੀਂ ਹੁੰਦਾ | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | ਪਾਸ |
| §1, §6.2 | ਖਾਲੀ ਥਾਂ 2: ਸੁਣਨਾ ਅਤੇ ਮੁੜ-ਪ੍ਰਾਪਤ ਕਰਨਾ | ਦੋ ਕੈਪਚਰ ਕੀਤੀਆਂ ਸਟ੍ਰੀਮਾਂ, ਮੁੜ ਸੁਣਨਾ ਅਤੇ ਓਪਰੇਸ਼ਨ ਕੁੰਜੀ ਵਾਲਾ ਪਾਠ 3.19 | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | ਪਾਸ |
| §1, §6.3 | ਖਾਲੀ ਥਾਂ 3: ਟਿਕਾਊ Tasks | Python ਅਤੇ C ਵਿੱਚ Tasks ਲੈਬ# (2.4.1 Tasks ਪੈਕੇਜ) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | ਪਾਸ |
| §1, §6.5 | ਖਾਲੀ ਥਾਂ 4: ਗੇਟਵੇ | `x-mcp-header` ਮਿਰਰਿੰਗ, ਪ੍ਰਮਾਣਿਤ ਨੀਤੀ, ਸਟੈਪ-ਅੱਪ ਅਤੇ W3C ਟ੍ਰੇਸ | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | ਪਾਸ |
| §1, §6.7 | ਖਾਲੀ ਥਾਂ 5: ਮਾਈਗ੍ਰੇਸ਼ਨ ਗੇਟ | ਪੰਜ ਭਾਸ਼ਾਵਾਂ ਵਿੱਚ ਫ੍ਰੀਜ਼ ਕੀਤੇ ਪੀਅਰਾਂ ਵਾਲਾ ਪਾਠ 3.20 | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | ਪਾਸ |
| §2 | SDK ਮਾਈਗ੍ਰੇਸ਼ਨ ਕਾਰਡ | TypeScript, Python, C#, Rust ਅਤੇ Java ਕਾਰਡ; Go/Ruby ਹਵਾਲਾ ਨੋਟ; ਟੀਅਰ ਅਤੇ ਟੂਲਿੰਗ ਨੋਟ | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | ਪਾਠ 3.20 ਸੂਟ | ਪਾਸ |
| §2, §4 | C# 2.4.1 | ਰੀਗ੍ਰੈਸ਼ਨ ਰਨ ਤੋਂ ਬਾਅਦ ਪਿੰਨ 2.4.0 ਤੋਂ ਅੱਗੇ ਕੀਤੇ; Tasks ਪੈਕੇਜ ਜੋੜਿਆ | `.csproj` ਮੋਡੀਊਲ 03–05 ਦੀਆਂ ਫ਼ਾਈਲਾਂ | NuGet ਸੂਟ | ਪਾਸ |
| §3 | ਖਾਲੀ ਥਾਂ ਮੈਟ੍ਰਿਕਸ ਦੀਆਂ ਕਤਾਰਾਂ | ਬਾਕੀ ਨੋਟਾਂ ਸਮੇਤ ਹੁਣ ਸਾਰੀਆਂ 36 ਕਤਾਰਾਂ ਠੀਕ ਹਨ | ਵੇਖੋ [ਖਾਲੀ ਥਾਂ ਮੈਟ੍ਰਿਕਸ](#updated-gap-matrix) | ਸੂਚੀ ਅਨੁਸਾਰ | ਪਾਸ |
| §4 | 3.18 ਤਿਆਰੀ ਜਾਂਚ | ਜਾਂਚ ਅਸਲ ਜਵਾਬ ਦੀ ਉਡੀਕ ਕਰਦੀ ਹੈ; ਕੋਈ ਦਾਅਵਾ ਕਮਜ਼ੋਰ ਨਹੀਂ ਕੀਤਾ ਗਿਆ | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 ਰਨ | ਪਾਸ |
| §4 | Java ਅਤੇ Rust ਸਮਾਨਤਾ | ਸਿਰਫ਼-ਕੋਰ Java 3.17/3.18 ਫਿਕਸਚਰ ਅਤੇ Java 3.20 ਦਾ ਪੁਰਾਣੇ-ਪੀਅਰ ਲਈ ਪੋਰਟ; Discover ਚੋਣ ਸਮੇਤ Rust 3.17 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven ਅਤੇ Cargo ਸੂਟ | ਪਾਸ |
| §4 | ਹੋਸਟ ਕੀਤੀਆਂ ਸੇਵਾਵਾਂ ਬਾਰੇ ਸਾਵਧਾਨੀਆਂ | Foundry ਪੰਨੇ ਦੱਸਦੇ ਹਨ ਕਿ ਹੋਸਟ ਕੀਤੇ ਐਂਡਪੌਇੰਟ ਦੇ ਰਿਵਿਜ਼ਨ ਦੀ ਤਸਦੀਕ ਨਹੀਂ ਹੋਈ | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | ਕੋਈ ਨਹੀਂ (ਗਦ) | ਮੁਕੰਮਲ |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | ਪੁਰਾਣੇ ਨੇਵੀਗੇਸ਼ਨ ਲੇਬਲ ਹਟਾਏ, URL ਰੱਖੇ; ਜੀਵਨ-ਚੱਕਰ ਵਾਲੇ ਵਾਕ ਮੁੜ ਲਿਖੇ | ਪਾਠ READMEs | ਕੋਈ ਨਹੀਂ (ਗਦ) | ਮੁਕੰਮਲ |
| §5 | ਰੀਅਲਟਾਈਮ ਅਤੇ ਸਾਈਡਕਾਰ | “ਬਾਅਦ ਵਿੱਚ ਮੁੜ ਪੁੱਛੋ”, “ਬਦਲਣ 'ਤੇ ਮੈਨੂੰ ਦੱਸੋ”, “ਦੱਸੋ ਕਿ ਕੰਮ ਕਿਵੇਂ ਚੱਲ ਰਿਹਾ ਹੈ”—ਨਾਲ-ਨਾਲ, ਹਰ ਇੱਕ ਲਈ ਇੱਕ ਅਸਫਲਤਾ ਟ੍ਰੇਸ | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | ਪਾਸ |
| §6.4 | URL-ਮੋਡ ਸਹਿਮਤੀ | ਫਾਰਮ ਬਨਾਮ URL ਮੋਡ, ਸਹੀ ਮੰਜ਼ਿਲ, ਸਹਿਮਤੀ, ਪਹਿਲਾਂ ਤੋਂ ਪ੍ਰਾਪਤੀ ਨਹੀਂ, ਨਤੀਜੇ ਲਈ ਮੁੜ ਕੋਸ਼ਿਸ਼ | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | ਪਾਸ |
| §6.6 | Discover ਭਰੋਸਾ ਨਹੀਂ ਹੈ | Registry, Server Cards, `server/discover` ਅਤੇ `tools/list` ਦੀ ਤੁਲਨਾ; ਸਥਾਨਕ `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | ਪਾਸ |
| §6.8 | ਐਂਟਰਪ੍ਰਾਈਜ਼ ਵਿਕਲਪੀ ਪਾਠ | ਵਰਤੋਂਕਾਰ ਵੱਲੋਂ ਅਧਿਕਾਰ ਸੌਂਪਣਾ, M2M, EMA ID-JAG, ਤਿੰਨ ਦਰਸ਼ਕ-ਵਰਗ, ਫਾਲਬੈਕ | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | ਪਾਸ |
| §6.9 | ਦੋ ਰੈਪਲਿਕਾ | ਵੱਖਰੀਆਂ ਪ੍ਰਕਿਰਿਆਵਾਂ, ਸਾਂਝਾ ਸਟੋਰ, ਮੁੜ ਵਰਤੀ ਰੈਪਲਿਕਾ, ਲੇਟੈਂਸੀ ਅਤੇ ਟ੍ਰੇਸ | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | ਪਾਸ; ACA ਦੀ ਤਸਦੀਕ ਨਹੀਂ ਹੋਈ |
| §3 | ਟੂਲ ਡਿਜ਼ਾਈਨ | ਸੰਰਚਿਤ ਨਤੀਜੇ ਅਤੇ ਸਕੀਮਾ ਸੁਰੱਖਿਆ | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | ਪਾਸ |
| §3 | ਬੀਟਾ ਐਕਸਟੈਂਸ਼ਨ | ਪੜਾਅ-ਲੇਬਲ ਵਾਲੀ ਤੁਲਨਾ ਅਤੇ ਇੱਕ Events ਵਿਕਲਪੀ ਪਾਠ | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | ਪਾਸ |
| §3, §7 | Conformance ਗੇਟ | ਪਿੰਨ ਕੀਤੇ ਕਲਾਇੰਟ ਅਤੇ ਸਰਵਰ ਸੂਟ; ਨਕਾਰਾਤਮਕ ਕੰਟਰੋਲ; ਸਟ੍ਰੀਮਿੰਗ/ਪਛਾਣ/ਕੈਨੋਨੀਕਲ ਸਰਵਰ ਵਿੱਚ ਮੂਲ-ਸਥਾਨ ਦੀ ਮੁਰੰਮਤ | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [ਗੇਟਵੇ](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 ਕਲਾਇੰਟ ਦ੍ਰਿਸ਼, 37 ਫਿਕਸਚਰ-ਸਰਵਰ ਦ੍ਰਿਸ਼, ਦੋਵੇਂ ਨਕਾਰਾਤਮਕ ਕੰਟਰੋਲ ਅਤੇ ਗੇਟਵੇ ਰੀਗ੍ਰੈਸ਼ਨ ਜਾਂਚਾਂ | ਫਿਕਸਚਰ ਸਫ਼ਲਤਾਪੂਰਵਕ ਪਾਸ; ਪਾਠ ਦਾ ਸੈਂਪਲ 29 ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਸੀਮਿਤ ਬੇਸਲਾਈਨ ਜਾਂਚਾਂ ਰੱਖਦਾ ਹੈ |
| §7 ਬਾਅਦ ਵਿੱਚ | ਮਿਤੀ-ਦਰਜ ਰਿਮੋਟ ਨਿਰੀਖਣ | ਜੁਲਾਈ ਦੀ ਇੱਕ ਰੱਦ ਕੀਤੀ discovery ਜਾਂਚ ਅਤੇ ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਚੁਣੇ ਪੁਰਾਣੇ ਕਨੈਕਸ਼ਨ ਨੂੰ ਕੈਪਚਰ ਕੀਤਾ, ਜਿਸ ਨੇ 2025-06-18 ਉੱਤੇ ਗੱਲਬਾਤ ਕੀਤੀ; ਕੋਈ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਜਾਂ ਟੂਲ ਕਾਲ ਨਹੀਂ | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | ਪੰਜ `RemoteObservationTests` 25-ਜਾਂਚਾਂ ਵਾਲੇ ਮਾਈਗ੍ਰੇਸ਼ਨ ਸੂਟ ਵਿੱਚ; ਸਿਰਫ਼ ਸਥਾਨਕ ਪੀਅਰ ਅਤੇ ਸੰਭਾਲੇ ਫ੍ਰੇਮ | ਪਾਸ; ਜੁਲਾਈ ਵਿੱਚ ਰਿਮੋਟ ਸਮਰਥਨ ਦਾ ਕੋਈ ਦਾਅਵਾ ਨਹੀਂ |
| §8 | ਕਵਰੇਜ | ਹਰ ਚੈੱਕਲਿਸਟ ਆਈਟਮ ਦਾ ਨਕਸ਼ਾ ਬਣਾਇਆ | ਵੇਖੋ [ਕਵਰੇਜ](#coverage-of-the-normative-checklist) | ਸੂਚੀ ਅਨੁਸਾਰ | ਮੁਕੰਮਲ |
| §0.7 | ਯੋਗਦਾਨਕਰਤਾ ਮਾਰਗਦਰਸ਼ਨ | 00–12 ਦਾ ਦਾਇਰਾ, ਮਿਤੀ ਵਾਲੀ SDK ਸਾਰਣੀ, ਅਧਿਕ੍ਰਮਣ ਨਿਯਮ | [AGENTS.md](../AGENTS.md), [ਤਬਦੀਲੀ-ਲੌਗ](../changelog.md) | ਕੋਈ ਨਹੀਂ (ਗਦ) | ਮੁਕੰਮਲ |
| §10 | ਸੰਗ੍ਰਹਿ ਸੁਧਾਰ | ਸਾਦਾ `pytest` ਮੋਡੀਊਲ 05 ਵਿੱਚ ਸਿਰਫ਼ ਮੋਡੀਊਲ ਸੂਟ ਚਲਾਉਂਦਾ ਹੈ | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 ਪਾਸ | ਪਾਸ |

## ਮੁਕੰਮਲਤਾ ਦੀਆਂ ਰੋਡਮੈਪ ਪਰਿਭਾਸ਼ਾਵਾਂ

| ਪੜਾਅ | ਮੁਕੰਮਲਤਾ ਦੀ ਪਰਿਭਾਸ਼ਾ | ਸਥਿਤੀ |
| --- | --- | --- |
| ਹੁਣ | ਸਿੱਖਣ ਵਾਲੇ ਦੇ ਰਾਹ ਵਿੱਚ ਕੋਈ ਸਰਵਵਿਆਪੀ ਹੈਂਡਸ਼ੇਕ ਜਾਂ ਪਹਿਲੀ-ਕਾਲ ਦਾ ਦਾਅਵਾ ਨਹੀਂ | ਪੂਰਾ: Inspector ਅਤੇ ਕਲਾਇੰਟ ਪਾਠ ਮੁੜ ਲਿਖੇ; ਸਾਂਝੀ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਭੇਜਦੀ ਹੈ `tools/list` ਪਹਿਲਾ |
| ਹੁਣ | ਜੇ ਕੁੰਜੀਆਂ ਵੱਖਰੇ ਪ੍ਰਿੰਸੀਪਲਾਂ ਵਿਚਕਾਰ ਸਾਂਝੀਆਂ ਹੋਣ ਤਾਂ ਕੈਸ਼ ਜਾਂਚ ਅਸਫਲ ਹੁੰਦੀ ਹੈ | ਪੂਰਾ: `test_caching.py` ਵੰਡ ਅਤੇ ਕਾਲਰ-ਬਦਲਾਅ ਜਾਂਚਾਂ |
| ਹੁਣ | CI ਸਹੀ ਅੱਪਸਟ੍ਰੀਮ ਵਰਜਨ, ਰਿਵਿਜ਼ਨ ਅਤੇ ਦ੍ਰਿਸ਼ ਦਾ ਨਾਮ ਦਿੰਦਾ ਹੈ; ਨਕਾਰਾਤਮਕ ਫਿਕਸਚਰ ਜੌਬ ਨੂੰ ਅਸਫਲ ਕਰਦਾ ਹੈ | ਪੂਰਾ: `conformance.yml` ਵਰਜਨ, ਰਿਵਿਜ਼ਨ ਅਤੇ ਲੋੜਾਂ ਦਾ ਸੈੱਟ ਪਿੰਨ ਕਰਦਾ ਹੈ; `broken_server.py` ਅਸਫਲ ਹੁੰਦਾ ਹੈ `sep-2575`. [GitHub Actions ਸਬੂਤ](#observed-github-actions) ਦਿੱਤੇ ਰਿਵਿਜ਼ਨ ਉੱਤੇ |
| ਹੁਣ | .NET ਪੈਚ ਦਾ ਮੁਲਾਂਕਣ ਕੀਤਾ | ਪੂਰਾ: 2.4.1 ਦੀ ਸਮੀਖਿਆ ਕੀਤੀ ਅਤੇ pins ਅੱਪਡੇਟ ਕੀਤੇ |
| ਅਗਲਾ | ਦੋ ਵੱਖਰੇ ਸਟ੍ਰੀਮ ਦਰਜ ਕੀਤੇ | ਪੂਰਾ: 3.19 ਵਾਇਰ ਰਿਕਾਰਡਰ |
| ਅਗਲਾ | ਇੱਕ ਟਾਸਕ ਕਲਾਇੰਟ ਮੁੜ-ਚਾਲੂ ਹੋਣ ਤੋਂ ਬਾਅਦ ਵੀ ਕਾਇਮ ਰਹਿੰਦਾ ਹੈ; opt-in ਤੋਂ ਬਿਨਾਂ Tasks ਵਰਤੇ ਨਹੀਂ ਜਾਂਦੇ | ਪੂਰਾ: `test_tasks.py` |
| ਅਗਲਾ | ਹੈਡਰ/ਬਾਡੀ ਦੀ ਇਕਸਾਰਤਾ ਅਤੇ ਪਛਾਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ | ਪੂਰਾ: ਗੇਟਵੇ ਟੈਸਟ |
| ਅਗਲਾ | ਕਿਸੇ ਟੈਸਟ ਨੂੰ production credentials ਦੀ ਲੋੜ ਨਹੀਂ | ਪੂਰਾ: ਸਿਰਫ਼ ਸਥਾਨਕ issuers, loopback peers ਅਤੇ ਜਮ੍ਹਾਂ ਕੀਤਾ ਡਾਟਾ |
| ਬਾਅਦ ਵਿੱਚ | ਹਰ ਸੈੱਲ ਲਈ ਸਬੂਤਾਂ ਵਾਲੀ ਜਾਂ UNVERIFIED ਕਾਰਨ ਵਾਲੀ ਸਮਰੱਥਾ ਮੈਟ੍ਰਿਕਸ | ਪੂਰਾ: [ਸਮਰੱਥਾ ਮੈਟ੍ਰਿਕਸ](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| ਬਾਅਦ ਵਿੱਚ | ਤਾਰੀਖ਼ ਵਾਲੇ ਰਿਮੋਟ ਨਿਰੀਖਣ | ਜਨਤਕ Learn endpoint ਲਈ ਪੂਰਾ: [UTC-ਤਾਰੀਖ਼ ਵਾਲੇ ਫ੍ਰੇਮ ਅਤੇ ਦੁਹਰਾਉਣ ਦੀ ਵਿਧੀ](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) ਜੁਲਾਈ ਦੀ ਉਮੀਦ ਕੀਤੀ unsupported ਜਾਂਚ ਨੂੰ 2025-06-18 ਦੇ ਕੈਟਾਲਾਗ ਤੋਂ ਵੱਖ ਕਰਦੇ ਹਨ। Foundry ਅਤੇ interactive hosts ਹਾਲੇ UNVERIFIED ਹਨ |
| ਬਾਅਦ ਵਿੱਚ | ਪ੍ਰਕਾਸ਼ਨ ਤੋਂ ਬਾਅਦ Beta extensions ਅਤੇ ਮਾਰਚ 2027 ਦੇ ਟੀਚੇ ਦੀ ਮੁੜ ਜਾਂਚ ਕਰੋ | ਜਿਵੇਂ brief ਵਿੱਚ ਲਾਜ਼ਮੀ ਹੈ, tagged stable revision ਮੌਜੂਦ ਹੋਣ ਤੱਕ ਮੁਲਤਵੀ |

### ਲਾਗੂਕਰਨ ਦੀ ਸਵੀਕ੍ਰਿਤੀ ਦਾ ਮਿਲਾਨ

Now-ਪੜਾਅ ਦਾ ਸਰਵਰ smoke gate §3 ਦੀ ਪੂਰੀ ਸਿਫ਼ਾਰਸ਼ ਨਹੀਂ ਸੀ।
ਅਗਲੇ ਪੜਾਅ ਵਿੱਚ ਦ੍ਰਿਸ਼-ਅਧਾਰਿਤ SDK ਕਲਾਇੰਟ, ਸਾਰੇ 32 ਲਾਜ਼ਮੀ ਕਲਾਇੰਟ
ਦ੍ਰਿਸ਼, ਵੱਖਰੀ ਕਲਾਇੰਟ CI job ਅਤੇ ਸੰਭਾਲੇ ਨਤੀਜੇ ਸ਼ਾਮਲ ਹਨ।
[ਅਨੁਕੂਲਤਾ ਦੀਆਂ ਸੀਮਾਵਾਂ](../.github/conformance/README.md#read-the-results-with-care)
ਹਾਲੇ ਵੀ ਪੂਰੀ-fixture ਕਵਰੇਜ ਨੂੰ canonical basket ਸਰਵਰ ਤੋਂ ਵੱਖ ਕਰਦੀਆਂ ਹਨ, ਅਤੇ
unsupported ਜਾਣਕਾਰੀ-ਸੰਬੰਧੀ ਦ੍ਰਿਸ਼ਾਂ ਨੂੰ ਲਾਜ਼ਮੀ ਅਸਫਲਤਾਵਾਂ ਤੋਂ ਵੱਖ ਰੱਖਦੀਆਂ ਹਨ।

ਪਹਿਲਾਂ ਖੁੱਲ੍ਹੀਆਂ ਲਾਗੂਕਰਨ ਐਂਟਰੀਆਂ ਦਾ ਉਨ੍ਹਾਂ ਦੇ commits
ਅਤੇ ਚਲਾਉਣ ਦੇ ਸਬੂਤਾਂ ਨਾਲ ਮਿਲਾਨ ਕੀਤਾ ਗਿਆ। ਵਰਤੋਂਕਾਰ ਦੀ ਬੇਨਤੀ ਅਨੁਸਾਰ ਅਨੁਵਾਦ ਟ੍ਰੈਕਿੰਗ
ਨੂੰ ਸ਼ਾਮਲ ਨਹੀਂ ਕੀਤਾ ਗਿਆ, ਕਿਉਂਕਿ ਅਨੁਵਾਦ ਆਪਣੇ ਆਪ ਤਿਆਰ ਹੁੰਦੇ ਹਨ।

## ਖੁੱਲ੍ਹੇ ਫ਼ੈਸਲੇ ਅਤੇ ਡਿਫ਼ਾਲਟ

ਦੇਖਭਾਲ ਕਰਨ ਵਾਲਿਆਂ ਨੂੰ ਇਹ ਡਿਫ਼ਾਲਟ ਪੁਸ਼ਟੀ ਕਰਨੇ ਚਾਹੀਦੇ ਹਨ।

1. **ਲਾਜ਼ਮੀ ਅੰਤਰ-ਕਾਰਜਸ਼ੀਲਤਾ ਗੇਟ:** Python ਅਤੇ TypeScript। ਪ੍ਰਮਾਣਿਕ
   ਅਨੁਕੂਲਤਾ ਟੀਚਾ lesson 3.17 ਦਾ Python ਸਰਵਰ ਹੈ।
2. **ਗਾਰੰਟੀਸ਼ੁਦਾ extensions:** Apps (ਸਥਿਰ) ਅਤੇ Tasks (Beta)। ਬਾਕੀ ਸਭ
   ਵਿਕਲਪਿਕ ਹੈ।
3. **ਭੁਗਤਾਨਯੋਗ ਕਲਾਉਡ ਡਿਪਲੌਇਮੈਂਟ:** ਵਿਕਲਪਿਕ ਚੋਣ ਹੈ, ਮੁਲਾਂਕਣ ਕੀਤਾ ਨਤੀਜਾ ਨਹੀਂ।
4. **ਹਰ ਸੈੱਲ ਲਈ ਕੋਈ ਵਾਅਦਾ ਨਹੀਂ:** Java ਦੀਆਂ extension ਸੀਮਾਵਾਂ, ਦੋ hosted
   ਚੇਤਾਵਨੀਆਂ ਅਤੇ ਗੁੰਮ Go ਮੋਡੀਊਲ ਦਾ ਜ਼ਿਕਰ ਸਮਰੱਥਾ ਮੈਟ੍ਰਿਕਸ ਵਿੱਚ ਹੈ।
5. **ਅਨੁਕੂਲਤਾ pin:** brief ਵਿੱਚ v0.1.16 ਦਾ ਨਾਮ ਸੀ, ਜੋ ਜੁਲਾਈ ਦੀ
   ਲੋੜਾਂ ਦੇ ਸੈੱਟ ਤੋਂ ਪਹਿਲਾਂ ਦਾ ਹੈ। ਗੇਟ pin ਕਰਦਾ ਹੈ `0.2.0-alpha.12` 'ਤੇ `c37eec8` ਦੇ ਨਾਲ
   `--requirements 2026-07-28`। ਇਸ ਨੂੰ ਪਹਿਲੀ stable release ਨਾਲ ਬਦਲੋ ਜੋ
   ਜੁਲਾਈ ਵਾਲਾ ਸੈੱਟ ਸ਼ਾਮਲ ਕਰਦੀ ਹੋਵੇ।

### ਦੇਖਭਾਲਕਰਤਿਆਂ ਲਈ ਨੋਟ

- TypeScript, C# ਅਤੇ Rust `Auto` stdio ਤੋਂ ਬਾਅਦ `initialize` ਵੱਲ ਮੁੜ ਜਾਂਦੇ ਹਨ
  `-32010`। ਲੈਬ ਇਸ downgrade ਤੋਂ ਬਚਾਉਂਦੀਆਂ ਹਨ; ਇਹ ਰੋਕ ਅਭਿਆਸ ਹੈ,
  spec ਦਾ ਨਿਯਮ ਨਹੀਂ। ਹਾਲੇ ਤੱਕ upstream issue ਦਰਜ ਨਹੀਂ ਕੀਤਾ ਗਿਆ।
- ਕੁਝ lockfiles ਦੇ `resolved` URLs ਵਿੱਚ ਅੰਦਰੂਨੀ npm proxy ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ।
- Aspire ਅਤੇ Foundry ਦੇ ਨਮੂਨੇ ਹਾਲੇ ਵੀ ਪੁਰਾਣੇ MCP packages ਨੂੰ transitive ਤੌਰ 'ਤੇ ਲਿਆਉਂਦੇ ਹਨ।
- `openai==3.61.0` (upstream Dependabot pin) build ਮਸ਼ੀਨ ਦੇ
  mirror 'ਤੇ ਨਹੀਂ ਸੀ; module 05 ਦੀ CI install ਨੂੰ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਦੁਹਰਾਇਆ ਨਹੀਂ ਜਾ ਸਕਿਆ।
- markdownlint (ਦੇ ਡਿਫ਼ਾਲਟ ਨਿਯਮ) base commit ਦੇ ਮੁਕਾਬਲੇ ਕੋਈ ਨਵੇਂ ਨਿਯਮ-ਉਲੰਘਣ ਨਹੀਂ ਦਿਖਾਉਂਦੇ, ਸਿਰਫ਼ ਲਾਈਨ ਦੀ ਲੰਬਾਈ
  MD013, ਜੋ ਪਹਿਲਾਂ ਤੋਂ ਮੌਜੂਦ baseline ਹੈ, (ਅਤੇ ਇੱਕ MD034) ਵਿੱਚ।
  `08-BestPractices/tool-design/README.md`ਉਹ ਸਾਦਾ ਈਮੇਲ ਜਾਣ-ਬੁੱਝ ਕੇ ਰੱਖੀ ਗਈ ਹੈ:
  `test_lesson_readme_lists_every_fixture_request` ਇਹ ਜਾਂਚਦਾ ਹੈ ਕਿ README
  ਵਿੱਚ ਹਰ fixture ਬੇਨਤੀ ਬਿਲਕੁਲ ਉਸੇ ਤਰ੍ਹਾਂ ਮੌਜੂਦ ਹੈ।

## UNVERIFIED ਮੱਦੇ

| ਮੱਦਾ | ਕਾਰਨ |
| --- | --- |
| Python 3.13.17 'ਤੇ ਸਥਾਨਕ Windows ਚਲਾਉਣ | ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਸਿਰਫ਼ 3.13.14 ਉਪਲਬਧ ਸੀ; ਦੇਖਿਆ ਗਿਆ Linux workflow 3.13.17 ਲਈ ਸੰਰਚਿਤ ਹੈ |
| ਜਨਤਕ npm ਅਤੇ PyPI ਰੀਸਟੋਰ | ਰੀਸਟੋਰਾਂ ਵਿੱਚ ਅੰਦਰੂਨੀ mirror ਵਰਤਿਆ ਗਿਆ |
| ਕਲਾਇੰਟ ਗੇਟ ਦੇ ਜਾਣਕਾਰੀ-ਸੰਬੰਧੀ ਦ੍ਰਿਸ਼ | ਸੱਤ ਲਾਗੂ ਨਾ ਕੀਤੀਆਂ extension/ਰਿਲੀਜ਼ ਤੋਂ ਬਾਅਦ ਵਾਲੇ ਕੇਸ unsupported ਵਜੋਂ ਰੱਖੇ ਗਏ ਹਨ, ਜੁਲਾਈ ਲਈ ਅੰਕਿਤ ਨਹੀਂ ਕੀਤੇ ਗਏ। ਲਾਜ਼ਮੀ ਦ੍ਰਿਸ਼ਾਂ ਦੀ ਜਾਂਚ ਕੀਤੀ ਜਾਂਦੀ ਹੈ |
| Inspector 2.17.0 | ਇਸ ਲਈ interactive browser session ਦੀ ਲੋੜ ਹੈ |
| APIM ਨੀਤੀ | ਲਾਗੂ ਨਹੀਂ ਕੀਤੀ ਗਈ; ਇਸ ਲਈ ਭੁਗਤਾਨਯੋਗ gateway ਦੀ ਲੋੜ ਹੋਵੇਗੀ |
| ACA ਦੀਆਂ ਦੋ replicas ਵਾਲੀ ਡਿਪਲੌਇਮੈਂਟ | ਵਿਕਲਪਿਕ ਭੁਗਤਾਨਯੋਗ ਚੋਣ |
| ਅਸਲੀ Entra ਜਾਂ Okta, SAML, PKCE browser flow | ਯੋਜਨਾ ਅਨੁਸਾਰ ਸਿਰਫ਼ ਸਥਾਨਕ issuers |
| ਸਥਾਨਕ Windows Rust ਨਮੂਨੇ ਜਿਨ੍ਹਾਂ ਲਈ C compiler ਦੀ ਲੋੜ ਹੈ | ਸਥਾਨਕ ਮਸ਼ੀਨ 'ਤੇ compiler ਨਹੀਂ; ਉਨ੍ਹਾਂ ਦੀਆਂ sample CI jobs ਦੱਸੇ revision 'ਤੇ Linux ਵਿੱਚ ਪਾਸ ਹੋਈਆਂ |
| Module 10 AI Toolkit host ਏਕੀਕਰਨ | ਇਸ ਦੀ offline sample CI job ਪਾਸ ਹੋਈ; ਇਸ ਨਾਲ ਅਸਲੀ AI Toolkit host ਦੀ ਜਾਂਚ ਨਹੀਂ ਹੁੰਦੀ |
| Foundry ਦੇ hosted revisions ਅਤੇ interactive-host ਅੰਤਰ-ਕਾਰਜਸ਼ੀਲਤਾ | ਤਾਰੀਖ਼ ਵਾਲਾ ਰਿਮੋਟ ਨਿਰੀਖਣ ਸਿਰਫ਼ ਜਨਤਕ Learn endpoint ਅਤੇ Python SDK ਕਲਾਇੰਟ ਨੂੰ ਕਵਰ ਕਰਦਾ ਹੈ; ਕੋਈ tenant endpoint, ਅਸਲੀ credential, Inspector ਜਾਂ VS Code ਨਹੀਂ ਵਰਤਿਆ ਗਿਆ |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` ਅਸਲੀ peer ਤੋਂ | ਸੂਟ ਸਿੱਧਾ SDK ਵਰਤਦਾ ਹੈ; ਕੋਈ ਜਮ੍ਹਾਂ ਕੀਤਾ peer ਉਹ ਗਲਤੀਆਂ ਨਹੀਂ ਭੇਜਦਾ, ਇਸ ਲਈ ਉਨ੍ਹਾਂ ਨੂੰ ਇੱਕ stub transport ਰਾਹੀਂ ਕਵਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ |
| Tasks ਵਿਸ਼ੇਸ਼ਤਾ ਇਸ ਤੋਂ ਅੱਗੇ `ext-tasks@cc9aaac` | Beta extension ਬਦਲ ਸਕਦੀ ਹੈ |
| TypeScript ਜਾਂ Rust Tasks; Rust 3.18; ਗੈਰ-Python subscriptions | brief ਦੀਆਂ ਲਾਜ਼ਮੀ ਭਾਸ਼ਾਵਾਂ ਤੋਂ ਬਾਹਰ |

## ਅਨੁਵਾਦ ਫਾਲੋ-ਅੱਪ

ਵਰਤੋਂਕਾਰ ਦੀ ਬੇਨਤੀ ਅਨੁਸਾਰ ਸ਼ਾਮਲ ਨਹੀਂ ਕੀਤਾ ਗਿਆ: ਅਨੁਵਾਦ ਆਪਣੇ ਆਪ ਤਿਆਰ ਹੁੰਦੇ ਹਨ।
ਕੋਈ ਅਨੁਵਾਦ ਕੀਤੀਆਂ ਫ਼ਾਈਲਾਂ ਜਾਂ ਅਨੁਵਾਦ ਸੰਰਚਨਾ ਨਹੀਂ ਬਦਲੀ ਗਈ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->