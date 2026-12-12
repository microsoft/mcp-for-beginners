# 실제 복제본 두 개에서 동일한 호출 실행하기

> 이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 선택 과정은 [실습 10, 배포 전략](../README.md). 다음을 수행합니다
두 개의 MCP 서버를 별도의 운영 체제 프로세스로 실행하고, 라운드 로빈 프록시를
앞에 두고 공유 저장소를 제공합니다. 그런 다음 그중 하나를 의도적으로
고장 내고도 호출자가 알아차리지 못하는지 확인합니다.

직원 두 명과 보관대 하나가 있는 물품 보관소를 떠올려 보세요. 보관표 번호는
직원의 기억이 아니라 보관대에 있으므로 어느 직원이든 보관물을 찾아올 수
있습니다. 직원은 그래도 보관표가 본인의 것인지 확인합니다. 한 직원이
휴식하러 가더라도 다른 직원은 같은 보관대를 이용해 계속 일합니다.

로컬 부분은 45~60분 정도 걸립니다. Azure 부분은 선택 사항입니다.

## 배울 내용

- 2026-07-28 사양의 서버에 세션 고정이 필요 없는 이유와 이를 대체하는 방식.
- 서버가 발급한 핸들이 생성한 호출자에 연결된 상태를 유지하는 방법:
  모든 복제본에서.
- 복제본이 커밋한 뒤 종료될 때 안전하게 재시도하는 방법: 새 JSON-RPC
  `id`요청, 동일한 애플리케이션 작업 키, 중복 부작용 없음.
- W3C `traceparent` 헤더의 `_meta` 를 사용하면 서로 다른
  복제본의 스팬을 연결할 수 있습니다.
- 콜드 및 웜 지연 시간, 복제본별 호출 수, 저장소
  작업을 측정한 다음 그 횟수로 비용 <em>추정치를</em>.
- 장기 실행 `subscriptions/listen` 스트림과 서버리스 실행 시간 제한이 서로
  충돌하는 이유.

## 사전 요건

- 다음 과정을 완료하세요. [상태 비저장 요청 및 명시적 핸들](../../../03-GettingStarted/17-stateless-core/README.md).
  이 실습에서는 프로세스 내부 복제본을 실제 프로세스로 옮깁니다.
- 다음을 읽으세요. [구독 및 변경 이벤트](../../../03-GettingStarted/19-subscriptions/README.md)
  이 실습 후반부의 비교 표를 참고하세요.
- CPython 3.13.17 (과정에서 목표로 삼는 버전) 및 `mcp==2.3.0`입니다. 기록된 실행
  에서는 Windows에서 CPython 3.13.14를 사용했습니다.
- 로컬 부분에는 Docker, 클라우드 계정, 모델 API 또는 자격 증명이 필요하지 않습니다.

## 테스트 구성이 맞물리는 방식

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| 파일 | 역할 |
| --- | --- |
| `server.py` | 복제본 하나. JSON 응답을 사용하는 상태 비저장 Streamable HTTP `MCPServer` 도구 `create_basket`, `add_item`및 `view_basket`입니다. 베어러 토큰을 주체에 매핑하고, `x-replica` 및 `x-replica-pid` 응답 헤더를 추가하며, `/healthz`. |
| `balancer.py` | 작은 라운드 로빈 리버스 프록시입니다. 호출자를 특정 복제본에 고정하지 않습니다. 연결할 수 없으면 다음 복제본을 시도합니다. 요청을 보낸 뒤 복제본이 종료되면 `502` 와 `x-upstream-error: after-send`를 반환합니다. 도구가 커밋되었는지 알 수 없기 때문입니다. |
| `fleet.py` | 두 복제본과 로드 밸런서를 임시 루프백 포트에서 시작하고, 제한 시간 내에 `/healthz` 가 준비될 때까지 기다린 다음 복제본을 종료하거나 다시 시작합니다. |
| `client.py` | 시나리오를 실행하고, 각 요청을 처리한 복제본을 기록하고, 안전하게 재시도한 뒤 측정값을 출력합니다. |
| `cost_estimate.py` | 측정된 횟수를 레이블이 붙은 비용 추정치로 변환합니다. |
| `test_two_replicas.py` | 불변 조건을 입증하는 테스트 7개입니다. |
| `Dockerfile`, `../infra/` | 선택적 Azure Container Apps 배포입니다. 과정 작성자는 실행하지 않았습니다. |

로드 밸런서는 클라이언트 측 라운드 로빈이 아니라 별도의 프로세스입니다. 클라이언트 측
루프를 사용해 클라이언트가 직접 복제본을 선택할 수도 있지만, 그러면 클라이언트가 복제본에 대해 알아야 합니다.
이는 실제 로드 밸런서가 감춰 주는 바로 그 정보입니다. 프록시를 사용하면
Azure에서처럼 클라이언트에는 URL 하나만 보입니다.

## 실행하기

저장소의 루트 디렉터리에서 실행합니다:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

macOS 또는 Linux에서는 `python3` 가 `python` PATH에 없다면 사용하세요.

### 예상 출력

프로세스 ID, 포트, 추적 ID, 타이밍은 실행할 때마다 다릅니다. 복제본
순서는 `B`로 시작할 수 있습니다. 다음은 기록된 실행 결과입니다:

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

각 `[A#9:502 -> B#10:200]` 기록에는 복제본, JSON-RPC `id`및
각 시도의 HTTP 상태가 나열됩니다. 종료된 프로세스의 Windows 종료 코드는
`1`입니다. 종료 코드 `70` 는 복제본이
커밋한 뒤 충돌을 일으키는 테스트 훅에서 나옵니다.

## 세션 고정이 필요 없는 이유

사양은 MCP를 상태 비저장 프로토콜로 정의합니다. 다음의
[상태 비저장성](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
서버는 **해서는 안 되며** 클라이언트가 동일한 연결이나
프로세스를 재사용하도록 요구해서는 안 되고, 요청을 넘나드는 상태는 <strong>반드시</strong> 클라이언트가 요청할 때마다 전달하는 명시적
식별자로 참조하도록 규정합니다. 또한
[Streamable HTTP 전송 방식은](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
프로토콜 수준의 세션을 제거했으므로 라우팅에 사용할 `Mcp-Session-Id` 값이 없습니다.

따라서 코드에서 처리할 일은 두 가지입니다:

1. **프로세스 외부에 상태 유지.** 두 복제본 모두 동일한 SQLite 파일을 엽니다.
   각 도구 호출은 자체적인 짧은 트랜잭션을 열고, 쓰기에는
   `BEGIN IMMEDIATE`를 사용하므로 두 프로세스가 쓰기 작업의 일부를 서로 끼워 넣지 않습니다.
2. **핸들을 사용할 때마다 권한 부여.** `create_basket` 는 예측할 수 없는
   값을 반환하고 `basket_id`저장소는 해당 핸들의 소유 주체를 기록합니다.
   를. `view_basket` 및 `add_item` 장바구니를 조회한 뒤 <em>그</em> 소유자를 확인합니다. bob은
   다른 사람의 장바구니에 대해서도, 존재하지 않는 `Basket unavailable` 장바구니에 대해서도 동일한 응답을 받으므로
   오류 응답만으로 핸들이
   실제인지 확인할 수 없습니다.

두 가지 작업 모두 코드와 데이터에 있으므로 Azure Container Apps의
[세션 고정](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
설정은 기본값 그대로 둡니다. `none`.

## 복제본을 교체해도 상태 유지하기

`fleet.kill("A")` 는 복제본 A의 프로세스를 종료합니다. 로드 밸런서의 연결 시도가
실패하면 요청을 B로 보내고, B는 저장소에서 장바구니를 읽습니다.
`fleet.restart("A")` 는 새 프로세스 ID와 새
포트로 새 프로세스를 시작하고, 로드 밸런서에는 새 주소를 알려 줍니다. 다시 시작한 A는 자신이 생성되는 것을 본 적 없는
장바구니도 처리합니다. 이것이 수평 확장 특성입니다. 어떤 복제본도
무언가를 소유하지 않습니다.

## 중복 부작용 없이 재시도하기

위험한 장애 상황은 복제본이 커밋한 뒤 응답하기 전에
종료되는 것입니다. 테스트 훅은 `cheese` 호출에서 정확히 이 상황을 재현합니다:

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

다음 두 가지 규칙으로 안전하게 재시도할 수 있습니다:

- **새 JSON-RPC `id` 요청은 시도마다 새로 생성.** 는 `id` 응답과 해당 요청만 연결합니다. 사양은 이 값이
  보낸 쪽에서 아직 응답을 기다리는 다른 요청과 달라야 한다고 규정하지만, 작업이
  이미 수행되었는지는 알려 주지 않습니다. SDK는 시도할 때마다 새
  값을 할당하므로 중복 감지에 `id` 를
  사용하면 안 됩니다. 중복 감지에는 `id` 를 사용하지 마세요.
- **동일한 의도에는 동일한 작업 키 사용.** `add_item` 그리고
  `create_basket` 를 요구합니다 `operation_key`. 저장소는 같은 트랜잭션에서 각 키를 주체별로 저장하며, 인수의 지문과 결과도 함께 보관합니다.
  각 키는 주체별로 저장되며, 인수의 지문과 결과가 변경 사항과 동일한
  트랜잭션에 저장됩니다. 인수가 같은 요청이 반복되면 저장된 결과를
  와 함께 반환합니다. `replayed: true`인수가 <em>다르면</em> 요청은
  와 함께 거부됩니다. `Operation key already used for a different request`.

`client.py` 는 읽기 전용 도구나 작업 키를 포함한 호출만 재시도합니다.
키와 장바구니는 만료되므로 저장소 크기가 제한됩니다.

## 복제본 간 추적 연결

사양은 `traceparent`, `tracestate`와 `baggage` 키를
에 [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Context용으로 예약합니다. `client.py` 는 전체 `cheese`
작업에 하나의 추적 ID를 보내고, 각 시도마다 새 스팬 ID를 보냅니다:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

로드 밸런서는 전달한 추적 ID를 로그에 남기고, 각 복제본은 다음을 포함하는 JSON
`tool_call` 로그 행을 `trace_id`, `parent_span_id`, `jsonrpc_id`및
`operation_key`와 함께 기록합니다. 예상 출력에서 복제본 A는 커밋된
시도를 기록하고 복제본 B는 재생을 기록합니다. 둘 다 추적 ID
`ba68082fee58d280957fa593d06a6a0d`아래에 기록됩니다. 해당 ID를 검색하면 두 스팬을 모두 찾을 수 있습니다.
잘못된 형식의 `traceparent` 는 무시되며 복제본은 새 추적을 시작합니다.

이 실습은 OpenTelemetry 스팬을 내보내는 대신 로그 행을 기록하므로
수집기 없이도 읽을 수 있습니다. 필드 이름은
내보내기가 전송할 필드 이름과 일치합니다.

## 지연 시간, 호출 수 및 저장소 작업 측정

지연 시간 표에는 복제본 <em>프로세스별로</em>, 한 행이 있으므로 복제본을 다시 시작하면
새 행이 생깁니다:

- **시작 시간(ms)**: 프로세스를 생성한 시점부터 정상 상태의 `/healthz`.
- **콜드 시간(ms)**: 해당 프로세스가 처리한 첫 번째 MCP 요청까지의 시간입니다.
- **웜 p50(ms)**: 나머지 요청 시간의 중앙값입니다.
- **요청 수** 및 **저장소 작업 수**: 는 클라이언트와 각
  복제본의 `/stats` 경로, 로그 행에서 집계됩니다. 테스트는 이
  세 가지 값이 일치하는지 확인합니다.

이는 한 대의 컴퓨터에서 측정한 루프백 결과입니다. 인터프리터 시작 시간처럼
시간이 어디에 쓰이는지 보여 주지만 클라우드 지연 시간을 나타내지는 않습니다. 테스트는
타이밍 임계값이 아니라 불변 조건을 확인합니다. 두 복제본이 모두 요청을 처리하고 상태가 유지되는지 확인합니다.

## 측정값으로 비용 추정

`cost_estimate.py` 는 <strong>추정치</strong>, 이며 엔지니어링 실무에 해당하는 것으로 표시됩니다. 이는
청구서도 가격표도 프로토콜 요구 사항도 아닙니다:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

과정 자료에 가격을 포함하지 않는 이유는 가격이 변하고 지역과
통화에 따라 달라지기 때문입니다. 다음을 복사해 `prices.example.json` 로 `prices.json`저장한 뒤, 연결된 Azure 가격 페이지에서 단위
가격을 입력하고 다음을 실행하세요:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

이 추정치는 `infra/main.bicep`에 맞는 vCPU 및 메모리 크기를 사용합니다. 이는
월별 무료 제공량을 차감하지 않습니다. 무료 제공량은 구독의 모든 앱이 공유하기 때문입니다.
바쁜 앱에서는 선형 확장이 컴퓨팅 비용을 과대 추정하고,
이 `minReplicas` 유휴 복제본을 실행 상태로 유지하는 경우에는 과소 추정하므로 배포한다면
실제 수치와 비교하세요.

## 장기 실행 스트림과 호스팅 제한

짧은 도구 호출은 거의 모든 호스트에서 처리할 수 있습니다. 하지만 `subscriptions/listen` 스트림은
다릅니다. 하나의 요청이지만 응답 연결이 열린 채로 유지됩니다.

| 질문 | `subscriptions/listen` (프로토콜) | Azure Container Apps | Azure Functions, HTTP 트리거 |
| --- | --- | --- | --- |
| 요청 하나를 얼마나 오래 실행할 수 있나요? | 프로토콜 수준의 최대 시간은 없습니다. 클라이언트가 취소하거나 서버가 종료하거나 전송 연결이 닫힐 때까지 스트림이 열려 있습니다. | 수신 [요청 제한 시간은 240초입니다](https://learn.microsoft.com/azure/container-apps/ingress-overview). 요금이 부과되는 전용 워크로드 프로필에서 실행되는 프리미엄 수신은 [유휴 요청 제한 시간을 4~30분으로 늘립니다](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (기본값은 4분). | HTTP 트리거 함수는 [230초](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) 이내에 응답해야 합니다. 모든 요금제에서 이 시간이 지나면 호출자는 `502` 를 받지만 함수는 계속 실행됩니다. |
| 별도 실행 제한 | 없음. | 수신 제한 외에 요청별 제한은 없습니다. 복제본은 축소될 때까지 실행됩니다. | 함수 제한 시간: 사용량 기준 요금제는 기본 5분, 최대 10분입니다. Flex Consumption, Premium 및 Dedicated는 기본 30분입니다. |
| 스트림이 예기치 않게 종료되면 어떻게 되나요? | 는 [완료 결과 없이 전송 연결이 닫힙니다](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). 클라이언트는 다시 연결할 수 있으며, 반드시 `subscriptions/listen` 를 다시 보내고 최신 상태를 가져와야 합니다. 놓친 알림은 재생되지 않기 때문입니다. | 동일한 프로토콜 규칙이 적용됩니다. 축소 또는 새 리비전으로 인해 열린 스트림이 종료될 수도 있습니다. | 동일한 프로토콜 규칙이 적용되지만 훨씬 더 자주 발생합니다. |
| 이 실습에 적합한가요? | 사용하지 않습니다. 이 실습의 도구는 짧은 호출을 사용합니다. | 짧은 호출에는 적합합니다. 긴 스트림에는 재연결 후 다시 조회하는 클라이언트가 필요합니다. | 짧은 호출에는 적합합니다. 장기 실행 리슨 스트림은 HTTP 제한에 맞지 않습니다. |

호스팅 제한은 플랫폼의 특성입니다. 잦은 재연결을 허용할지는
엔지니어링 실무의 문제이지 프로토콜 요구 사항은 아닙니다. 240초의
Container Apps 제한으로 이벤트를 계속 보내는 스트림이 끊기는지는 여기서
검증하지 않았습니다. 이를 전제로 삼기 전에 직접 배포하여 테스트하세요.

## 선택 사항: 적은 비용으로 Azure Container Apps에 배포

> [!IMPORTANT]
> **검증되지 않은 배포.** 과정 작성자는 Bicep CLI 0.49.2로 컴파일 및 린트를 수행했지만
> `infra/main.bicep` 이미지를 빌드하거나
> 배포하세요. 이 단계에서는 비용이 청구되는 리소스인 Basic
> 컨테이너 레지스트리, 스토리지 계정, Log Analytics 작업 영역,
> 컨테이너 앱을 만듭니다. 예산은 알림을 보내지만 지출을 중단시키지는 않으며 비용
> 데이터는 8~24시간 지연될 수 있습니다. 완료한 후에는 모든 리소스를 삭제하세요.

`infra/main.bicep` 배포 규모를 작게 유지합니다:

- `minReplicas: 0` 기본적으로 설정되어 앱이 [0개까지 축소됩니다](https://learn.microsoft.com/azure/container-apps/scale-app)
  따라서 유휴 상태일 때는 사용 요금이 청구되지 않습니다.
- `maxReplicas: 2`, 템플릿에서 허용하는 최대값입니다.
- 세션 선호도 `none`, 단일 리비전 모드, 복제본당 0.25 vCPU 및 0.5GiB
  입니다.
- Log Analytics 일일 수집 한도와 30일 보존 기간.
- 실제 비용의 50% 및 90%, 예상 비용의 100%에서 알림을 보내는 월별 예산
  입니다.
- 관리 ID로 이미지를 가져오고 임의의 베어러 토큰을
  비밀로 전달합니다. 서버는 공개 fixture 토큰으로 루프백이 아닌 주소에서
  시작하는 것을 거부합니다.

> [!WARNING]
> 템플릿은 Azure Files 공유에서 SQLite 파일을 마운트합니다. 이렇게 하면
> 이 실습의 구성 요소를 하나로 유지할 수 있지만, 네트워크 파일 시스템에서의 SQLite는
> 동시성이 낮은 경우에만 안전합니다. 자세한 내용은
> [SQLite 자체 지침](https://www.sqlite.org/useovernet.html)을 참조하세요. 실제
> 트래픽에서는 동일한 저장소 계약을 관리형 데이터베이스에 적용하세요.

PowerShell 7과 Azure CLI를 사용해 배포합니다. `az acr build` 이미지를
Azure에서 빌드하므로 Docker가 필요하지 않습니다:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

스크립트는 MCP URL을 출력하고 `TWO_REPLICAS_TOKEN` 및
`TWO_REPLICAS_BOB_TOKEN` 을 출력하지 않고 PowerShell 세션에 설정합니다.

예열된 복제본 두 개를 측정하려면 측정하는 동안에만 최솟값을 높이세요:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

콜드 스타트를 측정하려면 앱이 0개까지 축소될 때까지 기다리세요. 축소는
쿨다운 후에 발생하므로
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
으로 확인하세요. 그런 다음 클라이언트를 다시 실행합니다. 첫 번째 요청에는 복제본 시작 시간이 포함됩니다.

복제본 이름은 `CONTAINER_APP_REPLICA_NAME` 환경 변수에서 가져옵니다.
저장소 작업과 추적 상관관계는
[Log Analytics의 콘솔 로그에서 확인할 수 있습니다](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

실제 비용을 측정하려면 Azure Portal에서 **비용 관리** > **비용
분석을 열고<strong>, 범위를 리소스 그룹으로 설정한 다음 </strong>미터별로 그룹화하고**, 를 사용해
일 단위 세분성으로 확인하세요. 이를 `cost_estimate.py` 출력과 비교하고
가정을 조정하세요. 데이터가 도착하는 데 하루 정도 걸립니다.

모든 리소스를 삭제합니다:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

두 번째 명령은 삭제가 완료되면 `false` 을 출력합니다.

## 검증

테스트를 실행하려면 `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

예상 결과: `7 passed`입니다. 각 테스트는 자체 복제본 쌍을 시작하므로
전체 테스트에는 1~2분이 걸립니다. 추가로 `-s` 를 지정하면 지연 시간 표를 볼 수 있습니다.

| 기준 | 테스트 |
| --- | --- |
| 호출이 두 프로세스를 번갈아 사용하며, 한 복제본에서 생성된 핸들을 세션 헤더 없이 다른 복제본에서 사용할 수 있음 | `test_calls_alternate_and_handle_works_on_both_replicas` |
| 다른 주체는 두 복제본 모두에서 거부되며, 토큰이 없는 요청은 `401` | `test_other_principal_is_denied_on_either_replica` |
| 핸들을 만든 복제본을 종료한 뒤 다른 복제본에서 작업을 계속하고, 이를 다시 시작해 양쪽에서 동일한 상태를 읽을 수 있음. bob은 계속 거부됨 | `test_recycling_a_replica_preserves_authorized_state` |
| 커밋 후 충돌이 발생하면 새 JSON-RPC와 `id` 동일한 작업 키로 재시도하며 항목이 중복되지 않음. 다른 인수에 같은 키를 사용하면 거부됨 | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| 하나의 추적 ID가 로드 밸런서와 두 복제본을 연결하며, 잘못된 `traceparent` 요청은 새 추적을 시작함 | `test_traceparent_correlates_spans_across_replicas` |
| 콜드 및 웜 지연 시간, 복제본별 요청 수, 저장소 작업을 측정하고 세 가지 방법으로 집계하여 레이블이 지정된 추정치에 반영함 | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| 루프백이 아닌 주소에 바인딩된 복제본은 공개 fixture 토큰을 거부함 | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

직접 확인해 보세요:

- 로드 밸런서는 연결 오류가 발생하면 장애 조치할 수 있지만, 요청을
  보낸 후에는 왜 그렇게 할 수 없을까요?
- 재시도 시 작업 키는 그대로 두고
  항목을 변경하면 어떤 문제가 생길까요?
- 표의 어떤 수치는 Azure에서 달라지고, 어떤 수치는
  그대로일까요?

## 출처 및 근거

사양 (2026-07-28):

- [상태 비저장성](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  및 [`_meta` 추적 컨텍스트](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [스트리밍 가능한 HTTP 전송](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [구독 및 취소](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([릴리스](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, 및 `streamable_http_app()` 다음 항목과 함께
  `stateless_http=True` 및 `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` 클라이언트의 `_meta`를 전달합니다. 여기에는
  `traceparent`: `src/mcp/server/mcpserver/context.py` 및
  `src/mcp/server/context.py`.
- 요청마다 새로운 JSON-RPC `id` 가 사용됩니다: `src/mcp/shared/jsonrpc_dispatcher.py`.
- 밸런서에서 발생한 `502` 은 `MCPError` 코드와 함께 표시됩니다 `-32603`:
  `src/mcp/client/streamable_http.py`.

Microsoft Learn의 Azure 문서:

- [수신 개요](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [세션 선호도](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  및 [환경 수신 설정](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [확장 규칙 및 복제본 제한](https://learn.microsoft.com/azure/container-apps/scale-app),
  [상태 프로브](https://learn.microsoft.com/azure/container-apps/health-probes),
  및 [Azure Files 스토리지 마운트](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [청구 및 무료 크레딧](https://learn.microsoft.com/azure/container-apps/billing)
  및 [기본 제공 환경 변수](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions 시간 제한](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  및 [HTTP 트리거 제한](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [예산 만들기](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  및 [Log Analytics 일일 한도](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- 가격: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/)및
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

과정 작성자는 다음을 컴파일하고 린트했습니다: `infra/main.bicep` (Bicep CLI 0.49.2를 사용해
경고 없이) 구문 분석했으며 `infra/deploy.ps1` 오류가 없었습니다. 다음 항목은 검증하지 않았습니다:
템플릿 배포, 이미지 빌드, 배포 스크립트 실행,
Azure Files에서의 SQLite 잠금, 예산 삭제, KQL 쿼리, 실제 비용,
그리고 Container Apps 또는 Functions가 긴 `subscriptions/listen`
스트림을 처리하는 방식.

## 다음 단계

다음으로 돌아가기: [실습 10, 배포 전략](../README.md)또는 다음 문서 읽기:
[상태 비저장 MCP 애플리케이션 확장](../../../05-AdvancedTopics/mcp-scaling/README.md)
(프로덕션 패턴 참조).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->