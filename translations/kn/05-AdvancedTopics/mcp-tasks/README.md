# ಕಾರ್ಯಗಳ ವಿಸ್ತರಣೆ: ಪ್ರಾಮಿಸ್ ಅಲ್ಲ, ಕಾರ್ಯವೊಂದನ್ನು ಹಿಂತಿರುಗಿಸಿ

ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಕೆಲವು ಟೂಲ್ ಕರೆಗಳಿಗೆ ಕ್ಲೈಂಟ್ ಕಾಯಬೇಕಾದ ಅವಧಿಗಿಂತ ಹೆಚ್ಚು ಸಮಯ ಬೇಕಾಗುತ್ತದೆ. Tasks
ವಿಸ್ತರಣೆಯೊಂದಿಗೆ, ಸರ್ವರ್ `tools/call` ಬದಲಿಗೆ ಕಾರ್ಯದ ಹ್ಯಾಂಡಲ್‌ನೊಂದಿಗೆ
ಪ್ರತಿಕ್ರಿಯಿಸಬಹುದು. ನಿಮ್ಮ ಕ್ಲೈಂಟ್ ಆ ಹ್ಯಾಂಡಲ್ ಅನ್ನು ಉಳಿಸಿ, ಸಂಪರ್ಕ ಕಡಿತಗೊಳಿಸಿ, ನಂತರ ಮತ್ತೆ ಕೇಳುತ್ತದೆ.
ಅದು ಮರುಪ್ರಾರಂಭವಾದ ನಂತರವೂ ಕೇಳಬಹುದು.

ಕಾರ್ಯವನ್ನು ಬಟ್ಟೆ ಒಪ್ಪಿಸುವಾಗ ಸಿಗುವ ಟೋಕನ್‌ನಂತೆ ಭಾವಿಸಿ. ನೀವು ನಿಮ್ಮ ಕೋಟ್ ಒಪ್ಪಿಸಿ, ಕೌಂಟರ್ ಬಳಿ ಕಾಯುವ ಬದಲು
ಟೋಕನ್ ಪಡೆಯುತ್ತೀರಿ. ನೀವು ಹೊರಗೆ ಹೋಗಿ, ಟೋಕನ್ ಮಾತ್ರ ತೆಗೆದುಕೊಂಡು ಮರಳಿ ಬಂದು, ನಿಮ್ಮ ಕೋಟ್ ಸಿದ್ಧವಾಗಿದೆಯೇ ಎಂದು
ಕೇಳಬಹುದು. ಆದರೆ ಆ ಟೋಕನ್ ನಿಮ್ಮದೇ ಕೋಟ್ ಎಂಬುದನ್ನು ಸಾಬೀತುಪಡಿಸುವುದಿಲ್ಲ; ಆದ್ದರಿಂದ ಪರಿಚಾರಕ ಇನ್ನೂ ನೀವು ಯಾರೆಂದು
ಪರಿಶೀಲಿಸುತ್ತಾನೆ.

> [!IMPORTANT]
> Tasks ಒಂದು ಅಧಿಕೃತ MCP **ವಿಸ್ತರಣೆ**, ಆದರೆ ಇದು ಮೂಲ ಪ್ರೋಟೋಕಾಲ್‌ನ ಭಾಗವಲ್ಲ. ಇದರ
> [ವಿಸ್ತರಣೆಗಳ ಅವಲೋಕನ](https://modelcontextprotocol.io/extensions/overview)
> ಇದನ್ನು **ಬೀಟಾ**, ಮೂಲ ಪ್ರೋಟೋಕಾಲ್‌ಗೆ ಸೇರುವ ಹಾದಿಯಲ್ಲಿರುವುದಾಗಿ (2026-12-04ರಂದು ಪರಿಶೀಲಿಸಲಾಗಿದೆ; ಆ ಪುಟವು
> ಹಂತಕ್ಕೆ ದಿನಾಂಕ ನೀಡುವುದಿಲ್ಲ). ಕ್ಲೈಂಟ್‌ಗಳು ಮತ್ತು ಸರ್ವರ್‌ಗಳು ಅದನ್ನು ಮಾತುಕತೆಯ ಮೂಲಕ ಒಪ್ಪಿಕೊಂಡ ನಂತರವೇ ಬಳಸುತ್ತವೆ.
> Python SDK 2.3.0ನಲ್ಲಿ Tasks‌ನ ಅಂತರ್ನಿರ್ಮಿತ ಅನುಷ್ಠಾನವಿಲ್ಲ.
> ಅದರಲ್ಲಿರುವ ಕಾರ್ಯದ ಪ್ರಕಾರಗಳು ಹಳೆಯ 2025-11-25ರ ಪ್ರಾಯೋಗಿಕ ಪ್ರಕಾರಗಳು ಮಾತ್ರ. ಈ ಲ್ಯಾಬ್
> SDKಯ ವಿಸ್ತರಣೆ
> ಹುಕ್‌ಗಳನ್ನು ಬಳಸಿ ವಿಸ್ತರಣೆಯ ವೈರ್ ಒಪ್ಪಂದವನ್ನು ತಾನೇ ಅನುಷ್ಠಾನಗೊಳಿಸುತ್ತದೆ: `Extension` ಮತ್ತು `MethodBinding` ಸರ್ವರ್‌ನಲ್ಲಿ, ಹಾಗೆಯೇ `ClientExtension`
> ಮತ್ತು `ResultClaim` ಕ್ಲೈಂಟ್‌ನಲ್ಲಿ.

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

- ಪ್ರತಿ ವಿನಂತಿಗೆ `io.modelcontextprotocol/tasks` ಅನ್ನು ಆಯ್ದುಕೊಳ್ಳಿ, ಮತ್ತು
  ಆಯ್ಕೆ ಮಾಡದ ಕ್ಲೈಂಟ್‌ಗಾಗಿ ಸರ್ವರ್ ಎಂದಿಗೂ Tasks ಬಳಸುವುದಿಲ್ಲ ಎಂಬುದನ್ನು ತೋರಿಸಿ.
- ಒಂದೇ ಟೂಲ್‌ನಿಂದ ಬರುವ ಎರಡೂ ಫಲಿತಾಂಶ ರೂಪಗಳನ್ನು ನಿರ್ವಹಿಸಿ: ತಕ್ಷಣದ `CallToolResult` ಮತ್ತು
  ಒಂದು `CreateTaskResult` ಸಹಿತ `resultType: "task"`.
- ಕಾರ್ಯದ ಹ್ಯಾಂಡಲ್ ಉಳಿಸಿ, ಕ್ಲೈಂಟ್ ಮತ್ತು ಸರ್ವರ್ ಮರುಪ್ರಾರಂಭಿಸಿ, ಅದೇ ಹ್ಯಾಂಡಲ್ ಅನ್ನು ಅಂತಿಮ ಸ್ಥಿತಿವರೆಗೆ
  ಇದರೊಂದಿಗೆ ಪರಿಶೀಲಿಸಿ `tasks/get`.
- ಸರ್ವರ್ ಸೂಚಿಸಿದ `pollIntervalMs`ಅನ್ನು ಪಾಲಿಸಿ, ಸರ್ವರ್ ಯಾವುದನ್ನೂ ಸೂಚಿಸದಿದ್ದರೆ ಜಿಟ್ಟರ್‌ಯುಕ್ತ ಬ್ಯಾಕ್‌ಆಫ್ ಬಳಸಿ
  .
- ಕಾರ್ಯ ನಡೆಯುತ್ತಿರುವಾಗ ಬರುವ ಇನ್‌ಪುಟ್ ವಿನಂತಿಗೆ `tasks/update`.
- ಪ್ರತಿಕ್ರಿಯಿಸಿ. ಅಂತಿಮ ಫಲಿತಾಂಶಗಳು ಮತ್ತು ದೋಷಗಳನ್ನು ಓದಿ, ಮತ್ತು `tasks/cancel` ಅನ್ನು ವಿನಂತಿಯಾಗಿ ಪರಿಗಣಿಸಿ
  ಖಾತರಿಯಾಗಿ ಅಲ್ಲ.
- ಬೇರೆ ಕರೆ ಮಾಡುವವರಿಗೆ ಕಾರ್ಯದ ಹ್ಯಾಂಡಲ್ ನಿರಾಕರಿಸಿ.
- SEP-2133ನ ಸಾಮಾನ್ಯ ವಿಸ್ತರಣೆ ಮಾತುಕತೆ ನಿಯಮಗಳನ್ನು Tasks ಮಾತ್ರವಲ್ಲದೆ ಯಾವುದೇ
  ವಿಸ್ತರಣೆಗೆ ಅನ್ವಯಿಸಿ.

## ಪೂರ್ವಾಪೇಕ್ಷೆಗಳು

ಪೂರ್ಣಗೊಳಿಸಿ [ಸ್ಥಿತಿರಹಿತ ವಿನಂತಿಗಳು](../../03-GettingStarted/17-stateless-core/README.md),
[ಬಹು ಸುತ್ತಿನ ವಿನಂತಿಗಳು](../../03-GettingStarted/18-multi-round-trip/README.md),
ಮತ್ತು [ಸುಧಾರಿತ ಪ್ರೋಟೋಕಾಲ್ ವೈಶಿಷ್ಟ್ಯಗಳು](../mcp-protocol-features/README.md).
ಬಹು ಸುತ್ತಿನ ಪಾಠವು ವಿವರಿಸುತ್ತದೆ `inputRequests` ಮತ್ತು `inputResponses`ಅನ್ನು, ಇವನ್ನೇ
Tasks ಮರುಬಳಕೆ ಮಾಡುತ್ತದೆ.

| ಭಾಷೆ | ರನ್‌ಟೈಮ್ | ನಿರ್ದಿಷ್ಟ SDK | ಸೂಚನೆಗಳು |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python ಪರಿಹಾರ](solution/python/README.md) |

ಕ್ಲೌಡ್ ಸಂಪನ್ಮೂಲಗಳು ಅಥವಾ ಮಾದರಿ ರುಜುವಾತುಗಳು ಅಗತ್ಯವಿಲ್ಲ. ಡೆಮೊವು
stdio ಸಾರಿಗೆಯನ್ನು ಬಳಸುತ್ತದೆ. ಪರೀಕ್ಷೆಗಳು ಸರ್ವರ್ ಅನ್ನು Streamable HTTP ಮೂಲಕವೂ, ಸ್ಮೃತಿಯಲ್ಲಿಯೇ, ಇಬ್ಬರು ಡೆಮೊ ಕರೆದಾರರೊಂದಿಗೆ ನಡೆಸುತ್ತವೆ.
ಸುಮಾರು 60ರಿಂದ 75 ನಿಮಿಷ ಮೀಸಲಿಡಿ.

## ಕಾರ್ಯವನ್ನು ಯಾವಾಗ ಬಳಸಬೇಕು ಎಂದು ತಿಳಿಯಿರಿ

ಹಲವು MCP ವೈಶಿಷ್ಟ್ಯಗಳು ಕೆಲಸಕ್ಕೆ ಸಮಯ ಬೇಕಾಗುತ್ತದೆ ಎಂಬ ಪರಿಸ್ಥಿತಿಯನ್ನು ನಿರ್ವಹಿಸುತ್ತವೆ. ಅವು ಬೇರೆ ಬೇರೆ
ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸುತ್ತವೆ.

| ವಿಧಾನ | ಇದು ಉತ್ತರಿಸುವ ಪ್ರಶ್ನೆ | ಇದು ಎಷ್ಟು ಕಾಲ ಇರುತ್ತದೆ |
| --- | --- | --- |
| ಪ್ರಗತಿ ಅಧಿಸೂಚನೆಗಳು | ಈ ವಿನಂತಿ ಹೇಗೆ ನಡೆಯುತ್ತಿದೆ? | ವಿನಂತಿಯ ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮ್ ತೆರೆದಿರುವಾಗ ಮಾತ್ರ. ನೋಡಿ [ಸುಧಾರಿತ ಪ್ರೋಟೋಕಾಲ್ ವೈಶಿಷ್ಟ್ಯಗಳು](../mcp-protocol-features/README.md#progress-and-cancellation). |
| ಚಂದಾದಾರಿಕೆಗಳು | ಕ್ಯಾಟಲಾಗ್ ಬದಲಾದಾಗ ನನಗೆ ತಿಳಿಸಿ. | ಒಂದು `subscriptions/listen` ಸ್ಟ್ರೀಮ್ ತೆರೆದಿರುವಾಗ ಮಾತ್ರ. ನೋಡಿ [ಚಂದಾದಾರಿಕೆಗಳು](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | ನಾನು ನಂತರ ಮತ್ತೆ ಕೇಳುತ್ತೇನೆ. | ಸರ್ವರ್ ಕಾರ್ಯದ ಸ್ಥಿತಿಯನ್ನು ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ; ಆದ್ದರಿಂದ TTL ಮುಗಿಯುವವರೆಗೆ ಸಂಪರ್ಕ ಕಡಿತವಾದರೂ ಅದು ಉಳಿಯುತ್ತದೆ. |
| ಐಡೆಂಪೊಟೆನ್ಸಿ ಕೀ ಅಥವಾ ಕಾರ್ಯಾಚರಣೆ ಕೀ | ನೀವು ಇದನ್ನು ಈಗಾಗಲೇ ಮಾಡಿದ್ದೀರಾ? | ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಅದನ್ನು ಸಂಗ್ರಹಿಸಿಟ್ಟಿರುವವರೆಗೆ. ಇದು ಅಪ್ಲಿಕೇಶನ್ ವಿನ್ಯಾಸದ ಆಯ್ಕೆ, MCP ವೈಶಿಷ್ಟ್ಯವಲ್ಲ. |

ಐಡೆಂಪೊಟೆನ್ಸಿ ಕೀ ಮರುಪ್ರಯತ್ನಿಸಿದ ಕರೆಯಿಂದ ಅಡ್ಡ ಪರಿಣಾಮ ಮತ್ತೆ ಸಂಭವಿಸುವುದನ್ನು ತಡೆಯುತ್ತದೆ. ಟೂಲ್ ಪಠ್ಯವಾಗಿ ಹಿಂತಿರುಗಿಸುವ ಕಾರ್ಯದ
ID ಸಾಮಾನ್ಯ ಫಲಿತಾಂಶದೊಳಗಿನ ವಿಷಯವಷ್ಟೇ. ಎರಡೂ
ಸಂದರ್ಭಗಳಲ್ಲಿ, ಸಾಮಾನ್ಯ MCP ಕ್ಲೈಂಟ್ ಫಲಿತಾಂಶವನ್ನು ಪರಿಶೀಲಿಸಲು ಮತ್ತೆ ಕೇಳಲು ಸಾಧ್ಯವಿಲ್ಲ; ಸರ್ವರ್ ಎಂದಿಗೂ
ಹಿಂತಿರುಗಿಸುವುದಿಲ್ಲ `resultType: "task"`. Tasks ಇದ್ದಾಗ, ಪ್ರೋಟೋಕಾಲ್‌ನಲ್ಲೇ
ಹ್ಯಾಂಡಲ್, ಪರಿಶೀಲಿಸುವ ವಿಧಾನ, ಇನ್‌ಪುಟ್ ವಿನಿಮಯ ಮತ್ತು ಅಂತಿಮ ಸ್ಥಿತಿಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಲಾಗಿದೆ; ಆದ್ದರಿಂದ
ವಿಸ್ತರಣೆಯನ್ನು ಬೆಂಬಲಿಸುವ ಯಾವುದೇ ಕ್ಲೈಂಟ್ ಕಾರ್ಯವನ್ನು ಮುಂದುವರಿಸಬಹುದು.

## ವಿಸ್ತರಣೆಯ ಬಗ್ಗೆ ಮಾತುಕತೆ ನಡೆಸಿ

ನೀವು ಯಾವ ವಿಸ್ತರಣೆಯನ್ನು ಬಳಸಿದರೂ, ವಿಸ್ತರಣೆಗಳಿಗೆ ಒಂದೇ ನಿಯಮಗಳು ಅನ್ವಯಿಸುತ್ತವೆ. ಇದರ
[ಆವೃತ್ತೀಕರಣ ಪುಟ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
ಹೀಗೆ ಹೇಳುತ್ತದೆ:

- ವಿಸ್ತರಣೆ ಗುರುತಿಸುವಿಕೆಗಳು **ಕಡ್ಡಾಯವಾಗಿ** ಅನ್ನು ಪಾಲಿಸಬೇಕು `_meta` ಕೀ ಹೆಸರುಕರಣ ನಿಯಮಗಳು, ಮತ್ತು ಅವುಗಳಲ್ಲಿ
  ಕಡ್ಡಾಯ ಪೂರ್ವಪ್ರತ್ಯಯವಿರಬೇಕು. ಕೇವಲ `tasks` ನಂತಹ ಗುರುತಿಸುವಿಕೆ ಮಾನ್ಯವಲ್ಲ.
- ಒಂದು ಪಕ್ಷವು ವಿಸ್ತರಣೆಯನ್ನು ಬೆಂಬಲಿಸಿದರೂ ಇನ್ನೊಂದು ಪಕ್ಷ ಬೆಂಬಲಿಸದಿದ್ದರೆ, ಬೆಂಬಲಿಸುವ
  ಪಕ್ಷವು **ಕಡ್ಡಾಯವಾಗಿ** ಮೂಲ ಪ್ರೋಟೋಕಾಲ್‌ನ ವರ್ತನೆಗೆ ಹಿಂತಿರುಗಬೇಕು ಅಥವಾ
  ಸೂಕ್ತ ದೋಷದೊಂದಿಗೆ ವಿನಂತಿಯನ್ನು ತಿರಸ್ಕರಿಸಬೇಕು.
- ವಿಸ್ತರಣೆಗಳು **ಮಾಡಬೇಕು** ತಾವು ನಿರೀಕ್ಷಿಸುವ ಪರ್ಯಾಯ ವರ್ತನೆಯನ್ನು ದಾಖಲಿಸಬೇಕು.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) ಇದನ್ನೂ ಸೇರಿಸುತ್ತದೆ:
ವಿಕ್ರೇತೃ ಪೂರ್ವಪ್ರತ್ಯಯವು **ಮಾಡಬೇಕು** ಡೊಮೇನ್ ಹೆಸರನ್ನು ಹಿಮ್ಮುಖ ಕ್ರಮದಲ್ಲಿ ಹೊಂದಿರಬೇಕು; ಉದಾಹರಣೆಗೆ
`io.modelcontextprotocol` ಅಥವಾ `com.example`. ಅಧಿಕೃತ ವಿಸ್ತರಣೆಗಳು
`io.modelcontextprotocol` ಪೂರ್ವಪ್ರತ್ಯಯವನ್ನು ಬಳಸುತ್ತವೆ.

2026-07-28ರಲ್ಲಿ ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಇಲ್ಲ; ಆದ್ದರಿಂದ ಪ್ರತಿ ವಿನಂತಿಯಲ್ಲೂ ಮಾತುಕತೆ ನಡೆಯುತ್ತದೆ.
ಕ್ಲೈಂಟ್ ವಿನಂತಿಯ `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

ಅಡಿಯಲ್ಲಿ ಸರ್ವರ್ ಅದೇ ಗುರುತಿಸುವಿಕೆಯನ್ನು ಪ್ರಕಟಿಸುತ್ತದೆ `capabilities.extensions` ಇದರ
ಫಲಿತಾಂಶದಲ್ಲಿ. ಅದರ ಮೌಲ್ಯ `server/discover` ಇಂತಿರುತ್ತದೆ: `{}` ಬೆಂಬಲಿತವಾಗಿದೆ, ಯಾವುದೇ ಸೆಟ್ಟಿಂಗ್‌ಗಳಿಲ್ಲ.

ಈ ಲ್ಯಾಬ್ ತನ್ನ ಪರ್ಯಾಯ ವರ್ತನೆಯನ್ನು ಹೀಗೆ ದಾಖಲಿಸುತ್ತದೆ:

| ಕ್ಲೈಂಟ್ Tasks ಘೋಷಿಸದೆ ಕರೆ ಮಾಡಿದರೆ... | ಸರ್ವರ್... | ಕಾರಣ |
| --- | --- | --- |
| `generate_report` | ವರದಿಯನ್ನು ಸಿಂಕ್ರೋನಸ್ ಆಗಿ ನಡೆಸಿ, ಸಾಮಾನ್ಯ ಪೂರ್ಣ ಫಲಿತಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. | ಮೂಲ ವರ್ತನೆಗೆ ಹಿಂತಿರುಗುವುದು ಸಾಧ್ಯ; ಆದ್ದರಿಂದ ಸರ್ವರ್ ಸುಗಮವಾಗಿ ಪರ್ಯಾಯಕ್ಕೆ ಇಳಿಯುತ್ತದೆ. |
| `generate_report` ಜೊತೆಗೆ `require_approval: true` | ದೋಷವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ `-32021` ಜೊತೆಗೆ `data.requiredCapabilities.extensions`. | ಕಾರ್ಯ ನಡೆಯುವಾಗ ಅನುಮೋದನೆ ಅಗತ್ಯವಿದೆ; ಆದ್ದರಿಂದ ಸರ್ವರ್ ವಿನಂತಿಯನ್ನು ತಿರಸ್ಕರಿಸಬೇಕು. |
| `tasks/get`, `tasks/update`, ಅಥವಾ `tasks/cancel` | ದೋಷವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ `-32021`. | ವಿಸ್ತರಣೆಯನ್ನು ಘೋಷಿಸದ ಕ್ಲೈಂಟ್‌ಗಳಿಗೆ Tasks ನಿರ್ದಿಷ್ಟತೆ ಇದನ್ನೇ ಕಡ್ಡಾಯಗೊಳಿಸುತ್ತದೆ. |

SDK ಪೂರ್ವಪ್ರತ್ಯಯ ನಿಯಮವನ್ನೂ ಜಾರಿಗೊಳಿಸುತ್ತದೆ. ಒಂದು `Extension` ಉಪವರ್ಗವನ್ನು
ಪೂರ್ವಪ್ರತ್ಯಯವಿಲ್ಲದ ಗುರುತಿಸುವಿಕೆಯೊಂದಿಗೆ ವ್ಯಾಖ್ಯಾನಿಸಿದರೆ `TypeError` Python ಓದಿದ ತಕ್ಷಣವೇ
ವರ್ಗದ ವ್ಯಾಖ್ಯಾನದಲ್ಲಿ ದೋಷ ಎದ್ದೇಳುತ್ತದೆ.

## ಕಾರ್ಯವು ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ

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

ಕಾರ್ಯವು ಯಾವಾಗಲೂ ಐದು ಸ್ಥಿತಿಗಳಲ್ಲಿ ಒಂದರಲ್ಲಿರುತ್ತದೆ.

| ಸ್ಥಿತಿ | ಅಂತಿಮವೇ | ಏನು `tasks/get` ಒಳಗೊಂಡಿದೆ |
| --- | --- | --- |
| `working` | ಇಲ್ಲ | `pollIntervalMs` ಸರ್ವರ್ ಒಂದನ್ನು ಸೂಚಿಸಿದಾಗ |
| `input_required` | ಇಲ್ಲ | `inputRequests`ಪ್ರತಿ ಬಾಕಿ ಇರುವ ವಿನಂತಿಯನ್ನು ಹೊಂದಿರುತ್ತದೆ |
| `completed` | ಹೌದು | `result`ಮೂಲ ವಿನಂತಿಯ ಫಲಿತಾಂಶವನ್ನು; ಅದು ಹೊಂದಿದ್ದರೂ `isError: true` |
| `failed` | ಹೌದು | `error`ಕಾರ್ಯವನ್ನು ಅಂತ್ಯಗೊಳಿಸಿದ JSON-RPC ದೋಷವನ್ನು |
| `cancelled` | ಹೌದು | ಹೆಚ್ಚುವರಿ ಏನೂ ಇಲ್ಲ |

## ಲ್ಯಾಬ್ ನಡೆಸಿ

ಇದನ್ನು ಸಿದ್ಧಪಡಿಸಿ [Python ಪರಿಹಾರ](solution/python/README.md)ನಂತರ ಇದನ್ನು ಇಲ್ಲಿಂದ ನಡೆಸಿ
`solution/python`:

```powershell
python -W error client.py
```

ಕ್ಲೈಂಟ್ stdio ಮೂಲಕ ಮೂರು ಪ್ರತ್ಯೇಕ ಸರ್ವರ್ ಪ್ರಕ್ರಿಯೆಗಳನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ. ಮೂರೂ ಒಂದೇ
SQLite ಫೈಲ್ ಬಳಸುತ್ತವೆ. ಈ ರೀತಿಯ ಔಟ್‌ಪುಟ್ ಕಾಣುತ್ತದೆ:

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

| ಔಟ್‌ಪುಟ್ | ಇದು ತೋರಿಸುವುದು |
| --- | --- |
| `protocolVersion` | ಕ್ಲೈಂಟ್ ಮತ್ತು ಸರ್ವರ್ 2026-07-28 ಅನ್ನು ಬಳಸಿದವು. |
| `withoutExtension` | ಆಯ್ಕೆ ಮಾಡದಿದ್ದಾಗ, ಅದೇ ಟೂಲ್ ಸಾಮಾನ್ಯ ಫಲಿತಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸಿತು. ಯಾವುದೇ ಕಾರ್ಯ ರಚಿಸಲಿಲ್ಲ. |
| `approvalWithoutExtension` | ಕಾರ್ಯವಿಲ್ಲದೆ ಪೂರ್ಣಗೊಳ್ಳಲಾಗದ ಕರೆಯನ್ನು ಹೀಗೆ ತಿರಸ್ಕರಿಸಲಾಯಿತು: `-32021`. |
| `handle` | ಆಯ್ಕೆ ಮಾಡಿದ ಬಳಿಕ, ಸರ್ವರ್ ಕಾರ್ಯದ ಹ್ಯಾಂಡಲ್ ಹಿಂತಿರುಗಿಸಿತು. ಕ್ಲೈಂಟ್ ಅದನ್ನು ಉಳಿಸಿ ಸಂಪರ್ಕ ಕಡಿತಗೊಳಿಸಿತು. |
| `input requested` | ಹೊಸ ಸರ್ವರ್ ಪ್ರಕ್ರಿಯೆಯೊಂದಿಗೆ ಸಂವಹನ ನಡೆಸಿದ ಹೊಸ ಕ್ಲೈಂಟ್, ಉಳಿಸಿದ ಹ್ಯಾಂಡಲ್ ಅನ್ನು ಪರಿಶೀಲಿಸಿ ಕಾರ್ಯಕ್ಕೆ ಅನುಮೋದನೆ ಬೇಕೆಂದು ಕಂಡುಕೊಂಡಿತು. |
| `resumed` | ಅನುಮೋದನೆಯ ನಂತರ, ಕಾರ್ಯವು ಅದೇ ವರದಿ ಪಠ್ಯದೊಂದಿಗೆ ಪೂರ್ಣಗೊಂಡಿತು. |

### ವೈರ್ ಟ್ರೇಸ್ ಓದಿ

Streamable HTTP ಮೂಲಕ ನಡೆಸಿದ ಓಟವನ್ನು ಇಲ್ಲಿ ಉಳಿಸಲಾಗಿದೆ
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
ಅದು ಎಂಟು ವಿನಿಮಯಗಳನ್ನು ತೋರಿಸುತ್ತದೆ: `server/discover`, ಒಂದು `tools/call` ಅನ್ನು ಹಿಂತಿರುಗಿಸುವ ವಿನಂತಿ
ಕಾರ್ಯ, ನಾಲ್ಕು `tasks/get` ಪರಿಶೀಲನೆಗಳು, ಒಂದು `tasks/update`, ಮತ್ತು ಅಂತಿಮ `tasks/get`.
ಪ್ರತಿ ವಿನಂತಿಯೂ ಹೊಂದಿರುತ್ತದೆ `io.modelcontextprotocol/protocolVersion: 2026-07-28`
ಇದನ್ನು `_meta`ನಲ್ಲಿ. ಕಾರ್ಯ IDಗಳನ್ನು ಬದಲಿಗೆ `<taskId>`ಇಂದ ಗುರುತಿಸಲಾಗುತ್ತದೆ. ಇಲ್ಲಿದೆ
ಕಾರ್ಯವು ಇನ್‌ಪುಟ್‌ಗಾಗಿ ಕಾಯುತ್ತಿರುವುದನ್ನು ಕಂಡುಕೊಳ್ಳುವ ಪರಿಶೀಲನೆ:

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

ಈ ತುಣುಕು ಕೆಲವು ಕ್ಷೇತ್ರಗಳನ್ನು ಬಿಟ್ಟಿದೆ; ಉದಾಹರಣೆಗೆ `createdAt`, `ttlMs`,
ಎಲಿಸಿಟೇಶನ್‌ನ `requestedSchema`ಮತ್ತು ಸರ್ವರ್‌ನ `_meta`. ಗಮನಿಸಿ,
`tasks/get` ಫಲಿತಾಂಶವು `resultType: "complete"`ಅನ್ನು ಬಳಸುತ್ತದೆ. ಕೇವಲ `CreateTaskResult`
ಇಂದಿನದು `tools/call` ಬಳಸುತ್ತದೆ `"task"`.

ಕಮಿಟ್ ಮಾಡಲಾದ ಟ್ರೇಸ್ ಪರಿಶೀಲಿಸಲು, ಇದನ್ನು ಚಲಾಯಿಸಿ `python -W error wire_trace.py --check`
ಇಂದ `solution/python`.

## ನಿಯಮಗಳನ್ನು ತಿಳಿದುಕೊಳ್ಳಿ

ಈ ನಿಯಮಗಳು
[Tasks ನಿರ್ದಿಷ್ಟತೆಯಿಂದ ಬಂದಿವೆ](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
ಪಟ್ಟಿಯಲ್ಲಿ ಬೇರೆ ರೀತಿಯಾಗಿ ಹೇಳದ ಹೊರತು. ಕೀವರ್ಡ್‌ಗಳು ನಿರ್ದಿಷ್ಟತೆಯಲ್ಲಿರುವಂತೆಯೇ ಇವೆ.

| ನಿಯಮ | ಕೀವರ್ಡ್ | ಲ್ಯಾಬ್‌ನಲ್ಲಿ ಕಾಣುವ ಸ್ಥಳ | ಮೂಲ |
| --- | --- | --- | --- |
| ಸರ್ವರ್ ಹಿಂತಿರುಗಿಸುತ್ತದೆ `CreateTaskResult` ಆ ವಿನಂತಿಯಲ್ಲಿ ವಿಸ್ತರಣೆಯನ್ನು ಸೇರಿಸದ ಕ್ಲೈಂಟ್‌ಗೆ | **ಮಾಡಬಾರದು** | `intercept_tool_call` ಮೊದಲು ವಿನಂತಿಯಲ್ಲಿ ಘೋಷಿಸಿದ ವಿಸ್ತರಣೆಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. | [ಸಾಮರ್ಥ್ಯ ಮಾತುಕತೆ][spec-negotiation] |
| ಸರ್ವರ್ ಹಿಂತಿರುಗಿಸುತ್ತದೆ `CreateTaskResult` ಪ್ರತಿ ವಿನಂತಿಗೆ ತನ್ನ ವಿವೇಚನೆಯಂತೆ | **ಮಾಡಬಹುದು** | `word_count` ಯಾವಾಗಲೂ ತಕ್ಷಣ ಉತ್ತರಿಸುತ್ತದೆ. `generate_report` ಕಾರ್ಯವೊಂದನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. | [ಸಾಮರ್ಥ್ಯ ಮಾತುಕತೆ][spec-negotiation] |
| ಘೋಷಿಸುವ ಕ್ಲೈಂಟ್ ಎರಡರಲ್ಲಿ ಯಾವುದನ್ನಾದರೂ ನಿರ್ವಹಿಸಲು ಸಿದ್ಧವಾಗಿರುತ್ತದೆ `CallToolResult` ಅಥವಾ `CreateTaskResult` | **ಕಡ್ಡಾಯವಾಗಿ** | `TasksClientExtension` ಹೀಗೆ ಘೋಷಿಸುತ್ತದೆ `resultType: "task"`. | [ಸಾಮರ್ಥ್ಯ ಮಾತುಕತೆ][spec-negotiation] |
| ಕಾರ್ಯವಿಲ್ಲದೆ ವಿನಂತಿಯನ್ನು ಪೂರೈಸಲಾಗದ, ಘೋಷಿಸದ ಕ್ಲೈಂಟ್‌ಗೆ ಸರ್ವರ್ ಹಿಂತಿರುಗಿಸುವುದು `-32021` ಮತ್ತು ವಿಸ್ತರಣೆಯ ಹೆಸರನ್ನು ಸೂಚಿಸುವುದು | **ಕಡ್ಡಾಯ** | `require_approval` ಆಯ್ಕೆ ಮಾಡದಿದ್ದರೆ | [ಸಾಮರ್ಥ್ಯ ಮಾತುಕತೆ][spec-negotiation] |
| `resultType` ಇದೆ `"task"` ಇದರ ಮೇಲೆ `CreateTaskResult` ಮತ್ತು ಬೇರೆ ಯಾವುದೇ ಫಲಿತಾಂಶದಲ್ಲಿ ಎಂದಿಗೂ ಇರುವುದಿಲ್ಲ | **ಕಡ್ಡಾಯ**, **ಕಡ್ಡಾಯವಾಗಿ ಮಾಡಬಾರದು** | ಹ್ಯಾಂಡಲ್‌ಗಳು ಬಳಸುವುದು `"task"`. `tasks/*` ಫಲಿತಾಂಶಗಳು ಬಳಸುವುದು `"complete"`. | [ಬಹುರೂಪಿ ಫಲಿತಾಂಶಗಳು][spec-polymorphic] |
| ಸರ್ವರ್ ಹಿಂತಿರುಗಿಸುವುದು `CreateTaskResult` ಕಾರ್ಯವನ್ನು ಶಾಶ್ವತವಾಗಿ ರಚಿಸಿದ ನಂತರ ಮಾತ್ರ | **ಕಡ್ಡಾಯವಾಗಿ ಮಾಡಬಾರದು** | ಹ್ಯಾಂಡಲ್ ಹಿಂತಿರುಗಿಸುವುದಕ್ಕೂ ಮೊದಲು SQLite ಇನ್‌ಸರ್ಟ್ ಕಮಿಟ್ ಆಗುತ್ತದೆ. | [ಕಾರ್ಯ ರಚನೆ][spec-creation] |
| ಕ್ಲೈಂಟ್‌ಗಳು ಪಾಲಿಸುವುದು `pollIntervalMs`, ಇದು ಕಾರ್ಯ ನಡೆಯುವಾಗ ಬದಲಾಗಬಹುದು | **ಮಾಡಬೇಕು**, **ಮಾಡಬಹುದು** | `TaskClient.wait` ಇತ್ತೀಚಿನ ಮಧ್ಯಂತರವನ್ನು ಬಳಸುತ್ತದೆ: ಕೆಲಸ ಮಾಡುವಾಗ 250 ms, ಇನ್‌ಪುಟ್‌ಗಾಗಿ ಕಾಯುವಾಗ 1000 ms. | [ಕಾರ್ಯ ಪರಿಶೀಲನೆ][spec-polling] |
| ಮರುಪ್ರಾರಂಭದ ನಂತರವೂ ಪರಿಶೀಲನೆ ಮುಂದುವರಿಯಲು ಕ್ಲೈಂಟ್‌ಗಳು ಕಾರ್ಯ IDಗಳನ್ನು ಉಳಿಸುತ್ತವೆ | **ಮಾಡಬೇಕು** | `save_handle` ಮತ್ತು `load_handle` | [ಕಾರ್ಯ ಪರಿಶೀಲನೆ][spec-polling] |
| ಇದಕ್ಕಾಗಿ `input_required`, `inputRequests` ಪ್ರತಿ ಬಾಕಿ ಇರುವ ವಿನಂತಿಯನ್ನು ಹೊಂದಿರುತ್ತದೆ | **ಕಡ್ಡಾಯ** | `tasks/get` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `approval-1` ಅದಕ್ಕೆ ಉತ್ತರಿಸುವವರೆಗೆ. | [ಕಾರ್ಯ ಪರಿಶೀಲನೆ][spec-polling] |
| ಕ್ಲೈಂಟ್‌ಗಳು ಪ್ರತಿಯೊಂದು `inputRequests` ಪ್ರವೇಶವನ್ನು ಅದಕ್ಕೆ ಸಮಾನವಾದ ಸ್ವತಂತ್ರ ವಿನಂತಿಯಂತೆ ಪರಿಗಣಿಸುತ್ತವೆ | **ಕಡ್ಡಾಯ** | ಡೀಫಾಲ್ಟ್ ಉತ್ತರ ನೀತಿ, `decline_all`ಇದೆ; ಅದು ವ್ಯಕ್ತಿಯೊಬ್ಬರು ಪರಿಶೀಲಿಸದ ಯಾವುದನ್ನೂ ನಿರಾಕರಿಸುತ್ತದೆ. | [ಕಾರ್ಯ ನವೀಕರಣ ವಿನಂತಿಗಳು][spec-update] |
| ಪ್ರತಿಯೊಂದು `inputRequests` ಕೀ ಕಾರ್ಯದ ಸಂಪೂರ್ಣ ಅವಧಿಯಲ್ಲಿ ವಿಶಿಷ್ಟವಾಗಿರುತ್ತದೆ | **ಕಡ್ಡಾಯ** | `approval-1` ಒಮ್ಮೆ ನೀಡಲಾಗುತ್ತದೆ. ಕ್ಲೈಂಟ್ ಪ್ರತಿ ಕೀಗೆ ಒಮ್ಮೆ ಮಾತ್ರ ಉತ್ತರಿಸುತ್ತದೆ. | [ಕಾರ್ಯ ನವೀಕರಣ ವಿನಂತಿಗಳು][spec-update] |
| ಸರ್ವರ್ ಅಂಗೀಕರಿಸುತ್ತದೆ `tasks/update` ಖಾಲಿ ಫಲಿತಾಂಶದೊಂದಿಗೆ, ಮತ್ತು ಬಾಕಿ ಉಳಿದಿರದ ಕೀಗಳನ್ನು ನಿರ್ಲಕ್ಷಿಸುತ್ತದೆ | **ಕಡ್ಡಾಯವಾಗಿ**, **ಮಾಡಬೇಕು** | ತಿಳಿಯದ ಮತ್ತು ಪುನರಾವರ್ತಿತ ಕೀಗಳನ್ನು ಅಂಗೀಕರಿಸಲಾಗುತ್ತದೆ, ಆದರೆ ಅವುಗಳಿಂದ ಯಾವುದೇ ಪರಿಣಾಮವಾಗುವುದಿಲ್ಲ. | [ಕಾರ್ಯ ನವೀಕರಣದ ವಿನಂತಿಗಳು][spec-update] |
| ರದ್ದುಗೊಳಿಸುವಿಕೆಯು `tasks/cancel`ಅನ್ನು ಎಂದಿಗೂ ಬಳಸುವುದಿಲ್ಲ `notifications/cancelled` | **ಮಾಡಬಾರದು** | `TaskClient.cancel` | [ಕಾರ್ಯ ರದ್ದುಗೊಳಿಸುವಿಕೆ][spec-cancel] |
| ರದ್ದುಗೊಳಿಸುವಿಕೆಯ ಅಂಗೀಕಾರದ ನಂತರ, ಸ್ಥಿತಿಯು ಹೀಗೆಯೇ ಉಳಿಯಬಹುದು `working` ಮತ್ತು ಬೇರೆ ಸ್ಥಿತಿಯಲ್ಲಿಯೂ ಕೊನೆಗೊಳ್ಳಬಹುದು `cancelled` | **ಮಾಡಬಹುದು** | ಕಾರ್ಯನಿರತ ಕಾರ್ಯವು ತನ್ನ ಮುಂದಿನ ಹಂತದಲ್ಲಿ ನಿಲ್ಲುತ್ತದೆ. ಪೂರ್ಣಗೊಂಡ ಕಾರ್ಯವು ಹೀಗೆಯೇ ಉಳಿಯುತ್ತದೆ `completed`. | [ಕಾರ್ಯ ರದ್ದುಗೊಳಿಸುವಿಕೆ][spec-cancel] |
| `failed` ಪರಿಕರದ ಫಲಿತಾಂಶಕ್ಕಾಗಿ ಎಂದಿಗೂ ಬಳಸುವುದಿಲ್ಲ `isError: true`ಒಳಗೊಂಡಿರುತ್ತದೆ `error`ಮತ್ತು ಒಳಗೊಂಡಿರಬೇಕು `statusMessage` | **ಮಾಡಬಾರದು**, **ಕಡ್ಡಾಯವಾಗಿ**, **ಮಾಡಬೇಕು** | ನಿರಾಕರಿಸಿದ ಅನುಮೋದನೆಯು `completed` ಜೊತೆಗೆ `isError`ರೆಂಡರರ್ ದೋಷವು `failed` ಜೊತೆಗೆ `-32603`. | [ಕಾರ್ಯ ನಿರ್ವಹಣೆಯ ದೋಷಗಳು][spec-exec-errors] |
| Streamable HTTPನಲ್ಲಿ, ಕ್ಲೈಂಟ್ ಹೊಂದಿಸುತ್ತದೆ `Mcp-Name` ಗೆ `params.taskId` ಗಾಗಿ `tasks/get`, `tasks/update`ಮತ್ತು `tasks/cancel` | **ಕಡ್ಡಾಯವಾಗಿ** | ವಿನಂತಿ ಮಾದರಿಗಳು ಹೊಂದಿಸುತ್ತವೆ `name_param = "taskId"`ಆದ್ದರಿಂದ SDK ಹೆಡರ್ ಅನ್ನು ತುಂಬುತ್ತದೆ. | [ರೂಟಿಂಗ್ ಹೆಡರ್‌ಗಳು][spec-routing] |
| ಅಮಾನ್ಯ ಅಥವಾ ತಿಳಿಯದ `taskId` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `-32602` | **ಕಡ್ಡಾಯವಾಗಿ** ಗಾಗಿ `tasks/get`, **ಮಾಡಬೇಕು** ನವೀಕರಣ ಮತ್ತು ರದ್ದುಗೊಳಿಸುವಿಕೆಗಾಗಿ | ಮೂರೂ ವಿಧಾನಗಳು ಹಿಂತಿರುಗಿಸುತ್ತವೆ `-32602` "ಕಾರ್ಯವನ್ನು ಹಿಂಪಡೆಯಲು ವಿಫಲವಾಗಿದೆ: ಕಾರ್ಯ ಕಂಡುಬಂದಿಲ್ಲ". | [ಪ್ರೋಟೋಕಾಲ್ ದೋಷಗಳು][spec-protocol-errors] |
| ಘೋಷಣೆ ಮಾಡದ ಕ್ಲೈಂಟ್ ಕಳುಹಿಸುವ `tasks/get`, `tasks/update`ಅಥವಾ `tasks/cancel` ಪಡೆಯುತ್ತದೆ `-32021` | **ಕಡ್ಡಾಯವಾಗಿ** | `_load` SDKಯ `require_client_extension`. | [ಪ್ರೋಟೋಕಾಲ್ ದೋಷಗಳು][spec-protocol-errors] |
| ಕಾರ್ಯ IDಗಳಲ್ಲಿ, ಮೂರನೇ ವ್ಯಕ್ತಿಗೆ ಅವುಗಳನ್ನು ಊಹಿಸಲು ಸಾಧ್ಯವಾಗದಷ್ಟು ಎಂಟ್ರಪಿ ಇರುತ್ತದೆ | **ಕಡ್ಡಾಯವಾಗಿ** | `secrets.token_urlsafe(32)` | [ಭದ್ರತಾ ಪರಿಗಣನೆಗಳು][spec-security] |
| ಸರ್ವರ್ ಪ್ರತಿ ಕಾರ್ಯ ವಿನಂತಿಯನ್ನೂ ದೃಢೀಕರಿಸಿ, ಅನುಮತಿಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ | **ಕಡ್ಡಾಯವಾಗಿ** | ಪ್ರತಿಯೊಂದು ಕಾರ್ಯವನ್ನೂ ಅದರ ಮಾಲೀಕರೊಂದಿಗೆ ಸಂಗ್ರಹಿಸಲಾಗುತ್ತದೆ ಮತ್ತು ಆ ಮಾಲೀಕರಿಗಷ್ಟೇ ಲೋಡ್ ಮಾಡಲಾಗುತ್ತದೆ. | [ಭದ್ರತಾ ಪರಿಗಣನೆಗಳು][spec-security] |
| TTL ಮುಗಿದ ನಂತರ, ಸರ್ವರ್ ಕಾರ್ಯವನ್ನು ಹೀಗೆ ಗುರುತಿಸಬಹುದು `failed` ಮತ್ತು ಅದನ್ನು ಅಳಿಸಬಹುದು | **ಮಾಡಬಹುದು** | ಲ್ಯಾಬ್ ಅವಧಿ ಮೀರಿದ ಕಾರ್ಯವನ್ನು ಅಳಿಸಿ ಹಿಂತಿರುಗಿಸುತ್ತದೆ `-32602` "ಕಾರ್ಯದ ಅವಧಿ ಮುಗಿದಿದೆ". | [ಕಾರ್ಯ ಪೋಲಿಂಗ್][spec-polling] |
| HTTPನಲ್ಲಿ, ಸರ್ವರ್ ತಿರಸ್ಕರಿಸುತ್ತದೆ `Mcp-Name` ಬಾಡಿಗೆ ಹೊಂದಿಕೆಯಾಗದ ಹೆಡರ್ ಅನ್ನು HTTP 400 ಜೊತೆಗೆ, ಮತ್ತು `-32020` | **ಕಡ್ಡಾಯವಾಗಿ** (ಕೋರ್) | `check_routing_header` | [Streamable HTTP ಸರ್ವರ್ ಪರಿಶೀಲನೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### ಈ ಲ್ಯಾಬ್‌ನಲ್ಲಿ ಅಭ್ಯಾಸ ಮಾಡಿ

ಈ ಆಯ್ಕೆಗಳು ಸ್ಪೆಕ್‌ನ ಅವಶ್ಯಕತೆಗಳಲ್ಲ. ಅವು ಎಂಜಿನಿಯರಿಂಗ್ ಅಭ್ಯಾಸಗಳಾಗಿದ್ದು, ಅವು
ಲ್ಯಾಬ್ ಅನ್ನು ಹೆಚ್ಚು ಸುರಕ್ಷಿತವಾಗಿಸುತ್ತವೆ ಅಥವಾ ಅನುಸರಿಸಲು ಸುಲಭವಾಗಿಸುತ್ತವೆ.

- **ಬೇರೊಬ್ಬರ ಕಾರ್ಯಕ್ಕಾಗಿ ಅದೇ ದೋಷ.** ಸ್ಪೆಕ್ ಪ್ರತಿ ಕಾರ್ಯ ವಿನಂತಿಯಲ್ಲೂ
  ಅನುಮತಿ ಪರಿಶೀಲನೆಯನ್ನು ಕಡ್ಡಾಯಗೊಳಿಸುತ್ತದೆ, ಆದರೆ ತಪ್ಪು
  ಕರೆದಾರನಿಗಾಗಿ ದೋಷವನ್ನು ನಿರ್ದಿಷ್ಟಪಡಿಸುವುದಿಲ್ಲ. ಲ್ಯಾಬ್, ಕಾಣೆಯಾದ ಕಾರ್ಯಕ್ಕೆ ನೀಡುವ `-32602` ಅದೇ "ಕಾರ್ಯ ಕಂಡುಬಂದಿಲ್ಲ" ದೋಷವನ್ನು ನೀಡುತ್ತದೆ
  ಆದ್ದರಿಂದ ಕರೆ ಮಾಡಿದವರಿಗೆ ಬೇರೊಬ್ಬರ ಕಾರ್ಯ
  ಅಸ್ತಿತ್ವದಲ್ಲಿದೆಯೇ ಎಂಬುದು ತಿಳಿಯುವುದಿಲ್ಲ.
- **ಜಿಟ್ಟರ್‌ನೊಂದಿಗೆ ಬ್ಯಾಕ್‌ಆಫ್.** ಸರ್ವರ್ ಮಧ್ಯಂತರವನ್ನು ಸೂಚಿಸಿದಾಗ, ಕ್ಲೈಂಟ್
  ಆ ಸಮಯದವರೆಗೆ ಕಾಯುತ್ತದೆ; ಜೊತೆಗೆ ಗರಿಷ್ಠ 10% ವರೆಗಿನ ಯಾದೃಚ್ಛಿಕ ಜಿಟ್ಟರ್ ಅನ್ನು ಸೇರಿಸುವುದರಿಂದ ಅನೇಕ
  ಕ್ಲೈಂಟ್‌ಗಳ ವಿನಂತಿಗಳು ಒಂದೇ ಸಮಯದಲ್ಲಿ ಬರುವುದಿಲ್ಲ. ಸೂಚನೆ ಇಲ್ಲದಿದ್ದರೆ, ಅದು 1 ಸೆಕೆಂಡ್‌ನಿಂದ ಆರಂಭಿಸಿ ಗರಿಷ್ಠ 30
  ಸೆಕೆಂಡ್‌ಗಳವರೆಗೆ ಬ್ಯಾಕ್‌ಆಫ್ ಮಾಡುತ್ತದೆ.
- **`Mcp-Name` ಇದಕ್ಕಾಗಿ ಪರಿಶೀಲನೆ `tasks/*`.** ಕೋರ್ ಹೆಡರ್ ಪಟ್ಟಿಯು
  `Mcp-Name` ಇವುಗಳಿಗೆ ಮಾತ್ರ `tools/call`, `resources/read`ಮತ್ತು `prompts/get`ಮತ್ತು
  ಅನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ; SDK ಕೂಡ ಆ ವಿಧಾನಗಳನ್ನು ಮಾತ್ರ ಪರಿಶೀಲಿಸುತ್ತದೆ. Tasks ಸ್ಪೆಕ್ ಕ್ಲೈಂಟ್‌ಗಳಿಗೆ
  ಕಳುಹಿಸಲು `Mcp-Name` ಕೋರ್ ಸರ್ವರ್ ಪರಿಶೀಲನೆಯ
  ನಿಯಮವನ್ನು `tasks/*` ಕ್ಕೂ ಅನ್ವಯಿಸುತ್ತದೆ; ಇದರಿಂದ ರೂಟರ್ ಮತ್ತು ಸರ್ವರ್ ಯಾವುದಕ್ಕಾಗಿ
  ವಿನಂತಿ ಬಂದಿದೆ ಎಂಬುದರ ಬಗ್ಗೆ ಎಂದಿಗೂ ಭಿನ್ನಾಭಿಪ್ರಾಯ ಹೊಂದುವುದಿಲ್ಲ.
- **ಆಲಸ್ಯದ ವರ್ಕರ್.** ಸಿಮ್ಯುಲೇಟೆಡ್ ವರದಿಯು, ಕಾರ್ಯವನ್ನು
  ಲೋಡ್ ಮಾಡಿದಾಗಲೆಲ್ಲ ಗಡಿಯಾರದ ಆಧಾರದ ಮೇಲೆ ಒಂದು ಹಂತ ಮುಂದುವರಿಯುತ್ತದೆ. ಇದರಿಂದ ಪರೀಕ್ಷೆಗಳು ನಿರ್ಣಾಯಕವಾಗಿರುತ್ತವೆ.
  ನೈಜ ಸರ್ವರ್ ಕೆಲಸವನ್ನು ಹಿನ್ನಲೆಯಲ್ಲಿ ಅಥವಾ ಸರದಿಯಲ್ಲಿ ನಿರ್ವಹಿಸುತ್ತದೆ.
- **SQLite ಸಂಗ್ರಹಣೆ.** ಕಾರ್ಯವು ಮರುಪ್ರಾರಂಭದ ನಂತರವೂ ಉಳಿಯುತ್ತದೆ ಎಂಬುದನ್ನು ಸಾಬೀತುಪಡಿಸಲು SQLite ಸಾಕು. ಅನೇಕ ಸರ್ವರ್ ಇನ್‌ಸ್ಟಾನ್ಸ್‌ಗಳಿರುವ
  ನಿಯೋಜನೆಗೆ ಹಂಚಿಕೆಯ ಸಂಗ್ರಹಣೆ ಬೇಕಾಗುತ್ತದೆ,
  ಅಥವಾ ಕಾರ್ಯವನ್ನು ಹೊಂದಿರುವ ಇನ್‌ಸ್ಟಾನ್ಸ್‌ಗೆ `Mcp-Name` ಮಾರ್ಗೀಕರಿಸಬೇಕು.
- **stdioಯಲ್ಲಿ ಸ್ಥಳೀಯ ಪ್ರಿನ್ಸಿಪಲ್.** stdioಯಲ್ಲಿ ದೃಢೀಕರಣವಿಲ್ಲ, ಆದ್ದರಿಂದ ಪ್ರತಿಯೊಂದು
  stdio ಕಾರ್ಯವೂ ಸ್ಥಳೀಯ ಬಳಕೆದಾರರಿಗೆ ಸೇರಿರುತ್ತದೆ. HTTPನಲ್ಲಿ, ಕಾರ್ಯಗಳು
  ದೃಢೀಕೃತ ಕರೆ ಮಾಡಿದವರಿಗೆ ಸೇರಿರುತ್ತವೆ.
- **ಸ್ಥಿರ ಡೆಮೊ ಟೋಕನ್‌ಗಳು.** HTTP ಪರೀಕ್ಷೆಗಳು ಸ್ವೀಕರಿಸುತ್ತವೆ `alice-token` ಮತ್ತು
  `bob-token`ಅನ್ನು. ನೈಜ ಸರ್ವರ್, ದೃಢೀಕರಣ ಸರ್ವರ್
  ನೀಡುವ ಟೋಕನ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ.

> [!WARNING]
> ಕರೆ ಮಾಡಿದವರಿಗೆ ಕಾರ್ಯವನ್ನು ನೋಡುವ ಅನುಮತಿಯಿದೆ ಎಂಬುದಕ್ಕೆ ಕಾರ್ಯ ID ಸಾಕ್ಷಿಯಲ್ಲ. ಸ್ಪೆಕ್ ಪ್ರಕಾರ, ಸರ್ವರ್ ತನ್ನ ಸಂಗ್ರಹಿತ ಸ್ಥಿತಿಗೆ ಕಾರ್ಯ IDಗಳನ್ನು
> ಬೇರರ್ ಟೋಕನ್‌ಗಳಾಗಿ ಪರಿಗಣಿಸಬಹುದು; ಆದರೆ
> ಪ್ರತಿ ಕಾರ್ಯ ವಿನಂತಿಯಲ್ಲೂ ದೃಢೀಕರಣ ಮತ್ತು ಅನುಮತಿ ಪರಿಶೀಲನೆ ಮಾಡುವುದನ್ನು ಅದು ಇನ್ನೂ ಕಡ್ಡಾಯಗೊಳಿಸುತ್ತದೆ.
> ಪ್ರತಿಯೊಂದು ಕಾರ್ಯವನ್ನೂ ಅದನ್ನು ರಚಿಸಿದ ಕರೆ ಮಾಡಿದವರಿಗೆ ಜೋಡಿಸಿ.

## ಸರ್ವರ್ ಅನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಿ

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) ಒಂದು ವಿಸ್ತರಣೆ ವರ್ಗವನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುತ್ತದೆ.
`intercept_tool_call` SDKಯ ಸಾಮಾನ್ಯ ಪರಿಕರ ನಿರ್ವಹಣೆಗೆ ಮೊದಲು ನಡೆಯುತ್ತದೆ, ಆದ್ದರಿಂದ ಅದು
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

`methods()` ನೋಂದಾಯಿಸುತ್ತದೆ `tasks/get`, `tasks/update`ಮತ್ತು `tasks/cancel` ಹೀಗೆ
`MethodBinding` SDK ಸೇವೆ ಮಾಡುವ ಆಬ್ಜೆಕ್ಟ್‌ಗಳಾಗಿ, ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿ
2026-07-28ರಲ್ಲಷ್ಟೇ. ಪ್ರತಿಯೊಂದು ಕಾರ್ಯ ವಿಧಾನವೂ ಕಾರ್ಯವನ್ನು ಒಂದೇ ರೀತಿಯಲ್ಲಿ, ಈ ಕ್ರಮದಲ್ಲಿ ಲೋಡ್ ಮಾಡುತ್ತದೆ:

1. ಪರಿಶೀಲಿಸಿ `Mcp-Name` ಇದಕ್ಕೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆಯೇ ಎಂದು `params.taskId` HTTPನಲ್ಲಿ.
2. ಈ ವಿನಂತಿಯು ವಿಸ್ತರಣೆಯನ್ನು ಘೋಷಿಸಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ.
3. ಕಾರ್ಯದ ಮಾಲೀಕರಾದ ಕರೆ ಮಾಡಿದವರಿಗೆ ಮಾತ್ರ ಕಾರ್ಯವನ್ನು ಲೋಡ್ ಮಾಡಿ.
4. TTL ಮುಗಿದಿದ್ದರೆ ಕಾರ್ಯವನ್ನು ಅಳಿಸಿ ದೋಷವನ್ನು ಹಿಂತಿರುಗಿಸಿ.
5. ಸಿಮ್ಯುಲೇಟೆಡ್ ಕೆಲಸವನ್ನು ಪ್ರಸ್ತುತ ಸಮಯದವರೆಗೆ ಮುಂದುವರಿಸಿ.

`tasks/cancel` ಉದ್ದೇಶವನ್ನು ಮಾತ್ರ ದಾಖಲಿಸುತ್ತದೆ. ಕಾರ್ಯನಿರತ ಕಾರ್ಯವು ತನ್ನ ಮುಂದಿನ
ಹಂತದ ಗಡಿಯಲ್ಲಿ ನಿಲ್ಲುತ್ತದೆ. ಇನ್‌ಪುಟ್‌ಗಾಗಿ ಕಾಯುತ್ತಿರುವ ಕಾರ್ಯಕ್ಕೆ ನಡೆಯುತ್ತಿರುವ ಕೆಲಸವಿಲ್ಲ, ಆದ್ದರಿಂದ ಅದನ್ನು
ತಕ್ಷಣ ರದ್ದುಗೊಳಿಸಲಾಗುತ್ತದೆ. ಈಗಾಗಲೇ ಕೊನೆಗೊಂಡ ಕಾರ್ಯವು ತನ್ನ ಅಂತಿಮ ಸ್ಥಿತಿಯಲ್ಲೇ ಉಳಿಯುತ್ತದೆ.

ಲ್ಯಾಬ್ ಇದನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸುವುದಿಲ್ಲ `tasks/result` ಅಥವಾ `tasks/list`. ಅವು
ಹಳೆಯ ಪ್ರಾಯೋಗಿಕ Tasks APIಗೆ ಸೇರಿವೆ ಮತ್ತು ಈ ವಿಸ್ತರಣೆಯಲ್ಲಿ ಇಲ್ಲ.

## ಕ್ಲೈಂಟ್ ಅನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಿ

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) ಕಾರ್ಯವನ್ನು ಬಳಸಲು ಎರಡು ಮಾರ್ಗಗಳನ್ನು ನೀಡುತ್ತದೆ.

- **ಪಾರದರ್ಶಕ.** `TasksClientExtension` ವಿಸ್ತರಣೆಯನ್ನು ಘೋಷಿಸುತ್ತದೆ ಮತ್ತು ಹಕ್ಕುಹೇಳುತ್ತದೆ
  ಫಲಿತಾಂಶಗಳನ್ನು `resultType: "task"`. `Client.call_tool` ನಂತರ ಕಾರ್ಯವನ್ನು ಪೋಲ್ ಮಾಡುತ್ತದೆ
  ಮತ್ತು ಅಂತಿಮ `CallToolResult`ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ ನಿಮ್ಮ ಕೋಡ್
  ಕಾರ್ಯವನ್ನು ಬಳಸದ ಕರೆಯಂತೆಯೇ ಕಾಣುತ್ತದೆ.
- **ಸ್ಪಷ್ಟ.** `session.call_tool(..., allow_claimed=True)` ಕಚ್ಚಾ
  ಹ್ಯಾಂಡಲ್ ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಅದನ್ನು ಉಳಿಸಿ, ನಂತರ ಅದನ್ನು `TaskClient.wait`ಗೆ ನೀಡಿ; ಅದು ಪೋಲ್ ಮಾಡಿ, ಉತ್ತರಿಸುತ್ತದೆ
  ಪ್ರತಿಯೊಂದು ಇನ್‌ಪುಟ್ ವಿನಂತಿಗೂ ಒಮ್ಮೆ, ಮತ್ತು ಅಂತಿಮ ಸ್ಥಿತಿಯನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` ಅಂತಿಮ ಕಾರ್ಯವನ್ನು ಯಾವ ರೂಪಕ್ಕೆ ಪರಿವರ್ತಿಸುತ್ತದೆ ಎಂದರೆ `tools/call` ಅದು
ಹಿಂತಿರುಗಿಸಿರುತ್ತಿತ್ತು. ಇದು `MCPError` ಗಾಗಿ `failed` ಮತ್ತು `TaskCancelledError` ಗಾಗಿ
`cancelled`.

> [!NOTE]
> ಡೆಮೊ ಇನ್‌ಪುಟ್ ವಿನಂತಿಯನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಅನುಮೋದಿಸುತ್ತದೆ, ಹೀಗಾಗಿ ನಿಮ್ಮ
> ಸಹಾಯವಿಲ್ಲದೆ ಅದು ಚಾಲನೆಯಾಗಬಹುದು. ನೈಜ ಹೋಸ್ಟ್‌ನಲ್ಲಿ, ನೇರ
> ವಿನಂತಿಯಂತೆ, ಎಲಿಸಿಟೇಶನ್ ಅನ್ನು ವ್ಯಕ್ತಿಗೆ ತೋರಿಸಿ `elicitation/create` . ಕಾರ್ಯವು ಹೆಚ್ಚಿನ-ನಂಬಿಕೆಯ ಚಾನಲ್ ಅಲ್ಲ.

## ವರ್ತನೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ಇಂದ [`solution/python`](solution/python/README.md), ನಲ್ಲಿ 21 ಪರೀಕ್ಷೆಗಳನ್ನು ಚಲಾಯಿಸಿ
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

ಹೆಚ್ಚಿನ ಪರೀಕ್ಷೆಗಳು ನಕಾರಾತ್ಮಕ ಪ್ರಕರಣವನ್ನೂ ಪರಿಶೀಲಿಸುತ್ತವೆ; ಆದ್ದರಿಂದ ವರ್ತನೆ ಮುರಿದರೆ ಸರಿಯಾದ ಕಾರಣಕ್ಕಾಗಿ ಅವು ವಿಫಲವಾಗುತ್ತವೆ.
ನಡೆಸುತ್ತದೆ.

| ಪರೀಕ್ಷೆ | ಇದು ಸಾಬೀತುಪಡಿಸುವುದು |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | ಆಯ್ಕೆಯನ್ನು ಸಕ್ರಿಯಗೊಳಿಸದಿದ್ದರೆ, ಕರೆ ಪೂರ್ಣ ಫಲಿತಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ ಮತ್ತು ಕಾರ್ಯ ಸಂಗ್ರಹ ಖಾಲಿಯಾಗಿಯೇ ಉಳಿಯುತ್ತದೆ. ಅದೇ ಕರೆಯನ್ನು ಆಯ್ಕೆಯೊಂದಿಗೆ ಮಾಡಿದರೆ ಒಂದು ಕಾರ್ಯವನ್ನು ರಚಿಸುತ್ತದೆ. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`ಮತ್ತು `tasks/cancel` ಘೋಷಿಸದ ಕ್ಲೈಂಟ್‌ನಿಂದ ಬಂದರೆ `-32021` ಮತ್ತು ವಿಸ್ತರಣೆಯ ಹೆಸರನ್ನು ಸೂಚಿಸುತ್ತವೆ. ತಿರಸ್ಕರಿಸಿದ ರದ್ದುಗೊಳಿಸುವಿಕೆಯು ಯಾವುದೇ ಪರಿಣಾಮ ಬೀರುವುದಿಲ್ಲ. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | ಕಾರ್ಯವಿಲ್ಲದೆ ಚಲಾಯಿಸಲಾಗದ ಕರೆಯನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ ಮತ್ತು ಯಾವುದೇ ಕಾರ್ಯವನ್ನು ರಚಿಸಲಾಗುವುದಿಲ್ಲ. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` 2026-07-28ರಲ್ಲಿ ವಿಸ್ತರಣೆಯನ್ನು ಪ್ರಕಟಿಸುತ್ತದೆ. ಪೂರ್ವಪ್ರತ್ಯಯವಿಲ್ಲದ ಗುರುತಿಸುವಿಕೆಯನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | ಆಯ್ಕೆಯನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿದ ಕ್ಲೈಂಟ್‌ಗೆ ತಕ್ಷಣದ ಫಲಿತಾಂಶವನ್ನು ನೀಡುತ್ತದೆ `word_count` ಮತ್ತು ಕಾರ್ಯವನ್ನು ನೀಡುತ್ತದೆ `generate_report`. ಅಮಾನ್ಯ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳು ಕಾರ್ಯವಾಗಿ ಅಲ್ಲ, ಪರಿಕರ ದೋಷವಾಗಿ ಹಿಂತಿರುಗುತ್ತವೆ. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` ಕಾರ್ಯದ ಅಂತಿಮ ಫಲಿತಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. |
| `test_task_survives_client_and_server_restart` | ಅದೇ SQLite ಫೈಲ್‌ನಲ್ಲಿರುವ ಹೊಸ ಸರ್ವರ್ ಮತ್ತು ಹೊಸ ಕ್ಲೈಂಟ್, ಉಳಿಸಿದ ಹ್ಯಾಂಡಲ್ ಅನ್ನು ಪುನರಾರಂಭಿಸಿ ಪೂರ್ಣಗೊಳಿಸುತ್ತವೆ. ಉಳಿಸಿದ ಹ್ಯಾಂಡಲ್‌ನಲ್ಲಿ ಮಾಲೀಕರ ಮಾಹಿತಿ ಇರುವುದಿಲ್ಲ. ಖಾಲಿ ಸಂಗ್ರಹವು "ಕಾರ್ಯ ಕಂಡುಬಂದಿಲ್ಲ" ಎಂದು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | ಜಿಟ್ಟರ್ ಆಫ್ ಆಗಿರುವಾಗ ಮತ್ತು ನಕಲಿ ಗಡಿಯಾರವನ್ನು ಬಳಸಿದಾಗ, ಕ್ಲೈಂಟ್ ಸೂಚಿಸಿದ ಮಧ್ಯಂತರಗಳಷ್ಟೇ ನಿಖರವಾಗಿ ಕಾಯುತ್ತದೆ (ಇನ್‌ಪುಟ್‌ಗಾಗಿ ಕಾಯುವಾಗ ಮೊದಲು 250 ms, ನಂತರ 1000 ms). ಪ್ರತಿಯೊಂದು `tasks/*` ವಿನಂತಿಯಲ್ಲೂ ಅದರ ಕಾರ್ಯ ID ಇರುತ್ತದೆ `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | ಅಭ್ಯಾಸ: ಜಿಟ್ಟರ್ ಸಮಯವನ್ನು ಮಾತ್ರ ಹೆಚ್ಚಿಸುತ್ತದೆ ಮತ್ತು 10%ಕ್ಕಿಂತ ಕಡಿಮೆಯೇ ಇರುತ್ತದೆ. ಸೂಚನೆ ಇಲ್ಲದಿದ್ದರೆ, ವಿಳಂಬವು 30 ಸೆಕೆಂಡ್‌ಗಳವರೆಗೆ ದ್ವಿಗುಣಗೊಳ್ಳುತ್ತದೆ. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | ತಪ್ಪಾದ ಅಥವಾ ಕಾಣೆಯಾದ `Mcp-Name` HTTP 400 ಹಿಂತಿರುಗಿಸುತ್ತದೆ ಮತ್ತು `-32020`. ಸರಿಯಾದದ್ದು ಕಾರ್ಯವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` ಉತ್ತರಿಸುತ್ತದೆ `approval-1`, ಮತ್ತು ಕಾರ್ಯವು ಪುನರಾರಂಭಗೊಂಡು ಪೂರ್ಣಗೊಳ್ಳುತ್ತದೆ. ತಿಳಿಯದ ಮತ್ತು ಪುನರಾವರ್ತಿತ ಕೀಗಳನ್ನು ನಿರ್ಲಕ್ಷಿಸಲಾಗುತ್ತದೆ. |
| `test_declined_input_completes_with_tool_error_not_failed` | ನಿರಾಕರಿಸಿದ ಅನುಮೋದನೆಯು ಹೀಗೆ ಕೊನೆಗೊಳ್ಳುತ್ತದೆ `completed` ಜೊತೆಗೆ `isError: true`, ಹೀಗಲ್ಲ `failed`. |
| `test_completed_task_carries_the_tool_result` | ಪೂರ್ಣಗೊಂಡ ಕಾರ್ಯವು ಪರಿಕರದ ಫಲಿತಾಂಶವನ್ನು ಹೊಂದಿರುತ್ತದೆ. ಕಾರ್ಯನಿರತ ಕಾರ್ಯಕ್ಕೆ ಇನ್ನೂ ಫಲಿತಾಂಶವಿರುವುದಿಲ್ಲ. |
| `test_failed_task_carries_the_json_rpc_error` | ವಿಫಲವಾದ ಕಾರ್ಯವು ಹೊಂದಿರುತ್ತದೆ `-32603` ಮತ್ತು ಸ್ಥಿತಿ ಸಂದೇಶವನ್ನು. `final_result` ಅದನ್ನು ಎತ್ತುತ್ತದೆ. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | ರದ್ದುಗೊಳಿಸುವಿಕೆಯ ಅಂಗೀಕಾರದ ನಂತರವೂ ಕಾರ್ಯವು ಇನ್ನೂ `working`ಆಗಿರುತ್ತದೆ. ಅದು `cancelled` ತನ್ನ ಮುಂದಿನ ಹಂತದ ನಂತರವಷ್ಟೇ. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | ಪೂರ್ಣಗೊಂಡ ಕಾರ್ಯವನ್ನು ರದ್ದುಗೊಳಿಸಿದರೂ ಅದು `completed`ಆಗಿಯೇ ಉಳಿಯುತ್ತದೆ. ಇನ್‌ಪುಟ್‌ಗಾಗಿ ಕಾಯುತ್ತಿರುವ ಕಾರ್ಯವು ತಕ್ಷಣ ರದ್ದುಗೊಳ್ಳುತ್ತದೆ. |
| `test_different_principal_is_denied_the_handle` | ಸರಿಯಾದ ಕಾರ್ಯ ID ಹೊಂದಿರುವ ಬೇರೆ ಕರೆ ಮಾಡಿದವರಿಗೆ, ಮೂರೂ ಕಾರ್ಯ ವಿಧಾನಗಳಿಂದ "ಕಾರ್ಯ ಕಂಡುಬಂದಿಲ್ಲ" ಎಂದು ಸಿಗುತ್ತದೆ. ಮಾಲೀಕರ ಕಾರ್ಯವು ಇನ್ನೂ ಪೂರ್ಣಗೊಳ್ಳುತ್ತದೆ. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | ತಿಳಿಯದ ಮತ್ತು ಅವಧಿ ಮೀರಿದ ಕಾರ್ಯ IDಗಳು ಹಿಂತಿರುಗಿಸುತ್ತವೆ `-32602`, ಮತ್ತು ಅವಧಿ ಮೀರಿದ ಕಾರ್ಯವನ್ನು ಅಳಿಸಲಾಗುತ್ತದೆ. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | ದಾಖಲಿಸಲಾದ ಟ್ರೇಸ್ ಪ್ರತಿ ವಿನಂತಿಯಲ್ಲೂ 2026-07-28 ಅನ್ನು ಕಳುಹಿಸಿದೆ. ಹಳೆಯ ಆವೃತ್ತಿ ಅಥವಾ ಕಾಣೆಯಾದ `Mcp-Name` ಅನ್ನು ಪತ್ತೆಹಚ್ಚಲಾಗುತ್ತದೆ. |
| `test_fresh_capture_matches_the_committed_trace` | ಹೊಸ ಕ್ಯಾಪ್ಚರ್ ದಾಖಲಿಸಲಾದ ಟ್ರೇಸ್‌ಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ. |
| `test_documented_client_resumes_in_new_processes` | `client.py` ನೈಜ ಉಪಪ್ರಕ್ರಿಯೆಗಳಲ್ಲಿ ಚಲಿಸುತ್ತದೆ, ಹಿಂದೆ ತೋರಿಸಿದ ವರದಿಯನ್ನು ಮುದ್ರಿಸುತ್ತದೆ ಮತ್ತು ಅದರ ಸ್ಥಿತಿ ಡೈರೆಕ್ಟರಿಯನ್ನು ತೆಗೆದುಹಾಕುತ್ತದೆ. |

## ದೋಷನಿವಾರಣೆ

| ಲಕ್ಷಣ | ಕಾರಣ ಮತ್ತು ಪರಿಹಾರ |
| --- | --- |
| `-32021` "ಕ್ಲೈಂಟ್ ಅಗತ್ಯವಿರುವ ವಿಸ್ತರಣೆಯನ್ನು ಘೋಷಿಸಿಲ್ಲ" | ವಿನಂತಿಯು ಘೋಷಿಸಿಲ್ಲ `io.modelcontextprotocol/tasks`. ಇದನ್ನು ಪಾಸ್ ಮಾಡಿ `extensions=[TasksClientExtension()]` ಗೆ `Client`. ಘೋಷಣೆಯು ಪ್ರತಿ ವಿನಂತಿಗೂ ಪ್ರತ್ಯೇಕವಾಗಿರುವುದರಿಂದ, ಪ್ರತಿಯೊಂದು ಕಾರ್ಯ ವಿನಂತಿಯಲ್ಲೂ ಇದನ್ನು ಸೇರಿಸಬೇಕು. |
| `-32602` "ಕಾರ್ಯವನ್ನು ಹಿಂಪಡೆಯಲು ವಿಫಲವಾಗಿದೆ: ಕಾರ್ಯ ಕಂಡುಬಂದಿಲ್ಲ" | ID ತಪ್ಪಾಗಿದೆ, ಕಾರ್ಯವು ಬೇರೆ ಕರೆ ಮಾಡಿದವರಿಗೆ ಸೇರಿದೆ, ಅಥವಾ ಸರ್ವರ್ ಅನ್ನು ಬೇರೆ `--db` ಫೈಲ್‌ನೊಂದಿಗೆ ಪ್ರಾರಂಭಿಸಲಾಗಿದೆ. |
| `-32602` "ಕಾರ್ಯವನ್ನು ಹಿಂಪಡೆಯಲು ವಿಫಲವಾಗಿದೆ: ಕಾರ್ಯದ ಅವಧಿ ಮುಗಿದಿದೆ" | ಕಾರ್ಯದ 15 ನಿಮಿಷಗಳ TTL ಮುಗಿದಿದೆ. ಹೊಸ ಕಾರ್ಯವನ್ನು ಪ್ರಾರಂಭಿಸಿ. |
| HTTP 400 ಜೊತೆಗೆ `-32020` | `Mcp-Name` ಹೊಂದಿಕೆಯಾಗುವುದಿಲ್ಲ `params.taskId`. ಇದರಿಂದ ನಿಮಗಾಗಿ ಹೆಡರ್ ಹೊಂದಿಸುವ `client.py`ನಿಂದ ಕಾರ್ಯ ವಿನಂತಿ ಮಾದರಿಗಳನ್ನು ಕಳುಹಿಸಿ. |
| `UnexpectedClaimedResult` | ನೀವು ಕರೆ ಮಾಡಿದ್ದೀರಿ `session.call_tool` ಕಾರ್ಯ ಫಲಿತಾಂಶದ ಮೇಲೆ, ಆದರೆ `allow_claimed=True`ಇಲ್ಲದೆ. ಇದನ್ನು ಬಳಸಿ `Client.call_tool`, ಅಥವಾ ಪಾಸ್ ಮಾಡಿ `allow_claimed=True` ಮತ್ತು ಹ್ಯಾಂಡಲ್ ಅನ್ನು ನೀವೇ ನಿರ್ವಹಿಸಿ. |
| `test_fresh_capture_matches_the_committed_trace` SDK ಅಪ್‌ಗ್ರೇಡ್ ನಂತರ ವಿಫಲವಾಗುತ್ತದೆ | ಟ್ರೇಸ್‌ನಲ್ಲಿ SDK ಕ್ಲೈಂಟ್‌ನ ಹೆಸರು ಮತ್ತು ಆವೃತ್ತಿ ದಾಖಲಾಗುತ್ತದೆ. ಇದನ್ನು ಬಳಸಿ ಮತ್ತೆ ರಚಿಸಿ `python -W error wire_trace.py` ಮತ್ತು ವ್ಯತ್ಯಾಸವನ್ನು ಪರಿಶೀಲಿಸಿ. |

## ಇದು ಯಾವುದರ ಬದಲಿಗೆ ಬಂದಿದೆ

2025-11-25ರ ನಿರ್ದಿಷ್ಟತೆಯಲ್ಲಿ ಪ್ರಾಯೋಗಿಕ
[tasks ಉಪಯುಕ್ತತೆ](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
ಕೋರ್ ಪ್ರೋಟೋಕಾಲ್‌ನಲ್ಲಿ ಇತ್ತು. ಅದು `task` ವಿನಂತಿಯಲ್ಲಿನ ಪ್ಯಾರಾಮೀಟರ್ ಮತ್ತು ತಡೆಯುವ
`tasks/result` ವಿಧಾನವನ್ನು ಬಳಸುತ್ತಿತ್ತು, ಮತ್ತು `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) ಸ್ಥಳಾಂತರಿಸಿತು
tasks ಅನ್ನು ಈ ವಿಸ್ತರಣೆಗೆ ಸ್ಥಳಾಂತರಿಸಿ ವಿನ್ಯಾಸವನ್ನು ಬದಲಾಯಿಸಿತು:

- ಪ್ರತಿ ವಿನಂತಿಗೆ task ಅನ್ನು ಹಿಂತಿರುಗಿಸಬೇಕೇ ಎಂದು ಸರ್ವರ್ ನಿರ್ಧರಿಸುತ್ತದೆ. ಕ್ಲೈಂಟ್ ಕೇವಲ
  ಒಂದನ್ನು ನಿರ್ವಹಿಸಬಲ್ಲದು ಎಂದು ಘೋಷಿಸುತ್ತದೆ.
- `tasks/get` ಅಂತಿಮ ಫಲಿತಾಂಶವನ್ನು ನೇರವಾಗಿ ಹಿಂತಿರುಗಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ `tasks/result`.
- ಇಲ್ಲ `tasks/list`, ಹೀಗಾಗಿ ಒಬ್ಬ ಕರೆಗಾರನಿಗೆ ಮತ್ತೊಬ್ಬ ಕರೆಗಾರನ
  tasks ಅನ್ನು ಕಂಡುಹಿಡಿಯಲು ಸಾಧ್ಯವಾಗುವುದಿಲ್ಲ.
- ನಡೆಯುತ್ತಿರುವಾಗಿನ ಇನ್‌ಪುಟ್‌ಗಾಗಿ `inputRequests` ಮತ್ತು `tasks/update`ಅನ್ನು ಬಳಸಲಾಗುತ್ತದೆ; ಇವುಗಳ ಆಕಾರಗಳು
  ಬಹು ಸುತ್ತಿನ ವಿನಂತಿಗಳಲ್ಲಿರುವಂತೆಯೇ ಇರುತ್ತವೆ.

ಈ ವಿಸ್ತರಣೆಯು ಪ್ರಾಯೋಗಿಕ ಆವೃತ್ತಿಯೊಂದಿಗೆ ವೈರ್-ಹೊಂದಾಣಿಕೆಯನ್ನು ಹೊಂದಿಲ್ಲ. ಹಳೆಯ
ಅಥವಾ `tasks/result` ಉದಾಹರಣೆಗಳನ್ನು `tasks/list` ಪ್ರಸ್ತುತ
ಅನುಷ್ಠಾನಕ್ಕೆ ನಕಲಿಸಬೇಡಿ. ಈ ಲ್ಯಾಬ್‌ನ ಸರ್ವರ್ ಎರಡೂ ವಿಧಾನಗಳಿಗೆ `-32601` ವಿಧಾನ
ಕಂಡುಬಂದಿಲ್ಲ ಎಂದು ಉತ್ತರಿಸುತ್ತದೆ.

ಈ ಲ್ಯಾಬ್,
[ಸುಧಾರಿತ ಪ್ರೋಟೋಕಾಲ್ ವೈಶಿಷ್ಟ್ಯಗಳು](../mcp-protocol-features/README.md#logging-and-extensions),
ದಲ್ಲಿರುವ Tasks ಪ್ಯಾರಾಗ್ರಾಫ್‌ನ ಪ್ರಾಯೋಗಿಕ ಮುಂದುವರಿಕೆಯಾಗಿದೆ. ಅದು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ Tasks ಅನ್ನು ಘೋಷಿಸುವುದಿಲ್ಲ. ಇತರ Beta ವಿಸ್ತರಣೆಗಳಿಗಾಗಿ, ನೋಡಿ
[Beta ವಿಸ್ತರಣೆಗಳು](../mcp-beta-extensions/README.md).

## ಮಿತಿಗಳು

ಈ ಭಾಗಗಳನ್ನು ಪರೀಕ್ಷಿಸಲಾಗಿಲ್ಲ. ಇವುಗಳನ್ನು **ಪರಿಶೀಲಿಸದ**.

- ಇತರ ಭಾಷೆಗಳು. ಇಲ್ಲಿ Python ಪರಿಹಾರದ ಕುರಿತು ಮಾತ್ರ ದಾಖಲಿಸಲಾಗಿದೆ.
- ನೈಜ OAuth, TLS ಮತ್ತು ನೆಟ್‌ವರ್ಕ್ ಲಿಸನರ್‌ಗಳು. HTTP ಪರೀಕ್ಷೆಗಳು ಇನ್-ಮೆಮೊರಿ
  ASGI ಸಾರಿಗೆ ಮತ್ತು ನಿಗದಿತ ಡೆಮೊ ಟೋಕನ್‌ಗಳನ್ನು ಬಳಸುತ್ತವೆ.
- `notifications/tasks` ಮೂಲಕ `subscriptions/listen`ನಲ್ಲಿ. ಸರ್ವರ್ **ಮಾಡಬಹುದು** ತಳ್ಳಬಹುದು
  ಈ ರೀತಿಯಲ್ಲಿ task ಸ್ಥಿತಿಯನ್ನು ಕಳುಹಿಸಬಹುದು, ಆದರೆ ಈ ಲ್ಯಾಬ್‌ನಲ್ಲಿ ಕೇವಲ ಪೋಲಿಂಗ್ ಮಾತ್ರ ಇದೆ.
- ಇದಕ್ಕಿಂತ ವೇಗವಾಗಿ ಪೋಲ್ ಮಾಡುವ ಕ್ಲೈಂಟ್‌ಗಳಿಗೆ ಸರ್ವರ್-ಬದಿಯ ದರ ಮಿತಿಗೊಳಿಸುವಿಕೆ
  `pollIntervalMs`.
- ಮೂಲಕ ರೂಟಿಂಗ್ `Mcp-Name` ಹಲವು ಸರ್ವರ್ ಇನ್‌ಸ್ಟಾನ್ಸ್‌ಗಳಾದ್ಯಂತ.
- ಇವುಗಳ `-32601` ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು `tasks/result` ಮತ್ತು `tasks/list` ಗಾಗಿ ಪರಿಶೀಲಿಸಲಾಗಿದೆ
  ಆದರೆ ಪರೀಕ್ಷೆಯ ಮೂಲಕವಲ್ಲ, ಕೈಯಾರೆ ಕಳುಹಿಸಿದ ವಿನಂತಿಯ ಮೂಲಕ.

## ಮೂಲದ ಮಾಹಿತಿ

- [Tasks ವಿಸ್ತರಣೆಯ ಅವಲೋಕನ](https://modelcontextprotocol.io/extensions/tasks/overview)
  ಮತ್ತು [ವಿಸ್ತರಣೆಗಳ ಅವಲೋಕನ](https://modelcontextprotocol.io/extensions/overview),
  ಇದು Beta ಹಂತವನ್ನು ವಿವರಿಸುತ್ತದೆ. ಹಂತಗಳನ್ನು
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- ಗೆ ಪಿನ್ ಮಾಡಲಾದ Tasks ನಿರ್ದಿಷ್ಟತೆ ಮತ್ತು ಸ್ಕೀಮಾ `modelcontextprotocol/ext-tasks`
  ಕಮಿಟ್ `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  ಮತ್ತು
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks ವಿಸ್ತರಣೆ](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  ಮತ್ತು [SEP-2133: ವಿಸ್ತರಣೆಗಳು](https://modelcontextprotocol.io/seps/2133-extensions).
- Core 2026-07-28ರ ಪುಟಗಳು:
  [ವಿಸ್ತರಣೆ ಮಾತುಕತೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [ದೋಷ ಕೋಡ್‌ಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  ಮತ್ತು [Streamable HTTP ಸರ್ವರ್ ಪರಿಶೀಲನೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (ಸ್ಥಾಪಿಸಲಾದ ವೀಲ್): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` ನಿರ್ವಹಣೆ),
  `mcp/server/request_state.py` (`authenticated_principal`), ಮತ್ತು
  `mcp_types/_types.py` (2025-11-25ರಲ್ಲಷ್ಟೇ ಇರುವ task ಪ್ರಕಾರಗಳು).

ಮರಳಿ ಹೋಗಿ [ಮಾಡ್ಯೂಲ್ ಕಲಿಕಾ ಮಾರ್ಗ](../README.md#lessons-and-sample-projects).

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