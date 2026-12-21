# MCP를 통해 실시간 데이터 처리

> 이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

실행 가능한 예제는 Python **3.13.17** 및 `mcp` **2.3.0** 의
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5단계 · 고급 · 예상 소요 시간 60~120분**, 설정, 다운로드,
클라우드 프로비저닝은 제외합니다. 다음을 완료하세요 [모듈 09](../../09-CaseStudy/README.md)
을 완료하고 [로컬 테스트 환경](../README.md#run-and-validate).
브로커는 애플리케이션 간에 이벤트를 수신하고 배포하는 서비스입니다.
Pulsar 구독은 소비자가 메시지를 공유하고 확인하는 방식을 정의합니다.
서버 전송 이벤트 (SSE) 는 서버가 HTTP를 통해 이벤트를 보내는 방법입니다.

## 학습 목표

- 브로커 데이터 스트리밍과 MCP 응답 스트리밍을 구분합니다.
- 요청 범위 진행률과 함께 제한된 이벤트 배치를 처리합니다.
- 백프레셔, 취소, 순서 지정, 재생 정책을 적용합니다.
- 작업 핸들, 구독, 요청 진행률 중에서 선택하고
  각 방식의 장애에서 복구합니다.
- Kafka/와 Pulsar를 상호 운용 가능한 MCP 엔드포인트 뒤에 통합하도록 설계합니다.

## 예제 실행

다음으로 시작합니다 `stream_observations` 의
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). 이 예제는 합성 관측값 1~10개를 처리하고, 각 관측값 이후 진행률을 보고하며, 최종
구조화된 결과를 반환합니다. 합성 값은 명시적인 테스트 픽스처이며,
브로커 장애 시 사용하는 프로덕션 대체 수단이 아닙니다.
브로커 장애 시 프로덕션 대체 수단이 아닙니다.

다음 명령으로 `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

테스트는 공식 SDK를 통해 호출하고 관측 순서와 세 번의 진행률 업데이트를 확인하며, 최종
결과를 검사합니다. `resultType: "complete"`.
클라이언트 출력에서 관측값 세 개가 포함된 결과와
시퀀스 값 `0`, `1`및 `2`을 확인하세요. Python 가져오기에 실패하면
환경을 활성화하세요. 환경은 [모듈 설정](../README.md#run-and-validate).
의 [큐 어댑터](../../../../05-AdvancedTopics/samples/queue_transport.py) 는 제한된
단일 메시지 큐와 결정론적인 전송 정리를 보여줍니다.

## 서로 다른 세 가지 스트림

| 스트림 | 목적 | 수명 |
| --- | --- | --- |
| 브로커 토픽 | 내구성 있는 이벤트와 체크포인트 | MCP와 무관 |
| 도구 응답/진행률 | 하나의 작업에 대한 진행 상황 보고 | 해당 요청 |
| `subscriptions/listen` | 선택적으로 활성화하는 변경 알림 | 하나의 POST 스트림 |

임의의 원격 분석 데이터를 MCP 리소스 변경 알림으로 보내거나, 일반적인 브로커 구독처럼 도구 요청을
무기한 열린 상태로 두지 마세요. 애플리케이션에 적합한 제한된
쿼리, 스냅샷 또는 서버가 발급한 커서 핸들을 노출하세요.
핸들은 만료 및 폐기할 수 있어야 하며, 사용할 때마다 권한을 확인해야 합니다.

MCP에는 연결 전체에 걸친 초기화나 프로토콜 세션이 없습니다. 응답
스트림이 끊기면 진행 중인 요청이 손실됩니다. 현재 Streamable HTTP는 SSE 이벤트 ID나
를 통해 재개되지 않습니다 `Last-Event-ID`. 애플리케이션 커서는 의도적인 재생을
지원할 수 있지만, 이는 전송 재개 기능이 아닙니다.

## 나중에 다시 물어보기, 변경 시 알림 받기, 진행 상황 확인하기

클라이언트가 단순히 응답을 기다릴 수 없다면, 세 가지
질문 중 하나를 하고 있는 것입니다. MCP 2026-07-28은 각 질문에 서로 다른 메커니즘으로 답하며, 각 메커니즘은
서로 다른 방식으로 실패합니다. "스트리밍"이라는 단어가 아니라,
어떤 질문을 하는지를 기준으로 선택하세요.

| 패턴 | MCP 메커니즘 | 사용하는 스트림 | 시작하는 주체 | 장애 발생 시 동작 | 클라이언트의 다음 동작 | 실습 |
| --- | --- | --- | --- | --- | --- | --- |
| **나중에 다시 물어보기** | Tasks 확장, `io.modelcontextprotocol/tasks`입니다. 옵트인해야 하는 베타 확장이며 핵심 프로토콜에는 포함되지 않습니다. 호출은 작업 핸들을 반환하고, 이후 다음을 사용합니다 `tasks/get`, `tasks/update`, 그리고 `tasks/cancel`. | 열린 상태로 유지되는 스트림은 없습니다. 각 폴링은 자체 응답이 있는 짧은 요청입니다. | 클라이언트가 확장을 선언합니다. 서버는 요청별로 핸들을 반환할지 결정합니다. | 다른 호출자의 `tasks/get` 은 `-32602`을 받습니다. 작업이 여전히 `tasks/cancel` 상태인 동안 `working`. | 이 승인됩니다. `pollIntervalMs` 작업 ID를 영구 저장소에 보관하고, 작업이 종료 상태에 도달할 때까지 | [간격으로 폴링합니다.](../mcp-tasks/README.md#run-the-lab) |
| **작업 실습** | 카탈로그가 변경되면 알려주세요 `subscriptions/listen`핵심 기능 `toolsListChanged` , 다음과 같은 필터 `resourceSubscriptions`또는 | 가 포함되며, 승인과 구독 ID가 태그된 알림을 사용합니다. | 수신 요청 자체의 장기 응답 스트림입니다. | 클라이언트가 원하는 알림 유형을 지정하여 시작합니다. `subscriptions/listen` 스트림은 결과 없이 종료됩니다. 연결이 끊긴 동안 발생한 변경은 재생되지 않습니다. | 새 요청 ID로 다시 수신을 시작하고, 새 승인을 기다린 다음 의존하는 데이터를 다시 읽으세요. | [구독 실습](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **이 요청이 어떻게 진행되고 있는지 알려주세요** | 핵심 기능 `notifications/progress`, 요청이 보낸 `progressToken` 과 일치하는 `_meta`. | 해당 요청 하나의 응답 스트림입니다. | 를 전송하는 클라이언트입니다. 서버는 보고 여부를 결정합니다. `progressToken`입니다. 서버는 보고 여부를 결정합니다. | 진행률이 2/2에 도달한 뒤 응답이 손실됩니다. 스트림을 재개하거나 응답을 재전달하는 기능은 없습니다. | 결과를 확인하려면 다시 읽거나, 새 요청 ID로 새 요청을 보내세요. 쓰기 작업에는 작업 키를 보내세요. | [구독 실습, 호출 스트림](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

이들을 함께 사용할 수 있습니다. 구독 실습에서는 수신 스트림을 열린 상태로 유지하면서
진행률을 보고하는 도구를 호출하고, 클라이언트는 두 스트림을
및 `subscriptionId` 으로 구분합니다. `progressToken`.

### 트레이스 캡처 및 확인

아래의 각 장애 트레이스는 손으로 작성한 예제가 아니라 실습 자체의 서버 코드를 실제로 실행해 얻은 결과입니다.
입니다. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) 는
각 시나리오를 별도의 Python 프로세스에서 실행하고, 모든 메시지를 기록한 뒤 장애 하나를 주입합니다.
에서 `05-AdvancedTopics/mcp-realtimestreaming/traces`다음을 실행하세요:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` 은 두 실습을 다시 실행하고 새 캡처를 저장된
픽스처와 비교합니다. 다음을 출력합니다 `Checked 3 fixtures: a fresh capture of each lab matches.`
스크립트를 실행할 때 `--check` 을 생략하면 실습이 변경된 뒤 픽스처를 다시 작성하지 않습니다.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) 는 저장된 픽스처만 읽으므로
네트워크가 필요하지 않습니다. 실행을 마치면 `Ran 19 tests` 및 `OK`를 출력하며, 각 테스트는 확인하는 주장을 바탕으로 이름이 붙어 있습니다. 예를 들면
과 같습니다.
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

각 발췌는 메시지당 한 줄로 축약되어 있습니다:

- `->` 는 클라이언트에서 서버로, `<-` 는 서버에서 클라이언트로, `XX` 는 테스트 릴레이가 삭제한 서버
  메시지입니다.
- `#` 줄은 클라이언트 앱에서 관찰한 내용이나 실습에서 수행한 단계를 보여줍니다.
- 발췌에서는 `jsonrpc`, 요청별 `_meta` (프로토콜 버전,
  클라이언트 정보 및 기능), 캐시 힌트, TTL, 작업 타임스탬프,
  `isError: false`, 콘텐츠 `type`, 리소스의 `uri` 및 `mimeType` 를 생략합니다
  읽기 결과에서. 또한 `server/discover` 및 `tools/list`
  교환도 생략합니다. 다음은 유지합니다 `progressToken` 와 구독 ID를 유지합니다. 픽스처에는
  모든 메시지가 포함되어 있으며, `test_readme_excerpts_come_from_the_fixtures`
  는 모든 발췌 줄을 픽스처와 대조합니다.

### 장애 트레이스: 나중에 다시 물어보기

출처: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
에서 캡처했습니다: [Python Tasks 실습](../mcp-tasks/solution/python/README.md)
메모리 내 Streamable HTTP를 통해 실행했습니다. 각 `->` 및 `<-` 쌍은 하나의 POST와 그에 대한
HTTP 응답입니다. Alice와 Bob은 각자 베어러 토큰을 가진 별도의 클라이언트이므로
각자 요청 ID 1부터 시작하며, `server/discover`. `<taskId>`
은 무작위 작업 ID를 대체하고 픽스처는 `Authorization`
헤더를 기록하지 않습니다.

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

**보여주는 내용:** 작업 핸들은 인증 정보가 아니며, 취소
승인이 작업의 종료를 의미하지는 않습니다. Bob은 거부되고 Alice의 작업은
상태로 유지되다가 `working` 이후 폴링에서 `cancelled`.

상태가 확인됩니다. `tasks/get` 응답에서는 `resultType: "complete"` 가 응답 자체를 설명하고,
는 `status` 작업을 설명합니다. 이 규칙은 다음 문서에 정의되어 있습니다:
[Tasks 사양](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [작업 취소](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  "성공 시 서버는 <strong>반드시</strong> 빈
  결과로 요청을 승인해야 합니다." 작업의 관찰 가능한 상태는 "**할 수 있습니다** 승인 후에도 `working` (또는 다른
  비종료 상태로 남아 있을) 수 있습니다." "취소는
  <strong>협력적입니다</strong>: 요청은 의도를 알리고, 서버는
  이를 승인할지와 시점을 결정합니다."
- [보안 고려 사항](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  "서버는 <strong>반드시</strong> 각 작업 관련 요청에서 인증 및 권한 부여 검사를
  수행하여 클라이언트가 해당 작업에 접근할 권한이 있는지
  확인해야 합니다."
- [작업 폴링](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  "클라이언트는 **하는 것이 좋습니다** 폴링이 충돌이나 재시작 후에도
  재개될 수 있도록 작업 ID를 영구 저장소에 보관해야 합니다."

"유효하지 않거나 존재하지 않는 `taskId`"의 경우 사양의
[프로토콜 오류](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
에는 "서버는 <strong>반드시</strong> 이 오류를 다음에 대해 `tasks/get`반환해야 합니다"라고 되어 있습니다. 즉, `-32602`입니다.
사양은 다른 호출자의 작업에 대한 오류를 정의하지 않습니다. 같은
`-32602` 오류를 반환하는 것은 실습의
[관행](../mcp-tasks/README.md#practice-in-this-lab)이며, 따라서 호출자는 다른 사람의 작업이 존재하는지 알 수 없습니다. 사양은 클라이언트가
를 호출한 후 폴링을 중단하도록 허용합니다. 결과가 중요하다면
계속 폴링하세요. 작업은 여전히 `tasks/cancel`상태가 될 수 있습니다
완료될 수 있습니다. `completed`.

### 장애 트레이스: 카탈로그가 변경되면 알려주세요

출처:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
에서 캡처했습니다: [구독 실습](../../03-GettingStarted/19-subscriptions/README.md)
에서. 공식 SDK의 메모리 내 스트림을 사용하며, 이 스트림은
stdio와 동일한 메시지를 전달합니다. `A`, `writer`, 그리고 `B` 은 하나의 서버와
하나의 보드를 사용하는 세 개의 클라이언트 연결입니다. 요청 ID는 SDK 자체에서 생성되며, 마스킹된 항목은 없습니다.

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

**보여주는 내용:** 새 수신 스트림은 새 ID와 새
승인을 받지만, 놓친 변경 사항은 받지 않습니다. 클라이언트는
`Missed during disconnect` 보드가 다시 읽기를 통해서만 변경된 사실을 알 수 있으며, 보드는
개정 0에서 개정 1로 이동했습니다.

이 규칙은 다음 문서에서 가져왔습니다:
[구독](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
페이지:

- [승인](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  "서버는 <strong>반드시</strong> 보내야 합니다 `notifications/subscriptions/acknowledged` 를 구독 ID가 포함된
  첫 번째 메시지로서 다음에 `_meta` 전송해야 합니다
  `io.modelcontextprotocol/subscriptionId`".
- [정상 종료](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  완료 결과 없이 전송이 종료되면 이는
  예기치 않은 연결 끊김을 의미하며, 클라이언트는 이를 **할 수 있습니다** 다시 연결을 시작하는 계기로
  삼을 수 있습니다." stdio에서는 "클라이언트가 <strong>반드시</strong> 다시 보내야 합니다 `subscriptions/listen` 를 사용해
  구독을 다시 설정해야 합니다. 서버는 재연결 사이에 구독 상태를
  유지하지 않습니다."

새 스트림은 놓친 변경 사항을 재전달하지 않으므로, 새
승인 후 다시 읽어 클라이언트가 최신 상태를 따라잡습니다. 실습에서는 하나의
리소스 업데이트를 구독합니다. `toolsListChanged`, `promptsListChanged`와
`resourcesListChanged` 필터는 동일한 수신 스트림, 승인 및
복구를 사용하지만, 이 트레이스에서는 이를 다루지 않습니다.

### 장애 트레이스: 이 요청이 어떻게 진행되고 있는지 알려주세요

출처: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
에서 캡처했습니다: `import_tasks` 및 `add_task` 도구를 사용하는 구독 실습
의 동일한 메모리 내 스트림에서 캡처했습니다. 연결 `C` 에는 이미 수신 스트림이
`listen-1` 열려 있습니다. 릴레이는 두 응답을 삭제합니다: `import_tasks` 진행률 알림이 모두 전송된 뒤의 결과와 키가 지정된
에 대한 응답입니다. SDK의 `add_task`가
초 시간 초과 후 다음을 보고합니다 `-32001`.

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

**보여주는 내용:** 진행률은 2/2에 도달했지만 응답이 도착하지 않았습니다. 따라서
진행 상황은 클라이언트에게 작업이 진행 중임을 알렸을 뿐, 어떻게 끝났는지는 알리지 않았습니다. 클라이언트는
읽기를 통해 가져오기의 결과를 확인하고, 쓰기를 새 요청
(ID 4로, 3이 아니라) 동일한 작업 키로 재시도합니다. 서버는 이를
두 번 적용하지 않습니다.

이 규칙은 사양에서 비롯됩니다:

- [변경 로그, 주요 변경 사항 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "다음과 같은 요청 범위 알림은 `notifications/progress` 및
  `notifications/message` 계속해서 다음의 응답 스트림을 통해 전달됩니다:
  관련된 요청의 스트림이 아니라 `subscriptions/listen` 스트림입니다."
- [변경 로그, 주요 변경 사항 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "응답 스트림이 끊기면 처리 중인 요청이 유실됩니다. 클라이언트는 <strong>반드시</strong>
  새 요청 ID를 사용해 새 요청으로 다시 보내야 합니다."
- [진행 상황](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "진행 상황 알림은 <strong>반드시</strong> 완료 후 중단해야 합니다."
- [취소](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  stdio에서는 "클라이언트가 <strong>반드시</strong> 요청 ID를 참조하는 알림을 `notifications/cancelled`
  보내야 합니다." Streamable HTTP에서는 "SSE 응답
  스트림을 닫는 것이 취소 신호입니다."

stdio에서와 마찬가지로 이러한 메모리 내 스트림에서는 수신 대기 업데이트와 진행 상황이
하나의 채널을 공유합니다. 따라서 `subscriptionId` 그리고 `progressToken` 이를 분리해야 합니다. Streamable HTTP에서는
진행 상황이 해당 POST 요청 자체의 `tools/call` SSE 응답
스트림을 통해 전달됩니다. `-32001` 는 사양 오류가 아니라 Python SDK의 시간 초과 코드입니다:
변경 로그에서는 `-32000` 을 `-32019` 구현에 맡깁니다. 여기서
`operation_key` 인수는 실험실의 엔지니어링 관행이지 프로토콜
기능이 아닙니다. 자세한 내용은 [신뢰성 사이드카를 참조하세요](../../08-BestPractices/reliability-sidecars/README.md).

## Kafka 또는 Pulsar를 도구 뒤에 연결하기

표준 MCP 서버를 공개 인터페이스로 유지하고 내부에서 브로커
컨슈머를 사용하세요. Kafka의 경우 토픽/파티션 권한 부여,
컨슈머 그룹 소유권, 오프셋 커밋 및 중복 처리를 정의하세요. Pulsar의 경우
구독 유형, 확인 응답, 부정 확인 응답 및
재전달 정책을 정의하세요. 모델이 제공한 토픽이나 구독을 사용해
허용 목록을 우회하지 마세요.

내부 큐의 크기를 제한하고 메모리를 무제한으로 사용하는 대신 백프레셔를 적용하세요.
기한과 취소를 전파하고 수명 주기
정리 과정에서 컨슈머를 닫으세요. 수신 확인과 성공적인 처리를 분리하세요.
애플리케이션 불변 조건이 충족된 후에만 안전한 체크포인트를 기록하세요.
MCP나 브로커 어느 쪽도 부수 효과를 자동으로 정확히 한 번만 실행되게 하지는 않습니다.

IoT에서는 이벤트 시간을 사용하고 늦게 도착하는 측정값을 허용하세요. 금융 또는 운영상의
의사 결정에서는 짧은 지연 시간을 정확성과 동일시하지 마세요. 오래된 데이터와
순서가 뒤바뀐 데이터에 대한 정책을 정의하세요. 분석 작업에서는 재생/백필 작업을
대화형 요청과 분리하고 공유 할당량을 보호하세요.

## 한계 검증 및 근거 수집

합성 관측 데이터 생성기를 직접 관리하는 브로커로 교체하되,
도구 인터페이스의 제한은 유지하세요. 중복 및 순서가 뒤바뀐 이벤트, 컨슈머
장애, 만료된 커서, 취소 및 내부 큐 포화를 테스트하세요. 요청 지연 시간뿐 아니라
이벤트의 종단 간 경과 시간도 측정하세요.

로컬 예제는 MCP 경계를 검증할 뿐, 실제 환경에서의
Kafka/또는 Pulsar 연결성, 영속적 재생, 클라우드 배포, 처리량 또는
완전한 이벤트 처리 플랫폼을 입증하지는 않습니다. 이러한 사항은 프로비저닝된 브로커로 테스트하세요.

장애 추적은 메모리 내 전송과 가짜 시계를 사용합니다. 실제 네트워크 중단이나 Streamable HTTP 응답 스트림이
진행 상황을 보내던 중간에 끊기는 상황, 또는 C
의# Tasks 실습을 보여 주지는 않습니다.

## 확인 및 요약

도구 호출 하나에서 발생하는 진행 상황 스트림은 영속적인 브로커 구독인가요?
아니요. 해당 스트림은 그 요청에 속합니다. 영속적 재생과 체크포인트는 별도의
애플리케이션 및 브로커 관심사입니다. 로컬 예제는 제한된
합성 배치를 처리할 뿐, 실시간 이벤트를 처리하지 않습니다.

서버가 다음을 확인 응답했습니다: `tasks/cancel`. 작업이 중단된 걸까요? 반드시
그렇지는 않습니다. 취소는 협조적으로 처리되므로 결과가
중요하다면 계속 폴링하세요. 수신 대기 스트림이 끊기면 다시 수신 대기하고 다시 읽으세요. 새
스트림에서는 놓친 항목을 재생하지 않습니다.

## 다음 내용

**이전:** [웹 검색](../web-search-mcp/README.md) ·
**다음:** [실시간 웹 검색](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->