# MCP 도구의 안전한 재시도: 안정성 사이드카 패턴

응답이 없다고 해서 작업이 수행되지 않은 것은 아닙니다. 지원 티켓 도구가
티켓을 생성한 뒤 `T-0001` 클라이언트가
결과를 확인하기 전에 연결이 끊길 수 있습니다. 클라이언트가 무작정 재시도하면 다음 티켓을 생성할 수 있습니다: `T-0002`.

이 레슨에서는 불확실한 결과를 알아보고, 의도한 작업에 하나의 안정적인
식별자를 유지하며, 재시도하기 전에 티켓 시스템을 확인하는 방법을
배웁니다. 함께 제공되는 Python 실습은 표준 라이브러리와
SQLite를 사용해 로컬에서 실행됩니다.

> 이 레슨의 대상 버전: [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 중급. **소요 시간:** 설정 및 다운로드 시간을 제외하고 60~120분.
이 선택 과정은 다음 내용을 이어서 다룹니다: [MCP 개발 모범 사례](../README.md);
먼저 해당 문서 조회를 완료하세요. Python 코드를 읽고
명령을 실행하며 MCP 도구와 JSON 객체를 알아볼 수 있어야 합니다. 클라우드 계정이나
모델 API 키는 필요하지 않습니다.

## 학습 목표

이 레슨을 마치면 다음을 할 수 있습니다:

- 응답이 유실되어도 쓰기 작업이 실패했다는 증거가 되지 않는 이유를 설명합니다.
- 작업 키를 요청, 태스크 또는 티켓 ID와 구분합니다.
- 제공된 테스트를 사용해 무조건적인 재시도와 보호 장치를 적용한 재시도를 비교합니다.
- 결과를 대조 확인해야 할 때와 재시도하지 않고 중단해야 할 때를 판단합니다.
- 태스크, 구독, 진행 상황에 대한 프로토콜 복구와
  직접 구현한 사이드카 복구를 구분합니다.

## 타임아웃이 '결과를 알 수 없음'을 의미하는 이유

클라이언트가 다음 도구를 호출하면서 `create_support_ticket` 작업 키로 다음 값을 사용한다고 가정해 봅시다:
`op-login-ticket-0001`. 작업 키는 하나의
의도된 작업을 나타내는 안정적인 식별자로, 해당 작업을 재시도해야 할 때 다시 사용합니다:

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

티켓이 커밋된 후 결과가 도착하기 전에 연결이 끊어집니다.
클라이언트는 응답이 없다는 사실만 알 뿐
티켓이 없는지는 알 수 없습니다. 작업 키를 재사용하면 도구가
`T-0001` 을 생성하는 대신 찾아 반환할 수 있습니다: `T-0002`.

## 안정성 사이드카의 역할

안정성 사이드카는 도구를 둘러싼 복구 상태를 유지하는
애플리케이션 코드입니다. 라이브러리, 미들웨어, 데이터베이스 기반 서비스 또는
도구 구현의 일부일 수 있습니다. 별도 프로세스일 필요는 없으며
MCP 프로토콜 기능도 아닙니다.

사이드카의 역할은 네 가지입니다:

1. 외부 시스템을 호출하기 전에 의도한 작업을 저장합니다.
2. 하나의 워커만 해당 작업의 소유권을 확보하도록 합니다.
3. 충돌 후 복구할 수 있을 만큼 충분한 상태를 기억합니다.
4. 결과가 불확실할 때 외부 시스템을 확인합니다.

MCP `2026-07-28`에서 MCP에는
프로토콜 수준의 세션이 없으므로 작업 키는 영구적인 애플리케이션 상태에
뒷받침되는 일반적인 도구 인수입니다. 같은 패턴은 이전
MCP 버전에서도 작동합니다.

## 서로 다른 문제를 해결하는 네 가지 ID

이 식별자들은 서로 관련되어 있지만 상호 대체할 수는 없습니다:

| 식별자 | 식별 대상 | 재시도 후에도 유지되는가? |
| --- | --- | --- |
| JSON-RPC ID | 하나의 요청과 응답 | 아니요. 새 요청 ID를 사용합니다. |
| MCP Task ID | 하나의 장기 실행 태스크 | 예. 폴링을 위해 유지합니다. |
| 작업 키 | 하나의 의도된 작업 | 예. 해당 작업에 재사용합니다. |
| 티켓 ID | 저장된 결과 | 예. 검증 후 반환합니다. |

진행 상황 알림과 추적 컨텍스트는 요청을 관찰하는 데 도움이 됩니다.
취소는 작업 중단을 요청합니다. 이들 중 어느 것도 중복 티켓을 방지하지는 않습니다.

## 보호 장치 구축하기

첫 번째 도구 호출 전에 작업 키를 생성하고
워크플로와 함께 저장합니다. 동일하게 의도된 티켓을 생성하려는 모든 시도에는 같은 키를 사용합니다:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

의도가 다른 티켓에는 새 키를 사용합니다. 운영 환경에서는 키에 고객 데이터를 넣는 대신
내용을 알 수 없고 추측하기 어려운 값을 생성하세요.

다음은 헬퍼를 감싸는 어댑터를 위한 MCP 도구 정의 제안입니다.
아래 실습은 일반 Python 메서드를 호출합니다. 이
정의를 등록하거나, 스키마를 검증하거나, MCP 통신 엔드포인트를 노출하지 않습니다.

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

인증된 호출자의 ID는 모델이 제공하는 도구 입력이 아니라
서버 컨텍스트에서 가져옵니다. 저장된 각 작업의 범위는 다음으로 한정합니다:

- 해당 호출자, 테넌트 또는 서비스 계정
- 도구 이름과 버전
- 외부 작업을 정의하는 정규화된 입력의 해시

입력 해시는 '이번 재시도가 같은 티켓을 요청하는가?'라는
간단한 질문에 답합니다. 키가 이미 다른 제목에 속해 있다면 호출을 거부하세요.
입력이 바뀌었는데 이전 결과를 반환하면 계약 오류가 숨겨집니다.

하나의 원자적 데이터베이스 작업으로 소유권 확보 정보를 저장하세요. '원자적'이라는 것은 두 워커가
모두 빈 레코드를 보고 동시에 소유자가 될 수 없음을 뜻합니다. 다른 서버 인스턴스가
재시도를 받을 수 있다면 프로세스 내부 잠금만으로는 충분하지 않습니다.

워크플로는 작업이 다음 상태일 때 키를 생성합니다: `planned`. 그런 다음 예제는
다음 상태를 영구 저장합니다:

- `claimed`: 한 워커가 작업을 예약했습니다.
- `completed`: 티켓 시스템이 결과를 반환했습니다.
- `verified`: 티켓 시스템을 조회하여 결과를 확인했습니다.

충돌이 발생하면 티켓이 `claimed` 이미 생성되었더라도 저장된 상태가
그대로 남을 수 있습니다. 외부 증거로 확인되기 전까지 종료되지 않은 모든 소유권 확보 상태를
불확실한 것으로 취급하세요. 다음 상태가 `claimed` '아무 일도 일어나지 않았다'는 뜻이라고 가정하지 마세요.

## 재시도하기 전에 복구하기

도구 호출이 실패하면 다른 외부 쓰기 요청을 보내기 전에
무엇이 확인되었는지 판단하세요:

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

티켓 API를 호출하기 전에 실패한 유효성 검사는 결과가 알려진 실패입니다.
동일한 잘못된 입력을 재시도하지 말고 먼저 수정하세요. 수정으로 인해
의도한 티켓이 바뀐다면 새 작업에 사용할 새 키를 생성하세요.

요청이 티켓 시스템에 도달했을 가능성이 있다면 먼저 대조 확인하세요.
대조 확인이란 저장된 소유권 확보 정보와 최종 기준이 되는 티켓
레코드를 비교하는 것을 뜻합니다. 일치하는 레코드가 정확히 하나 발견되면 기존 티켓을 반환하세요.
티켓이 없다는 사실이 확실하고 다운스트림 계약이
재시도의 안전을 보장할 때만 재시도하세요.

'찾을 수 없음'이 항상 확정적인 것은 아닙니다. 최종적 일관성을 보이는 검색을 제공하는 업체라면
정해진 시간 동안 기다린 후 다시 확인해야 할 수 있습니다. 시스템을
검색할 수 없거나 결과가 서로 충돌하거나 재시도 시 중복을 안전하게
제거할 수 없다면 중단하고 다음을 보고하세요: `outcome unknown`. 여기서 중단하는 것은 때로
'안전하게 실패하기'라고 합니다. 워크플로가 추측을 거부하는 것입니다.

## 증거, Tasks, 취소

도구 응답은 도구가 보고한 내용을 나타냅니다. 저장된 체크포인트는
워크플로가 기록한 내용을 나타냅니다. 가장 강력한 증거는 결과를 소유한
시스템에서 나옵니다. 이 예에서는 티켓 시스템을 조회해 정확히 하나의
일치하는 티켓을 찾는 것입니다.

위험도에 맞는 증거를 사용하세요. 위험이 낮은 알림에는 제공업체 메시지 ID로
충분할 수 있습니다. 결제, 배포, 파괴적인 작업에는
제공업체 상태, 원장 또는 수동 검토 증거가 필요할 수 있습니다.

MCP Tasks 확장은 장기 실행 작업에서 이 패턴을 보완합니다. Task
ID를 사용하면 연결이 끊긴 후 클라이언트가 폴링을 재개할 수 있지만, 티켓 자체를 식별하거나
중복 제거하지는 않습니다. Tasks를 사용할 때 식별자들은
다음과 같이 연결됩니다:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

취소는 협조적으로 이루어지며 롤백이 아닙니다. 취소가 확인된 후에도
티켓이 생성될 수 있으므로 불확실한 결과는 여전히
대조 확인해야 합니다.

## 각 대기 방식에서 복구하기

사이드카는 내 쓰기 작업이 수행되었는지에 답합니다. MCP 2026-07-28은
클라이언트가 작업을 기다리는 세 가지 다른 방법을 제공하며, 각각 실패 양상이 다릅니다.
어느 것도 그 질문에 대신 답해 주지는 않습니다:

| 패턴 | MCP 메커니즘 | 사용하는 스트림 | 시작 주체 | 실패 시 발생하는 일 | 클라이언트의 다음 조치 | 실습 |
| --- | --- | --- | --- | --- | --- | --- |
| **나중에 다시 확인** | Tasks 확장 `io.modelcontextprotocol/tasks`: 핵심 프로토콜이 아니라 사용을 명시적으로 선택하는 베타 확장입니다. 호출은 다음을 사용해 폴링할 태스크 ID를 반환합니다: `tasks/get`. | 열린 채로 유지되는 스트림은 없습니다. 각 폴링은 별도의 요청입니다. | 클라이언트가 확장 사용을 선언합니다. 서버는 요청마다 태스크를 반환할지 결정합니다. | 태스크가 아직 `tasks/cancel` 상태일 때 다음 요청이 확인됩니다: `working`. | 태스크 ID를 작업 키와 함께 보관합니다. 취소 후 다시 쓰기 전에 대조 확인합니다. | [Tasks 실습](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **카탈로그 변경 알림** | 핵심 프로토콜: `subscriptions/listen`. | 수신 요청의 장기 유지 응답 스트림. | 클라이언트가 원하는 알림 유형을 지정하여 시작합니다. | 스트림이 결과 없이 종료됩니다. 중단된 동안 발생한 변경은 재전송되지 않습니다. | 새 요청 ID로 다시 수신한 다음, 의존하는 레코드를 다시 읽습니다. | [구독 실습](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **요청 진행 상황 알림** | 요청의 `notifications/progress` 에 사용하는 핵심 프로토콜 `progressToken`. | 해당 요청의 응답 스트림. | 클라이언트가 다음을 전송하여 시작합니다: `progressToken`. 서버는 보고 여부를 선택합니다. | 쓰기 작업이 실행된 후 응답이 유실됩니다. | 새 요청 ID와 <strong>동일한</strong> 작업 키로 새 요청을 보냅니다. | [구독 실습](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

두 계층을 구분하세요:

- **프로토콜 메커니즘은** 다음에 사용할 요청, 스트림 또는 핸들을 결정합니다.
  유실된 응답은 재개할 수 없습니다. '응답 스트림이 끊어지면 진행 중인
  요청이 유실되며, 클라이언트는 <strong>반드시</strong> 새 요청 ID를 사용하여 새 요청으로
  다시 발행해야 합니다' ([변경 로그](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  수신 스트림이 끊어진 후에도 변경 사항을 계속 받으려면 새 스트림을 열어야 하며,
  태스크 ID가 있으면 다시 폴링할 수 있습니다.
- **로컬 사이드카 복구는** 엔지니어링 관행으로, 작업 키,
  원자적 소유권 확보, 원본 시스템과의 대조 확인,
  결과를 알 수 없을 때 중단하는 것을 포함합니다. 이 계층만이 재시도로 인해 다음이 생성되는 것을 막습니다:
  `T-0002`. 프로토콜의 동작과 관계없이 사용자 코드에서 실행됩니다.

아래 추적은 메모리 내 전송을 사용한 실습의 실제 실행 결과이므로
실제 네트워크 연결 끊김을 보여 주지는 않습니다.
[실시간 스트리밍 레슨](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
에는 각 추적의 전체 내용과 이를 캡처하고 확인하는 명령이 나와 있습니다.
각 발췌문은 메시지당 한 줄씩 표시하며, `->` 는 클라이언트에서 서버로 보내는 메시지, `<-`
는 서버에서 클라이언트로 보내는 메시지, `XX` 는 테스트 릴레이가 버린 응답, `#` 는
클라이언트 앱이 확인한 내용을 나타냅니다. 발췌문에서는 `jsonrpc`, 요청 메타데이터 및
일부 결과 필드를 생략했습니다. 해당 레슨에 모든 생략 항목이 나열되어 있습니다.

### 취소 확인은 롤백이 아닙니다

출처: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
여기서 `<taskId>` 는 무작위 ID를 가립니다:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**보여 주는 내용:** 서버가 취소를 확인했지만 다음 폴링에서도 여전히
다음 상태가 표시되었습니다: `working`.
[Tasks 사양](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
에서는 확인 응답 후 상태가 "<strong>계속</strong> 다음 상태로 남을 수 있으며, `working` (또는 다른 종료되지 않은 상태)
취소가 적용되기 전에 작업이 완료되었다면 <strong>최종적으로</strong> 다음과 다른 종료 상태에 도달할 수도 있다고 설명합니다:
`cancelled` . 해당
작업이 티켓 쓰기였다면 여전히 대조 확인해야 합니다.

### 놓친 변경은 재전송되지 않습니다

출처: [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
연결 `A`의 수신 스트림 `listen-1` 이 끊어진 후:

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**보여 주는 내용:** 새 스트림에는 새 ID와 새 확인 응답이 있지만,
열린 스트림이 없을 때 반영된 쓰기 내용은 조회를 통해서만 확인됩니다.
알림은 변경 로그가 아니라 원본 시스템을 읽으라는
신호로 취급하세요.

### 응답이 유실되면 동일한 작업 키가 필요합니다

출처: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
여기서 테스트 릴레이는 키가 지정된 다음 요청의 응답을 버립니다: `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**보여 주는 내용:** 이것은 `T-0001` 사례를 실제 MCP 메시지로 나타낸 것입니다. 쓰기 작업은
응답이 유실되기 전에 실행되었습니다. 재시도는 새 요청이지만 (ID 4) 같은
작업 키를 사용하므로 서버는 두 번째 태스크를 추가하는 대신
원래 결과를 반환합니다. `-32001` 는 사양 오류가 아니라 Python SDK 자체의 타임아웃 코드입니다.

## 실패 주입 실습 실행하기

예제는 두 개의 SQLite 파일을 사용합니다. 하나는 작업 저장소를,
다른 하나는 외부 티켓 시스템을 나타냅니다. 두 파일에 걸친 트랜잭션은
없습니다. 티켓이 커밋된 후 사이드카가 완료를
기록하기 전에 실패가 주입됩니다.

직접 호출하는 Python 메서드는 `caller_id` 을 인증된 서버 컨텍스트를 대신하는 값으로 받습니다.
모델이 제어하는 MCP 입력 스키마에 `caller_id` 을 추가하지
마세요.

테스트를 실행하기 전에 결과를 예측해 보세요:

| 경로 | 재시도 후 결과 | 티켓 수 |
| --- | --- | --- |
| 무조건적인 재시도 | 다음 티켓을 생성합니다: `T-0002` 다음 티켓의 응답을 잃은 후: `T-0001` | 2 |
| 가드가 적용된 재시도 | 찾아 반환 `T-0001` | 1 |

표준 모듈과 함께 Python 3.13을 설치합니다. 저장소 `sqlite3` 의
루트에서 다음을 실행합니다:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

Windows에서는 PowerShell에서도 같은 명령을 사용할 수 있습니다. 필요한 경우
`python` 로 `py -3.13`바꾸세요. 명령은 `Ran 6 tests` 와 `OK`.
로 끝납니다. 임시 SQLite 파일을 만들고 테스트 후 삭제합니다.

Python을 찾을 수 없으면 Python 3.13을 설치하고 터미널을 다시 여세요. 명령에서
을(를) 보고한다면 `No module named 'sqlite3'`을(를) 사용하세요. 해당 설치에 SQLite가
포함되어 있어야 합니다. 테스트를 찾지 못하면 현재 디렉터리가
`08-BestPractices/reliability-sidecars/python` 인지 확인하고 명령을 다시 실행하세요.

여섯 가지 테스트에서 다음을 확인할 수 있습니다:

1. 맹목적으로 재시도하면 중복이 생성됩니다.
2. 응답이 손실된 후 재시작하면 영구 저장된 클레임에서 티켓 하나를 복구합니다.
3. 검증된 재시도는 저장된 결과를 재사용합니다.
4. 변경된 입력이나 상충하는 외부 증거는 거부됩니다.
5. 외부 증거가 없는 기존 클레임은 안전하게 중단됩니다.
6. 동시 클레임에서는 소유자가 하나만 허용되며, 검증된 결과는 되돌아가지 않습니다.

샘플을 엽니다:

- [Python 구현](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [결정적 테스트](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

테스트 파일에서 `test_guarded_retry_reconciles_after_response_loss` 을 추적합니다:
첫 호출에서 응답이 손실되는 지점, 재시작된 사이드카가 키를
재사용하는 지점, 그리고 티켓 수와 최종 상태에 대한 어설션을 찾으세요. 이를
와 `test_naive_retry_repeats_a_committed_effect`비교하세요. 그런 다음 같은 작업에 새
키를 사용하면 가드가 무력화되는 이유를 설명하세요.

설명을 확인하세요. 첫 호출은 티켓이 생성된 후 영구 저장되는 `claimed` 레코드
를 남깁니다. 재시작된 사이드카는 같은 키로 티켓을 찾고
를 반환하며 `T-0001`를 기록합니다. 티켓 수는 `verified`로 유지됩니다.
새 키는 다른 작업을 식별하므로 해당 클레임을 복구할 수 없습니다.

이제 `test_existing_claim_without_evidence_does_not_repeat_effect` 와
`test_same_key_with_different_input_is_rejected`을 추적하세요. 각각에 대해
저장된 상태 또는 변경된 입력, 발생한 예외, 그리고 두 번째 티켓이
생성되는지를 기록하세요. 메모를 어설션과 비교하세요. 불확실한 클레임은
을(를) 발생시키고 `OperationInProgress`변경된 입력은 `OperationKeyConflict`,
을(를) 발생시킵니다. 어느 경우에도 티켓을 다시 생성해서는 안 됩니다. 충돌 테스트에서는 불일치하는 외부 증거가
을(를) 발생시키는지도 확인합니다. `ReconciliationConflict`.

마지막으로, 직접 구현할 쓰기 작업이 작업 키를 사용해 대상의
레코드를 조회하는 방식을 구상해 보세요. 대상이 작업의
커밋 여부를 확인할 수 없다면 추측하는 대신 불확실한 결과를
운영자에게 어떻게 알릴지 설명하세요.

이 샘플에서는 오래된 클레임의 임대를 의도적으로 생략했습니다. 프로덕션 인계
정책에는 제한 시간이 있는 임대, 원자적 소유권 이전, 그리고 실행 전
추가 외부 확인이 필요합니다.

## 선택적 커뮤니티 구현

Agent Enhancer Utilities는 이 애플리케이션 수준 패턴을 구현한 커뮤니티 사례 중 하나입니다. 해당
플래너는 복구 방식을 선택하고, 체크포인트는 클레임 및 불확실한 결과 상태를
기록합니다. 실제 작업을 수행하고 검증하는 역할은 여전히 도메인 도구 또는 MCP
서버가 담당합니다. 이 서비스는 MCP 사양의 일부가 아니며 이 강의에
필요하지도 않습니다.

| 강의 개념 | Agent Enhancer 구성 요소 | 중요한 한계 |
| --- | --- | --- |
| 복구 계획 | `workflow-guard-planner` | 도메인 도구를 호출하지 않음 |
| 클레임 및 복구 | `workflow-checkpoint` | `external_proof` 상태를 유지함 `false` |
| 사이드카의 정확한 재생 | `lab.invoke_tool` | 별도의 멱등성 키를 사용함 |
| 실제 작업 확인 | 대상 검색/다시 읽기 | 도메인 MCP가 담당함 |

사이드카 호출 하나를 정확히 재시도하기 위해 `lab.invoke_tool` 는 외부
`idempotency_key`를 받습니다. 이 키는 사이드카 호출을 식별하며
티켓에 사용되는 비즈니스 `operation_key` 키가 아닙니다.

태그가 지정된 공개 계약과 선택적 네트워크 예제는
여기에서 볼 수 있습니다:

- [Reliability Sidecar Contract v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [플래너 및 모의 도메인 예제](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

이 링크는 애플리케이션 패턴을 보여줍니다. 호스팅 서비스가 MCP
를 준수한다고 주장하는 것은 `2026-07-28`아니며, 체크포인트 상태는 결코
티켓에 대한 외부 증거로 간주되지 않습니다.

## 프로덕션 체크리스트

- [ ] 첫 번째 외부 시도 전에 작업 키를 생성하고 저장합니다.
- [ ] 키를 호출자, 도구 버전, 정규화된 입력 해시에 연결합니다.
- [ ] 기존 키에 대해 입력이 변경되면 거부합니다.
- [ ] 공유 저장소의 원자적 작업으로 소유자를 하나만 허용합니다.
- [ ] 다운스트림 제공자가 멱등성을 지원하면 키를 전달합니다.
- [ ] 다시 쓰기 작업을 하기 전에 불확실한 결과를 대조 확인합니다.
- [ ] 전체 재시도 기간 동안 검증된 결과와 증거를 보관합니다.
- [ ] 외부 결과를 안전하게 확인할 수 없으면 검토를 위해 중단합니다.

## 요약 및 다음 단계

시간 초과가 발생하면 쓰기 작업의 결과를 알 수 없게 됩니다. 작업 키를 동일하게 유지하고,
대상의 레코드를 확인하며, 증거가 없거나 상충하면
중단하세요. 로컬 샘플은 애플리케이션의 복구 방식을 보여줄 뿐, MCP
엔드포인트나 완전한 프로덕션 구현을 보여주는 것은 아닙니다.

이전: [MCP 개발 모범 사례](../README.md).
다음: [사례 연구](../../09-CaseStudy/README.md).

## 참고 자료

- [MCP 사양 `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` 도구 지침](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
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