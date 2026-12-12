# 테넌트 데이터를 공유하지 않고 카탈로그 캐시하기

이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 중급. **예상 소요 시간:** 설정 시간
및 다운로드를 제외하고 45~60분입니다. CPython `3.13.17` 공식 `mcp` SDK `2.3.0`.

시작하기 전에 [페이지네이션 강의](../pagination/README.md).
를 완료하세요. 같은 카탈로그 아이디어와 같은 명령을 사용합니다.

서버가 결과의 유효 기간과 재사용 가능한 대상을 클라이언트에 알리는 방법을
알아봅니다. 그런 다음 SDK 클라이언트가 반복 읽기를 캐시에서 처리하는 모습을 살펴봅니다. 실행 가능한
서버 [및](../../../../04-PracticalImplementation/caching/server.py) 클라이언트 [는](../../../../04-PracticalImplementation/caching/client.py) 공식 SDK를 사용합니다.
TypeScript 포트 [에서는](typescript/README.md) 동일한 시나리오를
TypeScript SDK로 실행합니다.

## 학습 목표

- 결과에 `ttlMs` 및 `cacheScope` 를 설정하거나 서버 전체 힌트에서 값을 채웁니다.
- 어떤 클라이언트 호출이 서버에 도달하고 어떤 호출이 캐시에서 처리되는지
  예측하고, 요청 수를 세어 이를 입증합니다.
- 단일 호출에 사용할 `cache_mode` 값 `use`, `refresh`또는 `bypass`.
- 캐시 저장소를 공유하는 경우에도 비공개 결과가 하나의 인증 컨텍스트 안에
  유지되도록 합니다.
- 변경 알림이 도착하면 유효한 항목을 무효화하고, 여러 왕복으로 이루어진
  재시도는 절대 캐시하지 않습니다( (MRTR) ).
- 프롬프트 접두부 안정성과 카탈로그 캐시 적중률을 별도로 측정합니다.

## 캐시를 사용하는 이유

클라이언트는 모델을 실행하기 전, 다시 연결한 후, 사용자가 패널을 열 때 등 같은 목록이나 리소스를 여러 번 요청하는 경우가 많습니다.
응답이 바뀌지 않았다면 매번 요청하는 것은 시간과 서버 용량을 낭비합니다.
캐싱 사양인
[SEP-2549](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(에서는) 서버가 완전한 결과에 다음 두 가지 힌트를 첨부할 수 있습니다.

| 필드 | 의미 | 이 강의의 예시 |
| --- | --- | --- |
| `ttlMs` | 클라이언트가 결과를 유효하다고 간주할 수 있는 시간(밀리초)입니다. `0` 는 즉시 만료됨을 의미합니다. | 카탈로그 목록: `60000`. 실시간 상태: `0`. |
| `cacheScope` | `"public"` 결과에 사용자별 데이터가 없으면 `"private"` 그렇지 않으면 | 카탈로그 항목: `public`. 프로필: `private`. |

서버는 <strong>반드시</strong> 완전한 결과에 이러한 힌트를 포함해야 합니다. 해당 결과에는
`server/discover`, 네 가지 목록 메서드 및 `resources/read`가 포함됩니다.
`input_required` 결과가
[다중 왕복 교환](../../03-GettingStarted/18-multi-round-trip/README.md)
에서 나온 경우 캐시할 수 없습니다.

### TTL은 폴링 간격이 아닙니다

를 알람 시각이 아니라 유통기한으로 생각하세요. 클라이언트는 `ttlMs` 데이터가 필요할 때 신선도를 확인하고, 사본이 만료된 경우에만 다시 가져옵니다.
사양에 따르면 클라이언트는 TTL을 자동 백그라운드 재요청을 촉발하는
폴링 간격으로 **취급해서는 안 됩니다(SHOULD NOT).** 폴링을 선택하는 구현은
지터와 백오프를 적용해야 합니다(MUST).
콜드, 웜, 만료 테스트에서 이를 확인할 수 있습니다. 항목이 만료되더라도 **코드가 항목을 다시 읽기 전까지 요청 수는 바뀌지 않습니다.** 전체 예제 실행하기

이 디렉터리에서 Python
을 사용합니다:

## 클라이언트는 서버를 하위 프로세스로 실행하고 일부 리소스를 두 번 이상 읽은 뒤 반환된 내용을 출력합니다. 서버 응답에는 서버에 도달한 각 읽기마다 증가하는 숫자가 포함됩니다. 숫자가 반복되면 클라이언트가 해당 읽기를 캐시에서 처리한 것입니다.

실제 출력은 여러 줄에 걸쳐 들여쓰기되어 있습니다. 다음과 같이 읽으세요. `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

두 번째 항목 읽기는 캐시 적중이므로 응답 1을 반복합니다.
실시간 상태에는
가 있으므로 두 읽기 모두 서버에 도달합니다.
세 번째 프로필 읽기에는

```json
{
  "supported_versions": ["2026-07-28"],
  "catalog": {"ttl_ms": 60000, "cache_scope": "public"},
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ]
}
```

가 사용됩니다. 응답 5를 가져와 저장하므로 네 번째 읽기에서는 응답 5를 재사용합니다.

- PowerShell에서 활성화가 차단되면 각 명령에서
- 대신 `ttlMs: 0`을 실행하세요.
- 서버 이해하기 `cache_mode="refresh"`server.py
  는 저수준 SDK를 사용하며 두 가지 방식으로 힌트를 설정합니다.

서버 전체 힌트 `.\.venv\Scripts\python.exe` 는 모든
페이지의 두 필드를 채웁니다. 사양에서는 한 목록의 모든 페이지에 동일한 `python` 값을 사용하도록 요구하며, 서버 전체 힌트를 사용하면 이를 보장할 수 있습니다.

## 결과별 값

[은](../../../../04-PracticalImplementation/caching/server.py) 핸들러가 각 `Server` 마다
및

- **를 반환합니다. URI마다 값이 다르기 때문입니다. 핸들러가 설정한 필드는 항상 서버 전체 힌트보다 우선합니다..** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  리소스 `resources/list` 이유
  모든 사용자에게 동일하며 거의 바뀌지 않습니다. `cacheScope`콘텐츠는 요청자가 누구인지에 따라 달라집니다.
  읽을 때마다 바뀝니다.
- **먼저 다중 왕복 교환을 통해 형식을 요청합니다. 힌트가 무엇이든 클라이언트는 이를 캐시하지 않습니다..** 는 이 리소스 여섯 개를 한 번에 세 개씩 반환하므로 두 번째 `resources/read` 페이지에는 커서 `ttl_ms` 가 있습니다. 프로필 및 보고서 텍스트에는 결과를 받는
  `cache_scope` 호출자가 표시됩니다. 이 인수는 인증 미들웨어가 확인하는 `ReadResourceResult`ID를 대신합니다. 기본값은 "로그인한 사용자"입니다.
  는 결과에 호출자별 정보가 전혀 없는 경우에만 선택하세요.
  공유 게이트웨이나 프록시는 원래 요청에 인증이 있었더라도 공개 결과를 어떤 사용자에게든 제공할 수 있습니다.

| 클라이언트 이해하기 | `ttlMs` | `cacheScope` | SDK는 기본적으로 캐시합니다. |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | 는 |
| `account://profile` | `30000` | `private` | 해당 클라이언트 전용 메모리 내 저장소를 사용하며 서버의 힌트를 따릅니다. 공유 저장소가 없더라도 클라이언트의 수명 동안 인증 컨텍스트를 고정하세요. |
| `status://live` | `0` | `private` | 를 전달하면 캐싱을 끌 수 있습니다. |
| `report://export` | `30000` | `private` | 클라이언트는 다음 항목만 캐시합니다. |

`resources/list` 의 첫 페이지와
입니다. 커서가 있는 후속 페이지는 항상 서버에 도달합니다. 빈 문자열 커서도 첫 페이지가 아니라 커서로 취급됩니다. `catalog-v1:3`결과는 URI를 키로 사용합니다.
를 전달하는 호출은 항상 서버에 도달한 다음 `build_server(caller=...)` 캐시 항목을 대체합니다.
MRTR 재시도는 절대 캐시하지 않기
다중 왕복 교환은

으로 요청에 응답한 다음 클라이언트가 재시도하도록 합니다. `public` 및
를 사용합니다. 사양에 따르면
가 있는 중간

## 결과는 캐시할 수 없으며 캐싱 힌트도 포함하지 않습니다. 또한 다중 왕복 요청 메커니즘을 통해 요청을 재시도하여 생성된 결과, 즉

또는 `Client` 를 전달하는 요청의 결과는 캐시해서는 안 된다고(MUST NOT) 명시합니다. 이러한 결과는 캐시 키에 포함되지 않은 입력에 따라 달라지기 때문입니다. `Client(server, mode="2026-07-28")` 가 그 이유를 보여줍니다. 최종 결과에는
및
가 있지만, 텍스트는 사용자가 선택한 형식에 따라 달라집니다.
클라이언트가 URI만을 기준으로 결과를 캐시하면 다음 읽기에서 다시 요청하지 않고 이전 답변을 재사용합니다. `cache=None` Python SDK 클라이언트는 이 규칙을 대신 따릅니다. 클라이언트는

를 통해 얻은 결과를 절대 캐시하지 않으며,

- 또는 **로 미리 캐시 항목을 채운 호출은 캐시를 읽거나 쓰지 않고 항상 서버에 도달합니다. 각 왕복은 실제 요청으로 계산됩니다. 두 번의** 읽기는 서버에 네 번 도달합니다. `tools/list`, `prompts/list`, `resources/list`캐시 모드 선택하기
  `resources/templates/list`캐시 가능한 각 호출은
  을 허용합니다.
  캐시 읽기?
- `resources/read` 캐시 쓰기?

사용 사례 `meta` 기본값
예

### 예

일반적인 읽기입니다. [아니요](../../03-GettingStarted/18-multi-round-trip/README.md)
예 `resultType: "input_required"`예를 들어 직접 쓰기 작업을 한 뒤처럼 데이터가 바뀐 것을 알고 있는 경우입니다.
아니요 `inputResponses` 아니요 `requestState`캐시를 건드리지 않고 일회성으로 최신 답변이 필요한 경우입니다.
항목이 제거되는 경우 `resultType: "input_required"` TTL만이 항목을 오래된 상태로 만드는 유일한 요인은 아닙니다. 클라이언트는 다음과 같은 경우에도 항목을 제거합니다.
목록의 후속 커서가
를 반환하면 첫 페이지가 제거됩니다. 사양에 따르면 커서가
`inputResponses` 유효하지 않게 된 경우 클라이언트는 `requestState`—**모든 캐시 페이지를 버리고** 처음부터 다시 가져와야 합니다(SHOULD).
일치하는 변경 이벤트가

`report://export` 스트림에 도착하면 목록이나 리소스가 제거됩니다. `ttlMs: 30000` 구독 강의
`cacheScope: "private"`에서는 스트림 자체를 살펴봅니다.
변경 알림에 따라 무효화하기
사양에 따르면 관련 알림을 받았을 때 캐시된 응답이 여전히 유효한 상태라면 알림은

캐시된 응답을 무효화하며
즉시 만료된 것으로 간주해야 합니다. MCP에서는 변경 알림이 `input_required`스트림으로 전달되므로
`input_responses` 블록이 열려 있는 동안에만 이를 받습니다. `request_state` Python SDK에서는 이러한 무효화가
자동으로
이루어집니다. 제거 코드를 직접 작성할 필요가 없습니다. 수신 스트림이 열려 있는 동안 클라이언트는 루프가 이벤트를 받기 전에 일치하는 항목을 제거합니다. `report://export` 이벤트

### SDK가 제거하는 항목

도구 목록 변경 `cache_mode`:

| `cache_mode` | 캐시된 | 첫 페이지. | 프롬프트 목록 변경 |
| --- | --- | --- | --- |
| `"use"` (캐시된) | 첫 페이지. | 리소스 목록 변경 | 캐시된 |
| `"refresh"` | 및 | 첫 페이지. 목록 변경은 | 항목을 제거하지 않습니다. |
| `"bypass"` | 리소스 업데이트 | 해당 URI의 캐시된 | 항목만 제거됩니다. |

### 따라서 이벤트 후 첫 읽기는 정확히 한 번 서버에 도달하고, 그다음 읽기는 다시 웜 상태가 됩니다. 다른 방법으로 변경 사항을 알게 되었다면 다음 읽기에서 직접

을 전달하세요.

- 는 `-32602`
  (`Invalid Params`)처리기를
  메모리 내 이벤트 버스에 연결하므로 항목이 여전히 유효한 동안 테스트에서 변경 이벤트를 게시할 수 있습니다. **캐시 저장소를 안전하게 공유하기** 저장소를 공유하는 게이트웨이나 다중 사용자 호스트에서는 사용자뿐 아니라
  인증 컨텍스트도
- 분리해야 합니다. 동일한 주체라도 범위, 테넌트, 자격 증명 또는 유효 권한이 다를 수 있습니다. 사양에 따르면 비공개
  `subscriptions/listen` 캐시는 서로 다른 인증 컨텍스트 간에 공유해서는
  [안 되며, 여기에는](../../03-GettingStarted/19-subscriptions/README.md)
  서로 다른 액세스 토큰도 포함됩니다.

### client.py의

도우미는 발급자, 주체, 테넌트, 대상, 유효 범위, 자격 증명 ID 및 권한 정책 버전으로부터 파티션을 만듭니다.
필드를 해시하기 전에 범위를 정렬하므로 범위 순서가 파티션을 바꾸지 않습니다. **실행 가능한 이 설정 예제는** 테스트 픽스처를
사용하며 실제 인증을 사용하지 않습니다. 애플리케이션에서는 자격 증명을 검증하고 유효 권한을 확인한 후 신뢰할 수 있는 인증 및 권한 부여 미들웨어에서 모든 필드를 채우세요. `2026-07-28`는 사용자 지정 저장소를 사용할 때 필수입니다. 주체 ID만 사용하거나
도구 인수 또는 검증되지 않은 토큰 클레임을 신뢰하여 파티션을 선택하지 마세요. 필드를 해시하는 것은 자격 증명을 검증하거나 권한을 부여하지 않습니다. `subscriptions/listen` 는 신뢰할 수 있는 미들웨어가 검증된 자격 증명 하나에 할당하는 불투명한 식별자입니다.
주체와 범위가 바뀌지 않더라도 토큰이 교체되면 이 값을 변경하세요. 캐시 키나 로그에 전달자 토큰을 넣지 마세요. `client.listen(...)` 는 새 토큰을 발급하지 않고 권한을 취소하는 경우처럼 유효 권한이 바뀌면 변경됩니다. 이 예제에서는 범위 기반 정책을 사용합니다. 정책이 의존하는 다른 역할이나 클레임도 포함하거나, 동등한 컨텍스트를 신뢰성 있게 식별할 수 없다면 캐시 재사용을 비활성화하세요.

권한 부여 컨텍스트 필드가 바뀔 때마다 **새 파티션으로**. 새 인스턴스를 구성하세요. 같은 주체의 범위가 줄어드는 경우도 포함해 이
필드 중 하나라도
바뀌면 해당합니다.

| 권한이 변경된 후에는 이전 클라이언트를 재사용하지 마세요. | 새 권한 부여 컨텍스트로 이전 클라이언트를 재사용하지 마세요. |
| --- | --- |
| 권한 변경 후에는 이전 클라이언트를 재사용하지 마세요. | 인증이 변경된 후에는 이전 클라이언트를 재사용하지 마세요. `tools/list` 권한 컨텍스트 필드가 변경되면 이전 클라이언트를 재사용하지 마세요. |
| 권한이 달라지면 새 클라이언트를 사용하세요. | 이전 컨텍스트의 클라이언트는 재사용하지 마세요. `prompts/list` 권한 변경 시 클라이언트를 새로 만드세요. |
| 인증 컨텍스트가 달라지면 새 클라이언트를 사용하세요. | 이전 권한 컨텍스트를 그대로 사용하지 마세요. `resources/list` 변경된 권한을 반영하는 새 클라이언트를 만드세요. `resources/templates/list` 권한이 갱신되면 클라이언트도 새로 만드세요. `resources/read` 인증 정보가 바뀐 후에는 기존 클라이언트를 재사용하지 마세요. |
| 새 컨텍스트를 위해 새 클라이언트를 구성하세요. | 이전 권한 상태의 클라이언트를 재사용하면 안 됩니다. `resources/read` 권한 변경마다 새로운 클라이언트를 사용하세요. |

새 파티션을 사용해 클라이언트를 다시 구성하세요.
권한 컨텍스트가 변경된 뒤 기존 클라이언트를 재사용하지 마세요.
권한 변경 사항을 반영한 새 클라이언트를 사용하세요. `cache_mode="refresh"` 인증 컨텍스트가 바뀐 경우에도 마찬가지입니다.

`build_server(bus=...)` 권한 변경 후에는 새 인스턴스를 사용하세요. `subscriptions/listen` 이전 클라이언트를 계속 사용하지 마세요.
권한 변경 시 캐시 파티션도 달라져야 합니다.
새 파티션에 맞는 클라이언트를 만드세요.

## 권한 컨텍스트 변경 후 기존 클라이언트를 재사용하지 마세요.

인증 정보가 변경되면 클라이언트를 새로 구성하세요. **새 권한 컨텍스트에 이전 캐시를 재사용하지 마세요.
권한 필드 변경 시 새 파티션을 적용하세요.**, 권한 변경에 맞춰 클라이언트를 다시 만드세요.
기존 클라이언트는 폐기하고 새로 구성하세요.
새 인증 컨텍스트를 반영한 클라이언트를 사용하세요. **권한이 바뀌면 새 클라이언트를 생성하세요.** 이전 권한 상태로 캐시를 공유하지 마세요.
새 파티션을 적용한 클라이언트로 교체하세요.

권한 정보가 변경된 후에는 새 클라이언트가 필요합니다. `AuthorizationContext` 권한 컨텍스트가 달라졌다면 이전 클라이언트를 재사용하지 마세요. [변경된 권한에 맞춰 클라이언트를 다시 생성하세요.](../../../../04-PracticalImplementation/caching/client.py) 이전 인증 컨텍스트로 캐시를 재사용하지 마세요.
권한이 변경될 때마다 파티션도 변경하세요.
새 컨텍스트에서 새 클라이언트를 사용하세요.
변경된 인증 정보를 반영한 클라이언트를 구성하세요.

권한 컨텍스트 변경 후 캐시 재사용을 피하세요. **새 파티션으로 클라이언트를 다시 만드세요.**, 이전 클라이언트를 그대로 두지 마세요.
권한 변경에 따라 캐시 파티션도 갱신하세요.
인증이 변경되면 클라이언트도 새로 구성해야 합니다.
새 권한 컨텍스트용 클라이언트를 사용하세요.

```python
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from client import AuthorizationContext

context = AuthorizationContext(
    issuer="https://issuer.example",
    subject="alice",
    tenant="team-a",
    audience="https://contoso.example/mcp",
    scopes=frozenset({"profile:read"}),
    credential_id="fixture-credential-1",
    policy_revision="fixture-policy-1",
)
store = InMemoryResponseCacheStore()
cache = CacheConfig(
    store=store,
    partition=context.cache_partition(),
    target_id="https://contoso.example/mcp",
)
```

- `partition` 새 파티션을 적용한 클라이언트를 생성하세요.
  기존 인증 상태의 클라이언트를 재사용하지 마세요. `clientInfo`권한 컨텍스트가 변경되면 새 클라이언트를 구성하세요.
  권한이 바뀐 후에는 캐시를 공유하지 마세요.
- `credential_id` 새 파티션으로 클라이언트를 교체하세요.
  인증 정보를 갱신한 뒤 기존 클라이언트를 사용하지 마세요.
  권한 변경 사항이 반영된 클라이언트를 만드세요.
- `policy_revision` 변경된 컨텍스트에 맞는 새 클라이언트를 사용하세요.
  캐시 파티션이 달라지면 클라이언트도 새로 만들어야 합니다.
  권한 컨텍스트 변경 후 기존 클라이언트를 재사용하지 마세요.
  새 인증 컨텍스트에 대해 새 클라이언트를 구성하세요.
- 권한 상태가 바뀌면 새 인스턴스를 사용하세요. `Client` 이전 권한 컨텍스트에 연결된 클라이언트를 재사용하지 마세요. **권한 정보가 변경되었을 때에는** 기존 클라이언트를 재사용하지 마세요.
  동일한 주체의 범위가 축소되는 경우를 포함해 컨텍스트 필드가 바뀌면 새 파티션으로 새 인스턴스를 구성하세요.
  권한 변경 후에는 이전 클라이언트를 재사용하지 마세요.
- `target_id` 서버를 식별합니다. 사용자 지정 저장소를 사용할 때 필수이며
  서버가 URL이 아닌 경우, 예를 들어 stdio 하위 프로세스인 경우에 해당합니다.

캐시된 비공개 데이터를 조회하기 전에 인증 및 권한 부여를 수행하세요. TTL은
자격 증명의 유효 기간을 늘리지 않으며, `cacheScope` 대신할 수 없습니다
리소스별 접근 제어를. 이 실습의 프로필 텍스트와 컨텍스트 값은
테스트용 데이터일 뿐이며, 이 실습은 토큰 검증기나 권한 서비스를 구현하지 않습니다.

> [!WARNING]
> `share_public=True` 서버가 다음으로 표시한 항목을 제공합니다 `"public"` 모든
> 해당 기능도 활성화한 파티션에. 결과에 올바르게 라벨을 지정한다고
> 신뢰할 수 있는 서버에서만 활성화하세요. 비공개 결과에 잘못된 라벨이 붙으면
> 사용자 간에 유출될 수 있습니다. 이 설정과 관계없이 비공개 항목은 공유되지 않습니다.

## 서버에 도달하는 요청 세기

클라이언트 상태만 확인하는 캐시 테스트는 통과할 수 있지만, 클라이언트가 여전히
서버를 호출하거나 한 호출자의 데이터를 다른 호출자에게 제공할 수 있습니다. 이 실습의
서버는 핸들러가 받는 모든 요청을 다음과 같이 기록합니다: `(method, cursor or
URI)` 쌍으로 `Counters.requests`에. TypeScript 포트도 같은 기록을
에 `RequestLog`남깁니다. 각 테스트는 이 기록을 검증하고, TTL이 만료될 때까지 기다리는 대신
테스트용 시계를 사용합니다.

| 시나리오 | 서버에 도달하는 요청 | Python 테스트 | TypeScript 테스트 |
| --- | --- | --- | --- |
| 최초 읽기 | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| TTL 내 재조회 | 추가 요청 0회 | 동일한 테스트 | 동일한 테스트 |
| 만료된 항목 읽기 | 다음 읽기에서 1회 추가. 만료만으로는 아무 요청도 보내지 않습니다. | 동일한 테스트 | 동일한 테스트 |
| 서로 다른 커서 | 첫 페이지에 1회, 이후 반복된 커서라도 이어지는 호출마다 1회 | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| 빈 커서 `""` | 커서로 전송되는 1회. 캐시된 첫 페이지를 제공하지 않습니다. | 동일한 Python 테스트이며, [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| 공유 저장소에서 호출자 전환 | 비공개 프로필의 경우 권한 부여 컨텍스트마다 1회, 따라서 호출자 둘이면 2회. 어느 호출자도 다른 호출자의 항목을 볼 수 없습니다. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| 목록이 최신 상태인 동안 리소스 목록이 변경됨 | 한 번만 1회 추가. 이후 읽기는 다시 캐시에서 처리되고, 읽은 항목은 캐시에 남습니다. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| 리소스 업데이트 | 해당 URI에 대해서만 1회 추가 | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR 교환 또는 시드된 재시도 | 매 라운드마다, 매번: 완료된 읽기마다 2회, 시드된 재시도마다 1회 | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

이 [TypeScript 포트](typescript/README.md) 에는 횟수에서 확인할 수 있는 몇 가지 차이점이
있습니다. 커서가 없는 호출에서 클라이언트는 모든 페이지를 순회하고 결합된 목록을 캐시하므로, 최초 목록 요청은 여기서 두 번의
`listResources()` 요청을 보냅니다.
은 캐시된 페이지를 제거하지 않으므로 `-32602`이 실습에서
페이지를 직접 새로고침합니다. 또한 `readResource()` 은 다음 경로로 얻은 결과도 캐시하므로
`input_required`TypeScript 실습에서는 MRTR 라운드를 캐시 외부에서 진행합니다.

### 프롬프트 접두부의 안정성은 별도로 측정하기

카탈로그 캐시 적중은 MCP 요청을 줄여 줍니다. 모델 제공자의 프롬프트 캐시는
다른 것을 절약합니다. 프롬프트의 시작 부분이 지난번과
바이트 단위로 완전히 같을 때만 작업을 재사용합니다. 이 둘은 서로 다른 수치이므로
별도로 측정하세요.

[client.py](../../../../04-PracticalImplementation/caching/client.py) 는 모델 프롬프트에 사용할 카탈로그를 다음과 같이 렌더링합니다:
`catalog_prompt_prefix()`을 사용합니다. 서버의 순서를 유지하고
가져올 때마다 달라지는 내용은 제외합니다. 모델 턴 다섯 번에 걸쳐 (최초, 캐시 적중, 만료,
목록 변경 후, 다시 캐시 적중),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
다음 두 수치를 모두 기록합니다:

| 측정 항목 | 5턴 동안의 결과 | 이유 |
| --- | --- | --- |
| 카탈로그 캐시 적중률 | 첫 페이지 읽기 5회 중 2회 | 만료와 목록 변경 모두 다시 가져오기를 유발합니다. |
| 안정적인 프롬프트 접두부 | 서로 다른 접두부 1개 | 카탈로그 내용이 바뀌지 않았으므로 다시 가져와도 같은 바이트로 렌더링됩니다. |
| 가져오기 시각이 포함된 접두부 | 서로 다른 접두부 5개 | 캐시 적중 중에도 변동 값 하나가 프롬프트 캐시 재사용을 막습니다. |

카탈로그 적중률이 낮아도 프롬프트 캐시 재사용에 반드시 손해를 주는 것은 아니며,
적중률이 높다고 해서 재사용이 보장되는 것도 아닙니다. 실습: 모델에 전달할 텍스트는
카탈로그 내용만으로 안정적인 순서로 렌더링하고, 타임스탬프와 요청
ID는 프롬프트 접두부에서 제외하세요. 프롬프트 캐싱은 MCP가 아니라
모델 제공자의 기능이며, 이 실습은 모델을 호출하거나 제공자의 캐시를 측정하지 않습니다.

### 격리 테스트가 실패할 수 있는지 확인하기

실습: 격리 테스트를 작성한 뒤, 테스트가 보호하는 코드를 일부러 망가뜨리고
예상한 이유로 테스트가 실패하는지 확인하세요.
[client.py](../../../../04-PracticalImplementation/caching/client.py)에서 `cache_partition()` 를 수정해
모든 컨텍스트에 동일한 문자열을 반환하게 한 다음 실행하세요:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

그러면 Bob이 Alice의 캐시된 프로필을 받으며 테스트가 실패합니다. 출력에는
다음이 포함됩니다:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

변경 사항을 되돌리고 계속하기 전에 테스트를 다시 실행하세요. 파티션이 상수여도
통과하는 테스트는 호출자가 서로 분리되어 있음을 증명하지 못합니다.

## 동작 검증

이 [캐싱 테스트는](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) 실제 SDK
클라이언트로 이 서버를 대상으로 실행됩니다. 기다리는 대신 테스트용 시계를 사용하며, 다음을
검증합니다:

- 목록 힌트는 정확히 `ttlMs` 이 지날 때까지 적용되고, 그 후 다시 가져옵니다.
- 이어지는 페이지는 항상 서버에 요청하며, 오래된 커서는 캐시된 첫 페이지를 제거합니다.
  캐시된 첫 페이지를 제거합니다.
- `ttlMs: 0`, `refresh`및 `bypass` 는 위 표에 설명된 대로 동작합니다.
- 공유 저장소에서는 두 번째 주체가 비공개 결과를 다시 가져옵니다. 양쪽 클라이언트에서
  `share_public` 를 활성화하면 공개 결과는 재사용되지만
  비공개 결과는 재사용되지 않습니다.
- 동일한 주체는 동일한 권한 부여
  컨텍스트에서만 비공개 항목을 재사용합니다. 축소된 범위, 교체된 자격 증명, 변경된 정책 리비전
  또는 다른 테넌트는 모두 새로 읽기를 유발하며, `share_public=True`.
- 최초·캐시 적중·만료된 읽기, 서로 다른 커서, 호출자 전환, 목록
  변경, 리소스 업데이트 및 MRTR 라운드는 요청 횟수 표에 나온 대로 정확한 요청을
  [보냅니다](#count-the-requests-that-reach-the-server).
- 프롬프트 접두부 안정성은 카탈로그 캐시 적중률과 별도로
  측정합니다. 5턴 동안 접두부는 하나이며, 그중 캐시 적중은 두 번뿐입니다.
- 문서에 나온 클라이언트는 앞서 표시한 출력을 출력합니다.

이 [페이지네이션 테스트는](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 다음 사항을
검사합니다: 빈 커서와 커서 생략이 서로 다르게 처리되는지 여부입니다.

이 디렉터리에서 Python 테스트 모음을 실행하세요:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

TypeScript에서 동일한 시나리오를 실행하려면 다음을 따르세요:
[TypeScript 포트](typescript/README.md).

## 계속 학습하기

**확인:** 서버가 `ttlMs: 300000` 를 반환합니다 `tools/list`일 때. 클라이언트가
5분마다 `tools/list` 호출해야 할까요? 아닙니다. TTL은 클라이언트의 복사본이 얼마나 오래
최신 상태로 유지되는지를 알려 줍니다. 다음에 목록이 필요할 때 가져오고, 복사본이
오래되었다면 갱신하면 됩니다.

다음으로
[구독 강의에서](../../03-GettingStarted/19-subscriptions/README.md)변경 이벤트가 폴링을 어떻게 대체하는지 알아보거나,
실용적인 구현으로 [돌아가세요.](../README.md).

## 출처 및 근거

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`및 `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` 및 `@modelcontextprotocol/server@2.4.0`
  에 관한 [TypeScript 포트](typescript/README.md).
- [캐싱 사양](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  및 [2026-07-28 변경 로그](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [페이지네이션 사양](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->