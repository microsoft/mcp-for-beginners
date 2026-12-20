# Java ವಲಸೆ ಕಾರ್ಡ್

> ಈ ಪಾಠದ ಗುರಿ [MCP ವಿವರಣೆ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Java MCP ಪೀರ್ ಅನ್ನು 2025-11-25 ಪರಿಷ್ಕರಣೆಯಿಂದ
2026-07-28ಕ್ಕೆ ಸ್ಥಳಾಂತರಿಸಲು ಈ ಕಾರ್ಡ್ ಬಳಸಿ. ಇದು ಕೋರ್ ವೈಶಿಷ್ಟ್ಯಗಳ ಸಮಾನತೆಯನ್ನು ಮಾತ್ರ ಒಳಗೊಂಡಿದೆ; ವಿಸ್ತರಣೆಗಳ ಕುರಿತ ಅಭ್ಯಾಸಗಳಿಲ್ಲ.

## ಲೈಬ್ರರಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ

- **ಅಧಿಕೃತ SDK.** MCP Java SDK 2.2.0 ಬಳಸಿ (`io.modelcontextprotocol.sdk:mcp`).
  2026-07-28 API ಇದರಲ್ಲಿದೆ `io.modelcontextprotocol.modern.server` (ಪ್ರವೇಶ
  ಬಿಂದು `McpServer`) ಮತ್ತು `io.modelcontextprotocol.modern.client` (ಪ್ರವೇಶ ಬಿಂದು
  `McpClient`)ನಲ್ಲಿ. ಹಳೆಯ `io.modelcontextprotocol.server` ಮತ್ತು
  `io.modelcontextprotocol.client` ಪ್ಯಾಕೇಜ್‌ಗಳು ಬದಲಾಗಿಲ್ಲ ಮತ್ತು ಇನ್ನೂ
  ಹಳೆಯ ಪರಿಷ್ಕರಣೆಗಳನ್ನು ಬಳಸುತ್ತವೆ. ಪ್ಯಾಕೇಜ್ ಆಯ್ಕೆ ಮಾಡುವ ಮೂಲಕ ಪ್ರೋಟೋಕಾಲ್ ಆಯ್ಕೆಮಾಡುತ್ತೀರಿ. ನೋಡಿ
  [2.2.0 ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳು](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  ಮತ್ತು
  [ಆಧುನಿಕ ಸರ್ವರ್ ಮಾರ್ಗದರ್ಶಿ](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** ಆಧುನಿಕ ಪ್ರೋಟೋಕಾಲ್ ಅನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಆಯ್ಕೆಮಾಡಿ. ಈ ಸೆಟ್ಟಿಂಗ್ ಇಲ್ಲದಿದ್ದರೆ, ಸರ್ವರ್ ಅಥವಾ ಸಂಪರ್ಕವು ಹಳೆಯ ಪ್ರೋಟೋಕಾಲ್‌ನಲ್ಲೇ ಇರುತ್ತದೆ:
  ಸೆಟ್ಟಿಂಗ್ ಇಲ್ಲದಿದ್ದರೆ, ಸರ್ವರ್ ಅಥವಾ ಸಂಪರ್ಕವು ಹಳೆಯ ಪ್ರೋಟೋಕಾಲ್‌ನಲ್ಲೇ ಇರುತ್ತದೆ:
  - ಸರ್ವರ್: `spring.ai.mcp.server.protocol=MODERN`. ನೋಡಿ
    [MCP 2026-07-28 (“ಆಧುನಿಕ”) ಸರ್ವರ್‌ಗಳು](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - ಕ್ಲೈಂಟ್: ಇದನ್ನು ಹೊಂದಿಸಿ `protocol: MODERN` ಪ್ರತಿ
    `spring.ai.mcp.client.streamable-http.connections.<name>` ಪ್ರವೇಶದಲ್ಲೂ. ನೋಡಿ
    [MCP 2026-07-28 (“ಆಧುನಿಕ”) ಸಂಪರ್ಕಗಳು](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** ಅಧಿಕೃತ MCP SDK ಅಲ್ಲ. ಇದರ
  [SDK ಪಟ್ಟಿ](https://modelcontextprotocol.io/docs/sdk) Java ಗಾಗಿ
  `modelcontextprotocol/java-sdk` ಎಂದು ಉಲ್ಲೇಖಿಸುತ್ತದೆ. LangChain4j ಮಾದರಿಯು
  2026-07-28 ಅನುಸರಣೆಯನ್ನು ತೋರಿಸುವುದಿಲ್ಲ.

## ಹಳೆಯ ಸ್ಥಿತಿರಹಿತ ಪ್ರೋಟೋಕಾಲ್ ಜುಲೈ ತಿಂಗಳ ಸ್ಥಿತಿರಹಿತ ಪ್ರೋಟೋಕಾಲ್ ಅಲ್ಲ

SDKಯ ಹಳೆಯ ಸ್ಥಿತಿರಹಿತ ಸರ್ವರ್ (`McpStatelessSyncServer` ಇದರೊಂದಿಗೆ
`HttpServletStatelessServerTransport`) 2025-11-25 ಮತ್ತು ಅದಕ್ಕೂ ಹಿಂದಿನ ಪರಿಷ್ಕರಣೆಗಳನ್ನು ಬಳಸುತ್ತದೆ
ಪರಿಷ್ಕರಣೆಗಳು. ಸೆಷನ್‌ಗಳಿಲ್ಲದೆ ಅದನ್ನು ಚಲಾಯಿಸಿದರೂ ಅದು 2026-07-28 ಸರ್ವರ್ ಆಗುವುದಿಲ್ಲ.
ಹೊಸ ಪ್ರೋಟೋಕಾಲ್ ಅನ್ನು ಅದರದೇ ಪ್ಯಾಕೇಜ್‌ನಲ್ಲಿ ಇರಿಸಿರುವುದಾಗಿ 2.2.0 ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳು ಹೇಳುತ್ತವೆ, “ಈ
‘ಆಧುನಿಕ, ಸ್ಥಿತಿರಹಿತ’ ಪ್ರೋಟೋಕಾಲ್ ಅನ್ನು ‘ಹಳೆಯ, ಸ್ಥಿತಿರಹಿತ’
ಅನುಷ್ಠಾನದಿಂದ ಪ್ರತ್ಯೇಕಿಸಲು”.

## ಏನು ಬದಲಾಗುತ್ತದೆ

- ಇಲ್ಲ `initialize` ಹ್ಯಾಂಡ್‌ಶೇಕ್. ಆಧುನಿಕ ಸರ್ವರ್ `initialize`
  ಬೆಂಬಲಿಸದ ಆವೃತ್ತಿಯ ದೋಷದೊಂದಿಗೆ ತಿರಸ್ಕರಿಸುತ್ತದೆ. ಕ್ಲೈಂಟ್‌ಗಳು ಕರೆಮಾಡುತ್ತವೆ `server/discover`, ಅಥವಾ ನೇರವಾಗಿ
  ವಿನಂತಿಯನ್ನು ಕಳುಹಿಸುತ್ತವೆ.
- ಪ್ರತಿ ವಿನಂತಿಯಲ್ಲೂ ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿ, ಕ್ಲೈಂಟ್ ಸಾಮರ್ಥ್ಯಗಳು ಮತ್ತು ಕ್ಲೈಂಟ್
  ಮಾಹಿತಿ ಇರುತ್ತದೆ `_meta`. ಎನ್‌ವಲಪ್ ಇಲ್ಲದಿದ್ದರೆ Invalid Params (`-32602`)ದೋಷ ಬರುತ್ತದೆ, ಮತ್ತು
  ಬೆಂಬಲಿಸದ ಆವೃತ್ತಿಯಿದ್ದರೆ `-32022`.
- ಇಲ್ಲ `Mcp-Session-Id` ಹೆಡರ್. ಸ್ಥಿತಿಯು ಸರ್ವರ್ ನೀಡಿದ ಹ್ಯಾಂಡಲ್‌ಗಳಲ್ಲಿ ಇರುತ್ತದೆ
  ಅವು ಕರೆಮಾಡುವವರಿಗೆ ಬದ್ಧವಾಗಿರುತ್ತವೆ.
- HTTP ಕ್ಲೈಂಟ್‌ಗಳು ಕಳುಹಿಸುತ್ತವೆ `Mcp-Method` ಮತ್ತು `Mcp-Name`, ಮತ್ತು ಸರ್ವರ್ ಅವುಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ
  ಬಾಡಿಯ ವಿರುದ್ಧ (`-32020` ಹೊಂದಿಕೆಯಾಗದಿದ್ದರೆ).
- ಸರ್ವರ್ ಆರಂಭಿಸುವ ವಿನಂತಿಗಳ ಬದಲಿಗೆ ಹಲವು ಸುತ್ತುಗಳ ವಿನಂತಿಗಳಿರುತ್ತವೆ: ಸರ್ವರ್ ಫಲಿತಾಂಶವನ್ನು ಹೀಗೆ ಹಿಂದಿರುಗಿಸುತ್ತದೆ
  ಇದರೊಂದಿಗೆ `resultType: "input_required"`. Roots,
  ಸ್ಯಾಂಪ್ಲಿಂಗ್ ಮತ್ತು ಲಾಗಿಂಗ್ ಅನ್ನು
  [ಅಸಮ್ಮತಿಸಲಾಗಿದೆ](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  ನೋಡಿ
  [ಬದಲಾವಣೆಗಳ ದಾಖಲೆ](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## ಶ್ರೇಣಿ ಮತ್ತು ವಿಸ್ತರಣೆಗಳು

Java, [SDK ಪಟ್ಟಿಯಲ್ಲಿ](https://modelcontextprotocol.io/docs/sdk).
SDK [ಶ್ರೇಣಿಗಳ ಪುಟ](https://modelcontextprotocol.io/community/sdk-tiers) ಹೀಗೆ ಹೇಳುತ್ತದೆ
ಶ್ರೇಣಿ 2 SDKಗಳು “ಸಕ್ರಿಯವಾಗಿ ನಿರ್ವಹಿಸಲ್ಪಡುತ್ತವೆ ಮತ್ತು ಸಂಪೂರ್ಣ ವಿವರಣೆಗೆ ಬೆಂಬಲ ನೀಡುವತ್ತ ಕೆಲಸ ಮಾಡುತ್ತಿವೆ”.
ಶ್ರೇಣಿಯು ವಿಸ್ತರಣೆಗಳ ಬೆಂಬಲವನ್ನು ಎಂದಿಗೂ ಖಚಿತಪಡಿಸುವುದಿಲ್ಲ: ಅದೇ ಪುಟದಲ್ಲಿ
Tasks ನಂತಹ ಪ್ರೋಟೋಕಾಲ್ ವಿಸ್ತರಣೆಗಳು “ಯಾವುದೇ ಶ್ರೇಣಿಗೆ ಕಡ್ಡಾಯವಲ್ಲ” ಎಂದು ಹೇಳಲಾಗಿದೆ. Java SDK
2.2.0, Tasks ಅನ್ನು “ಇನ್ನೂ ಬೆಂಬಲಿತವಾಗಿಲ್ಲ” ಎಂದು ಇದರ
[ಸರ್ವರ್](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
ಅಡಿಯಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ ಮತ್ತು “Tasks ಸೇರಿದಂತೆ ವಿಸ್ತರಣೆಗಳು” ಎಂದು ಇದರ
[ಕ್ಲೈಂಟ್](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
ಅಡಿಯಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ. ಈ ಕಾರ್ಡ್ ಆಧರಿಸಿ Java ವಿಸ್ತರಣೆಗಳಿಗೆ ಬೆಂಬಲವಿದೆ ಎಂದು ಹೇಳಬೇಡಿ.

## ಸಮಾನತೆಯ ಪರಿಶೀಲನೆ ನಡೆಸಿ

ಇದರ Java ಪೋರ್ಟ್
[ಸ್ಥಿತಿರಹಿತ ಕೋರ್ ಪಾಠವು](../../17-stateless-core/solution/java/README.md) ಚಲಾಯಿಸುತ್ತದೆ
Python, TypeScript ಮತ್ತು C ಪರಿಹಾರಗಳಲ್ಲಿರುವ ಅದೇ ಭಾಷಾ-ತಟಸ್ಥ ಪರೀಕ್ಷೆಗಳನ್ನು# ಪರಿಹಾರಗಳು.
Temurin JDK 25.0.5.1+2, Maven 3.9.x ಮತ್ತು Python 3.13.17 ಬಳಸಿ. ಇಲ್ಲಿಂದ
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

ನಿರೀಕ್ಷಿತ ಫಲಿತಾಂಶ:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **ಪ್ರೋಟೋಕಾಲ್ ಪರೀಕ್ಷೆ:** `Ran 5 tests` ಮತ್ತು `OK`.
- **ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ ಪರೀಕ್ಷೆ:** `Ran 1 test` ಮತ್ತು `OK`. ಪರೀಕ್ಷೆಯು ಹಂಚಿಕೊಂಡ ವೈರ್ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್‌ನ ಎಲ್ಲಾ ಒಂಬತ್ತು ಹಂತಗಳನ್ನು ಮರುಚಲಾಯಿಸುತ್ತದೆ
  .

ಈ ಪರಿಶೀಲನೆಗಳು ಅನ್ವೇಷಣೆ, ಪ್ರತಿ ವಿನಂತಿಯ ಎನ್‌ವಲಪ್ ಮತ್ತು ಆವೃತ್ತಿ ದೋಷಗಳು,
ನಿಗದಿತ ಟೂಲ್ ಕ್ರಮದೊಂದಿಗೆ ಕ್ಯಾಶ್ ಸೂಚನೆಗಳು, ಹಾಗೆಯೇ ಎರಡು ಪ್ರತಿರೂಪಗಳಾದ್ಯಂತ
ಕರೆಮಾಡುವವರಿಗೆ ಬದ್ಧವಾಗಿರುವ ಹ್ಯಾಂಡಲ್ ಅನ್ನು ಒಳಗೊಂಡಿವೆ. ಇವು ಹಲವು ಸುತ್ತುಗಳ ವಿನಂತಿಗಳು,
`subscriptions/listen`, ಸಂಪನ್ಮೂಲಗಳು ಅಥವಾ ಯಾವುದೇ ವಿಸ್ತರಣೆಯನ್ನು ಒಳಗೊಂಡಿಲ್ಲ.

## ಹಳೆಯ ಪೀರ್ ಅಭ್ಯಾಸ ನಡೆಸಿ

ಇದು [Java ಹಳೆಯ-ಪೀರ್ ಅಭ್ಯಾಸ](../solution/java/README.md) SDK 2.2.0ರ ಆಧುನಿಕ ಮತ್ತು ಹಳೆಯ ಕ್ಲೈಂಟ್‌ಗಳನ್ನು
Python ಪರಿಹಾರದಲ್ಲಿರುವ ಅದೇ ಸ್ಥಿರಗೊಳಿಸಿದ Python ಪೀರ್‌ಗಳಿಗೆ ಸಂಪರ್ಕಿಸಿ, ವೈರ್ ಸಂವಹನವನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. ಅದೇ JDK ಮತ್ತು Maven, ಹಾಗೆಯೇ Python 3.10 ಅಥವಾ
ಅದಕ್ಕಿಂತ ಹೊಸ ಆವೃತ್ತಿಯನ್ನು ಬಳಸಿ. ಕೆಳಗಿನಿಂದ
ಆವೃತ್ತಿಯನ್ನು ಬಳಸಿ `python`ಆರಂಭಿಸಿ
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

ನಿರೀಕ್ಷಿತ ಫಲಿತಾಂಶ `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. ಪರೀಕ್ಷೆಗಳು
SDK 2.2.0 ಕುರಿತು ಇದನ್ನು ಗಮನಿಸಿದವು:

- **ಸ್ವಯಂಚಾಲಿತ ಪರ್ಯಾಯ ಕ್ರಮವಿಲ್ಲ.** ಆಧುನಿಕ ಕ್ಲೈಂಟ್ ಎಂದಿಗೂ ಕಳುಹಿಸುವುದಿಲ್ಲ
  `initialize`, ಮತ್ತು ಹಳೆಯ ಕ್ಲೈಂಟ್ ಯಾವಾಗಲೂ ಕಳುಹಿಸುತ್ತದೆ. ಪ್ಯಾಕೇಜ್ ಆಯ್ಕೆ ಮಾಡುವುದು ಯುಗವನ್ನು ಆಯ್ಕೆಮಾಡಿದಂತೆಯೇ; ಆದ್ದರಿಂದ ನೀವು ಆಯ್ಕೆ ಮಾಡಿದಾಗ ಮಾತ್ರ ಪರಿಹಾರವು ಪರ್ಯಾಯ ಕ್ರಮಕ್ಕೆ ಹೋಗುತ್ತದೆ.
  ಆಯ್ಕೆ ಮಾಡಿದಾಗ ಮಾತ್ರ ಪರಿಹಾರವು ಪರ್ಯಾಯ ಕ್ರಮಕ್ಕೆ ಹೋಗುತ್ತದೆ.
- **ಆಧುನಿಕ ಕ್ಲೈಂಟ್ ಸ್ವತಃ ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ.** ಮೊದಲು `discover()` ಕರೆಮಾಡಿ.
  ಇದಿಲ್ಲದೆ, `tools/call` 2025-11-25 ಪೀರ್‌ಗೆ ಮಾಡಿದಾಗ ಯಾವುದೇ ದೋಷವಿಲ್ಲದೆ ಯಶಸ್ವಿಯಾಗುತ್ತದೆ,
  ಏಕೆಂದರೆ ಕ್ಲೈಂಟ್ ಇಲ್ಲದಿರುವುದನ್ನು `resultType` ಪೂರ್ಣಗೊಂಡಿದೆ ಎಂದು ಪರಿಗಣಿಸುತ್ತದೆ. ಇದನ್ನು ಪತ್ತೆಹಚ್ಚುವುದು ಟ್ರೇಸ್
  ಗಾರ್ಡ್ ಮಾತ್ರ.
- **ಆಧುನಿಕ ಕ್ಲೈಂಟ್ ಇದನ್ನು ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ `structuredContent`** ಇದರ ವಿರುದ್ಧ
  `outputSchema`. ಪರಿಹಾರವು SDKಯ
  `JsonSchemaValidator`ಬಳಸಿ ಪರಿಶೀಲಿಸುತ್ತದೆ. ಹಳೆಯ ಕ್ಲೈಂಟ್ ನೀವು ಕರೆಮಾಡಿದಾಗ ಮಾತ್ರ ಪರಿಶೀಲಿಸುತ್ತದೆ
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 ಮತ್ತು 403 ಸ್ಥಿತಿಗಳು ಹೀಗೆ ಬರುತ್ತವೆ `McpHttpStatusException`** ಸ್ಥಿತಿಯೊಂದಿಗೆ,
  ಹೆಡರ್‌ಗಳು ಮತ್ತು ಬಾಡಿಯೊಂದಿಗೆ; ಹೀಗಾಗಿ `WWW-Authenticate` ಚಾಲೆಂಜ್ ಉಳಿಯುತ್ತದೆ. ಈ
  ಪರಿಹಾರವು ಎಂದಿಗೂ ಕಳುಹಿಸುವುದಿಲ್ಲ `initialize` ಅವುಗಳ ನಂತರ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->