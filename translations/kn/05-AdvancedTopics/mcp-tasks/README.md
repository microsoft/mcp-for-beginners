# Tasks ವಿಸ್ತರಣೆ: promise ಬದಲಿಗೆ task ಅನ್ನು ಹಿಂತಿರುಗಿಸಿ

ಈ ಪಾಠವು ಗುರಿಯಾಗಿಸಿಕೊಂಡಿರುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಕೆಲವು tool ಕರೆಗಳು ಕ್ಲೈಂಟ್ ಕಾಯಬೇಕಾದ ಸಮಯಕ್ಕಿಂತ ಹೆಚ್ಚು ಸಮಯ ತೆಗೆದುಕೊಳ್ಳುತ್ತವೆ. Tasks
ವಿಸ್ತರಣೆಯೊಂದಿಗೆ, ಸರ್ವರ್ ಒಂದು `tools/call` ಬದಲಿಗೆ task handle‌ನೊಂದಿಗೆ ಉತ್ತರಿಸಬಹುದು
ಫಲಿತಾಂಶ. ನಿಮ್ಮ ಕ್ಲೈಂಟ್ ಆ handle ಅನ್ನು ಉಳಿಸಿ, ಸಂಪರ್ಕ ಕಡಿತಗೊಳಿಸಿ, ನಂತರ ಮತ್ತೆ ಕೇಳುತ್ತದೆ.
ಅದು ಮರುಪ್ರಾರಂಭವಾದ ಮೇಲೂ ಕೇಳಬಹುದು.

ಒಂದು task ಅನ್ನು ಕೋಟ್‌ಗಳನ್ನು ಒಪ್ಪಿಸುವಾಗ ಸಿಗುವ ಚೀಟಿಯಂತೆ ಕಲ್ಪಿಸಿಕೊಳ್ಳಿ. ನೀವು ಕೋಟ್‌ಗಳನ್ನು ಒಪ್ಪಿಸಿ, ಕೌಂಟರ್ ಬಳಿ ಕಾಯುವ ಬದಲಿಗೆ
ಚೀಟಿಯನ್ನು ಪಡೆಯುತ್ತೀರಿ. ನೀವು ಹೊರಗೆ ಹೋಗಿ, ಚೀಟಿಯೊಂದಿಗೆ ಮಾತ್ರ ಹಿಂದಿರುಗಿ,
ನಿಮ್ಮ ಕೋಟ್ ಸಿದ್ಧವಾಗಿದೆಯೇ ಎಂದು ಕೇಳಬಹುದು. ಆದರೆ ಆ ಚೀಟಿ ಕೋಟ್ ನಿಮ್ಮದೇ ಎಂದು ಸಾಬೀತುಪಡಿಸುವುದಿಲ್ಲ,
ಆದ್ದರಿಂದ ಸಿಬ್ಬಂದಿ ನೀವು ಯಾರೆಂದು ಇನ್ನೂ ಪರಿಶೀಲಿಸುತ್ತಾರೆ.

> [!IMPORTANT]
> Tasks ಒಂದು ಅಧಿಕೃತ MCP **ವಿಸ್ತರಣೆ**, ಇದು ಕೋರ್ ಪ್ರೋಟೋಕಾಲ್‌ನ ಭಾಗವಲ್ಲ. ಈ
> [ವಿಸ್ತರಣೆಗಳ ಅವಲೋಕನ](https://modelcontextprotocol.io/extensions/overview)
> ಅದನ್ನು **Beta**, Core ಹಂತದತ್ತ ಸಾಗುತ್ತಿರುವುದಾಗಿ (2026-12-04ರಂದು ಪರಿಶೀಲಿಸಲಾಗಿದೆ; ಪುಟವು
> ಹಂತಕ್ಕೆ ದಿನಾಂಕವನ್ನು ನೀಡುವುದಿಲ್ಲ). ಕ್ಲೈಂಟ್‌ಗಳು ಮತ್ತು ಸರ್ವರ್‌ಗಳು ಇದನ್ನು ಪರಸ್ಪರ ಒಪ್ಪಂದ ಮಾಡಿಕೊಂಡ ನಂತರವೇ ಬಳಸುತ್ತವೆ.
> Python SDK 2.3.0ನಲ್ಲಿ ಅಂತರ್ನಿರ್ಮಿತ Tasks ಅನುಷ್ಠಾನವಿಲ್ಲ.
> ಅದರಲ್ಲಿರುವ task ಪ್ರಕಾರಗಳು ಹಳೆಯ 2025-11-25 ಪ್ರಾಯೋಗಿಕ ಪ್ರಕಾರಗಳಷ್ಟೇ. ಈ ಲ್ಯಾಬ್
> SDKಯ extension hooks ಬಳಸಿ ವಿಸ್ತರಣೆಯ wire contract ಅನ್ನು ಸ್ವತಃ
> ಅನುಷ್ಠಾನಗೊಳಿಸುತ್ತದೆ: `Extension` ಮತ್ತು `MethodBinding` ಸರ್ವರ್‌ನಲ್ಲಿ, ಹಾಗೆಯೇ `ClientExtension`
> ಮತ್ತು `ResultClaim` ಕ್ಲೈಂಟ್‌ನಲ್ಲಿ.

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

- ಪ್ರತಿ ವಿನಂತಿಗೆ `io.modelcontextprotocol/tasks` ಗೆ opt in ಮಾಡಿ, ಮತ್ತು
  opt in ಮಾಡದ ಕ್ಲೈಂಟ್‌ಗೆ ಸರ್ವರ್ ಎಂದಿಗೂ Tasks ಬಳಸುವುದಿಲ್ಲ ಎಂದು ತೋರಿಸಿ.
- ಒಂದೇ toolನಿಂದ ಬರುವ ಎರಡೂ ಫಲಿತಾಂಶ ರೂಪಗಳನ್ನು ನಿರ್ವಹಿಸಿ: ತಕ್ಷಣದ `CallToolResult` ಮತ್ತು
  ಒಂದು `CreateTaskResult` ಜೊತೆಗೆ `resultType: "task"`.
- task handle ಅನ್ನು ಉಳಿಸಿ, ಕ್ಲೈಂಟ್ ಮತ್ತು ಸರ್ವರ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ, ಅದೇ
  handle ಅನ್ನು ಬಳಸಿ `tasks/get`.
- ಸರ್ವರ್ ಸೂಚಿಸಿದ `pollIntervalMs`ಅನ್ನು ಪಾಲಿಸಿ, ಮತ್ತು ಸರ್ವರ್ ಸೂಚಿಸದಿದ್ದರೆ jitter ಇರುವ backoffಗೆ
  ಹಿಂತಿರುಗಿ.
- task ನಡೆಯುತ್ತಿರುವಾಗ ಬರುವ input ವಿನಂತಿಗೆ `tasks/update`.
- ಉತ್ತರಿಸಿ. ಅಂತಿಮ ಫಲಿತಾಂಶಗಳು ಮತ್ತು ದೋಷಗಳನ್ನು ಓದಿ, ಹಾಗೆಯೇ `tasks/cancel` ಅನ್ನು ವಿನಂತಿಯಾಗಿ
  ಪರಿಗಣಿಸಿ, ಖಾತರಿಯಾಗಿ ಅಲ್ಲ.
- ಬೇರೆ callerಗೆ task handle ನಿರಾಕರಿಸಿ.
- SEP-2133ನ ಸಾಮಾನ್ಯ ವಿಸ್ತರಣೆ ಮಾತುಕತೆ ನಿಯಮಗಳನ್ನು Tasksಗೆ ಮಾತ್ರವಲ್ಲ, ಯಾವುದೇ
  ವಿಸ್ತರಣೆಗೂ ಅನ್ವಯಿಸಿ.

## ಪೂರ್ವಾಪೇಕ್ಷೆಗಳು

ಇವುಗಳನ್ನು ಪೂರ್ಣಗೊಳಿಸಿ: [stateless ವಿನಂತಿಗಳು](../../03-GettingStarted/17-stateless-core/README.md),
[ಬಹು ಸುತ್ತಿನ ವಿನಂತಿಗಳು](../../03-GettingStarted/18-multi-round-trip/README.md),
ಮತ್ತು [ಸುಧಾರಿತ ಪ್ರೋಟೋಕಾಲ್ ವೈಶಿಷ್ಟ್ಯಗಳು](../mcp-protocol-features/README.md).
ಬಹು ಸುತ್ತಿನ ಪಾಠವು `inputRequests` ಮತ್ತು `inputResponses`ಅನ್ನು ವಿವರಿಸುತ್ತದೆ; ಇವನ್ನೇ
Tasks ಮರುಬಳಕೆ ಮಾಡುತ್ತದೆ.

| ಭಾಷೆ | ರನ್‌ಟೈಮ್ | ನಿರ್ದಿಷ್ಟ SDK | ಸೂಚನೆಗಳು |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python ಪರಿಹಾರ](solution/python/README.md) |

ಕ್ಲೌಡ್ ಸಂಪನ್ಮೂಲಗಳು ಅಥವಾ ಮಾದರಿಯ ರುಜುವಾತುಗಳು ಅಗತ್ಯವಿಲ್ಲ. ಡೆಮೊ
stdio ಸಾರಿಗೆಯನ್ನು ಬಳಸುತ್ತದೆ. ಪರೀಕ್ಷೆಗಳು ಸರ್ವರ್ ಅನ್ನು Streamable HTTP ಮೂಲಕವೂ, ಮೆಮೊರಿಯಲ್ಲಿಯೇ, ಇಬ್ಬರು ಡೆಮೊ ಕರೆದಾರರೊಂದಿಗೆ ನಡೆಸುತ್ತವೆ.
ಸುಮಾರು 60ರಿಂದ 75 ನಿಮಿಷಗಳನ್ನು ಮೀಸಲಿಡಿ.

## task ಅನ್ನು ಯಾವಾಗ ಬಳಸಬೇಕು ಎಂದು ತಿಳಿಯಿರಿ

ಹಲವು MCP ವೈಶಿಷ್ಟ್ಯಗಳು “ಇದಕ್ಕೆ ಸ್ವಲ್ಪ ಸಮಯ ಬೇಕಾಗುತ್ತದೆ” ಎಂಬುದಕ್ಕೆ ಸಂಬಂಧಿಸಿವೆ. ಅವು ಬೇರೆಬೇರೆ
ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸುತ್ತವೆ.

| ವಿಧಾನ | ಅದು ಉತ್ತರಿಸುವ ಪ್ರಶ್ನೆ | ಅದು ಎಷ್ಟು ಕಾಲ ಇರುತ್ತದೆ |
| --- | --- | --- |
| ಪ್ರಗತಿ ಅಧಿಸೂಚನೆಗಳು | “ಈ ವಿನಂತಿಯ ಪ್ರಗತಿ ಹೇಗಿದೆ?” | ವಿನಂತಿಯ ಪ್ರತಿಕ್ರಿಯೆ stream ತೆರೆದಿರುವವರೆಗೆ ಮಾತ್ರ. ನೋಡಿ: [ಸುಧಾರಿತ ಪ್ರೋಟೋಕಾಲ್ ವೈಶಿಷ್ಟ್ಯಗಳು](../mcp-protocol-features/README.md#progress-and-cancellation). |
| ಚಂದಾದಾರಿಕೆಗಳು | “ಕ್ಯಾಟಲಾಗ್ ಬದಲಾದಾಗ ನನಗೆ ತಿಳಿಸಿ.” | ಒಂದು `subscriptions/listen` stream ತೆರೆದಿರುವವರೆಗೆ ಮಾತ್ರ. ನೋಡಿ: [ಚಂದಾದಾರಿಕೆಗಳು](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | “ನಾನು ನಂತರ ಮತ್ತೆ ಕೇಳುತ್ತೇನೆ.” | ಸರ್ವರ್ taskನ ಸ್ಥಿತಿಯನ್ನು ಅದರ TTL ಮುಗಿಯುವವರೆಗೆ ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ; ಹೀಗಾಗಿ ಸಂಪರ್ಕ ಕಡಿತವಾದರೂ ಅದು ಉಳಿಯುತ್ತದೆ. |
| Idempotency ಕೀ ಅಥವಾ ಕಾರ್ಯಾಚರಣೆ ಕೀ | “ನೀವು ಇದನ್ನು ಈಗಾಗಲೇ ಮಾಡಿದ್ದೀರಾ?” | ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಅದನ್ನು ಸಂಗ್ರಹಿಸುವವರೆಗೆ. ಇದು ಅಪ್ಲಿಕೇಶನ್ ವಿನ್ಯಾಸದ ಆಯ್ಕೆ, MCP ವೈಶಿಷ್ಟ್ಯವಲ್ಲ. |

Idempotency ಕೀ ಮರುಪ್ರಯತ್ನಿಸಿದ ಕರೆಯಿಂದ ಅಡ್ಡಪರಿಣಾಮವು ಮತ್ತೆ ಸಂಭವಿಸುವುದನ್ನು ತಡೆಯುತ್ತದೆ. ಒಂದು tool ಪಠ್ಯವಾಗಿ ಹಿಂತಿರುಗಿಸುವ ಕೆಲಸದ
ID ಸಾಮಾನ್ಯ ಫಲಿತಾಂಶದಲ್ಲಿನ ವಿಷಯವಷ್ಟೇ. ಎರಡೂ
ಸಂದರ್ಭಗಳಲ್ಲಿ, ಸಾಮಾನ್ಯ MCP ಕ್ಲೈಂಟ್ ಫಲಿತಾಂಶಕ್ಕಾಗಿ poll ಮಾಡಲು ಸಾಧ್ಯವಿಲ್ಲ; ಸರ್ವರ್ ಎಂದಿಗೂ
ಹಿಂತಿರುಗಿಸುವುದಿಲ್ಲ `resultType: "task"`. Tasksನಲ್ಲಿ, ಪ್ರೋಟೋಕಾಲ್‌ನಲ್ಲೇ
handle, polling ವಿಧಾನ, input ವಿನಿಮಯ ಮತ್ತು ಅಂತಿಮ ಸ್ಥಿತಿಗಳನ್ನು ನಿರ್ದಿಷ್ಟಪಡಿಸಲಾಗಿದೆ; ಆದ್ದರಿಂದ
ವಿಸ್ತರಣೆಯನ್ನು ಬೆಂಬಲಿಸುವ ಯಾವುದೇ ಕ್ಲೈಂಟ್ task ಅನ್ನು ಅನುಸರಿಸಬಹುದು.

## ವಿಸ್ತರಣೆಯೊಂದಿಗೆ ಮಾತುಕತೆ ನಡೆಸಿ

ಯಾವ ವಿಸ್ತರಣೆಯನ್ನು ಬಳಸಿದರೂ ಅದಕ್ಕೆ ಒಂದೇ ನಿಯಮಗಳು ಅನ್ವಯಿಸುತ್ತವೆ. ಈ
[ಆವೃತ್ತಿ ನಿಯಂತ್ರಣ ಪುಟ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
ಹೀಗೆ ಹೇಳುತ್ತದೆ:

- ವಿಸ್ತರಣೆ ಗುರುತಿಸುವಿಕೆಗಳು **ಕಡ್ಡಾಯವಾಗಿ** ಈ `_meta` ಕೀ ಹೆಸರುಕರಣ ನಿಯಮಗಳನ್ನು ಪಾಲಿಸಬೇಕು; ಇದರಲ್ಲಿ
  ಕಡ್ಡಾಯ ಪೂರ್ವಪ್ರತ್ಯಯವೂ ಸೇರಿದೆ. ಕೇವಲ `tasks` ಹಾಗಿರುವ ಗುರುತಿಸುವಿಕೆ ಮಾನ್ಯವಲ್ಲ.
- ಒಂದು ಪಕ್ಷವು ವಿಸ್ತರಣೆಯನ್ನು ಬೆಂಬಲಿಸಿದರೂ ಮತ್ತೊಂದು ಪಕ್ಷವು ಬೆಂಬಲಿಸದಿದ್ದರೆ, ಬೆಂಬಲಿಸುವ
  ಪಕ್ಷವು **ಕಡ್ಡಾಯವಾಗಿ** ಕೋರ್ ಪ್ರೋಟೋಕಾಲ್‌ನ ವರ್ತನೆಗೆ ಹಿಂತಿರುಗಬೇಕು ಅಥವಾ
  ಸೂಕ್ತ ದೋಷದೊಂದಿಗೆ ವಿನಂತಿಯನ್ನು ತಿರಸ್ಕರಿಸಬೇಕು.
- ವಿಸ್ತರಣೆಗಳು **ಶಿಫಾರಸು ಮಾಡಲ್ಪಟ್ಟಂತೆ** ತಮ್ಮ ನಿರೀಕ್ಷಿತ fallback ವರ್ತನೆಯನ್ನು ದಾಖಲಿಸಬೇಕು.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) ಇದನ್ನೂ ಸೇರಿಸುತ್ತದೆ:
ವಿಕ್ರೇತೃ ಪೂರ್ವಪ್ರತ್ಯಯವು **ಶಿಫಾರಸು ಮಾಡಲ್ಪಟ್ಟಂತೆ** ತಲೆಕೆಳಗಾದ domain ಹೆಸರು ಆಗಿರಬೇಕು, ಉದಾಹರಣೆಗೆ
`io.modelcontextprotocol` ಅಥವಾ `com.example`. ಅಧಿಕೃತ ವಿಸ್ತರಣೆಗಳು
`io.modelcontextprotocol` ಪೂರ್ವಪ್ರತ್ಯಯವನ್ನು ಬಳಸುತ್ತವೆ.

2026-07-28ರಲ್ಲಿ handshake ಇಲ್ಲ; ಆದ್ದರಿಂದ ಪ್ರತಿ ವಿನಂತಿಯಲ್ಲೂ ಮಾತುಕತೆ ನಡೆಯುತ್ತದೆ.
ಕ್ಲೈಂಟ್ ವಿನಂತಿಯ `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

ಅಡಿಯಲ್ಲಿ ಸರ್ವರ್ ಅದೇ ಗುರುತಿಸುವಿಕೆಯನ್ನು ಪ್ರಕಟಿಸುತ್ತದೆ `capabilities.extensions` ರಲ್ಲಿ
ಅದರ `server/discover` ಫಲಿತಾಂಶ. ಈ ಮೌಲ್ಯದ `{}` ಅರ್ಥ “ಬೆಂಬಲಿತ, ಯಾವುದೇ ಸೆಟ್ಟಿಂಗ್‌ಗಳಿಲ್ಲ.”

ಈ ಲ್ಯಾಬ್ ತನ್ನ fallback ಅನ್ನು ಹೀಗೆ ದಾಖಲಿಸುತ್ತದೆ:

| ಕ್ಲೈಂಟ್ Tasks ಅನ್ನು ಘೋಷಿಸದೆ ಕರೆ ಮಾಡುತ್ತದೆ... | ಸರ್ವರ್... | ಕಾರಣ |
| --- | --- | --- |
| `generate_report` | ವರದಿಯನ್ನು ಸಿಂಕ್ರೋನಸ್ ಆಗಿ ನಡೆಸಿ ಸಾಮಾನ್ಯ ಪೂರ್ಣ ಫಲಿತಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. | ಕೋರ್ ವರ್ತನೆಗೆ ಹಿಂತಿರುಗುವುದು ಕಾರ್ಯಸಾಧ್ಯವಾಗಿರುವುದರಿಂದ ಸರ್ವರ್ ಸೌಮ್ಯವಾಗಿ ಹೊಂದಿಕೊಳ್ಳುತ್ತದೆ. |
| `generate_report` ಜೊತೆಗೆ `require_approval: true` | ದೋಷವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ `-32021` ಜೊತೆಗೆ `data.requiredCapabilities.extensions`. | ಕಾರ್ಯಾಚರಣೆ ನಡೆಯುತ್ತಿರುವಾಗ ಅನುಮೋದನೆಗೆ task ಅಗತ್ಯವಿದೆ; ಆದ್ದರಿಂದ ಸರ್ವರ್ ವಿನಂತಿಯನ್ನು ತಿರಸ್ಕರಿಸಬೇಕು. |
| `tasks/get`, `tasks/update`, ಅಥವಾ `tasks/cancel` | ದೋಷವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ `-32021`. | ವಿಸ್ತರಣೆಯನ್ನು ಘೋಷಿಸದ ಕ್ಲೈಂಟ್‌ಗಳಿಗೆ Tasks ವಿವರಣೆಯು ಇದನ್ನು ಕಡ್ಡಾಯಗೊಳಿಸುತ್ತದೆ. |

SDK ಪೂರ್ವಪ್ರತ್ಯಯ ನಿಯಮವನ್ನೂ ಜಾರಿಗೊಳಿಸುತ್ತದೆ. ಒಂದು `Extension` ಉಪವರ್ಗವನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಿ, ಅದರಲ್ಲಿ
ಪೂರ್ವಪ್ರತ್ಯಯವಿಲ್ಲದ ಗುರುತಿಸುವಿಕೆಯನ್ನು ಬಳಸಿದರೆ `TypeError` Python ಓದುವ ಕ್ಷಣದಲ್ಲೇ
ದೋಷ ಉಂಟಾಗುತ್ತದೆ.

## task ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

ಒಂದು task ಯಾವಾಗಲೂ ಐದು ಸ್ಥಿತಿಗಳಲ್ಲಿ ಒಂದರಲ್ಲಿರುತ್ತದೆ.

| ಸ್ಥಿತಿ | ಅಂತಿಮವೇ | ಏನು `tasks/get` ಒಳಗೊಂಡಿದೆ |
| --- | --- | --- |
| `working` | ಇಲ್ಲ | `pollIntervalMs` ಸರ್ವರ್ ಒಂದನ್ನು ಸೂಚಿಸಿದಾಗ |
| `input_required` | ಇಲ್ಲ | `inputRequests`, ಬಾಕಿ ಇರುವ ಪ್ರತಿಯೊಂದು ವಿನಂತಿಯನ್ನೂ ಹೊಂದಿರುತ್ತದೆ |
| `completed` | ಹೌದು | `result`, ಮೂಲ ವಿನಂತಿಯ ಫಲಿತಾಂಶ; ಅದರಲ್ಲಿ `isError: true` |
| `failed` | ಹೌದು | `error`, task ಅನ್ನು ಅಂತ್ಯಗೊಳಿಸಿದ JSON-RPC ದೋಷ |
| `cancelled` | ಹೌದು | ಹೆಚ್ಚುವರಿ ಏನೂ ಇಲ್ಲ |

## ಲ್ಯಾಬ್ ನಡೆಸಿ

ಇದನ್ನು ಹೊಂದಿಸಿ: [Python ಪರಿಹಾರ](solution/python/README.md), ನಂತರ ಇದನ್ನು
`solution/python`:

```powershell
python -W error client.py
```

ನಿಂದ ನಡೆಸಿ. ಕ್ಲೈಂಟ್ stdio ಮೂಲಕ ಮೂರು ಪ್ರತ್ಯೇಕ ಸರ್ವರ್ ಪ್ರಕ್ರಿಯೆಗಳನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ. ಮೂರೂ
ಒಂದೇ SQLite ಫೈಲ್ ಬಳಸುತ್ತವೆ. ನಿಮಗೆ ಈ ರೀತಿಯ ಔಟ್‌ಪುಟ್ ಕಾಣುತ್ತದೆ:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| ಔಟ್‌ಪುಟ್ | ಅದು ತೋರಿಸುವುದು |
| --- | --- |
| `protocolVersion` | ಕ್ಲೈಂಟ್ ಮತ್ತು ಸರ್ವರ್ 2026-07-28 ಅನ್ನು ಬಳಸಿದವು. |
| `withoutExtension` | opt in ಮಾಡದಿದ್ದಾಗ, ಅದೇ tool ಸಾಮಾನ್ಯ ಫಲಿತಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸಿತು. ಯಾವುದೇ task ರಚಿಸಲಿಲ್ಲ. |
| `approvalWithoutExtension` | task ಇಲ್ಲದೆ ಪೂರ್ಣಗೊಳ್ಳಲು ಸಾಧ್ಯವಾಗದ ಕರೆಯನ್ನು `-32021`. |
| `handle` | ನೊಂದಿಗೆ ತಿರಸ್ಕರಿಸಲಾಯಿತು. |
| `input requested` | opt in ಮಾಡಿದ ಬಳಿಕ, ಸರ್ವರ್ task handle ಅನ್ನು ಹಿಂತಿರುಗಿಸಿತು. ಕ್ಲೈಂಟ್ ಅದನ್ನು ಉಳಿಸಿ ಸಂಪರ್ಕ ಕಡಿತಗೊಳಿಸಿತು. |
| `resumed` | ಹೊಸ ಸರ್ವರ್ ಪ್ರಕ್ರಿಯೆಯೊಂದಿಗೆ ಸಂಪರ್ಕಿಸಿದ ಹೊಸ ಕ್ಲೈಂಟ್, ಉಳಿಸಿದ handle ಅನ್ನು poll ಮಾಡಿ taskಗೆ ಅನುಮೋದನೆ ಅಗತ್ಯವಿದೆ ಎಂದು ಕಂಡುಕೊಂಡಿತು. |

### ಅನುಮೋದನೆಯ ಬಳಿಕ, task ಅದೇ ವರದಿ ಪಠ್ಯದೊಂದಿಗೆ ಪೂರ್ಣಗೊಂಡಿತು.

wire trace ಓದಿ
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Streamable HTTP ಮೂಲಕ ನಡೆಸಿದ ರನ್ ಅನ್ನು ಇಲ್ಲಿ ಉಳಿಸಲಾಗಿದೆ: `server/discover`ಇದು ಎಂಟು ವಿನಿಮಯಗಳನ್ನು ತೋರಿಸುತ್ತದೆ: `tools/call` , ಒಂದು
task ಅನ್ನು ಹಿಂತಿರುಗಿಸುವುದು, ನಾಲ್ಕು `tasks/get` pollಗಳು, ಒಂದು `tasks/update`, ಮತ್ತು ಅಂತಿಮ `tasks/get`.
ಪ್ರತಿ ವಿನಂತಿಯಲ್ಲೂ `io.modelcontextprotocol/protocolVersion: 2026-07-28`
ಇದೆ `_meta`. Task IDಗಳನ್ನು `<taskId>`ನಿಂದ ಬದಲಿಸಲಾಗಿದೆ. ಇಲ್ಲಿ
inputಗಾಗಿ ಕಾಯುತ್ತಿರುವ task ಅನ್ನು ಕಂಡುಕೊಳ್ಳುವ poll ಇದೆ:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

ಈ ಉದ್ಧರಣೆಯಲ್ಲಿ ಕೆಲವು ಕ್ಷೇತ್ರಗಳನ್ನು ಬಿಡಲಾಗಿದೆ; ಉದಾಹರಣೆಗೆ `createdAt`, `ttlMs`,
elicitationನ `requestedSchema`, ಮತ್ತು ಸರ್ವರ್‌ನ `_meta`. ಗಮನಿಸಿ,
`tasks/get` ಫಲಿತಾಂಶವು `resultType: "complete"`ಅನ್ನು ಬಳಸುತ್ತದೆ. ಕೇವಲ `CreateTaskResult`
ಇಂದಿನ `tools/call` ಅನ್ನು ಬಳಸುತ್ತದೆ `"task"`.

commit ಮಾಡಿದ trace ಅನ್ನು ಪರಿಶೀಲಿಸಲು, ಇದನ್ನು ನಡೆಸಿ: `python -W error wire_trace.py --check`
ಇಂದ `solution/python`.

## ನಿಯಮಗಳನ್ನು ತಿಳಿಯಿರಿ

ಈ ನಿಯಮಗಳು
[Tasks specification](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
ನಿಂದ ಬಂದಿವೆ; ಕೋಷ್ಟಕದಲ್ಲಿ ಬೇರೆ ರೀತಿಯಾಗಿ ಹೇಳಿರುವುದನ್ನು ಹೊರತುಪಡಿಸಿ. ಕೀವರ್ಡ್‌ಗಳು ವಿವರಣೆಯಲ್ಲಿರುವಂತೆಯೇ ಇವೆ.

| ನಿಯಮ | ಕೀವರ್ಡ್ | ಲ್ಯಾಬ್‌ನಲ್ಲಿ ಕಾಣುವ ಸ್ಥಳ | ಮೂಲ |
| --- | --- | --- | --- |
| ಒಂದು ಸರ್ವರ್ ಹಿಂತಿರುಗಿಸುತ್ತದೆ `CreateTaskResult` ಆ ವಿನಂತಿಯಲ್ಲಿ ವಿಸ್ತರಣೆಯನ್ನು ಸೇರಿಸದ ಕ್ಲೈಂಟ್‌ಗೆ | **ಮಾಡಬಾರದು** | `intercept_tool_call` ಮೊದಲು ವಿನಂತಿಯಲ್ಲಿ ಘೋಷಿಸಿದ ವಿಸ್ತರಣೆಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. | [ಸಾಮರ್ಥ್ಯ ಮಾತುಕತೆ][spec-negotiation] |
| ಸರ್ವರ್ ಹಿಂತಿರುಗಿಸುತ್ತದೆ `CreateTaskResult` ತನ್ನ ವಿವೇಚನೆಯಂತೆ, ಪ್ರತಿ ವಿನಂತಿಗೆ | **ಮಾಡಬಹುದು** | `word_count` ಯಾವಾಗಲೂ ತಕ್ಷಣ ಉತ್ತರಿಸುತ್ತದೆ. `generate_report` ಒಂದು task ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. | [ಸಾಮರ್ಥ್ಯ ಮಾತುಕತೆ][spec-negotiation] |
| ಘೋಷಿಸುವ ಕ್ಲೈಂಟ್ ಎರಡರಲ್ಲಿ ಯಾವುದನ್ನಾದರೂ ನಿರ್ವಹಿಸಲು ಸಿದ್ಧವಾಗಿರುತ್ತದೆ: `CallToolResult` ಅಥವಾ `CreateTaskResult` | **ಕಡ್ಡಾಯವಾಗಿ** | `TasksClientExtension` ಎಂದು ಘೋಷಿಸುತ್ತದೆ `resultType: "task"`. | [ಸಾಮರ್ಥ್ಯ ಮಾತುಕತೆ][spec-negotiation] |
| task ಇಲ್ಲದೆ ಘೋಷಿಸದ ಕ್ಲೈಂಟ್‌ಗೆ ಸೇವೆ ನೀಡಲಾಗದ ಸರ್ವರ್ ಹಿಂತಿರುಗಿಸುತ್ತದೆ `-32021` ಮತ್ತು ವಿಸ್ತರಣೆಯ ಹೆಸರನ್ನು ಸೂಚಿಸುತ್ತದೆ | **ಕಡ್ಡಾಯವಾಗಿ** | `require_approval` opt in ಇಲ್ಲದೆ | [ಸಾಮರ್ಥ್ಯ ಮಾತುಕತೆ][spec-negotiation] |
| `resultType` ಇದೆ `"task"` ರಲ್ಲಿ `CreateTaskResult` ಮತ್ತು ಬೇರೆ ಯಾವುದೇ ಫಲಿತಾಂಶದಲ್ಲಿ ಇರುವುದಿಲ್ಲ | **ಕಡ್ಡಾಯವಾಗಿ**, **ಕಡ್ಡಾಯವಾಗಿ ಮಾಡಬಾರದು** | Handleಗಳು ಬಳಸುತ್ತವೆ `"task"`. `tasks/*` ಫಲಿತಾಂಶಗಳು ಬಳಸುತ್ತವೆ `"complete"`. | [ಬಹುರೂಪಿ ಫಲಿತಾಂಶಗಳು][spec-polymorphic] |
| ಸರ್ವರ್ ಹಿಂತಿರುಗಿಸುತ್ತದೆ `CreateTaskResult` task ಅನ್ನು ಶಾಶ್ವತವಾಗಿ ರಚಿಸಿದ ನಂತರ ಮಾತ್ರ | **ಮಾಡಬಾರದು** | handle ಹಿಂತಿರುಗಿಸುವ ಮೊದಲು SQLite insert commit ಆಗುತ್ತದೆ. | [Task ರಚನೆ][spec-creation] |
| ಕ್ಲೈಂಟ್‌ಗಳು ಪಾಲಿಸುತ್ತವೆ `pollIntervalMs`, ಇದು task ನಡೆಯುವಾಗ ಬದಲಾಗಬಹುದು | **ಮಾಡಬೇಕು**, **ಮಾಡಬಹುದು** | `TaskClient.wait` ಇತ್ತೀಚಿನ ಮಧ್ಯಂತರವನ್ನು ಬಳಸುತ್ತದೆ: ಕಾರ್ಯನಿರ್ವಹಿಸುವಾಗ 250 ms, inputಗಾಗಿ ಕಾಯುವಾಗ 1000 ms. | [Task polling][spec-polling] |
| ಮರುಪ್ರಾರಂಭದ ಬಳಿಕ polling ಮುಂದುವರಿಯಲು ಕ್ಲೈಂಟ್‌ಗಳು task IDಗಳನ್ನು ಉಳಿಸುತ್ತವೆ | **ಮಾಡಬೇಕು** | `save_handle` ಮತ್ತು `load_handle` | [Task polling][spec-polling] |
| ಇದಕ್ಕಾಗಿ `input_required`, `inputRequests` ಎಲ್ಲಾ ಬಾಕಿ ಇರುವ ವಿನಂತಿಗಳನ್ನೂ ಒಳಗೊಂಡಿದೆ | **ಕಡ್ಡಾಯವಾಗಿ** | `tasks/get` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `approval-1` ಅದಕ್ಕೆ ಉತ್ತರಿಸುವವರೆಗೆ. | [Task polling][spec-polling] |
| ಕ್ಲೈಂಟ್‌ಗಳು ಪ್ರತಿಯೊಂದು `inputRequests` ಪ್ರವೇಶವನ್ನೂ ಅದಕ್ಕೆ ಸಮಾನವಾದ ಪ್ರತ್ಯೇಕ ವಿನಂತಿಯಂತೆ ಪರಿಗಣಿಸುತ್ತವೆ | **ಕಡ್ಡಾಯವಾಗಿ** | ಪೂರ್ವನಿಯೋಜಿತ ಉತ್ತರ ನೀತಿ, `decline_all`, ವ್ಯಕ್ತಿಯೊಬ್ಬರು ಪರಿಶೀಲಿಸದ ಯಾವುದನ್ನಾದರೂ ನಿರಾಕರಿಸುತ್ತದೆ. | [Task update ವಿನಂತಿಗಳು][spec-update] |
| ಪ್ರತಿಯೊಂದು `inputRequests` ಕೀ taskನ ಸಂಪೂರ್ಣ ಅವಧಿಯಲ್ಲಿ ವಿಶಿಷ್ಟವಾಗಿರುತ್ತದೆ | **ಕಡ್ಡಾಯವಾಗಿ** | `approval-1` ಒಮ್ಮೆ ಮಾತ್ರ ನೀಡಲಾಗುತ್ತದೆ. ಕ್ಲೈಂಟ್ ಪ್ರತಿ ಕೀಗೆ ಒಮ್ಮೆ ಉತ್ತರಿಸುತ್ತದೆ. | [Task update ವಿನಂತಿಗಳು][spec-update] |
| ಸರ್ವರ್ ಅಂಗೀಕರಿಸುತ್ತದೆ `tasks/update` ಖಾಲಿ ಫಲಿತಾಂಶದೊಂದಿಗೆ, ಮತ್ತು ಬಾಕಿ ಇಲ್ಲದ ಕೀಗಳನ್ನು ನಿರ್ಲಕ್ಷಿಸುತ್ತದೆ | **ಕಡ್ಡಾಯ**, **ಮಾಡುವುದು ಉತ್ತಮ** | ತಿಳಿಯದ ಮತ್ತು ಪುನರಾವರ್ತಿತ ಕೀಗಳನ್ನು ಅಂಗೀಕರಿಸಲಾಗುತ್ತದೆ, ಆದರೆ ಅವುಗಳಿಂದ ಯಾವುದೇ ಪರಿಣಾಮ ಉಂಟಾಗುವುದಿಲ್ಲ. | [ಕಾರ್ಯ ನವೀಕರಣದ ವಿನಂತಿಗಳು][spec-update] |
| ರದ್ದತಿ `tasks/cancel`ಅನ್ನು ಬಳಸುತ್ತದೆ, ಎಂದಿಗೂ `notifications/cancelled` | **ಮಾಡಬಾರದು** | `TaskClient.cancel` | [ಕಾರ್ಯ ರದ್ದತಿ][spec-cancel] |
| ರದ್ದತಿ ಅಂಗೀಕಾರದ ನಂತರ, ಸ್ಥಿತಿ `working` ಆಗಿಯೇ ಉಳಿಯಬಹುದು ಮತ್ತು ಬೇರೆ ಸ್ಥಿತಿಯಲ್ಲಿ ಅಂತ್ಯಗೊಳ್ಳಬಹುದು `cancelled` | **ಮಾಡಬಹುದು** | ಚಾಲನೆಯಲ್ಲಿರುವ ಕಾರ್ಯವು ತನ್ನ ಮುಂದಿನ ಹಂತದಲ್ಲಿ ನಿಲ್ಲುತ್ತದೆ. ಪೂರ್ಣಗೊಂಡ ಕಾರ್ಯವು `completed`. | [ಕಾರ್ಯ ರದ್ದತಿ][spec-cancel] |
| `failed` ನಲ್ಲಿ ಪರಿಕರದ ಫಲಿತಾಂಶಕ್ಕೆ ಎಂದಿಗೂ ಬಳಸುವುದಿಲ್ಲ `isError: true`ನ್ನು ಒಳಗೊಂಡಿರುತ್ತದೆ, ಮತ್ತು ಇದರಲ್ಲಿ `error`ನ್ನು ಒಳಗೊಂಡಿರಬೇಕು `statusMessage` | **ಮಾಡಬಾರದು**, **ಕಡ್ಡಾಯ**, **ಮಾಡುವುದು ಉತ್ತಮ** | ತಿರಸ್ಕರಿಸಿದ ಅನುಮೋದನೆಯು `completed` ಆಗಿರುತ್ತದೆ `isError`ರೆಂಡರರ್ ದೋಷವು `failed` ಆಗಿರುತ್ತದೆ `-32603`. | [ಕಾರ್ಯ ನಿರ್ವಹಣೆಯ ದೋಷಗಳು][spec-exec-errors] |
| Streamable HTTP ನಲ್ಲಿ, ಕ್ಲೈಂಟ್ ಹೊಂದಿಸುತ್ತದೆ `Mcp-Name` ಗೆ `params.taskId` ಗಾಗಿ `tasks/get`, `tasks/update`ಗಾಗಿ, ಮತ್ತು `tasks/cancel` | **ಕಡ್ಡಾಯ** | ವಿನಂತಿಯ ಮಾದರಿಗಳು ಹೊಂದಿಸುತ್ತವೆ `name_param = "taskId"`ಆದ್ದರಿಂದ SDK ಹೆಡರ್ ಅನ್ನು ತುಂಬುತ್ತದೆ. | [ರೂಟಿಂಗ್ ಹೆಡರ್‌ಗಳು][spec-routing] |
| ಅಮಾನ್ಯ ಅಥವಾ ತಿಳಿಯದ `taskId` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `-32602` | **ಕಡ್ಡಾಯ** ಗಾಗಿ `tasks/get`, **ಮಾಡುವುದು ಉತ್ತಮ** ನವೀಕರಣ ಮತ್ತು ರದ್ದತಿಗಾಗಿ | ಮೂರು ವಿಧಾನಗಳೂ ಹಿಂತಿರುಗಿಸುವುದು `-32602` "ಕಾರ್ಯವನ್ನು ಹಿಂಪಡೆಯಲು ವಿಫಲವಾಗಿದೆ: ಕಾರ್ಯ ಕಂಡುಬಂದಿಲ್ಲ". | [ಪ್ರೋಟೋಕಾಲ್ ದೋಷಗಳು][spec-protocol-errors] |
| ಘೋಷಿಸದ ಕ್ಲೈಂಟ್ ಕಳುಹಿಸುವ `tasks/get`, `tasks/update`ಅಥವಾ `tasks/cancel` ಪಡೆಯುತ್ತದೆ `-32021` | **ಕಡ್ಡಾಯ** | `_load` SDK ಯ `require_client_extension`. | [ಪ್ರೋಟೋಕಾಲ್ ದೋಷಗಳು][spec-protocol-errors] |
| ಕಾರ್ಯ ID ಗಳಲ್ಲಿ ಸಾಕಷ್ಟು ಎಂಟ್ರೊಪಿ ಇರುವುದರಿಂದ, ಮೂರನೇ ವ್ಯಕ್ತಿಗೆ ಅವುಗಳನ್ನು ಊಹಿಸಲು ಸಾಧ್ಯವಿಲ್ಲ | **ಕಡ್ಡಾಯ** | `secrets.token_urlsafe(32)` | [ಭದ್ರತಾ ಪರಿಗಣನೆಗಳು][spec-security] |
| ಸರ್ವರ್ ಪ್ರತಿಯೊಂದು ಕಾರ್ಯ ವಿನಂತಿಯನ್ನೂ ದೃಢೀಕರಿಸಿ, ಅಧಿಕಾರವನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ | **ಕಡ್ಡಾಯ** | ಪ್ರತಿಯೊಂದು ಕಾರ್ಯವನ್ನೂ ಅದರ ಮಾಲೀಕರೊಂದಿಗೆ ಸಂಗ್ರಹಿಸಲಾಗುತ್ತದೆ ಮತ್ತು ಆ ಮಾಲೀಕರಿಗಷ್ಟೇ ಲೋಡ್ ಮಾಡಲಾಗುತ್ತದೆ. | [ಭದ್ರತಾ ಪರಿಗಣನೆಗಳು][spec-security] |
| TTL ಮುಗಿದ ನಂತರ, ಸರ್ವರ್ ಕಾರ್ಯವನ್ನು ಹೀಗೆ ಗುರುತಿಸಬಹುದು `failed` ಮತ್ತು ಅದನ್ನು ಅಳಿಸಬಹುದು | **ಮಾಡಬಹುದು** | ಲ್ಯಾಬ್ ಅವಧಿ ಮೀರಿದ ಕಾರ್ಯವನ್ನು ಅಳಿಸಿ, ಹೀಗೆ ಹಿಂತಿರುಗಿಸುತ್ತದೆ `-32602` "ಕಾರ್ಯದ ಅವಧಿ ಮುಗಿದಿದೆ". | [ಕಾರ್ಯವನ್ನು ಪೋಲ್ ಮಾಡುವುದು][spec-polling] |
| HTTP ನಲ್ಲಿ, ಸರ್ವರ್ ಹೊಂದಿಕೆಯಾಗದ `Mcp-Name` ಹೆಡರ್ ಹೊಂದಿರುವ ವಿನಂತಿಯನ್ನು HTTP 400 ದೋಷದೊಂದಿಗೆ ತಿರಸ್ಕರಿಸುತ್ತದೆ; ಅದು ವಿನಂತಿಯ ದೇಹಕ್ಕೆ ಹೊಂದಿಕೆಯಾಗುವುದಿಲ್ಲ, ಮತ್ತು `-32020` | **ಕಡ್ಡಾಯ** (ಮೂಲ) | `check_routing_header` | [Streamable HTTP ಸರ್ವರ್ ಮೌಲ್ಯೀಕರಣ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### ಈ ಲ್ಯಾಬ್‌ನಲ್ಲಿನ ಅಭ್ಯಾಸ

ಈ ಆಯ್ಕೆಗಳು ಸ್ಪೆಕ್‌ನ ಅವಶ್ಯಕತೆಗಳಲ್ಲ. ಇವು ಎಂಜಿನಿಯರಿಂಗ್ ಅಭ್ಯಾಸಗಳು; ಅವು
ಲ್ಯಾಬ್ ಅನ್ನು ಹೆಚ್ಚು ಸುರಕ್ಷಿತವಾಗಿಸುತ್ತವೆ ಅಥವಾ ಅನುಸರಿಸಲು ಸುಲಭವಾಗಿಸುತ್ತವೆ.

- **ಬೇರೆ ಕರೆ ಮಾಡಿದವರ ಕಾರ್ಯಕ್ಕೂ ಅದೇ ದೋಷ.** ಅನ್ನು ಸ್ಪೆಕ್ ಕಡ್ಡಾಯಗೊಳಿಸುತ್ತದೆ
  ಪ್ರತಿ ಕಾರ್ಯ ವಿನಂತಿಯಲ್ಲೂ ಅಧಿಕಾರ ಪರಿಶೀಲನೆ, ಆದರೆ ತಪ್ಪು ಕರೆ ಮಾಡಿದವರಿಗೆ ಯಾವ ದೋಷ ತೋರಿಸಬೇಕು ಎಂದು ಅದು ನಿರ್ದಿಷ್ಟಪಡಿಸುವುದಿಲ್ಲ. ಲ್ಯಾಬ್
  ತಪ್ಪು ಕರೆ ಮಾಡಿದವರಿಗೆ `-32602` ಕಾರ್ಯ ಕಾಣೆಯಾದಾಗ ತೋರಿಸುವ ಅದೇ
  "ಕಾರ್ಯ ಕಂಡುಬಂದಿಲ್ಲ" ದೋಷವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ; ಹೀಗಾಗಿ ಕರೆ ಮಾಡಿದವರಿಗೆ ಬೇರೆಯವರ ಕಾರ್ಯ
  ಅಸ್ತಿತ್ವದಲ್ಲಿದೆಯೇ ಎಂದು ತಿಳಿಯಲಾಗುವುದಿಲ್ಲ.
- **ಜಿಟ್ಟರ್‌ನೊಂದಿಗೆ ಬ್ಯಾಕ್‌ಆಫ್.** ಸರ್ವರ್ ಒಂದು ಮಧ್ಯಂತರವನ್ನು ಸೂಚಿಸಿದಾಗ, ಕ್ಲೈಂಟ್
  ಅಷ್ಟು ಸಮಯದ ಜೊತೆಗೆ ಯಾದೃಚ್ಛಿಕವಾಗಿ ಗರಿಷ್ಠ 10% ಜಿಟ್ಟರ್ ಕಾಯುತ್ತದೆ; ಇದರಿಂದ ಅನೇಕ
  ಕ್ಲೈಂಟ್‌ಗಳ ವಿನಂತಿಗಳು ಹರಡುತ್ತವೆ. ಸೂಚನೆ ಇಲ್ಲದಿದ್ದರೆ, ಕಾಯುವ ಸಮಯ 1 ಸೆಕೆಂಡ್‌ನಿಂದ ಹೆಚ್ಚುತ್ತಾ ಗರಿಷ್ಠ 30
  ಸೆಕೆಂಡ್‌ಗಳಾಗುತ್ತದೆ.
- **`Mcp-Name` ಗಾಗಿ ಮೌಲ್ಯೀಕರಣ `tasks/*`.** ಮೂಲ ಹೆಡರ್ ಪಟ್ಟಿಯಲ್ಲಿ
  `Mcp-Name` ಮಾತ್ರ `tools/call`, `resources/read`ಗಾಗಿ `prompts/get`ಮತ್ತು
  ಗಳನ್ನು ಮಾತ್ರ SDK ಪರಿಶೀಲಿಸುತ್ತದೆ. Tasks ಸ್ಪೆಕ್‌ನ ಪ್ರಕಾರ ಕ್ಲೈಂಟ್‌ಗಳು
  ಅನ್ನು `Mcp-Name` ರೂಟಿಂಗ್‌ಗಾಗಿ ಕಳುಹಿಸಬೇಕಾಗಿರುವುದರಿಂದ, ಲ್ಯಾಬ್ ಮೂಲ ಸರ್ವರ್ ಮೌಲ್ಯೀಕರಣದ
  ನಿಯಮವನ್ನು `tasks/*` ಗೂ ಅನ್ವಯಿಸುತ್ತದೆ; ಹೀಗಾಗಿ ರೂಟರ್ ಮತ್ತು ಸರ್ವರ್ ನಡುವೆ
  ಯಾವ ಕಾರ್ಯಕ್ಕಾಗಿ ವಿನಂತಿ ಬಂದಿದೆ ಎಂಬುದರ ಬಗ್ಗೆ ಎಂದಿಗೂ ಭಿನ್ನಾಭಿಪ್ರಾಯ ಇರುವುದಿಲ್ಲ.
- **ಆಲಸ್ಯದ ವರ್ಕರ್.** ಗಡಿಯಾರದ ಆಧಾರದ ಮೇಲೆ, ಪ್ರತಿ ಬಾರಿ
  ಕಾರ್ಯವನ್ನು ಲೋಡ್ ಮಾಡಿದಾಗ ಅನುಕರಿಸಿದ ವರದಿ ಒಂದು ಹಂತ ಮುಂದುವರಿಯುತ್ತದೆ. ಇದರಿಂದ ಪರೀಕ್ಷೆಗಳು ನಿರ್ದಿಷ್ಟ ಫಲಿತಾಂಶ ನೀಡುತ್ತವೆ.
  ನಿಜವಾದ ಸರ್ವರ್ ಕೆಲಸವನ್ನು ಹಿನ್ನೆಲೆಯಲ್ಲೋ ಅಥವಾ ಸರದಿಯಲ್ಲೋ ನಡೆಸುತ್ತದೆ.
- **SQLite ಸಂಗ್ರಹಣೆ.** ಕಾರ್ಯವು ಮರುಪ್ರಾರಂಭದ ನಂತರವೂ ಉಳಿಯುತ್ತದೆ ಎಂದು ಸಾಬೀತುಪಡಿಸಲು SQLite ಸಾಕು.
  ಹಲವು ಸರ್ವರ್ ಇನ್‌ಸ್ಟನ್ಸ್‌ಗಳಿರುವ ನಿಯೋಜನೆಗೆ ಹಂಚಿಕೊಂಡ ಸಂಗ್ರಹಣೆ ಬೇಕಾಗುತ್ತದೆ,
  ಅಥವಾ `Mcp-Name` ಕಾರ್ಯವನ್ನು ಹೊಂದಿರುವ ಇನ್‌ಸ್ಟನ್ಸ್‌ಗೆ ರೂಟಿಂಗ್ ಮಾಡಬೇಕಾಗುತ್ತದೆ.
- **stdio ನಲ್ಲಿ ಸ್ಥಳೀಯ ಪ್ರಿನ್ಸಿಪಲ್.** stdio ಯಲ್ಲಿ ದೃಢೀಕರಣವಿಲ್ಲ, ಆದ್ದರಿಂದ ಪ್ರತಿಯೊಂದು
  stdio ಕಾರ್ಯವೂ ಸ್ಥಳೀಯ ಬಳಕೆದಾರರಿಗೆ ಸೇರಿರುತ್ತದೆ. HTTP ಮೂಲಕ, ಕಾರ್ಯಗಳು
  ದೃಢೀಕರಿಸಿದ ಕರೆ ಮಾಡಿದವರಿಗೆ ಸೇರಿರುತ್ತವೆ.
- **ಸ್ಥಿರ ಡೆಮೊ ಟೋಕನ್‌ಗಳು.** HTTP ಪರೀಕ್ಷೆಗಳು ಸ್ವೀಕರಿಸುವುದು `alice-token` ಮತ್ತು
  `bob-token`ಗಳನ್ನು. ನಿಜವಾದ ಸರ್ವರ್, ದೃಢೀಕರಣ ಸರ್ವರ್
  ನೀಡುವ ಟೋಕನ್‌ಗಳನ್ನು ಮೌಲ್ಯೀಕರಿಸುತ್ತದೆ.

> [!WARNING]
> ಕಾರ್ಯ ID ಇದ್ದ ಮಾತ್ರಕ್ಕೆ ಕರೆ ಮಾಡಿದವರಿಗೆ ಆ ಕಾರ್ಯವನ್ನು ನೋಡುವ ಅನುಮತಿ ಇದೆ ಎಂದರ್ಥವಲ್ಲ. ಸ್ಪೆಕ್
> ಸರ್ವರ್‌ಗೆ ತನ್ನ ಸಂಗ್ರಹಿತ ಸ್ಥಿತಿಗೆ ಕಾರ್ಯ ID ಗಳನ್ನು ಬೇಯರರ್ ಟೋಕನ್‌ಗಳಾಗಿ ಪರಿಗಣಿಸಲು ಅವಕಾಶ ನೀಡುತ್ತದೆ; ಆದರೆ
> ಪ್ರತಿಯೊಂದು ಕಾರ್ಯ ವಿನಂತಿಯಲ್ಲೂ ದೃಢೀಕರಣ ಮತ್ತು ಅಧಿಕಾರ ಪರಿಶೀಲನೆ ಮಾಡುವುದನ್ನು ಅದು ಇನ್ನೂ ಕಡ್ಡಾಯಗೊಳಿಸುತ್ತದೆ.
> ಪ್ರತಿಯೊಂದು ಕಾರ್ಯವನ್ನೂ ಅದನ್ನು ರಚಿಸಿದ ಕರೆ ಮಾಡಿದವರಿಗೆ ಜೋಡಿಸಿ.

## ಸರ್ವರ್ ಅನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಿ

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) ಒಂದು ವಿಸ್ತರಣೆ ವರ್ಗವನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುತ್ತದೆ.
`intercept_tool_call` SDK ಯ ಸಾಮಾನ್ಯ ಪರಿಕರ ನಿರ್ವಹಣೆಗೆ ಮೊದಲು ರನ್ ಆಗುತ್ತದೆ; ಹೀಗಾಗಿ ಅದು
ಫಲಿತಾಂಶದ ಆಕಾರವನ್ನು ಆಯ್ಕೆಮಾಡಬಹುದು:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` ನೋಂದಾಯಿಸುತ್ತದೆ `tasks/get`, `tasks/update`, ಮತ್ತು `tasks/cancel` ಅನ್ನು
`MethodBinding` ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿ
2026-07-28 ಯಲ್ಲಷ್ಟೇ SDK ಒದಗಿಸುವ ಆಬ್ಜೆಕ್ಟ್‌ಗಳಾಗಿ. ಪ್ರತಿಯೊಂದು ಕಾರ್ಯ ವಿಧಾನವೂ ಕಾರ್ಯವನ್ನು ಒಂದೇ ರೀತಿಯಲ್ಲಿ, ಈ ಕ್ರಮದಲ್ಲಿ ಲೋಡ್ ಮಾಡುತ್ತದೆ:

1. ಪರಿಶೀಲಿಸಿ `Mcp-Name` ಹೊಂದಿಕೆಯಾಗುತ್ತದೆಯೇ ಎಂದು `params.taskId` HTTP ನಲ್ಲಿ.
2. ಈ ವಿನಂತಿಯು ವಿಸ್ತರಣೆಯನ್ನು ಘೋಷಿಸಿರುವುದನ್ನು ಪರಿಶೀಲಿಸಿ.
3. ಕಾರ್ಯದ ಮಾಲೀಕರಾದ ಕರೆ ಮಾಡಿದವರಿಗಷ್ಟೇ ಕಾರ್ಯವನ್ನು ಲೋಡ್ ಮಾಡಿ.
4. TTL ಅವಧಿ ಮುಗಿದಿದ್ದರೆ ಕಾರ್ಯವನ್ನು ಅಳಿಸಿ, ದೋಷವನ್ನು ಹಿಂತಿರುಗಿಸಿ.
5. ಅನುಕರಿಸಿದ ಕೆಲಸವನ್ನು ಪ್ರಸ್ತುತ ಸಮಯದವರೆಗೆ ಮುಂದುವರಿಸಿ.

`tasks/cancel` ಉದ್ದೇಶವನ್ನು ಮಾತ್ರ ದಾಖಲಿಸುತ್ತದೆ. ಚಾಲನೆಯಲ್ಲಿರುವ ಕಾರ್ಯವು ತನ್ನ ಮುಂದಿನ
ಹಂತದ ಗಡಿಯಲ್ಲಿ ನಿಲ್ಲುತ್ತದೆ. ಇನ್‌ಪುಟ್‌ಗಾಗಿ ಕಾಯುತ್ತಿರುವ ಕಾರ್ಯದಲ್ಲಿ ಯಾವುದೇ ಕೆಲಸ ನಡೆಯುತ್ತಿಲ್ಲ, ಆದ್ದರಿಂದ ಅದನ್ನು
ತಕ್ಷಣ ರದ್ದುಗೊಳಿಸಲಾಗುತ್ತದೆ. ಈಗಾಗಲೇ ಅಂತ್ಯಗೊಂಡ ಕಾರ್ಯವು ತನ್ನ ಅಂತಿಮ ಸ್ಥಿತಿಯಲ್ಲೇ ಉಳಿಯುತ್ತದೆ.

ಲ್ಯಾಬ್ ಇದನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸುವುದಿಲ್ಲ `tasks/result` ಅಥವಾ `tasks/list`ಗಳು. ಅವು
ಹಳೆಯ ಪ್ರಾಯೋಗಿಕ tasks API ಗೆ ಸೇರಿವೆ; ಈ ವಿಸ್ತರಣೆಯಲ್ಲಿ ಅವು ಇರುವುದಿಲ್ಲ.

## ಕ್ಲೈಂಟ್ ಅನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಿ

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) ಕಾರ್ಯವನ್ನು ಬಳಸಲು ಎರಡು ಮಾರ್ಗಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ.

- **ಪಾರದರ್ಶಕ.** `TasksClientExtension` ವಿಸ್ತರಣೆಯನ್ನು ಘೋಷಿಸುತ್ತದೆ ಮತ್ತು
  ಫಲಿತಾಂಶಗಳನ್ನು `resultType: "task"`. `Client.call_tool` ನಂತರ ಕಾರ್ಯವನ್ನು ಪೋಲ್ ಮಾಡುತ್ತದೆ
  ಮತ್ತು ಅಂತಿಮ `CallToolResult`ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ; ಹೀಗಾಗಿ ನಿಮ್ಮ ಕೋಡ್
  ಕಾರ್ಯವನ್ನು ಬಳಸದ ಕರೆಯಂತೆಯೇ ಕಾಣುತ್ತದೆ.
- **ಸ್ಪಷ್ಟ.** `session.call_tool(..., allow_claimed=True)` ಕಚ್ಚಾ
  ಹ್ಯಾಂಡಲ್ ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಅದನ್ನು ಉಳಿಸಿ, ನಂತರ ಅದನ್ನು `TaskClient.wait`ಗೆ ನೀಡಿ; ಅದು ಪೋಲ್ ಮಾಡಿ,
  ಪ್ರತಿಯೊಂದು ಇನ್‌ಪುಟ್ ವಿನಂತಿಗೂ ಒಮ್ಮೆ ಉತ್ತರಿಸಿ, ಅಂತಿಮ ಸ್ಥಿತಿಯನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` ಅಂತಿಮ ಕಾರ್ಯವನ್ನು ಯಾವುದಾಗಿ ಪರಿವರ್ತಿಸುತ್ತದೆ ಎಂದರೆ `tools/call` ಅದು
ಹಿಂತಿರುಗಿಸುತ್ತಿತ್ತು. ಇದು `MCPError` ಗಾಗಿ `failed` ಮತ್ತು `TaskCancelledError` ಗಾಗಿ ದೋಷವನ್ನು ಎತ್ತುತ್ತದೆ
`cancelled`.

> [!NOTE]
> ಡೆಮೊ ಇನ್‌ಪುಟ್ ವಿನಂತಿಯನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಅನುಮೋದಿಸುತ್ತದೆ; ಹೀಗಾಗಿ ಅದು ನಿಮ್ಮ
> ಸಹಾಯವಿಲ್ಲದೆ ರನ್ ಆಗುತ್ತದೆ. ನಿಜವಾದ ಹೋಸ್ಟ್‌ನಲ್ಲಿ, ನೇರ
> ವಿನಂತಿಯಂತೆ, ಎಲಿಸಿಟೇಶನ್ ಅನ್ನು ವ್ಯಕ್ತಿಗೆ ತೋರಿಸಿ. `elicitation/create` ಕಾರ್ಯವು ಹೆಚ್ಚು ವಿಶ್ವಾಸಾರ್ಹ ಚಾನೆಲ್ ಅಲ್ಲ.

## ವರ್ತನೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ಇಂದ [`solution/python`](solution/python/README.md), ನಲ್ಲಿ 21 ಪರೀಕ್ಷೆಗಳನ್ನು ರನ್ ಮಾಡಿ
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

ಹೆಚ್ಚಿನ ಪರೀಕ್ಷೆಗಳು ನಕಾರಾತ್ಮಕ ಸಂದರ್ಭವನ್ನೂ ಪರಿಶೀಲಿಸುತ್ತವೆ; ಹೀಗಾಗಿ ವರ್ತನೆ ಮುರಿದರೆ ಅವು ಸರಿಯಾದ ಕಾರಣಕ್ಕಾಗಿ ವಿಫಲವಾಗುತ್ತವೆ.
ಮುರಿದರೆ.

| ಪರೀಕ್ಷೆ | ಇದು ಸಾಬೀತುಪಡಿಸುವುದು |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | ಆಯ್ಕೆ ಮಾಡದಿದ್ದರೆ, ಕರೆ ಪೂರ್ಣ ಫಲಿತಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ ಮತ್ತು ಕಾರ್ಯ ಸಂಗ್ರಹಣೆ ಖಾಲಿಯಾಗಿಯೇ ಇರುತ್ತದೆ. ಅದೇ ಕರೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿದರೆ ಒಂದು ಕಾರ್ಯ ರಚನೆಯಾಗುತ್ತದೆ. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, ಮತ್ತು `tasks/cancel` ಘೋಷಿಸದ ಕ್ಲೈಂಟ್‌ನಿಂದ ಬಂದವುಗಳು `-32021` ಅನ್ನು ಹಿಂತಿರುಗಿಸಿ ವಿಸ್ತರಣೆಯ ಹೆಸರನ್ನು ಸೂಚಿಸುತ್ತವೆ. ತಿರಸ್ಕರಿಸಿದ ರದ್ದತಿಯು ಯಾವುದೇ ಪರಿಣಾಮ ಬೀರುವುದಿಲ್ಲ. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | ಕಾರ್ಯವಿಲ್ಲದೆ ರನ್ ಆಗಲಾರದ ಕರೆಯನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ; ಯಾವುದೇ ಕಾರ್ಯವೂ ರಚನೆಯಾಗುವುದಿಲ್ಲ. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` 2026-07-28 ರಂದು ವಿಸ್ತರಣೆಯನ್ನು ಪ್ರಕಟಿಸುತ್ತದೆ. ಪೂರ್ವಪ್ರತ್ಯಯವಿಲ್ಲದ ಐಡೆಂಟಿಫೈಯರ್ ಅನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | ಆಯ್ಕೆ ಮಾಡಿದ ಕ್ಲೈಂಟ್‌ಗೆ ತಕ್ಷಣದ ಫಲಿತಾಂಶವನ್ನು ಒದಗಿಸುತ್ತದೆ `word_count` ಮತ್ತು ಕಾರ್ಯವನ್ನು ಒದಗಿಸುತ್ತದೆ `generate_report`. ಅಮಾನ್ಯ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳು ಕಾರ್ಯವಾಗಿ ಅಲ್ಲ, ಪರಿಕರ ದೋಷವಾಗಿ ಹಿಂತಿರುಗುತ್ತವೆ. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` ಕಾರ್ಯದ ಅಂತಿಮ ಫಲಿತಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. |
| `test_task_survives_client_and_server_restart` | ಅದೇ SQLite ಫೈಲ್‌ನಲ್ಲಿರುವ ಹೊಸ ಸರ್ವರ್ ಮತ್ತು ಹೊಸ ಕ್ಲೈಂಟ್, ಉಳಿಸಿದ ಹ್ಯಾಂಡಲ್ ಬಳಸಿ ಕಾರ್ಯವನ್ನು ಪೂರ್ಣಗೊಳಿಸುತ್ತವೆ. ಉಳಿಸಿದ ಹ್ಯಾಂಡಲ್‌ನಲ್ಲಿ ಮಾಲೀಕರ ವಿವರ ಇರುವುದಿಲ್ಲ. ಖಾಲಿ ಸಂಗ್ರಹಣೆಯು "ಕಾರ್ಯ ಕಂಡುಬಂದಿಲ್ಲ" ಎಂದು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | ಜಿಟ್ಟರ್ ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಿ, ನಕಲಿ ಗಡಿಯಾರ ಬಳಸಿದಾಗ, ಕ್ಲೈಂಟ್ ಸೂಚಿಸಿದ ಮಧ್ಯಂತರಗಳಷ್ಟೇ ನಿಖರವಾಗಿ ಕಾಯುತ್ತದೆ (ಇನ್‌ಪುಟ್‌ಗಾಗಿ ಕಾಯುವಾಗ ಮೊದಲು 250 ms, ನಂತರ 1000 ms). ಪ್ರತಿಯೊಂದು `tasks/*` ವಿನಂತಿಯೂ ತನ್ನ ಕಾರ್ಯ ID ಯನ್ನು `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | ನಲ್ಲಿ ಕೊಂಡೊಯ್ಯುತ್ತದೆ. ಅಭ್ಯಾಸ: ಜಿಟ್ಟರ್ ಸಮಯವನ್ನು ಮಾತ್ರ ಹೆಚ್ಚಿಸುತ್ತದೆ ಮತ್ತು 10% ಕ್ಕಿಂತ ಕಡಿಮೆಯೇ ಇರುತ್ತದೆ. ಸೂಚನೆ ಇಲ್ಲದಿದ್ದರೆ, ವಿಳಂಬವು ದ್ವಿಗುಣಗೊಳ್ಳುತ್ತಾ 30 ಸೆಕೆಂಡ್‌ಗಳವರೆಗೆ ತಲುಪುತ್ತದೆ. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | ತಪ್ಪಾದ ಅಥವಾ ಇಲ್ಲದ `Mcp-Name` HTTP 400 ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ ಮತ್ತು `-32020`. ಸರಿಯಾದದ್ದು ಕಾರ್ಯವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` ಉತ್ತರಿಸುತ್ತದೆ `approval-1`, ಕಾರ್ಯವು ಪುನರಾರಂಭಗೊಂಡು ಪೂರ್ಣಗೊಳ್ಳುತ್ತದೆ. ತಿಳಿಯದ ಮತ್ತು ಪುನರಾವರ್ತಿತ ಕೀಗಳನ್ನು ನಿರ್ಲಕ್ಷಿಸಲಾಗುತ್ತದೆ. |
| `test_declined_input_completes_with_tool_error_not_failed` | ತಿರಸ್ಕರಿಸಿದ ಅನುಮೋದನೆಯು ಅಂತ್ಯಗೊಳ್ಳುವುದು `completed` ಆಗಿ, ಜೊತೆಗೆ `isError: true`, ಆದರೆ `failed`. |
| `test_completed_task_carries_the_tool_result` | ಪೂರ್ಣಗೊಂಡ ಕಾರ್ಯವು ಪರಿಕರದ ಫಲಿತಾಂಶವನ್ನು ಹೊಂದಿರುತ್ತದೆ. ಚಾಲನೆಯಲ್ಲಿರುವ ಕಾರ್ಯಕ್ಕೆ ಇನ್ನೂ ಫಲಿತಾಂಶವಿರುವುದಿಲ್ಲ. |
| `test_failed_task_carries_the_json_rpc_error` | ವಿಫಲವಾದ ಕಾರ್ಯವು `-32603` ಮತ್ತು ಸ್ಥಿತಿ ಸಂದೇಶವನ್ನು ಹೊಂದಿರುತ್ತದೆ. `final_result` ಅದನ್ನು ಎತ್ತುತ್ತದೆ. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | ರದ್ದತಿ ಅಂಗೀಕಾರದ ನಂತರವೂ ಕಾರ್ಯವು ಇನ್ನೂ `working`ಆಗಿರುತ್ತದೆ. ಅದು `cancelled` ಮುಂದಿನ ಹಂತದ ನಂತರವಷ್ಟೇ |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | ಪೂರ್ಣಗೊಂಡ ಕಾರ್ಯವನ್ನು ರದ್ದುಗೊಳಿಸಿದರೂ ಅದು `completed`ಆಗಿಯೇ ಉಳಿಯುತ್ತದೆ. ಇನ್‌ಪುಟ್‌ಗಾಗಿ ಕಾಯುತ್ತಿರುವ ಕಾರ್ಯವು ತಕ್ಷಣ ರದ್ದುಗೊಳ್ಳುತ್ತದೆ. |
| `test_different_principal_is_denied_the_handle` | ಸರಿಯಾದ ಕಾರ್ಯ ID ಹೊಂದಿರುವ ಬೇರೆ ಕರೆ ಮಾಡಿದವರಿಗೆ, ಮೂರು ಕಾರ್ಯ ವಿಧಾನಗಳಲ್ಲಿಯೂ "ಕಾರ್ಯ ಕಂಡುಬಂದಿಲ್ಲ" ಎಂದು ಸಿಗುತ್ತದೆ. ಮಾಲೀಕರ ಕಾರ್ಯವು ಇನ್ನೂ ಪೂರ್ಣಗೊಳ್ಳುತ್ತದೆ. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | ತಿಳಿಯದ ಮತ್ತು ಅವಧಿ ಮೀರಿದ ಕಾರ್ಯ ID ಗಳು ಹಿಂತಿರುಗಿಸುವುದು `-32602`, ಮತ್ತು ಅವಧಿ ಮೀರಿದ ಕಾರ್ಯವನ್ನು ಅಳಿಸಲಾಗುತ್ತದೆ. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | ದಾಖಲಿಸಲಾದ ಟ್ರೇಸ್ ಪ್ರತಿಯೊಂದು ವಿನಂತಿಯಲ್ಲೂ 2026-07-28 ಅನ್ನು ಕಳುಹಿಸಿದೆ. ಹಳೆಯ ಆವೃತ್ತಿ ಅಥವಾ ಇಲ್ಲದ `Mcp-Name` ಅನ್ನು ಪತ್ತೆಹಚ್ಚಲಾಗುತ್ತದೆ. |
| `test_fresh_capture_matches_the_committed_trace` | ಹೊಸ ಕ್ಯಾಪ್ಚರ್ ದಾಖಲಿಸಲಾದ ಟ್ರೇಸ್‌ಗೆ ಹೊಂದುತ್ತದೆ. |
| `test_documented_client_resumes_in_new_processes` | `client.py` ನಿಜವಾದ ಉಪಪ್ರಕ್ರಿಯೆಗಳಲ್ಲಿ ರನ್ ಆಗುತ್ತದೆ, ಮೊದಲು ತೋರಿಸಿದ ವರದಿಯನ್ನು ಮುದ್ರಿಸುತ್ತದೆ ಮತ್ತು ತನ್ನ ಸ್ಥಿತಿ ಡೈರೆಕ್ಟರಿಯನ್ನು ತೆಗೆದುಹಾಕುತ್ತದೆ. |

## ದೋಷನಿವಾರಣೆ

| ಲಕ್ಷಣ | ಕಾರಣ ಮತ್ತು ಪರಿಹಾರ |
| --- | --- |
| `-32021` "ಕ್ಲೈಂಟ್ ಅಗತ್ಯವಿರುವ ವಿಸ್ತರಣೆಯನ್ನು ಘೋಷಿಸಿಲ್ಲ" | ವಿನಂತಿಯು ಘೋಷಿಸಿಲ್ಲ `io.modelcontextprotocol/tasks`. ಇದನ್ನು ನೀಡಿ `extensions=[TasksClientExtension()]` ಗೆ `Client`. ಘೋಷಣೆ ಪ್ರತಿ ವಿನಂತಿಗೆ ಅನ್ವಯಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ ಪ್ರತಿಯೊಂದು ಕಾರ್ಯ ವಿನಂತಿಯಲ್ಲೂ ಇದನ್ನು ಸೇರಿಸಬೇಕು. |
| `-32602` "ಕಾರ್ಯವನ್ನು ಹಿಂಪಡೆಯಲು ವಿಫಲವಾಗಿದೆ: ಕಾರ್ಯ ಕಂಡುಬಂದಿಲ್ಲ" | ID ತಪ್ಪಾಗಿದೆ, ಕಾರ್ಯವು ಬೇರೆ ಕರೆ ಮಾಡಿದವರಿಗೆ ಸೇರಿದೆ, ಅಥವಾ ಸರ್ವರ್ ಬೇರೆ `--db` ಫೈಲ್‌ನೊಂದಿಗೆ ಪ್ರಾರಂಭಿಸಲಾಗಿದೆ. |
| `-32602` "ಕಾರ್ಯವನ್ನು ಹಿಂಪಡೆಯಲು ವಿಫಲವಾಗಿದೆ: ಕಾರ್ಯದ ಅವಧಿ ಮುಗಿದಿದೆ" | ಕಾರ್ಯದ 15 ನಿಮಿಷಗಳ TTL ಮುಗಿದಿದೆ. ಹೊಸ ಕಾರ್ಯವನ್ನು ಪ್ರಾರಂಭಿಸಿ. |
| ಇದರೊಂದಿಗೆ HTTP 400 `-32020` | `Mcp-Name` ಹೊಂದಿಕೆಯಾಗುವುದಿಲ್ಲ `params.taskId`. ಇಲ್ಲಿಂದ ಕಾರ್ಯ ವಿನಂತಿಯ ಮಾದರಿಗಳನ್ನು ಕಳುಹಿಸಿ `client.py`, ಅವು ನಿಮಗಾಗಿ ಹೆಡರ್ ಅನ್ನು ಹೊಂದಿಸುತ್ತವೆ. |
| `UnexpectedClaimedResult` | ನೀವು ಕರೆ ಮಾಡಿದ್ದೀರಿ `session.call_tool` ಇಲ್ಲದ ಕಾರ್ಯ ಫಲಿತಾಂಶದ ಮೇಲೆ `allow_claimed=True`. ಬಳಸಿ `Client.call_tool`, ಅಥವಾ ನೀಡಿ `allow_claimed=True` ಮತ್ತು ಹ್ಯಾಂಡಲ್ ಅನ್ನು ನೀವೇ ನಿರ್ವಹಿಸಿ. |
| `test_fresh_capture_matches_the_committed_trace` SDK ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡಿದ ನಂತರ ವಿಫಲವಾಗುತ್ತದೆ | ಟ್ರೇಸ್‌ನಲ್ಲಿ SDKಯ ಕ್ಲೈಂಟ್ ಹೆಸರು ಮತ್ತು ಆವೃತ್ತಿ ದಾಖಲಾಗುತ್ತದೆ. ಇದನ್ನು ಬಳಸಿ ಮರುಸೃಷ್ಟಿಸಿ `python -W error wire_trace.py` ಮತ್ತು diff ಅನ್ನು ಪರಿಶೀಲಿಸಿ. |

## ಇದು ಯಾವುದನ್ನು ಬದಲಿಸುತ್ತದೆ

2025-11-25ರ ನಿರ್ದಿಷ್ಟತೆಯಲ್ಲಿ ಪ್ರಾಯೋಗಿಕ
[tasks ಉಪಯುಕ್ತತೆ](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
ಕೋರ್ ಪ್ರೋಟೋಕಾಲ್‌ನಲ್ಲಿ ಇತ್ತು. ಇದು ವಿನಂತಿಯಲ್ಲಿ `task` ಪ್ಯಾರಾಮೀಟರ್, ನಿರ್ಬಂಧಿಸುವ
`tasks/result` ವಿಧಾನ ಮತ್ತು `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) ಸ್ಥಳಾಂತರಿಸಿತು
tasks ಅನ್ನು ಈ extensionಗೆ ಸ್ಥಳಾಂತರಿಸಿ ವಿನ್ಯಾಸವನ್ನು ಬದಲಿಸಿತು:

- ಸರ್ವರ್ ಪ್ರತಿ ವಿನಂತಿಗೆ task ಹಿಂತಿರುಗಿಸಬೇಕೇ ಎಂಬುದನ್ನು ನಿರ್ಧರಿಸುತ್ತದೆ. ಕ್ಲೈಂಟ್ ಕೇವಲ
  ಒಂದನ್ನು ನಿರ್ವಹಿಸಬಲ್ಲುದಾಗಿ ಘೋಷಿಸುತ್ತದೆ.
- `tasks/get` ಅಂತಿಮ ಫಲಿತಾಂಶವನ್ನು ನೇರವಾಗಿಯೇ ಹಿಂತಿರುಗಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ `tasks/result`.
- ಇಲ್ಲ `tasks/list`, ಆದ್ದರಿಂದ ಒಬ್ಬ ಕರೆಗಾರನಿಗೆ ಇನ್ನೊಬ್ಬ ಕರೆಗಾರನ
  tasks ಅನ್ನು ಪತ್ತೆಹಚ್ಚಲು ಸಾಧ್ಯವಿಲ್ಲ.
- ನಡೆಯುತ್ತಿರುವಾಗಿನ ಇನ್‌ಪುಟ್‌ಗಾಗಿ `inputRequests` ಮತ್ತು `tasks/update`ಅದೇ ರೂಪಗಳನ್ನು ಬಳಸುತ್ತದೆ
  ಬಹು ಸುತ್ತಿನ ವಿನಂತಿಗಳಲ್ಲಿರುವಂತೆ.

ಈ extension ಪ್ರಾಯೋಗಿಕ ಆವೃತ್ತಿಯೊಂದಿಗೆ wire-compatible ಅಲ್ಲ. ಹಳೆಯ
ನಕಲಿಸಬೇಡಿ `tasks/result` ಅಥವಾ `tasks/list` ಉದಾಹರಣೆಗಳನ್ನು ಪ್ರಸ್ತುತ
ಅನುಷ್ಠಾನಕ್ಕೆ. ಈ ಲ್ಯಾಬ್‌ನ ಸರ್ವರ್ ಎರಡೂ ವಿಧಾನಗಳಿಗೆ `-32601` ಕಂಡುಬಂದಿಲ್ಲ
.

ಈ ಲ್ಯಾಬ್‌ನಲ್ಲಿನ ಪ್ರಾಯೋಗಿಕ ಅನುಭವವು
[ಸುಧಾರಿತ ಪ್ರೋಟೋಕಾಲ್ ವೈಶಿಷ್ಟ್ಯಗಳು](../mcp-protocol-features/README.md#logging-and-extensions),
ಯೋಜಿತವಾಗಿ Tasks ಅನ್ನು ಪ್ರಕಟಿಸದ ವಿಭಾಗಕ್ಕೆ ಮುಂದುವರಿದ ಭಾಗವಾಗಿದೆ. ಇತರ Beta extensions ಕುರಿತು, ನೋಡಿ
[Beta extensions](../mcp-beta-extensions/README.md).

## ಮಿತಿಗಳು

ಈ ಭಾಗಗಳನ್ನು ಪರೀಕ್ಷಿಸಲಾಗಿಲ್ಲ. ಇವುಗಳನ್ನು **ಪರಿಶೀಲಿಸದವು**.

- ಇತರ ಭಾಷೆಗಳು. ಇಲ್ಲಿ Python ಪರಿಹಾರವನ್ನು ಮಾತ್ರ ದಾಖಲಿಸಲಾಗಿದೆ.
- ನೈಜ OAuth, TLS ಮತ್ತು ನೆಟ್‌ವರ್ಕ್ ಲಿಸನರ್‌ಗಳು. HTTP ಪರೀಕ್ಷೆಗಳು ಇನ್-ಮೆಮೊರಿ
  ASGI ಸಾರಿಗೆ ಮತ್ತು ಸ್ಥಿರ ಡೆಮೊ ಟೋಕನ್‌ಗಳನ್ನು ಬಳಸುತ್ತವೆ.
- `notifications/tasks` ಮೂಲಕ `subscriptions/listen`. ಸರ್ವರ್ **ಮಾಡಬಹುದು** ತಳ್ಳಬಹುದು
  task ಸ್ಥಿತಿಯನ್ನು ಈ ರೀತಿಯಲ್ಲಿ, ಆದರೆ ಈ ಲ್ಯಾಬ್‌ನಲ್ಲಿ ಕೇವಲ ಪೋಲಿಂಗ್ ಮಾಡಲಾಗುತ್ತದೆ.
- ಇದಕ್ಕಿಂತ ವೇಗವಾಗಿ ಪೋಲ್ ಮಾಡುವ ಕ್ಲೈಂಟ್‌ಗಳಿಗೆ ಸರ್ವರ್-ಸೈಡ್ ದರ ಮಿತಿಗೊಳಿಸುವಿಕೆ
  `pollIntervalMs`.
- ಇದರ ಮೂಲಕ ರೌಟಿಂಗ್ `Mcp-Name` ಹಲವು ಸರ್ವರ್ ಇನ್‌ಸ್ಟಾನ್ಸ್‌ಗಳಾದ್ಯಂತ.
- ಇವುಗಳ `-32601` ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು `tasks/result` ಮತ್ತು `tasks/list` ಪರಿಶೀಲಿಸಲಾಗಿದೆ
  ಪರೀಕ್ಷೆಯ ಮೂಲಕವಲ್ಲ, ಕೈಯಾರೆ ಮಾಡಿದ ವಿನಂತಿಯ ಮೂಲಕ.

## ಮೂಲದ ಮಾಹಿತಿ

- [Tasks extension ಅವಲೋಕನ](https://modelcontextprotocol.io/extensions/tasks/overview)
  ಮತ್ತು [extensions ಅವಲೋಕನ](https://modelcontextprotocol.io/extensions/overview),
  ಇದು Beta ಹಂತವನ್ನು ಸೂಚಿಸುತ್ತದೆ. ಹಂತಗಳನ್ನು ಹೀಗೆ ವ್ಯಾಖ್ಯಾನಿಸಲಾಗಿದೆ:
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- ಇಲ್ಲಿಗೆ ನಿಗದಿಪಡಿಸಲಾದ Tasks ನಿರ್ದಿಷ್ಟತೆ ಮತ್ತು ಸ್ಕೀಮಾ `modelcontextprotocol/ext-tasks`
  ಕಮಿಟ್ `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  ಮತ್ತು
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks extension](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  ಮತ್ತು [SEP-2133: Extensions](https://modelcontextprotocol.io/seps/2133-extensions).
- Core 2026-07-28 ಪುಟಗಳು:
  [extension ಸಮಾಲೋಚನೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [ದೋಷ ಸಂಕೇತಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  ಮತ್ತು [Streamable HTTP ಸರ್ವರ್ ಮೌಲ್ಯೀಕರಣ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (ಸ್ಥಾಪಿತ wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` ನಿರ್ವಹಣೆ),
  `mcp/server/request_state.py` (`authenticated_principal`), ಮತ್ತು
  `mcp_types/_types.py` (2025-11-25ರಲ್ಲಷ್ಟೇ ಇರುವ task ಪ್ರಕಾರಗಳು).

ಇಲ್ಲಿಗೆ ಹಿಂತಿರುಗಿ: [ಮಾಡ್ಯೂಲ್ ಕಲಿಕಾ ಮಾರ್ಗ](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->