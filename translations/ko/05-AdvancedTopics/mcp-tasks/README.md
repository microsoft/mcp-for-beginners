# Tasks 확장: promise가 아닌 task 반환

이 레슨은 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

일부 도구 호출은 클라이언트가 기다리기에는 너무 오래 걸립니다. Tasks
확장을 사용하면 서버가 `tools/call` 대신 task 핸들로 응답할 수 있습니다
결과를 반환하는 대신입니다. 클라이언트는 핸들을 저장하고 연결을 끊은 다음 나중에 다시 확인합니다.
클라이언트가 다시 시작된 뒤에도 확인할 수 있습니다.

task는 물품 보관소의 보관표와 같다고 생각해 보세요. 코트를 맡기고 카운터에서 기다리는 대신
보관표를 받습니다. 자리를 떠났다가 보관표만 가지고 돌아와
코트가 준비됐는지 물어볼 수 있습니다. 하지만 보관표만으로 코트가 본인 것임이 증명되지는
않으므로 직원은 여전히 신원을 확인합니다.

> [!IMPORTANT]
> Tasks는 공식 MCP <strong>확장</strong>, 이며 핵심 프로토콜의 일부가 아닙니다.
> [확장 개요](https://modelcontextprotocol.io/extensions/overview)
> 에서는 이를 <strong>베타</strong>, 로 분류하며 Core로 향하는 단계라고 설명합니다 (2026-12-04 확인; 해당 페이지에는
> 단계별 일정이 나와 있지 않습니다). 클라이언트와 서버는 이를
> 협상한 뒤에만 사용합니다. Python SDK 2.3.0에는 Tasks 구현이 내장되어 있지 않습니다.
> 지원하는 task 유형은 이전 버전인 2025-11-25 실험 버전뿐입니다. 이 실습에서는 SDK의 확장
> 후크를 사용해 확장의 와이어 계약을 직접
> 구현합니다: `Extension` 및 `MethodBinding` 는 서버에서, `ClientExtension`
> 및 `ResultClaim` 는 클라이언트에서 사용합니다.

## 학습 목표

- 요청별로 `io.modelcontextprotocol/tasks` 을 선택적으로 사용하고,
  서버가 선택하지 않은 클라이언트에 Tasks를 사용하지 않는지 확인합니다.
- 하나의 도구에서 두 가지 결과 형태를 모두 처리합니다. 즉시 반환되는 `CallToolResult` 결과와
  다음과 같은 `CreateTaskResult` 결과를 처리합니다 `resultType: "task"`.
- task 핸들을 저장하고 클라이언트와 서버를 다시 시작한 뒤, 동일한
  핸들을 사용해 완료될 때까지 폴링합니다 `tasks/get`.
- 서버가 제안하는 `pollIntervalMs`간격을 준수하고, 서버가 간격을 제안하지 않으면 지터가 포함된 백오프를
  사용합니다.
- task 진행 중 입력 요청에 `tasks/update`.
- 응답합니다 `tasks/cancel` 최종 결과와 오류를 읽고,
  를 보장이 아닌 요청으로 취급합니다.
- 다른 호출자에게 task 핸들을 거부합니다.
- SEP-2133의 일반 확장 협상 규칙을 Tasks뿐 아니라 모든
  확장에 적용합니다.

## 사전 요구 사항

다음을 완료하세요: [상태 비저장 요청](../../03-GettingStarted/17-stateless-core/README.md),
[여러 차례 왕복하는 요청](../../03-GettingStarted/18-multi-round-trip/README.md),
및 [고급 프로토콜 기능](../mcp-protocol-features/README.md).
여러 차례 왕복하는 레슨에서는 `inputRequests` 및 `inputResponses`을 설명합니다. Tasks는 이들을
재사용합니다.

| 언어 | 런타임 | 고정된 SDK 버전 | 안내 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 솔루션](solution/python/README.md) |

클라우드 리소스나 모델 자격 증명은 필요하지 않습니다. 데모에서는
stdio 전송을 사용합니다. 테스트는 데모 호출자 두 명과 메모리 내 환경에서 Streamable HTTP로도 서버를 실행합니다.
약 60~75분이 소요됩니다.

## task를 사용해야 하는 경우

여러 MCP 기능이 “시간이 오래 걸립니다”라는 상황을 다룹니다. 각 기능은 서로 다른
질문에 답합니다.

| 메커니즘 | 답하는 질문 | 지속 시간 |
| --- | --- | --- |
| 진행 알림 | “이 요청은 어떻게 진행되고 있나요?” | 요청의 응답 스트림이 열려 있는 동안에만 유효합니다. 자세한 내용은 [고급 프로토콜 기능을 참조하세요](../mcp-protocol-features/README.md#progress-and-cancellation). |
| 구독 | “카탈로그가 변경되면 알려 주세요.” | 다음이 열려 있는 동안에만 유효합니다: `subscriptions/listen` 스트림. 자세한 내용은 [구독을 참조하세요](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | “나중에 다시 확인하겠습니다.” | 서버는 task의 상태를 보관하므로 연결이 끊겨도 TTL이 만료될 때까지 유지됩니다. |
| 멱등성 키 또는 작업 키 | “이미 처리했나요?” | 애플리케이션이 저장하는 동안 유지됩니다. MCP 기능이 아니라 애플리케이션 설계상의 선택입니다. |

멱등성 키는 재시도된 호출이 부작용을 반복하지 않도록 합니다. 도구가 텍스트로 반환하는 작업
ID는 일반 결과에 담긴 콘텐츠일 뿐입니다. 두 경우 모두 일반 MCP 클라이언트는 결과를 폴링할 수 없으며 서버는
task를 반환하지 않습니다. Tasks를 사용하면 프로토콜 자체가
를 `resultType: "task"`정의합니다. 따라서
핸들, 폴링 방법, 입력 교환, 최종 상태가 정의되어
있어 이 확장을 지원하는 모든 클라이언트가 task를 처리할 수 있습니다.

## 확장 협상

어떤 확장을 사용하든 확장에는 동일한 규칙이 적용됩니다.
[버전 관리 페이지](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
에는 다음과 같이 나와 있습니다:

- 확장 식별자는 <strong>반드시</strong> 키 이름 규칙을 따라야 하며, `_meta` 필수 접두사가 있어야 합니다.
  와 같은 식별자는 `tasks` 단독으로는 유효하지 않습니다.
- 한쪽은 확장을 지원하고 다른 쪽은 지원하지 않는 경우, 지원하는
  쪽은 <strong>반드시</strong> 핵심 프로토콜 동작으로 되돌아가거나
  적절한 오류와 함께 요청을 거부해야 합니다.
- 확장은 **예상되는 대체 동작을** 문서화하는 것이 좋습니다.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) 에서는 추가로
공급업체 접두사가 **역순 도메인 이름이어야 한다고** 권장합니다. 예를 들면
`io.modelcontextprotocol` 또는 `com.example`입니다. 공식 확장에서는
`io.modelcontextprotocol` 접두사를 사용합니다.

2026-07-28에는 핸드셰이크가 없으므로 모든 요청에서 협상합니다.
클라이언트는 요청의 `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

에 확장을 선언합니다. 서버는 동일한 식별자를 다음 위치에 광고합니다: `capabilities.extensions` 응답의
에서 `server/discover` 값은 `{}` “지원됨, 설정 없음”을 의미합니다.

이 실습에서는 대체 동작을 다음과 같이 문서화합니다:

| 클라이언트가 Tasks를 선언하지 않고 다음을 호출하면... | 서버는... | 이유 |
| --- | --- | --- |
| `generate_report` | 보고서를 동기식으로 실행하고 일반 완료 결과를 반환합니다. | 핵심 동작으로 되돌아가도 문제가 없으므로 서버가 정상적으로 기능을 축소합니다. |
| `generate_report` 를 사용해 `require_approval: true` | 오류를 반환합니다 `-32021` 와 함께 `data.requiredCapabilities.extensions`. | 진행 중 승인을 받으려면 task가 필요하므로 서버는 요청을 거부해야 합니다. |
| `tasks/get`, `tasks/update`또는 `tasks/cancel` | 오류를 반환합니다 `-32021`. | Tasks 사양은 확장을 선언하지 않은 클라이언트에 대해 이를 요구합니다. |

SDK도 접두사 규칙을 적용합니다. 접두사가 없는 `Extension` 식별자를 사용해
하위 클래스를 정의하면 `TypeError` Python이
클래스를 읽는 즉시 오류가 발생합니다.

## task 작동 방식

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

task는 항상 다섯 가지 상태 중 하나입니다.

| 상태 | 최종 상태 | 포함되는 `tasks/get` 항목 |
| --- | --- | --- |
| `working` | 아니요 | `pollIntervalMs` 서버가 제안한 경우 |
| `input_required` | 아니요 | `inputRequests`미결 요청을 모두 보유 |
| `completed` | 예 | `result`task의 최종 상태를 만든 원래 요청의 결과. 해당 요청에 `isError: true` |
| `failed` | 예 | `error`task를 종료시킨 JSON-RPC 오류 |
| `cancelled` | 예 | 추가 항목 없음 |

## 실습 실행

다음 [Python 솔루션을](solution/python/README.md)설정한 다음, 여기서 다음 명령을 실행합니다:
`solution/python`:

```powershell
python -W error client.py
```

클라이언트는 stdio를 통해 별도의 서버 프로세스 세 개를 시작합니다. 세 프로세스 모두
같은 SQLite 파일을 사용합니다. 다음과 같은 출력이 표시됩니다:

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

| 출력 | 설명 |
| --- | --- |
| `protocolVersion` | 클라이언트와 서버가 2026-07-28을 사용했습니다. |
| `withoutExtension` | 선택하지 않으면 동일한 도구가 일반 결과를 반환했습니다. task는 생성되지 않았습니다. |
| `approvalWithoutExtension` | task 없이는 완료할 수 없는 호출이 다음과 함께 거부되었습니다: `-32021`. |
| `handle` | 선택한 뒤 서버가 task 핸들을 반환했습니다. 클라이언트는 이를 저장하고 연결을 끊었습니다. |
| `input requested` | 새 서버 프로세스와 통신하는 새 클라이언트가 저장된 핸들을 폴링해 task에 승인이 필요함을 확인했습니다. |
| `resumed` | 승인 후 task는 동일한 보고서 텍스트와 함께 완료되었습니다. |

### 와이어 추적 읽기

Streamable HTTP를 통한 실행 기록은 다음에 저장됩니다:
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
여덟 번의 교환을 보여 줍니다: `server/discover`요청 하나, `tools/call` 를 반환하는
task, 폴링 네 번, `tasks/get` 한 번, 그리고 최종 `tasks/update`결과입니다. `tasks/get`.
모든 요청에는 `io.modelcontextprotocol/protocolVersion: 2026-07-28`
이 포함되며, `_meta`에서는 task ID가 `<taskId>`로 대체됩니다. 다음은
입력을 기다리는 task를 찾는 폴링입니다:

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

이 발췌에서는 `createdAt`, `ttlMs`와 같은 몇몇 필드,
elicitation의 `requestedSchema`및 서버의 `_meta`를 생략했습니다. 다음 사항에 유의하세요:
`tasks/get` 결과는 `resultType: "complete"`를 사용합니다. 오직 `CreateTaskResult`
만 `tools/call` 에서 `"task"`.

커밋된 추적을 확인하려면 다음을 실행하세요: `python -W error wire_trace.py --check`
에서 `solution/python`.

## 규칙 이해하기

이 규칙은 다음에서 가져왔습니다:
[Tasks 사양](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
표에 달리 표시된 경우는 예외입니다. 키워드는 사양의 표현과 정확히 일치합니다.

| 규칙 | 키워드 | 실습에서 확인할 수 있는 위치 | 출처 |
| --- | --- | --- | --- |
| 서버는 `CreateTaskResult` 해당 요청에 확장을 포함하지 않은 클라이언트에 | **반드시 반환하지 않아야 합니다** | `intercept_tool_call` 요청에 선언된 확장을 먼저 확인합니다. | [기능 협상][spec-negotiation] |
| 서버는 `CreateTaskResult` 요청별로 재량에 따라 반환할 수 있습니다 | **반환할 수 있음** | `word_count` 은 항상 즉시 응답합니다. `generate_report` 는 task를 반환합니다. | [기능 협상][spec-negotiation] |
| 선언하는 클라이언트는 `CallToolResult` 또는 `CreateTaskResult` | <strong>반드시</strong> | `TasksClientExtension` 를 처리할 준비가 되어 있어야 합니다 `resultType: "task"`. | [기능 협상][spec-negotiation] |
| task 없이는 선언하지 않은 클라이언트를 처리할 수 없는 서버는 `-32021` 를 반환하고 확장을 명시합니다 | <strong>반드시</strong> | `require_approval` 선택하지 않은 경우 | [기능 협상][spec-negotiation] |
| `resultType` 는 `"task"` 에 포함되어야 하며 `CreateTaskResult` 다른 어떤 결과에도 포함되어서는 안 됩니다 | <strong>반드시</strong>, **반드시 포함하지 않아야 함** | 핸들은 `"task"`. `tasks/*` 결과는 `"complete"`. | [다형 결과][spec-polymorphic] |
| 서버는 `CreateTaskResult` task가 영속적으로 생성된 뒤에만 반환합니다 | **반드시 반환하지 않아야 합니다** | 핸들이 반환되기 전에 SQLite 삽입 작업이 커밋됩니다. | [task 생성][spec-creation] |
| 클라이언트는 `pollIntervalMs`task 진행 중에도 달라질 수 있는 값을 준수하는 것이 좋습니다 | <strong>권장</strong>, <strong>허용</strong> | `TaskClient.wait` 에서는 최신 간격을 사용합니다. 작업 중에는 250ms, 입력 대기 중에는 1000ms입니다. | [task 폴링][spec-polling] |
| 클라이언트는 재시작 후에도 폴링을 재개할 수 있도록 task ID를 저장해야 합니다 | <strong>권장</strong> | `save_handle` 및 `load_handle` | [task 폴링][spec-polling] |
| 각각의 `input_required`, `inputRequests` 에는 미결 요청이 모두 포함됩니다 | <strong>반드시</strong> | `tasks/get` 는 `approval-1` 응답을 받을 때까지 반환합니다. | [task 폴링][spec-polling] |
| 클라이언트는 각 `inputRequests` 항목을 이에 해당하는 독립 요청과 동일하게 처리해야 합니다 | <strong>반드시</strong> | 기본 응답 정책인 `decline_all`는 사람이 검토하지 않은 항목을 모두 거부합니다. | [task 업데이트 요청][spec-update] |
| 각 `inputRequests` 키는 task의 전체 수명 동안 고유해야 합니다 | <strong>반드시</strong> | `approval-1` 는 한 번만 발급됩니다. 클라이언트는 각 키에 한 번씩 응답합니다. | [task 업데이트 요청][spec-update] |
| 서버는 확인 응답을 보냅니다 `tasks/update` 빈 결과로 응답하며, 대기 중이 아닌 키는 무시합니다 | <strong>반드시</strong>, **하는 것이 좋습니다** | 알 수 없거나 중복된 키는 확인 응답을 받지만 아무런 효과가 없습니다. | [작업 업데이트 요청][spec-update] |
| 취소에는 `tasks/cancel`이 아니라 `notifications/cancelled` | **해서는 안 됩니다** | `TaskClient.cancel` | [작업 취소][spec-cancel] |
| 취소 확인 응답 후에도 상태는 `working` 로 유지될 수 있으며, `cancelled` | **될 수 있습니다** | 작업 중인 작업은 다음 단계에서 멈춥니다. 완료된 작업은 `completed`. | [작업 취소][spec-cancel] |
| `failed` 도구 결과에 사용해서는 안 됩니다. `isError: true`가 포함되며 `error`가 포함되는 것이 좋습니다 `statusMessage` | **해서는 안 됩니다**, <strong>반드시</strong>, **하는 것이 좋습니다** | 거부된 승인은 `completed` 와 함께 `isError`입니다. 렌더러 오류는 `failed` 와 함께 `-32603`. | [작업 실행 오류][spec-exec-errors] |
| Streamable HTTP에서 클라이언트는 `Mcp-Name` 로 설정하고 `params.taskId` 에 대해 `tasks/get`, `tasks/update`로 설정하며 `tasks/cancel` | <strong>반드시</strong> | 요청 모델은 `name_param = "taskId"`을 설정하므로 SDK가 헤더를 채웁니다. | [라우팅 헤더][spec-routing] |
| 유효하지 않거나 알 수 없는 `taskId` 을 반환하면 `-32602` | <strong>반드시</strong> 에 대해 `tasks/get`, **하는 것이 좋습니다** 업데이트 및 취소에 대해 | 세 메서드 모두 다음을 반환합니다 `-32602` "Failed to retrieve task: Task not found". | [프로토콜 오류][spec-protocol-errors] |
| 선언하지 않은 클라이언트가 `tasks/get`, `tasks/update`또는 `tasks/cancel` 을 보내면 `-32021` | <strong>반드시</strong> | `_load` SDK의 `require_client_extension`. | [프로토콜 오류][spec-protocol-errors] |
| 작업 ID는 제3자가 추측할 수 없을 만큼 충분한 엔트로피를 가집니다 | <strong>반드시</strong> | `secrets.token_urlsafe(32)` | [보안 고려 사항][spec-security] |
| 서버는 모든 작업 요청을 인증하고 권한을 확인합니다 | <strong>반드시</strong> | 각 작업은 소유자 정보와 함께 저장되며 해당 소유자에 대해서만 로드됩니다. | [보안 고려 사항][spec-security] |
| TTL이 지나면 서버는 작업을 `failed` 로 표시하고 삭제할 수 있습니다 | **할 수 있습니다** | 실습에서는 만료된 작업을 삭제하고 다음을 반환합니다 `-32602` "Task has expired". | [작업 폴링][spec-polling] |
| HTTP에서 서버는 본문과 일치하지 않는 `Mcp-Name` 헤더를 HTTP 400과 함께 거부합니다. `-32020` | <strong>반드시</strong> (핵심) | `check_routing_header` | [Streamable HTTP 서버 검증](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### 이 실습에서 익힐 내용

이러한 선택은 사양의 요구 사항이 아닙니다. 실습을 더 안전하게 하거나
따라 하기 쉽게 만드는 엔지니어링 관행입니다.

- **다른 호출자의 작업에도 동일한 오류 사용.** 사양은 모든 작업 요청에서
  권한을 확인하도록 요구하지만, 호출자가 잘못된 경우의 오류는 정의하지 않습니다. 실습은 누락된 작업에 대한
  "Task not found" 오류와 동일한 오류를 반환하므로 `-32602` 호출자는 다른 사람의 작업이
  존재하는지 알아낼 수 없습니다.
  존재합니다.
- **지터를 적용한 백오프.** 서버가 간격을 제안하면 클라이언트는
  해당 시간에 최대 10%의 무작위 지터를 더해 기다립니다. 이렇게 하면 많은
  클라이언트의 요청이 분산됩니다. 제안이 없으면 1초에서 시작해 최대 30초까지
  대기 시간을 늘립니다.
- **`Mcp-Name` 에 대한 검증 `tasks/*`.** 핵심 헤더 표에는
  `Mcp-Name` 에 대해서만 나열되어 있고 `tools/call`, `resources/read`와 `prompts/get`에 대해서만 SDK가 확인합니다. Tasks 사양에서는 클라이언트가
  를
  라우팅을 위해 보내도록 요구하므로, 실습에서는 핵심 Server Validation `Mcp-Name` 규칙을
  에도 적용합니다. 따라서 라우터와 서버가 요청 대상 작업에 대해 `tasks/*` 서로 다른 판단을 내리지 않습니다.
  요청이 어떤 작업을 대상으로 하는지
- **지연 실행 워커.** 시뮬레이션된 보고서는 시계를 기준으로
  작업이 로드될 때마다 한 단계씩 진행됩니다. 따라서 테스트 결과가 결정론적입니다.
  실제 서버는 작업을 백그라운드에서 실행하거나 큐에 넣습니다.
- **SQLite 저장소.** SQLite만으로도 작업이 서버
  재시작 후에도 유지됨을 확인할 수 있습니다. 서버 인스턴스가 여러 개인 배포에서는 공유 저장소가
  필요하며, 작업을 보유한 인스턴스로 `Mcp-Name` 라우팅해야 합니다.
- **stdio의 로컬 주체.** stdio에는 인증이 없으므로 모든
  stdio 작업은 로컬 사용자에 속합니다. HTTP에서는 작업이
  인증된 호출자에게 속합니다.
- **고정된 데모 토큰.** HTTP 테스트에서는 `alice-token` 및
  `bob-token`을 허용합니다. 실제 서버는 권한 부여 서버가
  발급한 토큰을 검증합니다.

> [!WARNING]
> 작업 ID는 호출자에게 해당 작업을 볼 권한이 있다는 증거가 아닙니다. 사양은
> 서버가 자체 저장 상태에 대한 베어러 토큰으로 작업 ID를 취급하도록 허용하지만,
> 모든 작업 요청에서 여전히 인증과 권한 확인을 요구합니다. 각 작업을 생성한
> 호출자와 연결하세요.

## 서버 이해하기

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) 하나의 확장 클래스를 정의합니다.
`intercept_tool_call` SDK의 일반적인 도구 처리보다 먼저 실행되므로
결과 형태를 선택할 수 있습니다:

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

`methods()` 등록합니다 `tasks/get`, `tasks/update`그리고 `tasks/cancel` 로
`MethodBinding` 객체를 등록하며, SDK는 프로토콜 버전
2026-07-28에서만 이를 제공합니다. 모든 작업 메서드는 같은 순서로 작업을 로드합니다:

1. 확인합니다 `Mcp-Name` 와 일치하는지 `params.taskId` HTTP에서.
2. 이 요청이 확장을 선언했는지 확인합니다.
3. 이 작업의 소유자인 호출자에 대해서만 작업을 로드합니다.
4. TTL이 지났으면 작업을 삭제하고 오류를 반환합니다.
5. 시뮬레이션된 작업을 현재 시각까지 진행합니다.

`tasks/cancel` 은 취소 의사만 기록합니다. 작업 중인 작업은 다음
단계 경계에서 멈춥니다. 입력을 기다리는 작업은 진행 중인 작업이 없으므로 즉시
취소됩니다. 이미 종료된 작업은 종료 상태를 유지합니다.

실습에서는 `tasks/result` 또는 `tasks/list`을 구현하지 않습니다. 이는
이전 실험용 Tasks API에 속하며 이 확장에는 존재하지 않습니다.

## 클라이언트 이해하기

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) 작업을 사용하는 두 가지 방법을 제공합니다.

- **투명 방식.** `TasksClientExtension` 확장을 선언하고
  결과를 `resultType: "task"`. `Client.call_tool` 로 가져온 다음 작업을 대신 폴링해
  최종 `CallToolResult`을 반환하므로, 코드에서는 작업을 사용하지 않은 호출과 동일하게 보입니다.
  처럼 사용할 수 있습니다.
- **명시적 방식.** `session.call_tool(..., allow_claimed=True)` 원시
  핸들을 반환합니다. 이를 저장한 후 나중에 `TaskClient.wait`에 전달하면 폴링하고,
  각 입력 요청에 한 번씩 응답한 뒤 종료 상태를 반환합니다.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` 은 종료된 작업을 `tools/call` 이
반환했을 결과로 변환합니다. 다음을 발생시킵니다 `MCPError` 에 대해 `failed` 그리고 `TaskCancelledError` 에 대해
`cancelled`.

> [!NOTE]
> 데모는 사용자 없이 실행할 수 있도록 입력 요청을 자동으로 승인합니다.
> 실제 호스트에서는 직접
> 요청을 처리하듯 사람에게 입력 요청을 보여 주세요. `elicitation/create` 작업은 더 높은 신뢰도의 채널이 아닙니다.

## 동작 검증

에서 [`solution/python`](solution/python/README.md)21개의 테스트를 실행합니다
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

대부분의 테스트는 부정 사례도 확인하므로, 동작이 깨지면 적절한 이유로 실패합니다.
합니다.

| 테스트 | 검증 내용 |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | 옵트인이 없으면 호출은 완전한 결과를 반환하고 작업 저장소는 비어 있습니다. 동일한 호출에서 옵트인하면 작업 하나가 생성됩니다. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`및 `tasks/cancel` 선언하지 않은 클라이언트에서 호출하면 `-32021` 이 반환되고 확장 이름이 표시됩니다. 거부된 취소는 아무런 효과가 없습니다. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | 작업 없이는 실행할 수 없는 호출은 거부되며 작업도 생성되지 않습니다. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` 는 확장을 2026-07-28에 알립니다. 접두사가 없는 식별자는 거부됩니다. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | 옵트인한 클라이언트는 `word_count` 에서 즉시 결과를 받고 `generate_report`에서 작업을 받습니다. 잘못된 인수는 작업이 아니라 도구 오류를 반환합니다. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` 은 작업의 최종 결과를 반환합니다. |
| `test_task_survives_client_and_server_restart` | 동일한 SQLite 파일을 사용하는 새 서버와 새 클라이언트가 저장된 핸들을 이어받아 완료합니다. 저장된 핸들에는 소유자가 포함되지 않습니다. 저장소가 비어 있으면 "Task not found"를 반환합니다. |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | 지터를 끄고 가짜 시계를 사용하면 클라이언트는 제안된 간격만큼 정확히 기다립니다 (입력을 기다리는 동안 250 ms, 이어서 1000 ms)입니다. 모든 `tasks/*` 요청은 작업 ID를 다음에 포함합니다 `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | 관행: 지터는 대기 시간만 늘리고 10% 미만으로 유지됩니다. 제안이 없으면 지연 시간이 최대 30초까지 두 배로 늘어납니다. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | 이 잘못되었거나 누락되면 `Mcp-Name` HTTP 400과 `-32020`을 반환합니다. 올바른 값이면 작업을 반환합니다. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` 이 응답하면 `approval-1`작업이 재개되어 완료됩니다. 알 수 없거나 중복된 키는 무시됩니다. |
| `test_declined_input_completes_with_tool_error_not_failed` | 거부된 승인은 `completed` 와 함께 종료되며 `isError: true`이 아니라 `failed`. |
| `test_completed_task_carries_the_tool_result` | 완료된 작업에는 도구 결과가 포함됩니다. 작업 중인 작업에는 아직 결과가 없습니다. |
| `test_failed_task_carries_the_json_rpc_error` | 실패한 작업에는 `-32603` 와 상태 메시지가 포함됩니다. `final_result` 이를 발생시킵니다. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | 취소 확인 응답 후에도 작업은 여전히 `working`입니다. 작업은 `cancelled` 다음 단계가 지난 뒤에만 취소됩니다. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | 완료된 작업을 취소해도 상태는 `completed`로 유지됩니다. 입력을 기다리는 작업은 즉시 취소됩니다. |
| `test_different_principal_is_denied_the_handle` | 올바른 작업 ID를 가진 다른 호출자는 세 작업 메서드 모두에서 "Task not found"를 받습니다. 소유자의 작업은 계속 완료됩니다. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | 알 수 없거나 만료된 작업 ID는 `-32602`를 반환하며, 만료된 작업은 삭제됩니다. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | 커밋된 추적 기록은 모든 요청에서 2026-07-28을 보냈습니다. 다운그레이드된 버전이나 누락된 `Mcp-Name` 이 감지됩니다. |
| `test_fresh_capture_matches_the_committed_trace` | 새 캡처 결과는 커밋된 추적 기록과 일치합니다. |
| `test_documented_client_resumes_in_new_processes` | `client.py` 는 실제 하위 프로세스에서 실행되고, 앞서 표시한 보고서를 출력한 다음 상태 디렉터리를 제거합니다. |

## 문제 해결

| 증상 | 원인 및 해결 방법 |
| --- | --- |
| `-32021` "Client did not declare required extension" | 요청에서 `io.modelcontextprotocol/tasks`을 선언하지 않았습니다. `extensions=[TasksClientExtension()]` 을 `Client`에 전달하세요. 선언은 요청마다 필요하므로 모든 작업 요청에 포함해야 합니다. |
| `-32602` "Failed to retrieve task: Task not found" | ID가 잘못되었거나, 작업이 다른 호출자에게 속해 있거나, 서버가 다른 `--db` 파일로 시작되었습니다. |
| `-32602` "Failed to retrieve task: Task has expired" | 작업의 15분 TTL이 지났습니다. 새 작업을 시작하세요. |
| HTTP 400 및 `-32020` | `Mcp-Name` 이 일치하지 않음 `params.taskId`와 맞지 않습니다. 다음의 작업 요청 모델을 보내면 `client.py`헤더가 자동으로 설정됩니다. |
| `UnexpectedClaimedResult` | 을 작업 결과에 대해 호출했지만 `session.call_tool` 이 없습니다. `allow_claimed=True`를 사용하거나 `Client.call_tool`를 사용하거나 `allow_claimed=True` 를 전달하고 핸들을 직접 처리하세요. |
| `test_fresh_capture_matches_the_committed_trace` SDK 업그레이드 후 실패 | 추적 기록에는 SDK의 클라이언트 이름과 버전이 기록됩니다. 다음 명령으로 다시 생성하고 `python -W error wire_trace.py` 차이점을 검토하세요. |

## 이 문서에서 대체하는 내용

2025-11-25 사양에는 실험적인
[태스크 유틸리티](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
가 핵심 프로토콜에 포함되어 있었습니다. 이 유틸리티는 요청에 `task` 매개변수를 사용하고, 동기식
`tasks/result` 메서드를 사용했으며 `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) 에서는
태스크를 이 확장으로 옮기고 설계를 변경했습니다.

- 서버는 요청마다 태스크를 반환할지 결정합니다. 클라이언트는 태스크를 처리할 수 있다고
  선언하기만 하면 됩니다.
- `tasks/get` 최종 결과를 인라인으로 반환하므로 `tasks/result`.
- 존재하지 않습니다: `tasks/list`, 따라서 한 호출자는 다른 호출자의
  태스크를 검색할 수 없습니다.
- 진행 중 입력에는 `inputRequests` 과 `tasks/update`를 사용하며, 형식은
  다중 왕복 요청과 동일합니다.

이 확장은 실험적 버전과 와이어 호환되지 않습니다. 이전
예시를 복사하거나 `tasks/result` 또는 `tasks/list` 예시를 현재 구현에 복사하지 마세요. 이 실습의 서버는 두 메서드 모두에
응답합니다. 응답은 `-32601` Method
not found입니다.

이 실습은
[고급 프로토콜 기능](../mcp-protocol-features/README.md#logging-and-extensions),
의 태스크 단락을 직접 실습하는 후속 과정으로, 해당 문서에서는 태스크를 의도적으로 소개하지 않습니다. 다른 베타 확장에 대해서는
[베타 확장](../mcp-beta-extensions/README.md).

## 제한 사항

다음 항목은 실습하지 않았습니다. 따라서 **검증되지 않음**.

- 다른 언어. 여기에는 Python 솔루션만 문서화되어 있습니다.
- 실제 OAuth, TLS 및 네트워크 리스너. HTTP 테스트는 메모리 내
  ASGI 전송 계층과 고정된 데모 토큰을 사용합니다.
- `notifications/tasks` 을 통한 `subscriptions/listen`에서 서버는 **할 수** 있지만
  이 방식으로 태스크 상태를 푸시할 수 있습니다. 하지만 이 실습에서는 폴링만 수행합니다.
- 클라이언트가
  `pollIntervalMs`.
- 에 따라 라우팅 `Mcp-Name` 여러 서버 인스턴스에 걸쳐 수행되는 경우의 서버 측 요청 제한.
- 에 대한 `-32601` 응답과 `tasks/result` 에 대한 `tasks/list` 응답은 확인했지만,
  테스트가 아니라 수동 요청으로 확인했습니다.

## 출처 및 출처 확인

- [태스크 확장 개요](https://modelcontextprotocol.io/extensions/tasks/overview)
  및 [확장 개요](https://modelcontextprotocol.io/extensions/overview),
  에서는 베타 단계를 설명합니다. 단계는 다음 문서에서 정의합니다.
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- 태스크 사양 및 스키마. 기준 커밋은 `modelcontextprotocol/ext-tasks`
  커밋 `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  및
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: 태스크 확장](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  및 [SEP-2133: 확장](https://modelcontextprotocol.io/seps/2133-extensions).
- Core 2026-07-28 페이지:
  [확장 협상](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [오류 코드](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  및 [Streamable HTTP 서버 검증](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (설치된 휠): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` 처리),
  `mcp/server/request_state.py` (`authenticated_principal`)및
  `mcp_types/_types.py` (2025-11-25 버전에만 있는 태스크 유형).

다음으로 돌아가기: [모듈 학습 경로](../README.md#lessons-and-sample-projects).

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
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->