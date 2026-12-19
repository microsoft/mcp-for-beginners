# C# 마이그레이션 카드

> 이 레슨은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 카드를 사용해 C# MCP 피어를 2025-11-25 개정판에서
공식 C SDK# 2.4.1을 사용하는 2026-07-28로 이동합니다. 2.4.0에서 2.4.1로의
패치, 상태 비저장 HTTP, 탐색 우선 클라이언트, 더 이상 사용되지 않는 API, 그리고
Tasks 확장 기능이 있는 위치를 다룹니다.

## 라이브러리 선택

- **공식 SDK.** C# SDK 2.4.1과 .NET SDK 10.0.404 사용 (런타임 10.0.15),
  대상으로 `net10.0`. C# 은
  [SDK 목록](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: 호스팅, 종속성 주입, stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable HTTP 서버
    (`WithHttpTransport` 및 `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1은 두 패키지 모두에 포함되어 있습니다.
- **하나의 패키지, 두 개정판.** Java와 달리 별도의 "modern"
  패키지는 없습니다. 서버에서 `ProtocolVersion` 을 사용하고
  클라이언트 옵션에서 개정판을 선택합니다.

## 2.4.0에서 2.4.1로

[버전 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
은 2026-12-04에 출시되었습니다. 프로토콜 변경이 아닌 직렬화 패치입니다. 이
[비교 보기](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
는 클라이언트의 탐색 또는 협상 코드를 건드리지 않습니다. 세 가지 변경 사항은 다음과 같습니다:

- **주석이 포함된 콘텐츠
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  2.4.0에서는 `annotations` 이 포함된 콘텐츠와 리소스 링크가 `icons`
  직렬화에 실패했습니다. 클라이언트에는 `-32603` "오류가 발생했습니다."가 표시되었습니다. 2.4.1에서
  이 문제가 수정되었습니다.
- **Null 속성
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  이제 기본 직렬 변환기 옵션은 `null` 사용자 정의 속성을
  에 `structuredContent` 그리고 클라이언트가 보내는 도구 인수에도 기록합니다. 프로토콜
  형식에서는 여전히 null 멤버를 생략합니다. 이제 Tasks 서버는 항상 기록하며, `ttlMs`
  (`null` 은 무제한을 의미합니다), 2.4.0 Tasks 클라이언트는
  `"ttlMs": null`을 읽을 수 없습니다. Tasks 클라이언트를 먼저 업그레이드하거나 저장소에 유한한 값을 지정하세요
  `DefaultTimeToLive`.
- **샘플링 미디어
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  샘플링 이미지 및 오디오 데이터가 더 이상 base64로 두 번 인코딩되지 않습니다.

이러한 변경 사항은 레슨에서 사용하는 호출에 영향을 주지 않습니다. 모든 C# 샘플은
로 빌드되었고 `0 Warning(s)` 및 `0 Error(s)` 을 사용해 두
버전 모두에서 테스트 모음을 통과했습니다. 계약 검사는
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) 두 가지
수정 사항을 입증합니다. 2.4.0에서는 예상한 이유로 실패합니다:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## 서버: 상태 비저장 HTTP가 기본값

`HttpServerTransportOptions.SessionMode` 은 기본적으로
`HttpServerSessionMode.Stateless` 2026-07-28부터 (SEP-2567). `Stateless` 은
의 편의 속성입니다 `SessionMode`: `Stateless = true` 을 선택합니다
`HttpServerSessionMode.Stateless`. 레슨의 샘플은 의도가 분명히 드러나도록 이를 명시적으로 설정합니다:
의도를 명확히 보여 줍니다:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28 요청 | `initialize` 클라이언트 |
| --- | --- | --- |
| `Stateless` (기본값) | 요청마다 처리됩니다. 없음 `Mcp-Session-Id`; GET, DELETE, 및 `/sse` 은 사용할 수 없습니다. | 세션이 없으며 각 요청은 독립적으로 처리됩니다. |
| `Stateful` | 거부되고 `-32022`이 반환되므로 이중 경로 클라이언트는 하위 호환 방식으로 전환합니다. | 세션을 가져옵니다. |
| `StatefulForInitializeClients` | 같은 엔드포인트에서 요청마다 처리됩니다. | 세션을 가져옵니다. 이 방식을 사용하면 클라이언트를 점진적으로 마이그레이션할 수 있습니다. |

상태 비저장 모드에서는 서버에서 클라이언트로 요청을 보낼 수 없습니다. 대신 다중 왕복
요청을 (`input_required`) 사용하세요. 자세한 내용은
[레슨 18](../../18-multi-round-trip/README.md)을 참조하세요. 세션이 있어야 의미가 있는 옵션, 예를 들어
와 `IdleTimeout`, `MaxIdleSessionCount`같은 옵션은
`EventStreamStore`에서 더 이상 사용되지 않습니다 `MCP9006`.

`McpServerOptions.ProtocolVersion` 은 서버가 허용하는 항목을 결정합니다:

- `null`: 다섯 개의 개정판 모두. `initialize` 클라이언트는 요청한 버전을 받거나
  그렇지 않으면 `2025-11-25`을 받습니다. 탐색 클라이언트는 `2026-07-28`.
- `"2026-07-28"`을 받습니다. 서버가 거부합니다 `initialize`.
- 이전 버전 값: 서버가 요청별 메타데이터에서 2026-07-28을 거부합니다.

## 클라이언트: 먼저 탐색한 다음 대체 버전 사용

`McpClientOptions.ProtocolVersion` 은 협상을 제어합니다:

- **`null` (기본값).** 클라이언트는 2026-07-28을 우선하고 다음을 사용해 탐색합니다
  `server/discover`. 탐색 중 오류가 발생하거나 시간 초과되면
  `initialize` 핸드셰이크로 대체하고 서버가 제공하는 버전으로 하위 호환 전환합니다.
- **`"2026-07-28"`.** 요청된 버전이자 최소 버전입니다.
  클라이언트는 대체 버전을 사용하지 않으며 대신 `McpException` 을 발생시킵니다. 모든
  요청에는 `io.modelcontextprotocol/protocolVersion` 이 포함됩니다 `_meta`.
- **예를 들어 이전 버전인 `"2025-11-25"`.** 클라이언트는 탐색을 건너뛰고
  을 사용합니다 `initialize`.

탐색 대기 시간은 `DiscoverProbeTimeout`이며 기본값은 5초입니다. 콜드 스타트
stdio 자식 프로세스(예: `dotnet` 바쁜 빌드 에이전트에서 DLL을 로드하는 경우)는
시간 내에 완료하지 못할 수 있습니다. 그러면 고정 버전 클라이언트는 "서버가 요청된 프로토콜 버전
'2026-07-28'을 지원하지 않습니다"라는 오류를 발생시키고, 버전을 고정하지 않은 클라이언트는 조용히
`initialize`으로 대체합니다. 콜드 스타트 피어의 경우 시간 제한을 늘리세요:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

이 문제는 2.4.1 검증 중에 발생했습니다. 여러 테스트 모음을 동시에 실행할 때
레슨 17 및 18의 stdio SDK 클라이언트 테스트에서 해당 오류가 발생했습니다. 단독으로 실행하면
두 테스트 모음 모두 두 번씩 통과했습니다.

## 더 이상 사용되지 않는 API는 컴파일 시 경고를 표시합니다

Roots, sampling, logging은 진단 `MCP9005`을 공유합니다. 각 메시지는 다음과 같습니다
" <em>기능은</em> 사양 버전 2026-07-28부터 더 이상 사용되지 않으며
향후 버전에서 제거될 수 있습니다. 자세한 내용은 SEP-2577을 참조하세요."
영향을 받는 멤버는 다음과 같습니다:

- Roots: `McpClientHandlers.RootsHandler` 및 `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, 둘 다 `McpServer.SampleAsync`
  오버로드, `McpServer.AsSamplingChatClient`및
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

이러한 경고를 억제하지 말고 각각 마이그레이션 작업으로 처리하세요. 서버에서 클라이언트로 보내는 요청은
경고를 억제하는 대신 다중 왕복 요청으로 전환하세요. 반드시
이전 피어를 위해 호출을 유지해야 한다면 해당 호출에만 `MCP9005` 을 적용하세요. 다른
더 이상 사용되지 않는 API도 찾아보세요: `MCP9004` (레거시 SSE), `MCP9006` (세션 전용
HTTP 옵션), 및 `MCP9007` (`AuthorizationRedirectDelegate`; 대신
`AuthorizationCallbackHandler`)을 사용하세요. 자세한 내용은
[진단 목록](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
이 C# 저장소의 샘플은 경고 없이 빌드되므로 해당 API를
호출하지 않습니다.

## Tasks는 별도 패키지입니다

Tasks 확장은 다음으로 배포됩니다
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
패키지는 정확히 `ModelContextProtocol [2.4.1]`에 종속되므로 두 패키지를
함께 업그레이드하세요. 실험용으로 표시되어 있지 않습니다.

- 서버: `WithTasks(store)` 를 알리고 `io.modelcontextprotocol/tasks` 및
  를 제공합니다 `tasks/get`, `tasks/update`, 그리고 `tasks/cancel`.
- 클라이언트: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, 및
  `CallToolWithPollingAsync`.

직접 해결해야 할 두 가지 누락 사항:

- `InMemoryMcpTaskStore` 은 작업을 호출자에 바인딩하지 않습니다.
- 은 `tasks/cancel` 저장소가
  거부하더라도 요청을 승인합니다. 취소를 거부하려면 저장소에서 예외를 발생시켜야 합니다.

은 [C# Tasks 샘플](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
에서 옵트인, 폴링, 취소 및 각 작업을 호출자에 바인딩하는 저장소를 확인할 수 있습니다.

## 실행하기

.NET SDK 10.0.404와 Python 3.13.17을 사용하세요. Python 테스트는
표준 라이브러리만 사용합니다. 각 블록은 저장소 루트에서 시작합니다.

상태 비저장 핵심
([레슨 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

다중 왕복
([레슨 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

모듈 03 스모크 테스트 및 SDK 계약 검사:
에 나열된 일곱 프로젝트를 빌드한 [.NET 테스트 가이드](../../tests/dotnet/README.md)다음 명령을 실행합니다:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

2.4.1에서 다음 결과를 예상합니다:

- **각 프로젝트에 대해:** `0 Warning(s)` 및 `0 Error(s)` 를 빌드합니다.
- **레슨 17 프로토콜 테스트:** `Ran 5 tests` 및 `OK`.
- **레슨 17 대화 기록 테스트:** `Ran 1 test` 및 `OK`. 이 테스트는 공유 와이어 대화 기록의
  아홉 단계를 모두 재생합니다. 시작은
  `first-request-without-discovery` 이고 끝은 `missing-envelope`.
- **레슨 18 프로토콜 테스트:** `Ran 5 tests` 및 `OK`.
- **스모크 테스트:** 세 `PASS contract` 줄 (프로토콜 고정, nullable
  구조화된 출력, 주석이 포함된 콘텐츠), 다음은
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** 다섯 `PASS` 가지 검사입니다. 다음으로
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

이 검사는 탐색, 요청별 엔벨로프와 버전 오류,
캐시 힌트, 호출자 바인딩 핸들, 다중 왕복 요청, Tasks
확장을 다룹니다. 다음은 다루지 않습니다: `subscriptions/listen` 또는 권한 부여.

## 이전 피어 테스트 실행

이 [C# 마이그레이션 자체 테스트는](../solution/csharp/README.md) 고정된
Python 피어를 [`solution/python`](../solution/python/README.md) 에서 SDK
2.4.1과 함께 실행합니다. 와이어 기록을 남겨 어떤 개정판이 실행되었는지 확인합니다. Python
3.10 이상 버전이 필요합니다 `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

일곱 가지 `PASS` 검사 후
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

실행을 통해 위에서 설명한 클라이언트 동작을 확인하고, 이
카드의 다른 부분에서 다루지 않은 세부 사항도 보여 줍니다:

- **탐색 중 발생하는 모든 JSON-RPC 오류는 대체 버전으로 전환합니다,** 여기에는 `-32601`,
  `-32602`, `-32000`, 권한 오류도 `-32010`포함됩니다. stdio에서는
  버전을 고정하지 않은 클라이언트가 `initialize` 후에 `-32010`를 보냅니다. 실습의
  `ConnectAsync` 래퍼는 해당 요청이 `initialize` 와이어에 도달하기 전에 중단합니다.
- **HTTP 401 및 403은 대체 버전을 사용하지 않습니다.** 오류로 표시되고
  `HttpRequestException`만 전송됩니다. 빈 `server/discover` HTTP 400은 대체 버전으로 전환됩니다.
  탐색이 시간 초과되면
- **을 전송한 다음 `notifications/cancelled`,** 을 보냅니다 `initialize`.
- **버전을 고정한 클라이언트도 여전히 탐색한 다음,** 을 발생시킵니다 `McpException` 전에
  `initialize`. `-32010`이후에도 메시지는 서버가 "초기화 핸드셰이크가 필요한 것으로 보입니다"라고 표시하므로
  실제 원인은 추적 기록에서 확인하세요.
- **빈 `{}` 탐색 결과는 `JsonException`** 대체 버전으로 전환하는 대신
  오류를 발생시킵니다.
- **클라이언트는 `structuredContent` 에 대해 유효성을 검사하지 않습니다 `outputSchema`.**
  직접 유효성을 검사하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->