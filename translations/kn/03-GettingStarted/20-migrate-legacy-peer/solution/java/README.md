# Java ನಲ್ಲಿನ ಹಳೆಯ-ಪೀರ್ ಅಭ್ಯಾಸ

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಇದು ಪಾಠದ ಹಳೆಯ-ಪೀರ್ ಅಭ್ಯಾಸದ Java ಆವೃತ್ತಿ/ಆಧುನಿಕ-ಪೀರ್ ಅಭ್ಯಾಸ. ನೀವು
ಅಧಿಕೃತ
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ಅದೇ ಸ್ಥಿರಗೊಳಿಸಿದ ಪೀರ್‌ಗಳಿಗೆ ಸಂಪರ್ಕಿಸುತ್ತೀರಿ; ಅವನ್ನು [Python ಪರಿಹಾರ](../python/README.md) ಬಳಸುತ್ತದೆ,
ನಂತರ ಯಾವ ಪ್ರೋಟೋಕಾಲ್ ಪರಿಷ್ಕರಣೆ ಚಾಲನೆಯಾಯಿತು ಎಂಬುದನ್ನು wire ನಿಂದ ಸಾಬೀತುಪಡಿಸುತ್ತದೆ. ಇದು ಮೂಲ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಮಾತ್ರ ಒಳಗೊಂಡಿದೆ
Java ಗಾಗಿ extension ಅಭ್ಯಾಸಗಳಿಲ್ಲ.

Java SDK 2.2.0 ಸ್ವಯಂಚಾಲಿತ fallback ಹೊಂದಿಲ್ಲ. ಇದರ ಆಧುನಿಕ ಕ್ಲೈಂಟ್
(`io.modelcontextprotocol.modern.client`) 2026-07-28 ಮಾತ್ರ ಬಳಸುತ್ತದೆ ಮತ್ತು ಎಂದಿಗೂ
ಕಳುಹಿಸುವುದಿಲ್ಲ `initialize`. ಇದರ legacy ಕ್ಲೈಂಟ್ (`io.modelcontextprotocol.client`)
2025ರ ಪರಿಷ್ಕರಣೆಗಳನ್ನು ಬಳಸುತ್ತದೆ ಮತ್ತು ಯಾವಾಗಲೂ ಇದರಿಂದ ಆರಂಭಿಸುತ್ತದೆ `initialize`. ಇವೆರಡರಲ್ಲಿ ಯಾವುದೂ
ಇನ್ನೊಂದಕ್ಕೆ ಬದಲಾಗುವುದಿಲ್ಲ. ಆದ್ದರಿಂದ ಈ ಪರಿಹಾರವು downgrade ಅನ್ನು ಸ್ಪಷ್ಟವಾದ,
ಐಚ್ಛಿಕ ಆಯ್ಕೆಯನ್ನಾಗಿಸುತ್ತದೆ; 2026-07-28 ಅಗತ್ಯವಿರುವ ಕ್ಲೈಂಟ್
2025-11-25 ಅನ್ನು ಮೌನವಾಗಿ ಬಳಸುವ ಬದಲು ಹಳೆಯ ಪೀರ್‌ನಲ್ಲಿ ಸ್ಪಷ್ಟವಾಗಿ ವಿಫಲವಾಗುತ್ತದೆ ಎಂಬುದನ್ನು ಪರೀಕ್ಷೆಗಳು ತೋರಿಸುತ್ತವೆ.

ಮೊದಲು [ಪಾಠವನ್ನು](../../README.md) ಮತ್ತು
[Java migration card ಅನ್ನು](../../cards/java.md) ಓದಿ. ಈ
suite ಪರಿಶೀಲಿಸುವ ನಿಯಮಗಳನ್ನು ಅವು ವಿವರಿಸುತ್ತವೆ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

- Temurin JDK 25 (25.0.5.1+2 ಮೂಲಕ ಪರಿಶೀಲಿಸಲಾಗಿದೆ) ಮತ್ತು Maven 3.9.x (ಇದರೊಂದಿಗೆ ಪರಿಶೀಲಿಸಲಾಗಿದೆ
  3.9.11).
- ನಿಮ್ಮಲ್ಲಿ Python 3.10 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ ಇರಬೇಕು `PATH` ಹೀಗೆ `python`. ಪೀರ್‌ಗಳು ಕೇವಲ
  Python ಪ್ರಮಾಣಿತ ಲೈಬ್ರರಿಯನ್ನೇ ಬಳಸುತ್ತವೆ; ಆದ್ದರಿಂದ ಅವುಗಳಿಗಾಗಿ ನೀವು ಏನನ್ನೂ ಸ್ಥಾಪಿಸುವ ಅಗತ್ಯವಿಲ್ಲ. ನಿಮ್ಮ
  interpreter ಗೆ ಬೇರೆ ಹೆಸರು ಇದ್ದರೆ, `PYTHON` environment variable ಅನ್ನು ಹೊಂದಿಸಿ; ಉದಾಹರಣೆಗೆ,
  ಉದಾಹರಣೆ `$env:PYTHON = "python3"`.

ಪ್ರಾಜೆಕ್ಟ್ ಇದನ್ನು ನಿಗದಿಪಡಿಸಿದೆ `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
ಲಾಗ್‌ಗಳಿಗಾಗಿ 2.0.20 ಅನ್ನು, ಮತ್ತು JUnit 6.1.3 ಅನ್ನು.

## ಪರೀಕ್ಷೆಗಳನ್ನು ಚಲಾಯಿಸಿ

ಈ ಫೋಲ್ಡರ್‌ನಿಂದ:

```powershell
mvn -B -ntp verify
```

ನಿರೀಕ್ಷಿಸಿ `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` ಮತ್ತು
`BUILD SUCCESS` ಸುಮಾರು 20 ಸೆಕೆಂಡುಗಳಲ್ಲಿ. ಪ್ರತಿಯೊಂದು ಪರೀಕ್ಷೆಯೂ ತನ್ನದೇ ಆದ ಪೀರ್ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಪ್ರಾರಂಭಿಸಿ
ಪರೀಕ್ಷೆ ಮುಗಿದಾಗ ಅದನ್ನು ನಿಲ್ಲಿಸುತ್ತದೆ. ಒಂದೇ ಕ್ಲಾಸ್ ಚಲಾಯಿಸಲು, ಇದನ್ನು ಸೇರಿಸಿ
`-Dtest=SilentDowngradeTest`.

ಈ ಚಲಾವಣೆಯು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಕೆಲವು SDK ಲಾಗ್ ಸಾಲುಗಳನ್ನೂ ಮುದ್ರಿಸುತ್ತದೆ. ಇವು ನಿರೀಕ್ಷಿತವೇ:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: legacy ಪೀರ್ ಪ್ರೋಬ್‌ಗೆ ಈ ಉತ್ತರ ನೀಡಿತು `{}`.
- `Ignoring a malformed message from the server` ಮತ್ತು
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  ಮೊದಲು ಆಧುನಿಕ, ನಂತರ legacy transport ಕಂಡ garbage ಪೀರ್.
- `Tool call result validation failed`: legacy ಕ್ಲೈಂಟ್ ತಿರಸ್ಕರಿಸಿದೆ
  `--bad-output`.
- `MCP server process failed with code 1`: Windows ಈ ನಿರ್ಗಮನ ಕೋಡ್ ಅನ್ನು ವರದಿ ಮಾಡುತ್ತದೆ
  legacy ಕ್ಲೈಂಟ್ ಪೀರ್ ಅನ್ನು ನಿಲ್ಲಿಸಿದಾಗ.

## suite ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ

suite ನಲ್ಲಿ MCP ಸರ್ವರ್ ಇರುವುದಿಲ್ಲ. ಪರೀಕ್ಷೆಗಳು Python ಪೀರ್‌ಗಳನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತವೆ
ಇಲ್ಲಿಂದ `../python` ಬಳಸಿ `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| ಪೀರ್ | ವಿವರಣೆ |
| --- | --- |
| `auth_error_peer.py` | ಕಟ್ಟುನಿಟ್ಟಾದ 2026-07-28 stdio ಸರ್ವರ್. `get_forecast` ಇದಕ್ಕೆ ಅಗತ್ಯವಿದೆ `WEATHER_TOKEN=let-me-in`, ಇಲ್ಲವಾದರೆ ಇದು ಹಿಂತಿರುಗಿಸುತ್ತದೆ `-32010`. ಇದು ಉತ್ತರಿಸುತ್ತದೆ `initialize` ಇದರೊಂದಿಗೆ `-32022`. token ಇದ್ದರೆ, ಇದು ಆಧುನಿಕ ಪೀರ್. |
| `legacy_peer.py` | ಸ್ಥಿರಗೊಳಿಸಿದ 2025-11-25 stdio ಸರ್ವರ್. `--discover-error` ಇದು ಹೇಗೆ ಉತ್ತರಿಸಬೇಕೆಂದು ಆಯ್ಕೆಮಾಡುತ್ತದೆ `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, ಇಲ್ಲವಾದರೆ ಮೌನವಾಗಿರುತ್ತದೆ. |
| `broken_peer.py` | ಮೌನವಾಗಿರುವ ಅಥವಾ garbage ಬರೆಯುವ ನಿರ್ಜೀವ ಪೀರ್. |
| `http_peer.py` | ಸ್ಥಿರಗೊಳಿಸಿದ 2025-11-25 Streamable HTTP ಸರ್ವರ್, ಇದು `server/discover` 400, 401, ಅಥವಾ 403 ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. |
<!-- markdownlint-enable MD013 -->

ಇದರಲ್ಲಿನ ಕ್ಲಾಸ್‌ಗಳು `src/main/java/com/microsoft/mcp/sample/migration` ಪ್ರಯೋಗಾಲಯದ ಕೆಲಸವನ್ನು ಮಾಡುತ್ತವೆ:
ಪ್ರಯೋಗಾಲಯದ ಕೆಲಸ:

- `Negotiator` ಸಂಪರ್ಕ ನೀತಿಯನ್ನು ನಿರ್ಧರಿಸುತ್ತದೆ. ಇದು `server/discover`
  ಆಧುನಿಕ ಕ್ಲೈಂಟ್ ಮೂಲಕ ಪ್ರೋಬ್ ಮಾಡಿ, ಉತ್ತರದಿಂದ ಯುಗವನ್ನು ನಿರ್ಧರಿಸುತ್ತದೆ. ಇದು
  ಇದು true ಆಗಿದ್ದಾಗ ಮಾತ್ರ legacy ಕ್ಲೈಂಟ್‌ಗೆ `Options.allowLegacy()` ಮರಳುತ್ತದೆ.
  `Options.strict()` ಎಂದಿಗೂ fallback ಆಗುವುದಿಲ್ಲ.
- `RecordingTransport` ಮತ್ತು `RecordingLegacyTransport` SDK ಯ ಸ್ವಂತ
  transport ಗಳನ್ನು ಸುತ್ತುವರಿದು, ಪ್ರತಿಯೊಂದು JSON-RPC ಸಂದೇಶವನ್ನೂ ಒಂದೇ `WireTrace`.
- `RevisionProof.prove()` trace ನಿಂದ ಮಾತ್ರ ಯಾವ ಪರಿಷ್ಕರಣೆ ಚಾಲನೆಯಾಯಿತು ಎಂದು ನಿರ್ಧರಿಸುತ್ತದೆ.
  `requireModern()` ಎಸೆಯುತ್ತದೆ `SilentDowngrade` trace ನಲ್ಲಿ ಒಂದು
  ಯಶಸ್ವಿಯಾದ `server/discover` ಮತ್ತು ನಂತರದ ಪ್ರತಿಯೊಂದು ವಿನಂತಿಯಲ್ಲೂ `2026-07-28`
  ಇಲ್ಲದಿದ್ದರೆ `_meta`. ಇದನ್ನು CI ಪರಿಶೀಲನೆಯಾಗಿ ಬಳಸಿ.
- `Exercise.tryTool()` ಮತ್ತು `tryResources()` ಒಂದು `Outcome`:
  `unsupported` ಪೀರ್ ಸಾಮರ್ಥ್ಯವನ್ನು ಜಾಹೀರಾತು ಮಾಡದಿದ್ದಾಗ ಅಥವಾ tool ಪಟ್ಟಿಮಾಡದಿದ್ದಾಗ
  (ಏನನ್ನೂ ಕಳುಹಿಸಲಾಗುವುದಿಲ್ಲ), `failed` ವಿನಂತಿ ಕಳುಹಿಸಲ್ಪಟ್ಟು ವಿಫಲವಾದಾಗ, ಅಥವಾ `ok`.
- `NegotiationException` ನೀತಿಯ ಪ್ರತಿಯೊಂದು ಫಲಿತಾಂಶಕ್ಕೂ ಒಂದು ಉಪವರ್ಗವನ್ನು ಹೊಂದಿದೆ:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, ಮತ್ತು `SilentDowngrade`. ಪರೀಕ್ಷೆಗಳು ಕೇವಲ
  ಏನೋ ವಿಫಲವಾಯಿತು ಎಂಬುದನ್ನಲ್ಲ, ಅದರ ಪ್ರಕಾರವನ್ನೇ ಪರಿಶೀಲಿಸುತ್ತವೆ.

### wire ದಾಖಲಾಗುವ ವಿಧಾನ

ಎರಡೂ SDK ಕ್ಲೈಂಟ್‌ಗಳು ನೀವು ನಿರ್ಮಿಸಿ ಒದಗಿಸುವ transport ಅನ್ನು ಸ್ವೀಕರಿಸುತ್ತವೆ. ಆಧುನಿಕ
`McpClientTransport` ಒಂದೇ ವಿಧಾನವನ್ನು ಹೊಂದಿದೆ, `exchange()`ಆದ್ದರಿಂದ `RecordingTransport`
ವಿನಂತಿಯನ್ನು ನಿಜವಾದ transport ಗೆ ನೀಡುವ ಮೊದಲು ಪ್ರತಿಯೊಂದು ವಿನಂತಿಯನ್ನೂ ದಾಖಲಿಸುತ್ತದೆ, ಮತ್ತು
ಹಿಂತಿರುಗಿ ಬರುವ ಪ್ರತಿಯೊಂದು ಸಂದೇಶವನ್ನೂ ದಾಖಲಿಸುತ್ತದೆ. `RecordingLegacyTransport` ಇದೇ ಕೆಲಸವನ್ನು
legacy ಕ್ಲೈಂಟ್‌ನ `sendMessage()` ಮತ್ತು `connect()` ವಿಧಾನಗಳಿಗೂ ಮಾಡುತ್ತದೆ.

ಕ್ಲೈಂಟ್ ಕಳುಹಿಸುವ ಪ್ರತಿಯೊಂದು ಸಂದೇಶವೂ wrapper ಮೂಲಕ ಹಾದುಹೋಗುತ್ತದೆ; ಆದ್ದರಿಂದ ಕಳುಹಿಸಿದ
ವಿಧಾನಗಳ ಪಟ್ಟಿಯು ಸಂಪೂರ್ಣವಾಗಿದೆ. ಕ್ಲೈಂಟ್ ನಿಖರವಾಗಿ ಇವುಗಳನ್ನು ಕಳುಹಿಸಿದೆ ಎಂದು ಪರೀಕ್ಷೆ ಪರಿಶೀಲಿಸಿದಾಗ
`server/discover`, `tools/list`, ಮತ್ತು `tools/call`, ಯಾವುದೇ
`initialize` ಕಳುಹಿಸಲ್ಪಟ್ಟಿಲ್ಲ ಎಂಬುದು ಸಾಬೀತಾಗುತ್ತದೆ. ಪೀರ್ ಸಹಕರಿಸಬೇಕಾಗಿಲ್ಲ.

## ಪ್ರತಿಯೊಂದು ಪರೀಕ್ಷೆ ಏನನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ

ಪರೀಕ್ಷೆಗಳ ಹೆಸರುಗಳನ್ನು ಹೀಗೆ ತೋರಿಸಲಾಗಿದೆ `Class.method`. ಪ್ರತಿಯೊಂದು ಕ್ಲಾಸ್ Python ಕ್ಲಾಸ್‌ಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ
ಇದರಲ್ಲಿರುವ [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) ಹೆಸರು ಕೊನೆಯಲ್ಲಿ
`Tests` ಬದಲು `Test`ಎಂದು ಮುಗಿಯುತ್ತದೆ. ಉದಾಹರಣೆಗೆ, `StdioCompatibilityTest` ಇದಕ್ಕೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| ಪರೀಕ್ಷೆ | ಇದು ಸಾಬೀತುಪಡಿಸುವುದು | ನಿಯಮ |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | ಆಧುನಿಕ ಪೀರ್ ವಿರುದ್ಧ, ಕಟ್ಟುನಿಟ್ಟಾದ ಕ್ಲೈಂಟ್ ಮಾತುಕತೆ ನಡೆಸುವುದು `2026-07-28`. ಕ್ಲೈಂಟ್ ನಿಖರವಾಗಿ ಇದನ್ನೇ ಕಳುಹಿಸುತ್ತದೆ `server/discover`, `tools/list`, `tools/call`, ಆದ್ದರಿಂದ ಯಾವುದೇ `initialize`. `structuredContent` ಇದಕ್ಕೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ `outputSchema`, ಮತ್ತು `requireModern()` ಯಶಸ್ವಿಯಾಗುತ್ತದೆ. | ಎರಡೂ ಯುಗಗಳನ್ನು ಬೆಂಬಲಿಸುವ ಕ್ಲೈಂಟ್ "**ಮಾಡಬೇಕು** ಇದರಿಂದ ಪ್ರೋಬ್ ಮಾಡಲು `server/discover` ಬೇರೆ ಯಾವುದೇ ವಿನಂತಿ ಕಳುಹಿಸುವ ಮೊದಲು" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | ಒಂದು `-32022` ಇದನ್ನು ಪಟ್ಟಿ ಮಾಡುವ `2026-07-28` SDK ಅನ್ನು ಮರುಪ್ರಯತ್ನಿಸಲು ಮಾಡುತ್ತದೆ `server/discover` ಒಮ್ಮೆ. ಫಲಿತಾಂಶವು ಆಧುನಿಕವಾಗಿರುತ್ತದೆ; legacy ಅನುಮತಿಸಲ್ಪಟ್ಟಿದ್ದರೂ fallback ಆಗುವುದಿಲ್ಲ. Stub transport ಬಳಸುತ್ತದೆ. | "ಕ್ಲೈಂಟ್ **ಮಾಡಬೇಕು** ಇದರಿಂದ ಪರಸ್ಪರ ಬೆಂಬಲಿತ ಆವೃತ್ತಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ `supported` ಪಟ್ಟಿ ಮತ್ತು ವಿನಂತಿಯನ್ನು ಮರುಪ್ರಯತ್ನಿಸಬೇಕು" ([ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | ಒಂದು `-32022` ಕೇವಲ ಇದನ್ನೇ ಪಟ್ಟಿ ಮಾಡುವ `2099-01-01` ಎಸೆಯುತ್ತದೆ `NoMutualVersion`, legacy ಅನುಮತಿಸಲ್ಪಟ್ಟಿದ್ದರೂ. Stub ಬಳಸುತ್ತದೆ. | ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ: "ಹೊಂದಾಣಿಕೆಯ ಆವೃತ್ತಿ ಇಲ್ಲದಿದ್ದರೆ, ಬಳಕೆದಾರರಿಗೆ ದೋಷವನ್ನು ತೋರಿಸಬೇಕು"; stdio: " **ಮಾಡಬೇಡಿ** ಇದಕ್ಕೆ fallback ಆಗಬೇಡಿ `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` ಮತ್ತು `-32021` ಎಸೆಯುತ್ತದೆ `ModernPeer`. Stub ಬಳಸುತ್ತದೆ. | "ಗುರುತಿಸಲಾದ ಆಧುನಿಕ JSON-RPC ದೋಷ ... ಆಧುನಿಕ ಸರ್ವರ್ ಅನ್ನು ಗುರುತಿಸುತ್ತದೆ" ([ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, ಮತ್ತು `{}` ಎಲ್ಲವೂ fallback ಆಗುವುದು `initialize` ಇಲ್ಲಿ `2025-11-25` legacy ಅನುಮತಿಸಲ್ಪಟ್ಟಾಗ. Trace `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, ಮತ್ತು `requireModern()` ಅದನ್ನು ಹೀಗೆ ತಿರಸ್ಕರಿಸುತ್ತದೆ `legacy`. | "fallback **ಮಾಡಬಾರದು** ಒಂದೇ ನಿರ್ದಿಷ್ಟ ದೋಷ ಕೋಡ್‌ಗೆ ಅವಲಂಬಿತವಾಗಿರಬಾರದು" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | 1-ಸೆಕೆಂಡ್ ಪ್ರೋಬ್ ಸಮಯ ಮಿತಿಯೊಳಗೆ ಉತ್ತರ ಬರದಿದ್ದರೆ, ಅನುಮತಿಸಿದಾಗ fallback ಆಗುತ್ತದೆ. ಕಟ್ಟುನಿಟ್ಟಾದ ಕ್ಲೈಂಟ್ ಎಸೆಯುವುದು `DowngradeRefused` ("ಸರ್ವರ್‌ಗೆ/1 ಸೆಕೆಂಡಿನಲ್ಲಿ ಪತ್ತೆಹಚ್ಚುವ ಉತ್ತರ ಬಂದಿಲ್ಲ") ಬದಲಿಗೆ. | "ಸಮಂಜಸವಾದ ಸಮಯ ಮಿತಿಯೊಳಗೆ ಪ್ರತಿಕ್ರಿಯಿಸುವುದಿಲ್ಲ: ಸರ್ವರ್ legacy ಆಗಿದೆ" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | ಮೌನವಾಗಿರುವ ಅಥವಾ garbage ಪೀರ್ ಎಸೆಯುವುದು `PeerUnavailable` 7 ಸೆಕೆಂಡುಗಳೊಳಗೆ, fallback ಆದ ನಂತರವೂ. Trace ಹಾಗೆಯೇ ಉಳಿಯುತ್ತದೆ `unproven`. | ಅಭ್ಯಾಸ: ಪ್ರತಿಯೊಂದು ಕಾಯುವಿಕೆಯಿಗೂ ಮಿತಿ ನಿಗದಿಪಡಿಸಿ |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | ಇದಕ್ಕೆ ವಿರುದ್ಧವಾದ ಕಟ್ಟುನಿಟ್ಟಾದ ಕ್ಲೈಂಟ್ `legacy_peer` (`-32601` ಮತ್ತು `-32000`) ಎಸೆಯುತ್ತದೆ `DowngradeRefused` "ಸರ್ವರ್ ಎಂಬ ಸಂದೇಶದೊಂದಿಗೆ/ಪತ್ತೆಹಚ್ಚುವಿಕೆ -32601 ದೋಷದೊಂದಿಗೆ ವಿಫಲವಾಯಿತು (ವಿಧಾನ ಕಂಡುಬಂದಿಲ್ಲ). ಪೀರ್ 2025-11-25 ಸರ್ವರ್ ಆಗಿರಬಹುದು; ಆದರೆ ಈ ಕ್ಲೈಂಟ್‌ಗೆ 2026-07-28 ಅಗತ್ಯವಿದೆ ಮತ್ತು initialize ಮಾಡಲು fallback ಆಗುವುದಿಲ್ಲ." ಕೇವಲ `server/discover` ಹೊರಗೆ ಕಳುಹಿಸಲ್ಪಟ್ಟಿತು. | legacy ಸರ್ವರ್ ವಿರುದ್ಧ ಆಧುನಿಕ ಕ್ಲೈಂಟ್: "stdio ಯಲ್ಲಿ, ಕ್ಲೈಂಟ್‌ಗಳು **ಮಾಡಬೇಕು** ಕಳುಹಿಸಲು `server/discover` ಮೊದಲು, ನಿರ್ಧಿಷ್ಟವಾಗಿ ವಿಫಲವಾಗಲು; ನಂತರ ಕ್ಲೈಂಟ್ ಬಳಕೆದಾರರಿಗೆ ಕ್ರಮ ಕೈಗೊಳ್ಳಬಹುದಾದ ದೋಷವನ್ನು ತೋರಿಸುತ್ತದೆ" ([ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | ಪ್ರೋಬ್ ಇಲ್ಲದ ಸರಳ ಆಧುನಿಕ ಕ್ಲೈಂಟ್ ಕಳುಹಿಸುತ್ತದೆ `tools/call` ಇದಕ್ಕೆ `legacy_peer`. ಪೀರ್ ಅದನ್ನು 2025ರ ನಿಯಮಗಳ ಪ್ರಕಾರ ಚಲಾಯಿಸುತ್ತದೆ; SDK ಯಾವುದೇ ದೋಷವಿಲ್ಲದೆ ಮುನ್ಸೂಚನೆಯನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಕೇವಲ `requireModern()` ಇದನ್ನು ಗಮನಿಸುತ್ತದೆ: "trace ನಲ್ಲಿ ಸಾಬೀತಾಗದ ಸ್ಥಿತಿ ಕಾಣಿಸುತ್ತದೆ: ವಿನಂತಿಗಳಿಗೆ ಉತ್ತರ ಬಂದಿದೆ, ಆದರೆ ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಅಥವಾ ಪತ್ತೆಹಚ್ಚುವಿಕೆ ಯಾವುದೂ ಯಶಸ್ವಿಯಾಗಿಲ್ಲ". | "ಪ್ರೋಬ್ ಮಾಡುವುದು ಇನ್ನೂ **ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ**: ಕೆಲವು legacy ಸರ್ವರ್‌ಗಳು ... ಯುಗ ಸ್ಪಷ್ಟವಲ್ಲದ ವಿಧಾನವನ್ನು ಸಂಸ್ಕರಿಸಬಹುದು (ಉದಾಹರಣೆಗೆ `tools/call`) legacy ಅರ್ಥವ್ಯವಸ್ಥೆಯಡಿಯಲ್ಲಿ" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK ಯ legacy ಕ್ಲೈಂಟ್ ಕಳುಹಿಸುತ್ತದೆ `initialize` ಮತ್ತು `notifications/initialized` ಮತ್ತು ಇದನ್ನು ಪಡೆಯುತ್ತದೆ `2025-11-25`. ಆ ಪ್ಯಾಕೇಜ್ ಆಯ್ಕೆಮಾಡಿದಾಗ ಮಾತ್ರ 2025 ಬಳಕೆಯಾಗುತ್ತದೆ. `requireModern()` ಇನ್ನೂ trace ಅನ್ನು ಹೀಗೆ ತಿರಸ್ಕರಿಸುತ್ತದೆ `legacy`. | ಅಭ್ಯಾಸ: downgrade ಅನ್ನು ಸ್ಪಷ್ಟವಾದ ಆಯ್ಕೆಯಾಗಿಸಿ |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | ಎರಡೂ `server/discover` ಮತ್ತು `initialize` ಯಶಸ್ವಿಯಾದ trace ಇದನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ `conflict`, ಮತ್ತು `requireModern()` ಅದನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ. | ಅಭ್ಯಾಸ: ಪ್ರಯೋಗಾಲಯದ trace ಪರಿಶೀಲಕ |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` ಪ್ರೋಬ್‌ನಲ್ಲಿ (`--guard-discover`) ಎಸೆಯುತ್ತದೆ `PermissionDenied`, legacy ಅನುಮತಿಸಲ್ಪಟ್ಟಿದ್ದರೂ. | ನಿರ್ದಿಷ್ಟತೆಯ ಅಕ್ಷರಶಃ ನಿಯಮದಿಂದ ಪ್ರಯೋಗಾಲಯವು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಬೇರೆ ನಡೆದುಕೊಳ್ಳುತ್ತದೆ; ನೋಡಿ [ಯಾವಾಗ fallback ಆಗಬೇಕೆಂದು ನಿರ್ಧರಿಸಿ](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | token ಇಲ್ಲದಿದ್ದರೆ, ಯುಗವು ಆಧುನಿಕವಾಗಿಯೇ ಉಳಿಯುತ್ತದೆ ಮತ್ತು `get_forecast` ಇದೆ `failed` "JSON-RPC ದೋಷ -32010: ಅನುಮತಿ ನಿರಾಕರಿಸಲಾಗಿದೆ: ಇದನ್ನು ಹೊಂದಿಸಿ" ಎಂಬ ಸಂದೇಶದೊಂದಿಗೆ WEATHER_TOKEN". `requireModern()` ಇನ್ನೂ ಯಶಸ್ವಿಯಾಗುತ್ತದೆ. | ಅಭ್ಯಾಸ: ರುಜುವಾತುಗಳನ್ನು ಸರಿಪಡಿಸಿ, ಎಂದಿಗೂ downgrade ಮಾಡಬೇಡಿ |
| `PermissionTest.http401And403NeverTriggerDowngrade` | ಪ್ರೋಬ್‌ನಲ್ಲಿನ HTTP 401 ಮತ್ತು 403 ಎಸೆಯುವುದು `PermissionDenied`, ಮತ್ತು ಕೇವಲ `server/discover` ಹೊರಗೆ ಕಳುಹಿಸಲ್ಪಟ್ಟಿತು. SDK ಯ `McpHttpStatusException` ಇದನ್ನು ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ `WWW-Authenticate` ಸವಾಲು (`resource_metadata=` ಅಥವಾ `insufficient_scope`). | ಅಭ್ಯಾಸ: 401 ಮತ್ತು 403 ಇವುಗಳಿಂದ ಬರುತ್ತವೆ [ಅಧಿಕಾರ ಪರಿಶೀಲನೆಯಿಂದ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), ಆವೃತ್ತಿ ನಿರ್ವಹಣೆಯಿಂದಲ್ಲ |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | ಖಾಲಿ 400 ಪ್ರತಿಕ್ರಿಯೆಯಿಂದ ಕಟ್ಟುನಿಟ್ಟಿನ ಕ್ಲೈಂಟ್ ದೋಷ ಎಸೆಯುತ್ತದೆ `DowngradeRefused`. ಲೆಗಸಿ ಅನುಮತಿಸಿದಾಗ, ಲೆಗಸಿ HTTP ಕ್ಲೈಂಟ್ ಅದೇ URL ನಲ್ಲಿ ಫಾಲ್‌ಬ್ಯಾಕ್ ಆಗುತ್ತದೆ, ಮತ್ತು `get_forecast` ಯಾವುದೇ ರುಜುವಾತುಗಳಿಲ್ಲದೆಯೇ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ. ಅದಕ್ಕಾಗಿಯೇ ಫಾಲ್‌ಬ್ಯಾಕ್ ಅನ್ನು ಆಯ್ಕೆಯಾಗಿ ಇಡಲಾಗಿದೆ. | " `400 Bad Request`ನಲ್ಲಿ, ಕ್ಲೈಂಟ್ **ಮಾಡಬೇಕು** ಫಾಲ್‌ಬ್ಯಾಕ್ ಆಗುವ ಮೊದಲು ಪ್ರತಿಕ್ರಿಯೆಯ ಬಾಡಿಯನ್ನು ಪರಿಶೀಲಿಸಬೇಕು"; "ಬಾಡಿ ಖಾಲಿಯಾಗಿದ್ದರೆ ಅಥವಾ ಗುರುತಿಸಲಾದ ಆಧುನಿಕ JSON-RPC ದೋಷವಾಗಿರದಿದ್ದರೆ, ಇದಕ್ಕೆ ಫಾಲ್‌ಬ್ಯಾಕ್ ಆಗಬೇಕು `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | ಮಾನ್ಯವಾದದ್ದು `structuredContent` ಆಗಿದೆ `ok` ಎರಡೂ ಯುಗಗಳಲ್ಲಿ. | "ಸರ್ವರ್‌ಗಳು **ಕಡ್ಡಾಯವಾಗಿ** ಈ ಸ್ಕೀಮಾಗೆ ಹೊಂದುವ ರಚನಾತ್ಮಕ ಫಲಿತಾಂಶಗಳನ್ನು ಒದಗಿಸಬೇಕು" ([ಉಪಕರಣಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | ಇದರೊಂದಿಗೆ `--bad-output`, ಆಧುನಿಕ ಕ್ಲೈಂಟ್ ಕೆಟ್ಟ ವಿಷಯವನ್ನು ಪರಿಶೀಲಿಸದೆ ಹಿಂದಿರುಗಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ `Exercise` ಅದನ್ನು ಮೌಲ್ಯೀಕರಿಸಿ ವರದಿ ಮಾಡುತ್ತದೆ `failed` ("ಅಮಾನ್ಯ ರಚನಾತ್ಮಕ ವಿಷಯ: ..."). ಲೆಗಸಿ ಕ್ಲೈಂಟ್ ಅದನ್ನು ತಾನೇ ತಿರಸ್ಕರಿಸುತ್ತದೆ ("ಉಪಕರಣ ಕರೆ ಫಲಿತಾಂಶದ ಮೌಲ್ಯೀಕರಣ ವಿಫಲವಾಗಿದೆ"). ಕೆಟ್ಟ ವಿಷಯವು ವೈರ್‌ನಲ್ಲಿದೆ; ಆದ್ದರಿಂದ ಉಪಕರಣ ಚಾಲನೆಯಾಗಿದೆ. | "ಕ್ಲೈಂಟ್‌ಗಳು **ಮಾಡಬೇಕು** ಈ ಸ್ಕೀಮಾದ ವಿರುದ್ಧ ರಚನಾತ್ಮಕ ಫಲಿತಾಂಶಗಳನ್ನು ಮೌಲ್ಯೀಕರಿಸಬೇಕು" (ಉಪಕರಣಗಳು) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | ಎರಡೂ ಯುಗಗಳಲ್ಲಿ, `resources` ಮತ್ತು `get_alerts` ಉಪಕರಣವು `unsupported`ಆಗಿವೆ. ಸಂಪರ್ಕಿಸಿದ ನಂತರ ಕಳುಹಿಸಲಾದ ಏಕೈಕ ವಿನಂತಿ `tools/list`ಅಲ್ಲ; `resources/list` ಅಥವಾ `tools/call` ಹೊರಗೆ ಕಳುಹಿಸಲಾಗುವುದಿಲ್ಲ. | ಅಭ್ಯಾಸ: ಬೆಂಬಲವಿಲ್ಲದ ಮತ್ತು ವಿಫಲವಾದವುಗಳಿಗೆ ಬೇರೆಬೇರೆ ಪರಿಹಾರಗಳ ಅಗತ್ಯವಿದೆ; ನೋಡಿ [ಬೆಂಬಲವಿಲ್ಲದ್ದು ಎಂದರೆ ವಿಫಲವಾದದ್ದು ಅಲ್ಲ](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | ಇಲ್ಲಿನ ಪ್ರತಿಲೇಖನಗಳ ಕುರಿತು Java ಟ್ರೇಸ್ ಗಾರ್ಡ್, Python ಒಂದಕ್ಕೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ `../python/traces`: `before` ಆಗಿದೆ `legacy` ನಲ್ಲಿ `2025-11-25`, `after` ಯಶಸ್ವಿಯಾಗುತ್ತದೆ `requireModern()` ಯಾವುದೂ ಇಲ್ಲದೆ `initialize`, ಮತ್ತು `fallback` ಆಗಿದೆ `legacy` ನಂತರ `-32601` ಪರಿಶೀಲನಾ ಪ್ರತಿಕ್ರಿಯೆ. | ಅಭ್ಯಾಸ: ಪ್ರತಿಯೊಂದು ಭಾಷೆಯನ್ನು ಒಂದೇ ಪ್ರತಿಲೇಖನದ ವಿರುದ್ಧ ಪರಿಶೀಲಿಸಿ |
<!-- markdownlint-enable MD013 -->

## ಗಮನಿಸಿದ SDK ವರ್ತನೆ

ಇವು 2026-12-05 ರಂದು Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 ಮತ್ತು Windows ನಲ್ಲಿ Python 3.13.14 ಬಳಸಿ ನಡೆಸಿದ ಪರೀಕ್ಷಾ ಕಾರ್ಯಾಚರಣೆಗಳಿಂದ ಬಂದವು.

- **ಸ್ವಯಂಚಾಲಿತ ಫಾಲ್‌ಬ್ಯಾಕ್ ಇಲ್ಲ.** ಆಧುನಿಕ ಕ್ಲೈಂಟ್ ಎಂದಿಗೂ ಕಳುಹಿಸುವುದಿಲ್ಲ `initialize`, ಮತ್ತು
  ನೀವು ಅದರ ಆವೃತ್ತಿಗಳ ಪಟ್ಟಿಯನ್ನು ಬದಲಾಯಿಸಲು ಸಾಧ್ಯವಿಲ್ಲ: `protocolVersions()` ಬಿಲ್ಡರ್ ವಿಧಾನವು
  ಪ್ಯಾಕೇಜ್-ಖಾಸಗಿ (`McpClient.java` L165), ಮತ್ತು ಪಟ್ಟಿಯ ಪೂರ್ವನಿಯೋಜಿತ ಮೌಲ್ಯ
  `[2026-07-28]` (L91)ಆಗಿದೆ. ಲೆಗಸಿ ಕ್ಲೈಂಟ್ ಯಾವಾಗಲೂ ಕಳುಹಿಸುತ್ತದೆ `initialize`. ಎರಡೂ ಯುಗಗಳನ್ನು
  ಬೆಂಬಲಿಸಲು, ನಿಮ್ಮ ಕೋಡ್ ಕ್ಲೈಂಟ್ ಅನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ; ಹಾಗೆಯೇ `Negotiator` ಮಾಡುತ್ತದೆ.
- **ಸ್ವಯಂಚಾಲಿತ ಪರೀಕ್ಷಣೆ ಇಲ್ಲ.** ಆಧುನಿಕ ಕ್ಲೈಂಟ್ ಅನ್ನು ಕರೆಯುತ್ತದೆ `server/discover` ಇದನ್ನು ನೀವು ಕರೆಯುವಾಗ ಮಾತ್ರ
  ನೀವು ಕರೆಯುತ್ತೀರಿ `discover()`. ಅದು ಇಲ್ಲದೆ, ಹಳೆಯ ಪೀರ್‌ಗೆ ಮಾಡಿದ ಕರೆ
  ಯಾವುದೇ ಸೂಚನೆಯಿಲ್ಲದೆ ಯಶಸ್ವಿಯಾಗಬಹುದು; ಇದನ್ನು `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` ತೋರಿಸುತ್ತದೆ.
- **ಇಲ್ಲದಿರುವ `resultType` ಎಂದು ಪರಿಗಣಿಸಲಾಗುತ್ತದೆ `complete`.** 2025ರ ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿ
  `resultType`ಇಲ್ಲ, ಮತ್ತು ಆಧುನಿಕ ಕ್ಲೈಂಟ್ ಅದನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ. ಇದನ್ನು
  [ಪಾಠ 18ರ Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  ಅದೇ ಕೊರತೆಯನ್ನು ವಿವರಿಸುತ್ತದೆ.
- **ಒಂದು `{}` ಪ್ರತಿಕ್ರಿಯೆಯು ಹೀಗೆ ಡಿಕೋಡ್ ಆಗುತ್ತದೆ `DiscoverResult`.** SDK ಪೂರ್ವನಿಯೋಜಿತ ಮೌಲ್ಯಗಳನ್ನು ತುಂಬುತ್ತದೆ
  ಮತ್ತು ಎಚ್ಚರಿಕೆಯನ್ನು ದಾಖಲಿಸುತ್ತದೆ. `Negotiator` ಕಚ್ಚಾ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ
  `supportedVersions`, ಆದ್ದರಿಂದ `{}` ಲೆಗಸಿ ಎಂದು ಪರಿಗಣಿಸಲಾಗುತ್ತದೆ.
- **ಆಧುನಿಕ ಕ್ಲೈಂಟ್ ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ `outputSchema`.** `Exercise` ಮೌಲ್ಯೀಕರಿಸುತ್ತದೆ
  `structuredContent` SDKಯದೇ ಆದ `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **ಲೆಗಸಿ ಕ್ಲೈಂಟ್ ಪರಿಶೀಲಿಸುತ್ತದೆ `outputSchema`** ನೀವು ಸಕ್ರಿಯಗೊಳಿಸಿದಾಗ
  `enableCallToolSchemaCaching(true)`. ನಂತರ ಅದು ದೋಷ ಎಸೆಯುತ್ತದೆ
  `IllegalArgumentException` ("ಉಪಕರಣ ಕರೆ ಫಲಿತಾಂಶದ ಮೌಲ್ಯೀಕರಣ ವಿಫಲವಾಗಿದೆ"). ಇದರೊಂದಿಗೆ
  ಕ್ಯಾಶಿಂಗ್ ಸಕ್ರಿಯವಾಗಿದ್ದಾಗ, ಅದು ಇದನ್ನೂ ಕಳುಹಿಸುತ್ತದೆ `tools/list` ಒಳಗೆ `initialize()`, ಅದಕ್ಕಾಗಿಯೇ
  ಫಾಲ್‌ಬ್ಯಾಕ್ ಟ್ರೇಸ್ ಇದರೊಂದಿಗೆ ಕೊನೆಗೊಳ್ಳುತ್ತದೆ `tools/list`.
- **`-32022` ಒಮ್ಮೆ ಮರುಪ್ರಯತ್ನಿಸಲಾಗುತ್ತದೆ** ಕ್ಲೈಂಟ್‌ನ ಆವೃತ್ತಿಗಳಲ್ಲಿ ಮೊದಲನೆಯದನ್ನು ಬಳಸಿ; ಅದರ
  ಪಟ್ಟಿಯಲ್ಲಿ ದೋಷದ `supported` ಮೌಲ್ಯವಿದೆ. ಇಲ್ಲದಿದ್ದರೆ ಕ್ಲೈಂಟ್ ದೋಷ ಎಸೆಯುತ್ತದೆ
  `McpException`. `-32021` ಇದು ಹೀಗೆ ಬರುತ್ತದೆ `McpMissingClientCapabilityException`,
  ಇದರ ಉಪವರ್ಗವಾಗಿ `McpException`.
- **HTTP ದೋಷಗಳು ತಮ್ಮ ವಿವರಗಳನ್ನು ಉಳಿಸಿಕೊಳ್ಳುತ್ತವೆ.** `McpHttpStatusException` ಹೊಂದಿದೆ
  `statusCode()`, `headers()`, ಮತ್ತು `body()`, ಆದ್ದರಿಂದ ನೀವು
  `WWW-Authenticate` ಚಾಲೆಂಜ್ ಅನ್ನು ಓದಿ ದೃಢೀಕರಣ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಪ್ರಾರಂಭಿಸಬಹುದು.
- **ಆಧುನಿಕ stdio ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ JSON-RPC ಅಲ್ಲದ ಸಾಲುಗಳನ್ನು ಕೈಬಿಡುತ್ತದೆ**, ಆದ್ದರಿಂದ
  ಕಸ ಪೀರ್ ಮೌನವಾಗಿರುವಂತೆ ಕಾಣುತ್ತದೆ: ಪ್ರೋಬ್ ಇದರೊಂದಿಗೆ ಕೊನೆಗೊಳ್ಳುತ್ತದೆ
  `McpTimeoutException`.
- **stdio ಫಾಲ್‌ಬ್ಯಾಕ್ ಪೀರ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸುತ್ತದೆ.** ಎರಡು ಕ್ಲೈಂಟ್‌ಗಳು ಒಂದೇ
  ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಅನ್ನು ಹಂಚಿಕೊಳ್ಳುವುದಿಲ್ಲ; ಆದ್ದರಿಂದ ಲೆಗಸಿ ಕ್ಲೈಂಟ್ ಹೊಸ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ. HTTP ಮೂಲಕ ಅದು
  URL ಅನ್ನು ಮರುಬಳಕೆ ಮಾಡುತ್ತದೆ.

## ನಿರೀಕ್ಷಿತ ಬೆಂಬಲವಿಲ್ಲದವುಗಳು

ಇವು Java SDK 2.2.0 ಒದಗಿಸದ ಸಂಗತಿಗಳು. ಪರೀಕ್ಷೆಗಳು ಇವುಗಳನ್ನು
ವಿಫಲತೆಗಳೆಂದು ಅಲ್ಲ, ನಿರೀಕ್ಷಿತವೆಂದು ಪರಿಗಣಿಸುತ್ತವೆ:

- **ಸ್ವಯಂಚಾಲಿತ ದ್ವಿ-ಯುಗದ ಮೋಡ್.** Python‌ನ `mode="auto"` ಮತ್ತು TypeScript‌ನ
  `versionNegotiation: { mode: 'auto' }` ಗಳಿಗೆ Java ಸಮಾನವಾದುದು ಇಲ್ಲ;
  ಸಾಕ್ಷ್ಯವು ಇಲ್ಲಿದೆ [ಗಮನಿಸಿದ SDK ವರ್ತನೆ](#observed-sdk-behavior). ಆದ್ದರಿಂದ
  Python‌ನ `test_sdk_auto_mode_downgrades_on_a_bare_401` ಗೆ Javaಯಲ್ಲಿ
  ಸಮಾನವಾದುದಿಲ್ಲ: ಕೆಳಮಟ್ಟಕ್ಕೆ ಇಳಿಯುವ ಸ್ವಯಂಚಾಲಿತ ಮೋಡ್ ಇಲ್ಲ.
- **ಆಧುನಿಕ ಕ್ಲೈಂಟ್‌ನಲ್ಲಿ ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿಯನ್ನು ಆಯ್ಕೆಮಾಡುವುದು.**
- **ಆಧುನಿಕ ಕ್ಲೈಂಟ್‌ನಲ್ಲಿ ಔಟ್‌ಪುಟ್-ಸ್ಕೀಮಾ ಮೌಲ್ಯೀಕರಣ.** `Exercise` ಇದನ್ನು ಮಾಡುತ್ತದೆ.
- **ಇಲ್ಲದಿರುವುದನ್ನು ತಿರಸ್ಕರಿಸುವುದು `resultType`.** ಡಿಕೋಡ್ ಮಾಡಿದ ಫಲಿತಾಂಶವು
  ಕ್ಷೇತ್ರವೇ ಇಲ್ಲದಿತ್ತೇ ಎಂಬುದನ್ನು ತಿಳಿಸುವುದಿಲ್ಲ; ಆದ್ದರಿಂದ ಟ್ರೇಸ್ ಗಾರ್ಡ್ ಮಾತ್ರ ಪರಿಶೀಲನೆಯಾಗಿದೆ.
- **ಟಾಸ್ಕ್‌ಗಳು ಸೇರಿದಂತೆ ವಿಸ್ತರಣೆಗಳು.** ಇದನ್ನು ನೋಡಿ
  [ಕಾರ್ಡ್](../../cards/java.md#tier-and-extensions).

## ಅಧಿಕೃತ SDK, LangChain4j ಅಲ್ಲ

ಈ ಸೂಟ್ ಬಳಸುವುದು `io.modelcontextprotocol.sdk:mcp`, ಅಧಿಕೃತ Java SDK ಅನ್ನು
ಇಲ್ಲಿನ [SDK ಪಟ್ಟಿಯಲ್ಲಿ](https://modelcontextprotocol.io/docs/sdk). LangChain4j
ಅಧಿಕೃತ MCP SDK ಅಲ್ಲ; ಹಾಗೆಯೇ LangChain4j ಮಾದರಿಯು 2026-07-28ರ ಅನುಸರಣೆಯನ್ನು ತೋರಿಸುವುದಿಲ್ಲ.
Spring AI 2.1.0 ಅಧಿಕೃತ SDKಯನ್ನು ಆಧರಿಸಿದೆ, ಆದರೆ ನೀವು
ಹೊಂದಿಸದಿದ್ದರೆ ಅದು ಲೆಗಸಿ ಪ್ರೋಟೋಕಾಲ್‌ನಲ್ಲೇ ಇರುತ್ತದೆ `protocol: MODERN`; ನೋಡಿ
[ಕಾರ್ಡ್](../../cards/java.md#choose-the-library).

## ಪರಿಶೀಲಿಸದಿರುವುದು

- **ಮಾದರಿ CI.** ಫೋಲ್ಡರ್ ಅನ್ನು ಇಲ್ಲಿ ನೋಂದಾಯಿಸಲಾಗಿದೆ `.github/samples.json`, ಮತ್ತು
  `python .github/scripts/samples_ci.py --run` ಸ್ಥಳೀಯವಾಗಿ ಯಶಸ್ವಿಯಾಯಿತು (19 ಪರೀಕ್ಷೆಗಳು).
  ಇದು ಇನ್ನೂ GitHub Actions ನಲ್ಲಿ ಚಾಲನೆಯಾಗಿಲ್ಲ. ಪೀರ್‌ಗಳನ್ನು ಪ್ರಾರಂಭಿಸಲು Maven ಜಾಬ್‌ಗೆ
  ರನ್ನರ್‌ನಲ್ಲಿ Python ಅಗತ್ಯವಿದೆ.
- **macOS ಮತ್ತು Linux.** Windows ಮಾತ್ರ ಪರೀಕ್ಷಿಸಲಾಗಿದೆ. ಪೀರ್‌ಗಳು ಮತ್ತು ಸಮಯ ಮಿತಿಗಳು OS ಮೇಲೆ
  ಅವಲಂಬಿತವಾಗಿಲ್ಲ, ಆದರೆ ಲಾಗ್ ಸಾಲುಗಳು ಬದಲಾಗಬಹುದು.
- **Spring AI `protocol: MODERN`.** ಈ ಸೂಟ್ SDKಯನ್ನು ನೇರವಾಗಿ ಬಳಸುತ್ತದೆ.
- **`-32022`, `-32020`, ಮತ್ತು `-32021` ನೈಜ ಪೀರ್‌ನಿಂದ.** ಯಾವುದೂ ಅವುಗಳನ್ನು ಕಳುಹಿಸುವುದಿಲ್ಲ
  ; ಆದ್ದರಿಂದ ಈ ಪರೀಕ್ಷೆಗಳು ಸ್ಟಬ್ ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಬಳಸುತ್ತವೆ.
- **HTTP 5xx, 405, 3xx ಮತ್ತು HTTP ಸಮಯ ಮಿತಿಗಳನ್ನು.** `Negotiator` ಇವುಗಳನ್ನು
  ಸ್ಥಗಿತ (`PeerUnavailable`)ಎಂದು ಪರಿಗಣಿಸುತ್ತದೆ, ಆದರೆ ಯಾವುದೇ ಸ್ಥಿರ ಪೀರ್ ಅವುಗಳನ್ನು ಕಳುಹಿಸುವುದಿಲ್ಲ; ಆದ್ದರಿಂದ ಯಾವುದೇ ಪರೀಕ್ಷೆಯೂ
  ಅವುಗಳನ್ನು ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ.
- **ಟ್ರೇಸ್‌ನಲ್ಲಿರುವ ಕಸದ ಸಾಲು.** ಆಧುನಿಕ stdio ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಅದನ್ನು ಕೈಬಿಡುತ್ತದೆ
  ಇದನ್ನು `RecordingTransport` ನೋಡುವ ಮೊದಲು; ಆದ್ದರಿಂದ ಟ್ರೇಸ್ ಅದನ್ನು ತೋರಿಸಲಾರದು.
- **`modern_peer.py`.** ಇದಕ್ಕೆ Python SDK ಅಗತ್ಯವಿದೆ. ಈ ಸೂಟ್ ಬಳಸುವುದು
  ಪ್ರಮಾಣಿತ-ಲೈಬ್ರರಿಯ `auth_error_peer.py` ಅನ್ನು, ಟೋಕನ್ ಅನ್ನು ಆಧುನಿಕ ಪೀರ್ ಆಗಿ ಬಳಸುತ್ತದೆ; ಆದ್ದರಿಂದ
  Python ಗಾಗಿ ಏನನ್ನೂ ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಬೇಕಿಲ್ಲ.
- **Python‌ನ ಇತರ ಪರಿಶೀಲನೆಗಳು.** `RegistrationTests` Python ಸರ್ವರ್‌ನ
  `x-mcp-header` ನೋಂದಣಿಯನ್ನು ಪರಿಶೀಲಿಸುತ್ತವೆ, ಮತ್ತು
  `test_fresh_captures_match_the_committed_traces` ಪ್ರತಿಲೇಖನಗಳನ್ನು ಮರು-ರೆಕಾರ್ಡ್ ಮಾಡುತ್ತವೆ
  Python SDK ಬಳಸಿ. ಈ ಸೂಟ್ ಕ್ಲೈಂಟ್-ಮಾತ್ರವಾಗಿದ್ದು, ಇವೆರಡೂ ಇಲ್ಲ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->