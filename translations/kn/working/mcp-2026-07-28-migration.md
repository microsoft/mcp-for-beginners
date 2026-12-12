# MCP 2026-07-28 ವಲಸೆ ಪಟ್ಟಿ

ಈ ಪಾಠವು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ಪಟ್ಟಿ ದಿನಾಂಕ:** 2026-12-04.
**ಆಧಾರ ಆವೃತ್ತಿ:** `752147d06c4577ba597d187625e29159ffa7b783`.
**ಸ್ಥಿತಿ:** ಪದರ 1 ವಲಸೆ, ಪದರ 2 ತೆಗೆದುಹಾಕುವಿಕೆ ಮತ್ತು ಪದರ 3 ಮಾದರಿ ಫಲಿತಾಂಶಗಳೊಂದಿಗೆ ಪಟ್ಟಿ;
ಇದು ಸಂಪೂರ್ಣ ರೆಪೊಸಿಟರಿಯ ಪೂರ್ಣಗೊಳಿಸುವಿಕೆಯ ಪ್ರಮಾಣಪತ್ರವಲ್ಲ.
ಪದರ 1 (ವಲಸೆ) ಫಲಿತಾಂಶಗಳನ್ನು ಇಲ್ಲಿ ದಾಖಲಿಸಲಾಗಿದೆ:
[ಪದರ 1 ಫಲಿತಾಂಶಗಳು](#layer-1-outcomes-migration-pr). ನಿಜವಾದ ಅಳಿಸುವಿಕೆಗಳನ್ನು ಇಲ್ಲಿ ದಾಖಲಿಸಲಾಗಿದೆ:
ನಲ್ಲಿ [ತೆಗೆದುಹಾಕುವಿಕೆ ಲೆಡ್ಜರ್](#removal-ledger) ಮತ್ತು
[ಪದರ 2 ಫಲಿತಾಂಶಗಳು](#layer-2-outcomes-removal-pr). ಹೊಸದಾಗಿ ಚಲಾಯಿಸಬಹುದಾದ ಉದಾಹರಣೆಗಳು ಮತ್ತು
ಉಳಿದ ಅಂತರಗಳನ್ನು ಇಲ್ಲಿ ದಾಖಲಿಸಲಾಗಿದೆ: [ಪದರ 3 ಫಲಿತಾಂಶಗಳು](#layer-3-outcomes-feature-pr).

## ವ್ಯಾಪ್ತಿ ಮತ್ತು ವಿಧಾನ

ರೆಪೊಸಿಟರಿಯ ಯಾವುದೇ ಫೈಲ್ ಅನ್ನು ಸಂಪಾದಿಸುವ ಮೊದಲು, ಟ್ರ್ಯಾಕ್ ಮಾಡಲಾದ ಎಲ್ಲಾ 13,887 ಪಥಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಲಾಯಿತು.
ಟ್ರ್ಯಾಕ್ ಮಾಡಲಾದ ಪ್ರತಿಯೊಂದು ಅನುವಾದವೂ ಸೇರಿದಂತೆ, ಪಠ್ಯ ಫೈಲ್‌ಗಳಲ್ಲಿ ಈ ವಿನಂತಿಯ
ಆವೃತ್ತಿ, ಜೀವನಚಕ್ರ, Roots, Sampling, Logging, transport, Tasks ಮತ್ತು progress
ಮಾದರಿಗಳನ್ನು ಹುಡುಕಲಾಯಿತು. ಅವಲಂಬನೆ ಮ್ಯಾನಿಫೆಸ್ಟ್‌ಗಳನ್ನು ಕೀವರ್ಡ್ ಹೊಂದಿಕೆಗಳಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿ ಪಟ್ಟಿ ಮಾಡಲಾಯಿತು.
ಪಟ್ಟಿಯಲ್ಲಿ 77 ಮ್ಯಾನಿಫೆಸ್ಟ್‌ಗಳು, 160 ಇಂಗ್ಲಿಷ್ ಪಾಠ/ಮಾದರಿ README ಅಥವಾ ಮಾಡ್ಯೂಲ್
Markdown ನಮೂದುಗಳು, ಹಳೆಯ ಅಥವಾ ಹೊಸ ಪ್ರೋಟೋಕಾಲ್ ಪದಗಳಿಗೆ ಹೊಂದಿದ 156 ಇಂಗ್ಲಿಷ್ ಫೈಲ್‌ಗಳು ಮತ್ತು
55 ಭಾಷಾ ಡೈರೆಕ್ಟರಿಗಳಲ್ಲಿನ 2,896 ಹೊಂದಿಕೆಯಾದ ಅನುವಾದಿತ ಫೈಲ್‌ಗಳು ಕಂಡುಬಂದವು.
ಇವು ಫೈಲ್‌ಗಳ ಎಣಿಕೆಗಳೇ ಹೊರತು, ದೋಷಪೂರಿತ ಮಾದರಿಗಳ ಎಣಿಕೆಗಳಲ್ಲ.

ಹುಡುಕಾಟಗಳಲ್ಲಿ ಇವು ಸೇರಿದ್ದವು: `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, session stores,
sticky routing, `roots/list`, `list_roots`, `listRoots`, roots callbacks/ಬದಲಾವಣೆ
notifications, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, resource subscriptions, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`, ಮತ್ತು client-to-server progress.
ವಿಸ್ತರಣೆಗಳ ಸಮೂಹದಲ್ಲಿ notebooks, scripts, manifests ಮತ್ತು lockfiles ಕೂಡ ಸೇರಿದ್ದವು.

ಹೆಚ್ಚಿನ ಮಾದರಿಗಳನ್ನು ಹಿಂದಿನ ಬದಲಾವಣೆಗಳಲ್ಲೇ ಪೋರ್ಟ್ ಮಾಡಲಾಗಿದೆ. ಹೊಂದಿಕೆಯಾದ ಪದವೊಂದೇ
ಹಳೆಯ wire ನಡವಳಿಕೆಯ ಪುರಾವೆಯಲ್ಲ. ಉದಾಹರಣೆಗೆ, ತೆಗೆದುಹಾಕಿದ
header ಇಲ್ಲವೆಂದು ನಕಾರಾತ್ಮಕ ಪರೀಕ್ಷೆಗಳು ದೃಢಪಡಿಸುತ್ತವೆ; Apps ಪಾಠದಲ್ಲಿ ಸಾಮಾನ್ಯವಾದ `ping`ಎಂಬ tool ಇದೆ; ಮತ್ತು Java
ನಲ್ಲಿ `initialize` key generator‌ಗಾಗಿ ಬಳಸಲಾಗಿದೆ. ಇವುಗಳಲ್ಲಿ ಯಾವುದೂ ಪ್ರೋಟೋಕಾಲ್ keep-alive ಅಲ್ಲ.

## ಅಧಿಕೃತ ಮೂಲಗಳು ಮತ್ತು ವಿನಂತಿಯಿಂದ ಇರುವ ವ್ಯತ್ಯಾಸಗಳು

ಮಾದರಿಗಳನ್ನು ವರ್ಗೀಕರಿಸುವ ಮೊದಲು ಓದಿ:

- [ಅಂತಿಮ ಬದಲಾವಣೆಗಳ ದಾಖಲೆ](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [ಅಸಮ್ಮತಿಗೊಳಿಸಲಾದ ವೈಶಿಷ್ಟ್ಯಗಳ ನೋಂದಣಿ](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [ಬಿಡುಗಡೆ ಅಭ್ಯರ್ಥಿ ಬ್ಲಾಗ್](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Python SDK ಅಸಮ್ಮತಿಗಳು](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [ಈಗಿರುವ ವಲಸೆ ಪಾಠ](../01-CoreConcepts/mcp-2026-07-28.md)
- [ಅಂತಿಮ ಆವೃತ್ತೀಕರಣ ನಿಯಮಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [ಅಂತಿಮ MRTR ನಿಯಮಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks ವಿಸ್ತರಣೆ](https://modelcontextprotocol.io/extensions/tasks)

| ವಿನಂತಿಸಿದ ವೈಶಿಷ್ಟ್ಯ ಗುಂಪು | ಪರಿಶೀಲಿಸಿದ ಸ್ಥಿತಿ ಮತ್ತು ಅನುಷ್ಠಾನದ ಪರಿಣಾಮ |
| --- | --- |
| Handshake, protocol session header, protocol keep-alive | ಆಧುನಿಕ core‌ನಿಂದ ತೆಗೆದುಹಾಕಲಾಗಿದೆ; ನಕಾರಾತ್ಮಕ ಪರೀಕ್ಷೆಗಳು ಮತ್ತು ಉದ್ದೇಶಪೂರ್ವಕ compatibility ದಸ್ತಾವೇಜನ್ನು ಉಳಿಸಿ, ಆದರೆ ಸಕ್ರಿಯವಾಗಿ ಶಿಫಾರಸು ಮಾಡಲಾದ ಬಳಕೆಯಾಗಿ ಉಳಿಸಬೇಡಿ. |
| Roots, Sampling, Logging ಸಾಮರ್ಥ್ಯಗಳು | ಅಸಮ್ಮತಿಗೊಳಿಸಲಾಗಿದೆ, ತೆಗೆದುಹಾಕಿಲ್ಲ; ತೆಗೆದುಹಾಕಲು ಅರ್ಹವಾಗುವ ಅತ್ಯಂತ ಮುಂಚಿನ ಸಮಯ 2027-07-28 ಅಥವಾ ನಂತರದ revision. ಹೊಸ ಉದಾಹರಣೆಗಳಲ್ಲಿ ಇವನ್ನು ಪರಿಚಯಿಸಬೇಡಿ. |
| Sampling ಬದಲಿ | ನಿಯಮಾತ್ಮಕ ನೋಂದಣಿ ನೇರ provider APIಗಳನ್ನು ಶಿಫಾರಸು ಮಾಡುತ್ತದೆ. MRTR ಇನ್ನೂ ಅಸಮ್ಮತಿಗೊಳಿಸಲಾದ Sampling payload‌ನ ವಿತರಣೆಯನ್ನು ಬದಲಾಯಿಸುತ್ತದೆ; ಅದು Sampling ಅನ್ನು ಸಕ್ರಿಯ, ಅಸಮ್ಮತಿಗೊಳಿಸದ ವೈಶಿಷ್ಟ್ಯವನ್ನಾಗಿ ಮಾಡುವುದಿಲ್ಲ. ಈಗಿರುವ ನೇರ-provider ಉದಾಹರಣೆಗಳಿಗೆ ಆದ್ಯತೆ ನೀಡಿ. |
| Elicitation | MRTR ಬಳಸಿ. ಅಂತಿಮ `inputRequests` ಮೌಲ್ಯಗಳಲ್ಲಿ `method` ಮತ್ತು `params`ಇರುತ್ತವೆ; RC ಬ್ಲಾಗ್‌ನ ಹಳೆಯದಾದ `type`/`schema` ಆಕಾರವನ್ನು ನಕಲಿಸಬೇಡಿ. |
| Roots ಬದಲಿ | ಸ್ಪಷ್ಟ tool arguments, resource URIಗಳು ಅಥವಾ server configuration ಬಳಸಿ. Embed ಮಾಡಲಾದ Roots ವಿನಂತಿ compatibility ಬೆಂಬಲ ಮಾತ್ರ; ಹೊಸ ವಿನ್ಯಾಸಕ್ಕೆ ಆದ್ಯತೆಯ ಆಯ್ಕೆಯಲ್ಲ. |
| ವಿನಂತಿ ಮೆಟಾಡೇಟಾ | Protocol version ಮತ್ತು client capabilities ಕಡ್ಡಾಯ; client identity ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ (SHOULD), ಕಡ್ಡಾಯವಲ್ಲ (MUST). ಈ ಉದಾಹರಣೆಗಳಲ್ಲಿ identity ಕಳುಹಿಸಿ. ಅದು authentication ಅಲ್ಲ. |
| ಅನ್ವೇಷಣೆ ಮತ್ತು HTTP routing | ಅನ್ವೇಷಣೆಯನ್ನು ಅಳವಡಿಸಿ; HTTP headers‌ನಲ್ಲಿ method ಮತ್ತು protocol version ಅನ್ನು ಪ್ರತಿಬಿಂಬಿಸಿ. `Mcp-Name` ಹೆಸರಿಸಲಾದ ಕಾರ್ಯಾಚರಣೆಗಳಿಗೆ ಅನ್ವಯಿಸುತ್ತದೆ; ಎಲ್ಲ RPCಗಳಿಗೆ ವಿವೇಚನೆಯಿಲ್ಲದೆ ಅನ್ವಯಿಸುವುದಿಲ್ಲ. |
| ಫಲಿತಾಂಶಗಳು ಮತ್ತು cache ಸೂಚನೆಗಳು | ಸಾಮಾನ್ಯ core ಫಲಿತಾಂಶಗಳು `complete`ಬಳಸುತ್ತವೆ; MRTR `input_required`ಬಳಸುತ್ತದೆ. cache ಮಾಡಬಹುದಾದ ಪೂರ್ಣಗೊಂಡ discovery/list/read ಫಲಿತಾಂಶಗಳಿಗೆ `ttlMs` ಮತ್ತು `cacheScope`ಅಗತ್ಯ; ಎಲ್ಲ ಫಲಿತಾಂಶಗಳನ್ನೂ cache ಮಾಡಲಾಗುವುದಿಲ್ಲ. |
| Tasks | ವಿಸ್ತರಣೆಯು `resultType: "task"`ಅನ್ನು ಪರಿಚಯಿಸುತ್ತದೆ. ಪ್ರತಿಯೊಂದು ಪ್ರತಿಕ್ರಿಯೆಯನ್ನೂ `complete`ಗೆ ಬಲವಂತಪಡಿಸುವ ಬದಲು ಅದನ್ನು ಉಳಿಸಿ. get/update/cancel; ತೆಗೆದುಹಾಕಲಾದ list/ಫಲಿತಾಂಶ ಕಾರ್ಯಾಚರಣೆಗಳು ಬದಲಿಗಳಲ್ಲ. |
| Notifications ಮತ್ತು streaming | ಬದಲಾವಣೆಗಳಿಗಾಗಿ ಆಯ್ಕೆ ಮಾಡಿಕೊಂಡ POST-response subscriptions ಬಳಸಿ. Progress ಸರ್ವರ್‌ನಿಂದ ಕ್ಲೈಂಟ್‌ಗೆ ಹೋಗುತ್ತದೆ ಮತ್ತು ವಿನಂತಿಯ ವ್ಯಾಪ್ತಿಗೆ ಸೀಮಿತವಾಗಿರುತ್ತದೆ. ಪ್ರತ್ಯೇಕ GET ಅಥವಾ event ಮರುಚಲಾವಣೆ/ಮುಂದುವರಿಕೆ ಇಲ್ಲ. |
| Logs | ಭಾಷೆಯ logging ಅನ್ನು stderr‌ಗೆ ಮತ್ತು OpenTelemetryಗೆ ಆದ್ಯತೆ ನೀಡಿ. ಪ್ರತಿ-ವಿನಂತಿಯ protocol logging ಅಸಮ್ಮತಿಗೊಳಿಸಲಾದ compatibility ನಡವಳಿಕೆಯಾಗಿ ಉಳಿದಿದೆ; ಇದು ಹೊಸ observability ಉದಾಹರಣೆಯಲ್ಲ. |
| ಅಧಿಕಾರೀಕರಣ ಮತ್ತು schemas | code redemption ಮೊದಲು issuer ಇದ್ದರೆ ಅದನ್ನು ಪರಿಶೀಲಿಸಿ; credentials ಅನ್ನು issuer‌ಗೆ ಜೋಡಿಸಿ; DCRಗಿಂತ CIMD/ಪೂರ್ವ-ನೋಂದಣಿಗೆ ಆದ್ಯತೆ ನೀಡಿ. ಸ್ಥಳೀಯ references ಮತ್ತು ಮಿತಿಗೊಳಿಸಿದ validation ಸೇರಿದಂತೆ, ನೈಜ JSON Schema 2020-12 ಬೆಂಬಲವನ್ನು ಬಳಸಿ. |
| ಅಕ್ಷರಶಃ ಶೂನ್ಯ-ಹೊಂದಿಕೆ ಪರಿಶೀಲನೆ | ಉಳಿಸಬೇಕಾದ ಅನುವಾದಗಳು, ಅಗತ್ಯವಿರುವ ಐತಿಹಾಸಿಕ ವಲಸೆ ವರದಿ/callouts, ನಕಾರಾತ್ಮಕ ಪರೀಕ್ಷೆಗಳು ಮತ್ತು ಮಾನ್ಯವಾದ embed ಮಾಡಲಾದ compatibility payload‌ಗಳೊಂದಿಗೆ ಹೊಂದಿಕೆಯಾಗುವುದಿಲ್ಲ. ಕಚ್ಚಾ ಹೊಂದಿಕೆಗಳನ್ನು ವರದಿ ಮಾಡಿ, ಪ್ರತಿಯೊಂದು ವಿನಾಯಿತಿಯನ್ನೂ ವರ್ಗೀಕರಿಸಿ; ಉಪಯುಕ್ತ ಪರೀಕ್ಷೆಗಳನ್ನು ಅಳಿಸಬೇಡಿ ಅಥವಾ ಶೂನ್ಯ ಹೊಂದಿಕೆಗಳನ್ನು ಕೃತಕವಾಗಿ ಸೃಷ್ಟಿಸಲು ಇತಿಹಾಸವನ್ನು ಮರುಬರೆಯಬೇಡಿ. |

ಅಸಮ್ಮತಿಗೊಳಿಸಲಾದ ನೋಂದಣಿಯಲ್ಲಿ ಯಾವುದೇ ವೈಶಿಷ್ಟ್ಯವನ್ನು ತೆಗೆದುಹಾಕಲಾಗಿಲ್ಲ ಎಂಬ ಹೇಳಿಕೆ *ಇದರ ಅಡಿಯಲ್ಲಿ
ಜೀವನಚಕ್ರ ನೀತಿ* ಬದಲಾವಣೆಗಳ ದಾಖಲೆಯಲ್ಲಿನ ಹಾನಿಕಾರಕ ಬದಲಾವಣೆಗಳ ತೆಗೆದುಹಾಕುವಿಕೆಯನ್ನು ಅಮಾನ್ಯಗೊಳಿಸುವುದಿಲ್ಲ.
ಐತಿಹಾಸಿಕ ಬಿಡುಗಡೆ-ಅಭ್ಯರ್ಥಿ ಬ್ಲಾಗ್‌ಗಿಂತ ಅಂತಿಮ specification‌ವೇ ಅಧಿಕೃತ.

## SDK ಬೆಂಬಲ

ಪ್ರಮುಖ ಆವೃತ್ತಿಯನ್ನು ಆಧರಿಸಿ ಪ್ರೋಟೋಕಾಲ್ ಬೆಂಬಲವನ್ನು ಊಹಿಸುವ ಬದಲು ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳನ್ನು ಪರಿಶೀಲಿಸಲಾಯಿತು.
ಬೆಂಬಲದ ಕನಿಷ್ಠ ಆವೃತ್ತಿ ಮತ್ತು ರೆಪೊಸಿಟರಿಯಲ್ಲಿ ಪರೀಕ್ಷಿಸಲಾದ/ನಿಗದಿತ ಗುರಿ ಪ್ರತ್ಯೇಕವಾಗಿವೆ.
ಇವುಗಳಿಗೆ ಅಗತ್ಯವಿರುವ ಪ್ರಸ್ತುತ ಗುರಿಗಳನ್ನು ಉಳಿಸಿಕೊಳ್ಳಿ: [AGENTS.md](../AGENTS.md), ಬದಲಿಗೆ
ಈಗಾಗಲೇ ವಲಸೆಗೊಳಿಸಿದ ಮಾದರಿಗಳನ್ನು ಬೆಂಬಲ ನೀಡಿದ ಮೊದಲ ಬಿಡುಗಡೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಸಬೇಡಿ.
ಸ್ಥಳೀಯ compiler ಅಥವಾ package mirror ಲಭ್ಯವಿಲ್ಲ ಎಂಬ ಕಾರಣಕ್ಕೆ ಯಾವುದೇ ಮಾದರಿ LEGACY ಆಗುವುದಿಲ್ಲ.

| SDK | ಬಿಡುಗಡೆ ಸಾಕ್ಷ್ಯದಿಂದ ಸ್ಥಾಪಿತವಾದ ಮೊದಲ ಸ್ಥಿರ ಬೆಂಬಲ | ರೆಪೊಸಿಟರಿಯ ಈಗಿರುವ ಗುರಿ | ಎಚ್ಚರಿಕೆಗಳು |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | ಬಳಸಿ `MCPServer` ಮತ್ತು ಆಧುನಿಕ `Client`; ನೈಜ discovery traffic ಅನ್ನು ಪರಿಶೀಲಿಸಿ. |
| TypeScript/JavaScript modular SDK | [2.0.0 core](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) ಮತ್ತು ಹೊಂದಾಣಿಕೆಯ modular packages | 2.4.0; Node adapter 2.1.2 | ಹಳೆಯ monolithic/legacy adapter ಗುರಿಯಲ್ಲ. Packages‌ಗಳ adapter ಆವೃತ್ತಿಗಳು ಪ್ರತ್ಯೇಕವಾಗಿವೆ. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | ಪರಿಶೀಲಿಸಿ: discovery/package references ಮಾತ್ರವಲ್ಲ, ಪ್ರತಿ ವಿನಂತಿಯ negotiation ಕೂಡ. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | ಬಳಸಿ `io.modelcontextprotocol.modern`. ಆಧುನಿಕ client extensions ಇನ್ನೂ ಬೆಂಬಲಿತವಾಗಿಲ್ಲ ಎಂದು ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳು ಸ್ಪಷ್ಟವಾಗಿ ಹೇಳುತ್ತವೆ. |
| Spring AI | [ಬೆಂಬಲವನ್ನು ಪರಿಶೀಲಿಸಿದ 2.1.0 ಬಿಡುಗಡೆ](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | ಸ್ಪಷ್ಟವಾದ `MODERN` server configurations‌ನಲ್ಲಿ ಇದೆ. ಬೆಂಬಲ ನೀಡುವ ಮೊದಲ ಬಿಡುಗಡೆಯನ್ನು ಸ್ವತಂತ್ರವಾಗಿ ಸ್ಥಾಪಿಸಲಾಗಿಲ್ಲ. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` ಮಾತ್ರ ಬಳಸಿದರೂ legacy lifecycle ಆಯ್ಕೆಯಾಗುತ್ತದೆ; ಸ್ಪಷ್ಟವಾದ discovery lifecycle ಬಳಸಿ. |
| Inspector | [2.17.0 ಪ್ರಸ್ತುತ ಸ್ಥಿರ ಆವೃತ್ತಿ](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | ಈ ಬಿಡುಗಡೆಯಲ್ಲಿ ಭದ್ರತಾ ತಿದ್ದುಪಡಿಗಳಿವೆ. ಹಳೆಯ mirror default ಅನ್ನು ಬದಲಿಯಾಗಿ ಬಳಸಬೇಡಿ. |

## ಮಾದರಿ ಪಟ್ಟಿ ಮತ್ತು ನಿರ್ಧಾರಗಳು

ಕಟ್ಟುಪಟ್ಟಿಗಳಲ್ಲಿನ ಪಥಗಳು ಹೆಚ್ಚುವರಿ ಪರಿಶೀಲಿಸದ ಯೋಜನೆಗಳನ್ನು ಸೂಚಿಸುವುದಿಲ್ಲ; ಅವು ಸಹೋದರ ಫೋಲ್ಡರ್‌ಗಳನ್ನು ಸೂಚಿಸುತ್ತವೆ.
`ok` ಸ್ಥಿರ ಪಟ್ಟಿಯಲ್ಲಿ ನಿಷೇಧಿತ ಸಕ್ರಿಯ ಬಳಕೆ ಗುರುತಿಸಲ್ಪಟ್ಟಿಲ್ಲ ಎಂದರ್ಥ; ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆಯು
ಇನ್ನೂ **ಪರಿಶೀಲಿಸದ** ಸ್ಥಿತಿಯಲ್ಲಿರುತ್ತದೆ; ಅದನ್ನು ಕೆಳಗೆ ದಾಖಲಿಸುವವರೆಗೆ. SDK ಆವೃತ್ತಿ ಬೆಂಬಲಿತವಾಗಿದೆ ಎಂದರೆ ಪ್ರತಿಯೊಂದು ಐಚ್ಛಿಕ ವಿಸ್ತರಣೆಯೂ ಅಳವಡಿಸಲಾಗಿದೆ
ಎಂಬ ಹೇಳಿಕೆಯಲ್ಲ. ಹಂಚಿಕೊಂಡ test manifests ತಮ್ಮ ಮಾಲೀಕ ಮಾದರಿಯ SDK ಅನ್ನು ಪಡೆದುಕೊಳ್ಳುತ್ತವೆ; cloud SDK ಮಾತ್ರ ಬಳಸುವ ಉದಾಹರಣೆಗಳು MCP server SDKಗಳಲ್ಲ.
ಹಂಚಿಕೊಂಡ test manifests ತಮ್ಮ ಮಾಲೀಕ ಮಾದರಿಯ SDK ಅನ್ನು ಪಡೆದುಕೊಳ್ಳುತ್ತವೆ; cloud SDK ಮಾತ್ರ ಬಳಸುವ ಉದಾಹರಣೆಗಳು MCP server SDKಗಳಲ್ಲ.

| ಫೈಲ್/ಫೋಲ್ಡರ್ | ಪಾಠ | ಭಾಷೆ/SDK | ಬಳಸಿದ ವೈಶಿಷ್ಟ್ಯಗಳು | ಸ್ಥಿತಿ (ತೆಗೆದುಹಾಕಲಾಗಿದೆ/ಅಸಮ್ಮತಿಗೊಳಿಸಲಾಗಿದೆ/ಸರಿ) | SDK 2026-07-28 ಅನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆಯೇ? (ಹೌದು/ಇಲ್ಲ + ಆವೃತ್ತಿ) | ನಿರ್ಧಾರ (ವಲಸೆಗೊಳಿಸಿ / ತೆಗೆದುಹಾಕಿ / ಹಳೆಯದು / ಉಳಿಸಿ) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | ಭದ್ರತೆ | TypeScript modular SDK | ಆಧುನಿಕ HTTP, CIMD, issuer ಪರಿಶೀಲನೆಗಳು, ಸ್ಪಷ್ಟ DCR compatibility | ಸರಿ | ಹೌದು, 2.4.0 | ಉಳಿಸಿ |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | ಮೊದಲ server | C#, Spring AI, Python, Rust, TypeScript | Discovery, tools, stdio/HTTP, metadata | ಸರಿ | ಹೌದು, 2.4.0 / Java 2.2.0 ಜೊತೆಗೆ 2.1.0 / 2.3.0 / 3.12.1 / 2.4.0 | ಉಳಿಸಿ |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Client | C#, Java, Python, Rust, TypeScript | ಆಧುನಿಕ discovery ಮತ್ತು calculator ಕರೆಗಳು | ಸರಿ | ಹೌದು, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | ಉಳಿಸಿ |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Client ಪಟ್ಟಿಗಳು | C#, Java, Python, TypeScript | suite‌ಗಳು ಒಳಗೊಂಡಿರುವ ಆಧುನಿಕ client ಉದಾಹರಣೆಗಳು | ಸರಿ | ಹೌದು, ಮಾಲೀಕ suite ನಿಗದಿಪಡಿಸಿದ ಆವೃತ್ತಿಯನ್ನು ಬಳಸುತ್ತದೆ | ಉಳಿಸಿ |
| `03-GettingStarted/02-client/client_example_rust.rs` | ಅನಾಥ client ಪಟ್ಟಿ | Rust | ಹಳೆಯದು `serve()` ಮತ್ತು ಅಸ್ತಿತ್ವದಲ್ಲಿಲ್ಲದ ಸಹೋದರ calculator ಪಥ | ತೆಗೆದುಹಾಕಲಾಗಿದೆ | ಹೌದು, rmcp 3.12.1 ಬದಲಿಯನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ | ತೆಗೆದುಹಾಕಿ: ಪದರ 2ರಲ್ಲಿ ಪೂರ್ಣಗೊಂಡಿದೆ; ಚಲಾಯಿಸಬಹುದಾದ Rust ಪರಿಹಾರದ ನಕಲು |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Model client | C#, Java, Python, Rust, TypeScript | ನೇರ provider ಏಕೀಕರಣ ಮತ್ತು tool dispatch | ಸರಿ | ಹೌದು, ಮಾಲೀಕ manifests ಪ್ರಸ್ತುತ ಗುರಿಗಳನ್ನು ಬಳಸುತ್ತವೆ | ಉಳಿಸಿ |
| `03-GettingStarted/04-vscode/solution` | VS Code | Host configuration | ಸ್ಥಳೀಯ calculator ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ | ಸರಿ | ಹೌದು, ಉಲ್ಲೇಖಿಸಲಾದ ಆಧುನಿಕ servers; host ಬೆಂಬಲ ಪ್ರತ್ಯೇಕ | ಉಳಿಸಿ |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | ಆಧುನಿಕ ಸ್ಥಳೀಯ transport | ಸರಿ | ಹೌದು, 2.4.0 / 2.3.0 | ಉಳಿಸಿ |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | ಪ್ರಸ್ತುತ modular server, ಆದರೆ ಹಳೆಯ package ವಿವರಣೆ | ಸರಿ | ಹೌದು, 2.4.0 | ವಲಸೆಗೊಳಿಸಿ: specification ಲೇಬಲ್ ಸರಿಪಡಿಸಿ ಮತ್ತು executable ಪರಿಶೀಲಿಸಿ. **ಪದರ 1ರಲ್ಲಿ ಪೂರ್ಣಗೊಂಡಿದೆ:** `package.json` ವಿವರಣೆಯಲ್ಲಿ ಈಗ 2026-07-28 ಎಂದು ಹೇಳಲಾಗಿದೆ; build, raw stdio wire ಮತ್ತು Inspector 2.17.0 ಪರಿಶೀಲಿಸಲಾಗಿದೆ (ಫಲಿತಾಂಶಗಳನ್ನು ನೋಡಿ) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#, Python | ವಿನಂತಿಯ ವ್ಯಾಪ್ತಿಯ progress ಮತ್ತು stateless ಕರೆಗಳು | ಸರಿ | ಹೌದು, 2.4.0 / 2.3.0 | ಉಳಿಸಿ |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | ಆಧುನಿಕ client, MODERN server, progress | ಸರಿ | ಹೌದು, 2.2.0 / Spring AI 2.1.0 | ಉಳಿಸಿ |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | ಸ್ಪಷ್ಟ discovery, stateless HTTP | ಸರಿ | ಹೌದು, 3.12.1 | ಉಳಿಸಿ |
| `03-GettingStarted/07-aitk/solution` | Toolkit assignment | Python ಪಟ್ಟಿ | Calculator square-root tool | ಸರಿ | ಹೌದು, ಉಲ್ಲೇಖಿಸಲಾದ Python 2.3.0 ಪರಿಹಾರ | ಉಳಿಸಿ |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Advanced server | Python/TypeScript | Schemas ಮತ್ತು low-level tool handlers | ಸರಿ | ಹೌದು, 2.3.0 / 2.4.0 | ಉಳಿಸಿ |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | ಸ್ಥಳೀಯ bearer auth | Python/TypeScript | ರಕ್ಷಿತ ಆಧುನಿಕ endpoint | ಸರಿ | ಹೌದು, 2.3.0 / 2.4.0 | ಉಳಿಸಿ |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT ಪ್ರಯೋಗಶಾಲೆ | JWT libraries, MCP SDK ಇಲ್ಲ | Token ಪರಿಶೀಲನೆ ಅಭ್ಯಾಸಗಳು | ಸರಿ | ಜೊತೆಯಲ್ಲಿರುವ ಆಧುನಿಕ auth ಮಾದರಿಗಳ ಮೂಲಕ ಹೌದು; ಪ್ರತ್ಯೇಕ MCP dependency ಇಲ್ಲ | ಉಳಿಸಿ |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | ವ್ಯಾಪ್ತಿ-ನಿರ್ದಿಷ್ಟ authentication | Python/TypeScript | JWT access tokens ಮತ್ತು ಆಧುನಿಕ tools | ಸರಿ | ಹೌದು, 2.3.0 / 2.4.0 | ಉಳಿಸಿ |
| `03-GettingStarted/14-sampling/code/python` | Client-ಮಾಲೀಕತ್ವದ model ವಿನಂತಿಗಳು | Python | ಅಸಮ್ಮತಿಗೊಳಿಸಲಾದ Sampling ಅನ್ನು embed ಮಾಡುವ MRTR, provider callback, ನೇರ LLM ಹೋಲಿಕೆ | ಅಸಮ್ಮತಿಗೊಳಿಸಲಾಗಿದೆ | ಹೌದು, 2.3.0; ಬೆಂಬಲವಿಲ್ಲದ SDKಗೆ ವಿನಾಯಿತಿ ಅಲ್ಲ | ತೆಗೆದುಹಾಕಿ: ಪದರ 2ರಲ್ಲಿ ಪೂರ್ಣಗೊಂಡಿದೆ; ನೇರ-provider ಮತ್ತು elicitation ಬದಲಿಗಳಿಗೆ ಲಿಂಕ್ ಮಾಡಲಾಗಿದೆ |
| `03-GettingStarted/14-sampling/solution/python` | ಉತ್ಪನ್ನ-ವಿವರಣೆ ಕಾರ್ಯ | Python | MRTR ಮೂಲಕ ಅದೇ deprecated Sampling payload | deprecated | Y, 2.3.0 | ತೆಗೆದುಹಾಕಿ: layer 2ರಲ್ಲಿ ಮಾಡಲಾಗಿದೆ; ಬದಲಿಪಠ್ಯದಲ್ಲಿ ಉಪಯುಕ್ತ ಕಲಿಕಾ ಅಂಶಗಳು ಉಳಿಸಲಾಗಿದೆ |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | UI ಸಂಪನ್ಮೂಲಗಳು, sandboxed host, app tool ಕರೆಗಳು | ಸರಿ | Y, core 2.4.0; ext-apps 2.0.4 | ಉಳಿಸಿ; application tool ಹೆಸರು ಮತ್ತು ತೆಗೆದುಹಾಕಲಾದ core RPC ನಡುವಿನ ವ್ಯತ್ಯಾಸವನ್ನು ಸ್ಪಷ್ಟಪಡಿಸಿ |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Apps ಲಾಂಚರ್ | npm wrapper | child project ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ | ಸರಿ | child manifest ಮೂಲಕ Y | ಉಳಿಸಿ |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/provider SDK | ಬಾಹ್ಯ ಸೇವೆಯ ವಿರುದ್ಧ Toolbox ಅನ್ವೇಷಣೆ | ಸರಿ | Y, MCP 2.3.0; live service ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ | ಉಳಿಸಿ |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | ಕ್ಯಾಲ್ಕುಲೇಟರ್‌ಗಳು | ಆರು ಪ್ರಮುಖ ಭಾಷೆಗಳೂ | Tools, ಅನ್ವೇಷಣೆ, ಆಧುನಿಕ transports | ಸರಿ | Y, ಪ್ರಸ್ತುತ target pins | ಉಳಿಸಿ |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | ಹಂಚಿಕೊಂಡ checks | C#, Node, Python | ಧನಾತ್ಮಕ ಆಧುನಿಕ ವರ್ತನೆ ಮತ್ತು ತೆಗೆದುಹಾಕಿದ method‌ಗಳ ನಕಾರಾತ್ಮಕ assertions | ಸರಿ | Y, ಮಾಲೀಕತ್ವದ sample pins | ಬದಲಾದವುಗಳಿಗೆ ನಿಕಟವಾಗಿ ಜೋಡಿಸಲಾದ ಪರೀಕ್ಷೆಗಳನ್ನು ಮಾತ್ರ ಸ್ಥಳಾಂತರಿಸಿ/ತೆಗೆದುಹಾಕಿದ samples; ನಕಾರಾತ್ಮಕ assertions ಉಳಿಸಿ |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | ಪ್ರಾಯೋಗಿಕ ನಿಯೋಜನೆ | C#/Aspire | ಆಧುನಿಕ HTTP ಮತ್ತು service defaults | ಸರಿ | Y, MCP 2.4.0; infrastructure projects‌ಗೆ MCP dependency ಇಲ್ಲ | ಉಳಿಸಿ |
| `04-PracticalImplementation/samples/java/containerapp` | ವಿಷಯ ಸುರಕ್ಷತೆ | Java/LangChain4j | ಆಧುನಿಕ tool ಕರೆಗಳು ಮತ್ತು ಬಾಹ್ಯ ಸುರಕ್ಷತಾ provider | ಸರಿ | Y, ಆಧುನಿಕ client ಸಂರಚಿಸಲಾಗಿದೆ; provider‌ಗೆ credentials ಅಗತ್ಯ | ಉಳಿಸಿ |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | ಪ್ರಾಯೋಗಿಕ servers | JavaScript, TypeScript, Python | ಆಧುನಿಕ tools/ಸಂಪನ್ಮೂಲಗಳು/prompts | ಸರಿ | Y, 2.4.0 / 2.3.0 | ಉಳಿಸಿ |
| `04-PracticalImplementation/pagination` | ಪುಟವಿಂಗಡಣೆ | Python | ಮಿತಿಗೊಳಿಸಿದ ಪಟ್ಟಿ ಮತ್ತು cursors | ಸರಿ | Y, ಹಂಚಿಕೊಂಡ Python 2.3.0 suite | ಉಳಿಸಿ |
| `05-AdvancedTopics/samples` ಮತ್ತು ಮೂಲ requirements | ಹಂಚಿಕೊಂಡ ಉನ್ನತ ಮಟ್ಟದ suite | Python | ಸ್ಪಷ್ಟ handles, MRTR elicitation, ಪ್ರಗತಿ, ನೇರ provider, queue transport | ಸರಿ | Y, 2.3.0 | ಉಳಿಸಿ; ಭಾಷಾ ವ್ಯಾಪ್ತಿಯನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ವಿಸ್ತರಿಸಿ |
| `05-AdvancedTopics/mcp-root-contexts` | ಸ್ಪಷ್ಟ context | Python ಹಂಚಿಕೊಂಡ suite | ಸ್ಪಷ್ಟ arguments/Roots capability ಅಲ್ಲ; resources ಮತ್ತು ಅಧಿಕೃತ handles | ಸರಿ | Y, 2.3.0 | ಉಳಿಸಿ: ಇದು ಈಗಾಗಲೇ ಉಪಯುಕ್ತ ಬದಲಿಯಾಗಿದೆ |
| `05-AdvancedTopics/mcp-sampling` | ನೇರ provider ಮೂಲಕ generation | Python ಹಂಚಿಕೊಂಡ suite | Provider Responses API, protocol Sampling ಅಲ್ಲ | ಸರಿ | Y, 2.3.0 | ಉಳಿಸಿ: registry ಶಿಫಾರಸು ಮಾಡಿದ ಬದಲಿ |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | ಆಧುನಿಕ, ರಕ್ಷಿತ server | ಸರಿ | Y, 2.2.0 / 2.1.0 | ಉಳಿಸಿ |
| `05-AdvancedTopics/web-search-mcp` | ವೆಬ್ ಹುಡುಕಾಟ | Python ಹಂಚಿಕೊಂಡ suite | ಹುಡುಕಾಟದ tools ಮತ್ತು ನೇರ provider ಕರೆಗಳು | ಸರಿ | Y, 2.3.0 | ಉಳಿಸಿ |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Agent ಏಕೀಕರಣ | Python/notebook | ಸ್ಥಳೀಯ MCP bridge ಮತ್ತು cloud ಗಡಿ | ಸರಿ | Y, ಹಂಚಿಕೊಂಡ 2.3.0 pin; live service ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ | ಉಳಿಸಿ |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | ಹೋಸ್ಟ್ ಮಾಡಿದ agent | Provider/agent SDKs | ಬಾಹ್ಯ toolbox ಅನುಮೋದನೆ ಮತ್ತು tool ಹುಡುಕಾಟ | ಸರಿ | ನೇರ MCP server SDK ಇಲ್ಲ; ಬಾಹ್ಯ protocol ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ | ಉಳಿಸಿ; service ಆವೃತ್ತಿಯ ಕುರಿತ ಎಚ್ಚರಿಕೆಗಳನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಉಳಿಸಿ |
| `06-CommunityContributions/samples/python` | CSV ಕೊಡುಗೆ | Python | ಆಧುನಿಕ tools ಮತ್ತು ಮಿತಿಗೊಳಿಸಿದ CSV ಇನ್‌ಪುಟ್ | ಸರಿ | Y, 2.3.0 | ಉಳಿಸಿ |
| `07-LessonsfromEarlyAdoption/samples/python` | ಆರಂಭಿಕ ಅಳವಡಿಕೆಯ ಸಂದರ್ಭಗಳು | Python | ಆಧುನಿಕ tools ಮತ್ತು provider-ಪ್ರತ್ಯೇಕಿತ ಪರೀಕ್ಷೆಗಳು | ಸರಿ | Y, 2.3.0 | ಉಳಿಸಿ |
| `08-BestPractices/samples/python` | ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು | Python | Tool validation, ಮಿತಿಗೊಳಿಸಿದ ವರ್ತನೆ, ಆಧುನಿಕ metadata | ಸರಿ | Y, 2.3.0 | ಉಳಿಸಿ |
| `08-BestPractices/reliability-sidecars/python` | ವಿಶ್ವಾಸಾರ್ಹತೆಯ sidecar | Python, MCP dependency ಇಲ್ಲ | ಅಪ್ಲಿಕೇಶನ್ ಮಟ್ಟದ ಮರುಪ್ರಯತ್ನಗಳು ಮತ್ತು idempotency | ಸರಿ | wire SDK ಇಲ್ಲ; ಆಧುನಿಕ servers ಜೊತೆಗೆ ಬಳಸಬಹುದು | ಉಳಿಸಿ |
| `09-CaseStudy/docs-mcp/solution/python` | ದಸ್ತಾವೇಜುಗಳ ಮರುಪಡೆಯುವಿಕೆ | Python | ಆಧುನಿಕ documentation tools ಮತ್ತು ಅಧ್ಯಯನ ಯೋಜನೆಗಳು | ಸರಿ | Y, 2.3.0 | ಉಳಿಸಿ |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Editor ದಸ್ತಾವೇಜುಗಳು | Host ಸಂರಚನೆ | VS Code‌ನಲ್ಲಿನ ಬಾಹ್ಯ server | ಸರಿ | ಬಾಹ್ಯ host/server ವರ್ತನೆ ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ | ಉಳಿಸಿ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` ಮತ್ತು ಮೂಲ pyproject | ಕಾರ್ಯಪ್ರವಾಹ ಪ್ರಯೋಗಾಲಯಗಳು | Python | Browser/ಹವಾಮಾನ/GitHub tools, ಅನ್ವೇಷಣೆ, ಸ್ಪಷ್ಟ ಅನುಮೋದನೆಗಳು | ಸರಿ | Y, 2.3.0 | ಉಳಿಸಿ |
| `11-MCPServerHandsOnLabs/solution` ಮತ್ತು requirements-test | Database/RAG ಪ್ರಯೋಗಾಲಯಗಳು | Python | ಆಧುನಿಕ tools, MRTR, deprecated protocol logging ಕರೆ | deprecated | Y, 2.3.0 | log ಹೊರಹಾಕುವಿಕೆಯನ್ನು stderr‌ಗೆ ಸ್ಥಳಾಂತರಿಸಿ ಮತ್ತು ಅವಲಂಬಿತ checks ನವೀಕರಿಸಿ/ದಸ್ತಾವೇಜುಗಳು. **layer 1ರಲ್ಲಿ ಮಾಡಲಾಗಿದೆ:** `sales_summary` ಮೂಲಕ logs stderr‌ಗೆ `logging`; wire test, ಐದು lab READMEಗಳು ಮತ್ತು `VALIDATION.md` ನವೀಕರಿಸಲಾಗಿದೆ (ಫಲಿತಾಂಶಗಳನ್ನು ನೋಡಿ) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` ಇಂಗ್ಲಿಷ್ ಪಾಠದ ಗದ್ಯ | ಪಠ್ಯಕ್ರಮ | ದಸ್ತಾವೇಜುಗಳು ಮತ್ತು inline snippets | ಪ್ರಸ್ತುತ ವಿವರಣೆಗಳು ಮತ್ತು ಐತಿಹಾಸಿಕ/deprecated ಸ್ಥಿತಿಯ ಉಲ್ಲೇಖಗಳು | ಸರಿ | snippets‌ಗೆ ಮಾಲೀಕ SDK ಪಟ್ಟಿಯನ್ನು ಅನ್ವಯಿಸಿ | ಉಳಿದ ಶಿಫಾರಸುಗಳನ್ನು ಸ್ಥಳಾಂತರಿಸಿ/ನ್ಯಾವಿಗೇಶನ್ ಮಾತ್ರ; ನಿಖರ ಎಚ್ಚರಿಕೆಗಳನ್ನು ಉಳಿಸಿ |
| `01-CoreConcepts/mcp-2026-07-28.md` | ಏನು ಬದಲಾಗಿದೆ | ಐತಿಹಾಸಿಕ ಹೋಲಿಕೆ | ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಹಿಂದಿನ/ನಂತರದ wire ಉದಾಹರಣೆಗಳು | ಸರಿ | ಚಲಾಯಿಸಬಹುದಾದ ಹಳೆಯ sample ಅಲ್ಲ | ಉಳಿಸಿ; ಎಂದಿಗೂ ಅಳಿಸಬೇಡಿ |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | ಐತಿಹಾಸಿಕ ಸಾಕ್ಷ್ಯ | ದಸ್ತಾವೇಜುಗಳು | ಹಿಂದಿನ ಪರಿಷ್ಕರಣೆಗಳು ಮತ್ತು ದಾಖಲಾದ ಮಿತಿಗಳು | ಸರಿ | ಚಲಾಯಿಸಬಹುದಾದ samples ಅಲ್ಲ | ಇತಿಹಾಸವನ್ನು ಉಳಿಸಿ; ಪ್ರಸ್ತುತ ಫಲಿತಾಂಶಗಳನ್ನು ಸೇರಿಸಿ |
| `translations/**`, `translated_images/**` | ರಚಿಸಲಾದ ಪಠ್ಯಕ್ರಮ | ರಚಿಸಲಾದ ಪ್ರತಿಗಳು | ಈಗಾಗಲೇ ತೆಗೆದುಹಾಕಲಾದ ಇಂಗ್ಲಿಷ್ ಪಾಠಗಳು ಸೇರಿದಂತೆ ಹಳೆಯ protocol ಉಲ್ಲೇಖಗಳು | deprecated/ತೆಗೆದುಹಾಕಿದ ಉಲ್ಲೇಖಗಳು | ಅನುವಾದಿತ ಗದ್ಯದಿಂದ SDK ಬೆಂಬಲವಿದೆ ಎಂದು ಊಹಿಸಬೇಡಿ | ಬದಲಿಸದೆ ಉಳಿಸಿ; ಪ್ರಭಾವಿತ ಇಂಗ್ಲಿಷ್ ಮೂಲಗಳಿಂದ ಮರುರಚಿಸಿ |

ಈ ಆರಂಭಿಕ ಪಟ್ಟಿಯಲ್ಲಿ ಬೆಂಬಲವಿಲ್ಲದ SDK ಬಳಸುವ LEGACY samples ಯಾವುದೂ ದೃಢಪಟ್ಟಿಲ್ಲ.
ಚಲಾಯಿಸುವಿಕೆ ವಿಫಲವಾದ ಕಾರಣಕ್ಕೆ ಆಧುನಿಕ ಸಾಮರ್ಥ್ಯವಿರುವ SDKಗೆ ತಪ್ಪಾಗಿ legacy ಬ್ಯಾನರ್ ಸೇರಿಸಬೇಡಿ
ಈ ಯಂತ್ರದಲ್ಲಿ. ಬೆಂಬಲಿಸದ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು gap ಪಟ್ಟಿಯಲ್ಲಿ ಸೇರಿಸಬೇಕು.

## ತೆಗೆದುಹಾಕುವ ದಾಖಲೆ

layer 1 ಆಧಾರದಿಂದ layer 2 ಕೆಳಗಿನ ಫೈಲ್‌ಗಳನ್ನು ಅಳಿಸುತ್ತದೆ. ಕೆಳಗಿನ ಮಾರ್ಗಗಳು
ಇನ್ನು ಅಸ್ತಿತ್ವದಲ್ಲಿಲ್ಲದ ಫೈಲ್‌ಗಳ ಲಿಂಕ್‌ಗಳಲ್ಲ; ಅವು ಐತಿಹಾಸಿಕ ದಾಖಲೆಗಳು. ಸಂರಕ್ಷಿತ
ಏನು-ಬದಲಾಗಿದೆ ಪಾಠ ಮತ್ತು ರಚಿಸಲಾದ ಅನುವಾದಗಳು ಬದಲಾಗುವುದಿಲ್ಲ.

| ನಿಜವಾಗಿ ತೆಗೆದುಹಾಕಿದ ಅಥವಾ ಉಳಿಸಿದ ಭಾಗ | ಕಾರಣ | ಅದರ ಬದಲಿ |
| --- | --- | --- |
| ಅಳಿಸಿ `03-GettingStarted/02-client/client_example_rust.rs` | ಹಳೆಯ lifecycle; ಚಲಾಯಿಸಬಹುದಾದ ಆಧುನಿಕ Rust client‌ನ ನಕಲು, ಸ್ವತಂತ್ರ manifest ಇಲ್ಲ/test entry ಇಲ್ಲ; ಅಸ್ತಿತ್ವದಲ್ಲಿಲ್ಲದ ಪಕ್ಕದ server ಅನ್ನು ಉಲ್ಲೇಖಿಸುತ್ತದೆ | [ಆಧುನಿಕ Rust ಪರಿಹಾರ](../03-GettingStarted/02-client/solution/rust/README.md); client ಪಾಠ ಆ ಲಿಂಕ್ ಉಳಿಸಿಕೊಂಡು ಬದಲಿ ಟಿಪ್ಪಣಿಯನ್ನು ಸೇರಿಸುತ್ತದೆ |
| ಅಳಿಸಿ `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR transport ಆಧುನಿಕವಾದರೂ Sampling ಇನ್ನೂ deprecated ಆಗಿದೆ; ನೇರ-provider ಹೋಲಿಕೆಯು ಈಗಿರುವ generation ಬೋಧನೆಯನ್ನು ನಕಲಿಸುತ್ತದೆ | [ನೇರ-provider model clients](../03-GettingStarted/03-llm-client/README.md), [ನೇರ generation](../05-AdvancedTopics/mcp-sampling/README.md), ಮತ್ತು [MRTR elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| ಅಳಿಸಿ `03-GettingStarted/14-sampling/solution/README.md` ಮತ್ತು `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | ಉತ್ಪನ್ನ ಕಾರ್ಯವು ಅದೇ deprecated ಸಾಮರ್ಥ್ಯವನ್ನು ಪುನರಾವರ್ತಿಸುತ್ತದೆ ಮತ್ತು ಅಳಿಸಲಾದ provider helper ಮೇಲೆ ಅವಲಂಬಿತವಾಗಿದೆ | [ಪಾಠದ ಬದಲಿ ಟಿಪ್ಪಣಿ](../03-GettingStarted/14-sampling/README.md); ನಕಲಿ ಕಾರ್ಯವೂ ಭವಿಷ್ಯದಲ್ಲಿ ಮುರಿದ sample ಲಿಂಕ್‌ಗಳೂ ಇಲ್ಲ |
| ಇದರಿಂದ tutorial ವಿಭಾಗಗಳು ಮತ್ತು snippets ತೆಗೆದುಹಾಕಿ `03-GettingStarted/14-sampling/README.md` | MRTR Sampling ಅನ್ನು ಪ್ರಸ್ತುತವಾಗಿಸುತ್ತದೆ ಎಂದು ಹಳೆಯ ಪಠ್ಯ ತಪ್ಪಾಗಿ ಹೇಳಿತ್ತು | ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಮಾರ್ಗದಲ್ಲಿನ ಚಿಕ್ಕ ಬದಲಿ ಟಿಪ್ಪಣಿ; ನೇರ-provider/ಪ್ರಸ್ತುತ elicitation ಮತ್ತು ನಿಯಮಾತ್ಮಕ deprecated ಸ್ಥಿತಿಯ/ಬದಲಾವಣೆ ದಾಖಲೆಗಳ ಲಿಂಕ್‌ಗಳೊಂದಿಗೆ |
| ಅಳಿಸಿ `03-GettingStarted/tests/python/test_sampling.py`; ಸಾಮರ್ಥ್ಯಕ್ಕೆ ಸಂಬಂಧಿಸದ ರಕ್ಷಣಾ checks ಮಾತ್ರ ಬದಲಿಯಾಗಿ ಇರಿಸಿ | Sample-ನಿರ್ದಿಷ್ಟ catalog/provider checks‌ಗೆ ಇನ್ನು ಮಾಲೀಕ sample ಇಲ್ಲ; ಸಂಬಂಧವಿಲ್ಲದ continuation protection ಅಳಿಸುವುದು coverage ಕಡಿಮೆ ಮಾಡುತ್ತದೆ | [ಪರೀಕ್ಷೆಗಾಗಿ ಮಾತ್ರ ಇರುವ elicitation fixture](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR regressions](../../../03-GettingStarted/tests/python/test_mrtr.py), ಮತ್ತು ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ [ನೇರ-provider tests](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` authenticated subject binding ಅನ್ನು ಉಳಿಸುತ್ತದೆ |
| ಸ್ವತಂತ್ರ Roots/Module 05ರ Sampling ಪಾಠದ ಫೋಲ್ಡರ್ ಹೆಸರುಗಳು | ತೆಗೆದುಹಾಕಲು ಪರಿಗಣಿಸಬೇಡಿ: ವಿಷಯವು ಈಗಾಗಲೇ ಸ್ಪಷ್ಟ context/ನೇರ APIs | ಪ್ರಸ್ತುತ ಬದಲಿಗಳನ್ನು ಉಳಿಸಿ ಮತ್ತು deprecated ಟಿಪ್ಪಣಿಗಳನ್ನು ಸ್ಪಷ್ಟಪಡಿಸಿ |
| Apps ಅಪ್ಲಿಕೇಶನ್ tool‌ನ ಹೆಸರು `ping` | ತೆಗೆದುಹಾಕಲಾದ core RPC ಅಲ್ಲ; ಸಾಮಾನ್ಯ `tools/call` ಹೆಸರುಗಳನ್ನು ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಧರಿಸುತ್ತದೆ | Apps ಕಾರ್ಯಕ್ಷಮತೆಯನ್ನು ಉಳಿಸಿ; ಗೊಂದಲ ತಪ್ಪಿಸಲು ಅಗತ್ಯವಿದ್ದರೆ ಮಾತ್ರ ಸ್ಪಷ್ಟಪಡಿಸಿ ಅಥವಾ ಮರುಹೆಸರಿಸಿ |

ಒಟ್ಟು 15 ಫೈಲ್‌ಗಳನ್ನು ತೆಗೆದುಹಾಕಲಾಗಿದೆ: Rust ಪಟ್ಟಿ, lesson-14ರ 13 code/ದಸ್ತಾವೇಜು ಫೈಲ್‌ಗಳು
ಮತ್ತು Sampling test ಫೈಲ್. ಪಾಠದ ಮಾರ್ಗವು ಚಿಕ್ಕ ಟಿಪ್ಪಣಿಯಾಗಿ ಉಳಿಯುತ್ತದೆ.
ಯಾವ SDK ಆವೃತ್ತಿಯೂ ಬದಲಾಗಿಲ್ಲ; ಹಳೆಯ ಎರಡು manifests ತೆಗೆದುಹಾಕುವುದು ಆವೃತ್ತಿ ಹೆಚ್ಚಿಸುವುದಲ್ಲ.

ಒಳಬರುವ ನ್ಯಾವಿಗೇಶನ್ ತಿದ್ದುಪಡಿಗಳು root `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, client ಮತ್ತು advanced-server ಪಾಠಗಳು, Apps
ನ್ಯಾವಿಗೇಶನ್, ಹಂಚಿಕೊಂಡ Python test ದಸ್ತಾವೇಜುಗಳು ಮತ್ತು ಪ್ರಸ್ತುತ `changelog.md`
ಪ್ರವೇಶವನ್ನು ಒಳಗೊಳ್ಳುತ್ತವೆ. ಐತಿಹಾಸಿಕ changelog/ಪರಿಶೀಲನಾ ಮಾರ್ಗದ ಉಲ್ಲೇಖಗಳು ಇತಿಹಾಸವಾಗಿ ಉಳಿಯುತ್ತವೆ; ಸಕ್ರಿಯ
ಲಿಂಕ್‌ಗಳಾಗಿಯೂ ಸೂಚನೆಗಳಾಗಿಯೂ ಅಲ್ಲ. `.github/samples.json` ಇನ್ನು ಯಾವುದನ್ನೂ ನೋಂದಾಯಿಸುವುದಿಲ್ಲ
ಅಳಿಸಲಾದ sample; ಬದಲಿ ಟಿಪ್ಪಣಿಯಲ್ಲಿ Python fences ಇರುವುದನ್ನು documentation snippet checks ಇನ್ನು ನಿರೀಕ್ಷಿಸುವುದಿಲ್ಲ
ಮತ್ತು CI ಆಯ್ಕೆ regressions ನಿವೃತ್ತ roots ಅನ್ನು ತಿರಸ್ಕರಿಸುತ್ತವೆ.

Continuation ಸಮಗ್ರತೆ, ಅವಧಿ ಮುಗಿಯುವಿಕೆ, request/caller binding ಮತ್ತು ಒಂದೇ ರೀತಿಯ replay
ನೈಜ SDK elicitation ಮೂಲಕ ಇನ್ನೂ ಪರೀಕ್ಷಿತವಾಗಿವೆ. test-only fixture ಹೊಸ
gap sample, production approval system ಅಥವಾ layer 3ರ ಬದಲಿಯಲ್ಲ.

## ಪಠ್ಯಕ್ರಮದ ನಕ್ಷೆ

ಭಾಷೆಗಳು ಚಲಾಯಿಸಬಹುದಾದ source ಅಥವಾ ತೋರಿಸಲಾದ snippets ಅನ್ನು ಸೂಚಿಸುತ್ತವೆ; ಅನುವಾದಗಳನ್ನು ಅಲ್ಲ.
Module 03 ಸಾಮಾನ್ಯವಾಗಿ Python, TypeScript, C#, Java ಮತ್ತು Rust ಅನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ; ಅದರ JavaScript
ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಕೂಡ ಮುಖ್ಯ ಉದಾಹರಣೆಯಾಗಿದೆ. Module 05 ಬಹುಪಾಲು Python ಜೊತೆಗೆ Java
OAuth ಮತ್ತು Python/C# ಆಧಾರಿತ hosted agents ಒಳಗೊಂಡಿದೆ. ಕೆಳಗಿನ ಭಾಷಾ ಕೊರತೆಗಳು SDK ವೈಫಲ್ಯಗಳಲ್ಲ.

| Module/ಪಾಠ | ಪರಿಕಲ್ಪನೆಗಳು | ಭಾಷೆಗಳು ಅಥವಾ ರೂಪ |
| --- | --- | --- |
| 00 ಪರಿಚಯ; ಪದಕೋಶ | Hosts, clients, servers, ಪರಿಭಾಷೆ | ಪರಿಕಲ್ಪನಾತ್ಮಕ |
| 01 ಮೂಲ ಪರಿಕಲ್ಪನೆಗಳು; ಏನು ಬದಲಾಗಿದೆ | Tools/ಸಂಪನ್ಮೂಲಗಳು/prompts, metadata, ಅನ್ವೇಷಣೆ, ಐತಿಹಾಸಿಕ ವ್ಯತ್ಯಾಸ | Python, JavaScript, C#, Java snippets; migration ರೇಖಾಚಿತ್ರಗಳು |
| 02 ಭದ್ರತೆ; ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳು; ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು ಮತ್ತು ತ್ವರಿತ ಉಲ್ಲೇಖ ಪುಟಗಳು | ಅಧಿಕಾರ ಮಿತಿಗಳು, prompt injection, ನಂಬಿಕೆ, scopes | ಪರಿಕಲ್ಪನೆಗಳು, TypeScript CIMD sample |
| 02 Azure Content Safety ಮತ್ತು ಅನುಷ್ಠಾನ ಮಾರ್ಗದರ್ಶಿ | Provider ಸುರಕ್ಷತಾ ಗಡಿ | ಪ್ರಾಯೋಗಿಕ samples‌ಗೆ ಜೋಡಿಸಲಾದ ಪರಿಕಲ್ಪನೆಗಳು |
| 03.01 ಮೊದಲ server | Tools ಮತ್ತು transports | Python, TypeScript, C#, Java, Rust |
| 03.02 Client | ಅನ್ವೇಷಣೆ, tool ಪಟ್ಟಿ/ಕರೆ ಮಾಡುವುದು | Python, TypeScript, C#, Java, Rust |
| 03.03 LLM client | Client ನಿರ್ವಹಿಸುವ ನೇರ provider ಏಕೀಕರಣ | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Host ಸಂರಚನೆ | JSON ಮತ್ತು ಚಲಾಯಿಸಬಹುದಾದ server ಲಿಂಕ್‌ಗಳು |
| 03.05 Stdio | ಸ್ಥಳೀಯ process transport, stderr ಶಿಸ್ತು | Python, TypeScript, C# |
| 03.06 HTTP streaming | ಸ್ಥಿತಿರಹಿತ HTTP, request-ಮಟ್ಟದ ಪ್ರಗತಿ | Python, C#, Java, Rust |
| 03.07 Toolkit | Host/model ಪ್ರಯೋಗಗಳು | Python ಕಾರ್ಯ ಮತ್ತು host ಮಾರ್ಗದರ್ಶನ |
| 03.08 ಪರೀಕ್ಷೆ | Wire assertions ಮತ್ತು provider mocks | ಹಂಚಿಕೊಂಡ Python, Node, C#, Java, Rust suites |
| 03.09 ನಿಯೋಜನೆ | ಸ್ಥಿತಿರಹಿತ ನಿಯೋಜನೆ ಮತ್ತು ಅಧಿಕಾರೀಕರಣ | ಪರಿಕಲ್ಪನಾತ್ಮಕ |
| 03.10 ಉನ್ನತ ಮಟ್ಟದ ವಿಷಯಗಳು | ಕೆಳಮಟ್ಟದ tools ಮತ್ತು validation | Python, TypeScript |
| 03.11 ಸರಳ auth | Bearer/JWT access tokens, scopes | Python, TypeScript |
| 03.12 Hosts | Host-ನಿರ್ದಿಷ್ಟ ಸಂರಚನೆ | JSON ಮತ್ತು ಮಾರ್ಗದರ್ಶನ |
| 03.13 Inspector | Tool ಅನ್ವೇಷಣೆ, ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ, debugging | Inspector commands |
| 03.14 Sampling ಬದಲಿ ಟಿಪ್ಪಣಿ | ನೇರ-provider ಮತ್ತು elicitation ಉಲ್ಲೇಖಗಳು; deprecated tutorial ಅನ್ನು layer 2ರಲ್ಲಿ ತೆಗೆದುಹಾಕಲಾಗಿದೆ | ಉಲ್ಲೇಖಕ್ಕಾಗಿ ಮಾತ್ರ; ಚಲಾಯಿಸಬಹುದಾದ Sampling ಡೆಮೊ ಇಲ್ಲ |
| 03.15 Apps | UI ಸಂಪನ್ಮೂಲ, tools, sandboxed host | TypeScript ಮಾತ್ರ |
| 03.16 Foundry Toolbox | ಬಾಹ್ಯ toolbox tools | Python; cloud ಅಗತ್ಯ |
| 03.17 ಸ್ಥಿತಿರಹಿತ core | ಅನ್ವೇಷಣೆ, metadata, ಸ್ಪಷ್ಟ handles, round-robin listeners, ಖಾಸಗಿ cache ಸೂಚನೆಗಳು | Python, TypeScript, C# |
| 03.18 ಬಹು round-trip ಇನ್‌ಪುಟ್ | Elicitation, ಬಳಕೆದಾರರ ನಿರ್ಧಾರಗಳು, ಸಂರಕ್ಷಿತ ಸ್ಥಿತಿ, retry IDs, replay ಮಿತಿಗಳು | Python, TypeScript, C# |
| 03 ಕ್ಯಾಲ್ಕುಲೇಟರ್‌ಗಳು | Tool ಅನುಷ್ಠಾನಗಳು, ದೋಷಗಳು, ಆಧುನಿಕ wire checks | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 ಪ್ರಾಯೋಗಿಕ ಅನುಷ್ಠಾನ; ಪುಟವಿಂಗಡಣೆ | Tools/ಸಂಪನ್ಮೂಲಗಳು/prompts, ವಿಷಯ ಸುರಕ್ಷತೆ, ನಿಯೋಜನೆ, ಪುಟವಿಂಗಡಣೆ | Python, TypeScript, JavaScript, C#, Java; Python‌ನಲ್ಲಿ ಪುಟವಿಂಗಡಣೆ |
| 05.01 ಏಕೀಕರಣ | Provider ಗಡಿಗಳು | ಹಂಚಿಕೊಂಡ Python |
| 05.02 ಬಹುರೂಪಿ | ಟೈಪ್ ಮಾಡಿದ ಚಿತ್ರ/ಆಡಿಯೊ/ಪಠ್ಯ ವಿಷಯ | ಹಂಚಿಕೊಂಡ Python |
| 05.03 OAuth | OAuth-ರಕ್ಷಿತ ಆಧುನಿಕ MCP | Java/Spring AI |
| 05.04 ಸ್ಪಷ್ಟ context | ಅನುಮತಿಪಟ್ಟಿಯಲ್ಲಿರುವ arguments, resource URIs, ಅವಧಿ ಮುಗಿಯುವ handles | ಹಂಚಿಕೊಂಡ Python |
| 05.05 Routing | ಅಪ್ಲಿಕೇಶನ್ routing; header ಮಾರ್ಗದರ್ಶನ | ಹಂಚಿಕೊಂಡ Python; ಚಲಾಯಿಸಬಹುದಾದ header gateway ಇಲ್ಲ |
| 05.06 ನೇರ generation | ನೇರ provider API, budgets, ವೈಫಲ್ಯ ನಿರ್ವಹಣೆ | ಹಂಚಿಕೊಂಡ Python |
| 05.07 ಸ್ಕೇಲಿಂಗ್ | ಪ್ರತಿಕೃತಿಗಳು ಮತ್ತು ಅಪ್ಲಿಕೇಶನ್ ಸ್ಥಿತಿ | ಪರಿಕಲ್ಪನಾತ್ಮಕ; ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ರೌಂಡ್-ರಾಬಿನ್ ಉದಾಹರಣೆ ಇಲ್ಲ |
| 05.08 ಭದ್ರತೆ | ಪ್ರತಿ ಕಾರ್ಯಾಚರಣೆಗೆ ಅನುಮತೀಕರಣ | Python ಲಿಂಕ್‌ಗಳು ಮತ್ತು ಮಾರ್ಗದರ್ಶನ |
| 05.09 ವೆಬ್ ಹುಡುಕಾಟ | ಒದಗಿಸುವವರಿಂದ ಬೆಂಬಲಿತ ಸಾಧನಗಳು | Python |
| 05.10 ನೈಜ-ಸಮಯದ ಸ್ಟ್ರೀಮಿಂಗ್ | ಮಿತಿಗೊಳಿಸಿದ ಪ್ರಗತಿ/ರದ್ದುಗೊಳಿಸುವಿಕೆ | ಹಂಚಿಕೊಂಡ Python; ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಚಂದಾದಾರಿಕೆ ಉದಾಹರಣೆ ಇಲ್ಲ |
| 05.11 ನೈಜ-ಸಮಯದ ಹುಡುಕಾಟ | ಸಂದರ್ಭಕ್ಕೆ ಹೊಂದುವ ಪ್ರಶ್ನೆಗಳು | ಹಂಚಿಕೊಂಡ Python |
| 05.12 Entra | ಗುರುತು ಮತ್ತು ಅನುಮತೀಕರಣ | ಮಾರ್ಗದರ್ಶನ; ಕ್ಲೌಡ್ ಗಡಿ |
| 05.13 Foundry ಏಜೆಂಟ್ ಏಕೀಕರಣ | MCP ಸೇತುವೆ ಮತ್ತು ಒದಗಿಸುವವರ ಪ್ರತ್ಯೇಕತೆ | Python/ನೋಟ್‌ಬುಕ್ |
| 05.14 ಸಂದರ್ಭ ಎಂಜಿನಿಯರಿಂಗ್ | ಸಂದರ್ಭ ಬಜೆಟ್‌ಗಳು ಮತ್ತು ಮರುಪಡೆಯುವಿಕೆ | ಹಂಚಿಕೊಂಡ Python |
| 05.15 ಕಸ್ಟಮ್ ಸಾರಿಗೆ | ನೈಜ MCP ಸಂದೇಶಗಳನ್ನು ಸಾಗಿಸುವ ಪ್ರಕ್ರಿಯೆಯೊಳಗಿನ ಸರತಿ | Python |
| 05.16 ಪ್ರೋಟೋಕಾಲ್ ವೈಶಿಷ್ಟ್ಯಗಳು | ಅನ್ವೇಷಣೆ, MRTR ವಿನಂತಿ, ಪ್ರಗತಿ, ಕ್ಯಾಶ್ ಸೂಚನೆಗಳು | ಹಂಚಿಕೊಂಡ Python |
| 05.17 ಪ್ರತಿಕೂಲ ಏಜೆಂಟ್‌ಗಳು | ಹಂಚಿಕೊಂಡ ಸಾಧನಗಳು, ಪರಸ್ಪರ ವಿರೋಧಿ ತಾರ್ಕಿಕ ಪಾತ್ರಗಳು | ಹಂಚಿಕೊಂಡ Python |
| 05.18 ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಏಜೆಂಟ್ | ಟೂಲ್‌ಬಾಕ್ಸ್ ಅನ್ವೇಷಣೆ, ಅನುಮೋದನೆಗಳು, ಸಾಧನ ಹುಡುಕಾಟ | Python, C#; ಕ್ಲೌಡ್ ಅಗತ್ಯ |
| 06 ಸಮುದಾಯ | ಕೊಡುಗೆ ವಿನ್ಯಾಸ ಮತ್ತು ಮಿತಿಗೊಳಿಸಿದ CSV ಸಾಧನಗಳು | Python |
| 07 ಆರಂಭಿಕ ಅಳವಡಿಕೆ; Microsoft ಸರ್ವರ್‌ಗಳು | ಸನ್ನಿವೇಶಗಳ ಹೊಂದಾಣಿಕೆ ಮತ್ತು ಹೋಸ್ಟ್/ಸೇವಾ ಗಡಿಗಳು | Python ಸನ್ನಿವೇಶಗಳು ಮತ್ತು ಪರಿಕಲ್ಪನಾತ್ಮಕ ಮಾರ್ಗದರ್ಶನ |
| 08 ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು; ವಿಶ್ವಾಸಾರ್ಹತೆಯ ಸೈಡ್‌ಕಾರ್‌ಗಳು | ಮೌಲ್ಯೀಕರಣ, ಮರುಪ್ರಯತ್ನಗಳು, ಐಡೆಂಪೊಟೆನ್ಸಿ, ರದ್ದುಗೊಳಿಸುವಿಕೆ | Python |
| 09 ಪ್ರಕರಣ ಅಧ್ಯಯನ ಸೂಚಿ | ಉತ್ಪಾದನಾ ಮಾದರಿಗಳು ಮತ್ತು ಎಚ್ಚರಿಕೆಗಳು | ಪರಿಕಲ್ಪನಾತ್ಮಕ |
| 09 Azure DevOps/YouTube | ಬಾಹ್ಯ ಸ್ವಯಂಚಾಲನೆ ಮತ್ತು ಬರವಣಿಗೆಗೆ ಅನುಮೋದನೆ | ಪರಿಕಲ್ಪನಾತ್ಮಕ/ಬಾಹ್ಯ |
| 09 API Management | API-ಯಿಂದ-ಸಾಧನಕ್ಕೆ ಗೇಟ್‌ವೇ | ಬಾಹ್ಯ/ಕ್ಲೌಡ್ ಮಾರ್ಗದರ್ಶನ |
| 09 Docs MCP, ಸನ್ನಿವೇಶಗಳು 1-3 | ಮರುಪಡೆಯುವಿಕೆ, ಅಧ್ಯಯನ ಯೋಜನೆಗಳು, ಎಡಿಟರ್ ಏಕೀಕರಣ | Python ಮತ್ತು ಹೋಸ್ಟ್ ಸಂರಚನೆ |
| 09 Publora | ದೂರಸ್ಥ ಪ್ರಕಟಣೆ ಮತ್ತು ಅನುಮತೀಕರಣ | ಬಾಹ್ಯ ಸೇವಾ ಮಾರ್ಗದರ್ಶನ |
| 09 ಪ್ರಯಾಣ ಏಜೆಂಟ್‌ಗಳು | ಏಜೆಂಟ್ ಸಂಯೋಜನೆ | ಬಾಹ್ಯ ಮಾದರಿ ಮಾರ್ಗದರ್ಶನ |
| 10 ಪ್ರಯೋಗಾಲಯ 1 | ಮಾದರಿಗಳು ಮತ್ತು ಹೋಸ್ಟ್‌ಗಳು | ಟೂಲ್‌ಕಿಟ್ ಸಂರಚನೆ |
| 10 ಪ್ರಯೋಗಾಲಯ 2 | ಬ್ರೌಸರ್ ಸಾಧನಗಳು ಮತ್ತು ಮಾದರಿ ಕ್ಲೈಂಟ್ | Python |
| 10 ಪ್ರಯೋಗಾಲಯ 3 | ಹವಾಮಾನ ಸರ್ವರ್ ಮತ್ತು Inspector | Python |
| 10 ಪ್ರಯೋಗಾಲಯ 4 | ಅನುಮತಿಗೊಳಿಸಿದ GitHub/VS Code ಸ್ವಯಂಚಾಲನೆ | Python |
| 11.00 ಪರಿಚಯ | ಡೇಟಾಬೇಸ್ ಏಕೀಕರಣ | Python ಹಂಚಿಕೊಂಡ ಚಿಲ್ಲರೆ ಪರಿಹಾರ |
| 11.01 ವಾಸ್ತುಶಿಲ್ಪ | ರೆಪೊಸಿಟರಿ/ಒದಗಿಸುವವರ ಗಡಿಗಳು | Python ಹಂಚಿಕೊಂಡ ಚಿಲ್ಲರೆ ಪರಿಹಾರ |
| 11.02 ಭದ್ರತೆ | ಅಂಗಡಿ ಅನುಮತೀಕರಣ ಮತ್ತು ಬಾಡಿಗೆದಾರ ಪ್ರತ್ಯೇಕತೆ | Python ಹಂಚಿಕೊಂಡ ಚಿಲ್ಲರೆ ಪರಿಹಾರ |
| 11.03 ಸೆಟಪ್ | ಅವಲಂಬನೆಗಳು ಮತ್ತು ಸ್ಥಳೀಯ ಸೇವೆಗಳು | Python, SQL, ಕಂಟೇನರ್‌ಗಳು |
| 11.04 ಡೇಟಾಬೇಸ್ | ಸ್ಕೀಮಾ, ಸಾಲು ಭದ್ರತೆ, ವೆಕ್ಟರ್‌ಗಳು | SQL |
| 11.05 MCP ಸರ್ವರ್ | ಆಧುನಿಕ ಜೀವನಚಕ್ರ ಮತ್ತು MRTR | Python |
| 11.06 ಸಾಧನಗಳು | ಮಿತಿಗೊಳಿಸಿದ ಚಿಲ್ಲರೆ ಪ್ರಶ್ನೆಗಳು | Python |
| 11.07 ಅರ್ಥಾಧಾರಿತ ಹುಡುಕಾಟ | ಎಂಬೆಡ್ಡಿಂಗ್ ಗಡಿ ಮತ್ತು ಮರುಪಡೆಯುವಿಕೆ | Python, PostgreSQL/pgvector |
| 11.08 ಪರೀಕ್ಷೆ | ಪ್ರೋಟೋಕಾಲ್ ಮತ್ತು ಡೇಟಾಬೇಸ್ ಏಕೀಕರಣ | Python |
| 11.09 VS Code | ಸ್ಥಳೀಯ ಹೋಸ್ಟ್ ಸಂರಚನೆ | JSON |
| 11.10 ನಿಯೋಜನೆ | ಸಂರಕ್ಷಿತ ದೂರಸ್ಥ ಗಡಿ | ಮಾರ್ಗದರ್ಶನ; ಸ್ಥಳೀಯ ಮಾದರಿ stdio ಬಳಸುತ್ತದೆ |
| 11.11 ಮೇಲ್ವಿಚಾರಣೆ | ಅಪ್ಲಿಕೇಶನ್ ಲಾಗ್‌ಗಳು ಮತ್ತು ಮೆಟ್ರಿಕ್‌ಗಳು | Python; ಪ್ರೋಟೋಕಾಲ್ ಲಾಗಿಂಗ್‌ಗೆ ವಲಸೆ ಅಗತ್ಯ |
| 11.12 ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು | ಅನುಮತೀಕರಣ, ವೈಫಲ್ಯ ನಿರ್ವಹಣೆ, ಕಾರ್ಯಾಚರಣೆಗಳು | Python ಹಂಚಿಕೊಂಡ ಪರಿಹಾರ |
| 12 ಸಾಧನಗಳು; 12.01 Copilot ಅಪ್ಲಿಕೇಶನ್ | ಹೋಸ್ಟ್ ಸೆಟಪ್ ಮತ್ತು ಸಾಧನ ಅನುಮೋದನೆ | ಸಂರಚನೆ ಮತ್ತು ಮಾರ್ಗದರ್ಶನ |

## ಅಂತರ ವಿಶ್ಲೇಷಣೆ

P1 ಎಂದರೆ ಕೋರ್ ಸರ್ವರ್/ಕ್ಲೈಂಟ್‌ನ ಸರಿಯಾದ ಕಾರ್ಯನಿರ್ವಹಣೆ ಮತ್ತು ತೆಗೆದುಹಾಕಲಾದ ಬೋಧನಾ ವಿಷಯದ ಬದಲಾವಣೆ.
P2 ಎಂದರೆ ಐಚ್ಛಿಕ ವಿಸ್ತರಣೆಗಳು, ಕಾರ್ಯಾಚರಣೆಯ ಆಳ ಮತ್ತು ಹೆಚ್ಚುವರಿ ಭಾಷಾ ಸಮಾನತೆ.
P3 ಎಂದರೆ ಪೂರಕ ಬೋಧನೆ. ಪ್ರಸ್ತಾವಿತ ಮಾರ್ಗಗಳು ಅಸ್ತಿತ್ವಕ್ಕೆ ಬರುವವರೆಗೆ ಲಿಂಕ್‌ಗಳಲ್ಲ.
ಸಂಪೂರ್ಣ ರೆಪೊಸಿಟರಿಯ ಮೂಲ ಕೋಡ್ ಹುಡುಕಾಟದಲ್ಲಿ ಸ್ಪಷ್ಟವಾಗಿ ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, ಅಥವಾ JSON Schema `2020-12` ಅಭ್ಯಾಸ ಕಂಡುಬಂದಿಲ್ಲ.
SDKಯಲ್ಲಿ ಸೂಚ್ಯ ಬೆಂಬಲವಿರುವುದೇ ಆ ವೈಶಿಷ್ಟ್ಯವನ್ನು ಅಭ್ಯಾಸ ಮಾಡುವ ಪಾಠಕ್ಕೆ ಸಮಾನವಲ್ಲ.

| ಪರಿಕಲ್ಪನೆ | ಪ್ರಸ್ತುತ ಒಳಗೊಂಡಿದೆಯೇ? (ಎಲ್ಲಿ) | ಅಂತರ | ಪ್ರಸ್ತಾವಿತ ಮಾದರಿ | ಗುರಿ ಮಾಡ್ಯೂಲ್ | ಭಾಷೆಗಳು | ಆದ್ಯತೆ (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| ಸ್ಥಿತಿರಹಿತ ವಿನಂತಿಗಳು ಮತ್ತು ಸ್ಪಷ್ಟ ಹ್ಯಾಂಡಲ್‌ಗಳು | [03.17](../03-GettingStarted/17-stateless-core/README.md), ಪದರ 3ರಲ್ಲಿ ಸೇರಿಸಲಾಗಿದೆ | ಮೂರು ಭಾಷೆಗಳಿಗೆ ಪೂರ್ಣಗೊಂಡಿದೆ; ವಿತರಿತ ಸ್ಥಿರೀಕರಣ ವ್ಯಾಪ್ತಿಯಲ್ಲಿಲ್ಲ | ಹಂಚಿಕೊಂಡ ಅಪ್ಲಿಕೇಶನ್ ಸ್ಟೋರ್, ಸ್ಪಷ್ಟ ಬಾಸ್ಕೆಟ್ ಹ್ಯಾಂಡಲ್, ಎರಡು ಲಿಸನರ್‌ಗಳು, ಅಫಿನಿಟಿ ಇಲ್ಲ | 03 | Python, TypeScript, C# | P1 |
| ಅನ್ವೇಷಣೆ ಮತ್ತು ಆವೃತ್ತಿ ಆಯ್ಕೆ | [03.17](../03-GettingStarted/17-stateless-core/README.md), ಪದರ 3ರಲ್ಲಿ ಸೇರಿಸಲಾಗಿದೆ | ಮೂರು ಭಾಷೆಗಳಿಗೆ ಪೂರ್ಣಗೊಂಡಿದೆ; ನಿಖರ Python ಪಿನ್‌ಗಳನ್ನು CIಯಲ್ಲಿ ಪರಿಶೀಲಿಸಲಾಗಿದೆ | ನೈಜ STDIO ಅನ್ವೇಷಣೆ, ಬೆಂಬಲಿಸದ ಆರಂಭಿಕ ಆವೃತ್ತಿಯ ದೋಷಗಳು, HTTP ಮರುಪಡೆಯುವಿಕೆ, ಆಧುನಿಕ SDK ಕ್ಲೈಂಟ್‌ಗಳು ಮಾತ್ರ | 03 | Python, TypeScript, C# | P1 |
| MRTR ವಿನಂತಿ | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), ಪದರ 3ರಲ್ಲಿ ಸೇರಿಸಲಾಗಿದೆ | ಮೂರು ಭಾಷೆಗಳಿಗೆ ಪೂರ್ಣಗೊಂಡಿದೆ; ನಿಖರ Python ಪಿನ್‌ಗಳನ್ನು CIಯಲ್ಲಿ ಪರಿಶೀಲಿಸಲಾಗಿದೆ | ಸಂವೇದನಾಶೀಲವಲ್ಲದ ಬಳಕೆದಾರ ಇನ್‌ಪುಟ್, ಸ್ವೀಕರಿಸಿ/ನಿರಾಕರಿಸಿ/ರದ್ದುಮಾಡಿ, ಸಂರಕ್ಷಿತ ಸ್ಥಿತಿ, ನಿಖರ ಪ್ರತಿಧ್ವನಿ ಮತ್ತು ಹೊಸ IDಗಳು | 03 | Python, TypeScript, C# | P1 |
| Roots ಬದಲಾವಣೆ | [03.17](../03-GettingStarted/17-stateless-core/README.md), ಪದರ 3ರಲ್ಲಿ ಸೇರಿಸಲಾಗಿದೆ | ಮೂರು ಭಾಷೆಗಳಿಗೆ ಪೂರ್ಣಗೊಂಡಿದೆ | ಅನುಮತಿಸಿದ ಡಾಕ್ಯುಮೆಂಟ್ ಕೀಗಳನ್ನು ಸಾಮಾನ್ಯ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳಾಗಿ ಬಳಸಿ; ಅನಿಯಂತ್ರಿತ ಮಾರ್ಗಗಳು ಅಥವಾ Roots ಸಾಮರ್ಥ್ಯ ಇಲ್ಲ | 03 | Python, TypeScript, C# | P1 |
| Sampling ಬದಲಾವಣೆ | 03.03ರಲ್ಲಿ ನೇರ ಒದಗಿಸುವವರ ಕ್ಲೈಂಟ್‌ಗಳು; 05.06ರಲ್ಲಿ ಜನರೇಷನ್; [ಬದಲಿ ಟಿಪ್ಪಣಿ](../03-GettingStarted/14-sampling/README.md) | ಮರುಬಳಕೆ ಮತ್ತು ಹೊಸ ಅಡ್ಡ-ಭಾಷಾ ಬಳಕೆದಾರ ಇನ್‌ಪುಟ್/ಸಂದರ್ಭ ಲಿಂಕ್‌ಗಳ ಮೂಲಕ ಪೂರ್ಣಗೊಂಡಿದೆ | ನಕಲಿ Sampling ಪೇಲೋಡ್ ಮಾದರಿ ಇಲ್ಲ; MRTR, Sampling ಅನ್ನು ಮತ್ತೆ ಬಳಕೆಗೆ ತರುವುದಿಲ್ಲ | 03 ಮತ್ತು 05 | ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ Python, TypeScript, C#, Java, Rust ಕ್ಲೈಂಟ್‌ಗಳು | P1 |
| ಬದಲಾವಣೆ ಚಂದಾದಾರಿಕೆಗಳು | ಪ್ರೋಟೋಕಾಲ್ ಸ್ಟ್ರೀಮಿಂಗ್ ಪಾಠಗಳಲ್ಲಿನ ಗದ್ಯ/ಪಾಠಗಳು | ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಐಚ್ಛಿಕ ಸ್ಟ್ರೀಮ್, ದೃಢೀಕರಣ, ಅಧಿಸೂಚನೆ ಟ್ಯಾಗಿಂಗ್, ಸಂಪರ್ಕ ಕಡಿತ ಸ್ವಚ್ಛಗೊಳಿಸುವಿಕೆ ಇಲ್ಲ | `mcp-subscriptions` | 05 | Python, TypeScript, C# ಮೂಲ ಪರಿಶೀಲನೆಯ ನಂತರ | P2 |
| Tasks ವಿಸ್ತರಣೆ | ಕೋರ್ ಪರಿಕಲ್ಪನೆಗಳು ಮತ್ತು ವಲಸೆ ಪಾಠದ ಗದ್ಯ | ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ನಿರಂತರ ಕಾರ್ಯದ/ಪಡೆಯುವಿಕೆ/ನವೀಕರಣ/ರದ್ದುಗೊಳಿಸುವಿಕೆ ಜೀವನಚಕ್ರ ಇಲ್ಲ | `mcp-tasks` ಸ್ಪಷ್ಟ ವಿಸ್ತರಣೆ ಮಾತುಕತೆ ಮತ್ತು ಅಂತಿಮ ಸ್ಥಿತಿಯ ದೋಷಗಳೊಂದಿಗೆ | 05 | Python, TypeScript, C# ಮೂಲ ಪರಿಶೀಲನೆಯ ನಂತರ; Java 2.2 ಆಧುನಿಕ ಕ್ಲೈಂಟ್ ವಿಸ್ತರಣೆಯ ಅಂತರ ದೃಢಪಟ್ಟಿದೆ | P2 |
| MCP Apps | ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ TypeScript ಸರ್ವರ್/03.15ರಲ್ಲಿ ಹೋಸ್ಟ್ | Python/C# ಸಮಾನತೆ ಮತ್ತು ಹೋಸ್ಟ್ ಮ್ಯಾಟ್ರಿಕ್ಸ್ | ಇನ್ನೊಂದು TypeScript ನಕಲು ಸೃಷ್ಟಿಸುವ ಬದಲು ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಪಾಠವನ್ನು ವಿಸ್ತರಿಸಿ | 03.15 | Python, C# ವಿಸ್ತರಣೆ SDK APIಗಳನ್ನು ಪರಿಶೀಲಿಸಿದರೆ ಮಾತ್ರ | P2 |
| ಕ್ಯಾಶ್ ವ್ಯಾಪ್ತಿ ಮತ್ತು ರೂಟಿಂಗ್ ಹೆಡರ್‌ಗಳು | [03.17](../03-GettingStarted/17-stateless-core/README.md) ಗೇಟ್‌ವೇ ಮತ್ತು ವೈರ್ ಪರಿಶೀಲನೆಗಳು | ಹೆಡರ್‌ಗಳ ಸ್ಥಿರತೆ/ಖಾಸಗಿ ಶೂನ್ಯ-TTL ಸೂಚನೆಗಳು ಒಳಗೊಂಡಿವೆ; ಕ್ಯಾಶ್-ಹಿಟ್ ಪ್ರತ್ಯೇಕತೆ ಇನ್ನೂ ಮುಂದೂಡಲಾಗಿದೆ | ಕ್ಯಾಶ್ ಅನುಷ್ಠಾನ ಅಥವಾ ಪರೀಕ್ಷಿಸಿದ ಕ್ಯಾಶ್ ಮರುಬಳಕೆಯ ಪ್ರತಿಪಾದನೆ ಇಲ್ಲ | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry ಮತ್ತು stderr | stderr ಲಾಗರ್‌ಗಳು ಮತ್ತು ಮೇಲ್ವಿಚಾರಣೆಯ ಗದ್ಯ | ಟ್ರೇಸ್-ಸಂದರ್ಭ ಪ್ರಸರಣದ ಅಭ್ಯಾಸ ಇಲ್ಲ; ಚಿಲ್ಲರೆ ಪರಿಹಾರ ಇನ್ನೂ ಹಳೆಯ ಪ್ರೋಟೋಕಾಲ್ ಲಾಗ್‌ಗಳನ್ನು ಹೊರಹಾಕುತ್ತದೆ | `mcp-observability`, ಸ್ಪಷ್ಟ `_meta` ಸಂದರ್ಭ ಮತ್ತು stderr ಸೆರೆಹಿಡಿಯುವಿಕೆ | 05 | Python, TypeScript, C# ಮೂಲ ಪರಿಶೀಲನೆಯ ನಂತರ | P2 |
| ಅನುಮತೀಕರಣ ಬಲಪಡಿಸುವಿಕೆ | TypeScript CIMD ಮಾದರಿ ಮತ್ತು ಇಶ್ಯೂಯರ್ ಪರೀಕ್ಷೆಗಳು | ಹೆಚ್ಚುವರಿ ಭಾಷಾ ಸಮಾನತೆ; ಬಾಹ್ಯ ದೃಢೀಕರಣ ಸೇವೆಯನ್ನು ಪರೀಕ್ಷಿಸಲಾಗಿದೆ ಎಂದು ಊಹಿಸಲಾಗದು | ಪುನರಾವರ್ತಿಸುವ ಬದಲು ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ದೃಢೀಕರಣ ಪಾಠವನ್ನು ವಿಸ್ತರಿಸಿ | 02 | Python, C# ಪರಿಶೀಲಿತ auth SDK ಬೆಂಬಲದ ನಂತರ | P2 |
| ಪೂರ್ಣ JSON Schema 2020-12 | ಸಾಮಾನ್ಯವಾಗಿ ರಚಿಸಿದ ಸ್ಕೀಮಾಗಳು | ಕೇಂದ್ರಿತ `$defs`/`$ref`/ಸಂಯೋಜನೆ ಮತ್ತು ಆಬ್ಜೆಕ್ಟ್ ಅಲ್ಲದ ಔಟ್‌ಪುಟ್ ಪ್ರದರ್ಶನ ಇಲ್ಲ | `mcp-json-schema` ಸ್ಥಳೀಯ-ಮಾತ್ರ ಉಲ್ಲೇಖ ಪರಿಹಾರ ಮತ್ತು ಮೌಲ್ಯೀಕರಣ ಮಿತಿಗಳೊಂದಿಗೆ | 05 | Python, TypeScript, C# ಮೂಲ ಪರಿಶೀಲನೆಯ ನಂತರ | P2 |
| ವಲಸೆಗೆ ಮೊದಲು/ವಲಸೆಯ ನಂತರ | ಸಂರಕ್ಷಿತ 01 ಬದಲಾವಣೆಗಳ ವಿವರ ಪಾಠ | ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಅಕ್ಕಪಕ್ಕದ ವಲಸೆ ವ್ಯತ್ಯಾಸ ಇಲ್ಲ | ಬದಲಿ ಉದಾಹರಣೆಗಳು ಸಾಬೀತಾದ ನಂತರ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಪಾಠಕ್ಕೆ ಟಿಪ್ಪಣಿಯುಕ್ತ ವ್ಯತ್ಯಾಸ ಸೇರಿಸಿ | 01 | ಮೊದಲು Python; ಹಳೆಯ ಶಿಫಾರಸುಗಳನ್ನು ಮತ್ತೆ ತರುವುದಿಲ್ಲ | P3 |

## ಪರಿಶೀಲನಾ ಯೋಜನೆ ಮತ್ತು ಸಾಕ್ಷ್ಯ

**ಪಟ್ಟಿ ಪೂರ್ಣಗೊಂಡಿದೆ:** ಪೂರ್ಣ ಟ್ರ್ಯಾಕ್ ಮಾಡಿದ-ಫೈಲ್ ಸ್ಕ್ಯಾನ್, SDK ಮ್ಯಾನಿಫೆಸ್ಟ್‌ಗಳು, ಇಂಗ್ಲಿಷ್ ವಿಷಯ ನಕ್ಷೆ,
ಅಧಿಕೃತ ನಿರ್ದಿಷ್ಟತೆ ಹೋಲಿಕೆ ಮತ್ತು ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳ ಬೆಂಬಲ ಪರಿಶೀಲನೆಗಳು.
**ಪದರ 1 ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆಯ ಸಾಕ್ಷ್ಯ:** ಇಲ್ಲಿ ದಾಖಲಿಸಲಾಗಿದೆ
[ಪದರ 1 ಫಲಿತಾಂಶಗಳು](#layer-1-outcomes-migration-pr)ಪದರ 1 ಬದಲಾಯಿಸದ ಮಾದರಿಗಳನ್ನು
ಮತ್ತೆ ಕಾರ್ಯಗತಗೊಳಿಸಿ ಪರೀಕ್ಷಿಸಲಿಲ್ಲ, ಮತ್ತು ರೆಪೊಸಿಟರಿಯ ಹಿಂದಿನ ಪರೀಕ್ಷಾ ಪ್ರತಿಪಾದನೆಗಳು ಹೊಸ
ಸಾಕ್ಷ್ಯವಲ್ಲ.

ಆರಂಭಿಕ ಪರಿಸರ ಪರಿಶೀಲನೆಯಲ್ಲಿ Windows Store Python ಲಾಂಚರ್ ಮಾತ್ರ ಕಂಡುಬಂತು; PATHನಲ್ಲಿ
Node/npm/Java/Maven/Rust ಆಜ್ಞೆಗಳು ಇರಲಿಲ್ಲ; ಸ್ಥಾಪಿತ
SDK ಇಲ್ಲವೆಂದು ವರದಿ ಮಾಡಿದ .NET ಲಾಂಚರ್ ಇತ್ತು. Python ಪಟ್ಟಿ ಮಾಡುವ ಪ್ರಯತ್ನವು Python ಪ್ರಕ್ರಿಯೆಯನ್ನು ಆರಂಭಿಸಲಿಲ್ಲ ಮತ್ತು
ನಿಲ್ಲಿಸಲಾಯಿತು; ಪೂರ್ಣಗೊಂಡ ಪಟ್ಟಿಯನ್ನು PowerShell/ಬಳಸಿದ .NET ಮೂಲಕ ಮಾಡಲಾಯಿತು.
ಸ್ಪಷ್ಟವಾಗಿ ಕಾಣೆಯಾದ ಸಾಧನದ ವೈಫಲ್ಯಗಳ ನಂತರ, ಹಂಚಿಕೊಂಡ ಯಂತ್ರದ ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು
ಬದಲಾಯಿಸದೆ ಪ್ರತ್ಯೇಕ ಸಾಧನ ಒದಗಿಸುವಿಕೆಯನ್ನು ಪ್ರಯತ್ನಿಸಿ. ಲಭ್ಯವಿಲ್ಲದ ರನ್‌ಟೈಮ್‌ಗೆ
ಸ್ಯಾಂಡ್‌ಬಾಕ್ಸ್ ಕಾರಣ ಎಂದು ಹೇಳಬೇಡಿ ಅಥವಾ ಮಾದರಿಯನ್ನು LEGACY ಎಂದು ತಪ್ಪಾಗಿ ಗುರುತಿಸಬೇಡಿ.

ಬದಲಾಯಿಸಿದ ಅಥವಾ/ಹೊಸ ಪ್ರತಿಯೊಂದಕ್ಕೂ ನಿಖರ SDK/ರನ್‌ಟೈಮ್, ಬಿಲ್ಡ್/ಪರೀಕ್ಷಾ ಆಜ್ಞೆ,
ನಿರ್ಗಮನ ಕೋಡ್, ಪ್ರೋಟೋಕಾಲ್/ಆವೃತ್ತಿ ದೋಷಗಳು, ವಿನಂತಿ ಮೆಟಾಡೇಟಾ, `resultType`, ಕ್ಯಾಶ್ ಸೂಚನೆಗಳು,
ಅದರಲ್ಲಿರುವ ವೈಶಿಷ್ಟ್ಯಗಳು ಮತ್ತು Inspector 2.17.0 ಫಲಿತಾಂಶವನ್ನು ದಾಖಲಿಸಿ. ಹಳೆಯದಾಗಿರುವ ಎಚ್ಚರಿಕೆಗಳು ಬಂದರೆ ವಿಫಲಗೊಳಿಸಿ.
ಕಚ್ಚಾ HTTPಗಾಗಿ ಅಗತ್ಯ ಹೆಡರ್‌ಗಳು ಇರುವುದನ್ನೂ ಪ್ರೋಟೋಕಾಲ್ ಸೆಷನ್ ಸ್ಥಿತಿ ಇಲ್ಲದಿರುವುದನ್ನೂ ಮೌಲ್ಯೀಕರಿಸಿ.
ಪರೀಕ್ಷೆಗಳಲ್ಲಿ ಮಾತ್ರ ಒದಗಿಸುವವರ ಗಡಿಗಳನ್ನು ಮಾಕ್ ಮಾಡಿ; ನೈಜ ಒದಗಿಸುವವರ ಪರಿಶೀಲನೆಗಳನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ವರದಿ ಮಾಡಿ.
ಪರಿಶೀಲನೆಗಾಗಿ ಆರಂಭಿಸಿದ ಪ್ರತಿಯೊಂದು ಪ್ರಕ್ರಿಯೆಯನ್ನೂ ಸ್ವಚ್ಛಗೊಳಿಸಿ.

ಇಂಗ್ಲಿಷ್ ಮತ್ತು ಅನುವಾದಗಳಲ್ಲಿ ಸ್ಥಳೀಯ ಲಿಂಕ್-ಗುರಿ ಹಾಗೂ ಫ್ರಾಗ್ಮೆಂಟ್ ಮೌಲ್ಯೀಕರಣ ನಡೆಸಿ,
ಹಿಂದಿನಿಂದಲೂ ಇದ್ದ ಅನುವಾದದ ವೈಫಲ್ಯಗಳನ್ನು ಹಿನ್ನಡೆಯಿಂದ ಪ್ರತ್ಯೇಕಿಸಿ. ಅನುವಾದ ಫೈಲ್‌ಗಳನ್ನು
ಕೈಯಾರೆ ಸರಿಪಡಿಸಲಾಗದು. ಬಾಹ್ಯ ಲಿಂಕ್ ಲಭ್ಯತೆ ಪ್ರತ್ಯೇಕ ನೆಟ್‌ವರ್ಕ್
ಪರಿಶೀಲನೆ; ವಾಕ್ಯರಚನೆ ಮಾತ್ರ ಪರಿಶೀಲಿಸುವ Markdown grep ಲಿಂಕ್ ಪರಿಶೀಲಕವಲ್ಲ.
ಯಾವುದೇ ವರ್ಗ ಪರಿಶೀಲಿಸದಿರುವಾಗ ಅಥವಾ ವಿಫಲವಾಗಿರುವಾಗ ಮುರಿದ ಲಿಂಕ್‌ಗಳು ಶೂನ್ಯವೆಂದು ಹೇಳಬೇಡಿ.

## ಪದರ 1 ಫಲಿತಾಂಶಗಳು (ವಲಸೆ PR)

ದಿನಾಂಕ: 2026-12-04. ಶಾಖೆ `leestott-migrate-samples-mcp-2026-07-28`.

### ಮಾಡಿದ ಬದಲಾವಣೆಗಳು

| ಮಾರ್ಗ | ಬದಲಾವಣೆ | ಕಾರಣ |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` ಲಾಗ್‌ಗಳನ್ನು `sales_summary row_count=<n>` Python ಮೂಲಕ `logging` (stderrಗೆ) ಬದಲಾಗಿ `ctx.session.send_log_message` | ಪ್ರೋಟೋಕಾಲ್ Logging ಸಾಮರ್ಥ್ಯವನ್ನು 2026-07-28ರಂದು ಅಸಮ್ಮತಗೊಳಿಸಲಾಗಿದೆ; SDK ಸಹಾಯಕವು ಮೂಲ ಓಟದಲ್ಲಿ 4 ಎಚ್ಚರಿಕೆಗಳನ್ನು `MCPDeprecationWarning` (ಎಬ್ಬಿಸಿತು) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | ಕರೆಗಳು `logging.basicConfig(level=logging.INFO)` ಪರೀಕ್ಷಾ ಸರ್ವರ್ ಎಂಟ್ರಿ ಪಾಯಿಂಟ್‌ನಲ್ಲಿ | ವೈರ್ ಪರೀಕ್ಷೆಯಲ್ಲಿ stderr ಸಾಲು ಕಾಣುವಂತೆ ಮಾಡಿ |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` ಫಿಕ್ಸ್ಚರ್ stderr ಅನ್ನು ಸೆರೆಹಿಡಿಯುತ್ತದೆ; `test_wire_mrtr_and_stderr_logging` ಇಲ್ಲವೆಂದು ದೃಢೀಕರಿಸುತ್ತದೆ `notifications/message` ಇದ್ದರೂ ಸಹ `io.modelcontextprotocol/logLevel: info`, stderr ಸಾಲನ್ನು ದೃಢೀಕರಿಸುತ್ತದೆ ಮತ್ತು ಮರುಪ್ರಯತ್ನವು ಯಾವುದೇ ಲಾಗ್ ಅಧಿಸೂಚನೆಯನ್ನು ಕಳುಹಿಸುವುದಿಲ್ಲವೆಂದು ದೃಢೀಕರಿಸುತ್ತದೆ | ಪ್ರೋಟೋಕಾಲ್ ಲಾಗ್ ಅಧಿಸೂಚನೆ ಬರುತ್ತದೆ ಎಂಬ ದೃಢೀಕರಣವನ್ನು ಬದಲಿಸುತ್ತದೆ |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | ಆಪರೇಟರ್ ಲಾಗ್‌ಗಳು stderrಗೆ ಹೋಗುತ್ತವೆ ಮತ್ತು ಪ್ರೋಟೋಕಾಲ್ ಲಾಗ್ ಅಧಿಸೂಚನೆಗಳನ್ನು ಕಳುಹಿಸುವುದಿಲ್ಲ ಎಂದು ಪಾಠದ ಪಠ್ಯ ಈಗ ಹೇಳುತ್ತದೆ; `08-Testing` ಇದನ್ನು ತೋರಿಸುತ್ತದೆ `-W error` pytest ಆಜ್ಞೆ | ಇಂಗ್ಲಿಷ್ ಪಾಠಗಳನ್ನು ಕೋಡ್‌ಗೆ ಹೊಂದಿಕೆಯಾಗಿರಿಸಿ |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | ನವೀಕರಿಸಿದ ಸಾಲುಗಳು ಮತ್ತು "2026-12-04 ಮರುಮೌಲ್ಯೀಕರಣ" ಉಪವಿಭಾಗ | ವ್ಯತ್ಯಾಸ ಮತ್ತು ಸಾಕ್ಷ್ಯವನ್ನು ದಾಖಲಿಸಿ |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` 2026-07-28 ಎಂದು ಹೇಳುತ್ತದೆ (2025-11-25 ಆಗಿತ್ತು) | ಹಳೆಯ ಲೇಬಲ್; ಕೋಡ್ ಈಗಾಗಲೇ `serveStdio` ಇದನ್ನು ಬಳಸುತ್ತಿತ್ತು `legacy: "reject"` |
| `changelog.md` | ಹೊಸ "ಡಿಸೆಂಬರ್ 4, 2026" ನಮೂದು | ಗಮನಾರ್ಹ ಬದಲಾವಣೆಗಳಿಗಾಗಿ ರೆಪೊಸಿಟರಿ ಸಂಪ್ರದಾಯ |

### SDK ಆವೃತ್ತಿ ಏರಿಕೆಗಳು

ಯಾವುದೂ ಇಲ್ಲ. ಪ್ರತಿಯೊಂದು ಮ್ಯಾನಿಫೆಸ್ಟ್ ಈಗಾಗಲೇ AGENTS.md ಗುರಿ ಪಿನ್‌ಗಳಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ (Python `mcp`
2.3.0, Node ಅಡಾಪ್ಟರ್ 2.1.2 ಹೊಂದಿರುವ TypeScript 2.4.0, C# net10.0 ಮೇಲಿನ 2.4.0, Java SDK
Spring AI 2.1.0 ಜೊತೆಯ 2.2.0, `rmcp` 3.12.1, Inspector 2.17.0). SDK ಪಟ್ಟಿಯಲ್ಲಿನ ಬೆಂಬಲ ಕನಿಷ್ಠ ಆವೃತ್ತಿಗಳನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ವರದಿ ಮಾಡಲಾಗಿದೆ ಮತ್ತು ಯಾವುದನ್ನೂ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಸಲಾಗಿಲ್ಲ.
ಮೇಲಿನ SDK ಪಟ್ಟಿಯಲ್ಲಿ ಪ್ರತ್ಯೇಕವಾಗಿ ವರದಿ ಮಾಡಲಾಗಿದೆ ಮತ್ತು ಯಾವುದನ್ನೂ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಸಲಾಗಿಲ್ಲ.

### ಪರಿಶೀಲಿಸಿದ ಎಂಟ್ರಿ ಪಾಯಿಂಟ್‌ಗಳು (ಸ್ಥಿರ ಪರಿಶೀಲನೆ; ಬದಲಾವಣೆಯ ಅಗತ್ಯವಿಲ್ಲ)

| ವಿಭಾಗ | ಸಾಕ್ಷ್ಯ | ಫಲಿತಾಂಶ |
| --- | --- | --- |
| TypeScript/JavaScript ಕ್ಲೈಂಟ್‌ಗಳು | `versionNegotiation` 2026-07-28ಕ್ಕೆ ಪಿನ್ ಮಾಡಲಾಗಿದೆ | ಆಧುನಿಕ; ಬದಲಾವಣೆ ಇಲ್ಲ |
| TypeScript/JavaScript stdio ಸರ್ವರ್‌ಗಳು | `serveStdio(..., { legacy: "reject" })` | ಆಧುನಿಕ; ಬದಲಾವಣೆ ಇಲ್ಲ |
| TypeScript/JavaScript HTTP ಸರ್ವರ್‌ಗಳು | `createMcpHandler` ಪ್ರತಿ ವಿನಂತಿಗೆ ಸಾರಿಗೆ | ಆಧುನಿಕ; ಬದಲಾವಣೆ ಇಲ್ಲ |
| C# | ಪ್ರತಿಯೊಂದು ಕ್ಲೈಂಟ್‌ವೂ ಹೊಂದಿಸುತ್ತದೆ `McpClientOptions { ProtocolVersion = "2026-07-28" }`; HTTP ಸರ್ವರ್‌ಗಳು ಬಳಸುತ್ತವೆ `WithHttpTransport(o => o.Stateless = true)` | ಆಧುನಿಕ; ಬದಲಾವಣೆ ಇಲ್ಲ |
| Java | ಪ್ರತಿಯೊಂದು ಆಮದು ಹೀಗಿದೆ `io.modelcontextprotocol.modern.*`; Spring AI ಸರ್ವರ್‌ಗಳು ಆಯ್ಕೆಮಾಡುತ್ತವೆ `MODERN` | ಆಧುನಿಕ; ಬದಲಾವಣೆ ಇಲ್ಲ |
| Rust stdio ಸರ್ವರ್‌ಗಳು (`01-first-server/solution/rust`, `samples/rust`) | ಅವು ಕರೆಮಾಡುತ್ತವೆ `.serve(stdio())` ಆದರೆ ಇದನ್ನು ಅತಿಕ್ರಮಿಸಿ `supported_protocol_versions()` ಇದಕ್ಕೆ `[V_2026_07_28]` ಮಾತ್ರ. rmcp 3.12.1ರಲ್ಲಿ `serve_server_with_ct_inner` ಉತ್ತರಿಸುತ್ತದೆ `server/discover`, ಸಂಪೂರ್ಣ ಇನ್‌ಲೈನ್‌ನೊಂದಿಗೆ ಮೊದಲ ವಿನಂತಿಯನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ `_meta`, ಮತ್ತು ತಿರಸ್ಕರಿಸುತ್ತದೆ `initialize` ಏಕೆಂದರೆ `negotiate_protocol_version` ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಹೊಂದಿರುವ ಯಾವುದೇ ಆವೃತ್ತಿ ಕಂಡುಬರುವುದಿಲ್ಲ ಎಂದು ಗುರುತಿಸುತ್ತದೆ. ಪಟ್ಟಿಯಲ್ಲಿನ ಎಚ್ಚರಿಕೆ `serve()` ಕ್ಲೈಂಟ್ ಬದಿಗೆ ಅನ್ವಯಿಸುತ್ತದೆ. | ಮೂಲ ಓದಿನ ಪ್ರಕಾರ ಆಧುನಿಕ; **ಕಾರ್ಯಗತಗೊಳಿಸಿ ಪರಿಶೀಲಿಸಿಲ್ಲ** (Rust ಟೂಲ್‌ಚೈನ್ ಒದಗಿಸಲಾಗಿಲ್ಲ; Rust ಫೈಲ್ ಬದಲಾಯಿಸಿಲ್ಲ) |
| Python `docs_client.py` | ಡೀಫಾಲ್ಟ್ `PROTOCOL_VERSION` ನೈಜ `send_discover`; `--legacy-server` ಸ್ಪಷ್ಟ ಬಾಹ್ಯ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಾಗಿ ಮಾತ್ರ ಸಕ್ರಿಯಗೊಳಿಸಬಹುದು; stderr ಸೂಚನೆಯನ್ನು ತೋರಿಸುತ್ತದೆ ಮತ್ತು bundled demo ಗಾಗಿ ಇದನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ | ಉದ್ದೇಶಪೂರ್ವಕ ಹೊಂದಾಣಿಕೆ ಆಯ್ಕೆ; ಯಾವುದೇ ಬದಲಾವಣೆ ಇಲ್ಲ |
| Python `ClientSession(*streams)` ನಲ್ಲಿ `05-AdvancedTopics/samples/queue_transport.py` | ಇದರೊಂದಿಗೆ ನಡೆಸಲಾಗಿದೆ `python -W error`: ಕಂಡುಹಿಡಿಯುವಿಕೆ 2026-07-28 ಅನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ, `tools/list` ಮತ್ತು `tools/call` ಯಶಸ್ವಿಯಾಗುತ್ತವೆ, ನಿರ್ಗಮನ 0 | ಆಧುನಿಕ; ಯಾವುದೇ ಬದಲಾವಣೆ ಇಲ್ಲ |
| ಅನಾಥ `client_example_rust.rs`, lesson-14 Sampling folders | ಸ್ಪರ್ಶಿಸಿಲ್ಲ | ತೆಗೆದುಹಾಕುವ ಪದರಕ್ಕೆ ಸೇರಿವೆ |

### ಮೌಲ್ಯಮಾಪನದ ಸಾಕ್ಷ್ಯ

ಹೋಸ್ಟ್ ರನ್‌ಟೈಮ್‌ಗಳನ್ನು ಪ್ರತ್ಯೇಕ ಸೆಷನ್ ಫೋಲ್ಡರ್‌ನಲ್ಲಿ ಒದಗಿಸಲಾಗಿದೆ; ಯಾವುದೇ ಹಂಚಿಕೆಯ
ಪರಿಸರವನ್ನು ಬದಲಾಯಿಸಲಾಗಿಲ್ಲ. Python 3.13.17 (ಅಧಿಕೃತ NuGet ಪ್ಯಾಕೇಜ್), Node 26.14.0
(ಅಧಿಕೃತದ ವಿರುದ್ಧ SHA-256 ಪರಿಶೀಲಿಸಲಾಗಿದೆ `SHASUMS256.txt`) ಮತ್ತು npm 11.21.3.

| ಪರಿಶೀಲನೆ | ಆಜ್ಞೆ (ನಿರ್ದಿಷ್ಟಪಡಿಸಿದ ಡೈರೆಕ್ಟರಿಯಿಂದ) | ಫಲಿತಾಂಶ |
| --- | --- | --- |
| ಸರಿಪಡಿಸುವ ಮೊದಲು Labs ಮೂಲ ಸ್ಥಿತಿ | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` ನಲ್ಲಿ `11-MCPServerHandsOnLabs/solution` | 39 ಯಶಸ್ವಿ, 1 ಬಿಟ್ಟುಹೋಗಿದೆ, 4 `MCPDeprecationWarning` ಇಂದ `server.py:99` |
| ಫಿಲ್ಟರ್ ಹಳೆಯ ಕೋಡ್ ಅನ್ನು ಪತ್ತೆಹಚ್ಚುತ್ತದೆ | ಹಳೆಯದರೊಂದಿಗೆ ಅದೇ ಆಜ್ಞೆ `server.py` ಮರುಸ್ಥಾಪಿಸಲಾಗಿದೆ | 4 ವಿಫಲ |
| ಸರಿಪಡಿಸಿದ ನಂತರ Labs | ಅದೇ ಆಜ್ಞೆ | 39 ಯಶಸ್ವಿ, 1 ಬಿಟ್ಟುಹೋಗಿದೆ, ಎಚ್ಚರಿಕೆಗಳಿಲ್ಲ (ಅಂತಿಮ ಚಾಲನೆ 2026-12-04 16:42 UTC) |
| Labs ಸ್ಥಾಪನೆ ಮತ್ತು ಕಂಪೈಲ್ (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | ಮುರಿದ ಅವಲಂಬನೆಗಳಿಲ್ಲ; ನಿರ್ಗಮನ 0 |
| TypeScript stdio ನಿರ್ಮಾಣ | `npm ci` ನಂತರ `npm run build` ನಲ್ಲಿ `03-GettingStarted/05-stdio-server/solution/typescript` | ನಿರ್ಗಮನ 0 |
| TypeScript stdio wire | stdio ಮೂಲಕ ಕಚ್ಚಾ JSON-RPC | `server/discover` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `resultType: "complete"` ಇದರೊಂದಿಗೆ `supportedVersions: ["2026-07-28"]`; `tools/list` ಮತ್ತು `tools/call` ಯಶಸ್ವಿಯಾಗುತ್ತವೆ; `ping` ಮತ್ತು `initialize` -32601 ಹಿಂತಿರುಗಿಸುತ್ತವೆ; stdout ನಲ್ಲಿ ಶುದ್ಧ JSON-RPC ಇದೆ |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI, `--protocol-era modern`, `tools/list` ಮತ್ತು `tools/call` | ಯಶಸ್ವಿಯಾಗುತ್ತದೆ |
| Queue transport ಮಾದರಿ | `python -W error queue_transport.py` ನಲ್ಲಿ `05-AdvancedTopics/samples` | ನಿರ್ಗಮನ 0 |
| Markdown lint | `markdownlint-cli2` ಬದಲಾಯಿಸಿದ 7 Markdown ಫೈಲ್‌ಗಳಲ್ಲಿ, ಮೂಲ ಸ್ಥಿತಿಯೊಂದಿಗೆ ಹೋಲಿಸಿದಾಗ | ಮೊದಲು ಮತ್ತು ನಂತರ 351 ಕಂಡುಬಂದವು; ಹೊಸ ಕಂಡುಬರುವಿಕೆಗಳಿಲ್ಲ (ಎಲ್ಲವೂ ಮೊದಲೇ ಇದ್ದವು, ಮುಖ್ಯವಾಗಿ MD013/MD022/ಹಳೆಯ `changelog.md` ನಮೂದುಗಳಲ್ಲಿ MD032) |
| ಸ್ಥಳೀಯ ಲಿಂಕ್‌ಗಳು ಮತ್ತು ತುಣುಕುಗಳು | ಬದಲಾಯಿಸಿದ 7 Markdown ಫೈಲ್‌ಗಳ ಮೇಲಿನ ಸ್ಕ್ರಿಪ್ಟ್ | 80 ಸ್ಥಳೀಯ ಲಿಂಕ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಲಾಗಿದೆ, ಕಾಣೆಯಾದವು 0, ತಪ್ಪು ತುಣುಕುಗಳು 0 |

### ಪರಿಶೀಲಿಸದ ಅಂಶಗಳು ಮತ್ತು ಅಡೆತಡೆಗಳು

- **Labs ಡೇಟಾಬೇಸ್ ಪರೀಕ್ಷೆಗಳು.** ಒಂದು ಪರೀಕ್ಷೆಯನ್ನು ಬಿಟ್ಟುಬಿಡಲಾಗಿದೆ, ಏಕೆಂದರೆ `TEST_DATABASE_URL` ಸೆಟ್ ಆಗಿಲ್ಲ. ಲೈವ್ PostgreSQL/pgvector ಲಭ್ಯವಿರಲಿಲ್ಲ.
- **ಸ್ಥಳೀಯ `httpx2` ಆವೃತ್ತಿ ಪಿನ್.** `requirements-test.txt` 2.17.0 ಅನ್ನು ಪಿನ್ ಮಾಡುತ್ತದೆ; ತಲುಪಬಹುದಾದ ಏಕೈಕ ಸೂಚ್ಯಂಕ (ಹಳೆಯ Microsoft ಪ್ಯಾಕೇಜ್ ಪ್ರಾಕ್ಸಿ ಆಗಿದ್ದು) ಗರಿಷ್ಠ 2.16.2 ವರೆಗೆ ಮಾತ್ರ ಇದೆ ಮತ್ತು `files.pythonhosted.org` ಈ ಹೋಸ್ಟ್‌ನಿಂದ TLS ಹ್ಯಾಂಡ್‌ಶೇಕ್ ವಿಫಲಗೊಳ್ಳುತ್ತದೆ. ಸ್ಥಳೀಯ Labs ಸೂಟ್ ಅನ್ನು 2.16.2 ಬಳಸಿ ನಡೆಸಲಾಗಿದೆ. TLS-ಬೈಪಾಸ್ ಫ್ಲ್ಯಾಗ್‌ಗಳು ಅಥವಾ ಜಾಗತಿಕ ಸ್ಥಾಪನೆಗಳನ್ನು ಬಳಸಿಲ್ಲ. **ಸಂಯೋಜಕರು ವರದಿ ಮಾಡಿದ ಅಪ್‌ಸ್ಟ್ರೀಮ್ CI ನವೀಕರಣ:** [ಪದರ 1 Linux Labs ಕೆಲಸ](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) ನಿಖರ ಆವೃತ್ತಿಯನ್ನು ಸ್ಥಾಪಿಸಿದೆ `mcp==2.3.0` ಮತ್ತು `httpx2==2.17.0`; `python -m pytest -q` ಹಿಂತಿರುಗಿಸಿದೆ `39 passed, 1 skipped in 3.00s` ನಲ್ಲಿ `2026-12-04T16:51:34.6614726Z`. ಇದರಿಂದ CI ಯಲ್ಲಿ ನಿಖರ-ಆವೃತ್ತಿ ಪಿನ್‌ನ ಆಫ್‌ಲೈನ್ Labs ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ ಪರಿಹಾರವಾಗುತ್ತದೆ; ಸ್ಥಳೀಯ ಮಿರರ್ ಮಿತಿ ಮಾತ್ರ ಉಳಿಯುತ್ತದೆ.
- **Labs ಸರ್ವರ್‌ಗಾಗಿ Inspector.** ಈ ಬದಲಾವಣೆಗೆ ಮರುಚಾಲನೆ ಮಾಡಿಲ್ಲ; ಹಿಂದಿನ ದಾಖಲಿತ ಚಾಲನೆ `VALIDATION.md`ನಲ್ಲಿದೆ. stdio wire ಪರೀಕ್ಷೆಯು ಅದೇ ವರ್ತನೆಯನ್ನು ಪರೀಕ್ಷಿಸುತ್ತದೆ.
- **Inspector ವೆಬ್ ಮೋಡ್.** Inspector 2.17.0 ಹಳೆಯ ಪ್ರೋಟೋಕಾಲ್ ಯುಗವನ್ನು ಡೀಫಾಲ್ಟ್ ಆಗಿ ಬಳಸುತ್ತದೆ; ಆದ್ದರಿಂದ `--protocol-era modern` ಅನ್ನು ನೀಡದಿದ್ದರೆ ಆಧುನಿಕ ಪ್ರೋಟೋಕಾಲ್ ಮಾತ್ರ ಬೆಂಬಲಿಸುವ ಸರ್ವರ್‌ಗಳ ವಿರುದ್ಧ ತಾತ್ಕಾಲಿಕ CLI ಚಾಲನೆಗಳನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ. ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ `npm run inspector` ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು ಮತ್ತು README ಗಳನ್ನು ಬದಲಾಯಿಸಿಲ್ಲ; ಬಳಕೆದಾರರು UI ಯಲ್ಲಿ ಆಧುನಿಕ ಯುಗವನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತಾರೆ. ಇದನ್ನು ಕೇವಲ ಗಮನಿಕೆಯಾಗಿ ದಾಖಲಿಸಲಾಗಿದೆ.
- **TypeScript stdio ಆವೃತ್ತಿ ಪಿನ್ ಮಾಡುವುದು.** `serveStdio` ಸಂಪರ್ಕವನ್ನು ಮೊದಲ ವಿನಂತಿಯ ಆವೃತ್ತಿಗೆ ಪಿನ್ ಮಾಡುತ್ತದೆ. ಅಮಾನ್ಯ `protocolVersion` ಮೊದಲ ವಿನಂತಿಯಾಗಿ ಬಂದರೆ -32022 ಹಿಂತಿರುಗಿಸುತ್ತದೆ; ಆದರೆ ಮಾನ್ಯವಾದ ಮೊದಲ ವಿನಂತಿಯ ನಂತರ ಬೇರೆ ಆವೃತ್ತಿಯನ್ನು ತಿರಸ್ಕರಿಸುವುದಿಲ್ಲ. ಇದು TypeScript SDK 2.4.0 ವಲಸೆ ಟಿಪ್ಪಣಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ ಮತ್ತು ಮಾದರಿಯಲ್ಲಿನ ದೋಷವಲ್ಲ.
- **ಪದರ 1 ರಲ್ಲಿ ಕಾರ್ಯಗತಗೊಳಿಸಿಲ್ಲ:** Java, C# ಮತ್ತು Rust ಮಾದರಿಗಳು (ಯಾವುದೇ JDK/Maven, .NET SDK ಅಥವಾ Rust toolchain ಒದಗಿಸಲಾಗಿಲ್ಲ; ಆ ಕೋಡ್‌ನಲ್ಲಿ ಯಾವುದನ್ನೂ ಬದಲಾಯಿಸಿಲ್ಲ), ಜೊತೆಗೆ ಪದರ 1 ಸ್ಪರ್ಶಿಸದ ಮಾದರಿ ಸೂಟ್‌ಗಳು. ಇವುಗಳನ್ನು ಬೆಂಬಲದ ಕೊರತೆ ಅಥವಾ LEGACY ಸ್ಥಿತಿ ಎಂದು ಪರಿಗಣಿಸಬೇಡಿ.
- **ರೆಪೊಸಿಟರಿ ಲಿಂಕ್ ಮೂಲ ಸ್ಥಿತಿ (ಸಂಯೋಜಕರು ವರದಿ ಮಾಡಿದಂತೆ).** 8,375 ಟ್ರ್ಯಾಕ್ ಮಾಡಿದ Markdown ಫೈಲ್‌ಗಳು ಮತ್ತು 36,470 ಸ್ಥಳೀಯ-ಗುರಿ ಅಭ್ಯರ್ಥಿಗಳನ್ನು ಪರಿಶೀಲಿಸಲಾಗಿದೆ; ಇನ್‌ಲೈನ್ ಕೋಡ್‌ನ 56 ತಪ್ಪು ಧನಾತ್ಮಕಗಳನ್ನು ಫಿಲ್ಟರ್ ಮಾಡಲಾಗಿದೆ. ಕಾಣೆಯಾದ ಸ್ಥಳೀಯ ಗುರಿಗಳು: ಇಂಗ್ಲಿಷ್ 0, ರಚಿಸಲಾದ ಅನುವಾದಗಳು 2,413 (ಉದಾಹರಣೆಗೆ `translations/ar/01-CoreConcepts/README.md:71` ಗೆ `./mcp-2026-07-28-release-candidate.md`, ಮತ್ತು `translations/ar/02-Security/README.md:492` ಗೆ `./mcp-security-best-practices-2025.md`). ಇವು ಈ ಕೆಲಸಕ್ಕೂ ಮೊದಲೇ ಇದ್ದವು ಮತ್ತು ಕೈಯಾರೆ ಸಂಪಾದಿಸಲಾಗುವುದಿಲ್ಲ. ಬಾಹ್ಯ HTTP ಲಿಂಕ್‌ಗಳು (54,630 ಸಂಭವನೆಗಳು) ಮತ್ತು ತುಣುಕುಗಳನ್ನು ಹೊಂದಿರುವ 973 ಲಿಂಕ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿಲ್ಲ; ಆದ್ದರಿಂದ ರೆಪೊಸಿಟರಿಯಾದ್ಯಂತ “ಮುರಿದ ಲಿಂಕ್‌ಗಳಿಲ್ಲ” ಎಂಬ ಹೇಳಿಕೆಯನ್ನು ಮಾಡಲಾಗುವುದಿಲ್ಲ.

### ವರ್ಗೀಕರಿಸಿದ grep ವಿನಾಯಿತಿಗಳು

ಅಕ್ಷರಶಃ ಶೂನ್ಯ-ಹೊಂದಾಣಿಕೆಯ grep ಅನ್ನು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಸೃಷ್ಟಿಸಿಲ್ಲ. ಸಂರಕ್ಷಿತ ವಲಸೆ ಪಾಠದ ಹೊರಗೆ ಉಳಿದಿರುವ ಹೊಂದಾಣಿಕೆಗಳು:
ಕೆಳಗಿನಂತಿವೆ:

- ಇಲ್ಲ ಎಂದು ದೃಢೀಕರಿಸುವ ನಕಾರಾತ್ಮಕ ಹೇಳಿಕೆಗಳು `Mcp-Session-Id` ಇಲ್ಲ: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, ಮತ್ತು Java ಹಾಗೂ Rust ಪರೀಕ್ಷೆಗಳು.
- `05-AdvancedTopics/tests/test_advanced.py:195`, ಇದು `ping` ಮತ್ತು `logging/setLevel` ತಿರಸ್ಕರಿಸಲ್ಪಡುತ್ತವೆ ಎಂದು ದೃಢೀಕರಿಸುತ್ತದೆ.
- ಐತಿಹಾಸಿಕ ಅಥವಾ ವಿವರಣಾತ್ಮಕ `2025-11-25` ನಲ್ಲಿನ ಪಠ್ಯ `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` ಮತ್ತು `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` ಮತ್ತು `03-GettingStarted/tests/python/test_sampling.py` ಪದರ 1 ರಲ್ಲಿ ಇದ್ದವು; ಎರಡನ್ನೂ ಪದರ 2 ರಲ್ಲಿ ತೆಗೆದುಹಾಕಲಾಗಿದೆ.
- ಎಲ್ಲಾ `translations/` ವಿಷಯವನ್ನು ಸಂಪಾದಿಸುವ ಬದಲು ಮರುಸೃಷ್ಟಿಸಲಾಗುತ್ತದೆ.

### ಅನುವಾದ ಮರುಸೃಷ್ಟಿ ಅಗತ್ಯವಿರುವ ಇಂಗ್ಲಿಷ್ ಫೈಲ್‌ಗಳು

Markdown ಮಾತ್ರ ಅನುವಾದಿಸಲಾಗಿದೆ. `translations/` ಬದಲಾಯಿಸಿಲ್ಲ.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Markdown ಅಲ್ಲದ ಬದಲಾವಣೆಗಳು (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) ಮತ್ತು ಈ ಕಾರ್ಯ ವರದಿಗೆ ಮರುಸೃಷ್ಟಿ ಅಗತ್ಯವಿಲ್ಲ.

## ಪದರ 2 ಫಲಿತಾಂಶಗಳು (ತೆಗೆದುಹಾಕುವ PR)

ದಿನಾಂಕ: 2026-12-04. ಶಾಖೆ `leestott-mcp-invalid-sample-removals`.
ಮೂಲ: `leestott-migrate-samples-mcp-2026-07-28` ನಲ್ಲಿ
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

ಈ [ತೆಗೆದುಹಾಕುವ ದಾಖಲೆ](#removal-ledger) ಪ್ರತಿ ನಿಜವಾದ ಅಳಿಸುವಿಕೆ ಮತ್ತು ಅದರ
ಬದಲಿಯನ್ನು ದಾಖಲಿಸುತ್ತದೆ. SDK ಅಪ್‌ಗ್ರೇಡ್ ಇಲ್ಲ, ಹೊಸ ಪಠ್ಯಕ್ರಮ ಮಾದರಿ ಇಲ್ಲ, ಕೈಯಾರೆ ಅನುವಾದ ಸಂಪಾದನೆ ಇಲ್ಲ.

### ತೆಗೆದುಹಾಕುವಿಕೆಗಳ ಮೌಲ್ಯಮಾಪನದ ಸಾಕ್ಷ್ಯ

ಸ್ಥಳೀಯ ರನ್‌ಟೈಮ್: ಪ್ರತ್ಯೇಕ CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, ಮತ್ತು httpx2 **2.16.2**.
ಒದಗಿಸುವವರ ಆವೃತ್ತಿಯು ರೋಗನಿರ್ಣಯಕ್ಕಾಗಿ ಬಳಸಿದ ಪರ್ಯಾಯವಾಗಿದೆ; ಇದು ರೆಪೊಸಿಟರಿಯ
OpenAI 3.61.0 ಪಿನ್ ಅಲ್ಲ; ಕೆಳಗಿನ ಮಿತಿಯನ್ನು ನೋಡಿ. ಯಾವುದೇ ಮ್ಯಾನಿಫೆಸ್ಟ್‌ನ ಆವೃತ್ತಿಯನ್ನು ಕಡಿಮೆ ಮಾಡಿಲ್ಲ.
Node 26.14.0 ಕ್ಯಾಶ್‌ನಲ್ಲಿರುವ Inspector 2.17.0 ಲಾಂಚರ್ ಅನ್ನು ನೇರವಾಗಿ ನಡೆಸುತ್ತದೆ;
`MCP_CATALOG_PATH` ಬಳಕೆದಾರರ ಹೋಮ್ ಬದಲಿಗೆ ಸೆಷನ್‌ನ ಕಲಾಕೃತಿಗಳಿಗೆ ಸೀಮಿತಗೊಳಿಸಲಾಗಿದೆ.
ಬೇರೆ ರೀತಿಯಲ್ಲಿ ಹೇಳದಿದ್ದರೆ, ಕೆಳಗಿನ ಎಲ್ಲಾ ಆಜ್ಞೆಗಳನ್ನು ರೆಪೊಸಿಟರಿಯ ಮೂಲ ಡೈರೆಕ್ಟರಿಯಿಂದ ನಡೆಸಲಾಗಿದೆ.

| ಪರಿಶೀಲನೆ | ಆಜ್ಞೆ ಅಥವಾ ಸಾಕ್ಷ್ಯ | ಫಲಿತಾಂಶ |
| --- | --- | --- |
| ನಿರ್ದಿಷ್ಟ ಮುಂದುವರಿಕೆ/auth ಹಿಂಜರಿತ ಪರೀಕ್ಷೆಗಳು | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 4.20 ಸೆಕೆಂಡುಗಳಲ್ಲಿ 11 ಯಶಸ್ವಿ; ಎಚ್ಚರಿಕೆಗಳಿಲ್ಲ |
| ಉಳಿದ Module 03 Python ಸೂಟ್ | ಅದೇ ಎಚ್ಚರಿಕೆ ಫ್ಲ್ಯಾಗ್‌ಗಳೊಂದಿಗೆ `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 39.72 ಸೆಕೆಂಡುಗಳಲ್ಲಿ 47 ಯಶಸ್ವಿ; ನೈಜ SDK stdio/HTTP, ನೇರ provider ಗಡಿ mock ಮಾಡಲಾಗಿದೆ, ಎಚ್ಚರಿಕೆಗಳಿಲ್ಲ |
| ಸಂಗ್ರಹಣೆ, ಅವಲಂಬನೆಗಳು, ಸಿಂಟ್ಯಾಕ್ಸ್ | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 ಸಂಗ್ರಹಿಸಲಾಗಿದೆ; ಮುರಿದ ಅವಲಂಬನೆಗಳಿಲ್ಲ; ನಿರ್ಗಮನ 0 |
| ಸೂಟ್ ಆಯ್ಕೆ ಮತ್ತು ರಿಜಿಸ್ಟ್ರಿ | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 ಯಶಸ್ವಿ; ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ 30 ಸೂಟ್ ಮೂಲಗಳು ಆಯ್ಕೆಯಾಗಿವೆ; ನಿವೃತ್ತ ಮಾದರಿ ಮೂಲವಿಲ್ಲ |
| ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಪ್ರಸ್ತುತ MRTR ಬದಲಿ | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | ನಿರ್ಗಮನ 0; `Protocol: 2026-07-28 complete`, ಏಳು ಟೂಲ್‌ಗಳು, ಸಂಪನ್ಮೂಲ/ಪ್ರಾಂಪ್ಟ್ ಫಲಿತಾಂಶಗಳು, `beginner brief about weather`, ಮೂರು ಗಮನಿಕೆಗಳು |
| Inspector, ಪರೀಕ್ಷೆ-ಮಾತ್ರ ಫಿಕ್ಸ್ಚರ್ | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; ಇದರೊಂದಿಗೆ ಪುನರಾವರ್ತಿಸಿ `--method tools/call --tool-name list_records` | ಪಟ್ಟಿಮಾಡುತ್ತದೆ `record` ಮತ್ತು `list_records`; ಖಾಲಿ ಪಟ್ಟಿಯನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ, `isError: false`; ನಿರ್ಗಮನ 0 |
| Inspector, ಉಳಿದ MRTR ಸರ್ವರ್ | ಅದೇ `tools/list` ಆಜ್ಞೆಯೊಂದಿಗೆ `05-AdvancedTopics/samples/advanced_server.py` | ಏಳು ಪ್ರಸ್ತುತ ಟೂಲ್‌ಗಳು; ನಿರ್ಗಮನ 0. SDK ಕ್ಲೈಂಟ್ ಪರೀಕ್ಷೆಗಳು ಸಂವಾದಾತ್ಮಕ elicitation ಅನ್ನು ಪರೀಕ್ಷಿಸಿದವು/ಈ CLI ಕರೆಯು ಅಲ್ಲ |
| ಎಲ್ಲಾ ಇಂಗ್ಲಿಷ್ ಸ್ಥಳೀಯ ಲಿಂಕ್‌ಗಳು ಮತ್ತು ಆಂಕರ್‌ಗಳು | ಪದರ 1 ಸೆಷನ್‌ನಿಂದ ಓದಲು-ಮಾತ್ರ `md_link_audit.py --english` ; JSON ವರದಿ ಈ ಸೆಷನ್‌ನಲ್ಲಿ | 177 ಇಂಗ್ಲಿಷ್ Markdown ಫೈಲ್‌ಗಳು, 1,696 ಸ್ಥಳೀಯ ಲಿಂಕ್‌ಗಳು, ಕಾಣೆಯಾದ ಗುರಿಗಳು 0, ತಪ್ಪು ತುಣುಕುಗಳು 0; 1,061 ಬಾಹ್ಯ ಲಿಂಕ್‌ಗಳನ್ನು ಪಡೆಯಲಾಗಿಲ್ಲ |
| ಸಂಪೂರ್ಣ ರೆಪೊಸಿಟರಿಯ ಸ್ಥಳೀಯ ಗುರಿಗಳು | ಸಂಯೋಜಕರ ಇನ್‌ಲೈನ್/ಉಲ್ಲೇಖ PowerShell ಪರಿಶೀಲನೆ, ಅಳಿಸುವಿಕೆಗಳನ್ನು staging ಮಾಡಿದ ನಂತರ | 8,372 Markdown ಫೈಲ್‌ಗಳು, 36,370 ಸ್ಥಳೀಯ ಗುರಿ ಅಭ್ಯರ್ಥಿಗಳು, ಇಂಗ್ಲಿಷ್‌ನಲ್ಲಿ ಕಾಣೆಯಾದವು 0; ರಚಿಸಲಾದ ಅನುವಾದಗಳಲ್ಲಿ ಕಾಣೆಯಾದವು 2,468 |
| ಸಂರಕ್ಷಿತ ಫೈಲ್‌ಗಳು ಮತ್ತು ಅಳಿಸುವಿಕೆಗಳು | `git diff --cached --exit-code` ಅನುವಾದಗಳು, ಅನುವಾದಿತ ಚಿತ್ರಗಳು, what's-changed ಪಾಠ ಮತ್ತು ಎರಡೂ Module 05 ಬದಲಿ ಪಾಠಗಳಿಗಾಗಿ; ಅಳಿಸಿದ ಎಲ್ಲಾ ಪಥಗಳ ಫೈಲ್‌ಸಿಸ್ಟಮ್ ಅಸ್ತಿತ್ವ ಪರಿಶೀಲನೆಗಳು | ಸಂರಕ್ಷಿತ ವಿಷಯ ಬದಲಾಗಿಲ್ಲ; ಅಳಿಸಿದ ಗುರಿಗಳು ಇಲ್ಲ |

ಉಳಿದಿರುವ ವ್ಯಾಪ್ತಿ: ಮಧ್ಯಂತರ `input_required` ಮತ್ತು ಪೂರ್ಣಗೊಂಡ ಫಲಿತಾಂಶಗಳು, ಪತ್ತೆಹಚ್ಚುವಿಕೆ,
ಕ್ಯಾಶ್ ಸುಳಿವುಗಳು, ಬೆಂಬಲಿಸದ ಆವೃತ್ತಿಯ ದೋಷಗಳು, elicitation ಸಾಮರ್ಥ್ಯ ಇಲ್ಲದಿರುವುದು,
ತಿದ್ದಿದ/ಅವಧಿ ಮೀರಿದ ಸ್ಥಿತಿ, ಬದಲಾದ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳು, ತಪ್ಪು ಟೂಲ್‌ನ ಮರುಬಳಕೆ, ದೃಢೀಕೃತ
subject binding, ಸ್ವೀಕರಿಸಿದ/ನಿರಾಕರಿಸಿದ/ರದ್ದುಗೊಳಿಸಿದ ಇನ್‌ಪುಟ್ ಮತ್ತು ಒಂದೇ ರೀತಿಯ ಮರುಪಂದ್ಯ.
ಕಚ್ಚಾ authorization ಮರುಪ್ರಯತ್ನಗಳು ಈಗ ಹೊಸ JSON-RPC ID ಗಳನ್ನು ಬಳಸುತ್ತವೆ. ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ನಕಾರಾತ್ಮಕ
ತೆಗೆದುಹಾಕಿದ ಹೆಡರ್‌ಗಳ ಮೇಲಿನ wire ದೃಢೀಕರಣಗಳು/ವಿಧಾನಗಳು ಹಾಗೆಯೇ ಉಳಿದಿವೆ.

### ತೆಗೆದುಹಾಕುವಿಕೆಗಳಿಗೆ ಉಳಿದಿರುವ ಮಿತಿಗಳು

- **Markdown lint ಶುದ್ಧವಾಗಿಲ್ಲ.** ಡೀಫಾಲ್ಟ್ `markdownlint-cli2` ಹತ್ತು
  ಬದಲಾಯಿಸಿದ Markdown ಫೈಲ್‌ಗಳ ಮೇಲೆ 747 ಪದರ 1 ಮೂಲ ಸ್ಥಿತಿಯ ಕಂಡುಬರುವಿಕೆಗಳಿಗೆ ಹೋಲಿಸಿದರೆ 757 ಕಂಡುಬರುವಿಕೆಗಳನ್ನು ವರದಿ ಮಾಡುತ್ತದೆ.
  MD013 ಮಾತ್ರ (80-ಕಾಲಮ್ ಸಾಲಿನ ಉದ್ದ) ಸೇರಿಸಿದ ಸಾಲುಗಳಲ್ಲಿ ಕಾಣುತ್ತದೆ; ಮುಖ್ಯವಾಗಿ
  ಅಗತ್ಯವಿರುವ ಪಟ್ಟಿ/ಸಾಕ್ಷ್ಯದ ಕೋಷ್ಟಕಗಳಲ್ಲಿ; ಉದ್ದಕ್ಕೆ ಸಂಬಂಧಿಸದ ಹೊಸ ನಿಯಮ ಉಲ್ಲಂಘನೆಗಳಿಲ್ಲ.
  ರೆಪೊಸಿಟರಿ ಸಮಂಜಸವಾದ ಉದ್ದಗಳನ್ನು ಕೇಳುತ್ತದೆ, ಕಟ್ಟುನಿಟ್ಟಿನ ಮಿತಿಯನ್ನು ಅಲ್ಲ. ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ
  ಫಾರ್ಮ್ಯಾಟಿಂಗ್ ಅನ್ನು ಈ ತೆಗೆದುಹಾಕುವಿಕೆ ಪದರದ ಭಾಗವಾಗಿ ಮರುಬರೆಯಲಾಗಿಲ್ಲ.
- **ನಿಖರ ಸ್ಥಳೀಯ ಅವಲಂಬನೆಗಳ ಸಮೂಹ: ಪರಿಶೀಲಿಸದ.** ಕಾನ್ಫಿಗರ್ ಮಾಡಿದ ಪ್ಯಾಕೇಜ್ ಪ್ರಾಕ್ಸಿ
  OpenAI ಅನ್ನು 3.60.0 ವರೆಗೆ ಮಾತ್ರ ಹೊಂದಿದೆ; ಆದ್ದರಿಂದ ಬದಲಾಗದ
  `openai==3.61.0` ಅವಶ್ಯಕತೆಯನ್ನು ಸ್ಥಾಪಿಸುವುದು ವಿಫಲಗೊಳ್ಳುತ್ತದೆ. ನೇರ PyPI ಸಂಪರ್ಕವು TLS ಹ್ಯಾಂಡ್‌ಶೇಕ್‌ನಲ್ಲಿ ವಿಫಲಗೊಳ್ಳುತ್ತದೆ:
  `files.pythonhosted.org`. 47 ಪರೀಕ್ಷೆಗಳ ಚಾಲನೆಯು ರೋಗನಿರ್ಣಯಕ್ಕಾಗಿ OpenAI 3.60.0 ಅನ್ನು ಬಳಸುತ್ತದೆ;
  ಇದು ನಿಖರ provider ಪಿನ್ ಅನ್ನು ಸ್ಥಾಪಿಸುವುದಿಲ್ಲ. ಅಸುರಕ್ಷಿತ TLS ಅತಿಕ್ರಮಣ,
  ಹಂಚಿಕೆಯ ಯಂತ್ರದ ಸೆಟ್ಟಿಂಗ್ ಬದಲಾವಣೆ ಅಥವಾ ರೆಪೊಸಿಟರಿ ಪಿನ್ ಬದಲಾವಣೆಯನ್ನು ಬಳಸಿಲ್ಲ.
- **ರಚಿಸಲಾದ ಅನುವಾದಗಳನ್ನು ಮರುಸೃಷ್ಟಿಸಬೇಕು.** ಕಾಣೆಯಾದ 2,468 ಸ್ಥಳೀಯ
  ಗುರಿಗಳಲ್ಲಿ ಮೂಲ ಸ್ಥಿತಿಯ 2,413 ಗುರಿಗಳ ಜೊತೆಗೆ **55 ಹೊಸ ಹಳೆಯ ಲಿಂಕ್‌ಗಳಿವೆ**:
  `translations/<language>/03-GettingStarted/02-client/README.md` ಇನ್ನೂ ಲಿಂಕ್ ಮಾಡುತ್ತದೆ
  ಗೆ `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  ಇಂಗ್ಲಿಷ್ ಕ್ಲೈಂಟ್ ಮೂಲವು ಈಗ ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಪರಿಹಾರಕ್ಕೆ ಸೂಚಿಸುತ್ತದೆ. ಮರುಸೃಷ್ಟಿಸಿ
  ಎಲ್ಲಾ 55 ಹೊಂದಾಣಿಕೆಯ ಆವೃತ್ತಿಗಳನ್ನು; ಕೈಯಾರೆ ಸಂಪಾದಿಸುವ ಅಥವಾ ತಪ್ಪು ಕೋಡ್ shim ಅನ್ನು ಉಳಿಸಿಕೊಳ್ಳುವ ಬದಲು.
- **ಲಿಂಕ್‌ಗಳ ವ್ಯಾಪ್ತಿ.** ಸಂಪೂರ್ಣ ರೆಪೊಸಿಟರಿಯ regex ಪರಿಶೀಲನೆಯು ತನ್ನ 54,491
  ಬಾಹ್ಯ-ಲಿಂಕ್ ಅಭ್ಯರ್ಥಿಗಳನ್ನು ಪಡೆಯುವುದಿಲ್ಲ ಅಥವಾ 981 ತುಣುಕು-ಹೊಂದಿರುವ ಅಭ್ಯರ್ಥಿಗಳನ್ನು ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ.
  ಪ್ರತ್ಯೇಕ ಇಂಗ್ಲಿಷ್ ಪರಿಶೀಲನೆಯು ಸ್ಥಳೀಯ Markdown ತುಣುಕುಗಳನ್ನು ದೃಢೀಕರಿಸುತ್ತದೆ; ಎಲ್ಲಾ
  ಅನುವಾದಿತ ಆಂಕರ್‌ಗಳನ್ನು ಅಥವಾ ಸಂಪೂರ್ಣವಾಗಿ ರೆಂಡರ್ ಮಾಡಿದ ಸೈಟ್ ಅನ್ನು ಅಲ್ಲ. ಅಭ್ಯರ್ಥಿ ಎಣಿಕೆಗಳು
  ಆರಂಭಿಕ ಪರಿಶೀಲನೆಯಿಂದ ಬದಲಾಗಿವೆ, ಏಕೆಂದರೆ ಇನ್‌ಲೈನ್ ಕೋಡ್‌ನ ತಪ್ಪು ಧನಾತ್ಮಕಗಳನ್ನು ಮೊದಲೇ ಫಿಲ್ಟರ್ ಮಾಡಲಾಗಿದೆ.
  ಇದು ಇಂಗ್ಲಿಷ್‌ನ ಸ್ಥಳೀಯ ಉಲ್ಲೇಖಗಳಲ್ಲಿ ಮುರಿದವು ಶೂನ್ಯ ಎಂದರ್ಥ; ರೆಪೊಸಿಟರಿಯೆಲ್ಲೆಡೆ ಶೂನ್ಯ ಎಂದಲ್ಲ.
- **ಬದಲಾಗದ ಮಾದರಿ ರನ್‌ಟೈಮ್‌ಗಳು.** Rust, Java ಮತ್ತು C# ಸ್ಥಳೀಯವಾಗಿ ಕಾರ್ಯಗತಗೊಳಿಸಲಿಲ್ಲ;
  ಅನುಗುಣವಾದ SDK ಸ್ಥಾಪನೆಯಾಗಿಲ್ಲ ಮತ್ತು ಅವುಗಳ ಮೂಲ ಕೋಡ್ ಬದಲಾಗಿಲ್ಲ.
  ಲೈವ್ provider ಕರೆಗಳು ಮತ್ತು ಕ್ಲೌಡ್ authorization ಇನ್ನೂ **ಪರಿಶೀಲಿಸದ ಸ್ಥಿತಿಯಲ್ಲಿವೆ** ಇಲ್ಲದೆ
  ಪ್ರಮಾಣಪತ್ರಗಳು. ಹೊಸ ಫಿಕ್ಸ್ಚರ್ ಪರೀಕ್ಷೆಗಾಗಿ ಮಾತ್ರ; ನಿಯೋಜಿಸಬಹುದಾದ ಹೊಸ ಪಾಠವಲ್ಲ.
- **ಅಕ್ಷರಶಃ ಶೂನ್ಯ-ಗ್ರೀಪ್ ಎಂದು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಹೇಳಿಕೊಂಡಿಲ್ಲ.** ತೆಗೆದುಹಾಕಲಾದ ವೈಶಿಷ್ಟ್ಯದ ಪದಗಳು
  ಋಣಾತ್ಮಕ ಪರೀಕ್ಷೆಗಳು, ಐತಿಹಾಸಿಕ ದಾಖಲೆಗಳು, ಹಿಂತೆಗೆತದ ವಿವರಣೆಗಳು,
  ಸಂರಕ್ಷಿತ what's-changed ಪಾಠ, ಬದಲಾಯಿಸಲಾಗದ ಅನುವಾದಗಳು ಮತ್ತು Apps
  ಉಪಕರಣದ ಹೆಸರಿನಲ್ಲಿ ಉಳಿದಿವೆ. ಸಕ್ರಿಯ lesson-14 Sampling ಅನುಷ್ಠಾನಗಳನ್ನು ಅಳಿಸಲಾಗಿದೆ; ಹೆಸರುಗಳನ್ನು
  ಶೂನ್ಯ ಎಣಿಕೆ ತೋರಿಸಲು ಮರೆಮಾಡಲಾಗಿಲ್ಲ.

### ಪದರ 2 ಮರುಸೃಷ್ಟಿಗಾಗಿ ಇಂಗ್ಲಿಷ್ ಮೂಲಗಳು

ಕೆಳಗೆ ಪಟ್ಟಿ ಮಾಡಿರುವ ರಚಿತ ಭಾಷೆಗಳಲ್ಲಿ ಈ ಬದಲಾದ ಇಂಗ್ಲಿಷ್ ಮೂಲಗಳನ್ನು ಮರುಸೃಷ್ಟಿಸಿ;
ಅನುವಾದಿತ ಫೈಲ್‌ಗಳನ್ನು ಕೈಯಾರೆ ಸಂಪಾದಿಸಬೇಡಿ:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

ಅಳಿಸಲಾದ ಈ ಮೂಲಗಳ ಹಳೆಯ ರಚಿತ ಪ್ರತಿರೂಪಗಳನ್ನು ಅನುವಾದ ಕಾರ್ಯಪ್ರವಾಹದ ಮೂಲಕ ಹೊಂದಿಸಿ ಅಥವಾ ತೆಗೆದುಹಾಕಿ:
ಅನುವಾದ ಕಾರ್ಯಪ್ರವಾಹದ ಮೂಲಕ:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

ಈ ಕಾರ್ಯ ವರದಿ ಮತ್ತು Markdown ಅಲ್ಲದ ಫಿಕ್ಚರ್/ಕಾನ್ಫಿಗರೇಶನ್/ಪರೀಕ್ಷಾ ಫೈಲ್‌ಗಳಿಗೆ
ಅನುವಾದ ಮರುಸೃಷ್ಟಿ ಅಗತ್ಯವಿಲ್ಲ. ಈಗಿರುವ ರಚಿತ ಲಿಂಕ್‌ಗಳು ಆ ಕಾರ್ಯಪ್ರವಾಹ ನಡೆಯುವವರೆಗೆ ಹಳೆಯದಾಗಿಯೇ
ಉಳಿಯಬಹುದು; ಈ PR ಅವುಗಳನ್ನು ಸರಿಪಡಿಸಲಾಗಿದೆ ಎಂದು ತೋರಿಸುವುದಿಲ್ಲ.

### ಅನುವಾದ ಸ್ವಚ್ಛತಾ ವಿನಂತಿ: ನಿರ್ಬಂಧಿತವಾಗಿದೆ

ಹಳೆಯ ಅನುವಾದಗಳನ್ನು ಅಳಿಸುವಂತೆ ನಂತರದ ವಿನಂತಿ ಮಾಡಲಾಗಿತ್ತು. ಟ್ರ್ಯಾಕ್ ಮಾಡಲಾದ ಪಥಗಳ ಪರಿಶೀಲನೆಯಲ್ಲಿ
ಕಂಡುಬಂದದ್ದು **ನಿಜವಾಗಿಯೂ ಅನಾಥವಾಗಿರುವ 165 ಅನುವಾದಿತ ಫೈಲ್‌ಗಳು**: ಮೇಲಿನ ಅಳಿಸಲಾದ ಮೂರು ಇಂಗ್ಲಿಷ್
README ಪಥಗಳಿಗೆ 55 ರಚಿತ ಭಾಷೆಗಳಲ್ಲೂ ಪ್ರತಿಗಳು ಇವೆ.
ಅನುವಾದಗೊಂಡ lesson-14 ಮೂಲ READMEಗಳ 55 ಪ್ರತಿಗಳಿಗೆ ಈಗ ಇಂಗ್ಲಿಷ್ ಮೂಲವಿದೆ (ಅಂದರೆ
ಬದಲಿ ಟಿಪ್ಪಣಿ)ಹಾಗೆಯೇ ಹಳೆಯ Rust
ಲಿಂಕ್‌ಗಳಿರುವ 55 ಕ್ಲೈಂಟ್ ಪಾಠಗಳಿಗೂ ಇದೆ. ಈ 110 ಫೈಲ್‌ಗಳನ್ನು ಮರುಸೃಷ್ಟಿಸಬೇಕು; ಸಂಪೂರ್ಣ ಫೈಲ್‌ಗಳನ್ನು ಅಳಿಸಬಾರದು.

ದಾಖಲಿಸಿರುವ Co-op Translator ಕಾರ್ಯಪ್ರವಾಹ ಈ ಶಾಖೆಯಲ್ಲಿ ಇಲ್ಲ:
`.github/workflows/` ಇದರಲ್ಲಿ ಇರುವುದು `samples-ci.yml`ಮಾತ್ರ. ರೆಪೊಸಿಟರಿಯ ಸಕ್ರಿಯ
ಕಾರ್ಯಪ್ರವಾಹಗಳ ಪಟ್ಟಿಯಲ್ಲೂ ಅನುವಾದ/ಸ್ವಚ್ಛತಾ ಕಾರ್ಯಪ್ರವಾಹವಿಲ್ಲ. ಆದ್ದರಿಂದ,
ಸ್ವಯಂಚಾಲಿತ ಸ್ವಚ್ಛತೆ ನಡೆಸಲಾಗಲಿಲ್ಲ. ರಚಿತ ಫೈಲ್‌ಗಳನ್ನು ಕೈಯಾರೆ ಸಂಪಾದಿಸಿಲ್ಲ ಅಥವಾ
ಅಳಿಸುವ ಸ್ಕ್ರಿಪ್ಟ್‌ನ ಪರ್ಯಾಯವನ್ನು ಬಳಸಿಲ್ಲ. ಅನಾಥವಾಗಿರುವ 165 ಫೈಲ್‌ಗಳನ್ನು ಹೊಂದಿಸಲು ಮತ್ತು
ಬಾಧಿತ ಮೂಲಗಳನ್ನು ಮರುಸೃಷ್ಟಿಸಲು ರೆಪೊಸಿಟರಿ ನಿರ್ವಾಹಕರು ಅನುಮೋದಿತ ಅನುವಾದ ಪ್ರಕ್ರಿಯೆಯನ್ನು
ಮರುಸ್ಥಾಪಿಸಬೇಕು; ಈ PR ಅದನ್ನು ಮಾಡಲಾಗಿದೆ ಎಂದು ಹೇಳಿಕೊಳ್ಳುವುದಿಲ್ಲ.

## ಪದರ 3 ಫಲಿತಾಂಶಗಳು (ವೈಶಿಷ್ಟ್ಯ PR)

ದಿನಾಂಕ: 2026-12-04. ಹೊಸ ಮಾದರಿಗಳು ಮೊದಲ ಬೆಂಬಲ ಆವೃತ್ತಿಯ ಕನಿಷ್ಠ ಆವೃತ್ತಿಗಳಿಗೆ ಇಳಿಸುವ ಬದಲು
ಈಗಿರುವ ರೆಪೊಸಿಟರಿ ಗುರಿ ಆವೃತ್ತಿಗಳನ್ನು ಬಳಸುತ್ತವೆ. ರಚಿತ ಅನುವಾದಗಳನ್ನು ಸಂಪಾದಿಸಿಲ್ಲ.

### ಸ್ಥಿತಿರಹಿತ ಕೋರ್ ಮಾದರಿ

ಸೇರಿಸಲಾಗಿದೆ [03.17](../03-GettingStarted/17-stateless-core/README.md) Python ಜೊತೆಗೆ,
TypeScript ಮತ್ತು C# ಸರ್ವರ್‌ಗಳು ಹಾಗೂ SDK ಕ್ಲೈಂಟ್‌ಗಳು. ಎರಡು ಸ್ವತಂತ್ರ HTTP ಲಿಸನರ್‌ಗಳು
ಮಿತಿಗೊಳಿಸಿದ, ಪ್ರಕ್ರಿಯೆಯೊಳಗಿನ ಸಂಗ್ರಹವನ್ನು ಹಂಚಿಕೊಳ್ಳುತ್ತವೆ; ಮೂರನೇ ಲಿಸನರ್ ಕ್ರಮವಾಗಿ ಫಾರ್ವರ್ಡ್ ಮಾಡುತ್ತದೆ.
ಇದು ವಿಭಿನ್ನ ಲಿಸನರ್‌ಗಳ ನಡುವಿನ ಹ್ಯಾಂಡಲ್‌ಗಳನ್ನು ತೋರಿಸುತ್ತದೆ; ಪ್ರತ್ಯೇಕ ಪ್ರಕ್ರಿಯೆಗಳ ಬಾಳಿಕೆ ಬರುವ ಸಂಗ್ರಹವನ್ನು ಅಲ್ಲ.
ಎಲ್ಲ ಲಿಸನರ್‌ಗಳು loopback ಗೆ ಮಾತ್ರ ಸೀಮಿತವಾಗಿವೆ. ಸಾರ್ವಜನಿಕ ಬೋಧನಾ ರುಜುವಾತುಗಳು ನಿಜವಾದ
ದೃಢೀಕರಣವಲ್ಲ, ಮತ್ತು `clientInfo` ಮಾಲೀಕನನ್ನು ಎಂದಿಗೂ ಒದಗಿಸುವುದಿಲ್ಲ.

| ಅನುಷ್ಠಾನ | ಹೊಸ ಆವೃತ್ತಿ ಪಿನ್‌ಗಳು | ಬಿಲ್ಡ್/ಚಲನೆಯ ಪುರಾವೆ | Inspector 2.17.0, ಆಧುನಿಕ STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Python 3.13.17 ನಲ್ಲಿ ಐದು ಪರೀಕ್ಷೆಗಳು ಪಾಸಾದವು; `-W error`; ಸ್ಥಳೀಯ httpx2 2.16.2 ಆಗಿತ್ತು, ಆದ್ದರಿಂದ ನಿಖರ-ಆವೃತ್ತಿಯ HTTP ಮಾನ್ಯತೆ **ಪರಿಶೀಲಿಸದಿದೆ** | `tools/list` ಮತ್ತು `tools/call create_basket` ಅದೇ ರೋಗನಿರ್ಣಯ ಪರಿಸರದಲ್ಲಿ ಪಾಸಾಯಿತು |
| TypeScript | ಮಾಡ್ಯುಲರ್ ಕ್ಲೈಂಟ್/ಸರ್ವರ್/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; Node 26.14.0 ನಲ್ಲಿ ಐದು ಪರೀಕ್ಷೆಗಳು ಪಾಸಾದವು | `tools/list` ಮತ್ತು `tools/call create_basket` ಪಾಸಾಯಿತು |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | SDK 10.0.404 ಬಿಲ್ಡ್: ಶೂನ್ಯ ಎಚ್ಚರಿಕೆಗಳು/ದೋಷಗಳು; ಐದು ಪರೀಕ್ಷೆಗಳು ಪಾಸಾದವು | `tools/list` ಮತ್ತು `tools/call create_basket` ಪಾಸಾಯಿತು |

ಪ್ರತಿ ಭಾಷೆಯ READMEಯಲ್ಲಿ ಆಜ್ಞೆಗಳಿವೆ. ಸಾಮಾನ್ಯ ಪ್ರಮಾಣಿತ-ಗ್ರಂಥಾಲಯ ಪರೀಕ್ಷಾ ಡ್ರೈವರ್
ನಿಜವಾದ SDK ಅನುಷ್ಠಾನಗಳನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಿ, ನಿಜವಾದ SDK-ಕ್ಲೈಂಟ್ HTTP
ಟ್ರಾಫಿಕ್ ಅನ್ನು ದಾಖಲಿಸುತ್ತದೆ. ಇದು ಪತ್ತೆಹಚ್ಚುವಿಕೆ, ಪ್ರತಿಯೊಂದು ವಿನಂತಿಯಲ್ಲಿನ ಮೆಟಾಡೇಟಾ, ಹೊಂದಾಣಿಕೆಯ ರೂಟಿಂಗ್
ಹೆಡರ್‌ಗಳು, `complete`, ಖಾಸಗಿ/ಶೂನ್ಯ-TTL tool-list ಸುಳಿವುಗಳು, ಸ್ಥಿರ tool ಕ್ರಮ,
ಬೆಂಬಲಿಸದ ಆವೃತ್ತಿ (`-32022`), ಕಾಣೆಯಾದ ಮೆಟಾಡೇಟಾ (`-32602`), ಹೆಸರಿತ-ಹೆಡರ್
ಹೊಂದಿಕೆಯಾಗದಿರುವುದು (`-32020`), ಪ್ರತಿಗಳ ನಡುವಿನ ಮುಂದುವರಿಕೆ, ತಪ್ಪು-ಮಾಲೀಕ ನಿರಾಕರಣೆ, ಅನುಮತಿಸದ
ದಾಖಲೆ ಕೀಗಳು, ಪುನರಾವರ್ತನೆಯಾಗದ ಸೇರ್ಪಡೆಗಳು ಮತ್ತು ಸ್ಥಳೀಯ HTTP ಗಡಿ ನಿರಾಕರಣೆಯನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ.
ಹೊಸ STDIO ಪ್ರಕ್ರಿಯೆಗಳು ಆರಂಭಿಕ ಆವೃತ್ತಿ ನಿರಾಕರಣೆಯನ್ನು ಸ್ವತಂತ್ರವಾಗಿ ಪರೀಕ್ಷಿಸುತ್ತವೆ.

ಪರಿಶೀಲನೆಯಲ್ಲಿ, ಪರೀಕ್ಷಾ ರೆಕಾರ್ಡರ್‌ನ ಹೆಡರ್ ಸಾಮಾನ್ಯೀಕರಣದಿಂದ ಮರೆಮಾಡಲ್ಪಟ್ಟ TypeScript ಗೇಟ್‌ವೇ ದೋಷವೊಂದು
ಕಂಡುಬಂತು. ನೇರ chunked ವಿನಂತಿಗಳಲ್ಲಿ ಸರಿಪಡಿಸುವ ಮೊದಲು HTTP 500 ಮರುಕಳಿಸಿತು.
ಈಗ ಗೇಟ್‌ವೇ ಒಳಬರುವ `Transfer-Encoding` ಹೆಡರ್ ಅನ್ನು
ಇದರ ಜೊತೆಗೆ `Content-Length` ತೆಗೆದುಹಾಕಿ, ಬಫರ್ ಮಾಡಿದ ಅದರ body ಅನ್ನು ಫಾರ್ವರ್ಡ್ ಮಾಡುತ್ತದೆ. `fetch`.
ಹಂಚಿಕೊಂಡ cross-replica ಪರೀಕ್ಷೆಯು ರೆಕಾರ್ಡರ್ ಇಲ್ಲದೆ, ಮೂರೂ ಗೇಟ್‌ವೇಗಳ ಮೂಲಕ ನೈಜ chunked ಸೃಷ್ಟಿ ಮತ್ತು ಮುಂದುವರಿಕೆ
ವಿನಂತಿಗಳನ್ನು ನೇರವಾಗಿ ಕಳುಹಿಸುತ್ತದೆ.

ಕಾನ್ಫಿಗರ್ ಮಾಡಲಾದ ಪ್ರಾಕ್ಸಿಯಲ್ಲಿ Python ನಿಖರ-ಆವೃತ್ತಿಯ ಮರುಸ್ಥಾಪನೆ ವಿಫಲವಾಯಿತು; ಅದು
httpx2 2.16.2 ರಲ್ಲೇ ನಿಂತಿತು. PyPIಗೆ ಸುರಕ್ಷಿತವಾಗಿ ಮರುಪ್ರಯತ್ನಿಸಿದಾಗ 2.17.0 ಕಂಡುಬಂತು, ಆದರೆ files.pythonhosted.org ಗೆ TLS
ಹ್ಯಾಂಡ್‌ಶೇಕ್ ವಿಫಲವಾಯಿತು. ಆವೃತ್ತಿ ಪಿನ್‌ಗಳನ್ನು ಇಳಿಸಲಿಲ್ಲ ಮತ್ತು TLS ಪರಿಶೀಲನೆಯನ್ನು
ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಲಿಲ್ಲ. ನಂತರ ನಿಖರ-ಆವೃತ್ತಿಯ CI ಪಾಸಾಯಿತು; ಕೆಳಗೆ ದಾಖಲಿಸಲಾಗಿದೆ. Inspector ನ C# ಸ್ಥಗಿತ ಲಾಗ್‌ಗಳಲ್ಲಿ
ಅದರ ಸ್ವಯಂಚಾಲಿತ ಚಂದಾದಾರಿಕೆಯ ರದ್ದತಿಯೂ ಸೇರಿದೆ; ಆಜ್ಞೆಗಳು ಶೂನ್ಯ ನಿರ್ಗಮನ ಕೋಡ್‌ನೊಂದಿಗೆ ಮುಗಿಯುತ್ತವೆ.
ಇದು ಹಿಂತೆಗೆತದ ಎಚ್ಚರಿಕೆಯೂ ಅಲ್ಲ, ಚಂದಾದಾರಿಕೆಗಳ ಪಾಠದ ಪರೀಕ್ಷೆಯೂ ಅಲ್ಲ.

### ಬಹು-ಸುತ್ತಿನ ಮಾದರಿ

ಸೇರಿಸಲಾಗಿದೆ [03.18](../03-GettingStarted/18-multi-round-trip/README.md) ಅದೇ ಮೂರು
ಭಾಷೆಗಳಲ್ಲಿ, ಅದೇ SDK/ರನ್‌ಟೈಮ್ ಆವೃತ್ತಿ ಪಿನ್‌ಗಳೊಂದಿಗೆ. ಓದಲು-ಮಾತ್ರದ `preview_note` ಉಪಕರಣವು
ಸಂವೇದನಾಶೀಲವಲ್ಲದ ಶೈಲಿಯ ಆಯ್ಕೆಯನ್ನು ಕೇಳುತ್ತದೆ. Python/ಮತ್ತು TypeScript ಸ್ಪಷ್ಟ ಮರುಪ್ರಯತ್ನಗಳನ್ನು ತೋರಿಸುತ್ತವೆ;
C# SDKಯ input handler ಅನ್ನು ಬಳಸುತ್ತದೆ. ಎಲ್ಲ ಕ್ಲೈಂಟ್‌ಗಳು ನಿರ್ಧಾರಕ್ಕಾಗಿ ಕಾಯುತ್ತವೆ.

| ಅನುಷ್ಠಾನ | ಸ್ಥಿತಿ ರಕ್ಷಣೆ ಮತ್ತು ಸಾಮರ್ಥ್ಯ ನಿರ್ವಹಣೆ | ಬಿಲ್ಡ್/ಚಲನೆಯ ಪುರಾವೆ | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, ಯಾದೃಚ್ಛಿಕ ಕೀ, ಕರೆಮಾಡುವವರ/ವಿನಂತಿ ಬಾಂಧವ್ಯ, ಹತ್ತು ನಿಮಿಷದ TTL; ಸ್ಪಷ್ಟ form-capability ದ್ವಾರ | ಇದರೊಂದಿಗೆ ಐದು ಪರೀಕ್ಷೆಗಳು ಪಾಸಾದವು `-W error`; ಸ್ಥಳೀಯ httpx2 2.16.2 ಇರುವುದರಿಂದ ನಿಖರ 2.17.0 ಮಾನ್ಯತೆ **ಪರಿಶೀಲಿಸದಿದೆ** | ಆಧುನಿಕ STDIO ಪತ್ತೆಹಚ್ಚುವಿಕೆ ಮತ್ತು `tools/list` ಪಾಸಾಯಿತು |
| TypeScript | SDK ಸಹಿ ಮಾಡಿದ codec, ಯಾದೃಚ್ಛಿಕ ಕೀ, ಕರೆಮಾಡುವವರ/ವಿಧಾನ ಬಾಂಧವ್ಯ, ಪರಿಶೀಲಿಸಿದ tool/ವಿಷಯ, TTL; SDK ಪ್ರತಿ ಹೊಸ input ವಿನಂತಿಗೂ ದ್ವಾರ ಪರಿಶೀಲನೆ ಮಾಡುತ್ತದೆ | ಬಿಲ್ಡ್ ಪಾಸಾಯಿತು; ಐದು ಪರೀಕ್ಷೆಗಳು ಪಾಸಾದವು | ಆಧುನಿಕ STDIO ಪತ್ತೆಹಚ್ಚುವಿಕೆ ಮತ್ತು `tools/list` ಪಾಸಾಯಿತು |
| C# | ತಾತ್ಕಾಲಿಕ, ಸಮಯ-ಮಿತಿಯ ಡೇಟಾ ರಕ್ಷಣೆ, ಕರೆಮಾಡುವವರ/ವಿಧಾನ/tool/ವಿಷಯ ಬಾಂಧವ್ಯ; ಸ್ಪಷ್ಟ ಸಾಮರ್ಥ್ಯ ವಿನಾಯಿತಿ | ಬಿಲ್ಡ್: ಶೂನ್ಯ ಎಚ್ಚರಿಕೆಗಳು/ದೋಷಗಳು; ಐದು ಪರೀಕ್ಷೆಗಳು ಪಾಸಾದವು | ಆಧುನಿಕ STDIO ಪತ್ತೆಹಚ್ಚುವಿಕೆ ಮತ್ತು `tools/list` ಪಾಸಾಯಿತು |

ಕವರೆಜ್‌ನಲ್ಲಿ raw `input_required` ಮತ್ತು `complete` ಫಲಿತಾಂಶಗಳು, ಕಾಣೆಯಾದ/URL-ಮಾತ್ರದ
form ಸಾಮರ್ಥ್ಯ, ಮರು-ಪ್ರಾಂಪ್ಟ್ ಸಾಮರ್ಥ್ಯ ಪರಿಶೀಲನೆಗಳು, ಸ್ವೀಕರಿಸು/ನಿರಾಕರಿಸು/ರದ್ದುಮಾಡು, ಅಮಾನ್ಯ
ಶೈಲಿ, ಕಾಣೆಯಾದ ಉತ್ತರ, ಬದಲಾಯಿಸಿದ ಸ್ಥಿತಿ, ಅವಧಿ ಮುಗಿಯುವಿಕೆ, ವಿಭಿನ್ನ ಕರೆಮಾಡುವವರ/ವಿಷಯ, ಮತ್ತು
ಓದಲು-ಮಾತ್ರದ ಪೂರ್ವವೀಕ್ಷಣೆಯ ಸುರಕ್ಷಿತ ಮರುಚಾಲನೆ ಸೇರಿವೆ. ನೈಜ SDK ಕ್ಲೈಂಟ್‌ಗಳನ್ನು
STDIO ಮತ್ತು HTTP ಮೂಲಕ ಪರೀಕ್ಷಿಸಲಾಗಿದೆ; ನಿರಾಕರಿಸುವಿಕೆ/ರದ್ದುಮಾಡುವಿಕೆ/ಮತ್ತು ಗುರುತಿಸಲಾಗದ ಇನ್‌ಪುಟ್ ಕೂಡ ಸೇರಿವೆ. ದಾಖಲಾದ HTTP
ಟ್ರಾಫಿಕ್ ಹೊಸ ಮರುಪ್ರಯತ್ನ IDಗಳು, ನಿಖರ ಸ್ಥಿತಿ ಪ್ರತಿಧ್ವನಿ, ಬದಲಾಗದ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳು,
`inputResponses`, form ಸಾಮರ್ಥ್ಯಗಳು, ಮೆಟಾಡೇಟಾ ಮತ್ತು ರೂಟಿಂಗ್ ಹೆಡರ್‌ಗಳನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ.
Inspector ರನ್‌ಗಳು ಪತ್ತೆಹಚ್ಚುವಿಕೆಯನ್ನು ಮಾತ್ರ ತೋರಿಸುತ್ತವೆ, **ಅಲ್ಲ** ಸಂವಾದಾತ್ಮಕ ಪೂರ್ಣಗೊಳಿಸುವಿಕೆಯನ್ನು.

Python ಮತ್ತು C# ಪ್ರತಿ tool ಕರೆಯಲ್ಲೂ form ಸಾಮರ್ಥ್ಯ ಇಲ್ಲದಿರುವುದನ್ನು ನಿರಾಕರಿಸುತ್ತವೆ. TypeScript
ಹೊಸ input ವಿನಂತಿಯನ್ನು ದ್ವಾರಪರಿಶೀಲನೆ ಮಾಡುತ್ತದೆ; ಈಗಾಗಲೇ ಉತ್ತರಿಸಿದ ನಂತರದ ಸಂಪೂರ್ಣ ಫಲಿತಾಂಶಕ್ಕೆ
ಮತ್ತೆ input ಸಾಮರ್ಥ್ಯ ಪರಿಶೀಲನೆ ಅಗತ್ಯವಿಲ್ಲ. ಯಾವುದೇ ಭಾಷೆಯೂ ಸ್ಥಿತಿ ಸಮಗ್ರತೆಯನ್ನು
ಒಮ್ಮೆ ಮಾತ್ರ ಬಳಕೆಯಾಗುವಂತೆ ಜಾರಿಗೊಳಿಸುವುದಿಲ್ಲ. TypeScript ಟೋಕನ್‌ಗಳು ಸಹಿ ಮಾಡಲ್ಪಟ್ಟಿವೆ, ಎನ್‌ಕ್ರಿಪ್ಟ್ ಆಗಿಲ್ಲ. ಎಲ್ಲಾ ಕೀಗಳು
ಪ್ರಕ್ರಿಯೆಯೊಳಗಿನವು; ಉತ್ಪಾದನಾ ಗುರುತು, ಬಾಳಿಕೆ ಬರುವ nonce ಸಂಗ್ರಹ, ವಿತರಿತ
ಕೀ ಸೇವೆ ಅಥವಾ ಬಾಹ್ಯ ಪೂರೈಕೆದಾರವನ್ನು ಪರೀಕ್ಷಿಸಲಾಗಿದೆ ಎಂದು ಹೇಳಿಕೊಳ್ಳುವುದಿಲ್ಲ.

### ಉಳಿದಿರುವ ಕೊರತೆಗಳು ಮತ್ತು ಮಾನ್ಯತೆಯ ಗಡಿಗಳು

- P1 ಅನುಷ್ಠಾನ ಮತ್ತು ಪ್ರಾಥಮಿಕ ಭಾಷೆಗಳ ಸಮಾನತೆ ಲಭ್ಯವಿವೆ. Python ನಿಖರ
  ಅವಲಂಬನೆ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ ಸ್ಥಳೀಯ ಪರಿಸರದ ತಡೆಯಾಗಿದೆ; SDKಯ ಕೊರತೆಯಲ್ಲ;
  ಹೊಸ Python ಮಾದರಿಗಳೆರಡಕ್ಕೂ ನಿಖರ-ಆವೃತ್ತಿಯ Linux CI ನಂತರ ಪಾಸಾಯಿತು.
  ಪದರ 2ರ Linux CI ಪ್ರತ್ಯೇಕವಾಗಿ mcp 2.3.0 ಸ್ಥಾಪಿಸಿ, ಹಂಚಿಕೊಂಡ 47 ಪರೀಕ್ಷೆಗಳಲ್ಲಿ ಪಾಸಾಯಿತು
  ([ರನ್ 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  ಅದು ಈ ಹೊಸ ಮಾದರಿಗಳಿಗೆ ಅಥವಾ httpx2 2.17.0 ಗೆ ಪುರಾವೆಯಲ್ಲ.
- P2 ಚಂದಾದಾರಿಕೆಗಳು, Tasks, OpenTelemetry ಪ್ರಚಾರ, ಸುಧಾರಿತ JSON Schema
  ಪರೀಕ್ಷೆಗಳು, cache-hit ಪ್ರತ್ಯೇಕೀಕರಣ ಮತ್ತು ಹೆಚ್ಚುವರಿ Apps/ದೃಢೀಕರಣ ಭಾಷಾ ಸಮಾನತೆಯನ್ನು
  ಮುಂದೂಡಲಾಗಿದೆ. ಈಗಿರುವ TypeScript Apps/ಮತ್ತು CIMD ಉದಾಹರಣೆಗಳನ್ನು ನಕಲು ಮಾಡಿಲ್ಲ.
  Java 2.2ರ ಆಧುನಿಕ-ಕ್ಲೈಂಟ್ ವಿಸ್ತರಣೆಯ ಮಿತಿ ಪ್ರತ್ಯೇಕವಾಗಿ
  ಸ್ಥಾಪிக்கப்பட்ட ಬಿಡುಗಡೆ-ಟಿಪ್ಪಣಿ ಕೊರತೆಯಾಗಿ ಉಳಿದಿದೆ; ಬೆಂಬಲಿಸದ SDKಗಳ ಕುರಿತು ಹೊಸ ಹೇಳಿಕೆಗಳನ್ನು ಊಹಿಸಿಲ್ಲ.
- ಎರಡೂ ಮಾದರಿ ಕುಟುಂಬಗಳನ್ನು ಈಗಿರುವ ಮಾದರಿ CI ವ್ಯವಸ್ಥೆಯಲ್ಲಿ ನೋಂದಾಯಿಸಲಾಗಿದೆ. ಹಂಚಿಕೊಂಡ
  ಡ್ರೈವರ್‌ನ ಬದಲಾವಣೆಗಳು ಆರು ಮಾದರಿಗಳನ್ನೂ ಆಯ್ಕೆಮಾಡುತ್ತವೆ; ಪಾಠ-ನಿರ್ದಿಷ್ಟ ಪರೀಕ್ಷೆಗಳು
  ಅನುಗುಣವಾದ ಮೂರು ಭಾಷಾ ರೂಪಾಂತರಗಳನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತವೆ. ಆಯ್ಕೆಗಾರ ಪರೀಕ್ಷಾ ಸಮೂಹದ 53 ಪರೀಕ್ಷೆಗಳು ಪಾಸಾಗಿವೆ.
- ಹೊಸ ಎಂಟು READMEಗಳು, MD013 ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಿದ markdownlint-cli2 0.24.2 ಪರಿಶೀಲನೆಯಲ್ಲಿ ಪಾಸಾಗಿವೆ
  ಏಕೆಂದರೆ ಈ ರೆಪೊಸಿಟರಿಯಲ್ಲಿ ಸಾಲಿನ ಉದ್ದಕ್ಕೆ ಕಠಿಣ ಮಿತಿ ಇಲ್ಲ. ಅವಲಂಬನೆಗಳ
  `node_modules` ದಾಖಲೆಗಳನ್ನು ಹೊರಗಿಡಲಾಗಿದೆ.
- ಇಂಗ್ಲಿಷ್‌ನ ಸ್ಥಳೀಯ ಗುರಿಗಳು ಮತ್ತು ಶೀರ್ಷಿಕೆ ತುಣುಕುಗಳನ್ನು ಬಾಹ್ಯ URLಗಳು ಹಾಗೂ ರಚಿತ ಅನುವಾದಗಳಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿ ಪರಿಶೀಲಿಸಲಾಗಿದೆ. ಹಂತಗೊಳಿಸಿದ ಮೂಲ ಪರಿಶೀಲನೆಯಲ್ಲಿ
  185 ಇಂಗ್ಲಿಷ್ ಫೈಲ್‌ಗಳು ಮತ್ತು 1,748 ಸ್ಥಳೀಯ ಲಿಂಕ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಲಾಯಿತು: ಕಾಣೆಯಾದ ಗುರಿಗಳು ಅಥವಾ ತಪ್ಪಾದ
  ತುಣುಕುಗಳು ಶೂನ್ಯ; 1,087 ಬಾಹ್ಯ ಲಿಂಕ್‌ಗಳನ್ನು ಪಡೆಯಲಿಲ್ಲ. ಬಾಹ್ಯ HTTP ಲಭ್ಯತೆ ಮತ್ತು
  ರಚಿತ-ಅನುವಾದ ದುರಸ್ತಿ
  ಇನ್ನೂ **ಪರಿಶೀಲಿಸದಿದೆ** ಇಲ್ಲಿ; ಪದರ 2ರ ಸ್ವಚ್ಛತಾ
  ತಡೆ ಇನ್ನೂ ಅನ್ವಯಿಸುತ್ತದೆ. ರೆಪೊಸಿಟರಿಯಾದ್ಯಂತ ಮುರಿದ ಲಿಂಕ್‌ಗಳು ಶೂನ್ಯವೆಂದು ಹೇಳಿಕೊಳ್ಳುವುದಿಲ್ಲ.
- ಪುನರಾವರ್ತಿತ ಟ್ರ್ಯಾಕ್ ಮಾಡಿದ-ಫೈಲ್ ಮಾದರಿ ಪರಿಶೀಲನೆಯಲ್ಲಿ ಇನ್ನೂ ಐತಿಹಾಸಿಕ ವಿವರಣೆಗಳು,
  ಋಣಾತ್ಮಕ ಪರೀಕ್ಷೆಗಳು, ಈಗಿರುವ ಹೊಂದಾಣಿಕೆ ವಿಷಯ ಮತ್ತು ರಚಿತ ಅನುವಾದಗಳು ಕಂಡುಬರುತ್ತವೆ.
  ಹೊಸ ಸರ್ವರ್‌ಗಳು ತೆಗೆದುಹಾಕಲಾದ ಕಾರ್ಯಾಚರಣೆಗಳನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸುವುದಿಲ್ಲ; ಹಂಚಿಕೊಂಡ ಡ್ರೈವರ್‌ನಲ್ಲಿನ
  ಇಲ್ಲದಿರುವುದನ್ನು ದೃಢೀಕರಿಸುವಿಕೆ ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿದೆ. ಅಕ್ಷರಶಃ ಶೂನ್ಯ ಹೊಂದಾಣಿಕೆ ಫಲಿತಾಂಶವನ್ನು
  ಕೃತಕವಾಗಿ ಸೃಷ್ಟಿಸಲು ಐತಿಹಾಸಿಕ ಪಟ್ಟಿಯನ್ನು ಅಳಿಸಿಲ್ಲ.

### ಭದ್ರತಾ ಅನುಸರಣೆ

ತೆರೆದ ಸಮಸ್ಯೆಗಳ ವಿಂಗಡಣೆಯಲ್ಲಿ ಸಾಮಾನ್ಯವಾಗಿ ವರದಿಯಾದ ಯಾವುದೇ ತೆರೆದ ಭದ್ರತಾ ದೋಷ ಕಂಡುಬಂದಿಲ್ಲ.
Dependabot ಎಚ್ಚರಿಕೆಗಳು 1599/1601 ಇವುಗಳನ್ನು ಗುರುತಿಸಿವೆ `python-dotenv==1.2.1` Python ನ
model-client ಮತ್ತು scoped-auth ಪರಿಹಾರಗಳಲ್ಲಿ. ಪ್ರತ್ಯೇಕ ಕಮಿಟ್ ಎರಡನ್ನೂ 1.2.2ಕ್ಕೆ ಪಿನ್ ಮಾಡುತ್ತದೆ; ಇದು
ಮೊದಲ ಪ್ಯಾಚ್ ಮಾಡಲಾದ ಆವೃತ್ತಿಯಾಗಿದ್ದು
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
ಕೇಂದ್ರೀಕೃತ ಆರು model-client/auth ಪರೀಕ್ಷೆಗಳು ಎಚ್ಚರಿಕೆಗಳನ್ನು ದೋಷಗಳಾಗಿ ಪರಿಗಣಿಸಿ ಪಾಸಾದವು.
ಈ ಮಾದರಿಗಳು dotenv ಫೈಲ್‌ಗಳನ್ನು ಲೋಡ್ ಮಾಡುತ್ತವೆ; ಸಲಹೆಯಲ್ಲಿ ಸೂಚಿಸಿದ ಪರಿಣಾಮಿತ rewrite APIಗಳನ್ನು
ಬಳಸಿರುವುದು ಕಂಡುಬಂದಿಲ್ಲ; ಆದ್ದರಿಂದ ಮಾದರಿಗಳಲ್ಲಿ ಶೋಷಣೆ ಸಾಧ್ಯವೆಂದು ಹೇಳಿಕೊಳ್ಳುವುದಿಲ್ಲ.

ನೇರ GitHub ಪರಿಶೀಲನೆಗಳು 1599/1601 ಇನ್ನೂ ತೆರೆದಿವೆ ಎಂದು ತೋರಿಸುತ್ತವೆ; ಈ ಸರಿಪಡಿಸುವಿಕೆ ಡೀಫಾಲ್ಟ್
ಶಾಖೆಗೆ ತಲುಪಿ ಮರುಪರಿಶೀಲನೆಯಾಗುವವರೆಗೆ. 1602/1603 ಎಚ್ಚರಿಕೆಗಳು lesson-14
ತೆಗೆದುಹಾಕುವಿಕೆ main ತಲುಪಿದ ನಂತರ ಈಗ ಸರಿಪಡಿಸಲ್ಪಟ್ಟಿವೆ; 1310 ಈಗಾಗಲೇ ಸರಿಪಡಿಸಲಾಗಿದೆ. ಯಾವುದೇ ಎಚ್ಚರಿಕೆಯನ್ನು ಕೈಯಾರೆ ವಜಾಗೊಳಿಸಿಲ್ಲ.

ಅಂತಿಮ npm ಮರುಸ್ಥಾಪನೆಯು ಎರಡು ಪರೋಕ್ಷ `cross-spawn` ಸಲಹೆಗಳನ್ನು ಸಹ ಬಹಿರಂಗಪಡಿಸಿತು
ಹೊಸ TypeScript lockfileಗಳೆರಡರಲ್ಲೂ: ಗಂಭೀರ
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
ಮತ್ತು ಉನ್ನತ [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
ಎರಡೂ ಪರಿಹರಿಸಲಾದ 7.0.6 ಆವೃತ್ತಿಗೆ ಅನ್ವಯಿಸುತ್ತವೆ; 7.1.0ರಲ್ಲಿ ಪ್ಯಾಚ್ ಮಾಡಲಾಗಿದೆ. ಮಾದರಿ ಕ್ಲೈಂಟ್‌ಗಳು
ಯಾದೃಚ್ಛಿಕ ಆಜ್ಞೆಗಳನ್ನು ಸ್ವೀಕರಿಸುವ ಬದಲು ನಿಗದಿತ executableಗಳನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತವೆ;
ಅವಲಂಬನೆ ಪತ್ತೆಯು ಮಾದರಿಯನ್ನು ಶೋಷಿಸಬಹುದು ಎಂಬುದಕ್ಕೆ ಪುರಾವೆಯಲ್ಲ.

ಕಾನ್ಫಿಗರ್ ಮಾಡಲಾದ npm ಮಿರರ್‌ನಲ್ಲಿ 7.1.0 ಇಲ್ಲ, ಮತ್ತು ನೇರ npm registry TLS ವಿಫಲವಾಯಿತು.
ಈಗಿರುವ lesson-3.05 ಪದ್ಧತಿಯನ್ನು ಅನುಸರಿಸಿ, ಎರಡೂ ಹೊಸ manifestಗಳು ಈಗ upstream 7.1.0 ಬಿಡುಗಡೆ ಆರ್ಕೈವ್ ಅನ್ನು
`cross-spawn` ಬದಲಾಯಿಸಲಾಗದ commit ನಲ್ಲಿ override ಮಾಡುತ್ತವೆ
`515dc55a97592a3d96745b8ed47d084baff00f1f`. ಟ್ಯಾಗ್‌ಗೆ ಸಹಿ ಮಾಡಿರುವ ಬಿಡುಗಡೆ ಗುರುತನ್ನು
GitHub ಮೂಲಕ ಪರಿಶೀಲಿಸಲಾಯಿತು; ಅದರ ಟ್ಯಾಗ್ GPG-ಪರಿಶೀಲಿತವಲ್ಲ. npm lock ನಮೂದುಗಳು ಮತ್ತು
SHA-512 ಸಮಗ್ರತಾ ಮೌಲ್ಯಗಳನ್ನು ರಚಿಸಿತು, ಮತ್ತು `npm ci` ಆರ್ಕೈವ್ ಅನ್ನು ಪರಿಶೀಲಿಸಿತು. `npm ls cross-spawn`
ಪ್ರತಿ ಮಾದರಿಯಲ್ಲೂ 7.1.0 ಮಾತ್ರವಿದೆ ಎಂದು ವರದಿಯಾಗಿದೆ. ಎರಡೂ ಬಿಲ್ಡ್‌ಗಳು ಮತ್ತು TypeScript‌ನ ಹತ್ತು ಪರೀಕ್ಷೆಗಳೂ
ಮತ್ತೆ ಪಾಸಾದವು. MCP SDK ಆವೃತ್ತಿ ಪಿನ್‌ಗಳು ಬದಲಾಗಿಲ್ಲ.

ನಂತರದ `npm audit --json` ಕಾನ್ಫಿಗರ್ ಮಾಡಲಾದ audit
ಪ್ರಾಕ್ಸಿಯಲ್ಲಿ HTTP 429 ದೋಷದೊಂದಿಗೆ ವಿಫಲವಾಯಿತು. ಆ ದರ ಮಿತಿಯ ನಂತರ ಎರಡನೇ ಮಾದರಿಯ ನಕಲಿ audit
ಪ್ರಯತ್ನಿಸಲಿಲ್ಲ. ಆದ್ದರಿಂದ ಹೊಸದಾಗಿ ನಡೆಸಿದ ಸಂಪೂರ್ಣ npm audit **ಪರಿಶೀಲಿಸದಿದೆ**, ಶೂನ್ಯ ದುರ್ಬಲತೆಗಳ
ಹೇಳಿಕೆಯಲ್ಲ; ನಿರ್ದಿಷ್ಟ ಎರಡು ಸಲಹೆಗಳ ಆವೃತ್ತಿ ವ್ಯಾಪ್ತಿಗಳು ಮತ್ತು ಪ್ಯಾಚ್ ಮಾಡಿದ upstream ಆವೃತ್ತಿಯನ್ನು
GitHub ಮೂಲಕ ಸ್ವತಂತ್ರವಾಗಿ ಪರಿಶೀಲಿಸಲಾಗಿದೆ.

### ವೈಶಿಷ್ಟ್ಯ PR ತೆರೆಯುವ ನಂತರದ CI ಪುರಾವೆ

[ರನ್ 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
ಪ್ರತ್ಯೇಕ cross-spawn ನಂತರದ ಬದಲಾವಣೆಗೆ ಮೊದಲು, ಪರಿಷ್ಕರಣೆ `271314b463f09e460101b68ab10130c1373491f5`,
ಯಲ್ಲಿ ಯಶಸ್ವಿಯಾಗಿ ಪೂರ್ಣಗೊಂಡಿತು. ಆರು ಹೊಸ ಮಾದರಿ ಕೆಲಸಗಳೂ ಪಾಸಾದವು.
Python ಸ್ಥಿತಿರಹಿತ ಕೆಲಸವು `145239511138` ಸ್ಥಾಪಿಸಿ `httpx2==2.17.0` ಪಾಸಾಯಿತು
5.978s ನಲ್ಲಿ ಐದು ಪರೀಕ್ಷೆಗಳು; MRTR ಕೆಲಸವು `145239511018` ಅದೇ ನಿಖರ ಆವೃತ್ತಿಯನ್ನು ಸ್ಥಾಪಿಸಿ
9.536s ನಲ್ಲಿ ಐದು ಪರೀಕ್ಷೆಗಳನ್ನು ಪಾಸು ಮಾಡಿತು. ಇದರಿಂದ ಬದಲಾಗದ ಆ Python
ಮೂಲಗಳಿಗೆ ನಿಖರ-ಆವೃತ್ತಿ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ ದೃಢಪಟ್ಟಿದೆ; ಸ್ಥಳೀಯ ಮಿರರ್ ಮಿತಿಯನ್ನು ಮರೆಮಾಡಿಲ್ಲ.
ಹಂಚಿಕೊಂಡ Python ಕೆಲಸವು `145239515462` dotenv 1.2.2 ಅನ್ನು ಸ್ಥಾಪಿಸಿ 47 ಪರೀಕ್ಷೆಗಳಲ್ಲಿ ಪಾಸಾಯಿತು.
ನಂತರದ ಅವಲಂಬನೆ-ಮಾತ್ರದ TypeScript ಬದಲಾವಣೆಗಳನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಮರುಬಿಲ್ಡ್ ಮಾಡಿ ಮತ್ತೆ ಪರೀಕ್ಷಿಸಲಾಯಿತು;
ಈ ಹಿಂದಿನ CI ರನ್ ಅವುಗಳ ಅಂತಿಮ lockfileಗಳಿಗೆ ಪುರಾವೆಯಲ್ಲ.

### ಪದರ 3 ಮರುಸೃಷ್ಟಿಗಾಗಿ ಇಂಗ್ಲಿಷ್ ಮೂಲಗಳು

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

ಕಾರ್ಯನಿರ್ವಹಣಾ ವರದಿ ಮತ್ತು ಕೋಡ್/ಸಂರಚನೆ/ಪರೀಕ್ಷಾ ಫೈಲ್‌ಗಳಿಗೆ ಅನುವಾದ ಅಗತ್ಯವಿಲ್ಲ.
ತೆಗೆದುಹಾಕುವ ಪದರವು ಈಗಾಗಲೇ PR 1353 ಮೂಲಕ ವಿಲೀನಗೊಂಡಿದೆ; ಫೀಚರ್ PR main ಅನ್ನು ಗುರಿಯಾಗಿಸಿಕೊಂಡಿದೆ
ರಿಬೇಸ್ ಮಾಡದೆ ಅಥವಾ ಆ ಅಳಿಸುವಿಕೆಗಳನ್ನು ಮತ್ತೆ ಸೇರಿಸದೆ.

## PR ಪ್ರತ್ಯೇಕತೆ ಮತ್ತು ಅನುವಾದ ಮರುಸೃಷ್ಟಿ

1. `chore(samples): migrate to MCP spec 2026-07-28`: ಈ ಪಟ್ಟಿ, ಉಳಿದಿರುವ
   ಮೈಗ್ರೇಷನ್‌ಗಳು, ಅವಲಂಬಿತ ಪರೀಕ್ಷೆಗಳು/ದಾಖಲೆಗಳು ಮತ್ತು ನೈಜ ಮಾನ್ಯತಾ ಸಾಕ್ಷ್ಯ.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: ಅನುಮೋದಿತ ವ್ಯಾಪ್ತಿಯ
   ತೆಗೆದುಹಾಕುವಿಕೆಗಳು, ಬದಲಿಯಾಗಿ ಬಳಸುವ ಕುರಿತ ಟಿಪ್ಪಣಿಗಳು, ಲಿಂಕ್‌ಗಳು ಮತ್ತು ಸೂಟ್ ನೋಂದಣಿಗಳು; ಕಾರಣಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಿ.
3. `feat(samples): add MCP 2026-07-28 samples`: ಮೊದಲು P1 ಮಾದರಿಗಳು, ಪ್ರತಿ
   ಹೊಸ ಮಾದರಿಗೆ ಒಂದು ಕಮಿಟ್, ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಭಾಷಾ ಸಮಾನತೆ, ನಂತರ ಬೆಂಬಲಿತವಾಗಿದ್ದು ಪರಿಶೀಲಿಸಲಾದಲ್ಲಿ ಮಾತ್ರ P2.

ಪ್ರತಿ PR ತನ್ನ ಸಂಬಂಧಿತ ಕೋಷ್ಟಕಗಳು, ನೈಜ ಆವೃತ್ತಿ ಬದಲಾವಣೆಗಳನ್ನು ಒಳಗೊಂಡಿರಬೇಕು (ಇದನ್ನೂ ಒಳಗೊಂಡಂತೆ
ಪಿನ್‌ಗಳು ಈಗಾಗಲೇ ಹೊಂದಿಕೆಯಾಗಿದ್ದರೆ “ಯಾವುದೂ ಇಲ್ಲ”), ಕಾರ್ಯಗತಗೊಳಿಸಿದ ಸಾಕ್ಷ್ಯ, ಬಗೆಹರಿಯದ ಅಂತರಗಳು ಮತ್ತು
ಅನುವಾದ ಮರುಸೃಷ್ಟಿ ಅಗತ್ಯವಿರುವ ನಿಖರವಾದ ಇಂಗ್ಲಿಷ್ ಫೈಲ್‌ಗಳು.
ನಂತರದ PRಗಳು ಹಿಂದಿನ ಪದರವನ್ನು ಅವಲಂಬಿಸಿರುತ್ತವೆ; ಅದಕ್ಕೂ ಮೊದಲು ಹೊಸ ವಿಷಯವನ್ನು ವಿಲೀನಗೊಳಿಸಬೇಡಿ
ತೆಗೆದುಹಾಕುವ ಪದರವನ್ನು ಪರಿಶೀಲಿಸಬೇಕು. ಯಾವುದೇ PR ಅನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ವಿಲೀನಗೊಳಿಸಬೇಡಿ.

ಪದರ 1ರ ನೈಜ ಇಂಗ್ಲಿಷ್-ಮೂಲಗಳ ಪಟ್ಟಿ ಇಲ್ಲಿದೆ
[ಪದರ 1ರ ಫಲಿತಾಂಶಗಳು](#english-files-needing-translation-regeneration); ಪದರ 2ರ
ಪಟ್ಟಿ ಇಲ್ಲಿದೆ [ಪದರ 2ರ ಫಲಿತಾಂಶಗಳು](#english-sources-for-layer-2-regeneration).
ಪದರ 3 ತನ್ನದೇ ಆದ `git diff --name-only` ಪಟ್ಟಿಯನ್ನು ಸೇರಿಸಬೇಕು. ಹೊಂದಾಣಿಕೆಯ ರಚಿಸಲಾದ
ಭಾಷೆಗಳು: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

ಈ ಸ್ನ್ಯಾಪ್‌ಶಾಟ್‌ಗಿಂತ ಹಿಂದಿನ ಇಂಗ್ಲಿಷ್ ಮೈಗ್ರೇಷನ್‌ಗಳಿಗೂ ಮರುಸೃಷ್ಟಿ ಅಗತ್ಯವಾಗಬಹುದು:
2,896 ಹೊಂದಾಣಿಕೆಯ ಅನುವಾದಗಳಲ್ಲಿ ಇನ್ನೂ ಪ್ರೋಟೋಕಾಲ್ ಪರಿಭಾಷೆ ಇದೆ. ಆ ಸಂಖ್ಯೆಯು
ಪಟ್ಟಿಯಲ್ಲಿನ ಸೂಚನೆಯಷ್ಟೇ; ಆ ಅನುವಾದಗಳೆಲ್ಲವೂ ತಪ್ಪಾಗಿವೆ ಎಂಬುದಕ್ಕೆ ಅದು ಪುರಾವೆಯಲ್ಲ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->