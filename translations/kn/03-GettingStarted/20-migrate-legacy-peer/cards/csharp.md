# C# ಸ್ಥಳಾಂತರ ಮಾರ್ಗದರ್ಶಿ

> ಈ ಪಾಠವು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಈ ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಬಳಸಿ C# MCP ಸಹಪಾಠಿಯನ್ನು 2025-11-25 ಪರಿಷ್ಕರಣೆಯಿಂದ
ಅಧಿಕೃತ C ಬಳಸಿ 2026-07-28ಕ್ಕೆ# SDK 2.4.1 ಗೆ ಸ್ಥಳಾಂತರಿಸಿ. ಇದು 2.4.0ರಿಂದ 2.4.1ರವರೆಗಿನ
ಪ್ಯಾಚ್, ಸ್ಥಿತಿರಹಿತ HTTP, ಮೊದಲು ಡಿಸ್ಕವರಿ ಮಾಡುವ ಕ್ಲೈಂಟ್‌ಗಳು, ಅಸಮ್ಮತಿಸಲಾದ APIಗಳು ಮತ್ತು Tasks ವಿಸ್ತರಣೆ ಇರುವ ಸ್ಥಳವನ್ನು ಒಳಗೊಂಡಿದೆ.
ಕೆಲಸಗಳು ವಿಸ್ತರಣೆ.

## ಲೈಬ್ರರಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ

- **ಅಧಿಕೃತ SDK.** C ಬಳಸಿ# SDK 2.4.1 ಅನ್ನು .NET SDK 10.0.404 ನಲ್ಲಿ (ರನ್‌ಟೈಮ್ 10.0.15),
  ಗುರಿಯಾಗಿಸಿ `net10.0`. C# ಇದು
  [SDK ಪಟ್ಟಿಯಲ್ಲಿ](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: ಹೋಸ್ಟಿಂಗ್, ಅವಲಂಬನೆ ಇಂಜೆಕ್ಷನ್ ಮತ್ತು stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable HTTP ಸರ್ವರ್‌ಗಳು
    (`WithHttpTransport` ಮತ್ತು `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 ಎರಡೂ ಪ್ಯಾಕೇಜ್‌ಗಳ ಮೂಲಕ ಲಭ್ಯವಾಗುತ್ತದೆ.
- **ಒಂದು ಪ್ಯಾಕೇಜ್, ಎರಡೂ ಪರಿಷ್ಕರಣೆಗಳು.** Java ಗಿಂತ ಭಿನ್ನವಾಗಿ, ಪ್ರತ್ಯೇಕ "ಆಧುನಿಕ"
  ಪ್ಯಾಕೇಜ್ ಇಲ್ಲ. ಸರ್ವರ್‌ನಲ್ಲಿ `ProtocolVersion` ಮತ್ತು
  ಕ್ಲೈಂಟ್ ಆಯ್ಕೆಗಳ ಮೂಲಕ ನೀವು ಪರಿಷ್ಕರಣೆಯನ್ನು ಆರಿಸುತ್ತೀರಿ.

## 2.4.0ರಿಂದ 2.4.1ಕ್ಕೆ

[ಆವೃತ್ತಿ 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
2026-12-04ರಂದು ಬಿಡುಗಡೆಯಾಯಿತು. ಇದು ಸರಣೀಕರಣದ ಪ್ಯಾಚ್; ಪ್ರೋಟೋಕಾಲ್ ಬದಲಾವಣೆಯಲ್ಲ. ಇದರ
[ಹೋಲಿಕೆ ವೀಕ್ಷಣೆ](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
ಕ್ಲೈಂಟ್‌ನ ಡಿಸ್ಕವರಿ ಅಥವಾ ಮಾತುಕತೆ ಕೋಡ್ ಅನ್ನು ಬದಲಾಯಿಸುವುದಿಲ್ಲ. ಮೂರು ಬದಲಾವಣೆಗಳು:

- **ಟಿಪ್ಪಣಿ ಹೊಂದಿರುವ ವಿಷಯ
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  2.4.0ರಲ್ಲಿ, `annotations` ಮತ್ತು ಸಂಪನ್ಮೂಲ ಲಿಂಕ್‌ಗಳಿರುವ ವಿಷಯ `icons`
  ಅನ್ನು ಸರಣೀಕರಿಸುವಲ್ಲಿ ವಿಫಲವಾಗುತ್ತಿತ್ತು. ಕ್ಲೈಂಟ್‌ಗೆ `-32603` "ದೋಷ ಸಂಭವಿಸಿದೆ." ಎಂಬ ಸಂದೇಶ ಬರುತ್ತಿತ್ತು. 2.4.1
  ಇದನ್ನು ಸರಿಪಡಿಸುತ್ತದೆ.
- **ಶೂನ್ಯ ಗುಣಲಕ್ಷಣಗಳು
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  ಡೀಫಾಲ್ಟ್ ಸರಣೀಕರಣ ಆಯ್ಕೆಗಳು ಈಗ ಬರೆಯುತ್ತವೆ `null` ಬಳಕೆದಾರರು ವ್ಯಾಖ್ಯಾನಿಸಿದ ಗುಣಲಕ್ಷಣಗಳನ್ನು,
  ರಲ್ಲಿ `structuredContent` ಮತ್ತು ಕ್ಲೈಂಟ್‌ಗಳು ಕಳುಹಿಸುವ ಟೂಲ್ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳಲ್ಲಿ. ಪ್ರೋಟೋಕಾಲ್
  ಪ್ರಕಾರಗಳು ಇನ್ನೂ ಶೂನ್ಯ ಸದಸ್ಯಗಳನ್ನು ಹೊರತುಪಡಿಸುತ್ತವೆ. Tasks ಸರ್ವರ್ ಈಗ ಯಾವಾಗಲೂ ಬರೆಯುತ್ತದೆ `ttlMs`
  (`null` ಅಂದರೆ ಅನಿಯಮಿತ)ಮತ್ತು 2.4.0ರ Tasks ಕ್ಲೈಂಟ್‌ಗೆ ಇದನ್ನು ಓದಲು ಸಾಧ್ಯವಿಲ್ಲ
  `"ttlMs": null`. ಮೊದಲು Tasks ಕ್ಲೈಂಟ್‌ಗಳನ್ನು ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡಿ ಅಥವಾ ಸ್ಟೋರ್‌ಗೆ ಮಿತಿಗೊಳಿಸಿದ
  `DefaultTimeToLive`.
- **ಸ್ಯಾಂಪ್ಲಿಂಗ್ ಮೀಡಿಯಾ
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  ಸ್ಯಾಂಪ್ಲಿಂಗ್‌ನ ಚಿತ್ರ ಮತ್ತು ಆಡಿಯೊ ಡೇಟಾವನ್ನು ಇನ್ನು ಮುಂದೆ ಎರಡು ಬಾರಿ base64 ಎನ್‌ಕೋಡ್ ಮಾಡುವುದಿಲ್ಲ.

ಈ ಬದಲಾವಣೆಗಳಲ್ಲಿ ಯಾವುದೂ ಪಾಠದ ಮಾದರಿಗಳು ಮಾಡುವ ಕರೆಗಳ ಮೇಲೆ ಪರಿಣಾಮ ಬೀರುವುದಿಲ್ಲ. ಪ್ರತಿಯೊಂದು C# ಮಾದರಿಯನ್ನು
ಇದರೊಂದಿಗೆ ನಿರ್ಮಿಸಲಾಗಿದೆ `0 Warning(s)` ಮತ್ತು `0 Error(s)` ಮತ್ತು ಎರಡೂ
ಆವೃತ್ತಿಗಳಲ್ಲಿ ಅದರ ಪರೀಕ್ಷಾ ಸಮೂಹವನ್ನು ಪಾಸಾಗಿದೆ. ಇದರಲ್ಲಿನ ಒಪ್ಪಂದ ಪರಿಶೀಲನೆಗಳು
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) ಎರಡು
ಸರಿಪಡಿಸುವಿಕೆಗಳನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ. 2.4.0ರಲ್ಲಿ ಅವು ನಿರೀಕ್ಷಿತ ಕಾರಣಕ್ಕಾಗಿಯೇ ವಿಫಲವಾಗುತ್ತವೆ:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## ಸರ್ವರ್: ಸ್ಥಿತಿರಹಿತ HTTP ಡೀಫಾಲ್ಟ್ ಆಗಿದೆ

`HttpServerTransportOptions.SessionMode` ಡೀಫಾಲ್ಟ್ ಆಗಿ
`HttpServerSessionMode.Stateless` 2026-07-28ರಿಂದ (SEP-2567). `Stateless` ಇದು
ಇದರ ಮೇಲಿರುವ ಅನುಕೂಲಕರ ಗುಣಲಕ್ಷಣವಾಗಿದೆ `SessionMode`: `Stateless = true` ಆಯ್ಕೆಮಾಡುತ್ತದೆ
`HttpServerSessionMode.Stateless`. ಉದ್ದೇಶ ಸ್ಪಷ್ಟವಾಗಿ ಕಾಣಲು ಪಾಠದ ಮಾದರಿಗಳು ಇದನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಹೊಂದಿಸುತ್ತವೆ:
ಉದ್ದೇಶ ಹೀಗಿದೆ:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28 ವಿನಂತಿಗಳು | `initialize` ಕ್ಲೈಂಟ್‌ಗಳು |
| --- | --- | --- |
| `Stateless` (ಡೀಫಾಲ್ಟ್) | ಪ್ರತಿ ವಿನಂತಿಗೆ ಸೇವೆ ನೀಡಲಾಗುತ್ತದೆ. ಯಾವುದೇ `Mcp-Session-Id`ಇಲ್ಲ; GET, DELETE ಮತ್ತು `/sse` ನಿಷ್ಕ್ರಿಯವಾಗಿವೆ. | ಸೆಷನ್ ಇಲ್ಲ; ಪ್ರತಿ ವಿನಂತಿಯೂ ಸ್ವತಂತ್ರವಾಗಿದೆ. |
| `Stateful` | ಇದನ್ನು ನಿರಾಕರಿಸಲಾಗುತ್ತದೆ `-32022`, ಆದ್ದರಿಂದ ಎರಡು ಮಾರ್ಗಗಳಿರುವ ಕ್ಲೈಂಟ್ ಹಳೆಯ ವಿಧಾನಕ್ಕೆ ಇಳಿಯುತ್ತದೆ. | ಸೆಷನ್ ಪಡೆಯಿರಿ. |
| `StatefulForInitializeClients` | ಅದೇ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ನಲ್ಲಿ ಪ್ರತಿ ವಿನಂತಿಗೂ ಸೇವೆ ನೀಡಲಾಗುತ್ತದೆ. | ಸೆಷನ್ ಪಡೆಯಿರಿ. ಕ್ಲೈಂಟ್‌ಗಳನ್ನು ಹಂತ ಹಂತವಾಗಿ ಸ್ಥಳಾಂತರಿಸಲು ಇದನ್ನು ಬಳಸಿ. |

ಸ್ಥಿತಿರಹಿತ ಮೋಡ್ ಸರ್ವರ್‌ನಿಂದ ಕ್ಲೈಂಟ್‌ಗೆ ವಿನಂತಿಗಳನ್ನು ಕಳುಹಿಸಲಾಗುವುದಿಲ್ಲ. ಬದಲಿಗೆ ಬಹು ಸುತ್ತಿನ
ವಿನಂತಿಗಳನ್ನು (`input_required`) ಬಳಸಿ; ನೋಡಿ
[ಪಾಠ 18](../../18-multi-round-trip/README.md). ಸೆಷನ್‌ಗಳಿದ್ದಾಗ ಮಾತ್ರ ಅರ್ಥಪೂರ್ಣವಾಗುವ ಆಯ್ಕೆಗಳು, ಉದಾಹರಣೆಗೆ
, ಮತ್ತು `IdleTimeout`, `MaxIdleSessionCount`, ಇವು
`EventStreamStore`ಅಡಿಯಲ್ಲಿ ಹಳೆಯದಾಗಿವೆ `MCP9006`.

`McpServerOptions.ProtocolVersion` ಸರ್ವರ್ ಏನನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ ಎಂಬುದನ್ನು ನಿರ್ಧರಿಸುತ್ತದೆ:

- `null`: ಎಲ್ಲಾ ಐದು ಪರಿಷ್ಕರಣೆಗಳು. `initialize` ಕ್ಲೈಂಟ್‌ಗಳಿಗೆ ಅವರು ಕೇಳಿದ ಆವೃತ್ತಿ ದೊರೆಯುತ್ತದೆ
  ಅಥವಾ `2025-11-25`. ಡಿಸ್ಕವರಿ ಕ್ಲೈಂಟ್‌ಗಳಿಗೆ ದೊರೆಯುತ್ತದೆ `2026-07-28`.
- `"2026-07-28"`: ಸರ್ವರ್ ಇದನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ `initialize`.
- ಹಿಂದಿನ ಮೌಲ್ಯ: ಪ್ರತಿ ವಿನಂತಿಯ ಮೆಟಾಡೇಟಾದಲ್ಲಿ ಸರ್ವರ್ 2026-07-28 ಅನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ.

## ಕ್ಲೈಂಟ್: ಮೊದಲು ಡಿಸ್ಕವರಿ, ನಂತರ ಪರ್ಯಾಯ

`McpClientOptions.ProtocolVersion` ಮಾತುಕತೆಯನ್ನು ನಿಯಂತ್ರಿಸುತ್ತದೆ:

- **`null` (ಡೀಫಾಲ್ಟ್).** ಕ್ಲೈಂಟ್ 2026-07-28ಕ್ಕೆ ಆದ್ಯತೆ ನೀಡಿ, ಇದರೊಂದಿಗೆ ಪರಿಶೀಲಿಸುತ್ತದೆ
  `server/discover`. ಪರಿಶೀಲನೆ ದೋಷ ನೀಡಿದರೆ ಅಥವಾ ಸಮಯ ಮೀರಿದರೆ, ಅದು
  `initialize` ಹ್ಯಾಂಡ್‌ಶೇಕ್‌ಗೆ ಮರಳಿ, ಸರ್ವರ್ ನೀಡುವ ಆವೃತ್ತಿಗೆ ಇಳಿಯುತ್ತದೆ.
- **`"2026-07-28"`.** ಇದು ಕೇಳಲಾದ ಮತ್ತು ಕನಿಷ್ಠ ಆವೃತ್ತಿ ಎರಡೂ ಆಗಿದೆ.
  ಕ್ಲೈಂಟ್ ಎಂದಿಗೂ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯುವುದಿಲ್ಲ; ಬದಲಿಗೆ `McpException` ಎಸೆಯುತ್ತದೆ. ಪ್ರತಿಯೊಂದು
  ವಿನಂತಿಯಲ್ಲೂ `io.modelcontextprotocol/protocolVersion` ಇದೆ `_meta`.
- **ಉದಾಹರಣೆಗೆ ಹಿಂದಿನ ಆವೃತ್ತಿ `"2025-11-25"`.** ಕ್ಲೈಂಟ್ ಪರಿಶೀಲನೆಯನ್ನು ಬಿಟ್ಟುಬಿಡುತ್ತದೆ
  ಮತ್ತು ಬಳಸುತ್ತದೆ `initialize`.

ಪರಿಶೀಲನೆಯು ಕಾಯುತ್ತದೆ `DiscoverProbeTimeout`, ಡೀಫಾಲ್ಟ್ ಆಗಿ 5 ಸೆಕೆಂಡುಗಳು. ಪ್ರಾರಂಭವಾಗುತ್ತಿರುವ
ಉದಾಹರಣೆಗೆ `dotnet` ಕಾರ್ಯನಿರತ ಬಿಲ್ಡ್ ಏಜೆಂಟ್‌ನಲ್ಲಿ DLL ಲೋಡ್ ಆಗಲು ವಿಳಂಬವಾಗಬಹುದು; ಆಗ ಅದು
ತಪ್ಪಿಸಿಕೊಳ್ಳಬಹುದು. ನಿಗದಿತ ಆವೃತ್ತಿಯ ಕ್ಲೈಂಟ್ ಆಗಿದ್ದರೆ, "ಸರ್ವರ್ ವಿನಂತಿಸಿದ
ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿ '2026-07-28' ಅನ್ನು ಬೆಂಬಲಿಸುವುದಿಲ್ಲ" ಎಂಬ ದೋಷ ಎಸೆಯುತ್ತದೆ; ಆವೃತ್ತಿ ನಿಗದಿಪಡಿಸದ ಕ್ಲೈಂಟ್ ಮೌನವಾಗಿ
`initialize`ಗೆ ಇಳಿಯುತ್ತದೆ. ಪ್ರಾರಂಭ ವಿಳಂಬವಿರುವ ಸಹಪಾಠಿಗಳಿಗಾಗಿ ಸಮಯಾವಧಿಯನ್ನು ಹೆಚ್ಚಿಸಿ:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

2.4.1 ಅನ್ನು ಪರಿಶೀಲಿಸುವಾಗ ಇದು ಸಂಭವಿಸಿತು. ಒಂದೇ ಸಮಯದಲ್ಲಿ ಹಲವು ಪರೀಕ್ಷಾ ಸಮೂಹಗಳು ನಡೆಯುತ್ತಿದ್ದಾಗ,
ಪಾಠಗಳು 17 ಮತ್ತು 18ರ stdio SDK ಕ್ಲೈಂಟ್ ಪರೀಕ್ಷೆಗಳು ಈ ದೋಷದೊಂದಿಗೆ ವಿಫಲವಾದವು. ಅವನ್ನು
ಪ್ರತ್ಯೇಕವಾಗಿ ಚಲಾಯಿಸಿದಾಗ, ಎರಡೂ ಪರೀಕ್ಷಾ ಸಮೂಹಗಳು ಎರಡು ಬಾರಿ ಪಾಸಾದವು.

## ಅಸಮ್ಮತಿಸಲಾದ APIಗಳು ಕಂಪೈಲ್ ಸಮಯದಲ್ಲಿ ಎಚ್ಚರಿಕೆ ನೀಡುತ್ತವೆ

Roots, sampling ಮತ್ತು logging ಒಂದೇ ಡಯಾಗ್ನೋಸ್ಟಿಕ್ `MCP9005`ಅನ್ನು ಹಂಚಿಕೊಳ್ಳುತ್ತವೆ. ಪ್ರತಿಯೊಂದು ಸಂದೇಶವೂ ಹೀಗಿರುತ್ತದೆ
"ಈ *ವೈಶಿಷ್ಟ್ಯವು* 2026-07-28ರ ಸ್ಪೆಸಿಫಿಕೇಶನ್ ಆವೃತ್ತಿಯಿಂದ ಅಸಮ್ಮತಿಸಲ್ಪಟ್ಟಿದೆ
ಮತ್ತು ಭವಿಷ್ಯದ ಆವೃತ್ತಿಯಲ್ಲಿ ತೆಗೆದುಹಾಕಬಹುದು. ಹೆಚ್ಚಿನ ಮಾಹಿತಿಗೆ SEP-2577 ನೋಡಿ."
ಪರಿಣಾಮ ಬೀರುವ ಸದಸ್ಯಗಳು:

- Roots: `McpClientHandlers.RootsHandler` ಮತ್ತು `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, ಇವೆರಡೂ `McpServer.SampleAsync`
  ಓವರ್‌ಲೋಡ್‌ಗಳು, `McpServer.AsSamplingChatClient`, ಮತ್ತು
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

ಪ್ರತಿಯೊಂದು ಎಚ್ಚರಿಕೆಯನ್ನೂ ಸ್ಥಳಾಂತರ ಕಾರ್ಯವೆಂದು ಪರಿಗಣಿಸಿ. ಎಚ್ಚರಿಕೆಯನ್ನು ಮರೆಮಾಚುವ ಬದಲು ಸರ್ವರ್‌ನಿಂದ ಕ್ಲೈಂಟ್‌ಗೆ ಕಳುಹಿಸುವ ವಿನಂತಿಗಳನ್ನು
ಬಹು ಸುತ್ತಿನ ವಿನಂತಿಗಳಿಗೆ ಬದಲಾಯಿಸಿ. ನೀವು
ಹಳೆಯ ಸಹಪಾಠಿಗಳಿಗಾಗಿ ಕರೆಯನ್ನು ಉಳಿಸಬೇಕಾದರೆ, ಆ ಕರೆಯ ಸುತ್ತ ಮಾತ್ರ `MCP9005` ಅನ್ನು ನಿಗ್ರಹಿಸಿ. ಹುಡುಕಬೇಕಾದ ಇತರ
ಹಳೆಯ APIಗಳು: `MCP9004` (ಪಾರಂಪರಿಕ SSE), `MCP9006` (ಸೆಷನ್‌ಗೆ ಮಾತ್ರ ಅನ್ವಯಿಸುವ
HTTP ಆಯ್ಕೆಗಳು), ಮತ್ತು `MCP9007` (`AuthorizationRedirectDelegate`; ಬಳಸಿ
`AuthorizationCallbackHandler`). ನೋಡಿ
[ಡಯಾಗ್ನೋಸ್ಟಿಕ್‌ಗಳ ಪಟ್ಟಿ](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
ಈ ರೆಪೊಸಿಟರಿಯಲ್ಲಿರುವ C# ಮಾದರಿಗಳನ್ನು ಯಾವುದೇ ಎಚ್ಚರಿಕೆಗಳಿಲ್ಲದೆ ನಿರ್ಮಿಸಲಾಗುತ್ತದೆ; ಆದ್ದರಿಂದ ಅವುಗಳಲ್ಲಿ ಯಾವುದೂ
ಈ APIಗಳನ್ನು ಕರೆಯುವುದಿಲ್ಲ.

## Tasks ಪ್ರತ್ಯೇಕ ಪ್ಯಾಕೇಜ್ ಆಗಿದೆ

Tasks ವಿಸ್ತರಣೆಯನ್ನು ಹೀಗೆ ವಿತರಿಸಲಾಗುತ್ತದೆ
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
ಇದರ ಪ್ಯಾಕೇಜ್ ಅವಲಂಬನೆ ನಿಖರವಾಗಿ `ModelContextProtocol [2.4.1]`ಆದ್ದರಿಂದ ಎರಡನ್ನೂ ಒಟ್ಟಿಗೆ
ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡಿ. ಇದನ್ನು ಪ್ರಾಯೋಗಿಕವೆಂದು ಗುರುತಿಸಿಲ್ಲ.

- ಸರ್ವರ್: `WithTasks(store)` ಅನ್ನು ಪ್ರಕಟಿಸುತ್ತದೆ `io.modelcontextprotocol/tasks` ಮತ್ತು
  ಒದಗಿಸುತ್ತದೆ `tasks/get`, `tasks/update`, ಮತ್ತು `tasks/cancel`.
- ಕ್ಲೈಂಟ್: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, ಮತ್ತು
  `CallToolWithPollingAsync`.

ನೀವೇ ಸರಿಪಡಿಸಬೇಕಾದ ಎರಡು ಕೊರತೆಗಳು:

- `InMemoryMcpTaskStore` ಟಾಸ್ಕ್ ಅನ್ನು ಅದನ್ನು ಕರೆಯುವವರೊಂದಿಗೆ ಜೋಡಿಸುವುದಿಲ್ಲ.
- ಈ `tasks/cancel` ಹ್ಯಾಂಡ್ಲರ್ ವಿನಂತಿಯನ್ನು ಅಂಗೀಕರಿಸುತ್ತದೆ; ಸ್ಟೋರ್
  ಅದನ್ನು ನಿರಾಕರಿಸಿದರೂ ಸಹ. ರದ್ದತಿಯನ್ನು ನಿರಾಕರಿಸಲು, ಸ್ಟೋರ್ ದೋಷವನ್ನು ಎಸೆಯಬೇಕು.

ಈ [C# Tasks ಮಾದರಿ](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
ಆಯ್ಕೆಯ ಮೂಲಕ ಸಕ್ರಿಯಗೊಳಿಸುವಿಕೆ, ಪೋಲಿಂಗ್, ರದ್ದುಪಡಿಸುವಿಕೆ ಮತ್ತು ಪ್ರತಿಯೊಂದು ಟಾಸ್ಕ್ ಅನ್ನು ಅದನ್ನು ಕರೆಯುವವರೊಂದಿಗೆ ಜೋಡಿಸುವ ಸ್ಟೋರ್ ಅನ್ನು ತೋರಿಸುತ್ತದೆ.

## ಇದನ್ನು ಚಲಾಯಿಸಿ

.NET SDK 10.0.404 ಮತ್ತು Python 3.13.17 ಬಳಸಿ. Python ಪರೀಕ್ಷೆಗಳು
ಸ್ಟ್ಯಾಂಡರ್ಡ್ ಲೈಬ್ರರಿಯನ್ನು ಮಾತ್ರ ಬಳಸುತ್ತವೆ. ಪ್ರತಿಯೊಂದು ಕೋಡ್ ಬ್ಲಾಕ್ ರೆಪೊಸಿಟರಿಯ ಮೂಲದಿಂದ ಪ್ರಾರಂಭವಾಗುತ್ತದೆ.

ಸ್ಥಿತಿರಹಿತ ಕೋರ್
([ಪಾಠ 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

ಬಹು ಸುತ್ತಿನ
([ಪಾಠ 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

ಮಾಡ್ಯೂಲ್ 03ರ ಸ್ಮೋಕ್ ಪರೀಕ್ಷೆಗಳು ಮತ್ತು SDK ಒಪ್ಪಂದ ಪರಿಶೀಲನೆಗಳು: ಇಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡಿರುವ ಏಳು ಪ್ರಾಜೆಕ್ಟ್‌ಗಳನ್ನು ಬಿಲ್ಡ್ ಮಾಡಿ
ನಲ್ಲಿ [.NET ಪರೀಕ್ಷಾ ಮಾರ್ಗದರ್ಶಿ](../../tests/dotnet/README.md)ನಂತರ ಹೀಗೆ ಚಲಾಯಿಸಿ:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

2.4.1ರಲ್ಲಿ ಈ ಫಲಿತಾಂಶಗಳನ್ನು ನಿರೀಕ್ಷಿಸಿ:

- **ಬಿಲ್ಡ್‌ಗಳು:** `0 Warning(s)` ಮತ್ತು `0 Error(s)` ಪ್ರತಿ ಪ್ರಾಜೆಕ್ಟ್‌ಗೂ.
- **ಪಾಠ 17ರ ಪ್ರೋಟೋಕಾಲ್ ಪರೀಕ್ಷೆ:** `Ran 5 tests` ಮತ್ತು `OK`.
- **ಪಾಠ 17ರ ಸಂಭಾಷಣೆ ಪರೀಕ್ಷೆ:** `Ran 1 test` ಮತ್ತು `OK`. ಈ ಪರೀಕ್ಷೆಯು ಹಂಚಿಕೊಂಡ ವೈರ್ ಸಂಭಾಷಣೆಯ ಎಲ್ಲಾ
  ಒಂಬತ್ತು ಹಂತಗಳನ್ನು ಮರುಚಲಾಯಿಸುತ್ತದೆ; ಇದು
  `first-request-without-discovery` ಇಂದ `missing-envelope`.
- **ಪಾಠ 18ರ ಪ್ರೋಟೋಕಾಲ್ ಪರೀಕ್ಷೆ:** `Ran 5 tests` ಮತ್ತು `OK`.
- **ಸ್ಮೋಕ್ ಪರೀಕ್ಷೆಗಳು:** ಮೂರು `PASS contract` ಸಾಲುಗಳು (ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿ ನಿಗದಿ, ಶೂನ್ಯವಾಗಬಹುದಾದ
  ರಚನಾತ್ಮಕ ಔಟ್‌ಪುಟ್ ಮತ್ತು ಟಿಪ್ಪಣಿ ಹೊಂದಿರುವ ವಿಷಯ), ನಂತರ
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** ಐದು `PASS` ಪರಿಶೀಲನೆಗಳು, ನಂತರ
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

ಈ ಪರಿಶೀಲನೆಗಳು ಡಿಸ್ಕವರಿ, ಪ್ರತಿ ವಿನಂತಿಯ ಎನ್ವಲಪ್ ಮತ್ತು ಆವೃತ್ತಿ ದೋಷಗಳು,
ಕ್ಯಾಶ್ ಸುಳಿವುಗಳು, ಕರೆಯುವವರಿಗೆ ಜೋಡಿಸಲಾದ ಹ್ಯಾಂಡಲ್‌ಗಳು, ಬಹು ಸುತ್ತಿನ ವಿನಂತಿಗಳು ಮತ್ತು Tasks
ವಿಸ್ತರಣೆಯನ್ನು ಒಳಗೊಂಡಿವೆ. ಇವು `subscriptions/listen` ಅಥವಾ ದೃಢೀಕರಣವನ್ನು ಒಳಗೊಂಡಿಲ್ಲ.

## ಹಳೆಯ ಸಹಪಾಠಿ ಪರೀಕ್ಷೆಯನ್ನು ಚಲಾಯಿಸಿ

ಈ [C# ಸ್ಥಳಾಂತರ ಸ್ವಯಂ-ಪರೀಕ್ಷೆ](../solution/csharp/README.md) ಸ್ಥಿರಗೊಳಿಸಿದ
Python ಸಹಪಾಠಿಗಳನ್ನು [`solution/python`](../solution/python/README.md) ಯಲ್ಲಿ SDK
2.4.1 ಬಳಸಿ ಚಲಾಯಿಸುತ್ತದೆ. ಇದು ವೈರ್ ಸಂವಹನವನ್ನು ದಾಖಲಿಸಿ, ಯಾವ ಪರಿಷ್ಕರಣೆ ಚಲಾಯಿತೆಂದು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ. ನಿಮ್ಮ
ನಲ್ಲಿ Python 3.10 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ ಅಗತ್ಯವಿದೆ `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

ಏಳು `PASS` ಪರಿಶೀಲನೆಗಳನ್ನು ನಿರೀಕ್ಷಿಸಿ, ನಂತರ
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

ಈ ಚಾಲನೆಯು ಮೇಲೆ ವಿವರಿಸಿದ ಕ್ಲೈಂಟ್ ವರ್ತನೆಯನ್ನು ಖಚಿತಪಡಿಸುತ್ತದೆ ಮತ್ತು ಈ
ಮಾರ್ಗದರ್ಶಿಯಲ್ಲಿ ಬೇರೆಡೆ ವಿವರಿಸದ ಅಂಶಗಳನ್ನು ತೋರಿಸುತ್ತದೆ:

- **ಪರಿಶೀಲನೆಯಲ್ಲಿನ ಪ್ರತಿಯೊಂದು JSON-RPC ದೋಷವೂ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯುವಂತೆ ಮಾಡುತ್ತದೆ,** ಇವುಗಳನ್ನೂ ಒಳಗೊಂಡಂತೆ `-32601`,
  `-32602`, `-32000`, ಮತ್ತು ಅನುಮತಿ ದೋಷ `-32010`. stdio ಮೂಲಕ,
  ಆವೃತ್ತಿ ನಿಗದಿಪಡಿಸದ ಕ್ಲೈಂಟ್ ಕಳುಹಿಸುತ್ತದೆ `initialize` ಒಂದು `-32010`ನಂತರ. ಪ್ರಯೋಗಾಲಯದ
  `ConnectAsync` ರ್ಯಾಪರ್ ಅದನ್ನು ತಡೆಯುತ್ತದೆ `initialize` ವೈರ್‌ಗೆ ತಲುಪುವ ಮೊದಲು.
- **HTTP 401 ಮತ್ತು 403 ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯುವುದಿಲ್ಲ.** ಅವು ಹೀಗೆ ಹೊರಹೊಮ್ಮುತ್ತವೆ
  `HttpRequestException`, ಮತ್ತು ಕೇವಲ `server/discover` ಮಾತ್ರ ಹೊರಹೋಗುತ್ತದೆ. ಖಾಲಿ
  HTTP 400 ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯುತ್ತದೆ.
- **ಪರಿಶೀಲನೆಯ ಸಮಯ ಮೀರಿದಾಗ ಕಳುಹಿಸುವುದು `notifications/cancelled`,** ನಂತರ `initialize`.
- **ನಿಗದಿತ ಆವೃತ್ತಿಯ ಕ್ಲೈಂಟ್ ಇನ್ನೂ ಪರಿಶೀಲಿಸುತ್ತದೆ,** ನಂತರ ಎಸೆಯುತ್ತದೆ `McpException` ಮೊದಲು
  `initialize`. ಒಂದು `-32010`ನಂತರವೂ, ಸಂದೇಶದಲ್ಲಿ ಸರ್ವರ್ "ಬಹುಶಃ
  initialize ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಅಗತ್ಯವಿದೆ" ಎಂದೇ ಹೇಳುತ್ತದೆ; ಆದ್ದರಿಂದ ನಿಜವಾದ ಕಾರಣಕ್ಕಾಗಿ ಟ್ರೇಸ್ ಪರಿಶೀಲಿಸಿ.
- **ಖಾಲಿ `{}` ಡಿಸ್ಕವರ್ ಫಲಿತಾಂಶವು ದೋಷ ಎಸೆಯುತ್ತದೆ `JsonException`** ಇಳಿಯುವ ಬದಲು
  ಹಳೆಯ ಆವೃತ್ತಿಗೆ.
- **ಕ್ಲೈಂಟ್ ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ `structuredContent` ಇದರ ವಿರುದ್ಧ `outputSchema`.**
  ಅದನ್ನು ನೀವೇ ಪರಿಶೀಲಿಸಿ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->