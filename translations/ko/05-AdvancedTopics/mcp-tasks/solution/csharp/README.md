# C에서의 작업# (.NET)

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 예제에서는 공식
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
패키지를 사용하므로 확장을 직접 작성할 필요가 없습니다. 먼저
[강의 개요를](../../README.md) 읽어 보세요. 이 [Python 솔루션이](../python/README.md)
전체 실습입니다. 이 예제는 더 작은 예제로, 옵트인, 태스크
핸들, 폴링, 취소, 그리고 각 태스크를 태스크를 만든 호출자에
바인딩하는 방법을 보여 줍니다.

## 필수 조건

| 도구 또는 패키지 | 버전 |
| --- | --- |
| .NET SDK | 10.0.404 (대상 `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks는 확장이므로 자체 패키지로 제공됩니다. 핵심
`ModelContextProtocol` 패키지에는 포함되어 있지 않습니다.

## 파일

| 파일 | 설명 |
| --- | --- |
| `TasksReport.csproj` | 프로젝트와 패키지 버전 고정 정보입니다. |
| `ReportTools.cs` | 느린 `generate_report` 도구입니다. 태스크를 알지 못합니다. |
| `OwnedTaskStore.cs` | 태스크마다 해당 태스크를 만든 호출자에 바인딩하는 `IMcpTaskStore` 래퍼입니다. |
| `Program.cs` | stdio 서버입니다. `AddReportServer` 도구를 등록하고 호출합니다 `WithTasks(store)`. |
| `SelfTest.cs` | 실제 SDK를 대상으로 실행되는 5개의 승인 검사입니다. 다음 명령으로 실행합니다 `--self-test`. |

## 자체 테스트 실행

이 디렉터리에서 실행하세요:

```powershell
dotnet run -- --self-test
```

종료 코드는 `0` 모든 검사가 통과한 경우에만 0입니다. 다음과 같은 출력이 예상됩니다. 태스크 ID는
실행할 때마다 달라집니다.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

처음 네 검사는 앨리스와 밥, 두 호출자를 메모리 내
스트림으로 연결합니다. 각 호출자는 자체 서버 인스턴스를 가지지만, 두 호출자 모두 하나의 태스크
저장소를 공유합니다. 마치 하나의 배포 환경에 로그인한 두 사용자와 같습니다. 마지막 검사는 이
프로그램을 자식 프로세스에서 stdio 서버로 실행합니다.

모든 클라이언트는 `McpClientOptions.ProtocolVersion` 에 고정되므로 `2026-07-28`,
이전 리비전만 지원하는 서버에서는 실행이 실패합니다. 이전 버전으로
대체하지 않습니다.

## 서버 실행

이 옵션이 없으면 `--self-test`프로그램은 stdio MCP 서버입니다. MCP 호스트에서 이 서버를
지정하세요:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

stdout은 JSON-RPC 메시지에 사용되므로 로그는 stderr로 출력됩니다.

## 작동 방식

서버는 한 번 옵트인합니다:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` 확장을 `io.modelcontextprotocol/tasks` 알리고
를 제공하며 `tasks/get`, `tasks/update`와 `tasks/cancel`를 제공합니다. 기본적으로 모든 도구는
태스크로 실행될 수 있습니다. 요청에서 옵트인한 경우에만 호출이 태스크가 됩니다:

- `CallToolAsync` 옵트인하지 않으므로 결과가
  `resultType: "complete"`.
- `CallToolAsTaskAsync` 요청에 확장을 추가합니다. 서버는
  와 `CreateTaskResult` 를 반환합니다. 여기에는 태스크 ID와 폴링 `resultType: "task"`간격이 포함되며, 이후 도구를 백그라운드에서 실행합니다.
  태스크가
- `GetTaskAsync(taskId)` 에 도달할 때까지 `working` 를 반환하거나
  `completed`, `failed`를 반환합니다 `cancelled`. 호출 사이에 `PollIntervalMs` 기다리세요.
- `CancelTaskAsync(taskId)` 는 태스크 중지를 원한다는 것만 나타냅니다. 최종 상태를 확인하려면
  계속 폴링하세요. 이미 완료된 태스크는 해당
  상태를 유지합니다.

## 호출자에 태스크 바인딩하기

`InMemoryMcpTaskStore` 는 태스크를 만든 사람이 누구인지 추적하지 않습니다. 따라서 태스크 ID를 알아낸
클라이언트라면 누구나 해당 태스크를 읽거나 취소할 수 있습니다. `OwnedTaskStore`
는 호출자마다 공유 저장소를 한 번씩 래핑합니다:

- `CreateTaskAsync` 호출자를 소유자로 기록합니다.
- `GetTaskAsync` 는 다른 호출자의 태스크에 대해 `null` 를 반환합니다. 그러면 SDK는
  를 응답합니다 `-32602 Unknown task`. 이는 ID가 없는 경우와 동일한 오류이므로
  다른 호출자의 태스크 ID를 알아내려는 시도를 막습니다.
- `SetCancelledAsync` 와 `ResolveInputRequestsAsync` 는 다른 호출자의 태스크에 대해 동일한 오류를
  발생시킵니다.

취소 거부는 반드시 **오류를 발생시켜야 합니다**. SDK 2.4.1에서는 `tasks/cancel` 핸들러가
에서 반환한 `bool` 를 `SetCancelledAsync` 무시합니다. 그런 다음
같은 서버 인스턴스에서 해당 작업이 실행 중이면 이를 취소하고, 언제나
확인 응답을 보냅니다. 저장소가 `different caller denied` 호출자를 무시하거나
오류를 발생시키는 대신 `false` 를 반환하면 이 검사는 실패합니다.

## 제한 사항

- **메모리 내 저장소.** 태스크는 재시작 후에도 유지되지 않습니다. 이
  [Python 솔루션은](../python/README.md) 새 프로세스에서 태스크를
  재개하는 영속적인 SQLite 저장소를 보여 줍니다.
- **호출자 ID는 고정 문자열입니다.** stdio에는 로컬 사용자가 한 명뿐이므로
  서버는 `local:stdio`를 사용합니다. HTTP에서는 인증된 주체에서 호출자를 가져오세요. 이 HTTP 바인딩은
  다음과 같습니다 **검증되지 않음**: 이 샘플은
  이를 구현하거나 테스트하지 않습니다.
- **두 패키지를 함께 업그레이드하세요.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1은 정확히 `ModelContextProtocol` 2.4.1 (`[2.4.1]`)에 의존하므로
  두 패키지를 동일한 버전으로 고정하세요. 업그레이드 전에
  [릴리스 노트를](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  읽어 보세요.
- **먼저 클라이언트를 업그레이드하세요.** 2.4.1부터 Tasks 결과에는 항상
  `ttlMs`가 포함되며, 무제한 수명은 `"ttlMs": null`로 전송됩니다. Tasks 클라이언트는
  2.4.0에서는 이 값을 읽을 수 없습니다 `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  이 서버는 `DefaultTimeToLive` 를 15분으로 설정하므로 숫자로 전송합니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->