# MCP를 통해 실시간 데이터 처리

> 이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

실행 가능한 예제는 Python을 사용합니다 **3.13.17** 및 `mcp` **2.3.0** 의
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5단계 · 고급 · 예상 소요 시간 60~120분**, 설정, 다운로드
및 클라우드 프로비저닝은 제외합니다. 먼저 [모듈 09](../../09-CaseStudy/README.md)
를 완료하고 [로컬 테스트 환경](../README.md#run-and-validate).
브로커는 애플리케이션 간에 이벤트를 수신하고 배포하는 서비스입니다.
Pulsar 구독은 소비자가 메시지를 공유하고 확인하는 방식을 정의합니다.
서버 전송 이벤트 (SSE) 는 서버가 HTTP를 통해 이벤트를 전송하는 방식입니다.

## 학습 목표

- 브로커 데이터 스트리밍과 MCP 응답 스트리밍을 구분합니다.
- 요청 범위의 진행 상황과 함께 제한된 이벤트 배치를 처리합니다.
- 백프레셔, 취소, 순서 지정 및 재생 정책을 적용합니다.
- 작업 핸들, 구독, 요청 진행 상황 중에서 선택하고
  각 항목의 실패에서 복구합니다.
- Kafka/Pulsar 통합을 상호 운용 가능한 MCP 엔드포인트 뒤에 설계합니다.

## 예제 실행

다음으로 시작합니다 `stream_observations` 에서
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). 이 프로그램은 합성 관측값 1~10개를 처리하고, 각 항목 처리 후 진행 상황을 보고하며, 최종
구조화된 결과를 반환합니다. 합성 값은 명시적인 테스트 고정값이며,
브로커 장애 시 사용하는
프로덕션 대체값이 아닙니다.

실행 결과에서 `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

테스트는 공식 SDK를 통해 호출하고, 관측값의 순서와 진행 상황 업데이트
세 개를 확인하며 최종 결과도 검사합니다. `resultType: "complete"`.
클라이언트 출력에서 관측값 세 개가 포함된 결과를 찾으세요. 관측값의
시퀀스 값은 `0`, `1`이고 `2`입니다. Python 가져오기에 실패하면
다음에서 환경을 활성화하세요: [모듈 설정](../README.md#run-and-validate).
이 [큐 어댑터](../../../../05-AdvancedTopics/samples/queue_transport.py) 는 제한된
1개 메시지 큐와 결정론적인 전송 정리를 보여 줍니다.

## 서로 다른 세 가지 스트림

| 스트림 | 목적 | 수명 |
| --- | --- | --- |
| 브로커 토픽 | 지속성 이벤트 및 체크포인트 | MCP와 무관 |
| 도구 응답/진행 상황 | 하나의 작업에 대한 작업 상태 보고 | 해당 요청 |
| `subscriptions/listen` | 선택적으로 활성화되는 변경 알림 | 단일 POST 스트림 |

임의의 원격 분석 데이터를 MCP 리소스 변경 알림으로 보내거나, 일반 브로커 구독처럼 도구 요청을
무기한 열어 두지 마세요. 애플리케이션에 적합한 제한된
쿼리, 스냅샷 또는 서버가 발급한 커서 핸들을 노출하세요.
핸들은 만료 및 취소할 수 있어야 하며, 사용할 때마다 권한을 확인해야 합니다.

MCP에는 연결 전체에 적용되는 초기화나 프로토콜 세션이 없습니다. 응답
스트림이 끊기면 진행 중인 요청은 손실됩니다. 현재 Streamable HTTP는 SSE
이벤트 ID를 통해 재개되지 않으며 `Last-Event-ID`도 마찬가지입니다. 애플리케이션 커서는
의도적인 재생을 지원할 수 있지만, 전송 수준의 재개 기능은 아닙니다.

## 나중에 다시 물어볼까요, 변경되면 알려 달라고 할까요, 아니면 진행 상황을 알려 달라고 할까요?

클라이언트가 단순히 응답을 기다릴 수 없을 때는 다음 세 가지
질문 중 하나를 하는 것입니다. MCP 2026-07-28은 각각 다른 메커니즘으로 답하며,
각 메커니즘은 서로 다른 방식으로 실패합니다. "스트리밍"이라는 단어가 아니라
묻고 있는 질문에 따라 선택하세요:

| 패턴 | MCP 메커니즘 | 사용하는 스트림 | 시작하는 주체 | 실패 시 동작 | 클라이언트의 다음 동작 | 실습 |
| --- | --- | --- | --- | --- | --- | --- |
| **나중에 다시 물어보기** | Tasks 확장, `io.modelcontextprotocol/tasks`입니다. 핵심 프로토콜이 아니라 선택적으로 사용하는 베타 확장입니다. 호출하면 작업 핸들이 반환되고, 이후 `tasks/get`, `tasks/update`및 `tasks/cancel`. | 열려 있는 스트림은 없습니다. 각 폴링은 자체 응답이 있는 짧은 요청입니다. | 클라이언트가 확장을 선언합니다. 서버는 요청별로 핸들을 반환할지 결정합니다. | 다른 호출자의 `tasks/get` 는 `-32602`를 받습니다. 작업이 여전히 `tasks/cancel` 진행 중일 때 `working`. | 로 확인됩니다. 작업 ID를 영구 저장소에 보관하고, 작업이 최종 상태에 도달할 때까지 `pollIntervalMs` 간격으로 폴링하세요. | [Tasks 실습](../mcp-tasks/README.md#run-the-lab) |
| **카탈로그가 변경되면 알려 주기** | 핵심 프로토콜의 `subscriptions/listen`이며, `toolsListChanged` 또는 `resourceSubscriptions`와 같은 필터, 확인 응답, 구독 ID가 붙은 알림을 사용합니다. | 수신 요청 자체의 장기 응답 스트림입니다. | 원하는 알림 유형을 지정하는 클라이언트입니다. | 스트림은 `subscriptions/listen` 결과 없이 종료됩니다. 스트림이 중단된 동안 발생한 변경 사항은 재생되지 않습니다. | 새 요청 ID로 다시 수신하고 새 확인 응답을 기다린 다음, 의존하는 항목을 다시 읽으세요. | [구독 실습](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **이 요청의 진행 상황을 알려 주기** | 핵심 프로토콜의 `notifications/progress`와 요청이 전송한 `progressToken` 에 일치하는 `_meta`. | 해당 단일 요청의 응답 스트림입니다. | 를 보내는 클라이언트입니다. 서버는 진행 상황을 보고할지 결정합니다. `progressToken`를 보내면 됩니다. | 진행 상황이 2/2에 도달한 뒤 응답이 손실됩니다. 스트림을 재개하거나 응답을 다시 전달하는 기능은 없습니다. | 결과를 다시 읽어 확인하거나, 새 요청 ID로 새 요청을 보내세요. 쓰기 작업에는 작업 키를 함께 보내세요. | [구독 실습, 호출 스트림](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

두 메커니즘을 함께 사용할 수 있습니다. 구독 실습은 수신 스트림을 열어 둔 채
진행 상황을 보고하는 도구를 호출하며, 클라이언트는 두 가지를
구분합니다. 구분 기준은 `subscriptionId` 및 `progressToken`.

### 트레이스 캡처 및 확인

아래의 각 실패 트레이스는 손으로 작성한 예제가 아니라, 실습 자체의 서버 코드를 실제로 실행해 얻은 결과입니다.
실습의 서버 코드를 실제로 실행해 얻은 결과입니다. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) 는
각 시나리오를 별도의 Python 프로세스에서 실행하고, 모든 메시지를 기록한 다음
한 가지 장애를 주입합니다. 다음에서 `05-AdvancedTopics/mcp-realtimestreaming/traces`실행하세요:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` 두 실습을 다시 실행하고 새 캡처를 저장된
고정값과 비교합니다. 다음을 출력합니다: `Checked 3 fixtures: a fresh capture of each lab matches.`
스크립트를 `--check` 와 함께 실행하면 실습 변경 후 고정값을 다시 작성합니다.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) 는 저장된 고정값만 읽으므로
네트워크가 필요하지 않습니다. 실행을 마치면 `Ran 19 tests` 및 `OK`을 출력하며, 각 테스트의 이름은
와 같이 확인하는 주장을 나타냅니다.
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

각 발췌 내용은 메시지당 한 줄로 간추렸습니다:

- `->` 는 클라이언트에서 서버로 보내는 메시지, `<-` 는 서버에서 클라이언트로 보내는 메시지, `XX` 는 서버
  메시지이며 테스트 릴레이가 이를 삭제했습니다.
- `#` 줄은 클라이언트 앱이 확인한 내용이나 실습에서 수행한 단계를 보여 줍니다.
- 발췌 내용에는 `jsonrpc`및 요청별 `_meta` (프로토콜 버전,
  클라이언트 정보와 기능), 캐시 힌트, TTL, 작업 타임스탬프,
  `isError: false`, 콘텐츠 `type`, 리소스의 `uri` 및 `mimeType` 가
  읽기 결과에 포함됩니다. 또한 `server/discover` 및 `tools/list`
  교환도 생략됩니다. 발췌에는 `progressToken` 및 구독 ID가 유지됩니다. 고정값에는
  모든 메시지가 포함되어 있고, `test_readme_excerpts_come_from_the_fixtures`
  는 발췌의 모든 줄을 고정값과 대조합니다.

### 실패 트레이스: 나중에 다시 물어보기

출처: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
에서 캡처했으며, [Python Tasks 실습](../mcp-tasks/solution/python/README.md)
의 메모리 내 Streamable HTTP를 사용했습니다. 각 `->` 및 `<-` 쌍은 하나의 POST와 그에 대한 HTTP 응답입니다. Alice와 Bob은 각각 고유한 베어러
토큰을 사용하는 별도의 클라이언트이므로, 각자 요청 ID 1부터 시작하며
는 임의의 작업 ID를 대체하고, 고정값에는 `server/discover`. `<taskId>`
헤더가 기록되지 않습니다. `Authorization`
헤더가 기록되지 않습니다.

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**이 트레이스가 보여 주는 내용:** 작업 핸들은 자격 증명이 아니며 취소 확인 응답이 작업의 종료를 의미하지도 않습니다. Bob의 요청은 거부되고 Alice의 작업은
상태를 유지하다가 나중에 폴링했을 때
로 나타나며 `working` 가 표시됩니다. `cancelled`.

의 `tasks/get` 응답에서 `resultType: "complete"` 는 응답 자체를 설명하고,
및 `status` 는 작업을 설명합니다. 이러한 규칙은 다음 문서에서 가져왔습니다:
[Tasks 사양](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [작업 취소](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  "성공한 경우 서버는 요청을 빈 결과로 <strong>반드시</strong> 확인해야 합니다." 작업의 관찰 가능한 상태는
  로 "<strong>유지될</strong> 수 있습니다. `working` (또는 다른
  비종료 상태로 남을) 수 있습니다." "취소는
  <strong>협력적으로</strong>: 이루어집니다. 요청은 취소 의사를 알리며, 이를 수락할지와
  언제 수락할지는 서버가 결정합니다."
- [보안 고려 사항](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  "서버는 각 작업 관련 요청에 대해 인증 및 권한 부여 검사를 <strong>반드시</strong> 수행하여 클라이언트가 해당
  작업에 접근할 권한이 있는지 확인해야 합니다."
  작업에 접근할 권한이 있는지 확인해야 합니다."
- [작업 폴링](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  "클라이언트는 작업 ID를 영구 저장소에 **저장하는 것이 좋습니다.** 그래야 충돌 또는 재시작 후 폴링을
  재개할 수 있습니다."

"유효하지 않거나 존재하지 않는 `taskId`" 오류에 대해 사양의
[프로토콜 오류](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
에서는 "서버는 이 오류를 <strong>반드시</strong> 반환해야 합니다. `tasks/get`", 즉 `-32602`를 의미합니다. 다른 호출자의 작업에 대한 오류는
사양에 정의되어 있지 않습니다. 동일한
`-32602` 오류를 반환하는 것은 실습에서 사용하는
[방식이므로](../mcp-tasks/README.md#practice-in-this-lab)호출자는 다른 사람의 작업이 존재하는지 알 수 없습니다. 사양에 따르면 클라이언트는
를 호출한 뒤 폴링을 중단할 수도 있습니다. 결과가 중요하다면 계속
하세요. `tasks/cancel`작업은 여전히
로 완료될 수 있습니다. `completed`.

### 실패 트레이스: 카탈로그가 변경되면 알려 주기

출처:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
에서 캡처했으며, [구독 실습](../../03-GettingStarted/19-subscriptions/README.md)
의 공식 SDK 메모리 내 스트림을 사용했습니다. 이 스트림은
stdio와 동일한 메시지를 전달합니다. `A`, `writer`및 `B` 는 하나의 서버에 연결된 세 개의 클라이언트 연결이며,
하나의 보드를 사용합니다. 요청 ID는 SDK 자체에서 생성되며, 마스킹된 값은 없습니다.

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**이 트레이스가 보여 주는 내용:** 새 수신 스트림은 새 ID와 새 확인 응답을 받지만, 놓친 변경 사항은 받지 않습니다. 클라이언트는
보드를 다시 읽어야만 변경 사항을 알 수 있으며, 보드의 리비전은 0에서 1로 바뀌었습니다.
`Missed during disconnect` 리비전 0에서 리비전 1로 바뀌었습니다.
리비전 0에서 리비전 1로 바뀌었습니다.

다음 문서에서 가져온 규칙입니다:
[구독](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
페이지:

- [확인 응답](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  "서버는 <strong>반드시</strong> 구독 ID를 포함하는 `notifications/subscriptions/acknowledged` 첫 번째 메시지를
  다음에서 보내야 합니다: `_meta` 에서
  `io.modelcontextprotocol/subscriptionId`".
- [정상 종료](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  완료 결과 없이 전송이 종료되면 "예기치 않은 연결 끊김을 의미하며, 클라이언트는 이를
  로 처리할 **수 있습니다.** 재연결의 계기로 삼을
  수 있습니다." stdio의 경우 "클라이언트는 구독을 다시 설정하기 위해 <strong>반드시</strong> 다시 보내야 `subscriptions/listen` 합니다. 재연결 간에는 서버가 구독 상태를
  유지하지 않습니다."
  유지하지 않습니다."

새 스트림은 놓친 변경 사항을 재전달하지 않으므로, 새 확인 응답을 받은 뒤 다시 읽어 클라이언트가 최신 상태를 따라잡습니다. 실습은 하나의 리소스 업데이트를 구독합니다.
클라이언트가 최신 상태를 따라잡습니다. 실습은 하나의 리소스 업데이트를 구독합니다.
의 업데이트를 구독합니다. `toolsListChanged`, `promptsListChanged`및
`resourcesListChanged` 필터는 동일한 수신 스트림, 확인 응답,
복구 방식을 사용하지만 이 트레이스에서는 이를 테스트하지 않습니다.

### 실패 트레이스: 이 요청의 진행 상황을 알려 주기

출처: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
에서 캡처했으며, 구독 실습의 `import_tasks` 및 `add_task` 도구를
동일한 메모리 내 스트림에서 사용했습니다. 연결 `C` 에는 이미 수신 스트림이
`listen-1` 열려 있습니다. 릴레이는 두 가지 응답을 삭제합니다: `import_tasks` 이후의 결과와
키가 지정된 `add_task`요청에 대한 응답입니다. SDK의
1초 제한 시간이 지나면 `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**이 트레이스가 보여 주는 내용:** 진행 상황은 2/2에 도달했지만 응답이 도착하지 않았으므로
진행 상황은 작업이 진행 중임을 클라이언트에 알렸지만, 어떻게 끝났는지는 알려주지 않았다. 클라이언트는
가져오기의 결과를 읽어 확인하고, 쓰기를 새 요청으로 다시 시도한다
(ID 4이지 3이 아니다) 동일한 작업 키를 사용하며, 서버는 이를
두 번 적용하지 않는다.

이 규칙은 사양에서 가져온 것이다:

- [변경 기록, 주요 변경 사항 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "요청 범위 알림(예: `notifications/progress` 및
  `notifications/message` 은 계속해서 자신이 관련된
  요청의 응답 스트림으로 전송되며, 해당 요청과 관련 없는 `subscriptions/listen` 스트림으로 전송되지 않는다."
- [변경 기록, 주요 변경 사항 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "응답 스트림이 끊기면 처리 중인 요청이 유실된다. 클라이언트는 <strong>반드시</strong>
  새 요청 ID를 사용해 새 요청으로 다시 전송해야 한다."
- [진행 상황](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "진행 상황 알림은 <strong>반드시</strong> 완료 후 중단해야 한다."
- [취소](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  stdio에서는 "클라이언트가 <strong>반드시</strong> 요청 ID를 참조하는 `notifications/cancelled`
  알림을 보내야 한다." Streamable HTTP에서는 "
  SSE 응답 스트림을 닫는 것이 취소 신호다."

이 메모리 내 스트림에서는 stdio에서와 마찬가지로 listen 업데이트와 progress가
하나의 채널을 공유하므로, `subscriptionId` 그리고 `progressToken` 이 둘을 분리한다. Streamable HTTP에서는
진행 상황이 `tools/call` POST 자체의 SSE
응답 스트림을 통해 전송된다. `-32001` 은 사양 오류가 아니라 Python SDK의 타임아웃 코드다: 변경 기록에서는
변경 기록에서는 `-32000` 을 `-32019` 구현 정의에 맡긴다. 여기서
`operation_key` 인수는 실험실의 엔지니어링 관행이지 프로토콜 기능이 아니다. 자세한 내용은
을 참조한다. [안정성 사이드카](../../08-BestPractices/reliability-sidecars/README.md).

## 도구 뒤에 Kafka 또는 Pulsar 연결하기

표준 MCP 서버를 공개 인터페이스로 유지하고 브로커를
내부에서 소비자로 사용한다. Kafka의 경우 토픽/파티션 권한 부여,
소비자 그룹 소유권, 오프셋 커밋, 중복 처리를 정의한다. Pulsar의 경우
구독 유형, 확인 응답, 부정 확인 응답 및
재전송 정책을 정의한다. 모델이 제공한 토픽이나 구독을 허용 목록을 벗어나는 데
사용하지 않는다.

내부 큐의 크기를 제한하고, 메모리를 무한정 사용하는 대신 백프레셔를 적용한다.
데드라인과 취소를 전파하고, 수명 주기
정리 과정에서 소비자를 닫는다. 메시지 수신 확인과 처리가 성공했다는 확인을 분리한다.
애플리케이션 불변 조건이 충족된 후에만 안전한 체크포인트를 기록한다.
MCP나 브로커 어느 쪽도 부수 효과를 자동으로 정확히 한 번만 실행되게 해주지는 않는다.

IoT에서는 이벤트 시간을 사용하고 늦게 도착하는 측정값을 허용한다. 금융 또는 운영상의
의사결정에서는 지연 시간이 낮다고 정확한 것은 아니므로, 오래된 데이터와
순서가 뒤바뀐 데이터에 대한 정책을 정의한다. 분석에서는 재생/백필 워크로드를
대화형 요청과 분리하고 공유 할당량을 보호한다.

## 한계 검증 및 근거

합성 관측 데이터 생성기를 직접 관리하는 브로커로 교체하되,
도구 인터페이스는 제한된 상태로 유지한다. 중복 및 순서가 뒤바뀐 이벤트, 소비자
실패, 만료된 커서, 취소, 내부 큐가 가득 찬 상황을 테스트한다. 요청 지연 시간뿐 아니라
이벤트의 종단 간 경과 시간도 측정한다.

로컬 예제는 MCP 경계를 검증하지만, 실시간
Kafka/및 Pulsar 연결, 내구성 있는 재생, 클라우드 배포, 처리량 또는 완전한
이벤트 처리 플랫폼을 입증하지는 않는다. 프로비저닝된 브로커로 이를 테스트한다.

실패 추적에는 메모리 내 전송 방식과 가짜 시계를 사용한다. 실제 네트워크 단절이나
진행 상황을 전송하는 도중 Streamable HTTP 응답 스트림이 끊기는 상황, 또는
C# Tasks 실습은 보여주지 않는다.

## 점검 및 정리

도구 호출 한 번에서 나온 진행 상황 스트림은 내구성 있는 브로커 구독인가?
아니다. 해당 요청에 속한다. 내구성 있는 재생과 체크포인트는 별도의
애플리케이션 및 브로커 문제다. 로컬 예제는 제한된
합성 배치를 처리할 뿐, 실시간 이벤트를 처리하지 않는다.

서버가 다음을 확인 응답했다 `tasks/cancel`. 작업이 중단되었을까? 꼭
그렇지는 않다. 취소는 협력적으로 이루어지므로 결과가
중요하다면 계속 폴링한다. 그리고 listen 스트림이 끊기면 다시 listen하고 다시 읽는다. 새
스트림은 놓친 내용을 재생하지 않는다.

## 다음 내용

**이전:** [웹 검색](../web-search-mcp/README.md) ·
**다음:** [실시간 웹 검색](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->