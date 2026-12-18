# MCP 도구의 안전한 재시도: 신뢰성을 위한 사이드카 패턴

응답이 없다고 해서 작업이 누락된 것은 아닙니다. 지원 티켓 도구가
티켓을 생성할 수 있지만 `T-0001` 클라이언트가 결과를 확인하기 전에 연결이 끊길 수 있습니다
결과. 클라이언트가 무작정 재시도하면 티켓이 생성될 수 있습니다 `T-0002`.

이 강의에서는 이러한 불확실한 결과를 알아차리고, 의도한 작업에 대해
하나의 안정적인 식별자를 유지하며, 다시 시도하기 전에 티켓 시스템을
확인하는 방법을 살펴봅니다. 함께 제공되는 Python 실습은 표준 라이브러리
와 SQLite를 사용해 로컬에서 실행됩니다.

> 이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 중급. **시간:** 설정 및 다운로드 시간을 제외하고 60~120분.
이 선택 분기는 다음을 따릅니다 [MCP 개발 모범 사례](../README.md);
문서 조회를 먼저 완료하세요. Python 코드를 읽고,
명령을 실행하며, MCP 도구와 JSON 객체를 알아볼 수 있어야 합니다. 클라우드 계정이나
모델 API 키는 필요하지 않습니다.

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다.

- 응답을 받지 못했다고 쓰기 작업이 실패한 것은 아닌 이유를 설명합니다.
- 작업 키와 요청, 작업 또는 티켓 ID를 구분합니다.
- 제공된 테스트를 사용해 무작정 재시도와 보호된 재시도를 비교합니다.
- 결과를 언제 조정할지, 재시도하지 않고 언제 중단할지 판단합니다.
- 작업, 구독, 진행 상황에 대한 프로토콜 복구와
  자체 사이드카 복구를 구분합니다.

## 시간 초과는 왜 "결과를 알 수 없음"을 의미하는가

클라이언트가 다음을 호출한다고 가정해 보겠습니다 `create_support_ticket` 작업 키로
`op-login-ticket-0001`. 작업 키는 하나의 의도된 작업을 나타내는 안정적인 식별자이며, 해당 작업을
재시도해야 할 때 같은 키를 재사용합니다.

```mermaid
sequenceDiagram
    participant Client
    participant Tool as MCP tool
    participant Store as Operation store
    participant Tickets as Ticket system

    Client->>Tool: Create (op-login-ticket-0001)
    Tool->>Store: Claim key
    Store-->>Tool: Claimed
    Tool->>Tickets: Create ticket
    Tickets-->>Tool: Committed T-0001
    Tool--xClient: Reply lost
    Client->>Tool: Retry same key
    Tool->>Store: Read claim
    Tool->>Tickets: Find by key
    Tickets-->>Tool: Found T-0001
    Tool->>Store: Save verified result
    Tool-->>Client: Return T-0001
```

티켓이 커밋된 후 결과가 도착하기 전에 연결이 끊깁니다.
클라이언트가 아는 것은 응답이 없다는 것뿐입니다. 티켓이 없는지는 알 수 없습니다.
작업 키를 재사용하면 도구가 해당 티켓을 찾아 반환할 수 있습니다
`T-0001` 새 티켓을 만드는 대신 `T-0002`.

## 신뢰성 사이드카의 역할

신뢰성 사이드카는 도구 주변에 복구 상태를 유지하는 애플리케이션 코드입니다.
라이브러리, 미들웨어, 데이터베이스 기반 서비스일 수도 있고, 단순히
도구 구현의 일부일 수도 있습니다. 별도의 프로세스일 필요는 없으며,
MCP 프로토콜 기능도 아닙니다.

사이드카의 역할은 네 가지입니다.

1. 외부 시스템을 호출하기 전에 의도한 작업을 저장합니다.
2. 작업을 차지할 작업자는 한 명만 허용합니다.
3. 충돌 후 복구할 수 있도록 충분한 상태를 기억합니다.
4. 결과가 불확실할 때 외부 시스템을 확인합니다.

MCP에서 `2026-07-28`MCP에는
프로토콜 수준의 세션이 없으므로 작업 키는 내구성 있는 애플리케이션 상태가 뒷받침하는 일반 도구 인수입니다.
같은 패턴은 이전 버전의
MCP에서도 작동합니다.

## 서로 다른 문제를 해결하는 네 가지 ID

이 식별자들은 서로 관련되어 있지만 서로 바꿔 쓸 수는 없습니다.

| 식별자 | 식별 대상 | 재시도 후에도 유지되는가? |
| --- | --- | --- |
| JSON-RPC ID | 요청 하나와 응답 하나 | 아니요. 새 요청 ID를 사용합니다 |
| MCP Task ID | 장기 실행 작업 하나 | 예. 폴링을 위해 유지합니다 |
| 작업 키 | 의도한 작업 하나 | 예. 해당 작업에 재사용합니다 |
| 티켓 ID | 저장된 결과 | 예. 확인 후 반환합니다 |

진행 알림과 추적 컨텍스트는 요청을 관찰하는 데 도움이 됩니다.
취소는 작업 중단을 요청합니다. 이 중 어느 것도 중복 티켓을 방지하지는 않습니다.

## 가드 만들기

첫 번째 도구 호출 전에 작업 키를 만들고 워크플로와 함께 저장합니다.
같은 티켓을 생성하려는 모든 시도에는 같은 키를 사용합니다.

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

의도한 티켓이 다르면 새 키를 사용합니다. 프로덕션에서는 고객 데이터를 키에 넣는 대신
추측하기 어려운 불투명한 값을 생성하세요.

다음은 헬퍼를 감싸는 어댑터를 위한 MCP 도구 정의안입니다.
아래 실습에서는 일반 Python 메서드를 호출합니다. 이 정의를 등록하거나
이 스키마를 검증하거나 MCP 와이어 엔드포인트를 노출하지는 않습니다.

```json
{
  "name": "create_support_ticket",
  "title": "Create support ticket",
  "description": "Creates or recovers one support ticket for an operation key.",
  "inputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "operation_key": {
        "type": "string",
        "minLength": 16,
        "maxLength": 128,
        "description": "Stable key reused for the same intended action."
      },
      "title": {
        "type": "string",
        "minLength": 1,
        "maxLength": 200
      }
    },
    "required": ["operation_key", "title"],
    "additionalProperties": false
  },
  "outputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "ticket_id": {
        "type": "string"
      },
      "operation_key": {
        "type": "string"
      },
      "status": {
        "type": "string",
        "const": "verified"
      }
    },
    "required": ["ticket_id", "operation_key", "status"],
    "additionalProperties": false
  }
}
```

인증된 호출자 ID는 모델이 제공하는 도구 입력이 아니라 서버 컨텍스트에서 가져옵니다.
저장된 각 작업의 범위를 다음 항목으로 제한하세요.

- 해당 호출자, 테넌트 또는 서비스 계정
- 도구 이름 및 버전
- 외부 작업을 정의하는 정규화된 입력의 해시

입력 해시는 간단한 질문에 답합니다. "이 재시도는 같은 티켓을 요청하는가?"
키가 이미 다른 제목에 속한다면 호출을 거부하세요.
변경된 입력에 대해 이전 결과를 반환하면 계약 오류를 숨기게 됩니다.

하나의 원자적 데이터베이스 작업으로 점유 상태를 저장합니다. "원자적"이란 두 작업자가
동시에 빈 레코드를 확인하고 둘 다 소유자가 될 수 없다는 뜻입니다. 다른 서버 인스턴스가 재시도를 받을 수 있다면
프로세스 내 잠금만으로는 충분하지 않습니다.

워크플로는 작업이 `planned`상태일 때 키를 생성합니다. 예제는 다음 상태를
저장합니다.

- `claimed`: 작업자 하나가 작업을 예약한 상태
- `completed`: 티켓 시스템이 결과를 반환한 상태
- `verified`: 티켓 시스템에서 읽어 결과를 확인한 상태

티켓이 `claimed` 생성된 후에도 충돌로 인해 저장 상태가
에 머물 수 있습니다. 외부 증거로 확정될 때까지 모든 비종료 상태의 점유를 불확실한 것으로 취급하세요.
이라고 해서 `claimed` "아무 일도 일어나지 않았다"는 의미라고 가정하지 마세요.

## 재시도 전에 복구하기

도구 호출이 실패하면 외부 시스템에 다시 쓰기 전에 무엇을 알고 있는지 판단합니다.
다음과 같이 하세요.

```mermaid
flowchart TD
    A[Tool call failed] --> B{Before the external call?}
    B -- Yes --> C[Fix the cause; retry only when appropriate]
    B -- No or unsure --> D[Check the ticket system]
    D --> E{What was found?}
    E -- One match --> F[Verify and return it]
    E -- Proven absent --> G{Is another attempt safe?}
    G -- Yes --> H[Retry with the same key]
    G -- No --> I[Stop for review]
    E -- Unknown/conflict --> I
```

티켓 API를 호출하기 전에 실패한 유효성 검사는 확실한 실패입니다.
같은 잘못된 입력으로 재시도하지 말고 먼저 수정하세요. 수정으로 인해
의도한 티켓이 달라진다면 새 작업에 새 키를 만드세요.

요청이 티켓 시스템에 도달했을 가능성이 있다면 먼저 조정하세요.
조정이란 저장된 점유 상태를 권위 있는 티켓 레코드와 비교하는 것입니다.
일치하는 레코드가 정확히 하나 발견되면 기존 티켓을 반환합니다.
티켓이 확실히 없고 다운스트림 계약상 재시도가 안전한 경우에만 재시도하세요.
다시 시도하세요.

"찾을 수 없음"이 항상 확실한 것은 아닙니다. 검색 결과가 최종 일관성을 따르는
제공자는 제한된 시간 동안 기다린 후 다시 확인해야 할 수도 있습니다. 시스템을 검색할 수 없거나,
결과가 서로 충돌하거나, 다음 시도를 안전하게 중복 제거할 수 없다면
중단하고 보고하세요 `outcome unknown`. 이처럼 중단하는 것을 때때로
"fail closed"라고 부릅니다. 워크플로가 추측하기를 거부하는 것입니다.

## 증거, Tasks, 취소

도구 응답은 도구가 보고한 내용을 말해 줍니다. 저장된 체크포인트는 워크플로가
기록한 내용을 말해 줍니다. 가장 강력한 증거는 결과를 소유한 시스템에서 나옵니다.
이 예에서는 티켓 시스템에서 읽어 일치하는 티켓을 정확히 하나 찾는 것입니다.
입니다.

위험도에 맞춰 증거를 선택하세요. 위험도가 낮은 알림이라면 제공자의 메시지 ID로 충분할 수 있습니다.
결제, 배포, 파괴적 작업에는 제공자 상태, 원장 또는 수동 검토 증거가
필요할 수 있습니다.

MCP Tasks 확장은 장기 실행 작업에 이 패턴을 보완합니다. Task
ID를 사용하면 연결이 끊긴 후에도 클라이언트가 폴링을 재개할 수 있지만, 티켓 자체를 식별하거나
중복 제거하지는 않습니다. Tasks를 사용할 때 식별자는 다음과 같이 연결됩니다.
이렇게 됩니다.

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

취소는 협조적 중단이지 롤백이 아닙니다. 취소가 확인된 후에도 티켓이 생성될 수 있으므로
결과가 불확실하다면 여전히
조정해야 합니다.

## 대기 방식별로 복구하기

사이드카는 한 가지 질문에 답합니다. 내 쓰기 작업이 실행되었는가? MCP 2026-07-28은
클라이언트가 작업을 기다리는 세 가지 다른 방법을 제공하며, 각 방법은 서로 다르게 실패합니다. 어느 방법도
이 질문에 대신 답해 주지 않습니다.

| 패턴 | MCP 메커니즘 | 사용되는 스트림 | 시작하는 주체 | 실패 시 발생하는 일 | 클라이언트의 다음 동작 | 실습 |
| --- | --- | --- | --- | --- | --- | --- |
| **나중에 다시 묻기** | Tasks 확장, `io.modelcontextprotocol/tasks`: 선택적으로 사용하는 베타 확장으로, 핵심 프로토콜이 아닙니다. 호출은 폴링할 task ID를 반환합니다 `tasks/get`. | 열린 상태로 유지되는 스트림이 없습니다. 각 폴링은 별도의 요청입니다. | 클라이언트가 확장을 선언합니다. 서버는 요청별로 task를 반환할지 결정합니다. | 가 `tasks/cancel` task가 여전히 `working`. | 상태일 때 확인됩니다. 작업 키 옆에 task ID를 보관하세요. 취소 후에는 다시 쓰기 전에 조정하세요. | [Tasks 실습](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **카탈로그가 변경되면 알려줘** | 핵심 `subscriptions/listen`. | listen 요청의 장기 응답 스트림. | 클라이언트가 원하는 알림 유형을 지정합니다. | 결과 없이 스트림이 종료됩니다. 스트림이 끊겨 있는 동안 발생한 변경은 다시 전송되지 않습니다. | 새 요청 ID로 다시 수신을 시작한 다음, 의존하는 레코드를 다시 읽으세요. | [구독 실습](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **이 요청의 진행 상황을 알려줘** | 핵심 `notifications/progress` 해당 요청의 `progressToken`. | 요청의 응답 스트림. | 클라이언트가 `progressToken`를 전송합니다. 보고 여부는 서버가 선택합니다. | 쓰기가 실행된 후 응답이 유실됩니다. | 새 요청 ID로 새 요청을 보내고 <strong>같은</strong> 작업 키를 사용합니다. | [구독 실습](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

두 계층을 구분하세요.

- **프로토콜 메커니즘은** 다음에 사용할 요청, 스트림 또는 핸들을 결정합니다.
  유실된 응답은 재개할 수 없습니다. "응답 스트림이 끊기면 진행 중인
  요청은 유실되므로 클라이언트는 <strong>반드시</strong> 새 요청 ID를 사용해 요청을 다시
  보내야 합니다" ([변경 기록](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  listen 스트림이 끊긴 뒤에도 변경 사항을 계속 수신하려면 새 스트림을 열어야 하며,
  task ID를 사용하면 다시 폴링할 수 있습니다.
- **로컬 사이드카 복구는** 엔지니어링 관행입니다. 작업 키,
  원자적 점유, 시스템 기록과의 조정, 그리고 결과가 불확실할 때 중단하는 것이 이에 해당합니다.
  재시도로 새 티켓이 생성되는 것을 막는 것은 이 계층뿐입니다
  `T-0002`. 프로토콜의 동작과 관계없이 애플리케이션 코드에서 실행됩니다.

아래 추적 기록은 메모리 내 전송을 사용해 실습을 실제로 실행한 결과이므로,
실제 네트워크 연결 끊김을 보여 주지는 않습니다.
[실시간 스트리밍 강의에서는](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
각 사례를 캡처 및 확인 명령과 함께 전체적으로 보여 줍니다.
각 발췌는 메시지 하나당 한 줄로 표시하며, `->` 는 클라이언트에서 서버로, `<-`
는 서버에서 클라이언트로, `XX` 는 테스트 릴레이가 버린 응답을, `#` 는
클라이언트 앱이 확인한 내용을 나타냅니다. 발췌에는 `jsonrpc`, 요청 메타데이터 및
일부 결과 필드가 생략되어 있습니다. 해당 강의에서 생략된 항목을 모두 나열합니다.

### 취소 확인은 롤백이 아닙니다

다음 파일에서 [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
여기서 `<taskId>` 는 임의 ID를 가립니다.

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**표시되는 내용:** 서버가 취소를 확인했고, 다음 폴링에서도
상태가 `working`표시되었습니다. Tasks
[사양에 따르면](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
상태는 확인 응답 후에도 "<strong>유지될</strong> 수 `working` (있으며, 작업이 취소보다 먼저 완료되었다면)
이후 **최종 상태가 아닌 다른 상태에** 도달할
`cancelled` 수 있습니다." 작업이 티켓 쓰기였다면 여전히 조정해야 합니다.
조정해야 합니다.

### 누락된 변경은 다시 전송되지 않습니다

다음 파일에서 [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
연결이 끊긴 뒤 `A`의 listen 스트림이 `listen-1` 끊긴 사례입니다.

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**표시되는 내용:** 새 스트림은 새 ID와 새 확인 응답을 갖지만,
열린 스트림이 없을 때 적용된 쓰기는 읽기를 통해서만 확인할 수 있습니다.
알림을 변경
로그가 아니라 시스템 기록을 읽으라는 신호로 취급하세요.

### 응답이 유실되어도 같은 작업 키가 필요합니다

다음 파일에서 [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
테스트 릴레이가 키가 지정된 요청의 응답을 버립니다 `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**표시되는 내용:** 실제 MCP 메시지에서의 `T-0001` 흐름입니다. 쓰기는
응답이 유실되기 전에 실행되었습니다. 재시도는 새 요청 (ID 4) 를 사용하며 같은
작업 키를 사용하므로 서버는 두 번째 작업을 추가하는 대신 원래 결과를 반환합니다.
번째 작업을 반환합니다. `-32001` 는 사양 오류가 아니라 Python SDK 자체의 시간 초과 코드입니다.

## 실패 주입 실습 실행하기

예제는 SQLite 파일 두 개를 사용합니다. 하나는 작업 저장소를 나타내고
다른 하나는 외부 티켓 시스템을 나타냅니다. 두 파일에 걸친 트랜잭션은 없습니다.
티켓이 커밋된 후
사이드카가 완료를 기록하기 전에 실패를 주입합니다.

직접 호출하는 Python 메서드는 `caller_id` 인증된 서버 컨텍스트를 대신하는 값으로 받습니다. 모델이 제어하는 MCP 입력
에 `caller_id` 을 추가하지 마세요
스키마에.

테스트를 실행하기 전에 결과를 예측해 보세요.

| 경로 | 재시도 후 결과 | 티켓 수 |
| --- | --- | --- |
| 무작정 재시도 | 응답을 잃은 뒤 `T-0002` 를 생성합니다. `T-0001` | 2 |
| 보호된 재시도 | 찾아 반환 `T-0001` | 1 |

표준 `sqlite3` 모듈을 설치합니다. 저장소
루트 디렉터리에서 다음을 실행합니다:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

Windows에서는 PowerShell에서 같은 명령을 사용할 수 있습니다. 필요한 경우
`python` 을 `py -3.13`로 바꾸세요. 명령은 `Ran 6 tests` 과 `OK`.
임시 SQLite 파일을 만들고 테스트가 끝나면 삭제합니다.

Python을 찾을 수 없다면 Python 3.13을 설치하고 터미널을 다시 여세요. 만약
명령이 `No module named 'sqlite3'`을 보고한다면 SQLite가
포함된 Python 설치를 사용하세요. 테스트가 발견되지 않으면 현재 디렉터리가
`08-BestPractices/reliability-sidecars/python` 인지 확인하고 명령을 다시 실행하세요.

여섯 가지 테스트에서 다음을 확인합니다:

1. 맹목적인 재시도는 중복을 만듭니다.
2. 응답 손실 후 재시작하면 영구 저장된 클레임에서 티켓 하나를 복구합니다.
3. 검증된 재시도는 저장된 결과를 재사용합니다.
4. 입력이 바뀌거나 외부 증거가 충돌하면 거부됩니다.
5. 외부 증거가 없는 기존 클레임은 안전하게 중단됩니다.
6. 동시 클레임에서는 소유자 하나만 승인되며 검증된 결과는 되돌아가지 않습니다.

샘플을 엽니다:

- [Python 구현](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [결정론적 테스트](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

테스트 파일에서 `test_guarded_retry_reconciles_after_response_loss` 을 추적합니다:
첫 호출에서 응답이 손실되는 지점, 재시작된 사이드카가 키를
재사용하는 지점, 티켓 수와 최종 상태에 대한 단언을 확인하세요. 이를
와 `test_naive_retry_repeats_a_committed_effect`비교하세요. 그런 다음 같은 작업에 새
키를 사용하면 왜 보호 기능이 무력화되는지 설명하세요.

설명을 확인하세요. 첫 호출은 티켓이 생성된 뒤 영구 저장된 `claimed` 기록을
남깁니다. 재시작된 사이드카는 같은 키로 티켓을 찾아
을 반환하고 `T-0001`을 기록합니다. `verified`티켓 수는
하나로 유지됩니다. 새 키는 다른 작업을 나타내므로 해당 클레임을 복구할 수 없습니다.

이제 `test_existing_claim_without_evidence_does_not_repeat_effect` 와
`test_same_key_with_different_input_is_rejected`을 추적하세요. 각각에 대해
저장된 상태 또는 변경된 입력, 발생한 예외, 그리고 두 번째
티켓이 생성되는지 기록하세요. 메모를 단언과 비교해 보세요. 불확실한 클레임은
을 발생시키고 `OperationInProgress`변경된 입력은 `OperationKeyConflict`,
을 발생시키며, 어느 경우에도 티켓을 다시 생성해서는 안 됩니다. 충돌 테스트는 또한
외부 증거가 일치하지 않을 때 `ReconciliationConflict`.

마지막으로, 자체 쓰기 작업에서 작업 키를 사용해 대상의
기록을 조회하는 방식을 구상해 보세요. 대상이 작업의
커밋 여부를 확인할 수 없다면 추측하는 대신 불확실한 결과를 운영자에게
어떻게 알릴지 설명하세요.

이 샘플은 오래된 클레임의 임대를 의도적으로 생략합니다. 프로덕션 인계
정책에는 제한 시간이 있는 임대, 원자적 소유권 이전, 그리고 실행 전의 또 다른 외부
확인이 필요합니다.

## 선택 사항: 커뮤니티 구현

Agent Enhancer Utilities는 이 애플리케이션 수준 패턴을 구현한 커뮤니티 사례 중 하나입니다.
플래너는 복구 방식을 선택하고, 체크포인트는 클레임 및 불확실한 결과 상태를 기록합니다. 도메인 도구 또는 MCP
서버가 실제 작업을 수행하고 검증합니다. 이 서비스는
MCP 사양의 일부가 아니며 이 학습에 필수도 아닙니다.
이 학습에 필요한 것은 아닙니다.

| 학습 개념 | Agent Enhancer 구성 요소 | 중요한 한계 |
| --- | --- | --- |
| 복구 계획 | `workflow-guard-planner` | 도메인 도구를 호출하지 않음 |
| 클레임 및 복구 | `workflow-checkpoint` | `external_proof` 상태 유지 `false` |
| 사이드카의 정확한 재실행 | `lab.invoke_tool` | 별도의 멱등성 키 사용 |
| 실제 작업 검증 | 대상 검색/읽기 확인 | 도메인 MCP가 담당 |

사이드카 호출 하나를 정확히 재시도하기 위해 `lab.invoke_tool` 는 외부
`idempotency_key`를 받습니다. 이 키는 사이드카 호출을 식별하며
티켓에 사용되는 `operation_key` 키가 아닙니다.

태그가 지정된 공개 계약과 선택 사항인 네트워크 예제는
여기에서 확인할 수 있습니다:

- [Reliability Sidecar Contract v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Planner 및 mock-domain 예제](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

이 링크는 애플리케이션 패턴을 보여줍니다. 링크는 호스팅 서비스가
MCP를 준수한다고 주장하지 않으며 `2026-07-28`체크포인트 상태는 티켓에 대한 외부 증거로 간주되지
않습니다.

## 프로덕션 체크리스트

- [ ] 첫 번째 외부 시도 전에 작업 키를 만들고 저장합니다.
- [ ] 키를 호출자, 도구 버전 및 정규화된 입력 해시에 연결합니다.
- [ ] 기존 키에 다른 입력이 사용되면 거부합니다.
- [ ] 공유 저장소의 원자적 작업으로 소유자 하나만 허용합니다.
- [ ] 다운스트림 공급자가 멱등성을 지원하면 키를 전달합니다.
- [ ] 다른 쓰기를 시도하기 전에 불확실한 결과를 조정합니다.
- [ ] 전체 재시도 기간 동안 검증된 결과와 증거를 보관합니다.
- [ ] 외부 결과를 안전하게 확인할 수 없으면 검토를 위해 중단합니다.

## 요약 및 다음 단계

시간 초과가 발생하면 쓰기 결과를 알 수 없게 됩니다. 작업 키를 안정적으로 유지하고,
대상의 기록을 검증하며, 증거가 없거나
충돌하면 중단하세요. 로컬 샘플은 애플리케이션 수준의 복구를 보여줄 뿐, MCP
엔드포인트나 완전한 프로덕션 구현을 보여주는 것은 아닙니다.

이전: [MCP 개발 모범 사례](../README.md).
다음: [사례 연구](../../09-CaseStudy/README.md).

## 참고 자료

- [MCP 사양 `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` 도구 가이드](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [MCP Tasks 확장](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` 구독](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` 취소](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` 변경 로그](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [JSON-RPC 2.0 사양](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->