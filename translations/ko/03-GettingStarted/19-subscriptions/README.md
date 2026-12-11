# 구독 및 변경 이벤트

이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

폴링하는 대신 변경 사항을 알림으로 받는 방법을 배웁니다. 클라이언트는
`subscriptions/listen` 스트림을 열고 관심 있는 변경 사항을 지정한 다음, 서버가 변경 사항을 알릴 때만 데이터를 다시 가져옵니다.
스트림이
끝났을 때 어떻게 해야 하는지도 배웁니다. 놓친 이벤트는 재생되지 않기 때문입니다.

구독은 배송 알림과 비슷합니다. 계속 현관 앞을 확인하는 대신
메시지를 기다렸다가 소포를 찾으러 가면 됩니다. 휴대전화가 꺼져 있었다면
다시 켰을 때 현관 앞을 한 번 확인하면 됩니다.

## 학습 목표

- 알림 필터를 사용해 `subscriptions/listen` 스트림을 엽니다.
- 승인된 필터와 구독 ID를 확인합니다.
- 이벤트가 도착하면 리소스를 `ResourceUpdated` 다시 가져오고, 왜
  SDK가 먼저 캐시된 복사본을 무효화하는지 이해합니다.
- 정상적인 종료와 끊긴 스트림을 구분합니다.
- 다시 수신 대기하고 스트림이 끝난 뒤 데이터를 다시 가져옵니다.
- 기록된 와이어 추적을 사용해 수신 대기 스트림과 진행 상황을 보고하는 별도의 호출을 구분합니다.
  기록된 와이어 추적을 사용합니다.
- 응답을 받지 못한 쓰기 요청을 두 번 적용하지 않고 재시도합니다. 이를 위해 애플리케이션 수준의 작업 키를 사용합니다.
  애플리케이션 수준의 작업 키를 사용합니다.

## 사전 요구 사항

다음을 [클라이언트 강의](../02-client/README.md) 및
[상태 비저장 요청](../17-stateless-core/README.md)을 완료하세요.
[캐싱 실습](../../04-PracticalImplementation/caching/README.md) 에서
`ttlMs` 및 `cache_mode`을 설명하며, 이 강의에서는 이를 사용합니다.

| 언어 | 런타임 | 고정된 SDK 버전 | 지침 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 솔루션](solution/python/README.md) |

클라우드 리소스나 모델 자격 증명은 필요하지 않습니다. 이 실습은 stdio 전송만
사용합니다. TypeScript 및 C# 버전은 여기서 구현되지 않았습니다. 그렇다고 해서
SDK의 한계라는 뜻은 아닙니다.

## 구독 작동 방식

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: subscriptions/listen (id: listen-1, resourceSubscriptions: [board://tasks])
    S-->>C: notifications/subscriptions/acknowledged (subscriptionId: listen-1)
    C->>S: tools/call add_task
    S-->>C: notifications/resources/updated (subscriptionId: listen-1)
    S-->>C: tools/call result
    C->>S: resources/read board://tasks
    S-->>C: fresh board
    Note over S: Server shuts down or drains
    S-->>C: subscriptions/listen result (resultType: complete)
```

클라이언트는 다음 필터 필드로 원하는 이벤트를 선택합니다. 모두
선택 사항이며, 지정하지 않으면 해당 이벤트를 받지 않습니다.

| 필터 필드 | 클라이언트가 받는 이벤트 |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` 나열된 URI에 해당하는 이벤트 |

의 [구독 사양](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
에 다음 규칙이 명시되어 있습니다.

- 서버는 <strong>절대로</strong> 클라이언트가 요청하지 않은 알림 유형을 보내면 안 됩니다.
- 서버는 <strong>반드시</strong> 먼저 `notifications/subscriptions/acknowledged` 보내야 합니다.
  서버가 준수하기로 동의한 하위 집합이 필터입니다. 클라이언트는 <strong>해야</strong>
  요청한 내용과 비교해야 합니다.
- 스트림의 모든 메시지에는
  `io.modelcontextprotocol/subscriptionId` 이 `_meta`포함됩니다. 그 값은
  요청의 JSON-RPC ID입니다. stdio에서 클라이언트는 `subscriptions/listen` 요청의 JSON-RPC ID입니다. stdio에서 클라이언트는
  <strong>반드시</strong> 이를 사용해 알림을 해당 구독과 연결해야 합니다.
- 클라이언트는 **여러 구독을 동시에** 유지할 수 있습니다.
- 구독을 직접 끝내는 서버는 <strong>원래</strong> 요청에
  `subscriptions/listen` 결과를 반환 `complete` 해야 합니다. 이렇게 종료하면 정상적으로
  닫힌 것입니다.
- stdio에서 다시 연결한 후 클라이언트는 <strong>반드시</strong> 다시 보내야 합니다.
  `subscriptions/listen` 서버는 구독 상태를 유지하지 않습니다.

## 실습 실행

다음 안내를 따르세요. [Python 솔루션 README](solution/python/README.md)를 참고하세요. 클라이언트는
서버를 하위 프로세스로 시작한 다음 다음 작업을 합니다.

1. 비어 있는 보드를 읽습니다.
2. 의 업데이트를 수신 대기합니다. `board://tasks`.
3. 작업을 추가하고 이벤트를 기다린 뒤 보드를 다시 읽습니다.
4. 진행 상황 콜백을 사용해 `import_tasks` 호출하는 동안 수신 대기 스트림을 열어 둡니다. 진행 상황은 호출과 함께 도착하고, 변경 이벤트 하나는
   수신 대기 스트림에 도착합니다.
   수신 대기 스트림에 도착합니다.
5. 을 호출합니다. `drain_subscriptions`이 호출은 서버가 모든
   열린 스트림을 정상적으로 닫도록 합니다. 배포 중에도 이런 일이 발생할 수 있습니다.
6. 아무도 수신 대기하지 않는 동안 작업을 하나 더 추가합니다.
7. 다시 수신 대기한 뒤 보드를 두 번 읽습니다. 한 번은 캐시에서, 한 번은
   을 사용해 읽습니다. `cache_mode="refresh"`.

공백을 줄인 예상 출력입니다. 보드의 `revision` 값은 작업
개수입니다.

```json
{
  "initial_board": {"revision": 0, "tasks": []},
  "first_listen": {
    "subscription_id": "listen-1",
    "honored": {"resourceSubscriptions": ["board://tasks"]}
  },
  "event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_event": {"revision": 1, "tasks": ["Draft the lesson"]},
  "import_progress": [[1.0, 2.0], [2.0, 2.0]],
  "import_event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_import": 3,
  "events_after_close": [],
  "first_stream_end": "graceful",
  "second_listen": {"subscription_id": "listen-2"},
  "cached_board_revision": 3,
  "refetched_board": {
    "revision": 4,
    "tasks": ["Draft the lesson", "Edit", "Publish", "Review the lesson"]
  }
}
```

| 출력 | 설명 |
| --- | --- |
| `honored` | 서버가 전체 필터를 승인했습니다. 요청한 필터와 비교해 보세요. |
| `board_after_event` | 보드의 `ttlMs` 값은 60초인데도 읽기 결과는 최신 데이터입니다. SDK는 이벤트를 전달하기 전에 캐시된 보드를 무효화했습니다. |
| `import_progress` | `[done, total]` 쌍은 `notifications/progress`에서 가져온 것입니다. 이는 구독이 아니라 `import_tasks` 호출에 속합니다. |
| `import_event` | 일괄 처리로 인해 수신 대기 스트림에 변경 이벤트 하나가 생성되었습니다. |
| `first_stream_end` | 오류 없이 루프가 끝났으므로 서버가 의도적으로 스트림을 닫았습니다. |
| `cached_board_revision` | 아무도 수신 대기하지 않는 동안 네 번째 작업이 추가되었습니다. 이벤트가 오지 않아 캐시에는 여전히 리비전 3이 들어 있습니다. |
| `refetched_board` | 다시 수신 대기한 후 데이터를 다시 가져오면 놓친 변경 사항을 확인할 수 있습니다. |

## 수신 대기 스트림과 호출 스트림 구분하기

구독 요청과 진행 상황을 보고하는 호출은 서로 별개의 요청이며, 각각
자체 메시지를 가집니다. 혼동하지 마세요.

| 알고 싶은 내용 | 다음 항목을 사용해 요청 | 메시지에 포함되는 값 |
| --- | --- | --- |
| “보드가 변경되면 알려 주세요” | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`은 수신 대기 요청의 ID와 같습니다. |
| “이 요청의 진행 상황을 알려 주세요” | 이 포함된 임의의 요청 `_meta.progressToken` | `params.progressToken`은 해당 요청이 보낸 토큰과 같습니다. |

실제 트래픽을 기록해 확인해 보세요. `--record` 은 서버를 다음 프로그램 뒤에서 실행합니다.
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py)stdio 프록시이며, 이 프록시는
메시지마다 JSON 객체 하나를 기록합니다.

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

기록된 실행에서 발췌한 이 내용은 하나의
stdio 연결에서 두 스트림이 서로 섞이는 모습을 보여 줍니다. 메시지마다 한 줄로 줄였습니다.

```text
client  id=listen-1  subscriptions/listen                      resourceSubscriptions=[board://tasks]
server               notifications/subscriptions/acknowledged  subscriptionId=listen-1
client  id=3         tools/call add_task
server               notifications/resources/updated           subscriptionId=listen-1
server  id=3         result
client  id=6         tools/call import_tasks                   progressToken=6
server               notifications/progress (1 of 2)           progressToken=6
server               notifications/progress (2 of 2)           progressToken=6
server               notifications/resources/updated           subscriptionId=listen-1
server  id=6         result
```

검사기는 다음 요청이 아닌 요청에 `server/discover` 이 없으면 추적에 실패 표시를 합니다.
프로토콜 버전 `2026-07-28`구독 ID가 없는 승인 응답,
업데이트와 수신 대기 요청의 연결이 없거나, 진행 상황 보고
호출이 수신 대기 ID를 재사용하거나, 진행 상황에 구독 ID가 있거나,
호출이 결과를 반환하지 않는 경우에도 실패합니다. 전체 추적의 마지막 줄은 보통 열린
요청에 대한 오류입니다. 클라이언트가 `listen-2` 수신 대기를 먼저 끝내지 않고 `-32000 Connection closed`연결을 닫았기 때문입니다.
연결을 닫았습니다.

기록기는 어떤 언어에서든 작동합니다. 클라이언트가 실행하는 서버 명령 앞에
기록기를 넣으세요.

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## 응답을 받지 못한 쓰기를 중복 없이 재시도하기

2026-07-28 전송은 손실된 응답을 재개하지 않습니다. 응답이
도착하지 않으면 클라이언트는 요청을 다시 보내는 방법밖에 없으며, 재시도는 새 **요청입니다. 이 요청은 새 JSON-RPC ID를
사용합니다.**. 프로토콜은 클라이언트에
첫 시도가 이미 실행되었는지 알려 줄 수 없습니다. 읽기 요청이라면 문제가 없습니다. 쓰기 요청은 변경 사항을
두 번 적용할 수 있습니다.

`add_task` 은 8~128자의 선택적 `operation_key` 을 허용합니다. 클라이언트는
수행하려는 각 변경에 대해 키 하나를 생성하고, 해당 변경을 재시도할 때마다 같은 키를 보냅니다. 서버는 각 키의 결과를 기록합니다. 같은 키를
다시 보내면
결과를 반환하며 `Already applied: <original message>` 다시 쓰거나
게시하지 않습니다.

테스트는 응답 손실을 시뮬레이션합니다. 기록 릴레이가 첫
`add_task` 응답을 버리므로 클라이언트는 1초 후
`MCPError(-32001, "Request 'tools/call' timed out")`시간 초과가 발생하고, SDK는
`notifications/cancelled`를 보냅니다. 쓰기는 이미 실행되었습니다. 그러면 클라이언트가 재시도합니다.

| 재시도 | 이후 보드 상태 | 와이어에 표시된 업데이트 | 재시도 응답 |
| --- | --- | --- | --- |
| 키를 사용한 경우 `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| 키를 사용하지 않은 경우 | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Python SDK는 아직 읽지 않은 동일한 이벤트를 병합하므로
> 수신 대기 스트림에서 이벤트 하나만 반환되었습니다. <strong>두</strong> 실행 모두에서 서버가 키 없이 이벤트를 두 번 보냈지만
> 반환된 이벤트는 하나였습니다. 이벤트는 변경 기록이 아니라 데이터를 다시 가져오라는 신호로 취급하세요.
> 변경 횟수는 반환된 이벤트가 아니라 데이터나 와이어를 기준으로 계산하세요.

다음은 프로토콜 규칙이 아니라 엔지니어링 관행입니다.

- 시간 초과와 연결 끊김을 같은 키로 재시도하세요. 인증 또는 권한 부여 실패를 조용히 재시도하지 마세요. 다음을 포함하는 도구 결과는
  호출이 실행되었다는 뜻입니다. 무작정 재시도하지 마세요.
  `isError: true` 호출이 실행되었다는 뜻입니다. 무작정 재시도하지 마세요.
- 취소는 요청일 뿐 보장 사항이 아닙니다. 서버는
  를 받기 전에 쓰기를 완료할 수 있습니다. `notifications/cancelled`.
- 이 보드에는 사용자가 한 명뿐이므로 키는 보드 전체 범위에 적용됩니다. 실제 서비스에서는 키를 호출자와 도구별로 범위를 지정하고, 보존 기간이 지나면 만료시키며,
  각 키를 쓰기와 동일한 트랜잭션에 저장합니다.
  각 키를 쓰기와 동일한 트랜잭션에 저장합니다.

## 스트림이 끝나는 모든 경우 처리하기

이벤트는 재생되지 않으므로 어떤 방식으로 끝나든 복구 방법은 같습니다. 다시 수신 대기한 다음 의존하는 데이터를 캐시된 복사본을 우회해 다시 가져옵니다. 차이는
스트림이 끝난 것을 알아차리는 방법뿐입니다.
스트림이 끝난 것을 알아차리는 방법뿐입니다.

| 종료 방식 | Python SDK의 동작 | 사용자가 할 일 |
| --- | --- | --- |
| 정상 종료: 서버가 `complete` 결과를 보냄 | 루프가 `async for` 정상적으로 끝남 | 준비되면 다시 수신 대기한 뒤 데이터를 다시 가져옴 |
| 스트림 끊김: 연결이 결과 없이 실패함 | 루프에서 예외 발생 `SubscriptionLost` | 필요하면 다시 연결하고, 다시 수신 대기한 다음 데이터를 다시 가져옴 |
| 코드가 `async with` 블록을 벗어남 | SDK가 `subscriptions/listen` 요청을 취소함 | 이벤트가 더 필요하지 않으면 아무것도 하지 않음 |
| 읽지 않은 이벤트가 1,024개를 초과함 | SDK가 스트림을 손실된 것으로 종료하고 예외를 발생시킴 `SubscriptionLost` | 이벤트를 신속히 읽고, 다시 수신 대기한 다음 데이터를 다시 가져옴 |

연결이 끊긴 클라이언트에서 `listen()` 을 반복해서 호출하지 마세요. 다음
[연결 끊김 테스트](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) 는
복구 절차를 보여 줍니다.

1. 서버의 전송 출력이 최종 `SubscriptionLost` 결과 없이 닫힐 때
   이를 확인합니다. `subscriptions/listen` 결과 없이 닫힐 때 확인합니다.
2. 이전 구독과 클라이언트 컨텍스트를 벗어나 작업이 정리되도록 합니다.
3. 새로운 **전송과 클라이언트를 엽니다.**. 공유 응답 캐시에는 여전히 최신처럼 보이지만 오래된 보드가 들어 있을 수 있습니다. 다시 연결해도 최신 상태가 되지는 않습니다.
   다시 연결해도 최신 상태가 되지는 않습니다.
4. 을 다시 보내고 새 승인 응답과 필터를 확인합니다. `subscriptions/listen` 새 승인 응답과 필터를 확인합니다.
5. 을 사용해 보드를 읽고 `cache_mode="refresh"` 놓친 변경 사항을 반영합니다.
6. 이후 이벤트는 평소처럼 처리합니다. SDK는 각 이벤트를 전달하기 전에 해당 항목을 무효화하므로, 해당 항목을 읽을 때는
   가 필요하지 않습니다. `refresh`.

테스트는 연결을 교체하는 동안 보드를 메모리에 보관합니다. EOF를 만들기 위해
SDK 메모리 스트림 전송을 닫습니다. 첫 번째 스트림에서
`SubscriptionLost` 를 삽입하거나 정상 종료 도구를 호출하는 방식은 사용하지 않습니다.
그런 다음 연결이 끊긴 동안 변경을 수행하고, 놓친 이벤트가 재생되지 않음을 확인한 뒤 복구 후 새 업데이트를 받습니다. 이는 결정론적인
전송 손실 테스트이며, TCP 장애나 하위 프로세스 재시작 테스트는 아닙니다.
전송 손실 테스트이며, TCP 장애나 하위 프로세스 재시작 테스트는 아닙니다.

프로덕션 복구 루프는 연결 끊김을 보고하고 지터를 포함한 제한적 백오프를 적용하며 취소를 준수해야 합니다. 인증 또는 권한 부여 실패를
조용히 재시도하지 마세요. 공유 캐시를 다시 사용하기 전에 권한 부여 컨텍스트를 검증하세요.
공유 캐시를 다시 사용하기 전에 권한 부여 컨텍스트를 검증하세요.
를 적용한 뒤에도 [캐시 분할은](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
다시 연결한 후에도 적용됩니다.

> [!TIP]
> 다시 가져오기는 *새 스트림이 승인된* 후에 하세요. 그 전에 하지 마세요. 다시 가져오는 시점과 승인 시점 사이에 변경이 발생하면 이를 놓칠 수 있습니다.
> 다시 가져오는 시점과 승인 시점 사이에 변경이 발생하면 이를 놓칠 수 있습니다.

## 서버 이해하기

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) 은 저수준 `Server` 을 사용하므로
수신 대기 핸들러에 대한 참조를 유지할 수 있습니다.

- `InMemorySubscriptionBus` 하나의 프로세스 안에서 이벤트를 전달합니다. `add_task`
  변경 후 `ResourceUpdated(uri="board://tasks")` 을 게시합니다.
  을 게시합니다.
- `ListenHandler(bus)` 은 `subscriptions/listen`을 제공합니다. 이벤트를 보내고 스트림별로 필터링하며 각 프레임에
  승인 응답을 보내고, 스트림별로 이벤트를 필터링하며 각 프레임에
  구독 ID를 표시합니다. `drain_subscriptions` 는 해당 `close()` 메서드를 호출하여
  모든 스트림을 정상적으로 닫기 시작하지만, 스트림이 끝날 때까지 기다리지는 않습니다.
- 보드 결과에는 `ttlMs: 60000`가 포함됩니다. 전달된 업데이트 이벤트는 클라이언트의
  캐시 복사본을 만료 전에 제거하지만, 놓친 이벤트는 그렇게 할 수 없습니다. 다시 수신 대기한 후 새로 고치세요.

`MCPServer` 는 버스와 핸들러를 생성해 줍니다. 도구에서
`await ctx.notify_resource_updated(uri)` 또는
`await ctx.notify_tools_changed()`. 기능을 끄려면 다음을 전달해 `subscriptions=False` 을
`subscriptions/listen` 비활성화하세요.

보드와 버스는 메모리에 저장됩니다. 예제 하위 프로세스를 다시 시작하면 해당
작업이 손실됩니다. 서버를 다시 시작한 후 상태를 복구해야 한다면
영구적인 애플리케이션 저장소를 사용하세요. 다시 연결하는 것만으로는 데이터가 영구 보존되지 않습니다.

메모리 내 버스는 같은 프로세스에 연결된 클라이언트에만 이벤트를 전달합니다. 로드 밸런서 뒤에서
여러 복제본을 실행하는 경우 다음을 전달하세요 `MCPServer` 또는
`ListenHandler` 공유 `SubscriptionBus` 게시-구독 서비스를 기반으로 하는
서비스를 통해 모든 복제본이 모든 이벤트를 수신하도록 하세요.

## 동작 검증하기

에서 [`solution/python`](solution/python/README.md)에 있는 14개 테스트를 실행하세요.
`test_subscriptions.py`이 테스트는 실제 SDK 클라이언트를 사용하며 다음을 검증합니다:

- 확인 응답에 구독 ID와 요청된 필터가 포함됩니다.
- 업데이트 이벤트가 캐시된 보드를 제거하므로 다음 읽기 요청은 서버에 도달합니다.
- 구독하지 않으면 TTL이 만료되거나
  새로 고칠 때까지 캐시된 보드는 오래된 상태로 유지됩니다.
- 이벤트는 필터가 일치하는 스트림에만 도달합니다.
- 정상적으로 닫으면 오류 없이 루프가 종료됩니다. 두 번째 수신 대기에서는 새
  ID를 받고, 다시 가져오면 놓친 변경 사항을 가져옵니다.
- 전송 EOF는 `SubscriptionLost`를 발생시킵니다. 새 클라이언트와 전송은
  새 ID로 다시 수신 대기하고, 여전히 캐시된 보드를 새로 고칩니다. 놓친 이벤트를 재생해서 받지는 않지만
  이후 업데이트는 정상적으로 수신합니다.
- 의 진행 알림은 `import_tasks` 호출의 진행 토큰을 전달하고
  구독 ID는 전달하지 않지만, 변경 이벤트는 수신 대기 스트림에 도착합니다.
- 응답을 잃은 후 재시도하면 새 JSON-RPC ID를 사용합니다. 작업 키가 있으면
  보드에는 작업 하나가 유지되고 전송 데이터에는 업데이트 하나가 실립니다. 키가 없으면
  보드에는 작업 두 개가 유지되고 전송 데이터에는 업데이트 두 개가 실립니다.
- 추적 검사기는 상관관계가 없는 업데이트, 구독 ID를 전달하는 진행 알림,
  그리고 다음을 선언하는 요청도 거부합니다 `2025-11-25`.
- `add_task` 는 제목이 비어 있거나 작업 키가 8
  자보다 짧은 경우를 거부하며; `import_tasks` 는 빈 배치를 거부합니다.
- 문서에 설명된 클라이언트는 앞서 표시한 출력을 출력하고, 기록된
  stdio 추적은 검사기를 통과합니다.

## 대체되는 항목

`subscriptions/listen` 를 대체하고 `resources/subscribe`,
`resources/unsubscribe`HTTP의 경우,
각 수신 대기 요청은 자체 응답 스트림을 반환하며, 클라이언트는 연결을
닫아 취소합니다. 이전 프로토콜 버전을 협상한 연결에서는
Python SDK가 `ListenNotSupportedError` 예외를 발생시키고 이전
`subscribe_resource()` API를 안내합니다. 자세한 내용은
[2026-07-28 변경 로그](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
및 [2026-07-28에 변경된 내용](../../01-CoreConcepts/mcp-2026-07-28.md).

## 출처 및 근거

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`및
  `src/mcp/server/mcpserver/context.py`.
- 전송 손실 테스트 픽스처는
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [구독 명세](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

다음으로 돌아가기: [모듈 학습 경로](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->