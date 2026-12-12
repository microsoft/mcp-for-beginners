# C# 마이그레이션 안내

> 이 강의는 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 안내를 사용해 C# MCP 피어를 2025-11-25 개정판에서
공식 C# SDK 2.4.1을 사용해 2026-07-28로 이동합니다. 여기서는 2.4.0에서 2.4.1로의
패치, 상태 비저장 HTTP, 검색 우선 클라이언트, 폐기 예정 API, 그리고
Tasks 확장 기능의 위치를 다룹니다.

## 라이브러리 선택

- **공식 SDK.** C# SDK 2.4.1과 .NET SDK 10.0.404 (런타임 10.0.15),
  을 대상으로 합니다 `net10.0`. C# 은
  [SDK 목록](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 의 Tier 1입니다. 2.4.1에는 호스팅, 종속성 주입, stdio가 포함됩니다.
  - `ModelContextProtocol.AspNetCore` 2.4.1에는 Streamable HTTP 서버가 포함됩니다
    (`WithHttpTransport` 과 `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1에서는 두 패키지 모두로 제공됩니다.
- **패키지 하나로 두 개정판 지원.** Java와 달리 별도의 "modern"
  패키지는 없습니다. 서버에서는 `ProtocolVersion` 을, 클라이언트에서는
  클라이언트 옵션을 사용해 개정판을 선택합니다.

## 2.4.0에서 2.4.1로

[버전 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
은 2026-12-04에 출시되었습니다. 프로토콜 변경이 아니라 직렬화 패치입니다. 변경 사항은
[비교 보기](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
를 참조하세요. 클라이언트의 검색이나 협상 코드는 건드리지 않습니다. 변경 사항은 다음 세 가지입니다.

- **주석이 있는 콘텐츠
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  2.4.0에서는 `annotations` 가 포함된 콘텐츠와 리소스 링크를 `icons`
  직렬화할 수 없었습니다. 클라이언트에는 `-32603` "오류가 발생했습니다."가 전달되었습니다. 2.4.1에서
  이 문제가 해결되었습니다.
- **Null 속성
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  이제 기본 직렬 변환기 옵션은 `null` 사용자 정의 속성을
  에 기록하고 `structuredContent` 클라이언트가 보내는 도구 인수에도 기록합니다. 프로토콜
  유형에서는 여전히 null 멤버를 생략합니다. 이제 Tasks 서버는 항상 `ttlMs`
  (`null` 무제한을 의미하며)2.4.0 Tasks 클라이언트는
  `"ttlMs": null`를 읽을 수 없습니다. Tasks 클라이언트를 먼저 업그레이드하거나 저장소에 유한한
  `DefaultTimeToLive`.
- **샘플링 미디어
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  샘플링된 이미지 및 오디오 데이터가 더 이상 base64로 두 번 인코딩되지 않습니다.

이 변경 사항은 강의 예제에서 수행하는 호출에 영향을 주지 않습니다. 모든 C# 예제는
으로 빌드되었고 `0 Warning(s)` 및 `0 Error(s)` 을 사용해 두
버전 모두에서 테스트를 통과했습니다. 계약 검사는
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) 두 가지
수정 사항을 입증합니다. 2.4.0에서는 예상한 이유로 실패합니다.

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## 서버: 상태 비저장 HTTP가 기본값

`HttpServerTransportOptions.SessionMode` 은 기본적으로
`HttpServerSessionMode.Stateless` 2026-07-28 기준 (SEP-2567). `Stateless` 은
에 대한 편의 속성입니다. `SessionMode`: `Stateless = true` 은
`HttpServerSessionMode.Stateless`을 선택합니다. 강의 예제에서는 의도가 분명하게 드러나도록 명시적으로 설정합니다.
의도는 다음과 같이 명확히 드러납니다.

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28 요청 | `initialize` 클라이언트 |
| --- | --- | --- |
| `Stateless` (기본값) | 요청별로 제공됩니다. 세션이 없습니다 `Mcp-Session-Id`; GET, DELETE 및 `/sse` 은 비활성화됩니다. | 세션이 없으며 각 요청은 독립적으로 처리됩니다. |
| `Stateful` | 은 거부되므로 `-32022`이중 경로 클라이언트는 하위 버전으로 전환합니다. | 세션을 가져옵니다. |
| `StatefulForInitializeClients` | 동일한 엔드포인트에서 요청별로 제공됩니다. | 세션을 가져옵니다. 이를 사용해 클라이언트를 점진적으로 마이그레이션하세요. |

상태 비저장 모드에서는 서버에서 클라이언트로 요청을 보낼 수 없습니다. 대신 다중 왕복
요청을 (`input_required`) 사용하세요. 자세한 내용은
[강의 18](../../18-multi-round-trip/README.md)을 참조하세요. 세션에서만 의미가 있는 옵션, 예를 들어
및 `IdleTimeout`, `MaxIdleSessionCount`는
`EventStreamStore`에서는 더 이상 사용되지 않습니다. `MCP9006`.

`McpServerOptions.ProtocolVersion` 은 서버가 허용하는 항목을 결정합니다.

- `null`: 다섯 개 개정판 모두. `initialize` 클라이언트는 요청한 버전을 받습니다
  또는 `2025-11-25`을 받습니다. 검색 클라이언트에는 `2026-07-28`.
- `"2026-07-28"`이 적용됩니다. 서버가 거부합니다 `initialize`.
- 이전 값: 서버는 요청별 메타데이터의 2026-07-28을 거부합니다.

## 클라이언트: 먼저 검색한 뒤 대체 방식 사용

`McpClientOptions.ProtocolVersion` 은 협상을 제어합니다.

- **`null` (기본값).** 클라이언트는 2026-07-28을 우선하며 다음을 사용해 탐색합니다
  `server/discover`. 탐색 중 오류가 발생하거나 시간이 초과되면
  `initialize` 핸드셰이크로 대체하고 서버가 제공하는 버전으로 하향 조정합니다.
- **`"2026-07-28"`.** 요청 버전이자 최소 버전입니다.
  클라이언트는 대체 버전을 사용하지 않고 대신 `McpException` 을 발생시킵니다. 모든
  요청에는 `io.modelcontextprotocol/protocolVersion` 이 포함됩니다 `_meta`.
- **예를 들어 이전 버전은 `"2025-11-25"`.** 클라이언트가 탐색을 건너뛰고
  을 사용합니다 `initialize`.

탐색은 기본적으로 5초 동안 대기합니다. 콜드 스타트 상태의 `DiscoverProbeTimeout`stdio 자식 프로세스(예:
)는 `dotnet` 바쁜 빌드 에이전트에서 DLL을 로드하느라 시간을 놓칠 수 있습니다.
그러면 고정 버전 클라이언트는 "서버가 요청된 프로토콜 버전
'2026-07-28'을 지원하지 않습니다"라는 오류를 발생시키고, 버전을 고정하지 않은 클라이언트는 조용히
`initialize`으로 대체합니다. 콜드 스타트 피어의 경우 시간 제한을 늘리세요.

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

이 문제는 2.4.1을 검증하는 동안 발생했습니다. 여러 테스트 모음을 동시에 실행하자
강의 17과 18의 stdio SDK 클라이언트 테스트가 해당 오류와 함께 실패했습니다. 단독으로 실행하면
두 테스트 모음 모두 두 번 연속 통과했습니다.

## 사용 중단 예정 API는 컴파일 시 경고를 표시합니다

Roots, sampling, logging은 진단 `MCP9005`을 공유합니다. 각 메시지는 다음과 같습니다.
"The <em>기능</em> 기능은 specification version 2026-07-28부터 사용이 중단되었으며
향후 버전에서 제거될 수 있습니다. 자세한 내용은 SEP-2577을 참조하세요."
영향을 받는 멤버는 다음과 같습니다.

- Roots: `McpClientHandlers.RootsHandler` 및 `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, 둘 다 `McpServer.SampleAsync`
  오버로드, `McpServer.AsSamplingChatClient`, 그리고
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

이 경고를 각각 마이그레이션 작업으로 처리하세요. 경고를 억제하는 대신
서버에서 클라이언트로 보내는 요청을 다중 왕복 요청으로 옮기세요. 반드시
이전 피어를 위해 호출을 유지해야 한다면, `MCP9005` 해당 호출에만 적용하세요. 그 밖에 찾아볼
사용 중단 API는 다음과 같습니다. `MCP9004` (레거시 SSE), `MCP9006` (세션 전용
HTTP 옵션)및 `MCP9007` (`AuthorizationRedirectDelegate`; 대신
`AuthorizationCallbackHandler`)을 사용하세요. 자세한 내용은
[진단 목록](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
을 참조하세요. 이 저장소의 C# 예제는 경고 없이 빌드되므로
이 API를 호출하지 않습니다.

## Tasks는 별도의 패키지입니다

Tasks 확장 기능은
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
으로 제공됩니다. 이 패키지의 종속성은 정확히 `ModelContextProtocol [2.4.1]`이므로 두 패키지를
함께 업그레이드하세요. 실험적 기능으로 표시되지는 않습니다.

- 서버: `WithTasks(store)` 를 알리고 `io.modelcontextprotocol/tasks` 및
  를 제공합니다 `tasks/get`, `tasks/update`, 그리고 `tasks/cancel`.
- 클라이언트: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, 및
  `CallToolWithPollingAsync`.

직접 해결해야 할 두 가지 누락 사항:

- `InMemoryMcpTaskStore` 은 작업을 호출자와 연결하지 않습니다.
- 은 `tasks/cancel` 저장소가
  요청을 거부하더라도 핸들러가 요청을 승인합니다. 취소를 거부하려면 저장소에서 예외를 발생시켜야 합니다.

의 [C# Tasks 예제](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
에는 선택적 활성화, 폴링, 취소, 각 작업을 호출자와 연결하는 저장소가 나와 있습니다.

## 실행

.NET SDK 10.0.404와 Python 3.13.17을 사용하세요. Python 테스트는
표준 라이브러리만 사용합니다. 각 코드 블록은 저장소 루트에서 시작합니다.

상태 비저장 코어
([강의 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

다중 왕복
([강의 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Module 03 스모크 테스트 및 SDK 계약 검사:
에 나열된 [.NET 테스트 가이드](../../tests/dotnet/README.md)일곱 프로젝트를 빌드한 다음 다음 명령을 실행하세요.

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

2.4.1에서 다음 결과를 예상합니다.

- **각 프로젝트에 대해:** `0 Warning(s)` 및 `0 Error(s)` 가 빌드됩니다.
- **강의 17 프로토콜 테스트:** `Ran 5 tests` 및 `OK`.
- **강의 17 트랜스크립트 테스트:** `Ran 1 test` 및 `OK`를 실행합니다. 테스트는 공통 와이어 트랜스크립트의
  아홉 단계를 모두 재생하며, 시작은
  `first-request-without-discovery` 이고 끝은 `missing-envelope`.
- **강의 18 프로토콜 테스트:** `Ran 5 tests` 및 `OK`.
- **스모크 테스트에서는:** 세 `PASS contract` 줄을 확인합니다. (프로토콜 고정, nullable
  구조화된 출력, 주석이 있는 콘텐츠)를 확인한 다음
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** 다섯 `PASS` 가지 검사를 실행합니다.
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

이 검사에서는 검색, 요청별 봉투와 버전 오류,
캐시 힌트, 호출자에 연결된 핸들, 다중 왕복 요청, Tasks
확장 기능을 다룹니다. 다루지 않는 항목은 `subscriptions/listen` 및 인증입니다.

## 이전 피어 테스트 실행

은 [C# 마이그레이션 자체 테스트](../solution/csharp/README.md) 로, 고정된
에 있는 Python 피어를 [`solution/python`](../solution/python/README.md) SDK
2.4.1과 함께 구동합니다. 와이어 통신을 기록하고 어떤 개정판이 실행되었는지 확인합니다. Python
3.10 이상이 필요합니다. `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

일곱 가지 `PASS` 검사를 예상하고, 그다음
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

실행 결과에서는 위에서 설명한 클라이언트 동작을 확인하고 이
안내에서 다루지 않은 세부 사항도 보여 줍니다.

- **탐색 중 발생한 모든 JSON-RPC 오류는 대체 방식으로 전환됩니다,** 여기에는 `-32601`,
  `-32602`, `-32000`및 권한 오류 `-32010`가 포함됩니다. stdio를 사용할 때
  버전을 고정하지 않은 클라이언트는 `initialize` 다음에 `-32010`을 보냅니다. 실습의
  `ConnectAsync` 래퍼는 해당 요청이 와이어에 도달하기 전에 `initialize` 이를 중단합니다.
- **HTTP 401 및 403에서는 대체 방식으로 전환하지 않습니다.** 오류가 그대로 전달되고
  `HttpRequestException`만 전송됩니다. 빈 `server/discover` HTTP 400에서는 대체 방식으로 전환됩니다.
  빈 HTTP 400에서는 대체 방식으로 전환됩니다.
- **탐색 시간이 초과되면 `notifications/cancelled`,** 을 보낸 다음 `initialize`.
- **버전을 고정한 클라이언트도 여전히 탐색을 시도하고,** 그다음 `McpException` 을 발생시킵니다.
  `initialize`전에 `-32010`오류가 발생한 후에도 메시지에는 서버가 "초기화 핸드셰이크가 필요한 것 같습니다"라고 표시되므로
  실제 원인은 추적 로그에서 확인하세요.
- **빈 `{}` 검색 결과에서는 `JsonException`** 대신 예외가 발생합니다.
  대체 방식으로 전환하지 않습니다.
- **클라이언트는 `structuredContent` 에 대해 유효성을 검사하지 않습니다. `outputSchema`.**
  직접 유효성을 검사하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->