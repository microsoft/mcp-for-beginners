# 11월 피어를 C로 마이그레이션하기# SDK

> 이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

동일하게 고정된 구형 및 신형 MCP 피어를
[Python 솔루션](../python/README.md) 과 동일하게# SDK를 사용해
`ModelContextProtocol` 2.4.1로 실행하고, 와이어에서 어떤 버전이 실행됐는지 확인합니다. 먼저
강의 [개요](../../README.md) 및 [C# 카드](../../cards/csharp.md)
를 읽어 보세요.

자가 테스트는 C에 대해# Python 테스트가 답하는 것과 같은 질문에 답합니다
즉 다음과 같습니다.

- 클라이언트가 핸드셰이크 없이 2026-07-28에 도달하는가 `initialize` ?
- 허용한 경우에만 2025-11-25로 대체되는가?
- 조용한 다운그레이드가 명확한 오류로 실패하는가?
- "지원되지 않음"과 "실패"를 구분하는가?

## 사전 요구 사항

- **..NET SDK 10.0.404.** 프로젝트의 대상은 `net10.0`.
- **Python 3.10 이상** 을 `PATH` 사용하는 경우 `python`로 설정합니다. CI에서는 3.13.17을 사용합니다. 피어는 Python 표준 라이브러리만 사용하므로 pip로 설치할 것이 없습니다. 다른 인터프리터를 사용하려면 환경 변수를 설정하세요. 예를 들면
  pip로 설치할 것이 없습니다
  환경 `PYTHON` 변수를 설정하세요
  예를 들면 `$env:PYTHON = "py"`.

유일한 NuGet 패키지는 `ModelContextProtocol` 2.4.1입니다. 이후 `dotnet restore`,
자가 테스트에는 네트워크가 필요하지 않습니다. 모든 피어는 로컬 컴퓨터에서 실행되며 HTTP
피어는 `127.0.0.1`.

## 이 폴더의 구성

| 파일 | 역할 |
| --- | --- |
| `MigrationLab.csproj` | 콘솔 앱. 경고를 오류로 처리합니다. |
| `Program.cs` | 진입점. 자가 테스트를 실행합니다. `--trace-dir <folder>` 또한 시나리오마다 JSON Lines 추적 파일 하나를 기록합니다. |
| `SelfTest.cs` | 7개의 검사. 각 검사에 대해 `PASS` 또는 `FAIL` 를 출력하며, 검사 하나라도 실패하면 종료 코드 1을 반환합니다. |
| `LabPolicy.cs` | SDK 위에 적용되는 랩의 규칙: `ProveRevision`, `RequireModern` 추적 가드, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`그리고 작은 `outputSchema` 검사기. |
| `Wire.cs` | 기록기와 피어 실행기. |

피어 파일은 복사하지 않습니다. 자가 테스트는 고정된 피어를
[`../python`](../python/README.md) 에서 시작하므로 `python`모든 언어가
동일한 바이트를 주고받습니다:

| 피어 | 용도 |
| --- | --- |
| `auth_error_peer.py` | 최신 피어: 엄격한 2026-07-28 서버. 이것이 있으면 `WEATHER_TOKEN=let-me-in`, `get_forecast` 작동합니다. 없으면 호출은 `-32010`. `--guard-discover` 로 실패합니다. |
| `legacy_peer.py` | 고정된 2025-11-25 서버. `--discover-error` 응답 방식을 결정합니다 `server/discover`. |
| `broken_peer.py` | 응답하지 않는 종료된 피어 (`--mode silent`) 또는 JSON이 아닌 내용을 씁니다 (`--mode garbage`). |
| `http_peer.py` | 400, 401 또는 403으로 응답하는 고정된 2025-11-25 Streamable HTTP 서버 `server/discover` 상태 코드로 응답합니다 |

## 실행

저장소 루트에서 다음을 실행합니다:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

예상 출력입니다. 첫 번째 줄에는 컴퓨터의 전체 경로가 표시되며,
시간은 달라질 수 있습니다:

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

실행에는 약 10초가 걸리며, 대부분은 Python 프로세스를 시작하는 데 소요됩니다. 모든 대기 시간에는 제한이 있습니다.
조용한 피어는 0.5초 프로브 시간 초과, 종료된 피어는 6초 이내에 실패하며, 각 시나리오의 제한 시간은 30초입니다.
각 시나리오에는 30초의 제한 시간이 적용됩니다.

와이어 추적을 보관하려면 폴더를 전달합니다:

```powershell
dotnet run --no-build -- --trace-dir traces
```

각 파일에는 메시지별로 JSON 객체 하나가 들어 있으며, 여기에는 `seq`, `dir`
(`client->server` 또는 `server->client`)가 포함됩니다. HTTP 시나리오에서는 HTTP 상태 코드가 기록되고,
및 JSON-RPC `message`가 포함됩니다. C# 추적 파일은 커밋되지 않습니다. 실행할 때마다
같은 사실을 확인합니다. 작업이 끝나면 폴더를 삭제하세요.

## 와이어 기록 방식

SDK는 와이어 로그를 제공하지 않으므로, 랩은 클라이언트 아래 계층에서 이를 기록합니다:

- **stdio.** `RecordingClientTransport` 를 래핑합니다 `StdioClientTransport`. 이는
  모든 `JsonRpcMessage` 클라이언트가 보내는 내용과 SDK가
  읽어들이는 모든 메시지를 기록합니다.
- **HTTP.** `RecordingHandler`의 경우, `DelegatingHandler` 에서 `HttpClient` 사용하는
  `HttpClientTransport` 각 요청 본문과 응답
  상태 및 본문을 기록합니다.

`ProveRevision` 그런 다음 이 메시지만으로 시대를 판별합니다. 성공한
`initialize` 요청은 레거시임을 입증합니다. 성공한 `server/discover`요청 뒤에
를 포함하는 요청만 이어지면 `io.modelcontextprotocol/protocolVersion` 으로 `_meta`,
최신 버전임을 입증합니다. 그 밖의 경우는 입증되지 않은 것으로 처리합니다.

최신 추적을 간략히 표시했습니다. 다음은 전송되지 `initialize` 않으며, 각 요청에는 버전이
포함됩니다:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

에 대한 대체 추적 `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## 각 검사가 입증하는 내용

의 규칙 **굵게 표시된** 내용은 사양에서 인용한 것입니다. ‘ <em>실무</em> ’로 표시된 행은 사양 요구 사항이 아니라 이
랩의 엔지니어링 선택 사항입니다.

| 검사 | 입증하는 내용 | 규칙 |
| --- | --- | --- |
| 1. 최신 피어, `initialize` | 가 없는 상태 `ProtocolVersion` 남아 있으면 `null`, 클라이언트는 `auth_error_peer.py`와 함께 2026-07-28을 협상합니다. 와이어는 정확히 `server/discover`, `tools/list`, `tools/call`입니다. 모든 요청은 버전을 포함하며 `_meta`. `structuredContent` 은 `outputSchema`와 일치하고 `RequireModern` 검사를 통과합니다. | 두 시대를 모두 지원하는 클라이언트는 **해야 합니다** 로 프로브를 보내야 하며 `server/discover` 다른 요청보다 먼저 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. 구형 피어로 대체 | `-32601`, `-32602`와 `-32000` 가 프로브에 대한 응답으로 각각 반환되면 `initialize`. `NegotiatedProtocolVersion` 은 `2025-11-25`, `get_forecast` 계속 작동하고, `ProveRevision` 레거시라고 보고하며 `RequireModern` 예외를 던집니다 `SilentDowngradeException`가 비어 있으면 `{}` 을 던지고 `JsonException` 를 전송하지 않습니다 `initialize`. | 대체 방식은 **해서는 안 됩니다** 하나의 특정 오류 코드에 종속되어서는 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. 고정된 클라이언트는 다운그레이드를 거부 | 를 사용하면 `ProtocolVersion = "2026-07-28"`클라이언트는 `McpException` ("요청된 프로토콜 버전 '2026-07-28'을 지원하지 않습니다") 를 프로브 후, `initialize`보다 먼저 던집니다. 와이어에는 `server/discover`만 남으며, 입증되지 않은 상태입니다. | 최신 전용 클라이언트는 **해야 합니다** 먼저 프로브하여 결정적으로 실패하고 "사용자에게 실행 가능한 오류를 표시"해야 합니다 ([버전 관리](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. 조용한 피어와 종료된 피어에는 제한 시간이 적용 | 프로브를 무시하는 피어는 `notifications/cancelled` 0.5초 `DiscoverProbeTimeout`후 시간 초과되고, 이어서 `initialize`가 실행되며, 2025-11-25로 마무리됩니다. 고정된 클라이언트에서는 동일한 피어가 `McpException`로 실패합니다. 조용히 있거나 임의의 데이터를 쓰는 종료된 피어는 `TimeoutException` 6초 이내에 실패하며 추적은 입증되지 않은 상태로 남습니다. | 레거시 서버는 "구현에 따라 정의되는 오류를 반환하며 (흔히 `-32601` 를 반환하거나 `-32602`) 아예 응답하지 않습니다" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))입니다. 6초 제한은 <em>실무</em>. |
| 5. 인증은 시대를 선택하지 않음 | HTTP에서 프로브에 대한 401 및 403은 `HttpRequestException`를 던지며, `server/discover` 만 전송됩니다. 빈 400 응답은 2025-11-25로 대체되며, 고정된 클라이언트는 이를 거부합니다. stdio에서 SDK는 `-32010` 프로브에 다음을 전송하여 응답합니다 `initialize`. `LabPolicy.ConnectAsync` 이는 `initialize` 와이어에 도달하기 전에 차단하며, 여전히 `-32601` 피어가 대체되도록 허용합니다. | 두 시대를 지원하는 클라이언트는 **할 수 있습니다** 최신 요청을 먼저 시도하고, `400 Bad Request` 오류가 발생하면 **해야 합니다** 본문을 검사해야 합니다 ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))입니다. 401 및 403은 [권한 부여](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)에서 비롯되며 버전 관리와는 관련이 없습니다. 다음 이후에 대체를 거부하는 것은 `-32010` 입니다 <em>실무</em>: 이며, 이는 사양의 문언에서 의도적으로 벗어난 이 랩의 동작입니다. |
| 6. 지원되지 않음은 실패와 다름 | 구형 피어에서는 `resources` 가 지원되지 않는 상태입니다. 이는 `ServerCapabilities.Resources` 이기 때문이며 `null`가 전송되지 않습니다. `resources/list` 도 전송되지 않습니다. `get_alerts` 는 지원되지 않는 상태입니다. 이는 `tools/list` 에 포함되지 않기 때문이며 `tools/call` 도 전송되지 않습니다. 토큰 없이 호출하면 `get_forecast` 로 실패하며 `-32010`클라이언트는 2026-07-28을 유지하고 `initialize`. | *가 없습니다.* 실무 |
| 지원되지 않음은 다른 경로를 선택하라는 뜻입니다. 실패는 원인을 조사하라는 뜻입니다. | 7. 출력 스키마 부정 사례 `--bad-output`를 사용하면 두 피어 모두 `"temperature_c": "warm"` 를 반환하며 `conditions`. `CallToolAsync` 는 두 시대 모두에서 오류 없이 해당 결과를 반환합니다. `TryToolAsync` 는 결과를 `outputSchema` 와 대조해 확인하고 `failed`. | 를 보고합니다 <strong>서버는</strong> 출력 스키마에 부합하는 구조화된 결과를 반환해야 하며, 클라이언트는 **해야 합니다** 이를 검증해야 합니다 ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

각 검사는 올바른 이유로 실패합니다. 에서 권한 검사와
`RefusePermissionDowngrade` 스키마 검사를 비활성화했을 때 5번과 7번 검사가
실패했고 실행은 종료 코드 1로 끝났습니다:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1의 동작

이러한 동작은 위 실행 결과와
[`McpClientImpl.cs` v2.4.1의](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
에서 확인했습니다. 자가 테스트는 각 동작을 검증하므로 SDK 변경으로 동작이 달라지면
실행이 실패합니다.

- **프로브에서 발생한 모든 JSON-RPC 오류는 대체를 유발합니다,** 단, `-32020`, `-32021`,
  및 `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  는 예외입니다. 여기에는 `-32010`도 포함됩니다. SDK는 권한 오류를 특별 취급하지
  않으므로 랩에서 `ConnectAsync`.
- **HTTP 400 및 404는 대체됩니다. 다른 상태 코드는 대체되지 않습니다**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 또는 403은 `HttpRequestException`로 표시되므로 HTTP에서는 SDK가
  이미 권한 오류를 시대 오류로 오인해 읽지 않습니다.
- **프로브 시간 초과는 대체를 유발합니다**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  클라이언트는 프로브에 대해 `notifications/cancelled` 도 전송합니다.
- **고정된 클라이언트도 여전히 프로브한,** 다음 `McpException` 를 던집니다
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  메시지는 서버가 "initialize 핸드셰이크를 요구하는 것으로 보인다"고 설명합니다.
  프로브가 `-32010`로 거부된 경우에도 마찬가지입니다. 추적을 확인해
  실제 원인을 찾으세요.
- **빈 discover 결과는 대체 신호가 아닙니다.** `{}` 를 던집니다
  `JsonException` 필수 `DiscoverResult` 항목이 없기 때문입니다.
  강의의 stdio 표에서는 "다음이 아닌 결과 `DiscoverResult`"를
  레거시로 처리하며 Python 랩은 대체합니다. C# 클라이언트는 대신 명확한 오류를 발생시킵니다.
- **클라이언트는 검증하지 않습니다 `structuredContent`.** `CallToolAsync`
  다음 내용을 반환하면 `outputSchema` 오류가 발생하지 않습니다. 직접 검증하세요
  와 마찬가지로 `TryToolAsync` 합니다.
- **stdio 리더는 JSON이 아닌 줄을 버립니다**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  쓰레기 데이터를 쓰는 피어는 아무 응답도 하지 않는 피어와 구별되지 않으며, 기록기는
  파서 위에 있기 때문에 그런 줄을 볼 수 없습니다.

`SchemaCheck` 에서 `LabPolicy.cs` 실험실의 스키마에서 사용하는 키워드만 다룹니다:
`type`, `enum`, `required`, `properties`, `items`, 그리고 `false` 스키마
프로덕션에서는 완전한 JSON Schema 2020-12 검증기를 사용하세요.

## 검증되지 않음

이러한 사례는 테스트되지 않았으므로, 이 README에서는 다음 내용을 넘어서는 주장을 하지 않습니다:
SDK 소스에 명시된 내용:

- **`-32022` 서로 일치하는 버전이 있거나, 서로 일치하는 버전이 없는 경우.** 고정된
  피어는 최신 버전 하나만 지원하므로 SDK의
  재시도 경로를 촉발할 수 없습니다
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` 그리고 `-32021` 프로브에서.** 어떤 고정 피어도 이를 전송하지 않습니다. 소스는
  대체 처리 없이 둘 다 다시 예외를 발생시킵니다
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, 리디렉션 및 HTTP 시간 초과.** `http_peer.py` 만
  400, 401, 403으로 응답합니다.
- **Linux 및 macOS.** 자체 테스트는 Windows에서만 통과했습니다. CI에서는 이를
  `ubuntu-24.04`에서 실행하지만, 이 프로젝트에서는 아직 확인되지 않았습니다.
- **콜드 스타트.** 응답하는 피어에는 10초짜리
  `DiscoverProbeTimeout`이 적용되며, [C# 카드](../../cards/csharp.md) 에서 권장합니다.
  부하가 걸린 빌드 에이전트에서 자체 테스트를 측정한 적은 없습니다.
- **OAuth 및 `subscriptions/listen`.** 실험실에서는 둘 다 다루지 않습니다.

다음으로 돌아가기: [강의 개요](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->