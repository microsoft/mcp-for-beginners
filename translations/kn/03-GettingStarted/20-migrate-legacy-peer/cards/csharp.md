# C# ಸ್ಥಳಾಂತರ ಮಾರ್ಗದರ್ಶಿ

> ಈ ಪಾಠವು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಈ ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಬಳಸಿ C# MCP ಪೀರ್ ಅನ್ನು 2025-11-25 ಪರಿಷ್ಕರಣೆಯಿಂದ
ಅಧಿಕೃತ C ಬಳಸಿ 2026-07-28ಕ್ಕೆ# SDK 2.4.1ಕ್ಕೆ ಸ್ಥಳಾಂತರಿಸಿ. ಇದು 2.4.0ರಿಂದ 2.4.1ರವರೆಗಿನ
ಪ್ಯಾಚ್, ಸ್ಥಿತಿರಹಿತ HTTP, ಅನ್ವೇಷಣೆ-ಮೊದಲ ಕ್ಲೈಂಟ್‌ಗಳು, ಅಸಮ್ಮತಿಸಲಾದ APIಗಳು ಮತ್ತು
Tasks ವಿಸ್ತರಣೆ ಇರುವ ಸ್ಥಳವನ್ನು ಒಳಗೊಂಡಿದೆ.

## ಲೈಬ್ರರಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ

- **ಅಧಿಕೃತ SDK.** C ಬಳಸಿ# .NET SDK 10.0.404ನಲ್ಲಿನ SDK 2.4.1 (ರನ್‌ಟೈಮ್ 10.0.15),
  ಗುರಿಯಾಗಿಸಿ `net10.0`. C# ಇದು
  [SDK ಪಟ್ಟಿಯಲ್ಲಿ](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: ಹೋಸ್ಟಿಂಗ್, ಅವಲಂಬನೆ ಇಂಜೆಕ್ಷನ್ ಮತ್ತು stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable HTTP ಸರ್ವರ್‌ಗಳು
    (`WithHttpTransport` ಮತ್ತು `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 ಎರಡೂ ಪ್ಯಾಕೇಜ್‌ಗಳ ಮೂಲಕ ಲಭ್ಯವಾಗುತ್ತದೆ.
- **ಒಂದೇ ಪ್ಯಾಕೇಜ್, ಎರಡೂ ಪರಿಷ್ಕರಣೆಗಳು.** Javaಗಿಂತ ಭಿನ್ನವಾಗಿ, ಪ್ರತ್ಯೇಕ "ಆಧುನಿಕ"
  ಪ್ಯಾಕೇಜ್ ಇಲ್ಲ. ಇದರೊಂದಿಗೆ ಸರ್ವರ್‌ನಲ್ಲಿ ಪರಿಷ್ಕರಣೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ `ProtocolVersion` ಮತ್ತು
  ಕ್ಲೈಂಟ್ ಆಯ್ಕೆಗಳು.

## 2.4.0ರಿಂದ 2.4.1ಕ್ಕೆ

[ಆವೃತ್ತಿ 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
2026-12-04ರಂದು ಬಿಡುಗಡೆಯಾಯಿತು. ಇದು ಪ್ರೋಟೋಕಾಲ್ ಬದಲಾವಣೆಯಲ್ಲ, ಧಾರಾವಾಹೀಕರಣ ಪ್ಯಾಚ್. ಇದರ
[ಹೋಲಿಕೆ ವೀಕ್ಷಣೆ](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
ಕ್ಲೈಂಟ್‌ನ ಅನ್ವೇಷಣೆ ಅಥವಾ ಮಾತುಕತೆ ಕೋಡ್‌ಗೆ ತಾಗುವುದಿಲ್ಲ. ಮೂರು ಬದಲಾವಣೆಗಳು:

- **ಟಿಪ್ಪಣಿ ಹೊಂದಿರುವ ವಿಷಯ
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  2.4.0ನಲ್ಲಿ, `annotations` ಮತ್ತು ಸಂಪನ್ಮೂಲ ಲಿಂಕ್‌ಗಳನ್ನು ಹೊಂದಿರುವ ವಿಷಯ `icons`
  ಧಾರಾವಾಹೀಕರಿಸಲು ವಿಫಲವಾಯಿತು. ಕ್ಲೈಂಟ್‌ಗೆ `-32603` "An error occurred." ದೊರೆಯುತ್ತಿತ್ತು. 2.4.1
  ಇದನ್ನು ಸರಿಪಡಿಸುತ್ತದೆ.
- **ಶೂನ್ಯ ಗುಣಲಕ್ಷಣಗಳು
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  ಡೀಫಾಲ್ಟ್ ಸೀರಿಯಲೈಸರ್ ಆಯ್ಕೆಗಳು ಈಗ ಬರೆಯುತ್ತವೆ `null` ಬಳಕೆದಾರರು ವ್ಯಾಖ್ಯಾನಿಸಿದ ಗುಣಲಕ್ಷಣಗಳನ್ನು,
  ರಲ್ಲಿ `structuredContent` ಮತ್ತು ಕ್ಲೈಂಟ್‌ಗಳು ಕಳುಹಿಸುವ ಟೂಲ್ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳಲ್ಲಿಯೂ. ಪ್ರೋಟೋಕಾಲ್
  ಪ್ರಕಾರಗಳು ಇನ್ನೂ ಶೂನ್ಯ ಸದಸ್ಯಗಳನ್ನು ಹೊರತುಪಡಿಸುತ್ತವೆ. ಈಗ Tasks ಸರ್ವರ್ ಯಾವಾಗಲೂ ಬರೆಯುತ್ತದೆ `ttlMs`
  (`null` ಅಂದರೆ ಅನಿಯಮಿತ), ಮತ್ತು 2.4.0 Tasks ಕ್ಲೈಂಟ್‌ಗೆ ಇದನ್ನು ಓದಲು ಸಾಧ್ಯವಿಲ್ಲ
  `"ttlMs": null`. ಮೊದಲು Tasks ಕ್ಲೈಂಟ್‌ಗಳನ್ನು ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡಿ, ಇಲ್ಲವೇ ಸ್ಟೋರ್‌ಗೆ ಗರಿಷ್ಠ ಮಿತಿಯನ್ನು ನೀಡಿ
  `DefaultTimeToLive`.
- **ಸ್ಯಾಂಪ್ಲಿಂಗ್ ಮಾಧ್ಯಮ
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  ಸ್ಯಾಂಪ್ಲಿಂಗ್‌ನ ಚಿತ್ರ ಮತ್ತು ಆಡಿಯೊ ಡೇಟಾವನ್ನು ಇನ್ನು ಮುಂದೆ ಎರಡು ಬಾರಿ base64 ಎನ್‌ಕೋಡ್ ಮಾಡುವುದಿಲ್ಲ.

ಈ ಬದಲಾವಣೆಗಳಲ್ಲಿ ಯಾವುದೂ ಪಾಠದಲ್ಲಿನ ಮಾದರಿ ಕರೆಗಳ ಮೇಲೆ ಪರಿಣಾಮ ಬೀರುವುದಿಲ್ಲ. ಪ್ರತಿಯೊಂದು C# ಮಾದರಿಯನ್ನೂ
ಇದರೊಂದಿಗೆ ನಿರ್ಮಿಸಿ `0 Warning(s)` ಮತ್ತು `0 Error(s)` ಮತ್ತು ಎರಡೂ ಆವೃತ್ತಿಗಳಲ್ಲಿ ಅದರ ಪರೀಕ್ಷಾ ಸಮೂಹವನ್ನು ಯಶಸ್ವಿಯಾಗಿ ನಡೆಸಲಾಗಿದೆ. ಇದರಲ್ಲಿನ ಒಪ್ಪಂದ ಪರಿಶೀಲನೆಗಳು
ಎಂಬುದರಲ್ಲಿ
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) ಎರಡು
ಸರಿಪಡಿಸುವಿಕೆಗಳನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ. 2.4.0ನಲ್ಲಿ ಅವು ನಿರೀಕ್ಷಿತ ಕಾರಣಕ್ಕಾಗಿಯೇ ವಿಫಲವಾಗುತ್ತವೆ:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## ಸರ್ವರ್: ಸ್ಥಿತಿರಹಿತ HTTP ಡೀಫಾಲ್ಟ್ ಆಗಿದೆ

`HttpServerTransportOptions.SessionMode` ಡೀಫಾಲ್ಟ್ ಆಗಿ ಬಳಸುತ್ತದೆ
`HttpServerSessionMode.Stateless` 2026-07-28ರಂತೆ (SEP-2567). `Stateless` ಇದು
ಇದರ ಮೇಲಿರುವ ಅನುಕೂಲಕರ ಗುಣಲಕ್ಷಣ `SessionMode`: `Stateless = true` ಆಯ್ಕೆಮಾಡುತ್ತದೆ
`HttpServerSessionMode.Stateless`. ಉದ್ದೇಶ ಸ್ಪಷ್ಟವಾಗಲು ಪಾಠದ ಮಾದರಿಗಳು ಇದನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಹೊಂದಿಸುತ್ತವೆ:
ಉದ್ದೇಶ ಗೋಚರಿಸುತ್ತದೆ:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28ರ ವಿನಂತಿಗಳು | `initialize` ಕ್ಲೈಂಟ್‌ಗಳು |
| --- | --- | --- |
| `Stateless` (ಡೀಫಾಲ್ಟ್) | ಪ್ರತಿ ವಿನಂತಿಗೂ ಸೇವೆ ನೀಡಲಾಗುತ್ತದೆ. ಯಾವುದೇ `Mcp-Session-Id`ಇಲ್ಲ; GET, DELETE ಮತ್ತು `/sse` ನಿಷ್ಕ್ರಿಯವಾಗಿವೆ. | ಯಾವುದೇ ಸೆಷನ್ ಇಲ್ಲ; ಪ್ರತಿ ವಿನಂತಿಯೂ ಸ್ವತಂತ್ರವಾಗಿರುತ್ತದೆ. |
| `Stateful` | ಇದರೊಂದಿಗೆ ನಿರಾಕರಿಸಲಾಗುತ್ತದೆ `-32022`, ಆದ್ದರಿಂದ ಎರಡೂ ಮಾರ್ಗಗಳನ್ನು ಬೆಂಬಲಿಸುವ ಕ್ಲೈಂಟ್ ಹಳೆಯ ವಿಧಾನಕ್ಕೆ ಇಳಿಯುತ್ತದೆ. | ಸೆಷನ್ ಪಡೆಯಿರಿ. |
| `StatefulForInitializeClients` | ಅದೇ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ನಲ್ಲಿ ಪ್ರತಿ ವಿನಂತಿಗೂ ಸೇವೆ ನೀಡಲಾಗುತ್ತದೆ. | ಸೆಷನ್ ಪಡೆಯಿರಿ. ಕ್ಲೈಂಟ್‌ಗಳನ್ನು ಹಂತ ಹಂತವಾಗಿ ಸ್ಥಳಾಂತರಿಸಲು ಇದನ್ನು ಬಳಸಿ. |

ಸ್ಥಿತಿರಹಿತ ಮೋಡ್ ಸರ್ವರ್‌ನಿಂದ ಕ್ಲೈಂಟ್‌ಗೆ ವಿನಂತಿಗಳನ್ನು ಕಳುಹಿಸಲಾರದು. ಬದಲಿಗೆ ಬಹು-ಸುತ್ತಿನ
ವಿನಂತಿಗಳನ್ನು (`input_required`) ಬಳಸಿ; ನೋಡಿ
[ಪಾಠ 18](../../18-multi-round-trip/README.md). ಸೆಷನ್‌ಗಳಿದ್ದಾಗ ಮಾತ್ರ ಅರ್ಥಪೂರ್ಣವಾಗುವ ಆಯ್ಕೆಗಳು, ಉದಾಹರಣೆಗೆ
ಮತ್ತು `IdleTimeout`, `MaxIdleSessionCount`, ಹಾಗೂ
`EventStreamStore`, ಇವು `MCP9006`.

`McpServerOptions.ProtocolVersion` ಅಡಿಯಲ್ಲಿ ಬಳಕೆಯಲ್ಲಿಲ್ಲ. ಸರ್ವರ್ ಯಾವದನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ ಎಂಬುದನ್ನು ಇದು ನಿರ್ಧರಿಸುತ್ತದೆ:

- `null`: ಎಲ್ಲಾ ಐದು ಪರಿಷ್ಕರಣೆಗಳು. `initialize` ಕ್ಲೈಂಟ್‌ಗಳು ಕೇಳಿದ ಆವೃತ್ತಿಯನ್ನು ಪಡೆಯುತ್ತವೆ
  , ಇಲ್ಲವೇ `2025-11-25`. ಅನ್ವೇಷಣಾ ಕ್ಲೈಂಟ್‌ಗಳಿಗೆ ದೊರೆಯುತ್ತದೆ `2026-07-28`.
- `"2026-07-28"`: ಸರ್ವರ್ ತಿರಸ್ಕರಿಸುತ್ತದೆ `initialize`.
- ಹಿಂದಿನ ಆವೃತ್ತಿ: ಪ್ರತಿ ವಿನಂತಿಯ ಮೆಟಾಡೇಟಾದಲ್ಲಿ 2026-07-28 ಅನ್ನು ಸರ್ವರ್ ತಿರಸ್ಕರಿಸುತ್ತದೆ.

## ಕ್ಲೈಂಟ್: ಮೊದಲು ಅನ್ವೇಷಣೆ, ನಂತರ ಪರ್ಯಾಯ

`McpClientOptions.ProtocolVersion` ಮಾತುಕತೆಯನ್ನು ನಿಯಂತ್ರಿಸುತ್ತದೆ:

- **`null` (ಡೀಫಾಲ್ಟ್).** ಕ್ಲೈಂಟ್ 2026-07-28ಕ್ಕೆ ಆದ್ಯತೆ ನೀಡಿ, ಇದರ ಮೂಲಕ ಪರೀಕ್ಷಿಸುತ್ತದೆ
  `server/discover`. ಪರೀಕ್ಷೆ ದೋಷ ನೀಡಿದರೆ ಅಥವಾ ಕಾಲಮಿತಿ ಮೀರಿದರೆ, ಅದು ಇದಕ್ಕೆ ಹಿಂತಿರುಗುತ್ತದೆ
  `initialize` ಹ್ಯಾಂಡ್‌ಶೇಕ್‌ಗೆ ಮತ್ತು ಸರ್ವರ್ ನೀಡುವ ಆವೃತ್ತಿಗೆ ಇಳಿಯುತ್ತದೆ.
- **`"2026-07-28"`.** ಇದು ವಿನಂತಿಸಿದ ಆವೃತ್ತಿಯೂ ಹೌದು, ಕನಿಷ್ಠ ಆವೃತ್ತಿಯೂ ಹೌದು.
  ಕ್ಲೈಂಟ್ ಎಂದಿಗೂ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುವುದಿಲ್ಲ; ಬದಲಿಗೆ ಇದು ಉಂಟಾಗುತ್ತದೆ `McpException` . ಪ್ರತಿಯೊಂದು
  ವಿನಂತಿಯೂ ಇದನ್ನು ಹೊಂದಿರುತ್ತದೆ `io.modelcontextprotocol/protocolVersion` ರಲ್ಲಿ `_meta`.
- **ಹಿಂದಿನ ಆವೃತ್ತಿ, ಉದಾಹರಣೆಗೆ `"2025-11-25"`.** ಕ್ಲೈಂಟ್ ಪರೀಕ್ಷೆಯನ್ನು ಬಿಟ್ಟುಬಿಡುತ್ತದೆ
  ಮತ್ತು ಇದನ್ನು ಬಳಸುತ್ತದೆ `initialize`.

ಪರೀಕ್ಷೆಯು ಕಾಯುವ ಅವಧಿ `DiscoverProbeTimeout`, ಡೀಫಾಲ್ಟ್ ಆಗಿ 5 ಸೆಕೆಂಡ್‌ಗಳು. ಆರಂಭಿಕವಾಗಿ ಚಾಲನೆಯಾಗುವ
stdio ಚೈಲ್ಡ್, ಉದಾಹರಣೆಗೆ `dotnet` ಕಾರ್ಯನಿರತ ಬಿಲ್ಡ್ ಏಜೆಂಟ್‌ನಲ್ಲಿ DLL ಅನ್ನು ಲೋಡ್ ಮಾಡುವಾಗ, ಈ ಅವಧಿಯನ್ನು ಮೀರಬಹುದು
ಅದನ್ನು. ಆಗ ನಿರ್ದಿಷ್ಟ ಆವೃತ್ತಿಗೆ ಬದ್ಧವಾದ ಕ್ಲೈಂಟ್ "The server does not support the requested
protocol version '2026-07-28'" ಎಂದು ದೋಷ ನೀಡುತ್ತದೆ; ಆವೃತ್ತಿಗೆ ಬದ್ಧವಲ್ಲದ ಕ್ಲೈಂಟ್ ಮೌನವಾಗಿ ಹಿಂತಿರುಗುತ್ತದೆ
`initialize`. ಆರಂಭಿಕವಾಗಿ ಚಾಲನೆಯಾಗುವ ಪೀರ್‌ಗಳಿಗಾಗಿ ಕಾಲಮಿತಿಯನ್ನು ಹೆಚ್ಚಿಸಿ:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

2.4.1 ಅನ್ನು ಪರಿಶೀಲಿಸುವಾಗ ಇದು ಸಂಭವಿಸಿತು. ಒಂದೇ ಸಮಯದಲ್ಲಿ ಹಲವು ಪರೀಕ್ಷಾ ಸಮೂಹಗಳು ನಡೆಯುತ್ತಿದ್ದಾಗ,
17 ಮತ್ತು 18ನೇ ಪಾಠಗಳಲ್ಲಿನ stdio SDK ಕ್ಲೈಂಟ್ ಪರೀಕ್ಷೆಗಳು ಈ ದೋಷದೊಂದಿಗೆ ವಿಫಲವಾದವು. ಪ್ರತ್ಯೇಕವಾಗಿ ಚಲಾಯಿಸಿದಾಗ,
ಎರಡೂ ಪರೀಕ್ಷಾ ಸಮೂಹಗಳು ಎರಡು ಬಾರಿ ಯಶಸ್ವಿಯಾದವು.

## ಅಸಮ್ಮತಿಸಲಾದ APIಗಳು ಕಂಪೈಲ್ ಸಮಯದಲ್ಲಿ ಎಚ್ಚರಿಕೆ ನೀಡುತ್ತವೆ

Roots, sampling ಮತ್ತು logging ಒಂದೇ ಡಯಾಗ್ನೊಸ್ಟಿಕ್ ಅನ್ನು ಹಂಚಿಕೊಳ್ಳುತ್ತವೆ `MCP9005`. ಪ್ರತಿಯೊಂದು ಸಂದೇಶವೂ ಹೀಗಿರುತ್ತದೆ
"ಈ *ಸೌಲಭ್ಯವು* 2026-07-28ರ ನಿರ್ದಿಷ್ಟ ಆವೃತ್ತಿಯಿಂದ ಅಸಮ್ಮತಿಸಲಾಗಿದೆ
ಮತ್ತು ಭವಿಷ್ಯದ ಆವೃತ್ತಿಯಲ್ಲಿ ತೆಗೆದುಹಾಕಬಹುದು. ಹೆಚ್ಚಿನ ಮಾಹಿತಿಗಾಗಿ SEP-2577 ನೋಡಿ."
ಪರಿಣಾಮಕ್ಕೊಳಗಾದ ಸದಸ್ಯರು:

- Roots: `McpClientHandlers.RootsHandler` ಮತ್ತು `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, ಎರಡೂ `McpServer.SampleAsync`
  ಓವರ್‌ಲೋಡ್‌ಗಳು, `McpServer.AsSamplingChatClient`, ಮತ್ತು
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

ಪ್ರತಿಯೊಂದು ಎಚ್ಚರಿಕೆಯನ್ನೂ ಸ್ಥಳಾಂತರ ಕಾರ್ಯವೆಂದು ಪರಿಗಣಿಸಿ. ಎಚ್ಚರಿಕೆಯನ್ನು ಮರೆಮಾಡುವ ಬದಲು ಸರ್ವರ್‌ನಿಂದ ಕ್ಲೈಂಟ್‌ಗೆ ಕಳುಹಿಸುವ ವಿನಂತಿಗಳನ್ನು
ಬಹು-ಸುತ್ತಿನ ವಿನಂತಿಗಳಿಗೆ ಬದಲಾಯಿಸಿ. ನೀವು ಕಡ್ಡಾಯವಾಗಿ
ಹಳೆಯ ಪೀರ್‌ಗಳಿಗಾಗಿ ಕರೆಯನ್ನು ಉಳಿಸಬೇಕಾದರೆ, ಆ ಕರೆಯ ಸುತ್ತ ಮಾತ್ರ `MCP9005` ಅನ್ನು ನಿಗ್ರಹಿಸಿ. ಗಮನಿಸಬೇಕಾದ ಇತರ
ಬಳಕೆಯಲ್ಲಿಲ್ಲದ APIಗಳು: `MCP9004` (ಪಾರಂಪರಿಕ SSE), `MCP9006` (ಸೆಷನ್-ಮಾತ್ರ
HTTP ಆಯ್ಕೆಗಳು), ಮತ್ತು `MCP9007` (`AuthorizationRedirectDelegate`; ಬಳಸಿ
`AuthorizationCallbackHandler`). ನೋಡಿ
[ಡಯಾಗ್ನೊಸ್ಟಿಕ್‌ಗಳ ಪಟ್ಟಿ](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
ಈ ಭಂಡಾರದಲ್ಲಿನ C# ಮಾದರಿಗಳನ್ನು ಯಾವುದೇ ಎಚ್ಚರಿಕೆಗಳಿಲ್ಲದೆ ನಿರ್ಮಿಸಲಾಗುತ್ತದೆ, ಆದ್ದರಿಂದ ಅವುಗಳಲ್ಲಿ ಯಾವುದೂ
ಈ APIಗಳನ್ನು ಕರೆಯುವುದಿಲ್ಲ.

## Tasks ಪ್ರತ್ಯೇಕ ಪ್ಯಾಕೇಜ್ ಆಗಿದೆ

Tasks ವಿಸ್ತರಣೆಯನ್ನು ಹೀಗೆ ಬಿಡುಗಡೆ ಮಾಡಲಾಗುತ್ತದೆ
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
ಇದರ ಪ್ಯಾಕೇಜ್ ನಿಖರವಾಗಿ ಇದನ್ನೇ ಅವಲಂಬಿಸಿದೆ `ModelContextProtocol [2.4.1]`, ಆದ್ದರಿಂದ ಎರಡನ್ನೂ
ಒಟ್ಟಿಗೆ ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡಿ. ಇದನ್ನು ಪ್ರಾಯೋಗಿಕ ಎಂದು ಗುರುತಿಸಿಲ್ಲ.

- ಸರ್ವರ್: `WithTasks(store)` ಇದನ್ನು ಜಾಹೀರಾತು ಮಾಡುತ್ತದೆ `io.modelcontextprotocol/tasks` ಮತ್ತು
  ಸೇವೆ ನೀಡುತ್ತದೆ `tasks/get`, `tasks/update`, ಮತ್ತು `tasks/cancel`.
- ಕ್ಲೈಂಟ್: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, ಮತ್ತು
  `CallToolWithPollingAsync`.

ನೀವೇ ಸರಿಪಡಿಸಬೇಕಾದ ಎರಡು ಕೊರತೆಗಳು:

- `InMemoryMcpTaskStore` ಕಾರ್ಯವನ್ನು ಅದನ್ನು ಕರೆಯುವವರಿಗೆ ಜೋಡಿಸುವುದಿಲ್ಲ.
- ಈ `tasks/cancel` ಹ್ಯಾಂಡ್ಲರ್, ಸ್ಟೋರ್
  ನಿರಾಕರಿಸಿದರೂ ವಿನಂತಿಯನ್ನು ಒಪ್ಪಿಕೊಳ್ಳುತ್ತದೆ. ರದ್ದತಿಯನ್ನು ನಿರಾಕರಿಸಲು ಸ್ಟೋರ್ ದೋಷ ಎಸೆಯಬೇಕು.

ಈ [C# Tasks ಮಾದರಿ](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
ಆಯ್ಕೆಯಿಂದ ಸಕ್ರಿಯಗೊಳಿಸುವಿಕೆ, ಪೋಲಿಂಗ್, ರದ್ದುಪಡಿಸುವಿಕೆ ಮತ್ತು ಪ್ರತಿಯೊಂದು ಕಾರ್ಯವನ್ನು ಅದನ್ನು ಕರೆಯುವವರಿಗೆ ಜೋಡಿಸುವ ಸ್ಟೋರ್ ಅನ್ನು ತೋರಿಸುತ್ತದೆ.

## ಇದನ್ನು ಚಲಾಯಿಸಿ

.NET SDK 10.0.404 ಮತ್ತು Python 3.13.17 ಬಳಸಿ. Python ಪರೀಕ್ಷೆಗಳು
ಪ್ರಮಾಣಿತ ಲೈಬ್ರರಿಯನ್ನು ಮಾತ್ರ ಬಳಸುತ್ತವೆ. ಪ್ರತಿಯೊಂದು ಕೋಡ್ ಬ್ಲಾಕ್ ರೆಪೊಸಿಟರಿಯ ಮೂಲದಿಂದ ಪ್ರಾರಂಭವಾಗುತ್ತದೆ.

ಸ್ಥಿತಿರಹಿತ ಕೋರ್
([ಪಾಠ 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

ಬಹು-ಸುತ್ತಿನ
([ಪಾಠ 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Module 03 ಸ್ಮೋಕ್ ಪರೀಕ್ಷೆಗಳು ಮತ್ತು SDK ಒಪ್ಪಂದ ಪರಿಶೀಲನೆಗಳು: ಪಟ್ಟಿ ಮಾಡಿರುವ ಏಳು ಪ್ರಾಜೆಕ್ಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಿ
ಇದರಲ್ಲಿರುವ [.NET ಪರೀಕ್ಷಾ ಮಾರ್ಗದರ್ಶಿ](../../tests/dotnet/README.md), ನಂತರ ಚಲಾಯಿಸಿ:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

2.4.1ನಲ್ಲಿ ಈ ಫಲಿತಾಂಶಗಳನ್ನು ನಿರೀಕ್ಷಿಸಿ:

- **ನಿರ್ಮಾಣವಾಗುತ್ತದೆ:** `0 Warning(s)` ಮತ್ತು `0 Error(s)` ಪ್ರತಿಯೊಂದು ಪ್ರಾಜೆಕ್ಟ್‌ಗೂ.
- **ಪಾಠ 17ರ ಪ್ರೋಟೋಕಾಲ್ ಪರೀಕ್ಷೆ:** `Ran 5 tests` ಮತ್ತು `OK`.
- **ಪಾಠ 17ರ ಸಂಭಾಷಣೆ ಪಠ್ಯ ಪರೀಕ್ಷೆ:** `Ran 1 test` ಮತ್ತು `OK`. ಪರೀಕ್ಷೆಯು ಹಂಚಿಕೊಂಡ ವೈರ್ ಸಂಭಾಷಣೆಯ ಎಲ್ಲಾ
  ಒಂಬತ್ತು ಹಂತಗಳನ್ನು ಮರುಚಲಾಯಿಸುತ್ತದೆ; ಇದರಲ್ಲಿ
  `first-request-without-discovery` ರಿಂದ `missing-envelope`.
- **ಪಾಠ 18ರ ಪ್ರೋಟೋಕಾಲ್ ಪರೀಕ್ಷೆ:** `Ran 5 tests` ಮತ್ತು `OK`.
- **ಸ್ಮೋಕ್ ಪರೀಕ್ಷೆಗಳು:** ಮೂರು `PASS contract` ಸಾಲುಗಳು (ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿ ನಿಗದಿ, ಶೂನ್ಯವಾಗಬಹುದಾದ
  ರಚನಾತ್ಮಕ ಔಟ್‌ಪುಟ್ ಮತ್ತು ಟಿಪ್ಪಣಿ ಹೊಂದಿರುವ ವಿಷಯ), ನಂತರ
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** ಐದು `PASS` ಪರಿಶೀಲನೆಗಳು, ನಂತರ
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

ಈ ಪರಿಶೀಲನೆಗಳು ಅನ್ವೇಷಣೆ, ಪ್ರತಿ ವಿನಂತಿಯ ಎನ್‌ವೆಲಪ್ ಮತ್ತು ಆವೃತ್ತಿ ದೋಷಗಳು,
ಕ್ಯಾಶ್ ಸುಳಿವುಗಳು, ಕರೆಗಾರನಿಗೆ ಬದ್ಧವಾದ ಹ್ಯಾಂಡಲ್‌ಗಳು, ಬಹು-ಸುತ್ತಿನ ವಿನಂತಿಗಳು ಮತ್ತು Tasks
ವಿಸ್ತರಣೆಯನ್ನು ಒಳಗೊಂಡಿವೆ. ಇವು `subscriptions/listen` ಅಥವಾ ದೃಢೀಕರಣವನ್ನು ಒಳಗೊಂಡಿಲ್ಲ.

## ಹಳೆಯ ಪೀರ್ ಪರೀಕ್ಷೆಯನ್ನು ಚಲಾಯಿಸಿ

ಈ [C# ಸ್ಥಳಾಂತರ ಸ್ವಯಂ-ಪರೀಕ್ಷೆ](../solution/csharp/README.md) ಸ್ಥಿರಗೊಳಿಸಿದ
Python ಪೀರ್‌ಗಳನ್ನು [`solution/python`](../solution/python/README.md) ನಲ್ಲಿ SDK
2.4.1ನೊಂದಿಗೆ ಚಲಾಯಿಸುತ್ತದೆ. ಇದು ವೈರ್ ಸಂವಹನವನ್ನು ದಾಖಲಿಸಿ, ಯಾವ ಪರಿಷ್ಕರಣೆ ಬಳಸಲ್ಪಟ್ಟಿತು ಎಂಬುದನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ. ನಿಮ್ಮ
ನಲ್ಲಿ Python 3.10 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ ಅಗತ್ಯವಿದೆ `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

ಏಳು `PASS` ಪರಿಶೀಲನೆಗಳನ್ನು ನಿರೀಕ್ಷಿಸಿ, ನಂತರ
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

ಈ ಚಾಲನೆಯು ಮೇಲೆ ವಿವರಿಸಿದ ಕ್ಲೈಂಟ್ ನಡವಳಿಕೆಯನ್ನು ದೃಢಪಡಿಸುತ್ತದೆ ಮತ್ತು ಈ
ಮಾರ್ಗದರ್ಶಿಯಲ್ಲಿ ಬೇರೆಡೆ ಇಲ್ಲದ ವಿವರಗಳನ್ನು ತೋರಿಸುತ್ತದೆ:

- **ಪರೀಕ್ಷೆಯಲ್ಲಿನ ಪ್ರತಿಯೊಂದು JSON-RPC ದೋಷವೂ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುವಂತೆ ಮಾಡುತ್ತದೆ,** ಇದೂ ಸೇರಿದಂತೆ `-32601`,
  `-32602`, `-32000`, ಮತ್ತು ಅನುಮತಿ ದೋಷವೂ `-32010`. stdio ಮೂಲಕ,
  ಆವೃತ್ತಿಗೆ ಬದ್ಧವಲ್ಲದ ಕ್ಲೈಂಟ್ ಕಳುಹಿಸುತ್ತದೆ `initialize` ಇದರ ನಂತರ `-32010`. ಲ್ಯಾಬ್‌ನ
  `ConnectAsync` ರ್ಯಾಪರ್ ಅದನ್ನು `initialize` ವೈರ್‌ಗೆ ತಲುಪುವ ಮೊದಲು ನಿಲ್ಲಿಸುತ್ತದೆ.
- **HTTP 401 ಮತ್ತು 403 ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುವುದಿಲ್ಲ.** ಅವು ಹೀಗೆ ಹೊರಹೊಮ್ಮುತ್ತವೆ
  `HttpRequestException`, ಮತ್ತು ಕೇವಲ `server/discover` ಮಾತ್ರ ಹೊರಹೋಗುತ್ತದೆ. ಖಾಲಿ
  HTTP 400 ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುತ್ತದೆ.
- **ಪರೀಕ್ಷೆಯ ಕಾಲಮಿತಿ ಮೀರಿದರೆ ಕಳುಹಿಸುತ್ತದೆ `notifications/cancelled`,** ನಂತರ `initialize`.
- **ನಿರ್ದಿಷ್ಟ ಆವೃತ್ತಿಗೆ ಬದ್ಧವಾದ ಕ್ಲೈಂಟ್ ಇನ್ನೂ ಪರೀಕ್ಷಿಸುತ್ತದೆ,** ನಂತರ ದೋಷ ಎಸೆಯುತ್ತದೆ `McpException` ಇದಕ್ಕೂ ಮೊದಲು
  `initialize`. ಒಂದು `-32010`ನಂತರ, ಸಂದೇಶವು ಇನ್ನೂ ಸರ್ವರ್ "ಇದಕ್ಕೆ ಅಗತ್ಯವಿರುವಂತೆ ಕಾಣುತ್ತದೆ
  initialize ಹ್ಯಾಂಡ್‌ಶೇಕ್" ಎಂದು ಹೇಳುತ್ತದೆ; ಆದ್ದರಿಂದ ನಿಜವಾದ ಕಾರಣಕ್ಕಾಗಿ ಟ್ರೇಸ್ ಪರಿಶೀಲಿಸಿ.
- **ಖಾಲಿ `{}` ಅನ್ವೇಷಣಾ ಫಲಿತಾಂಶ ಇದ್ದರೆ ದೋಷ ಎಸೆಯುತ್ತದೆ `JsonException`** ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುವ
  ಬದಲು.
- **ಕ್ಲೈಂಟ್ ಇದನ್ನು ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ `structuredContent` ಇದಕ್ಕೆ ವಿರುದ್ಧವಾಗಿ `outputSchema`.**
  ನೀವೇ ಅದನ್ನು ಪರಿಶೀಲಿಸಿ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->