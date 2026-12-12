# ಸಾಮರ್ಥ್ಯಗಳ ಮ್ಯಾಟ್ರಿಕ್ಸ್: ಪ್ರತಿ ಭಾಷೆಯು ಏನನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ

ಈ ಪಾಠವು ಗುರಿಯಾಗಿಸಿಕೊಂಡಿರುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಈ ಪುಟವು ಯಾವ MCP `2026-07-28` ವರ್ತನೆಗಳಿಗೆ ಈ ಕೋರ್ಸ್ ಪ್ರತಿ
ಭಾಷೆಯಲ್ಲಿ ಹೇಗೆ ಸಾಕ್ಷ್ಯ ಒದಗಿಸುತ್ತದೆ ಎಂಬುದನ್ನು ತೋರಿಸುತ್ತದೆ. ಪ್ರತಿ ಕೋಶವು ಈ ಸ್ಥಿತಿಗಳಲ್ಲಿ ಒಂದನ್ನು ಸೂಚಿಸುತ್ತದೆ:

- **ಪರೀಕ್ಷಿಸಲಾಗಿದೆ**: ಮಾದರಿ CIಯಲ್ಲಿನ ಪರೀಕ್ಷೆಯು ಈ ವರ್ತನೆಯನ್ನು ಪರಿಶೀಲಿಸಿ, ಸರಿಯಾದ
  ಕಾರಣಕ್ಕಾಗಿ ವಿಫಲವಾಗುತ್ತದೆ. ಕೋಶದಲ್ಲಿ ಪರೀಕ್ಷೆಯ ಹೆಸರಿದೆ.
- **ಬೆಂಬಲವಿಲ್ಲವೆಂದು ನಿರೀಕ್ಷಿಸಲಾಗಿದೆ**: ಪಿನ್ ಮಾಡಲಾದ SDK ಈ ಸೌಲಭ್ಯವನ್ನು ಒದಗಿಸುವುದಿಲ್ಲ. ಇದು
  ತಿಳಿದಿರುವ ಮಿತಿ; ವೈಫಲ್ಯವಲ್ಲ.
- **ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ**: ಈ ಜೋಡಿಗೆ ಕೋರ್ಸ್‌ನಲ್ಲಿ ಮಾದರಿ ಇಲ್ಲ. ಕೋಶವು
  ಕಾರಣವನ್ನು ತಿಳಿಸುತ್ತದೆ.
- **ಪರಿಶೀಲಿಸದಿರುವುದು**: ಮಾದರಿ ಅಥವಾ ಕೋಡ್ ತುಣುಕು ಇದೆ, ಆದರೆ ಈ ರೆಪೊಸಿಟರಿಯಲ್ಲಿನ ಯಾವುದೇ ಪರೀಕ್ಷೆಯು
  ವರ್ತನೆಯನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸುವುದಿಲ್ಲ. ಕೋಶವು ಕಾರಣವನ್ನು ತಿಳಿಸುತ್ತದೆ.

Go ಕೇವಲ ಉಲ್ಲೇಖದ ಕಾಲಮ್. ಕೋರ್ಸ್‌ನಲ್ಲಿ Go ವಿಭಾಗವಿಲ್ಲ, ಆದ್ದರಿಂದ Go ಕೋಶವನ್ನು
ಮೌಲ್ಯಮಾಪನ ಮಾಡಿಲ್ಲ. ನೋಡಿ [Go ಮತ್ತು Ruby ಉಲ್ಲೇಖ ಟಿಪ್ಪಣಿಗಳು](cards/reference-go-ruby.md).

2026-12-05ರಂದು ಕೆಳಗಿನ ಪಿನ್‌ಗಳ ಆಧಾರದಲ್ಲಿ ಕೊನೆಯದಾಗಿ ಪರಿಶೀಲಿಸಲಾಗಿದೆ: [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, Node adapter 2.1.2 ಹೊಂದಿರುವ TypeScript 2.4.0, C# 2.4.1, Java
2.2.0 ಮತ್ತು Rust `rmcp` 3.12.1. ಎಲ್ಲ "ಪರೀಕ್ಷಿಸಲಾಗಿದೆ" ಕೋಶಗಳೂ ಸ್ಥಳೀಯ ಮಾದರಿ CI
ಚಾಲನೆಯಲ್ಲಿ 2026-12-04 ಮತ್ತು 2026-12-05ರಂದು ತೇರ್ಗಡೆಯಾಗಿವೆ.

> [!IMPORTANT]
> ಈ ಮ್ಯಾಟ್ರಿಕ್ಸ್ ಪ್ರತಿಯೊಂದು ಕೋಶದ ಭರವಸೆ ನೀಡುವುದಿಲ್ಲ. Java 2.2.0ರ ಆಧುನಿಕ APIಯಲ್ಲಿ Tasks
> ಬೆಂಬಲವಿಲ್ಲ, ಎರಡು ಹೋಸ್ಟ್ ಮಾಡಿದ Foundry ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳು wire revision ಅನ್ನು ದೃಢೀಕರಿಸುವುದಿಲ್ಲ, ಮತ್ತು
> ಕೋರ್ಸ್‌ನಲ್ಲಿ Go ಮಾಡ್ಯೂಲ್ ಇಲ್ಲ. ಈ ಪುಟವನ್ನು ಟ್ಯಾಗ್ ಮಾಡಲಾದ ಸ್ಥಿರ
> MCP ಪರಿಷ್ಕರಣೆಯ ಆಧಾರದ ಮೇಲಷ್ಟೇ ಮರುಮೌಲ್ಯಮಾಪನ ಮಾಡಿ.

## ಕೋರ್ ಪ್ರೋಟೋಕಾಲ್

| ವರ್ತನೆ | Python | TypeScript | C# | Java | Rust | Go (ಉಲ್ಲೇಖ) |
| --- | --- | --- | --- | --- | --- | --- |
| ಹಂಚಿಕೊಂಡ ಒಂಬತ್ತು-ಹಂತದ wire ಪ್ರತಿಲಿಪಿ: ಅನ್ವೇಷಣೆ, `_meta`, `-32022`, `tools/list` ಮೊದಲ ಆಧುನಿಕ ವಿನಂತಿಯಾಗಿ, ಗುರುತು ಐಚ್ಛಿಕ | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) ಇದರ ವಿರುದ್ಧ `solution/python` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: `npm test` ಚಲಿಸುತ್ತದೆ `test_transcript.py` ಇದರ ವಿರುದ್ಧ `solution/typescript` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: `test_transcript.py` ಇದರ ವಿರುದ್ಧ `solution/dotnet` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: `test_transcript.py` ಇದರ ವಿರುದ್ಧ `solution/java` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: `test_transcript.py` ಇದರ ವಿರುದ್ಧ `solution/rust` | ಉಲ್ಲೇಖ ಮಾತ್ರ |
| ಪ್ರತಿಕೃತಿಗಳಾದ್ಯಂತ ಕರೆ ಮಾಡುವವರಿಗೆ ಬಂಧಿತವಾದ ಸ್ಥಿತಿರಹಿತ ಹ್ಯಾಂಡಲ್‌ಗಳು (M1) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: ಅದೇ ಸ್ಕ್ರಿಪ್ಟ್ ಇದರ ಮೂಲಕ `npm test` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: ಅದೇ ಸ್ಕ್ರಿಪ್ಟ್ ಇದರ ವಿರುದ್ಧ `solution/dotnet` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | ಉಲ್ಲೇಖ ಮಾತ್ರ |
| stdioಯಲ್ಲಿ ಪ್ರತಿ ವಿನಂತಿಗೆ ಆವೃತ್ತಿ ಪರಿಶೀಲನೆ (M2) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: `17 test_protocol.py` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ, ಲೇಬಲ್ ಮಾಡಲಾದ ತಾತ್ಕಾಲಿಕ ಪರಿಹಾರದೊಂದಿಗೆ: SDK 2.4.0 `serveStdio` ಮೊದಲ ವಿನಂತಿಯನ್ನಷ್ಟೇ ಪರಿಶೀಲಿಸುತ್ತದೆ. ನೋಡಿ [TypeScript ಕಾರ್ಡ್](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: `17 test_protocol.py` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: `17 test_protocol.py` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: `17 test_protocol.py` | ಉಲ್ಲೇಖ ಮಾತ್ರ |
| SDK ಕ್ಲೈಂಟ್ ಪರಿಷ್ಕರಣೆಯನ್ನು ಪಿನ್ ಮಾಡುತ್ತದೆ (`ProtocolVersion`, ಶೂನ್ಯವಾಗಬಹುದಾದ ರಚನಾತ್ಮಕ ಔಟ್‌ಪುಟ್, ಟಿಪ್ಪಣಿ ಹೊಂದಿದ ವಿಷಯ) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | ಪರಿಶೀಲಿಸದಿರುವುದು: Java ಕಾರ್ಡ್ ಆಧುನಿಕ ಕ್ಲೈಂಟ್ ಅನ್ನು ತೋರಿಸುತ್ತದೆ, ಆದರೆ ಸರ್ವರ್ ಮತ್ತು URL ಕ್ಲೈಂಟ್‌ಗಷ್ಟೇ ಪರೀಕ್ಷೆಗಳಿವೆ | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | ಉಲ್ಲೇಖ ಮಾತ್ರ |
| ಹಳೆಯ ಪೀರ್‌ಗೆ ಹಿಂತಿರುಗುವಿಕೆ, ಮೌನ ಡೌನ್‌ಗ್ರೇಡ್ ತಡೆ, ಬೆಂಬಲವಿಲ್ಲದಿರುವುದು ಮತ್ತು ವಿಫಲವಾಗಿರುವುದರ ವ್ಯತ್ಯಾಸ (ಪಾಠ 3.20) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), ದಿನಾಂಕಿತ ದೂರಸ್ಥ-ಸಾಕ್ಷ್ಯ ಪರಿಶೀಲನೆಗಳನ್ನೊಳಗೊಂಡ 25 ಪರೀಕ್ಷೆಗಳು | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` ಪ್ರಕರಣಗಳು; ಅನುಮತಿ ದೋಷವಿದ್ದರೂ ಡೌನ್‌ಗ್ರೇಡ್ ಆಗದಿರುವುದು ಮತ್ತು ಕೆಟ್ಟ `structuredContent` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 ಪರಿಶೀಲನೆಗಳು; SDK stdio `-32010` ಪ್ರೋಬ್ ದೋಷದಲ್ಲಿ ಹಿಂತಿರುಗುತ್ತದೆ, ಆದ್ದರಿಂದ ಲ್ಯಾಬ್ ರ್ಯಾಪರ್ ಅದನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`solution/java`](solution/java/README.md), SDK 2.2.0ರ ಆಧುನಿಕ APIಯಲ್ಲಿ 19 JUnit ಪರೀಕ್ಷೆಗಳು; ಸ್ವಯಂಚಾಲಿತ ಹಿಂತಿರುಗುವಿಕೆ ಇಲ್ಲ, ಆದ್ದರಿಂದ ಡೌನ್‌ಗ್ರೇಡ್ ಸ್ಪಷ್ಟ ಆಯ್ಕೆಯಾಗಿದೆ ಮತ್ತು ಕಟ್ಟುನಿಟ್ಟಿನ ಕ್ಲೈಂಟ್ ಸ್ಪಷ್ಟವಾಗಿ ವಿಫಲವಾಗುತ್ತದೆ | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`solution/rust`](solution/rust/README.md), 13 `cargo test` ಪ್ರಕರಣಗಳು; `Discover` ನಿರಾಕರಿಸುತ್ತದೆ `-32010`, `Auto` ಹಿಂತಿರುಗುತ್ತದೆ | ಉಲ್ಲೇಖ ಮಾತ್ರ |
| ಅಪ್‌ಸ್ಟ್ರೀಮ್ ಹೊಂದಾಣಿಕೆ, `0.2.0-alpha.12` ಇಲ್ಲಿ `c37eec8` | ಎರಡೂ ಪಾತ್ರಗಳಿಗಾಗಿ 32 ಕಡ್ಡಾಯ SDK ಕ್ಲೈಂಟ್ ಸನ್ನಿವೇಶಗಳು ಮತ್ತು ಋಣಾತ್ಮಕ ನಿಯಂತ್ರಣಗಳು ಇದರಲ್ಲಿವೆ; ಪರೀಕ್ಷಿಸಲಾಗಿದೆ [`conformance.yml`](../../../../.github/workflows/conformance.yml). ಉಲ್ಲೇಖ ಫಿಕ್ಚರ್ 37ರಲ್ಲಿ ತೇರ್ಗಡೆಯಾಗುತ್ತದೆ/ಆಧಾರವಿಲ್ಲದ 37 ಕಡ್ಡಾಯ ಸರ್ವರ್ ಸನ್ನಿವೇಶಗಳು. ಇದರಿಂದ 29 ಪರಿಶೀಲನೆಗಳನ್ನು ಲೇಬಲ್ ಆಗಿಯೇ ಉಳಿಸಿಕೊಂಡಿರುವ ಅಧಿಕೃತ basket ಸರ್ವರ್‌ಗೆ ಪ್ರಮಾಣೀಕರಣ ಸಿಗುವುದಿಲ್ಲ `not implemented in lesson scope`. [ಒಂದು ಕ್ಲೈಂಟ್ ಹಾರ್ನೆಸ್‌ನ ಮೋಕ್ ಸ್ಪಷ್ಟವಾಗಿ ಲೆಗಸಿಯಾಗಿದೆ](../../.github/conformance/README.md#sdk-client-and-negative-client) | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ: ವಿನ್ಯಾಸದ ಪ್ರಕಾರ ಒಂದೇ ಅಧಿಕೃತ ಭಾಷೆ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ: ವಿನ್ಯಾಸದ ಪ್ರಕಾರ ಒಂದೇ ಅಧಿಕೃತ ಭಾಷೆ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ: ವಿನ್ಯಾಸದ ಪ್ರಕಾರ ಒಂದೇ ಅಧಿಕೃತ ಭಾಷೆ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ: ವಿನ್ಯಾಸದ ಪ್ರಕಾರ ಒಂದೇ ಅಧಿಕೃತ ಭಾಷೆ | ಉಲ್ಲೇಖ ಮಾತ್ರ |

## ಪರಸ್ಪರ ಕ್ರಿಯೆಯ ಮಾದರಿಗಳು

| ವರ್ತನೆ | Python | TypeScript | C# | Java | Rust | Go (ಉಲ್ಲೇಖ) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, ಹೊಸ ವಿನಂತಿ ID, ಅಪಾರದರ್ಶಕವಾಗಿ ಬಂಧಿತ ಸ್ಥಿತಿ (M7) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: `npm test` ಚಲಿಸುತ್ತದೆ `18 test_protocol.py` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: `18 test_protocol.py` ಇದರ ವಿರುದ್ಧ `solution/dotnet` | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ: Java 3.18 ಮಾದರಿಯು URL-ಮೋಡ್ ಕ್ಲೈಂಟ್ ಮಾತ್ರ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ: Rust 3.18 ಮಾದರಿ ಇಲ್ಲ; [Rust ಕಾರ್ಡ್](cards/rust.md) MRTR-ಅರಿವಿನ ಪ್ರತಿಕ್ರಿಯೆ ಪ್ರಕಾರಗಳನ್ನು ಉಲ್ಲೇಖಿಸುತ್ತದೆ | ಉಲ್ಲೇಖ ಮಾತ್ರ |
| ಅಜ್ಞಾತ `resultType` ನಿರಾಕರಿಸಲಾಗುತ್ತದೆ; ಹಿಂದಿನ ಪೀರ್‌ಗಳಿಗೆ ಮಾತ್ರ ಇಲ್ಲದಿರುವುದೆಂದರೆ ಪೂರ್ಣವಾಗಿದೆ (M8) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) ಒಂದನ್ನು ಮರುಬರೆಯುತ್ತದೆ `resultType` | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ಉಲ್ಲೇಖ ಮಾತ್ರ |
| URL-ಮೋಡ್ elicitation: ನಿಖರ ಗಮ್ಯಸ್ಥಾನ, ಸಮ್ಮತಿ, ಮುಂಚಿತವಾಗಿ ಪಡೆಯದಿರುವುದು, ಫಲಿತಾಂಶಕ್ಕಾಗಿ ಮರುಪ್ರಯತ್ನ (m11) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ (ಕ್ಲೈಂಟ್ ಸಮಾನತೆ): `UrlClientTest` ಮತ್ತು `parity_check.py` | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ಉಲ್ಲೇಖ ಮಾತ್ರ |
| `subscriptions/listen`: ದೃಢೀಕರಿಸುವುದು, ಫಿಲ್ಟರ್ ಮಾಡುವುದು, ಮತ್ತೆ ಕೇಳಿಸಿಕೊಳ್ಳುವುದು, ಮರುಪ್ಲೇ ಇಲ್ಲ; ಕರೆ ಸ್ಟ್ರೀಮ್‌ನಲ್ಲಿ ಪ್ರಗತಿ (M4, M9) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ: ಸಂಕ್ಷಿಪ್ತ ವಿವರಣೆಯು TS ಅಥವಾ Python ಕೇಳುತ್ತದೆ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ಉಲ್ಲೇಖ ಮಾತ್ರ |
| ಅಧಿಕಾರೀಕರಣ ಸಂದರ್ಭಗಳಾದ್ಯಂತ ಖಾಸಗಿ ಕ್ಯಾಶ್; `listChanged` ಒಮ್ಮೆ ಅಮಾನ್ಯಗೊಳಿಸುತ್ತದೆ (m5) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ಉಲ್ಲೇಖ ಮಾತ್ರ |

## ವಿಸ್ತರಣೆಗಳು

| ವರ್ತನೆ | Python | TypeScript | C# | Java | Rust | Go (ಉಲ್ಲೇಖ) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (ಸ್ಥಿರ) ಪಠ್ಯ ಪರ್ಯಾಯದೊಂದಿಗೆ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ಉಲ್ಲೇಖ ಮಾತ್ರ |
| Tasks (ಬೀಟಾ): ಆಯ್ಕೆಮಾಡಿ ಸಕ್ರಿಯಗೊಳಿಸುವುದು, ಸ್ಥಿತಿಯನ್ನು ಕೇಳುವುದು, `tasks/update`, ರದ್ದುಗೊಳಿಸುವುದು, ಕರೆ ಮಾಡುವವರ ಬಂಧನ, ಮರುಪ್ರಾರಂಭ (M6) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) ಇದರೊಂದಿಗೆ `ModelContextProtocol.Extensions.Tasks` | ಬೆಂಬಲವಿಲ್ಲವೆಂದು ನಿರೀಕ್ಷಿಸಲಾಗಿದೆ: Java SDK 2.2.0ರ ಆಧುನಿಕ APIಯಲ್ಲಿ Tasks ಬೆಂಬಲವಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ಉಲ್ಲೇಖ ಮಾತ್ರ |
| ವಿಸ್ತರಣೆಯೊಂದಿಗೆ ಮತ್ತು ಇಲ್ಲದೆ ವಿಸ್ತರಣೆ ಮಾತುಕತೆ (m1) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: `SelfTest.cs` | ಬೆಂಬಲವಿಲ್ಲವೆಂದು ನಿರೀಕ್ಷಿಸಲಾಗಿದೆ: ಯಾವುದೇ Java ವಿಸ್ತರಣೆ ಪ್ರಯೋಗಗಳನ್ನು ನಡೆಸುವುದಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ಉಲ್ಲೇಖ ಮಾತ್ರ |
| ಈವೆಂಟ್‌ಗಳು (ಬೀಟಾ) ಐಚ್ಛಿಕ | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: `test_events.py` | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ಉಲ್ಲೇಖ ಮಾತ್ರ |
| ಎಂಟರ್‌ಪ್ರೈಸ್-ನಿರ್ವಹಿತ ಅಧಿಕೃತಗೊಳಿಸುವಿಕೆ ಮತ್ತು ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳು (ಸ್ಥಿರ) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), ಕೋರ್ ಒಪ್ಪಂದ ಮಾತ್ರ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ಉಲ್ಲೇಖ ಮಾತ್ರ |

## ಸಾರಿಗೆ, ಗೇಟ್‌ವೇ ಮತ್ತು ಅಧಿಕೃತಗೊಳಿಸುವಿಕೆ

| ವರ್ತನೆ | Python | TypeScript | C# | Java | Rust | Go (ಉಲ್ಲೇಖ) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` ಬಾಡಿಗೆ ಹೊಂದಿಕೆಯಾಗಬೇಕು; `400` ಇದರೊಂದಿಗೆ `-32020` (m4) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ಉಲ್ಲೇಖ ಮಾತ್ರ |
| ಪ್ರೊಜೆಕ್ಟ್ ಮಾಡಿದ ಹೆಡರ್‌ಗಳು ಎಂದಿಗೂ ಅಧಿಕೃತಗೊಳಿಸುವುದಿಲ್ಲ; ವ್ಯಾಪ್ತಿ ನಿರಾಕರಣೆ ಮತ್ತು ಹೆಚ್ಚುವರಿ ಪರಿಶೀಲನೆ | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: `test_gateway.py` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: `gateway.test.ts` | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ಉಲ್ಲೇಖ ಮಾತ್ರ |
| ಹಾಪ್‌ನಾದ್ಯಂತ W3C trace context (m2) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: `gateway.test.ts` | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ಉಲ್ಲೇಖ ಮಾತ್ರ |
| RFC 9207 `iss` ಟೋಕನ್ ವಿನಂತಿಗೂ ಮುನ್ನ ಪರಿಶೀಲನೆ (m7) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: `test_gateway.py` ಹೆಚ್ಚುವರಿ ಪರಿಶೀಲನೆ ಪರೀಕ್ಷೆಗಳು; `test_enterprise_auth.py` | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ಉಲ್ಲೇಖ ಮಾತ್ರ |
| ಮೊದಲು CIMD, ಹೊಂದಾಣಿಕೆಯ ಪರ್ಯಾಯವಾಗಿ DCR (D4, m8) | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: `test_enterprise_auth.py` ನೋಂದಣಿ ಪರೀಕ್ಷೆಗಳು | ಪರೀಕ್ಷಿಸಲಾಗಿದೆ: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ನಿರ್ಮಿಸಲಾಗಿಲ್ಲ | ಉಲ್ಲೇಖ ಮಾತ್ರ |

## ದೂರಸ್ಥ ಅವಲೋಕನಗಳು

ದಿನಾಂಕ **2026-12-05ರಂದು 01:47 UTC**, Python `mcp==2.3.0` ಸಾರ್ವಜನಿಕ Microsoft ಅನ್ನು ಅವಲೋಕಿಸಿತು
Learn ಎಂಡ್‌ಪಾಯಿಂಟ್. [ದಿನಾಂಕಿತ ಕ್ಯಾಪ್ಚರ್‌ಗಳು ಮತ್ತು ಮರುಉತ್ಪಾದನೆ](remote-observations/README.md)
ವಿಫಲವಾದ ಆಧುನಿಕ ಪ್ರೋಬ್ ಅನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಆಯ್ಕೆಮಾಡಿದ ಲೆಗಸಿ ಸಂಪರ್ಕದಿಂದ ಪ್ರತ್ಯೇಕಿಸುತ್ತವೆ.

| ದೂರಸ್ಥ ವರ್ತನೆ | ಸಾಕ್ಷ್ಯ ಮತ್ತು ಸ್ಥಿತಿ |
| --- | --- |
| ಜುಲೈ `server/discover` | ಬೆಂಬಲವಿಲ್ಲವೆಂದು ಅವಲೋಕಿಸಲಾಗಿದೆ: HTTP 200ನಲ್ಲಿ `-32601`ಇತ್ತು. ಕಟ್ಟುನಿಟ್ಟಿನ ಕ್ಲೈಂಟ್ ಡೌನ್‌ಗ್ರೇಡ್ ಅನ್ನು ನಿರಾಕರಿಸಿತು; ಜುಲೈ ಬೆಂಬಲವಿದೆ ಎಂದು ಸ್ಥಾಪಿಸಲಾಗಿಲ್ಲ. |
| ಲೆಗಸಿ ಆರಂಭೀಕರಣ ಮತ್ತು ಕ್ಯಾಟಲಾಗ್ ಪಟ್ಟಿ | ಅವಲೋಕಿಸಲಾಗಿದೆ: ಪ್ರತ್ಯೇಕ ಸಂಪರ್ಕವು ಮಾತುಕತೆ ನಡೆಸಿ **2025-06-18** ಮೂರು ಸಾರ್ವಜನಿಕ ಸಾಧನಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಿತು. ಯಾವುದೇ ಸಾಧನವನ್ನು ಕರೆಯಲಿಲ್ಲ. |
| ಅಧಿಕೃತಗೊಳಿಸುವಿಕೆ, ಚಂದಾದಾರಿಕೆಗಳು, ವಿಸ್ತರಣೆಗಳು ಮತ್ತು ಸಾಧನ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ | ಪರಿಶೀಲಿಸದಿರುವುದು: ಮೆಟಾಡೇಟಾ ಮಾತ್ರ; ಪ್ರಕಟಿಸಿದ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಪ್ರಯೋಗಿಸಲಿಲ್ಲ. |
| ಹೋಸ್ಟ್ ಮಾಡಿದ Foundry Toolbox ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳು | ಪರಿಶೀಲಿಸದಿರುವುದು: ಯಾವುದೇ ಪ್ರಾಜೆಕ್ಟ್ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅಥವಾ ರುಜುವಾತುಗಳನ್ನು ಬಳಸಿಲ್ಲ. [3.16](../16-foundry-toolbox/README.md) ಮತ್ತು [5.x Foundry toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) ತಮ್ಮ ಮಿತಿಗಳನ್ನು ಉಳಿಸಿಕೊಂಡಿವೆ; CIಯಲ್ಲಿ ಅವುಗಳ ಕ್ಲೈಂಟ್‌ಗಳು ಸ್ಥಳೀಯ ಫಿಕ್ಚರ್‌ಗಳನ್ನು ಬಳಸುತ್ತವೆ. |
| Inspector, VS Code ಮತ್ತು ಇತರ ಪರಸ್ಪರ ಕ್ರಿಯಾತ್ಮಕ ಹೋಸ್ಟ್‌ಗಳು | ಈ ಅವಲೋಕನದಿಂದ ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ: ಇದು ಆ ಹೋಸ್ಟ್‌ಗಳ ಬದಲಿಗೆ Python SDK ಕ್ಲೈಂಟ್ ಬಳಸುತ್ತದೆ. |

ಸ್ಥಳೀಯ `RemoteObservationTests` ಸಂಪರ್ಕಿಸದೆ ಈ ಕ್ಯಾಪ್ಚರ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ
Microsoft Learn, ಜುಲೈ ಬೆಂಬಲವನ್ನು ಸಾಬೀತುಪಡಿಸದ ನಕಾರಾತ್ಮಕ ಹೇಳಿಕೆಯನ್ನೂ ಒಳಗೊಂಡಂತೆ
ಬೆಂಬಲ. ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಎಂಡ್‌ಪಾಯಿಂಟ್ ತನ್ನ SDK ಅಥವಾ ಈ ಸ್ನ್ಯಾಪ್‌ಶಾಟ್‌ಗಳಿಂದ ಸ್ವತಂತ್ರವಾಗಿ ಬದಲಾಗಬಹುದು; ಒಂದು ಅವಲೋಕನವನ್ನು ಪ್ರೋಟೋಕಾಲ್‌ನ ಖಾತರಿಯೆಂದು ಪರಿಗಣಿಸಬೇಡಿ.
ಪ್ರೋಟೋಕಾಲ್‌ನ ಖಾತರಿಯೆಂದು ಪರಿಗಣಿಸಬೇಡಿ.

## ಈ ಪುಟವನ್ನು ಹೇಗೆ ನವೀಕರಿಸುವುದು

1. ಮಾದರಿ CI ನಡೆಸುವ ಪರೀಕ್ಷೆಯೊಂದಿಗೆ ಅಥವಾ ಸ್ಪಷ್ಟವಾಗಿ ತಿಳಿಸಿದ
   UNVERIFIED ಕಾರಣದೊಂದಿಗೆ ಮಾತ್ರ ಸೆಲ್ ಅನ್ನು ಸೇರಿಸಿ ಅಥವಾ ಬದಲಾಯಿಸಿ.
2. ನೀವು ಪರಿಶೀಲಿಸಿದ ದಿನಾಂಕ ಮತ್ತು SDK ಪಿನ್‌ಗಳನ್ನು ದಾಖಲಿಸಿ.
3. ಒಂದು SDK ಈ ಹಿಂದೆ ಇದ್ದ ವೈಶಿಷ್ಟ್ಯವನ್ನು ಸೇರಿಸಿದರೆ **ನಿರೀಕ್ಷಿತವಾಗಿ ಬೆಂಬಲಿತವಲ್ಲದ**, ಸೆಲ್ ಅನ್ನು ಬದಲಾಯಿಸಿ
   ಪರೀಕ್ಷೆ ಪಾಸಾದ ನಂತರ ಮಾತ್ರ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->