# 이 토큰은 누가 발급했고, 누구를 위한 것인가요?

> 이 실습은 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

모든 액세스 토큰은 두 가지 질문에 답합니다. 누가 발급했으며, 누구를 위한 것인가요?
이 실습에서는 MCP 서버용 토큰을 얻는 세 가지 방법을 나란히 실행합니다.
로컬 픽스처를 대상으로 합니다. 그런 다음 각 토큰의 발급자 (`iss`), 주체
(`sub`), 대상 (`aud`)을 확인하고, 서버가 둘 중 하나라도 잘못 답하는 토큰을 거부하는 것을 살펴봅니다.
합니다.

사무실 건물을 떠올려 보세요. **방문자 배지** 는 사용자 위임 방식입니다. 안내 데스크에서
방문자가 로그인한 후 한 명의 방문객에게 한 층만 허용하는 배지를 발급합니다. **배달
차량 출입증** 은 클라이언트 자격 증명 방식입니다. 차량은 들어올 수 있지만 뒤에 사람이 없으므로
누구의 사무실도 열 수 없습니다. **직원 배지** 는 본사에서
발급하는 Enterprise-Managed Authorization (EMA)입니다. 본사가
직원을 보증하고, 현지 안내 데스크는 그 서신을 층 출입증으로 바꿉니다. 누구도
본사의 서신으로 직접 문을 열지는 않습니다.

이 실습에서는 두 가지 Stable 권한 부여 확장, 클라이언트의
메타데이터 검색 방식 변경 한 가지, 그리고 토큰 오용을 막는 검사를 다룹니다.

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Stable)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Stable)
- [권한 부여 서버 검색](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  경로가 포함된 발급자용 (SEP-2351)
- [새로 고침 토큰](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  권한 부여 서버가 발급을 거부할 수도 있는 (SEP-2207)
- 권한 부여 응답 발급자 검사
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), 그리고 클라이언트
  자격 증명을 발급자별로 보관

> [!IMPORTANT]
> 여기에 있는 모든 것은 교육용 픽스처입니다. ID 공급자, 권한 부여
> 서버, MCP 서버는 임시 ES256 키와 고정 시각을 사용해 토큰에 서명하는 Python 객체입니다.
> 요청은 프로세스 밖으로 나가지 않습니다. 이 픽스처를 프로덕션에 복사하지 마세요.
> 대신 ID 공급자와 MCP SDK를 사용하세요.

## 학습 목표

- 세 가지 흐름을 그려 봅니다. 권한 부여 코드와 PKCE를 사용하는 사용자 위임,
  머신 간 (M2M) 클라이언트 자격 증명 확장을 사용하는 흐름, 그리고 EMA
  ID 어설션을 액세스 토큰으로 교환하는 흐름입니다.
- 각 흐름에서 모든 토큰의 발급자, 주체, 대상을 말하고,
  ID 토큰, ID-JAG, 액세스 토큰의 대상이 서로 다른 이유를
  설명합니다.
- 서비스 ID와 기업
  ID 공급자 (IdP).
- 를 통해 위임된 사용자를 비교하고, 권한 부여 서버가 확장을 알리지 않을 때를
  감지해 핵심 흐름으로 대체하거나 깔끔하게 실패합니다.
- MCP가 요구하는 순서에 따라 경로가 포함된 발급자의 메타데이터 URL을 구성합니다.
- 권한 부여 서버가 새로 고침 토큰 발급을 거부할 때
  더 많은 액세스를 요청하지 않고 처리합니다.
- 세 가지 발급자 검사를 구분합니다. 메타데이터 발급자, 권한 부여 응답
  발급자, 액세스 토큰 발급자입니다.
- 클라이언트 자격 증명을 권한 부여 서버 발급자별로 관리하고, 권장 순서대로
  등록합니다.

## 사전 요구 사항

OAuth 섹션을 읽으세요: [MCP 보안](../../02-Security/README.md).
[Entra ID 강의](../mcp-security-entra/README.md) 와
[OAuth 2.0 데모](../mcp-oauth2-demo/README.md) 에서는 실제 테넌트와 Spring
권한 부여 서버를 보여 줍니다. 이 실습에는 둘 다 필요하지 않습니다.

| 언어 | 런타임 | 고정 버전 SDK | 안내 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 솔루션](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | 없음. TypeScript `6.0.3` 빌드용 | [TypeScript 솔루션](solution/typescript/README.md) |
| HTTP | 아무 Markdown 뷰어 | 없음 | [트랜스크립트](#run-the-lab) |

클라우드 리소스, 계정, 네트워크 액세스가 필요하지 않습니다. TypeScript
포트는 동일한 로컬 발급자를 사용해 핵심 계약을 실행합니다. Python 테스트를
전부 반복하지는 않습니다. README를 참조하세요.

60~90분 정도 예상하세요.

## 참여자 알아보기

| 참여자 | 식별자 | 역할 |
| --- | --- | --- |
| 엔터프라이즈 ID 공급자 | `https://idp.example.com` | 사용자를 로그인시키고 ID 토큰과 ID-JAG를 발급합니다 |
| MCP 권한 부여 서버, 테넌트 1 | `https://auth.example.com/tenant1` | 두 MCP 서버용 액세스 토큰을 발급합니다. 발급자에 경로가 포함되어 있습니다. |
| MCP 권한 부여 서버, 테넌트 2 | `https://auth.example.com/tenant2` | 노트 서버를 옮길 때만 사용됩니다 |
| MCP 서버 A | `https://mcp.example.com/notes` | 노트 도구: `list_my_notes`, `create_note`, `index_stats` |
| MCP 서버 B | `https://mcp.example.com/reports` | 보고서 도구: `nightly_summary` |
| 사용자 | `00u-alice` (재무), `00u-bob` (영업) | 엔터프라이즈 정책은 재무에 읽기 및 쓰기 권한을, 영업에 읽기 전용 권한을 부여합니다 |

클라이언트는 다음과 같습니다. `notes-desktop` (사용자가 로그인하는 데스크톱 앱),
`notes-agent` (엔터프라이즈 ID 공급자가 보증하는 AI 에이전트)와 두 개의 서비스
사용자가 없는: `notes-indexer` 및 `nightly-report-bot`.

## 액세스 토큰을 얻는 세 가지 방법

### 권한 부여 코드와 PKCE를 사용하는 사용자 위임

이것은 핵심 MCP 흐름입니다. Alice는 데스크톱 앱을 사용합니다. 앱은 PKCE 챌린지와 함께
브라우저를 MCP 권한 부여 서버로 보냅니다.
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) 와 `resource`
매개변수 ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) 를 사용해
MCP 서버를 지정합니다. 반환되는 액세스 토큰은 Alice에 관한 것이며 해당 서버만을 위한 것입니다.
입니다.

```mermaid
sequenceDiagram
    autonumber
    participant U as Alice in a browser
    participant C as notes-desktop
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    C->>RS: tools/call list_my_notes, no token
    RS-->>C: 401 with resource_metadata URL
    C->>RS: GET protected resource metadata (RFC 9728)
    RS-->>C: authorization_servers, scopes_supported
    C->>AS: GET authorization server metadata (SEP-2351 order)
    C->>U: Open /authorize with code_challenge (S256)<br/>and resource=https://mcp.example.com/notes
    U->>AS: Sign in and consent
    AS-->>C: Redirect with code and iss=https://auth.example.com/tenant1
    Note over C: Check iss (RFC 9207) before<br/>sending the code anywhere
    C->>AS: POST /token with code, code_verifier, resource
    AS-->>C: Access token, sub 00u-alice, aud the notes server
    C->>RS: tools/call list_my_notes with Bearer token
    RS-->>C: 200, acting for 00u-alice via notes-desktop
```

가 `create_note` 반환되면 `403 insufficient_scope`, 앱은
[단계별 인증 흐름](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
을 실행하고 이전에 요청한 권한과 챌린지에서
지정한 권한의 합집합을 요청합니다. (SEP-2350). [트랜스크립트 01](transcripts/01-user-delegation.md).

### 클라이언트 자격 증명 확장을 사용하는 머신 간 통신

야간 작업에는 사용자가 없습니다. 서명된 클라이언트
어설션 ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) 으로 자체 ID를 증명하고
클라이언트 자격 증명 `client_credentials` 그랜트를 사용합니다. 브라우저도 동의 화면도 없습니다.

```mermaid
sequenceDiagram
    autonumber
    participant B as nightly-report-bot
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/reports
    B->>RS: tools/call nightly_summary, no token
    RS-->>B: 401 with resource_metadata URL
    B->>RS: GET protected resource metadata (RFC 9728)
    B->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>B: grant_types_supported includes client_credentials
    Note over B: Sign a client assertion<br/>iss and sub = nightly-report-bot<br/>aud = the authorization server issuer
    B->>AS: POST /token, grant_type=client_credentials<br/>client_assertion, resource, scope=reports:read
    AS-->>B: Access token, sub nightly-report-bot, no refresh token
    B->>RS: tools/call nightly_summary with Bearer token
    RS-->>B: 200, acting for nobody
```

참조: [트랜스크립트 02](transcripts/02-client-credentials.md). 여기에는
`notes-indexer`클라이언트 암호로 인증하는 두 번째 서비스도 나옵니다.

### 엔터프라이즈 관리형 권한 부여

Alice는 이미 회사의 ID 공급자를 통해 AI 에이전트에 로그인했으므로 에이전트는
그녀의 ID 토큰을 보유합니다. 에이전트는 ID 공급자에게 이 ID 토큰을
Identity Assertion JWT Authorization Grant (ID-JAG) 로 교환해 달라고 요청합니다. 토큰 교환에는
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))을 사용합니다. 그런 다음
ID-JAG를 JWT 전달자 그랜트와 함께 MCP 권한 부여 서버에 제시합니다. Alice에게는
동의 화면이 표시되지 않으며, 에이전트가 할 수 있는 작업은 ID 공급자의 정책이 결정합니다.

```mermaid
sequenceDiagram
    autonumber
    participant A as notes-agent
    participant IdP as Enterprise IdP<br/>https://idp.example.com
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    Note over A,IdP: Alice signed in to the agent with SSO.<br/>The agent holds her ID token.
    A->>RS: tools/call list_my_notes, no token
    RS-->>A: 401 with resource_metadata URL
    A->>RS: GET protected resource metadata (RFC 9728)
    A->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>A: authorization_grant_profiles_supported includes id-jag
    A->>IdP: POST /token, token exchange (RFC 8693)<br/>subject_token = ID token<br/>audience = https://auth.example.com/tenant1<br/>resource = https://mcp.example.com/notes
    Note over IdP: Enterprise policy: may Alice use<br/>this agent with this server and scope?
    IdP-->>A: ID-JAG, typ oauth-id-jag+jwt
    A->>AS: POST /token, grant_type=jwt-bearer<br/>assertion = ID-JAG
    Note over AS: Check signature, iss, aud,<br/>client_id, resource, expiry
    AS-->>A: Access token, aud the notes server, no refresh token
    A->>RS: tools/call list_my_notes with Bearer token
    RS-->>A: 200, acting for 00u-alice via notes-agent
```

참조: [트랜스크립트 03](transcripts/03-enterprise-managed-authorization.md). 마지막
요청에서는 ID-JAG를 MCP 서버에 곧바로 보내지만, 서버는 이를 거부합니다.

## 각 토큰의 발급자와 대상을 확인하기

### ID-JAG 교환에서의 발급자와 대상

토큰 세 개, 발급자 두 개, 대상 세 개입니다. 각 토큰은 다음 홉에서만
유효합니다. 레이블은 픽스처에서 사용한 실제 클레임 값이며, 테스트에서
이를 전송 중인 토큰과 대조합니다.

```mermaid
flowchart LR
    idp(["Enterprise IdP<br/>https://idp.example.com"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/notes"])
    idt["ID token<br/>typ: jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: notes-agent-sso"]
    jag["ID-JAG<br/>typ: oauth-id-jag+jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: https://auth.example.com/tenant1<br/>resource: https://mcp.example.com/notes"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: 00u-alice<br/>aud: https://mcp.example.com/notes"]
    idp -->|"issues at SSO"| idt
    idt -->|"subject_token in token exchange at the IdP"| jag
    jag -->|"assertion in the JWT bearer grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
    jag -.->|"sent directly: 401 invalid_token"| rs
```

- ID 토큰의 <strong>대상</strong>'은 SSO 클라이언트입니다. 이 토큰은 (`notes-agent-sso`)앨리스가
  에이전트에 로그인했음을 증명합니다. 다른 곳에서는 쓸 수 없습니다.
- ID-JAG의 <strong>대상</strong>'은 MCP 권한 부여 서버의 발급자입니다. EMA
  사양에서는 토큰 교환의 `audience` "**MUST** 가 발급자
  식별자(Resource Authorization Server)여야 한다고 규정하며, `resource`설정된 경우
  "**MUST** 는 MCP 서버의 리소스 식별자여야 한다고 규정합니다.
  ([EMA 섹션 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- 액세스 토큰의 <strong>대상</strong>'은 MCP 서버입니다. 권한 부여 서버는
  "**MUST**" ID-JAG의 `resource` 클레임
  에 지정된 MCP 서버로 액세스를 "제한해야 합니다." (EMA 섹션 5.1).

MCP 서버는 자체 권한 부여 서버에서 발급한 `at+jwt` 액세스
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) 토큰만 허용하며, 대상은 해당 서버 자체여야 합니다. 그래서 Alice가 두 토큰 모두의 주체여도
ID-JAG는 절대 허용하지 않습니다.
않습니다.

### 클라이언트 자격 증명 계약에서의 발급자와 대상

M2M에서는 클라이언트가 자체 어설션을 발급하며, 어디에도 사용자는 없습니다.

```mermaid
flowchart LR
    bot(["Service client<br/>nightly-report-bot"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/reports"])
    ca["Client assertion<br/>typ: client-authentication+jwt<br/>iss: nightly-report-bot<br/>sub: nightly-report-bot<br/>aud: https://auth.example.com/tenant1"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: nightly-report-bot<br/>aud: https://mcp.example.com/reports"]
    bot -->|"signs with its own key"| ca
    ca -->|"client_assertion in the client_credentials grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
```

클라이언트 자격 증명 확장에 따르면 어설션의 `iss` 주체 `sub` 와
대상은 `aud` 클라이언트 ID이고, 발급자는 권한 부여 서버의 발급자 식별자이며, 이는
토큰 엔드포인트 URL이 아니라 "유일한 값"이어야 합니다.
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
픽스처는 토큰 엔드포인트를 대상으로 하는 어설션을 거부하고, 재사용된 어설션도
거부합니다.

### 실습의 모든 토큰

| 토큰 | 발급자 (`iss`) | 주체 (`sub`) | 대상 (`aud`) | 대신하는 대상 | 검사 주체 |
| --- | --- | --- | --- | --- | --- |
| 사용자 위임 액세스 토큰 | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, 다음을 통해 `notes-desktop` | MCP 서버 A |
| 클라이언트 어설션 | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | 없음. 클라이언트의 신원을 증명합니다. | MCP 권한 부여 서버 |
| 클라이언트 자격 증명 액세스 토큰 | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | 서비스 자체 | MCP 서버 B |
| ID 토큰 | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | 에이전트에 로그인하는 Alice | 에이전트 |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, 다음을 통해 `notes-agent` | MCP 권한 부여 서버 |
| EMA 액세스 토큰 | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, 다음을 통해 `notes-agent` | MCP 서버 A |

서버 B용 토큰은 서버 A에서 거부되며, 대상에 두
서버가 모두 포함된 토큰, 테넌트 2에서 온 토큰, 루트 발급자를 지정하는 토큰
`https://auth.example.com`과 만료된 토큰도 마찬가지입니다. 모두
`401 invalid_token`.

## 서비스 ID와 사용자 위임 비교

두 확장 모두 브라우저를 건너뛰므로 혼동하기 쉽습니다. 차이는 토큰이 누구에 관한 것인지입니다.
여기서 `notes-indexer` 는 클라이언트 자격 증명을 사용하고
`notes-agent` 는 동일한 노트 서버에 대해 EMA를 사용합니다.

| 질문 | 클라이언트 자격 증명 (서비스 ID) | 엔터프라이즈 관리형 권한 부여 (사용자 위임) |
| --- | --- | --- |
| 확장 | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| 시작하는 주체 | 사용자가 없는 예약 작업 | 로그인한 AI 에이전트를 사용하는 Alice |
| 호출자를 보증하는 주체 | 암호 또는 서명된 어설션을 사용하는 클라이언트 자체 | Alice에 관한 ID-JAG를 사용하는 엔터프라이즈 ID 공급자 |
| MCP 권한 부여 서버의 그랜트 | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| 브라우저 리디렉션 | 없음 | 없음. 에이전트는 MCP 권한 부여 서버의 권한 부여 엔드포인트를 방문하지 않습니다. |
| 액세스 토큰 `sub` | `notes-indexer`, 클라이언트 | `00u-alice`, 사용자 |
| 액세스 토큰 `client_id` | `notes-indexer` | `notes-agent` |
| 액세스 토큰 `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| 범위를 제한하는 주체 | 해당 클라이언트에 대한 권한 부여 서버의 허용 범위 (`notes:read`) | 사용자 그룹에 대한 ID 공급자 정책, 그다음 권한 부여 서버 |
| `list_my_notes` (사용자를 대신하는) | 403 `user_delegation_required` | 200, 대신하는 주체는 `00u-alice` |
| `index_stats` (서비스 도구) | 200, 사용자 없음: 서비스가 자체적으로 동작함 | 200, 다음을 대신해 동작함 `00u-alice` |
| 리프레시 토큰 | 없음. 동일한 자격 증명으로 새 토큰을 요청합니다. | 없음. IdP에서 새 ID-JAG를 가져옵니다. |

클라이언트 자격 증명 토큰의 `sub` 값은 `client_id`입니다. notes 서버는
이를 "사용자 없음"으로 처리하고, 사용자를 대신해 동작하는 도구를 거부합니다. 이는 서버
정책이지, 확장 기능의 규칙은 아닙니다. 서버가 서비스가 호출할 수 있는
도구를 결정합니다. 우연히 사용자의 subject와 일치하는 클라이언트 ID가 해당 사용자인 것처럼
동작하게 해서는 안 됩니다. 이 랩의 권한 부여 서버는 그러한 클라이언트의
등록을 거부합니다.

EMA에서도 정책은 동일하게 적용됩니다. Bob은 영업팀 소속이므로 IdP는 그에게 다음만 제공합니다.
`notes:read` 읽기 전용입니다. `create_note` 를 요청하면 `notes:write`에이전트는 권한을 높이려 시도하지만,
IdP가 여전히 읽기 전용이라고 응답하므로 에이전트는
`403 insufficient_scope` 재시도하지 않고 중단합니다.

## 확장 기능을 협상하고, 지원되지 않으면 대체 동작으로 전환하기

확장 기능은 선택 사항입니다. "확장 기능은 선택적으로 사용되며 기본적으로 활성화되지 않습니다."
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
각 측은 지원하는 기능을 명시합니다.

- 클라이언트는 각 요청의
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`에 확장 기능을 나열합니다.
  트랜스크립트에는 모든 `tools/call`.
- 요청에서 해당 내용이 표시됩니다.
  `urn:ietf:params:oauth:grant-profile:id-jag` EMA의 경우 클라이언트는 MCP 권한 부여 서버의 메타데이터에서
  `authorization_grant_profiles_supported` (를 확인합니다.)EMA 섹션 6
  그리고 IdP의 `urn:ietf:params:oauth:token-type:id-jag` 를 확인합니다.
  `identity_chaining_requested_token_types_supported`.
- 클라이언트 자격 증명의 경우 권한 부여 서버는 `client_credentials`
  를 `grant_types_supported`에 나열합니다. MCP 서버는 확장 기능을
  기능 `server/discover` 에 알릴 수도 있습니다. 확장 기능에서는 이를 선택 사항이지만
  권장되는 항목으로 부릅니다.

한쪽이 확장 기능을 지원하지 않는 경우, "지원하는 쪽은
핵심 프로토콜 동작으로 대체하거나, 확장 기능이 필수라면
적절한 오류와 함께 요청을 거부해야 합니다."
([유연한 성능 저하](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
랩에서는 두 가지 결과를 모두 테스트합니다.

| 상황 | 클라이언트의 동작 | 액세스 허용 |
| --- | --- | --- |
| 권한 부여 서버가 ID-JAG 프로필을 알리지 않고 에이전트에 대체 동작이 있는 경우 | 핵심 권한 부여 코드 흐름을 사용합니다. IdP를 호출하지 않습니다. | 동일한 `notes:read` 요청했을 내용입니다. |
| 동일하지만 에이전트에 EMA가 필요한 경우 | 다음을 발생시킵니다. `ExtensionUnavailable` 토큰 요청을 전송하기 전에 | 없음 |
| 권한 부여 서버가 다음을 지원하지 않는 경우 `client_credentials` | 다음을 발생시킵니다. `ExtensionUnavailable`. 자격 증명은 전송되지 않습니다. | 없음 |
| MCP 서버가 클라이언트 자격 증명 확장 기능을 알리지 않는 경우 | 계속 동작합니다. 권한 부여 서버 메타데이터가 | `reports:read` 만 결정합니다. |

대체 동작을 사용한다고 해서 더 많은 권한을 요청하는 것은 아닙니다. 대체 동작을 사용하는 클라이언트는 MCP 서버가 지정한
범위만 요청하며, 확장 기능이 허용했을 수도 있는 범위는 요청하지 않습니다.
[트랜스크립트 04](transcripts/04-extension-not-advertised.md).

## 경로가 있는 발급자의 메타데이터 찾기

테넌트 1의 발급자 URL에는 경로가 있습니다. `https://auth.example.com/tenant1`. 이를 URL에 넣는 방법은 두
가지입니다. URL에 `/.well-known/` 이름을 넣는 방식입니다.

- **경로 삽입** 은 호스트와 경로 사이에 well-known 이름을 넣습니다.
- **경로 추가** 는 경로 뒤에 well-known 이름을 덧붙입니다.

경로 구성 요소가 있는 발급자 URL의 경우, "클라이언트는 <strong>반드시</strong> 다음 우선순위에 따라 엔드포인트를
시도해야 합니다."
([권한 부여 서버 탐색](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. 경로 삽입을 사용하는 OAuth 2.0 권한 부여 서버 메타데이터:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. 경로 삽입을 사용하는 OpenID Connect 탐색:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. 경로 추가를 사용하는 OpenID Connect 탐색:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

IdP처럼 경로가 없는 발급자의 경우 클라이언트는
`/.well-known/oauth-authorization-server` 를 시도한 다음
`/.well-known/openid-configuration` 루트에서 를 시도합니다.

```python
def authorization_server_metadata_urls(issuer: str) -> list[str]:
    origin, path = _split_issuer(issuer)
    if not path:
        return [origin + OAUTH_SUFFIX, origin + OIDC_SUFFIX]
    return [
        origin + OAUTH_SUFFIX + path,
        origin + OIDC_SUFFIX + path,
        origin + path + OIDC_SUFFIX,
    ]
```

테스트 픽스처는 세 URL 중 어느 곳에서든 테넌트 1의 메타데이터를 제공할 수 있습니다. 또한 호스트 루트에는 발급자를
로 지정하는 미끼 메타데이터도 제공합니다. `https://auth.example.com`
그리고 `notes:admin` 범위를 제공합니다. 클라이언트는 첫 번째 `200`에서 멈추며, 루트 URL을
요청하지 않습니다. 또한 `issuer` 가 조회한 발급자와 정확히 일치하지 않는 문서는 거부합니다.
사양에는 발급자가 다를 경우
"클라이언트는 <strong>절대로</strong> 메타데이터를 사용해서는 안 된다"고 되어 있습니다. MCP Python SDK도 동일한
목록을 만들며, 테스트에서 둘을 비교합니다. 다음을 참조하세요.
[트랜스크립트 05](transcripts/05-pathful-issuer-discovery.md). 이 경우 처음 두
URL은 `404`.

## 리프레시 토큰을 기대하지 않기

위한 [리프레시 토큰 규칙](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) 은 클라이언트에 권한을 부여할 뿐, 발급을 보장하지는 않습니다. 클라이언트는 "**할 수 있습니다.** 추가할
`offline_access` 것을 `scope` 매개변수에 넣을 수 있습니다." 권한 부여 서버가
에 이를 나열하는 경우에 한합니다. `scopes_supported`또한 클라이언트는 "**해서는 안 됩니다.** 리프레시 토큰이 발급될 것이라고
가정해서는 안 되며, 권한 부여 서버는 재량권을 갖습니다." MCP 서버는 "**해서는 안 됩니다.**" 나열
`offline_access` 보호된 리소스 메타데이터에 이를 포함해서는 안 됩니다.

테넌트 1은 다음을 나열합니다. `offline_access` 그리고 `refresh_token` 권한 부여를 나열하지만, 이
시나리오에서는 리프레시 토큰 발급을 거부합니다. 대신 다음을 허용합니다. `notes:read` 만 제공하고
`offline_access`.

```mermaid
flowchart TD
    ask["Request notes:read offline_access"] --> got{"Refresh token in the response?"}
    got -->|"No: granted notes:read only"| use["Use the access token until it expires"]
    use --> again["Authorize again with the same scopes"]
    got -->|"Yes"| refresh["Refresh with the same or fewer scopes"]
    again --> ok["Same access as before, never more"]
    refresh --> ok
```

클라이언트는 추가 범위를 넣어 재시도하지 않으며, 가지고 있지 않은 토큰으로 리프레시
요청도 보내지 않습니다. 액세스 토큰이 만료되면 처음 요청한 것과 정확히 동일한 범위로 다시
권한을 부여받습니다. 다음을 참조하세요.
[트랜스크립트 06](transcripts/06-refresh-token-declined.md).

랩의 모든 곳에서 다음 두 가지 관련 규칙이 적용됩니다.

- 리프레시로 범위가 넓어지지는 않습니다. 원래 허용된 것보다 더 많은 범위를 요청하는 리프레시 요청은
  다음 오류를 반환합니다. `invalid_scope`
  ([RFC 6749 섹션 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  리프레시 토큰은 다른 리소스로 이동할 수 없으며, 회전된 각 리프레시 토큰은 한 번만 사용할 수 있습니다.
  더 넓은 범위가 필요하면 언제나 사용자에게 다시 요청해야 합니다.
- EMA 액세스 토큰에는 리프레시 토큰이 제공되지 않습니다. 권한 부여 서버는
  ID-JAG에 대해 "리프레시 토큰을 반환해서는 안 되며", 액세스 토큰이 만료되면 클라이언트는 새
  ID-JAG를 가져옵니다.
  ([ID-JAG 섹션 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## 서로 다른 발급자 세 가지 확인하기

"발급자"는 서로 다른 세 가지 확인에서 등장하며, 각 확인은 서로 다른
공격을 차단합니다.

| 확인 | 비교 대상 | 기준 | 규칙 | 불일치 시 |
| --- | --- | --- | --- | --- |
| 메타데이터 발급자 | `issuer` 메타데이터 문서의 | URL 구성에 사용한 발급자 | [RFC 8414 섹션 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | 메타데이터를 사용하지 않음 |
| 권한 부여 응답 발급자 | `iss` 앱으로 돌아오는 리디렉션의 | 사용자를 보낸 발급자 | [RFC 9207 섹션 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 코드를 교환하지 않고 오류도 표시하지 않음 |
| 액세스 토큰 발급자 | `iss` 토큰의 claim | MCP 서버 자체의 권한 부여 서버 | [RFC 9068 섹션 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

두 번째 확인은 혼동 공격을 차단합니다. 이 공격에서는 악의적인 권한 부여 서버가
앱을 속여 다른 서버의 코드를 자신에게 보내게 합니다. MCP 클라이언트는 "<strong>반드시</strong>
인증 코드를 전송하기 전에 RFC9207 섹션 2.4의 유효성 검사를
모든 토큰 엔드포인트에 적용해야 합니다." 또한 대소문자 변환이나 후행 슬래시 정규화 없이 단순 문자열
비교를 사용합니다.
([권한 부여 응답 유효성 검사](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` 응답에 포함됨 | 클라이언트 동작 |
| --- | --- | --- |
| `true` | 포함됨 | 기록된 발급자와 비교 |
| `true` | 누락됨 | 응답 거부 |
| `false` 또는 누락됨 | 포함됨 | 기록된 발급자와 비교 |
| `false` 또는 누락됨 | 누락됨 | 진행 |

랩 테스트는 MCP Python SDK의 해당 표에 있는 모든 행을 실행하고,
`validate_authorization_response_iss`발급자가 일치하지 않으면
토큰 요청 전에 클라이언트가 중단되는지 확인합니다. 다음의 TypeScript 샘플에도
[MCP 보안](../../02-Security/samples/cimd-dcr-auth/README.md) 동일한
확인이 있습니다.
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
"발급자 불일치 시 토큰 교환 전에 중단해야 합니다."

> [!WARNING]
> 토큰의 subject만으로는 누가 발급했는지 알 수 없습니다. ID-JAG와 액세스
> 토큰은 모두 `00u-alice`에 관한 것입니다. 항상 `iss`, `aud`그리고 `typ`
> 를 함께 확인하고, 구성한 발급자만 신뢰하세요.

## 권한 부여 서버마다 한 번만 등록하기

모든 선택지를 지원하는 클라이언트는 "**하는 것이**" 좋습니다. 다음 순서로 등록합니다.
([클라이언트 등록](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. 해당 권한 부여 서버에 대해 사전 등록된 클라이언트 정보.
2. 클라이언트 ID 메타데이터 문서 (CIMD)입니다. 권한 부여 서버에서
   `client_id_metadata_document_supported`.
3. 동적 클라이언트 등록 (DCR)을 설정하지 않은 경우에 사용합니다. DCR은 사용 중단 예정이며
   하위 호환성을 위해 유지됩니다.
4. 사용자에게 요청합니다.

자격 증명은 이를 발급한 권한 부여 서버에 속합니다. 클라이언트는
"<strong>반드시</strong> 해당 자격 증명을 발급한 특정 권한 부여 서버와 연결해야 합니다.
이때 권한 부여 서버의 `issuer` 식별자를 키로 사용합니다." 또한
"<strong>절대로</strong> 다른 권한 부여 서버의 클라이언트 자격 증명을 재사용해서는 안 됩니다."
(같은 페이지의 권한 부여 서버 바인딩).

다음에서 [트랜스크립트 07](transcripts/07-client-registration.md)notes 서버는
테넌트 1에서 테넌트 2로 이동합니다. 데스크톱 클라이언트 세 개에는 테넌트 1이 발급한 `notes-desktop`,
자격 증명이 있으므로 어느 것도 이를 테넌트 2에 보내지 않습니다.

- CIMD 클라이언트는 HTTPS 클라이언트 ID를 사용하므로 CIMD를 지원하는 어떤 권한 부여 서버에서도 작동합니다.
  등록 엔드포인트를 호출하지 않습니다.
- 를 생략한 DCR 클라이언트는 거부됩니다. OIDC에서 `application_type` 이를
  로 처리하기 때문이며, `web` 루프백 리디렉션 URI는 `web` 앱에서 사용할 수 없습니다. DCR
  클라이언트는 "<strong>반드시</strong> 적절한 `application_type`".
- 를 지정해야 합니다. `application_type: "native"` 를 보내는 DCR 클라이언트는 성공하고,
  새 클라이언트 ID를 테넌트 2의 발급자에 연결해 저장합니다.

DCR로도 서비스 ID를 만들 수는 없습니다. 이 랩의 권한 부여 서버는
다음 항목을 사용하는 공개 클라이언트만 등록합니다. `authorization_code` 및
`refresh_token` 권한 부여이며, CIMD 문서도 자체적으로
`client_credentials`.

## 을 부여할 수 없습니다.

서버가 확인할 수 있는 요청 메타데이터 보내기 `Mcp-Method` 및 `Mcp-Name`
헤더와 JSON-RPC 본문이
([스트리밍 가능 HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
테스트 픽스처의 MCP 서버는 토큰을 확인한 다음, 헤더가 본문과 일치하지 않는 요청을 HTTP
및 JSON-RPC 오류 `400` 로 거부합니다. `-32020`도구를
실행하기 전에 거부합니다.
클라이언트는 프로토콜 버전과 클라이언트 정보도 매 `_meta` 요청마다
에 전송합니다. 세션에 이러한 정보가 저장되지 않기 때문입니다.

## 랩 실행하기

다음 [Python 솔루션](solution/python/README.md) 을 따라 설정한 다음
에서 데모를 실행합니다. `solution/python`:

```powershell
python -W error demo.py
```

데모는 여덟 가지 시나리오를 실행하고 JSON 보고서 하나를 출력합니다. 커밋된 HTTP
트랜스크립트에는 동일한 요청이 실제 전송 형식으로 표시됩니다.

| 트랜스크립트 | 확인할 내용 |
| --- | --- |
| [01 사용자 위임](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` 리디렉션 시의 항목, 다음으로 권한 상승 `notes:read notes:write` |
| [02 클라이언트 자격 증명](transcripts/02-client-credentials.md) | 클라이언트 어설션, `sub` 의 값이 `client_id`, `403 user_delegation_required` |
| [03 엔터프라이즈 관리형 권한 부여](transcripts/03-enterprise-managed-authorization.md) | 토큰 교환 `audience`, JWT bearer grant, MCP 서버에서 거부된 ID-JAG |
| [04 확장 기능이 알림되지 않음](transcripts/04-extension-not-advertised.md) | IdP 요청 없음, 권한 부여 코드 흐름으로 대체 |
| [05 경로가 있는 발급자 탐색](transcripts/05-pathful-issuer-discovery.md) | 두 개의 `404` 응답 후 세 번째 URL의 메타데이터 |
| [06 리프레시 토큰 거부](transcripts/06-refresh-token-declined.md) | `offline_access` 요청됨, `notes:read` 부여됨, 재인증 |
| [07 클라이언트 등록](transcripts/07-client-registration.md) | CIMD, 거부된 DCR 요청, 그다음 `application_type` `native` |

### 예상 출력

여기서는 보고서를 간략히 표시합니다. 일부 키는 생략했으며, 표시된 모든 값은
데모와 정확히 일치합니다. 테스트는 이 블록을 다음과 대조합니다 `demo.py`.

```json
{
  "user_delegation": {
    "steps": ["authorize:pre-registered", "step-up", "authorize:pre-registered"],
    "granted_scopes": ["notes:read", "notes:write"],
    "create_note": {"status": 200, "acting_for": "00u-alice", "via_client": "notes-desktop"}
  },
  "client_credentials": {
    "reports_server_extensions": ["io.modelcontextprotocol/oauth-client-credentials"],
    "nightly_summary": {"status": 200, "acting_for": null, "via_client": "nightly-report-bot", "audience": "https://mcp.example.com/reports"},
    "list_my_notes": {"status": 403, "error": "user_delegation_required"},
    "refresh_tokens_issued": 0
  },
  "enterprise_managed": {
    "steps": ["token-exchange", "jwt-bearer"],
    "audiences": {
      "id_token": "notes-agent-sso",
      "id_jag": "https://auth.example.com/tenant1",
      "access_token": "https://mcp.example.com/notes"
    },
    "id_jag_presented_to_mcp_server": {"status": 401, "error": "invalid_token"},
    "refresh_tokens_issued": 0
  },
  "enterprise_policy": {
    "alice_scopes": ["notes:read", "notes:write"],
    "bob_create_note": {"status": 403, "error": "insufficient_scope"},
    "bob_scopes": ["notes:read"]
  },
  "extension_not_advertised": {
    "steps": ["fallback:authorization_code"],
    "fallback_steps": ["authorize:pre-registered"],
    "idp_requests": 0
  },
  "pathful_discovery": {
    "metadata_requests": [
      {"url": "https://auth.example.com/.well-known/oauth-authorization-server/tenant1", "status": 404},
      {"url": "https://auth.example.com/.well-known/openid-configuration/tenant1", "status": 404},
      {"url": "https://auth.example.com/tenant1/.well-known/openid-configuration", "status": 200}
    ],
    "root_decoy_requested": false
  },
  "refresh_declined": {
    "requested_scopes": ["notes:read offline_access", "notes:read offline_access"],
    "granted_scopes": ["notes:read", "notes:read"],
    "refresh_token_issued": false,
    "refresh_requests": 0,
    "steps": ["authorize:pre-registered", "reauthorize", "authorize:pre-registered"]
  },
  "client_registration": {
    "cimd": {"steps": ["authorize:cimd"], "client_id": "https://client.example.com/oauth/client-metadata.json"},
    "dcr_native": {"steps": ["authorize:dcr"]},
    "credentials_by_issuer": {
      "https://auth.example.com/tenant1": "notes-desktop (pre-registered)",
      "https://auth.example.com/tenant2": "tenant2-dcr-1 (dcr)"
    },
    "registration_requests": 2
  }
}
```

## 동작 확인

다음 위치에서 `solution/python`를 실행합니다:

```powershell
python -W error -m pytest -q
```

테스트 33개가 모두 통과할 것으로 예상합니다. 각 테스트가 끝날 때 감사 작업을 수행하여 요청
로그를 읽고, 발급되거나 승인된 각 토큰을 확인한 다음 이를 다음에서 가져온 제한과
대조합니다. 제한은 구성에서 가져옵니다. 각 MCP 서버가 정의한 스코프, 각
서비스의 허용 범위, 각 그룹의 IdP 정책이 이에 해당합니다. 리프레시 토큰도
기반이 된 권한 부여와 대조합니다. 따라서 어떤 흐름이 조용히 액세스 권한을
확대해도 테스트를 통과할 수 없으며, 메타 테스트를 통해 감사 작업이 각 유형의 권한 확대를 감지하는지 확인합니다.

| 기준 | 테스트 |
| --- | --- |
| ID-JAG 교환 다이어그램의 발급자와 대상이 실제 토큰과 일치 | `test_c1_id_jag_exchange_issuers_and_audiences` |
| 클라이언트 자격 증명 계약 다이어그램의 발급자와 대상이 실제 토큰과 일치 | `test_c1_client_credentials_contract_issuers_and_audiences` |
| 서비스 ID와 사용자 위임 비교표가 픽스처와 일치 | `test_c2_service_identity_versus_user_delegation_table` |
| 소켓을 비활성화하고 로컬 메타데이터만 사용 | `test_c3_all_metadata_comes_from_local_fixtures` |
| 경로가 포함된 발급자: SEP-2351 순서에 따라 삽입한 다음 추가 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| 인증 서버가 리프레시 토큰을 거부하면 클라이언트가 동일한 스코프로 재인증 | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| PKCE를 사용하는 사용자 위임 및 `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| 서로 다른 대상 세 개, MCP 서버는 ID-JAG를 절대 수락하지 않음 | `test_c1_id_jag_exchange_issuers_and_audiences` |
| 대상이 잘못된 토큰은 거부됨 | `test_wrong_audience_token_rejected` |
| EMA가 광고되지 않았을 때 대체 동작 | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| 클라이언트 자격 증명 미지원 | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` 불일치는 토큰 요청 전에 거부됨 | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| 서로 구별되는 발급자 확인 세 가지 | `test_three_issuer_checks_are_distinct` |
| 리프레시로 스코프가 확대되지 않음 | `test_refresh_never_broadens_scope` |
| EMA는 리프레시 토큰이 아니라 새 ID-JAG로 갱신 | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| 인증 서버는 잘못된 ID-JAG를 거부함: 잘못된 `aud`, `resource`, `client_id`, `typ`, 서명 키 불일치, 만료, 주체 없음 또는 ID-JAG 범위를 초과하는 스코프 | `test_as_rejects_id_jag_claim_violations` |
| IdP는 토큰 교환 시 그룹 정책과 대상 규칙을 적용 | `test_idp_enforces_policy_on_token_exchange` |
| 클라이언트 자격 증명은 각 서비스의 허용 범위 내에서 유지 | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| 두 토큰 엔드포인트 모두 여러 클라이언트 인증 방식을 HTTP 400으로 거부 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` 및 `Mcp-Name` 본문과 일치해야 함 | `test_mcp_request_headers_must_match_body` |
| 발급자별로 관리되는 자격 증명 | `test_credentials_keyed_by_issuer_after_server_moves` |
| 등록 순서, CIMD 및 DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK 제공자는 픽스처를 대상으로 동작 | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| 감사 작업이 권한 확대를 감지 | `test_audit_detects_each_kind_of_broadening` |
| 대화 기록과 이 README가 픽스처와 일치 | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

다음 [TypeScript 포트](solution/typescript/README.md) 에서 테스트를
동일한 감사 작업으로 실행합니다. 다음 위치에서 `solution/typescript`를 실행하면 `npm ci`, `npm run build`와
`npm test`를 테스트합니다. 여기에는 대상 세 가지, 잘못된 대상의 거부,
대체 동작과 정상적인 실패, RFC 9207 `iss` 불일치, 거부된
리프레시 토큰, 경로가 포함된 검색, 발급자별 자격 증명이 포함됩니다.

## 실제 테넌트에서 사용해 보기

실제 ID 공급자를 대상으로 실습을 반복하려면 먼저 공개된
메타데이터를 확인하세요. MCP `authorization_grant_profiles_supported` 인증 서버에
가 있는지, IdP에 `identity_chaining_requested_token_types_supported`
가 있는지 확인하세요. 둘 중 하나라도 없으면 해당 공급자는 EMA를 지원하지 않으므로 클라이언트는 대화 기록 04와 같이
대체 동작을 수행해야 합니다. 그런 다음 디코딩된 토큰을
의 표와 [실습의 모든 토큰](#every-token-in-the-lab).

> [!NOTE]
> 이 실습은 Microsoft Entra ID, Okta 또는 다른 호스팅 IdP를 대상으로 실행되지 않았습니다.
> 특정 공급자가 ID-JAG를 발급하는지, 그리고 어떤 클레임을 포함하는지는 여기서
> **검증되지 않음** 입니다. 다음 [Entra ID 강의](../mcp-security-entra/README.md)
> 에서는 실제 테넌트에서 작동하는 사용자 위임 설정을 보여 줍니다.

## 이 실습에서 검증하지 않는 사항

다음 사항은 테스트 실행 범위 밖이며, 각각 **검증되지 않음**:

- Microsoft Entra ID와 Okta를 비롯한 실제 ID 공급자의 동작.
- 실제 네트워킹과 TLS. 모든 요청은 프로세스 내 함수 호출입니다.
- TypeScript 포트에서 반복하지 않는 Python 실습의 일부. 예를 들면
  SDK 공급자 테스트와 CIMD 및 DCR 등록입니다. README에 해당 항목이 나열되어 있습니다.
- 이 README의 Markdown 린트 및 Mermaid 렌더링.
- 완전한 MCP 서버 적합성. 픽스처 서버는 `tools/call` 에만 응답합니다.
  그 기능 객체는 `server/discover` 결과에 포함될 객체와 동일하지만,
  메서드는 제공하지 `server/discover` 않습니다.
- 토큰 교환 주체로 사용하는 SAML 어설션 또는 IdP 리프레시 토큰.
- 프로덕션 키 관리. 픽스처는 시작할 때 일회용 키를 생성합니다.

## 다른 강의와의 관계

- [MCP 보안](../../02-Security/README.md) 에서는 MCP용 OAuth를 소개하고
  TypeScript CIMD 및 DCR 샘플을 제공합니다.
- [Entra ID](../mcp-security-entra/README.md) 는 사용자 위임에 일반적인 Entra 액세스
  토큰을 발급합니다. ID-JAG 교환은 다루지 않습니다.
- [OAuth 2.0 데모](../mcp-oauth2-demo/README.md) 에서는 Spring 인증
  서버를 실행하며 `client_credentials`를 포함합니다. 이 데모는 클라이언트 자격 증명
  확장 규격, 예를 들어 클라이언트 어설션 대상을 정의하기 전에 만들어졌습니다.

## 출처 및 검증 근거

2026-12-03에 아래 공개 페이지를 기준으로 확인했습니다. 두 인증
확장은 <strong>안정화됨</strong> 으로
[확장 개요](https://modelcontextprotocol.io/extensions/overview).

### 규범적 출처

| 주제 | 출처 | 상태 |
| --- | --- | --- |
| EMA: 토큰 교환 `audience` 및 `resource` (MUST), 액세스 토큰 대상 (MUST), 다음을 통한 검색 `authorization_grant_profiles_supported` | [EMA 개요](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA 사양 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) 4, 5.1, 6절 | SEP-990, 안정화됨 |
| ID-JAG 형식, `typ` `oauth-id-jag+jwt`, 리프레시 토큰 없음 (SHOULD NOT), IdP 메타데이터 | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) 4.4.1, 4.4.3, 7절 | IETF 인터넷 초안 |
| 클라이언트 자격 증명: 어설션 `iss`, `sub`, 그리고 `aud` (발급자만), 클라이언트 기능은 `_meta`에 표시하며, 서버 광고는 선택 사항 | [OAuth 클라이언트 자격 증명](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [사양 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, 안정화됨 |
| 확장은 선택 사항이며, 지원하지 않으면 대체 동작을 수행하거나 거부 | [확장 개요](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | 최신 |
| 경로가 포함된 발급자 검색 순서 (MUST), 메타데이터 발급자가 정확히 일치 (MUST) | [인증 서버 검색](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (MAY), 리프레시 토큰이 있다고 가정하지 않음 (MUST NOT), 리소스 메타데이터에 포함하지 않음 (SHOULD NOT) | [리프레시 토큰](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| 단계 상향 요청은 스코프의 합집합을 요청 | [단계 상향 인증 흐름](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| 인증 응답 `iss` 검증 (MUST), 정규화하지 않음 (MUST NOT) | [인증 응답 검증](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| 등록 순서 (SHOULD), `application_type` (MUST), 발급자별로 관리되는 자격 증명 (MUST) | [클라이언트 등록](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR은 사용 중단됨 |
| 리프레시로 스코프를 확대할 수 없음 | [RFC 6749 6절](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| 메타데이터 URL과 발급자 일치 | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) 3.1 및 3.3절 | RFC |
| 액세스 토큰 `typ` `at+jwt` 및 `iss` 및 `aud` 확인 | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) 4절 | RFC |
| 토큰 교환, JWT 전달자 권한 부여 및 클라이언트 어설션, PKCE, 리소스 표시자, 보호된 리소스 메타데이터 | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### 사양이 아닌 실습의 정책

- 이 실습에서 사용하는 서버 정책은 `user_delegation_required` 오류와 서비스 토큰으로 사용자 도구를 호출할 수 없다는 규칙입니다.
  입니다.
- IdP의 그룹 정책, 서비스별 스코프 허용 범위,
  를 삭제하기로 한 `offline_access` 인증 서버의 선택은 픽스처 설정입니다.
- 리프레시 토큰이 거부된 후 동일한 스코프로 재인증하는 것은 위의 MUST NOT에서 유추한 안전한
  실천 방법입니다. 사양은 클라이언트가 다음에 무엇을 해야 하는지
  규정하지 않습니다.
- 사용자 주체와 일치하는 클라이언트 ID를 거부하고, 재사용된 어설션을 거부하며,
  어설션 수명을 300초로 제한하는 것은 보안 강화
  선택 사항입니다.
- `X-Fixture-User` 은 브라우저 세션을 대신합니다. 실제 인증 서버는
  쿠키와 로그인 페이지를 사용합니다.

다음으로 돌아가기: [고급 주제](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->