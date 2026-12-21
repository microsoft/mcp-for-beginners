# ਸਮਰੱਥਾ ਮੈਟ੍ਰਿਕਸ: ਹਰ ਭਾਸ਼ਾ ਕੀ ਸਾਬਤ ਕਰਦੀ ਹੈ

ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਇਹ ਪੰਨਾ ਦਿਖਾਉਂਦਾ ਹੈ ਕਿ ਕਿਹੜੇ MCP `2026-07-28` ਵਿਹਾਰਾਂ ਨੂੰ ਇਹ ਕੋਰਸ ਹਰ
ਭਾਸ਼ਾ ਵਿੱਚ ਸਾਬਤ ਕਰਦਾ ਹੈ, ਅਤੇ ਕਿਵੇਂ। ਹਰ ਖਾਨਾ ਹੇਠਾਂ ਦਿੱਤਿਆਂ ਵਿੱਚੋਂ ਇੱਕ ਹੈ:

- **ਜਾਂਚਿਆ ਗਿਆ**: ਨਮੂਨਾ CI ਵਿੱਚ ਇੱਕ ਟੈਸਟ ਇਸ ਵਿਹਾਰ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ ਅਤੇ ਸਹੀ
  ਕਾਰਨ ਕਰਕੇ ਅਸਫਲ ਹੁੰਦਾ ਹੈ। ਖਾਨੇ ਵਿੱਚ ਟੈਸਟ ਦਾ ਨਾਮ ਹੈ।
- **ਅਸਮਰਥਿਤ ਹੋਣ ਦੀ ਉਮੀਦ**: ਪਿੰਨ ਕੀਤੇ SDK ਵਿੱਚ ਇਹ ਵਿਸ਼ੇਸ਼ਤਾ ਉਪਲਬਧ ਨਹੀਂ ਹੈ। ਇਹ ਇੱਕ
  ਜਾਣੀ-ਪਛਾਣੀ ਸੀਮਾ ਹੈ, ਅਸਫਲਤਾ ਨਹੀਂ।
- **ਨਹੀਂ ਬਣਾਇਆ**: ਇਸ ਜੋੜੇ ਲਈ ਕੋਰਸ ਵਿੱਚ ਕੋਈ ਨਮੂਨਾ ਨਹੀਂ ਹੈ। ਖਾਨੇ ਵਿੱਚ
  ਕਾਰਨ ਦਿੱਤਾ ਗਿਆ ਹੈ।
- **ਤਸਦੀਕ ਨਹੀਂ ਕੀਤੀ**: ਇੱਕ ਨਮੂਨਾ ਜਾਂ ਸਨਿੱਪਟ ਹੈ, ਪਰ ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਕੋਈ ਟੈਸਟ
  ਇਸ ਵਿਹਾਰ ਨੂੰ ਚਲਾਉਂਦਾ ਨਹੀਂ। ਖਾਨੇ ਵਿੱਚ ਕਾਰਨ ਦਿੱਤਾ ਗਿਆ ਹੈ।

Go ਸਿਰਫ਼ ਹਵਾਲੇ ਵਾਲਾ ਕਾਲਮ ਹੈ। ਕੋਰਸ ਵਿੱਚ Go ਟ੍ਰੈਕ ਨਹੀਂ ਹੈ, ਇਸ ਲਈ Go ਦੇ ਕਿਸੇ ਖਾਨੇ ਦਾ
ਮੁਲਾਂਕਣ ਨਹੀਂ ਕੀਤਾ ਗਿਆ। ਵੇਖੋ [Go ਅਤੇ Ruby ਸੰਬੰਧੀ ਹਵਾਲਾ ਨੋਟ](cards/reference-go-ruby.md).

ਆਖਰੀ ਵਾਰ 2026-12-05 ਨੂੰ ਇਸ ਵਿੱਚ ਦਰਜ ਪਿੰਨਾਂ ਦੇ ਆਧਾਰ ’ਤੇ ਜਾਂਚਿਆ ਗਿਆ [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, Node adapter 2.1.2 ਨਾਲ TypeScript 2.4.0, C# 2.4.1, Java
2.2.0, ਅਤੇ Rust `rmcp` 3.12.1। ਸਾਰੇ "ਜਾਂਚਿਆ ਗਿਆ" ਖਾਨੇ ਸਥਾਨਕ ਨਮੂਨਾ CI
ਰਨ ਵਿੱਚ 2026-12-04 ਅਤੇ 2026-12-05 ਨੂੰ ਪਾਸ ਹੋਏ।

> [!IMPORTANT]
> ਇਹ ਮੈਟ੍ਰਿਕਸ ਹਰ ਖਾਨੇ ਦੀ ਗਾਰੰਟੀ ਨਹੀਂ ਦਿੰਦਾ। Java 2.2.0 ਦੇ ਆਧੁਨਿਕ API ਵਿੱਚ Tasks
> ਦਾ ਸਮਰਥਨ ਨਹੀਂ ਹੈ, ਦੋ ਹੋਸਟ ਕੀਤੇ Foundry ਐਂਡਪੌਇੰਟ ਵਾਇਰ ਰਿਵਿਜ਼ਨ ਦੀ ਤਸਦੀਕ ਨਹੀਂ ਕਰਦੇ, ਅਤੇ
> ਕੋਰਸ ਵਿੱਚ Go ਮੋਡੀਊਲ ਨਹੀਂ ਹੈ। ਇਸ ਪੰਨੇ ਨੂੰ ਸਿਰਫ਼ ਟੈਗ ਕੀਤੇ ਸਥਿਰ
> MCP ਰਿਵਿਜ਼ਨ ਦੇ ਆਧਾਰ ’ਤੇ ਮੁੜ-ਬੇਸਲਾਈਨ ਕਰੋ।

## ਮੁੱਖ ਪ੍ਰੋਟੋਕੋਲ

| ਵਿਹਾਰ | Python | TypeScript | C# | Java | Rust | Go (ਹਵਾਲਾ) |
| --- | --- | --- | --- | --- | --- | --- |
| ਸਾਂਝਾ ਨੌਂ-ਕਦਮੀ ਵਾਇਰ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ: ਖੋਜ, `_meta`, `-32022`, `tools/list` ਪਹਿਲੀ ਆਧੁਨਿਕ ਬੇਨਤੀ ਵਜੋਂ, ਪਛਾਣ ਵਿਕਲਪਿਕ | ਜਾਂਚਿਆ ਗਿਆ: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) ਦੇ ਖ਼ਿਲਾਫ਼ `solution/python` | ਜਾਂਚਿਆ ਗਿਆ: `npm test` ਚੱਲਦਾ ਹੈ `test_transcript.py` ਦੇ ਖ਼ਿਲਾਫ਼ `solution/typescript` | ਜਾਂਚਿਆ ਗਿਆ: `test_transcript.py` ਦੇ ਖ਼ਿਲਾਫ਼ `solution/dotnet` | ਜਾਂਚਿਆ ਗਿਆ: `test_transcript.py` ਦੇ ਖ਼ਿਲਾਫ਼ `solution/java` | ਜਾਂਚਿਆ ਗਿਆ: `test_transcript.py` ਦੇ ਖ਼ਿਲਾਫ਼ `solution/rust` | ਸਿਰਫ਼ ਹਵਾਲੇ ਲਈ |
| ਸਟੇਟਲੈੱਸ ਹੈਂਡਲ, ਜੋ ਰਿਪਲਿਕਾਵਾਂ ਵਿੱਚ ਕਾਲਰ ਨਾਲ ਬੱਝੇ ਰਹਿੰਦੇ ਹਨ (M1) | ਜਾਂਚਿਆ ਗਿਆ: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | ਜਾਂਚਿਆ ਗਿਆ: ਇਹੀ ਸਕ੍ਰਿਪਟ ਇਸ ਰਾਹੀਂ `npm test` | ਜਾਂਚਿਆ ਗਿਆ: ਇਹੀ ਸਕ੍ਰਿਪਟ ਇਸ ਦੇ ਖ਼ਿਲਾਫ਼ `solution/dotnet` | ਜਾਂਚਿਆ ਗਿਆ: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | ਜਾਂਚਿਆ ਗਿਆ: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | ਸਿਰਫ਼ ਹਵਾਲੇ ਲਈ |
| stdio ਉੱਤੇ ਹਰ ਬੇਨਤੀ ਲਈ ਵਰਜਨ ਜਾਂਚ (M2) | ਜਾਂਚਿਆ ਗਿਆ: `17 test_protocol.py` | ਜਾਂਚਿਆ ਗਿਆ, ਲੇਬਲ ਲੱਗੇ ਵਿਕਲਪੀ ਹੱਲ ਨਾਲ: SDK 2.4.0 `serveStdio` ਸਿਰਫ਼ ਪਹਿਲੀ ਬੇਨਤੀ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ। ਵੇਖੋ [TypeScript ਕਾਰਡ](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | ਜਾਂਚਿਆ ਗਿਆ: `17 test_protocol.py` | ਜਾਂਚਿਆ ਗਿਆ: `17 test_protocol.py` | ਜਾਂਚਿਆ ਗਿਆ: `17 test_protocol.py` | ਸਿਰਫ਼ ਹਵਾਲੇ ਲਈ |
| SDK ਕਲਾਇੰਟ ਰਿਵਿਜ਼ਨ ਨੂੰ ਪਿੰਨ ਕਰਦਾ ਹੈ (`ProtocolVersion`, null ਹੋ ਸਕਣ ਵਾਲਾ ਸੰਰਚਿਤ ਆਉਟਪੁੱਟ, ਟਿੱਪਣੀ-ਜੁੜੀ ਸਮੱਗਰੀ) | ਜਾਂਚਿਆ ਗਿਆ: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | ਜਾਂਚਿਆ ਗਿਆ: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | ਜਾਂਚਿਆ ਗਿਆ: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | ਤਸਦੀਕ ਨਹੀਂ ਕੀਤੀ: Java ਕਾਰਡ ਆਧੁਨਿਕ ਕਲਾਇੰਟ ਦਿਖਾਉਂਦਾ ਹੈ, ਪਰ ਟੈਸਟ ਸਿਰਫ਼ ਸਰਵਰ ਅਤੇ URL ਕਲਾਇੰਟ ਲਈ ਹਨ | ਜਾਂਚਿਆ ਗਿਆ: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | ਸਿਰਫ਼ ਹਵਾਲੇ ਲਈ |
| ਪੁਰਾਣੇ ਪੀਅਰ ਵੱਲ ਫਾਲਬੈਕ, ਚੁੱਪਚਾਪ ਡਾਊਨਗ੍ਰੇਡ ਤੋਂ ਰੋਕ, ਅਸਮਰਥਿਤ ਅਤੇ ਅਸਫਲ ਵਿੱਚ ਫ਼ਰਕ (ਪਾਠ 3.20) | ਜਾਂਚਿਆ ਗਿਆ: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), ਦੂਰਲੇ ਸਬੂਤ ਦੀਆਂ ਮਿਤੀ-ਲੱਗੀਆਂ ਜਾਂਚਾਂ ਸਮੇਤ 25 ਟੈਸਟ | ਜਾਂਚਿਆ ਗਿਆ: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` ਕੇਸ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਇੱਕ ਅਨੁਮਤੀ ਗਲਤੀ ਵੀ ਸ਼ਾਮਲ ਹੈ ਜੋ ਕਦੇ ਡਾਊਨਗ੍ਰੇਡ ਨਹੀਂ ਕਰਦੀ, ਅਤੇ ਇੱਕ ਗਲਤ `structuredContent` | ਜਾਂਚਿਆ ਗਿਆ: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 ਜਾਂਚਾਂ; SDK stdio ਉੱਤੇ `-32010` ਪ੍ਰੋਬ ਗਲਤੀ ਆਉਣ ’ਤੇ ਫਾਲਬੈਕ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਲੈਬ ਰੈਪਰ ਇਸਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ | ਜਾਂਚਿਆ ਗਿਆ: [`solution/java`](solution/java/README.md), SDK 2.2.0 ਦੇ ਆਧੁਨਿਕ API ਉੱਤੇ 19 JUnit ਟੈਸਟ; ਆਟੋਮੈਟਿਕ ਫਾਲਬੈਕ ਨਹੀਂ, ਇਸ ਲਈ ਡਾਊਨਗ੍ਰੇਡ ਸਪਸ਼ਟ ਚੋਣ ਹੈ ਅਤੇ ਸਖ਼ਤ ਕਲਾਇੰਟ ਸਾਫ਼-ਸਾਫ਼ ਅਸਫਲ ਹੁੰਦਾ ਹੈ | ਜਾਂਚਿਆ ਗਿਆ: [`solution/rust`](solution/rust/README.md), 13 `cargo test` ਕੇਸ; `Discover` ਰੱਦ ਕਰਦਾ ਹੈ `-32010`, `Auto` ਫਾਲਬੈਕ ਕਰਦਾ ਹੈ | ਸਿਰਫ਼ ਹਵਾਲੇ ਲਈ |
| ਅੱਪਸਟ੍ਰੀਮ ਅਨੁਕੂਲਤਾ, `0.2.0-alpha.12` ’ਤੇ `c37eec8` | ਜਾਂਚਿਆ ਗਿਆ: ਦੋਵੇਂ ਭੂਮਿਕਾਵਾਂ ਲਈ SDK ਕਲਾਇੰਟ ਦੇ 32 ਲਾਜ਼ਮੀ ਦ੍ਰਿਸ਼ ਅਤੇ ਨਕਾਰਾਤਮਕ ਨਿਯੰਤਰਣ [`conformance.yml`](../../../../.github/workflows/conformance.yml)। ਹਵਾਲਾ ਫਿਕਸਚਰ 37 ਪਾਸ ਕਰਦਾ ਹੈ/ਬੇਸਲਾਈਨ ਤੋਂ ਬਿਨਾਂ ਸਰਵਰ ਦੇ 37 ਲਾਜ਼ਮੀ ਦ੍ਰਿਸ਼; ਇਹ ਕੈਨੋਨੀਕਲ ਬਾਸਕਟ ਸਰਵਰ ਨੂੰ ਪ੍ਰਮਾਣਿਤ ਨਹੀਂ ਕਰਦਾ, ਜਿਸ ਵਿੱਚ 29 ਜਾਂਚਾਂ ਹਨ ਜਿਨ੍ਹਾਂ ’ਤੇ ਇਹ ਲੇਬਲ ਲੱਗਾ ਹੈ `not implemented in lesson scope`. [ਇੱਕ ਕਲਾਇੰਟ ਹਾਰਨੈੱਸ ਮੌਕ ਨੂੰ ਸਪਸ਼ਟ ਤੌਰ ’ਤੇ ਲੈਗੇਸੀ ਦਰਸਾਇਆ ਗਿਆ ਹੈ](../../.github/conformance/README.md#sdk-client-and-negative-client) | ਨਹੀਂ ਬਣਾਇਆ: ਡਿਜ਼ਾਈਨ ਮੁਤਾਬਕ ਇੱਕ ਕੈਨੋਨੀਕਲ ਭਾਸ਼ਾ | ਨਹੀਂ ਬਣਾਇਆ: ਡਿਜ਼ਾਈਨ ਮੁਤਾਬਕ ਇੱਕ ਕੈਨੋਨੀਕਲ ਭਾਸ਼ਾ | ਨਹੀਂ ਬਣਾਇਆ: ਡਿਜ਼ਾਈਨ ਮੁਤਾਬਕ ਇੱਕ ਕੈਨੋਨੀਕਲ ਭਾਸ਼ਾ | ਨਹੀਂ ਬਣਾਇਆ: ਡਿਜ਼ਾਈਨ ਮੁਤਾਬਕ ਇੱਕ ਕੈਨੋਨੀਕਲ ਭਾਸ਼ਾ | ਸਿਰਫ਼ ਹਵਾਲੇ ਲਈ |

## ਪਰਸਪਰ ਕਿਰਿਆ ਦੇ ਰੂਪ

| ਵਿਹਾਰ | Python | TypeScript | C# | Java | Rust | Go (ਹਵਾਲਾ) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, ਨਵੀਂ ਬੇਨਤੀ ID, ਅਪਾਰਦਰਸ਼ੀ ਬੱਝੀ ਹੋਈ ਸਥਿਤੀ (M7) | ਜਾਂਚਿਆ ਗਿਆ: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | ਜਾਂਚਿਆ ਗਿਆ: `npm test` ਚੱਲਦਾ ਹੈ `18 test_protocol.py` | ਜਾਂਚਿਆ ਗਿਆ: `18 test_protocol.py` ਦੇ ਖ਼ਿਲਾਫ਼ `solution/dotnet` | ਨਹੀਂ ਬਣਾਇਆ: Java 3.18 ਨਮੂਨਾ ਸਿਰਫ਼ URL-ਮੋਡ ਕਲਾਇੰਟ ਹੈ | ਨਹੀਂ ਬਣਾਇਆ: Rust 3.18 ਦਾ ਕੋਈ ਨਮੂਨਾ ਨਹੀਂ; [Rust ਕਾਰਡ](cards/rust.md) MRTR-ਜਾਗਰੂਕ ਜਵਾਬੀ ਕਿਸਮਾਂ ਦਾ ਜ਼ਿਕਰ ਕਰਦਾ ਹੈ | ਸਿਰਫ਼ ਹਵਾਲੇ ਲਈ |
| ਅਣਜਾਣ `resultType` ਰੱਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ; ਗੈਰ-ਮੌਜੂਦ ਹੋਣ ਦਾ ਮਤਲਬ ਸਿਰਫ਼ ਪੁਰਾਣੇ ਪੀਅਰਾਂ ਲਈ ਪੂਰਾ ਹੈ (M8) | ਜਾਂਚਿਆ ਗਿਆ: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਜਾਂਚਿਆ ਗਿਆ: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) ਇੱਕ ਨੂੰ ਮੁੜ ਲਿਖਦਾ ਹੈ `resultType` | ਨਹੀਂ ਬਣਾਇਆ | ਸਿਰਫ਼ ਹਵਾਲੇ ਲਈ |
| URL-ਮੋਡ ਐਲੀਸਿਟੇਸ਼ਨ: ਸਹੀ ਮੰਜ਼ਿਲ, ਸਹਿਮਤੀ, ਪਹਿਲਾਂ ਤੋਂ ਪ੍ਰਾਪਤੀ ਨਹੀਂ, ਨਤੀਜੇ ਲਈ ਮੁੜ ਕੋਸ਼ਿਸ਼ (m11) | ਜਾਂਚਿਆ ਗਿਆ: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਜਾਂਚਿਆ ਗਿਆ (ਕਲਾਇੰਟ ਸਮਾਨਤਾ): `UrlClientTest` ਅਤੇ `parity_check.py` | ਨਹੀਂ ਬਣਾਇਆ | ਸਿਰਫ਼ ਹਵਾਲੇ ਲਈ |
| `subscriptions/listen`: ਸਵੀਕ੍ਰਿਤੀ, ਫਿਲਟਰ, ਮੁੜ-ਸੁਣਨਾ, ਦੁਬਾਰਾ ਚਲਾਉਣਾ ਨਹੀਂ; ਕਾਲ ਸਟ੍ਰੀਮ ਉੱਤੇ ਤਰੱਕੀ (M4, M9) | ਜਾਂਚਿਆ ਗਿਆ: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | ਨਹੀਂ ਬਣਾਇਆ: ਸੰਖੇਪ ਵਿੱਚ TS ਜਾਂ Python ਦੀ ਮੰਗ ਹੈ | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਸਿਰਫ਼ ਹਵਾਲੇ ਲਈ |
| ਅਧਿਕਾਰ-ਸੰਦਰਭਾਂ ਵਿੱਚ ਨਿੱਜੀ ਕੈਸ਼; `listChanged` ਇੱਕ ਵਾਰ ਅਵੈਧ ਕਰਦਾ ਹੈ (m5) | ਜਾਂਚਿਆ ਗਿਆ: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | ਜਾਂਚਿਆ ਗਿਆ: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਸਿਰਫ਼ ਹਵਾਲੇ ਲਈ |

## ਐਕਸਟੈਂਸ਼ਨ

| ਵਿਹਾਰ | Python | TypeScript | C# | Java | Rust | Go (ਹਵਾਲਾ) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (ਸਥਿਰ) ਟੈਕਸਟ ਫਾਲਬੈਕ ਸਮੇਤ | ਨਹੀਂ ਬਣਾਇਆ | ਜਾਂਚਿਆ ਗਿਆ: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਸਿਰਫ਼ ਹਵਾਲੇ ਲਈ |
| Tasks (ਬੀਟਾ): ਚੋਣਵੇਂ ਤੌਰ ’ਤੇ ਚਾਲੂ ਕਰਨਾ, ਪੋਲ ਕਰਨਾ, `tasks/update`, ਰੱਦ ਕਰਨਾ, ਕਾਲਰ ਨਾਲ ਬੰਨ੍ਹਣਾ, ਮੁੜ ਸ਼ੁਰੂ ਕਰਨਾ (M6) | ਜਾਂਚਿਆ ਗਿਆ: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | ਨਹੀਂ ਬਣਾਇਆ | ਜਾਂਚਿਆ ਗਿਆ: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) ਦੇ ਨਾਲ `ModelContextProtocol.Extensions.Tasks` | ਅਸਮਰਥਿਤ ਹੋਣ ਦੀ ਉਮੀਦ: Java SDK 2.2.0 ਦੇ ਆਧੁਨਿਕ API ਵਿੱਚ Tasks ਦਾ ਸਮਰਥਨ ਨਹੀਂ ਹੈ | ਨਹੀਂ ਬਣਾਇਆ | ਸਿਰਫ਼ ਹਵਾਲੇ ਲਈ |
| ਐਕਸਟੈਂਸ਼ਨ ਸਮੇਤ ਅਤੇ ਬਿਨਾਂ ਐਕਸਟੈਂਸ਼ਨ ਦੇ ਗੱਲਬਾਤ (m1) | ਜਾਂਚਿਆ ਗਿਆ: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | ਨਹੀਂ ਬਣਾਇਆ | ਜਾਂਚਿਆ ਗਿਆ: `SelfTest.cs` | ਅਸਮਰਥਿਤ ਹੋਣ ਦੀ ਉਮੀਦ: ਕੋਈ Java ਐਕਸਟੈਂਸ਼ਨ ਜਾਂਚ ਨਹੀਂ ਕਰਦਾ | ਨਹੀਂ ਬਣਾਇਆ | ਸਿਰਫ਼ ਹਵਾਲੇ ਲਈ |
| Events (ਬੀਟਾ) ਵਿਕਲਪਿਕ | ਜਾਂਚਿਆ ਗਿਆ: `test_events.py` | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਸਿਰਫ਼ ਹਵਾਲੇ ਲਈ |
| Enterprise-Managed Authorization ਅਤੇ ਕਲਾਇੰਟ ਪ੍ਰਮਾਣ-ਪੱਤਰ (ਸਥਿਰ) | ਜਾਂਚਿਆ ਗਿਆ: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | ਜਾਂਚਿਆ ਗਿਆ: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), ਸਿਰਫ਼ ਮੁੱਖ ਇਕਰਾਰਨਾਮਾ | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਸਿਰਫ਼ ਹਵਾਲੇ ਲਈ |

## ਟ੍ਰਾਂਸਪੋਰਟ, ਗੇਟਵੇ ਅਤੇ ਅਧਿਕਾਰ-ਨਿਰਧਾਰਨ

| ਵਿਹਾਰ | Python | TypeScript | C# | Java | Rust | Go (ਹਵਾਲਾ) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` ਬਾਡੀ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਹਨ; `400` ਦੇ ਨਾਲ `-32020` (m4) | ਜਾਂਚਿਆ ਗਿਆ: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | ਜਾਂਚਿਆ ਗਿਆ: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਸਿਰਫ਼ ਹਵਾਲੇ ਲਈ |
| ਪ੍ਰੋਜੈਕਟ ਕੀਤੇ ਹੈਡਰ ਕਦੇ ਅਧਿਕਾਰ ਨਹੀਂ ਦਿੰਦੇ; ਸਕੋਪ ਇਨਕਾਰ ਅਤੇ ਵਾਧੂ ਪ੍ਰਮਾਣਿਕਤਾ | ਜਾਂਚਿਆ ਗਿਆ: `test_gateway.py` | ਜਾਂਚਿਆ ਗਿਆ: `gateway.test.ts` | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਸਿਰਫ਼ ਹਵਾਲੇ ਲਈ |
| ਹੌਪ ਰਾਹੀਂ W3C ਟ੍ਰੇਸ ਸੰਦਰਭ (m2) | ਜਾਂਚਿਆ ਗਿਆ: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | ਜਾਂਚਿਆ ਗਿਆ: `gateway.test.ts` | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਸਿਰਫ਼ ਹਵਾਲੇ ਲਈ |
| RFC 9207 `iss` ਟੋਕਨ ਬੇਨਤੀ ਤੋਂ ਪਹਿਲਾਂ ਜਾਂਚ (m7) | ਜਾਂਚਿਆ ਗਿਆ: `test_gateway.py` ਵਾਧੂ ਪ੍ਰਮਾਣਿਕਤਾ ਟੈਸਟ; `test_enterprise_auth.py` | ਜਾਂਚਿਆ ਗਿਆ: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਸਿਰਫ਼ ਹਵਾਲੇ ਲਈ |
| ਪਹਿਲਾਂ CIMD, ਅਨੁਕੂਲਤਾ ਲਈ ਫਾਲਬੈਕ ਵਜੋਂ DCR (D4, m8) | ਜਾਂਚਿਆ ਗਿਆ: `test_enterprise_auth.py` ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਟੈਸਟ | ਜਾਂਚਿਆ ਗਿਆ: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਨਹੀਂ ਬਣਾਇਆ | ਸਿਰਫ਼ ਹਵਾਲੇ ਲਈ |

## ਦੂਰਲੇ ਨਿਰੀਖਣ

ਨੂੰ **2026-12-05 ਨੂੰ 01:47 UTC ’ਤੇ**, Python ਨੇ `mcp==2.3.0` ਜਨਤਕ Microsoft
Learn ਐਂਡਪੌਇੰਟ ਦਾ ਨਿਰੀਖਣ ਕੀਤਾ। [ਮਿਤੀ ਵਾਲੇ ਕੈਪਚਰ ਅਤੇ ਦੁਹਰਾਉਣ ਦੀਆਂ ਹਦਾਇਤਾਂ](remote-observations/README.md)
ਆਧੁਨਿਕ ਪ੍ਰੋਬ ਦੀ ਅਸਫਲਤਾ ਨੂੰ ਸਪਸ਼ਟ ਤੌਰ ’ਤੇ ਚੁਣੇ ਗਏ ਲੈਗੇਸੀ ਕਨੈਕਸ਼ਨ ਤੋਂ ਵੱਖ ਕਰਦੀਆਂ ਹਨ।

| ਦੂਰਲਾ ਵਿਹਾਰ | ਸਬੂਤ ਅਤੇ ਸਥਿਤੀ |
| --- | --- |
| ਜੁਲਾਈ `server/discover` | ਨਿਰੀਖਣ ਵਿੱਚ ਅਸਮਰਥਿਤ: HTTP 200 ਵਿੱਚ `-32601`। ਸਖ਼ਤ ਕਲਾਇੰਟ ਨੇ ਡਾਊਨਗ੍ਰੇਡ ਰੱਦ ਕੀਤਾ; ਜੁਲਾਈ ਲਈ ਸਮਰਥਨ ਸਥਾਪਤ ਨਹੀਂ ਹੋਇਆ। |
| ਲੈਗੇਸੀ ਸ਼ੁਰੂਆਤੀਕਰਨ ਅਤੇ ਕੈਟਾਲੌਗ ਸੂਚੀਕਰਨ | ਨਿਰੀਖਣ ਕੀਤਾ ਗਿਆ: ਇੱਕ ਵੱਖਰੇ ਕਨੈਕਸ਼ਨ ਨੇ ਗੱਲਬਾਤ ਕੀਤੀ **2025-06-18** ਅਤੇ ਤਿੰਨ ਜਨਤਕ ਟੂਲ ਸੂਚੀਬੱਧ ਕੀਤੇ। ਕਿਸੇ ਟੂਲ ਨੂੰ ਨਹੀਂ ਚਲਾਇਆ ਗਿਆ। |
| ਅਧਿਕਾਰ-ਨਿਰਧਾਰਨ, ਸਬਸਕ੍ਰਿਪਸ਼ਨ, ਐਕਸਟੈਂਸ਼ਨ ਅਤੇ ਟੂਲ ਚਲਾਉਣਾ | ਤਸਦੀਕ ਨਹੀਂ ਕੀਤੀ: ਸਿਰਫ਼ ਮੈਟਾਡਾਟਾ; ਇਸ਼ਤਿਹਾਰ ਕੀਤੀਆਂ ਸਮਰੱਥਾਵਾਂ ਦੀ ਜਾਂਚ ਨਹੀਂ ਕੀਤੀ ਗਈ। |
| Foundry Toolbox ਦੇ ਹੋਸਟ ਕੀਤੇ ਐਂਡਪੌਇੰਟ | ਤਸਦੀਕ ਨਹੀਂ ਕੀਤੀ: ਕੋਈ ਪ੍ਰੋਜੈਕਟ ਐਂਡਪੌਇੰਟ ਜਾਂ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਵਰਤੇ ਨਹੀਂ ਗਏ। [3.16](../16-foundry-toolbox/README.md) ਅਤੇ [5.x Foundry toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) ਆਪਣੀਆਂ ਸਾਵਧਾਨੀਆਂ ਨਾਲ ਹੀ ਰਹਿੰਦੇ ਹਨ; CI ਵਿੱਚ ਉਨ੍ਹਾਂ ਦੇ ਕਲਾਇੰਟ ਸਥਾਨਕ ਫਿਕਸਚਰ ਵਰਤਦੇ ਹਨ। |
| Inspector, VS Code ਅਤੇ ਹੋਰ ਇੰਟਰਐਕਟਿਵ ਹੋਸਟ | ਇਸ ਨਿਰੀਖਣ ਰਾਹੀਂ ਤਸਦੀਕ ਨਹੀਂ ਕੀਤੀ ਗਈ: ਇਹ Python SDK ਕਲਾਇੰਟ ਵਰਤਦਾ ਹੈ, ਉਨ੍ਹਾਂ ਹੋਸਟਾਂ ਨੂੰ ਨਹੀਂ। |

ਸਥਾਨਕ `RemoteObservationTests` ਇਹ ਕੈਪਚਰ ਬਿਨਾਂ ਸੰਪਰਕ ਕੀਤੇ ਜਾਂਚਦਾ ਹੈ
Microsoft Learn ਸਮੇਤ, ਇੱਕ ਨਕਾਰਾਤਮਕ ਦਾਅਵਾ ਜੋ ਜੁਲਾਈ ਦੇ ਸਮਰਥਨ ਨੂੰ ਸਾਬਤ ਨਹੀਂ ਕਰਦਾ
ਸਮਰਥਨ। ਹੋਸਟ ਕੀਤਾ ਐਂਡਪੌਇੰਟ ਆਪਣੇ SDK ਜਾਂ ਇਹਨਾਂ ਸਨੈਪਸ਼ਾਟਾਂ ਤੋਂ ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਬਦਲ ਸਕਦਾ ਹੈ;
ਕਿਸੇ ਨਿਰੀਖਣ ਨੂੰ ਪ੍ਰੋਟੋਕੋਲ ਦੀ ਗਾਰੰਟੀ ਨਾ ਬਣਾਓ।

## ਇਸ ਪੰਨੇ ਨੂੰ ਕਿਵੇਂ ਅੱਪਡੇਟ ਕਰਨਾ ਹੈ

1. ਕੋਈ ਸੈੱਲ ਸਿਰਫ਼ ਉਸ ਟੈਸਟ ਨਾਲ ਜੋੜੋ ਜਾਂ ਬਦਲੋ ਜਿਸਨੂੰ ਨਮੂਨਾ CI ਚਲਾਉਂਦਾ ਹੋਵੇ, ਜਾਂ ਕੋਈ ਸਪਸ਼ਟ
   ਅਪ੍ਰਮਾਣਿਤ ਕਾਰਨ ਦਿਓ।
2. ਜਾਂਚੀ ਗਈ ਮਿਤੀ ਅਤੇ SDK ਪਿੰਨਾਂ ਨੂੰ ਦਰਜ ਕਰੋ।
3. ਜੇ ਕੋਈ SDK ਅਜਿਹੀ ਵਿਸ਼ੇਸ਼ਤਾ ਜੋੜਦਾ ਹੈ ਜੋ **ਸਮਰਥਿਤ ਨਾ ਹੋਣ ਦੀ ਉਮੀਦ ਸੀ**, ਤਾਂ ਸੈੱਲ ਬਦਲੋ
   ਸਿਰਫ਼ ਟੈਸਟ ਪਾਸ ਹੋਣ ਤੋਂ ਬਾਅਦ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->