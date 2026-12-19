# 게이트웨이 정책: 게이트웨이가 실제로 전달하는 요청을 인가하기

> 이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

많은 MCP 배포 환경은 서버 앞에 게이트웨이를 둡니다. 게이트웨이는 트래픽을 라우팅하고,
속도를 제한하며, 인가합니다. 이때 JSON을 파싱하지 않는 경우가 많습니다. 2026-07-28부터
HTTP 클라이언트는 JSON-RPC 메서드, 도구 또는 리소스 이름,
그리고 선택한 도구 인수를 HTTP 헤더에 복사하여 게이트웨이가 이를
적은 비용으로 처리할 수 있게 합니다. 이 헤더는 클라이언트가 주장하는 내용이지 사실이 아닙니다. 이 실습에서는
헤더와 본문이 일치함을 증명하고, 토큰을 인증한 다음, 토큰과 전달하는 본문을 바탕으로 인가하는
게이트웨이를 만듭니다. 헤더만을 근거로 인가하는 일은 절대 없습니다.
헤더만을 근거로 인가하지 않습니다.

사무실 건물의 안내 데스크를 떠올려 보세요. 방문자 스티커에는 "3층, Sam과
회의"라고 적혀 있습니다. 경비원은 스티커 내용이 방문자 기록의 예약 정보와 일치하는지 확인하고,
신분증을 확인한 뒤 예약 정보와 신분증을 바탕으로 판단합니다.
스티커 내용이 예약 정보와 다르면 안내 데스크로 돌아가야 하며,
스티커만으로는 문을 열 수 없습니다.

## 학습 목표

- 본문의 `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`와 `Mcp-Param-*`
  값을 JSON-RPC 본문과 대조하고, 일치하지 않으면 HTTP 400으로 거부하기 `-32020`.
- 비밀이 아닌 도구 인수에 `x-mcp-header`를 주석으로 달고, 사양에서 금지하는
  주석을 알아보기
- 인증은 (서명, 발급자, 대상, 만료) 와
  인가를 (범위와)분리하고, 투영된 헤더가 절대로 접근 권한을 부여하지 않음을 증명하기
- 하나의 `403 insufficient_scope` 챌린지를 반환한 다음, 필요한 범위의 합집합을 요청하고
  사용자가 거부하는 경우를 처리하는 제한된 단계 상향을 실행하기
- W3C `traceparent`, `tracestate`와 `baggage` 를 MCP 홉을 거쳐
  다운스트림 공급자까지 전달하고, 민감한 불필요 데이터는 전달 과정에서 제거하기
- 응답을 받지 못한 쓰기를 새 요청 ID와 동일한 작업 키로 재시도하여
  쓰기가 한 번만 발생하게 하기

## 사전 요구 사항

다음 항목을 완료하세요: [OAuth로 보호되는 MCP 인사말](../mcp-oauth2-demo/README.md),
[MCP 도구 요청 라우팅](../mcp-routing/README.md)및
[상태 비저장 요청과 명시적 핸들](../../03-GettingStarted/17-stateless-core/README.md).
의 [CIMD 인가 샘플](../../02-Security/samples/cimd-dcr-auth/README.md)
에서는 이 실습의 기반이 되는 헤더 및 RFC 9207 검사를 소개합니다.

| 언어 | 런타임 | 고정된 SDK | 안내 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 솔루션](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` 및 `@modelcontextprotocol/client` 2.4.0 | [TypeScript 솔루션](solution/typescript/README.md) |

클라우드 구독, 실제 ID 공급자 또는 프로덕션 자격 증명은
필요하지 않습니다. 모든 항목은 다음 환경에서 실행됩니다: `127.0.0.1` 공개 키를 의도적으로 사용하는 로컬 발급자. 따라서 절대 재사용하지 마세요. 이 강의 마지막의 Azure API Management 정책은
선택 사항이며 테스트되지 않은 선택 과제입니다.
선택 사항이며 테스트되지 않은 선택 과제입니다.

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

각 솔루션은 다음 네 부분으로 구성됩니다:

| 부분 | Python | TypeScript | 기능 |
| --- | --- | --- | --- |
| 게이트웨이 | `gateway.py` | `src/gateway.ts` | 검증, 인증, 인가를 수행하고, 스팬을 기록한 다음 검사한 정확한 바이트를 전달합니다. |
| MCP 서버 | `server.py` | `src/server.ts` | 다음을 제공합니다: `get_forecast(region)` 및 `book_slot(operation_key, region, slot)`범위를 다시 확인하고 공급자를 호출합니다. |
| 호스트 클라이언트 | `client.py` | `src/client.ts` | 헤더를 복제하고, 범위를 단계 상향하며, 트레이스 컨텍스트를 전파하고, 응답을 받지 못한 경우 안전하게 재시도합니다. |
| 실습용 발급자 | `tokens.py` | `src/tokens.ts` | HS256 토큰을 발급하고 검증하며, 가짜 동의 및 코드 교환을 실행합니다. |

## 실습 실행하기

다음 위치에서 [`solution/python`](solution/python/README.md)고정된 SDK를 설치하고
호스트 클라이언트를 실행합니다. 공급자, MCP 서버, 게이트웨이가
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

| 출력 | 출력 내용 |
| --- | --- |
| `tools/list` | 두 도구 모두 제외되지 않으므로 두 도구의 `x-mcp-header` 주석은 유효합니다. |
| `same_trace` | 서버의 스팬은 호스트의 트레이스 ID를 공유합니다. |
| `provider hop` | 호스트가 전송한 값은 `tenant=contoso,user.email=alice@example.com`입니다. 허용 목록에 있는 `tenant` 멤버만 공급자에 도달했습니다. |
| `step-up consent` | 토큰에는 `forecast:read`이 있었습니다. 챌린지는 `book_slot` 를 요청했고, 클라이언트는 두 범위의 합집합을 요청했습니다. `slots:book`를 요청했습니다. |
| `book_slot` | 예약이 확정된 후 게이트웨이가 첫 번째 응답을 버렸습니다. 재시도는 새 요청 ID와 동일한 작업 키를 사용했으므로 저장소는 예약을 두 번째로 생성하는 대신 기존 예약을 재생했습니다. |

TypeScript 솔루션에는 테스트만 있습니다. 다음 위치에서
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## 라우팅 헤더와 본문 대조하기

Streamable HTTP 클라이언트는 모든 POST 요청에 다음 헤더를 전송합니다. 게이트웨이는
JSON을 파싱하지 않고도 이를 읽을 수 있지만, 먼저 이 값들이 사실인지 확인해야 합니다.

| 헤더 | 본문에서 가져오는 값 | 필수 여부 |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | 모든 요청 |
| `Mcp-Method` | `method` | 모든 요청 |
| `Mcp-Name` | `params.name` | `tools/call` 및 `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

아무것도 지정하지 않는 메서드(예: `tools/list` 또는 `server/discover`)에는
`Mcp-Name`가 없으며, 게이트웨이는 이를 허용합니다:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

유효한 요청을 바탕으로 한 가지를 변경하면 게이트웨이는 아무것도 전달하기 전에
요청을 거부합니다. 다음은
[2.x 보안 샘플](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
이 서버에 보내는 것과 동일한 부정 테스트 사례입니다:

| 유효한 요청에서 변경한 내용 | 결과 | Python 테스트 |
| --- | --- | --- |
| 제거 `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| 전송 `Mcp-Method: tools/list` 를 포함하는 `tools/call` 본문 | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| 전송 `tools/call` 없이 `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| 전송 `resources/read` 포함하여 `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| 제거 `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| 전송 `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` 포함하여 `data.supported` | `test_older_protocol_version_rejected_400_32022` |

위의 유효한 `tools/list` 요청에는 `Mcp-Name`가 없으며,
`test_tools_list_without_mcp_name_passes`.

의 경우 `resources/read`, `Mcp-Name` 에는 URI가 포함됩니다. 예를 들어
`Mcp-Name: forecast://regions`와 같습니다. 일반 ASCII로 전송할 수 없는 값에는
를 사용합니다. `=?base64?...?=` 센티널을 사용하며, 게이트웨이는 비교하기 전에 이를 디코딩합니다.

게이트웨이는 고정된 순서로 검사를 실행하며, 각 검사에서 실패하면 요청을
전달하기 전에 중단합니다:

1. 브라우저 `Origin` (403)(403), JSON이 아닌 본문 (415)(415) 또는 본문 크기 초과를 거부합니다:
   64KB (413).
2. 베어러 토큰을 인증합니다 (401).
3. JSON-RPC 요청 하나를 파싱합니다 (`-32700` 또는 `-32600`).
4. 중복 라우팅 헤더, 누락된 `MCP-Protocol-Version`
   (`-32020`)또는 게이트웨이가 지원하지 않는 버전을 거부합니다 (`-32022`).
5. 본문의 `Mcp-Method` 및 `Mcp-Name` 값을 대조합니다 (`-32020`).
6. 게이트웨이 정책에서 도구 또는 메서드를 조회합니다. 목록에 없는 항목은 모두
   403 `access_denied`.
7. 각 `Mcp-Param-*` 헤더를 도구 인수와 대조합니다 (`-32020`).
8. 범위를 확인합니다 (403 `insufficient_scope`).
9. 게이트웨이 스팬을 기록하고 검증된 바이트를 전달합니다.

본문과 일치하지 않는 헤더가 있으면 HTTP 400과 JSON-RPC 오류를 반환합니다.
예를 들면 다음과 같습니다:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## 비밀이 아닌 인수를 `Mcp-Param-Region`

서버는 클라이언트에 도구 인수를 `Mcp-Param-{Name}`
헤더에 복사하도록 요청할 수 있습니다. 예보 지역은 비밀이 아니므로 Python 서버는 여기에 주석을 답니다:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` 그런 다음 다음 속성 스키마를 반환하며, 클라이언트는
`Mcp-Param-Region: north` 호출할 때마다 함께 전송합니다:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

사양에 따르면 주석 값이 비어 있거나 RFC 9110 토큰이 아니거나
대소문자를 구분하지 않았을 때 다른 주석과 중복되면 주석이 유효하지 않습니다. 주석은
다음에도 사용할 수 없습니다: `number`, `object`또는 `array` 매개변수, 또는 다음 속성에
도달하는 경우: `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
또는 `$ref`. 클라이언트는 유효하지 않은 주석이 있는 도구를 도구 목록에서 제외해야 합니다.
Python SDK는 더 나아가 해당 도구의 등록을 거부합니다.

> [!IMPORTANT]
> 프록시, 로드 밸런서, 로그에서는 헤더 값을 볼 수 있습니다. 비밀번호,
> API 키, 토큰 또는 개인 정보를 주석으로 달지 마세요. 사양은 서버가
> **하지 말아야 한다고** 명시합니다.

게이트웨이는 인식하지 못하는 `Mcp-Param-*` 헤더도 전달합니다. 이는
사양에서 요구하는 동작이지만, 해당 헤더는 정책 결정에 영향을 주지 않습니다.

## 인증한 다음 본문을 바탕으로 인가하기

게이트웨이는 두 가지 검사를 별도로 실행하며, 테스트는 각각의 실패 사례를
따로 다룹니다.

<strong>인증</strong> 은 "누가 호출하고 있는가?"에 답합니다. 게이트웨이는
서명, `iss`, `aud`및 `exp`를 검증합니다. 다른 발급자의 토큰은 모든 범위를 포함하더라도
실패하며, 다른 리소스용으로 발급된 토큰도 대상이 이 게이트웨이의 URL이어야 하므로 실패합니다.
두 경우 모두 오류 코드 없이 401을 반환하며, `invalid_token`.
토큰이 없는 요청은 오류 코드 없이 401을 반환하고, `scope` 및
`resource_metadata` 도 함께 반환하므로 클라이언트는 어디서 시작해야 할지 알 수 있습니다:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

<strong>인가</strong> 는 "이 호출자가 본문에서 요청한 작업을 수행해도 되는가?"에 답합니다. 게이트웨이는
본문에서 도구 이름을 읽고, (헤더와 도구 이름이 일치하는지 확인한 다음) 필요한
범위를 조회합니다. `slots:admin` 는 `slots:book`를 의미합니다. 이는
서버가 범위 계층 구조를 고려해야 하기 때문입니다. 필요한 범위가 없으면 필요한 모든
범위를 나열하는 단일 챌린지를 반환합니다:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

투영된 헤더는 인가에 사용되지 않습니다. 헤더에는
`get_forecast` 가 표시되어 있지만 본문에서는 `book_slot` 를 호출하는 요청은 범위
검사를 실행하기 전에 헤더 검사에서 실패합니다. 호출자의 신원은 토큰의 `sub`
클레임에서만 가져옵니다. 게이트웨이는 `clientInfo` 를 무시하고 허용 목록에 있는
헤더만 전달하므로 `X-User: admin` 같은 헤더는 서버에 도달하지 않습니다.

MCP 서버는 동일한 토큰을 다시 검증하고 범위를 재확인하므로, 게이트웨이를 우회한 요청도
토큰이 허용하는 것보다 더 많은 작업을 수행할 수 없습니다. 서버가
공급자를 호출할 때는 사용자의 토큰이 아닌 서버 자체 자격 증명을 사용합니다.

## 범위가 없을 때 단계 상향하기

호스트가 `403 insufficient_scope`를 받으면 다음을 수행합니다:

1. 챌린지의 `scope` 를 읽습니다.
2. 이전에 요청한 범위와 챌린지에 포함된 범위의 합집합을 요청합니다.
   Python에서는 `union_scopes()` 의 `mcp.client.auth.utils` 가 이를 수행합니다.
3. 동의를 처리합니다. 실습용 발급자는 테스트에서 승인, 거부 또는 일부 범위만 허용하도록 설정할 수 있는 동의 콜백을 호출합니다.
   동의를 처리합니다. 실습용 발급자는 테스트에서 승인, 거부 또는 일부 범위만 허용하도록 설정할 수 있는 동의 콜백을 호출합니다.
4. 검증합니다 `iss` 기록된 발급자와 대조하여 권한 부여 응답의
   코드를 교환하기 전에 (RFC 9207).
5. 새 토큰과 새 요청 ID를 사용해 원래 요청을 한 번 재시도합니다.

클라이언트는 서버 및 작업마다 한 번만 추가 인증을 허용합니다. 사용자가
거부하면 클라이언트는 `StepUpDeclined`를 발생시키고 기존 토큰을 유지하며
해당 작업에 대해 다시는 인증을 요청하지 않습니다. 이전 토큰이 이미 허용한 호출은
계속 작동합니다. 발급자가 일부 범위만 부여하면 재시도도
다시 실패하며 클라이언트는 반복하지 않고 중단합니다.

> [!NOTE]
> 실습용 발급자는 브라우저 리디렉션, PKCE, 검색 또는 클라이언트
> 등록 기능이 없습니다. 동의, 범위의 합집합, `iss`및 재시도 로직만 보여 줍니다. 전체 권한 부여 코드 흐름은
> 전체 [CIMD 권한 부여 샘플](../../02-Security/samples/cimd-dcr-auth/README.md)
> 또는 실제 ID 공급자를 사용하세요.

## MCP 홉을 가로질러 트레이스 전달하기

호스트는 요청의 `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

에 W3C 트레이스 컨텍스트를 넣습니다. 각 홉은 동일한 트레이스 ID와 새 스팬 ID를 사용해 하위 스팬을 시작합니다.

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

게이트웨이와 서버 스팬은 형제 관계입니다. 게이트웨이가
본문을 변경하지 않고 전달하므로 `_meta.traceparent` 는 여전히 호스트 스팬을 가리킵니다. 게이트웨이를 서버의 부모로 만들려면
방금 검증한 본문을 다시 작성해야 합니다.
합니다.

공급자 홉에서는 서버가 표준 HTTP 헤더에 트레이스를 담아 보냅니다. 서버는
다음을 전달합니다. `tracestate` 파싱된 경우에만 `traceparent` 허용 목록에 있는 바게이지 키만 유지합니다.
키 허용 목록에서 해당 속성을 허용하지 않으므로 세미콜론으로 구분된 멤버 속성을 제거합니다. 따라서
를 별도의 멤버로 포함한 경우와
`user.email` 의 속성으로 포함한 경우 모두 삭제됩니다. 잘못된 `tenant`는 호출 실패를 일으키지 않습니다. 서버는 새 트레이스를 시작하고
`traceparent` 를 삭제합니다. 이는 W3C 트레이스 컨텍스트에서 요구하는 동작입니다.
`tracestate`합니다.

## 응답이 유실되어도 부작용을 중복 발생시키지 않고 재시도하기

2026-07-28에 잘못된 응답 스트림으로 인해 진행 중인 요청이 유실됩니다. 여기에는
재생 기능이 없습니다. `Last-Event-ID` 따라서 클라이언트는 새 요청 ID로 요청을 다시 보내야 하며, 애플리케이션은 재시도를 안전하게 처리해야 합니다.
합니다.

테스트 게이트웨이는 `book_slot` 호출을 전달하고 예약을 확정한 다음
빈 이벤트 스트림을 반환합니다. 클라이언트는 응답을 받지 못하고
`ResponseLost`를 발생시킵니다. 그런 다음 동일한 인수를 사용해 같은
`operation_key`를 포함한 요청을 새 JSON-RPC ID로 전송합니다. 예약 저장소는 호출자와 작업 키를 기준으로 조회하므로
첫 번째 예약을 반환하고 다시 예약하지 않습니다. 일치하는 테스트에서는 새 키를 사용하면 예약이 `replayed: true`
두 번 발생함을 보여 주며, 다른 테스트에서는 인수가 다른데 키를 재사용하면 실패함을 보여 줍니다.
합니다.

> [!TIP]
> 각 사용자 의도에 대해 첫 번째 시도 전에 작업 키를 한 번 생성하고
> 그 의도의 모든 재시도에 동일한 키를 사용하세요.

## 규범적 요구 사항 및 실습

| 규칙 | 수준 | 출처 | 실습 증거 |
| --- | --- | --- | --- |
| 모든 요청에 `Mcp-Method` 를 보내고 `Mcp-Name` 에는 `tools/call`, `resources/read`를 보내세요. 또한 `prompts/get` | 필수 | [표준 요청 헤더](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | 라우팅 테스트 |
| 라우팅 헤더가 없거나 일치하지 않으면 400으로 거부하고 `-32020` | 반드시 해야 함 | [서버 검증](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | 라우팅 테스트 |
| 미러링된 헤더에 의존하는 중개자는 버전이 없거나 이전 버전이면 거부합니다 | 권장 | [서버 검증](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | 버전 테스트 |
| 서버는 매개변수에 주석을 달 수 있으며, 클라이언트는 이를 미러링하고 주석이 유효하지 않은 도구를 제외합니다 | 가능 / 반드시 해야 함 | [도구 매개변수의 사용자 지정 헤더](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` 테스트 |
| 민감한 매개변수에는 주석을 달지 마세요 | 권장하지 않음 | [도구: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` 가 주석이 달린 유일한 값입니다 |
| 헤더 값을 본문과 대조해 검증하고 인식할 수 없는 `Mcp-Param-*` 헤더는 전달하세요 | 반드시 해야 함 | [사용자 지정 헤더에 대한 서버 동작](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` 테스트 |
| 헤더를 검증하고 유효하지 않으면 403으로 거부하세요 `Origin` 합니다 | 반드시 해야 함 | [보안 및 엔드포인트](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin 테스트 |
| 토큰 대상(audience)을 검증하고 유효하지 않거나 만료된 토큰에는 401을 반환하세요 | 반드시 해야 함 | [토큰 처리](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | 인증 테스트 |
| 클라이언트의 토큰을 업스트림 API에 전달하지 마세요 | 해서는 안 됨 | [보안 고려 사항](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | 공급자 자격 증명 테스트 |
| 403과 함께 `insufficient_scope`, `scope`및 `resource_metadata`를 반환하고, 필요한 모든 범위를 하나의 챌린지에 나열하세요 | 권장 | [런타임의 범위 부족 오류](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | 범위 테스트 |
| 범위 계층 구조를 고려하세요 | 반드시 해야 함 | [추가 인증 흐름](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` 테스트 |
| 범위의 합집합을 요청하고, 재시도 횟수를 적게 제한하며, 시도 횟수를 추적하세요 | 권장 | [추가 인증 흐름](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | 추가 인증 테스트 |
| 있는 경우 `iss` 를 코드 교환 전에 검증하세요 | 반드시 해야 함 | [권한 부여 응답 검증](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 테스트 |
| 있는 경우, `traceparent`, `tracestate`를 포함하고 `baggage` W3C 형식을 따르세요 | 반드시 해야 함 | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | 트레이스 테스트 |
| 중단된 스트림의 요청을 새 요청 ID로 다시 발행하세요 | 반드시 해야 함 | [변경 로그 항목 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | 응답 유실 테스트 |
| 알 수 없는 도구를 거부하고, 전달할 헤더를 허용 목록으로 제한하며, 바게이지를 필터링하고, 작업 키를 사용하세요 | 실습 | 이 실습 | 모든 테스트 그룹 |

## 검사를 Azure API Management에 매핑하기 (선택 사항)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) 에서는 동일한 검사를 Azure API
Management 정책으로 구현하는 예를 보여 줍니다. 다음을 따릅니다.
[APIM 경계 구성](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
인증에는 `validate-jwt` 를 사용하고, 본문을
`preserveContent: true`로 파싱하고, `Mcp-Method`, `Mcp-Name`를 대조하며
`Mcp-Param-Region` 를 본문과 비교합니다. 검증된 토큰의 범위를 확인하고
를 사용해 요청을 전달합니다. `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` 는 테스트되지 않은 선택 사항입니다. 배포하거나 실행하지 않았습니다. 사용하기 전에
> 비프로덕션 API Management 인스턴스에서 테스트하세요. 기준 동작은
> Python 및 TypeScript 테스트입니다.

## 눈에 띄는 SDK 차이점

- **유효하지 않은 주석:** Python은 등록 시 `InvalidSignature` 를 발생시킵니다.
  도구를
  등록할 때 TypeScript 2.4.0은 경고를 기록하고 그래도 등록하므로 TypeScript 테스트는 게이트웨이 자체의 주석 스캐너를 확인합니다.
- **라우팅 검사:** Python의 `classify_inbound_request()` 는 `Mcp-Name`.
  를 확인합니다. TypeScript SDK는 존재 여부와 이름 확인을 내부적으로 처리하므로
  `src/gateway.ts` 가 이를 직접 수행합니다.
- **토큰 누락 챌린지:** 두 실습 게이트웨이 모두 RFC 6750 섹션 3.1의 권고에 따라
  토큰이 누락된 경우 오류 코드를 보내지 않습니다. TypeScript SDK 자체의
  구현은 `requireBearerAuth` 를 추가합니다. `invalid_token`.
- **토폴로지:** Python은 게이트웨이, 서버, 공급자를 세 개의
  루프백 리스너로 실행합니다. TypeScript는 루프백에서 게이트웨이만 실행하고
  서버와 공급자를 프로세스 내에서 호출합니다.

## 동작 검증하기

Python에는 `test_gateway.py`에 44개 테스트가 있고, TypeScript에는
`test/gateway.test.ts`에 27개 테스트가 있습니다. 이 테스트는 오프라인으로 실행되며 임시 루프백 포트를 사용합니다.

| 기준 | Python 테스트 | TypeScript 테스트 |
| --- | --- | --- |
| 가 없는 유효한 요청은 `Mcp-Name` 통과합니다 | `test_tools_list_without_mcp_name_passes` | "tools/목록은 Mcp-Name 없이 통과합니다" |
| `Mcp-Name` 는 `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | 포팅되지 않음 |
| 누락되었거나 일치하지 않는 `Mcp-Method` 는 400을 반환하고 `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "Mcp-Method가 없으면 400 및 -32020으로 거부", "본문과 일치하지 않는 Mcp-Method는 거부" |
| 누락되었거나 일치하지 않는 `Mcp-Name` 는 거부되며 전달되지 않습니다 | `test_missing_mcp_name_on_tools_call_rejected` | "본문과 일치하지 않는 Mcp-Name은 거부되고 전달되지 않음", "Mcp-Name이 없는 tools/호출은 거부되고 전달되지 않음" |
| 프로토콜 버전을 확인합니다 | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "프로토콜 버전이 없으면 -32020, 이전 버전이면 -32022" |
| 중복 헤더, `Origin`및 GET은 거부됩니다 | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "라우팅 헤더가 중복되면 거부" |
| 유효한 `Mcp-Param-Region` 주석은 미러링되고 검증됩니다 | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "나열된 스키마에 x-mcp-header가 포함되고 SDK 클라이언트가 이를 미러링" |
| 유효하지 않은 주석은 거부됩니다 | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "유효한 x-mcp-header 주석과 유효하지 않은 x-mcp-header 주석" |
| 헤더와/본문이 일치하지 않거나 `Mcp-Param` 헤더가 누락되면 거부됩니다 | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "본문과 일치하지 않는 Region 헤더는 거부되고 전달되지 않음", "Region 헤더가 없으면 거부" |
| 인식할 수 없는 `Mcp-Param` 헤더는 전달되지만 권한을 부여하지 않습니다 | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | 포팅되지 않음 |
| 인증: 토큰 누락, 발급자, 대상, 만료, 서명 | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "토큰이 없으면 리소스 메타데이터와 함께 401이 반환되고 오류 코드는 없음", "모든 범위가 있어도 잘못된 발급자의 토큰이면 401", "다른 리소스용 토큰이면 401", "만료된 토큰이면 401" |
| 권한 부여: 발급자와 분리해 처리하는 범위 | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "범위가 누락되면 403 반환 insufficient_scope 요청할 범위 포함" |
| 투영된 헤더와 `clientInfo` 는 권한을 부여하지 않습니다 | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "투영된 헤더는 권한을 부여하지 않음: 헤더에는 허용된 도구가, 본문에는 다른 도구가 지정됨", "ID는 clientInfo나 헤더가 아니라 토큰에서 가져옴" |
| 서버가 범위를 다시 확인합니다 | `test_server_rechecks_scope_when_gateway_bypassed` | "게이트웨이를 우회하면 서버가 범위를 다시 확인" |
| 추가 인증: 챌린지, 동의, 범위의 합집합, 한 번의 재시도 | `test_step_up_challenge_consent_union_and_single_retry` | "챌린지, 동의, 범위의 합집합 및 한 번의 재시도" |
| 추가 인증을 거부해도 기존 액세스를 유지하며 반복하지 않습니다 | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "거부해도 기존 액세스를 유지하며 반복하지 않음" |
| 추가 인증 재시도 횟수는 제한됩니다 | `test_step_up_bounded_when_issuer_grants_subset` | "발급자가 일부 범위만 부여할 때 재시도 횟수 제한" |
| RFC 9207 `iss` 은 코드 교환 전에 확인됩니다 | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: iss가 잘못되었거나 누락되면 토큰 교환 전에 중단" |
| 공급자까지 동일한 트레이스 ID와 올바른 부모 링크를 유지합니다 | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "동일한 트레이스 ID, 새 스팬 ID, 유지되는 tracestate, 제거되는 민감한 바게이지" |
| `tracestate` 는 유지되고, 민감한 바게이지는 제거되며, 사용자 토큰은 전달되지 않습니다 | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "동일한 트레이스 ID, 새 스팬 ID, 유지되는 tracestate, 제거되는 민감한 바게이지" |
| 잘못된 `traceparent` 는 새 트레이스를 시작합니다 | `test_malformed_traceparent_starts_new_trace_not_rejected` | "잘못된 traceparent는 호출 실패 대신 새 트레이스를 시작" |
| 응답 유실: 새 ID, 동일한 키, 단일 부작용, `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "새 요청 ID, 동일한 작업 키, 예약 한 건" |
| 재시도가 남아 있지 않은 상태에서 응답이 유실되면 다음 오류가 발생합니다 `ResponseLost` | `test_fresh_key_retry_would_double_book` | 재시도가 소진되면 응답 유실이 ResponseLost로 나타남 |
| 새 키를 사용하면 두 번 예약되고, 새 인수와 함께 재사용한 키는 실패합니다 | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | 이식되지 않음 |
| 문서에 나온 데모 출력과 일치함 | `test_documented_demo_output` | 해당 없음 |

## 이 실습에서 다루지 않는 내용

- 실제 ID 공급자, 브라우저 리디렉션, PKCE, 권한 부여 서버
  검색, 클라이언트 등록 및 새로 고침 토큰.
- OpenTelemetry SDK와 내보내기 도구. 이 실습은 스팬을 메모리에 기록하므로 테스트에서
  이를 검증할 수 있습니다.
- 게이트웨이에서의 응답 캐싱. 각 결과의 `cacheScope` 전에
  공유 중개자가 이를 캐시합니다.
- Tasks 확장, 속도 제한 및 프로덕션 키 관리.

## 출처 및 근거

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`및
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (잘못된 `x-mcp-header` 을 등록 시 거부하며) 그리고
  `src/mcp/client/auth/utils.py` (`union_scopes` 및
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) 그리고
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- 이 실습의 패턴은 다음을 따릅니다 `02-Security/samples/cimd-dcr-auth` 이
  저장소에서, 변경 없이 따릅니다.
- [스트리밍 가능한 HTTP 전송](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [권한 부여](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  및 [2026-07-28 변경 로그](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/)및
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

돌아가기: [고급 주제 강의](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->