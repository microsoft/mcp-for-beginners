# 게이트웨이 정책: 게이트웨이가 실제로 전달하는 요청을 인가하기

> 이 강의는 다음을 대상으로 합니다 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

많은 MCP 배포 환경에서는 서버 앞에 게이트웨이를 둡니다. 게이트웨이는 트래픽을 라우팅하고,
속도 제한을 적용하며, 인가합니다. 이때 JSON을 파싱하지 않는 경우가 많습니다. 2026-07-28부터
HTTP 클라이언트는 JSON-RPC 메서드, 도구 또는 리소스 이름,
그리고 선택한 도구 인수를 HTTP 헤더에 복사해 게이트웨이가 이를
저렴한 비용으로 처리할 수 있게 합니다. 이 헤더는 클라이언트가 주장하는 내용이지 사실이 아닙니다. 이 실습에서는
헤더와 본문이 일치함을 입증하고, 토큰을 인증한 다음, 전달할 토큰과 본문을 기준으로 인가하는
게이트웨이를 만듭니다. 헤더만을 기준으로 인가하지는 않습니다.
절대로

사무실 건물의 안내 데스크를 떠올려 보세요. 방문자 스티커에는 "3층,
Sam과 회의"라고 적혀 있습니다. 경비원은 스티커의 내용이 방문자
기록의 예약 내용과 일치하는지 확인하고, 신분증을 확인한 뒤 예약 내용과 신분증을 바탕으로
판단합니다. 예약 내용과 다른 스티커를 보여 주면 안내 데스크로 돌아가야 하고,
스티커만으로는 문이 열리지 않습니다.

## 학습 목표

- 확인 `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`그리고 `Mcp-Param-*`
  JSON-RPC 본문과 대조하고, 불일치하면 HTTP 400으로 거부합니다. `-32020`.
- 비밀이 아닌 도구 인수에 `x-mcp-header`를 주석으로 표시하고, 사양에서 금지하는
  주석을 인식합니다.
- 인증 정보를 (서명, 발급자, 대상, 만료 정보와) 분리하고
  인가 (범위)를 별도로 유지하며, 투영된 헤더가 절대 접근 권한을 부여하지 않음을 입증합니다.
- 다음을 반환하고 `403 insufficient_scope` 챌린지를 반환한 다음, 범위 한 단계 올리기를 제한된 방식으로 실행하여
  필요한 범위의 합집합을 요청하고 사용자가 거부하는 경우를 처리합니다.
- W3C `traceparent`, `tracestate`를 전달하고 `baggage` MCP 홉을 거쳐
  다운스트림 제공자까지 전달한 다음, 이동 중 민감한 정보를 제거합니다.
- 응답을 받지 못한 쓰기 요청을 새 요청 ID와 동일한
  작업 키로 재시도하여 쓰기가 한 번만 수행되도록 합니다.

## 사전 요구 사항

다음을 완료하세요 [OAuth로 보호되는 MCP 인사말](../mcp-oauth2-demo/README.md),
[MCP 도구 요청 라우팅](../mcp-routing/README.md)및
[무상태 요청 및 명시적 핸들](../../03-GettingStarted/17-stateless-core/README.md).
다음 [CIMD 인가 샘플](../../02-Security/samples/cimd-dcr-auth/README.md)
은 이 실습의 기반이 되는 헤더 및 RFC 9207 검사를 소개합니다.

| 언어 | 런타임 | 고정 SDK 버전 | 안내 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 솔루션](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` 및 `@modelcontextprotocol/client` 2.4.0 | [TypeScript 솔루션](solution/typescript/README.md) |

클라우드 구독, 실제 ID 공급자 또는 프로덕션 자격 증명은 필요하지 않습니다. 모든 작업은
로컬에서 실행되며, `127.0.0.1` 서명 키가 의도적으로 공개된 로컬 발급자를 사용하므로 절대 재사용하지 마세요. 이 강의 마지막에 나오는 Azure API Management 정책은
선택 사항이며 테스트되지 않은 선택 실습입니다.
선택 실습입니다.

## 요청 흐름

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

각 솔루션은 동일한 네 부분으로 구성됩니다:

| 부분 | Python | TypeScript | 기능 |
| --- | --- | --- | --- |
| 게이트웨이 | `gateway.py` | `src/gateway.ts` | 유효성 검사, 인증 및 인가를 수행하고, 스팬을 기록한 뒤 확인한 바이트를 그대로 전달합니다. |
| MCP 서버 | `server.py` | `src/server.ts` | 를 노출하고 `get_forecast(region)` 및 `book_slot(operation_key, region, slot)`를 다시 확인한 다음 제공자를 호출합니다. |
| 호스트 클라이언트 | `client.py` | `src/client.ts` | 헤더를 복제하고, 범위를 한 단계 올리며, 추적 컨텍스트를 전파하고, 응답을 받지 못한 경우 안전하게 재시도합니다. |
| 실습용 발급자 | `tokens.py` | `src/tokens.ts` | HS256 토큰을 발급 및 검증하고, 가짜 동의와 코드 교환을 실행합니다. |

## 실습 실행

에서 [`solution/python`](solution/python/README.md)고정된 SDK를 설치하고
호스트 클라이언트를 실행합니다. 그러면 제공자, MCP 서버, 게이트웨이가
사용 가능한 루프백 포트에서 시작됩니다.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

예상 출력:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| 출력 | 설명 |
| --- | --- |
| `tools/list` | 두 도구 모두 제외되지 않으므로 `x-mcp-header` 주석은 유효합니다. |
| `same_trace` | 서버의 스팬은 호스트의 추적 ID를 공유합니다. |
| `provider hop` | 호스트가 전송한 내용: `tenant=contoso,user.email=alice@example.com`. 허용 목록에 있는 `tenant` 항목만 제공자에 도달했습니다. |
| `step-up consent` | 토큰에 다음이 있었습니다: `forecast:read`. 챌린지는 `book_slot` 를 요청했고, 클라이언트는 두 범위의 합집합을 요청했습니다. `slots:book`를 요청했고, 클라이언트는 두 범위의 합집합을 요청했습니다. |
| `book_slot` | 게이트웨이는 예약이 확정된 후 첫 응답을 버렸습니다. 재시도는 새 요청 ID와 동일한 작업 키를 사용했으므로 저장소는 두 번째 예약을 만들지 않고 기존 예약을 재생했습니다. |

TypeScript 솔루션에는 테스트만 있습니다. 다음 위치에서
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## 라우팅 헤더를 본문과 대조하기

Streamable HTTP 클라이언트는 모든 POST 요청에 다음 헤더를 보냅니다. 게이트웨이는
JSON을 파싱하지 않고도 이를 읽을 수 있으므로, 먼저 그 내용이 사실인지 확인해야 합니다.

| 헤더 | 본문의 출처 | 필수 요청 |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | 모든 요청 |
| `Mcp-Method` | `method` | 모든 요청 |
| `Mcp-Name` | `params.name` | `tools/call` 및 `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

이름을 지정하는 대상이 없는 메서드(예: `tools/list` 또는 `server/discover`)에는
`Mcp-Name`가 없으며, 게이트웨이는 이를 허용합니다:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

유효한 요청에서 한 가지를 바꾸면 게이트웨이는
무엇이든 전달하기 전에 거부합니다. 다음은
[2.x 보안 샘플](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
이 서버에 보내는 것과 동일한 부정 테스트 사례입니다:

| 유효한 요청에서 변경한 내용 | 결과 | Python 테스트 |
| --- | --- | --- |
| 제거 `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| 전송 `Mcp-Method: tools/list` 와 함께 `tools/call` 본문 | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| 전송 `tools/call` 없이 `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| 전송 `resources/read` 와 함께 `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| 제거 `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| 전송 `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` 와 함께 `data.supported` | `test_older_protocol_version_rejected_400_32022` |

위의 유효한 `tools/list` 요청에는 `Mcp-Name`가 없으며,
`test_tools_list_without_mcp_name_passes`.

의 경우 `resources/read`, `Mcp-Name` URI가 포함됩니다. 예를 들어
`Mcp-Name: forecast://regions`입니다. 일반 ASCII로 전송할 수 없는 값에는
다음 `=?base64?...?=` 센티널을 사용하며, 게이트웨이는 비교하기 전에 이를 디코딩합니다.

게이트웨이는 검사를 정해진 순서대로 실행하며, 각 검사에서 실패하면
요청을 전달하기 전에 중단합니다:

1. 브라우저 요청 `Origin` (403), JSON이 아닌 본문 (415)또는 본문 크기가
   64KB를 초과하는 경우 거부합니다. (413).
2. 전달자 토큰을 인증합니다 (401).
3. JSON-RPC 요청 하나를 파싱합니다 (`-32700` 또는 `-32600`).
4. 라우팅 헤더의 중복, `MCP-Protocol-Version`
   (`-32020`)헤더의 누락, 게이트웨이가 지원하지 않는 버전을 거부합니다 (`-32022`).
5. 확인합니다 `Mcp-Method` 및 `Mcp-Name` 을 본문과 대조합니다 (`-32020`).
6. 게이트웨이 정책에서 도구 또는 메서드를 조회합니다. 목록에 없는 항목은 모두
   403 `access_denied`.
7. 각 `Mcp-Param-*` 헤더를 도구 인수와 대조합니다 (`-32020`).
8. 범위를 확인합니다 (403 `insufficient_scope`).
9. 게이트웨이 스팬을 기록하고 검증된 바이트를 전달합니다.

본문과 일치하지 않는 헤더가 있으면 HTTP 400과 JSON-RPC 오류를 반환합니다. 예를 들면 다음과 같습니다:
예를 들면 다음과 같습니다:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## 비밀이 아닌 인수를 다음을 사용해 복제하기 `Mcp-Param-Region`

서버는 클라이언트에 도구 인수를 `Mcp-Param-{Name}`
헤더에 복사하도록 요청할 수 있습니다. 예보 지역은 비밀이 아니므로 Python 서버는 이를 주석으로 표시합니다:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` 그런 다음 이 속성 스키마를 반환하고, 클라이언트는
`Mcp-Param-Region: north` 를 모든 호출과 함께 전송합니다:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

사양에 따르면 주석 값이 비어 있거나 RFC 9110 토큰이 아니거나, 대소문자를 구분하지 않을 때 다른 주석과 중복되면 주석은 유효하지 않습니다. 또한
사양에 따르면 주석 값이 비어 있거나 RFC 9110 토큰이 아니거나, 대소문자를 구분하지 않을 때 다른 주석과 중복되면 주석은 유효하지 않습니다. 또한
다음에도 유효하지 않습니다: `number`, `object`또는 `array` 매개변수, 또는 속성
을 통해 도달하는 `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
또는 `$ref`항목에 주석이 있는 경우입니다. 클라이언트는 유효하지 않은 주석이 있는 도구를 도구 목록에서 제외해야 합니다.
Python SDK는 더 나아가 해당 도구의 등록을 거부합니다.

> [!IMPORTANT]
> 프록시, 로드 밸런서, 로그에서 헤더 값을 볼 수 있습니다. 암호,
> API 키, 토큰 또는 개인 데이터를 주석으로 표시하지 마세요. 사양에서는 서버가
> **해서는 안 된다고** 명시합니다.

게이트웨이는 인식하지 못하는 `Mcp-Param-*` 헤더도 전달합니다. 이는
사양에서 요구하는 사항이지만, 해당 헤더는 정책 결정에 영향을 주지 않습니다.

## 인증한 다음 본문을 기준으로 인가하기

게이트웨이는 서로 분리된 두 가지 검사를 실행하며, 각 검사에서 발생하는 실패를 별도로
테스트합니다.

<strong>인증은</strong> "누가 호출하는가?"에 답합니다. 게이트웨이는 토큰의
서명, `iss`, `aud`및 `exp`를 확인합니다. 다른 발급자가 발급한 토큰은 모든 범위를 포함하더라도 실패하고,
다른 리소스용으로 발급된 토큰도 대상이 게이트웨이 URL이어야 하므로 실패합니다. 둘 다 오류 코드가 없는 401을 반환하고
대상이 게이트웨이 URL이어야 하므로 실패합니다. 둘 다 401을 반환합니다. `invalid_token`.
토큰이 없는 요청은 오류 코드 없이 401을 반환하며, 클라이언트가 어디서 시작해야 하는지 알 수 있도록 `scope` 및
`resource_metadata` 를 포함합니다:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

<strong>인가는</strong> "이 호출자가 본문에서 요청한 작업을 수행할 수 있는가?"에 답합니다. 게이트웨이는
본문에서 도구 이름을 읽고, (헤더가 그 이름과 일치하는지 확인한 다음) 및
필요한 범위를 조회합니다. `slots:admin` 는 `slots:book`를 의미합니다. 왜냐하면
서버는 범위 계층 구조를 고려해야 하기 때문입니다. 범위가 누락되면 작업에 필요한 모든 범위를 나열하는 단일 챌린지를 반환합니다:
서버는 범위 계층 구조를 고려해야 하기 때문입니다. 범위가 누락되면 작업에 필요한 모든 범위를 나열하는 단일 챌린지를 반환합니다:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

투영된 헤더는 절대 인가에 사용되지 않습니다. 헤더에는
`get_forecast` 가 지정되어 있지만 본문에서 `book_slot` 를 호출하는 요청은
범위 검사가 실행되기도 전에 헤더 검사에서 실패합니다. 호출자의 ID는 오직 토큰의 `sub`
클레임에서만 가져옵니다. 게이트웨이는 `clientInfo` 를 무시하고 허용 목록에 있는
헤더만 전달하므로 `X-User: admin` 같은 헤더는 서버에 도달하지 않습니다.

MCP 서버는 동일한 토큰을 다시 검증하고 범위를 다시 확인하므로, 게이트웨이를 우회한 요청도 토큰이 허용하는 범위를 넘는 작업을 수행할 수 없습니다. 서버가
게이트웨이를 우회한 요청도 토큰이 허용하는 범위를 넘는 작업을 수행할 수 없습니다. 서버가
제공자를 호출할 때는 사용자의 토큰이 아니라 자체 자격 증명을 사용합니다.

## 범위가 누락되면 권한을 한 단계 올리기

호스트가 `403 insufficient_scope`를 받으면 다음을 수행합니다:

1. 다음을 읽습니다: `scope` 챌린지에서 필요한 범위를 확인합니다.
2. 앞서 요청한 범위와 챌린지에 명시된 범위의 합집합을 요청합니다.
   Python에서는 `union_scopes()` 의 `mcp.client.auth.utils` 가 이 작업을 수행합니다.
3. 동의 절차를 실행합니다. 실습용 발급자는 테스트에서 동의 콜백을 설정하여
   승인, 거부 또는 일부 범위만 허용하도록 합니다.
4. 검증합니다 `iss` 인가 응답의 값을 기록된 발급자와 대조하여
   코드를 교환하기 전에 (RFC 9207).
5. 새 토큰과 새 요청 ID를 사용해 원래 요청을 한 번 재시도합니다.

클라이언트는 서버와 작업마다 권한 상향을 한 번만 허용합니다. 사용자가
거부하면 클라이언트는 `StepUpDeclined`을 발생시키고 기존 토큰을 유지하며
해당 작업에 대해 다시 묻지 않습니다. 기존 토큰으로 이미 허용된 호출은
계속 작동합니다. 발급자가 범위 중 일부만 허용하면 재시도도
다시 실패하고 클라이언트는 반복하지 않고 중단합니다.

> [!NOTE]
> 실습용 발급자에는 브라우저 리디렉션, PKCE, 검색 또는 클라이언트 등록 기능이 없습니다.
> 동의, 범위의 합집합, `iss`및 재시도 로직만 보여 줍니다. 전체 권한 부여 코드 흐름을 보려면
> 전체 흐름에는 [CIMD 권한 부여 샘플](../../02-Security/samples/cimd-dcr-auth/README.md)
> 이나 실제 ID 공급자를 사용하세요.

## MCP 홉을 가로질러 추적 정보 전달

호스트는 요청의 `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

각 홉은 동일한 추적 ID와 새로운 스팬 ID를 사용해 자식 스팬을 시작합니다.

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

게이트웨이와 서버 스팬은 형제 관계입니다. 게이트웨이가
본문을 변경하지 않고 전달하므로 `_meta.traceparent` 은 여전히 호스트 스팬을 가리킵니다. 게이트웨이를
서버의 부모 스팬으로 만들려면 게이트웨이는 방금
검증한 본문을 다시 작성해야 합니다.

공급자 홉에서 서버는 표준 HTTP 헤더에 추적 정보를 담아 보냅니다. 서버는
전달합니다 `tracestate` 파싱된 경우에만 `traceparent` 파싱하며, 허용 목록에 있는 baggage 키만 유지합니다.
서버는 세미콜론으로 구분된 멤버 속성을 제거합니다.
키 허용 목록이 해당 속성을 허용하지 않기 때문입니다. 이로써
`user.email` 별도의 멤버로 있는 경우와 의 속성으로 있는 경우 모두 제거됩니다 `tenant`이 잘못된 형식이어도
`traceparent` 호출은 실패하지 않습니다. 서버는 새 추적을 시작하고
`tracestate`을 삭제합니다. 이는 W3C Trace Context 요구 사항입니다.

## 응답이 유실되어도 부작용을 중복 발생시키지 않고 재시도

2026-07-28에 손상된 응답 스트림으로 인해 진행 중인 요청의 응답이 유실됩니다. 요청을
재생할 수 없으므로 `Last-Event-ID` 클라이언트는 새 요청
ID로 요청을 다시 보내야 하므로 애플리케이션에서 안전한 재시도를 보장해야 합니다.

테스트 게이트웨이는 `book_slot` 호출을 전달하고 예약을 완료한 뒤
빈 이벤트 스트림을 반환합니다. 클라이언트는 응답을 받지 못해
`ResponseLost`을 발생시킵니다. 그런 다음 동일한 인수를 포함한 동일한
`operation_key`으로 요청을 새 JSON-RPC ID와 함께 다시 보냅니다. 예약 저장소는 호출자
와 작업 키를 기준으로 저장하므로, 예약을 다시 하지 않고 첫 번째 예약을 `replayed: true`
반환합니다. 일치하는 테스트에서는 새 키를 사용하면 예약이
두 번 이루어짐을 보여 주며, 다른 테스트에서는 키를 재사용하되 인수를 바꾸면 실패함을 보여 줍니다.

> [!TIP]
> 각 사용자 의도에 대한 작업 키는 첫 시도 전에 한 번 생성하고,
> 해당 의도의 모든 재시도에서 재사용하세요.

## 규범적 요구 사항과 실습 방식

| 규칙 | 수준 | 출처 | 실습 증거 |
| --- | --- | --- | --- |
| 모든 요청에 `Mcp-Method` 을 보내고 `Mcp-Name` 에 `tools/call`, `resources/read`을 보내세요. `prompts/get` | 필수 | [표준 요청 헤더](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | 라우팅 테스트 |
| 라우팅 헤더가 없거나 일치하지 않으면 400과 함께 거부하고 `-32020` | 반드시 | [서버 검증](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | 라우팅 테스트 |
| 미러링된 헤더에 의존하는 중개자는 버전이 없거나 이전 버전이면 거부합니다 | 권장 | [서버 검증](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | 버전 테스트 |
| 서버는 매개변수에 주석을 달 수 있고, 클라이언트는 이를 미러링하며 유효하지 않은 주석이 있는 도구를 제외합니다 | 선택 사항 / 반드시 | [도구 매개변수의 사용자 지정 헤더](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` 테스트 |
| 민감한 매개변수에는 주석을 달지 마세요 | 권장하지 않음 | [도구: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` 만 주석이 달린 값입니다 |
| 헤더 값을 본문과 대조해 검증하고 인식되지 않는 `Mcp-Param-*` 헤더는 전달하세요 | 반드시 | [사용자 지정 헤더에 대한 서버 동작](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` 테스트 |
| 헤더를 검증하고 `Origin` 유효하지 않으면 403으로 거부하세요 | 반드시 | [보안 및 엔드포인트](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin 테스트 |
| 토큰 대상(audience)을 검증하고, 유효하지 않거나 만료된 토큰에는 401을 반환하세요 | 반드시 | [토큰 처리](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | 인증 테스트 |
| 클라이언트 토큰을 업스트림 API로 전달하지 마세요 | 해서는 안 됨 | [보안 고려 사항](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | 공급자 자격 증명 테스트 |
| 필요한 모든 범위를 하나의 챌린지에 나열하여 `insufficient_scope`, `scope`와 함께 `resource_metadata`403을 반환하세요 | 권장 | [런타임의 범위 부족 오류](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | 범위 테스트 |
| 범위 계층 구조를 고려하세요 | 반드시 | [권한 상향 흐름](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` 테스트 |
| 범위의 합집합을 요청하고, 재시도는 최대 몇 번으로 제한하며, 시도 횟수를 추적하세요 | 권장 | [권한 상향 흐름](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | 권한 상향 테스트 |
| 있는 경우 `iss` 코드를 교환하기 전에 검증하세요 | 반드시 | [인가 응답 검증](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 테스트 |
| 있는 경우 `traceparent`, `tracestate`을 사용하고 `baggage` W3C 형식을 따르세요 | 반드시 | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | 추적 테스트 |
| 손상된 스트림에서 새 요청 ID로 요청을 다시 발행하세요 | 반드시 | [변경 로그 항목 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | 응답 유실 테스트 |
| 알 수 없는 도구를 거부하고, 전달할 헤더를 허용 목록으로 제한하고, baggage를 필터링하며, 작업 키를 사용하세요 | 방식 | 이 실습 | 모든 테스트 그룹 |

## 검사를 Azure API Management에 매핑 (선택 사항)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) Azure API
Management 정책을 사용해 동일한 검사를 개략적으로 보여 주며, 다음을 따릅니다
[APIM 경계 구성](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
인증에는 `validate-jwt` 을 사용하고, 본문을 파싱할 때는
`preserveContent: true`을 비교하며 `Mcp-Method`, `Mcp-Name`을 본문과 대조하고, 검증된 토큰의 범위를 확인한 다음
`Mcp-Param-Region` 을 사용해 요청을
전달합니다. `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` 은 테스트되지 않은 선택 항목입니다. 배포하거나 실행하지 않았습니다.
> 이를 신뢰하기 전에 비프로덕션 API Management 인스턴스에서 테스트하세요. 기준 동작은
> Python 및 TypeScript 테스트입니다.

## 눈에 띄는 SDK 차이

- **유효하지 않은 주석:** Python은 `InvalidSignature` 도구를 등록할 때 예외를 발생시킵니다
  TypeScript 2.4.0은 경고를 기록하면서도 도구를 등록하므로,
  TypeScript 테스트는 게이트웨이 자체의 주석 스캐너를 확인합니다.
- **라우팅 검사:** Python의 `classify_inbound_request()` 은 검사를 수행합니다 `Mcp-Name`.
  TypeScript SDK는 헤더의 존재 여부와 이름을 확인하는 검사를 내부에 두므로,
  `src/gateway.ts` 이 검사를 직접 수행합니다.
- **토큰 누락 챌린지:** 두 실습 게이트웨이 모두 토큰이
  누락된 경우 오류 코드를 보내지 않습니다. 이는 RFC 6750 3.1절의 권고 사항입니다. TypeScript SDK 자체의
  오류 코드 `requireBearerAuth` 에는 `invalid_token`.
- **토폴로지:** Python에서는 게이트웨이, 서버, 공급자가 각각 별도의
  루프백 리스너에서 실행됩니다. TypeScript에서는 게이트웨이만 루프백에서 실행하고 서버와 공급자를
  프로세스 내에서 호출합니다.

## 동작 확인

Python에는 `test_gateway.py`에 44개 테스트가 있고, TypeScript에는
`test/gateway.test.ts`에 27개 테스트가 있습니다. 오프라인으로 실행되며 임시 루프백 포트를 사용합니다.

| 기준 | Python 테스트 | TypeScript 테스트 |
| --- | --- | --- |
| 유효한 요청에 `Mcp-Name` 이 없어도 통과합니다 | `test_tools_list_without_mcp_name_passes` | "Mcp-Name 없이도 tools/목록 요청이 통과함" |
| `Mcp-Name` 은 URI에 있습니다 `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | 포팅되지 않음 |
| 이 누락되거나 일치하지 않으면 `Mcp-Method` 400을 반환하고 `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "Mcp-Method 누락은 400 및 -32020으로 거부됨", "본문과 일치하지 않는 Mcp-Method는 거부됨" |
| 이 누락되거나 일치하지 않으면 `Mcp-Name` 거부되며 전달되지 않습니다 | `test_missing_mcp_name_on_tools_call_rejected` | "본문과 일치하지 않는 Mcp-Name은 거부되며 전달되지 않음", "Mcp-Name이 없는 tools/호출은 거부되며 전달되지 않음" |
| 프로토콜 버전을 확인합니다 | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "프로토콜 버전이 없으면 -32020, 이전 버전이면 -32022" |
| 중복 헤더, `Origin`및 GET 요청은 거부됩니다 | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "중복 라우팅 헤더가 거부됨" |
| 유효한 `Mcp-Param-Region` 주석은 미러링되고 검증됩니다 | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "나열된 스키마에 x-mcp-header가 포함되고 SDK 클라이언트가 이를 미러링함" |
| 유효하지 않은 주석은 거부됩니다 | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "유효한 x-mcp-header 주석과 유효하지 않은 x-mcp-header 주석" |
| 헤더와/본문이 일치하지 않거나 `Mcp-Param` 헤더가 누락되면 거부됩니다 | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "본문과 일치하지 않는 Region 헤더는 거부되며 전달되지 않음", "Region 헤더가 누락되면 거부됨" |
| 인식되지 않는 `Mcp-Param` 헤더는 전달되지만 어떤 권한도 부여하지 않습니다 | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | 포팅되지 않음 |
| 인증: 토큰, 발급자, 대상, 만료, 서명 누락 | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "토큰이 없으면 리소스 메타데이터와 함께 401이 반환되고 오류 코드는 없음", "필요한 모든 범위가 있더라도 잘못된 발급자의 토큰은 401을 반환함", "다른 리소스를 대상으로 하는 토큰은 401을 반환함", "만료된 토큰은 401을 반환함" |
| 인가: 발급자와 분리해 관리되는 범위 | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "범위가 누락되면 403이 반환됨 insufficient_scope 요청해야 할 범위와 함께" |
| 투영된 헤더와 `clientInfo` 은 권한을 부여하지 않습니다 | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "투영된 헤더는 권한을 부여하지 않음: 헤더는 허용된 도구를 지정하지만 본문은 다른 도구를 지정함", "신원은 clientInfo나 헤더가 아니라 토큰에서 가져옴" |
| 서버가 범위를 다시 확인합니다 | `test_server_rechecks_scope_when_gateway_bypassed` | "게이트웨이를 우회하면 서버가 범위를 다시 확인함" |
| 권한 상향: 챌린지, 동의, 합집합, 한 번의 재시도 | `test_step_up_challenge_consent_union_and_single_retry` | "챌린지, 동의, 범위의 합집합, 한 번의 재시도" |
| 권한 상향을 거부해도 기존 액세스 권한이 유지되고 반복되지 않습니다 | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "거부해도 기존 액세스 권한이 유지되고 반복되지 않음" |
| 권한 상향 재시도 횟수가 제한됩니다 | `test_step_up_bounded_when_issuer_grants_subset` | "발급자가 일부 범위만 허용해도 재시도 횟수가 제한됨" |
| RFC 9207의 `iss` 값은 코드 교환 전에 확인됩니다 | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: iss가 잘못되었거나 누락되면 토큰 교환 전에 중단됨" |
| 공급자까지 동일한 추적 ID와 올바른 부모 링크가 유지됩니다 | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "동일한 추적 ID, 새 스팬 ID, tracestate 유지, 민감한 baggage 삭제" |
| `tracestate` 을 유지하고 민감한 baggage를 삭제하며 사용자 토큰은 전달하지 않습니다 | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "동일한 추적 ID, 새 스팬 ID, tracestate 유지, 민감한 baggage 삭제" |
| 잘못된 형식의 `traceparent` 은 새 추적을 시작합니다 | `test_malformed_traceparent_starts_new_trace_not_rejected` | "잘못된 traceparent는 호출을 실패시키는 대신 새 추적을 시작함" |
| 응답 유실: 새 ID, 동일한 키, 단일 부작용, `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "새 요청 ID, 동일한 작업 키, 예약 1건" |
| 재시도 횟수가 남지 않은 상태에서 응답이 유실되면 오류가 발생합니다 `ResponseLost` | `test_fresh_key_retry_would_double_book` | "재시도를 모두 소진하면 응답 유실이 ResponseLost로 나타납니다" |
| 새 키를 사용하면 두 번 예약되고, 새 인수와 함께 재사용한 키는 실패합니다 | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | 이식되지 않음 |
| 문서화된 데모 출력과 일치함 | `test_documented_demo_output` | 해당 없음 |

## 이 실습에서 다루지 않는 내용

- 실제 ID 공급자, 브라우저 리디렉션, PKCE, 권한 부여 서버
  검색, 클라이언트 등록 및 새로 고침 토큰.
- OpenTelemetry SDK 및 내보내기 도구. 이 실습은 테스트에서 스팬을
  검증할 수 있도록 메모리에 기록합니다.
- 게이트웨이에서의 응답 캐싱. 공유 중개자가 캐시하기 전에 각 결과의 `cacheScope` 를 확인하세요.
  공유 중개자가 이를 캐시하기 전에.
- Tasks 확장, 속도 제한 및 프로덕션 키 관리.

## 출처 정보

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, 그리고
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (유효하지 않은 `x-mcp-header` 등록 시) 그리고
  `src/mcp/client/auth/utils.py` (`union_scopes` 그리고
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) 그리고
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- 이 실습의 패턴은 `02-Security/samples/cimd-dcr-auth` 이
  저장소를 변경하지 않고 따릅니다.
- [Streamable HTTP 전송](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [권한 부여](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  그리고 [2026-07-28 변경 로그](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), 그리고
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

다음으로 돌아가기: [고급 주제 강의](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->