# 누가 이 토큰을 발급했으며, 누구를 위한 것인가?

> 이 강의는 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

모든 access token은 두 가지 질문에 답합니다. 누가 발급했으며, 누구를 위한 것인가? 이 실습에서는
로컬 픽스처를 대상으로 MCP server용 토큰을 발급받는 세 가지 방법을 나란히 실행합니다.
그런 다음 각 토큰의 issuer (`iss`), subject
(`sub`), audience (`aud`)를 확인하고, 어느 한 질문에 잘못 답하는 토큰을 서버가 거부하는 것을 살펴봅니다.
두 질문 중 하나에 잘못 답하는 토큰을 서버가 거부하는 것을 살펴봅니다.

사무실 건물을 떠올려 보세요. **방문자 출입증** 은 사용자 위임을 나타냅니다. 안내 데스크가
한 손님이 로그인한 후, 한 층에 출입할 수 있도록 발급합니다. **배달 차량
출입증** 은 client credentials를 나타냅니다. 차량은 들어올 수 있지만, 운전자가 뒤에 있는 것은 아니므로
그 차량 출입증으로 누구의 사무실도 열 수 없습니다. **직원 출입증** 본사에서 발급한 것은 Enterprise-Managed Authorization
입니다. (EMA): 본사가
직원을 보증하고, 현지 안내 데스크는 그 보증서를 층 출입증으로 바꿔 줍니다. 누구도
본사의 보증서로 직접 문을 열지는 않습니다.

이 실습에서는 두 가지 Stable authorization 확장, 클라이언트가 메타데이터를
찾는 방식의 변경 사항, 그리고 토큰 오용을 막는 검사 항목을 다룹니다:

- [Enterprise-Managed Authorization](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Stable)
- [OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Stable)
- [Authorization server discovery](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  경로가 포함된 issuer를 위한 (SEP-2351)
- [Refresh tokens](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  인증 서버가 발급을 거부할 수 있는 (SEP-2207)
- Authorization response issuer 검사
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), 그리고 issuer별로 보관하는 클라이언트
  자격 증명

> [!IMPORTANT]
> 여기에 나오는 모든 것은 교육용 픽스처입니다. ID 제공자, 인증
> 서버, MCP 서버는 일회용
> ES256 키와 고정된 시각으로 토큰에 서명하는 Python 객체입니다. 요청은 프로세스 밖으로 나가지 않습니다. 이
> 픽스처를 프로덕션에 복사하지 마세요. 대신 ID 제공자와 MCP SDK를 사용하세요.

## 학습 목표

- 세 가지 흐름을 그려 보세요. authorization code와 PKCE를 사용하는 사용자 위임,
  머신 간 통신 (M2M) 과 client credentials 확장을 사용하는 흐름, 그리고 EMA를 통한
  ID assertion의 access token 교환입니다.
- 각 흐름의 모든 토큰에서 issuer, subject, audience를 말하고,
  ID token, ID-JAG, access token의 audience가 서로
  다른 이유를 설명합니다.
- 서비스 ID와 기업
  ID 제공자를 통해 위임된 사용자 (IdP).
- 를 비교하고, 인증 서버가 확장을 광고하지 않을 때 이를 감지해
  핵심 흐름으로 대체하거나 정상적으로 실패 처리합니다.
- MCP가 요구하는 순서에 따라 경로가 포함된 issuer의 메타데이터 URL을 구성합니다.
- 인증 서버가 refresh token 발급을 거부할 때,
  더 많은 접근 권한을 요청하지 않고 처리합니다.
- 세 가지 issuer 검사를 구분합니다. 메타데이터 issuer, authorization response
  issuer, access token issuer입니다.
- 클라이언트 자격 증명을 인증 서버 issuer를 기준으로 관리하고, 권장
  순서에 따라 등록합니다.

## 사전 요구 사항

다음의 OAuth 섹션을 읽어 보세요: [MCP 보안](../../02-Security/README.md).
[Entra ID 강의](../mcp-security-entra/README.md) 와
[OAuth 2.0 데모](../mcp-oauth2-demo/README.md) 에서는 실제 테넌트와 Spring 인증 서버를 보여 줍니다.
이 실습에는 어느 쪽도 필요하지 않습니다.

| 언어 | 런타임 | 고정 버전 SDK | 안내 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 솔루션](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | 없음; 빌드용 `6.0.3` TypeScript | [TypeScript 솔루션](solution/typescript/README.md) |
| HTTP | Markdown 뷰어 아무거나 | 없음 | [트랜스크립트](#run-the-lab) |

클라우드 리소스, 계정 또는 네트워크 액세스가 필요하지 않습니다. TypeScript
포트는 동일한 로컬 issuer를 사용해 핵심 계약을 실행합니다. 모든 Python 테스트를
반복하지는 않습니다. README를 참조하세요.

60~90분 정도 소요됩니다.

## 참여자 알아보기

| 참여자 | 식별자 | 역할 |
| --- | --- | --- |
| 기업 IdP | `https://idp.example.com` | 사용자를 로그인시키고 ID token 및 ID-JAG를 발급합니다. |
| MCP 인증 서버, 테넌트 1 | `https://auth.example.com/tenant1` | 두 MCP 서버 모두에 사용할 access token을 발급합니다. issuer에는 경로가 포함됩니다. |
| MCP 인증 서버, 테넌트 2 | `https://auth.example.com/tenant2` | notes server를 이전할 때만 사용됩니다. |
| MCP server A | `https://mcp.example.com/notes` | Notes 도구: `list_my_notes`, `create_note`, `index_stats` |
| MCP server B | `https://mcp.example.com/reports` | Reports 도구: `nightly_summary` |
| 사용자 | `00u-alice` (finance), `00u-bob` (sales) | 기업 정책에 따라 finance는 읽기 및 쓰기, sales는 읽기 전용 권한을 받습니다. |

클라이언트는 `notes-desktop` (사용자가 로그인하는 데스크톱 앱),
`notes-agent` (기업 IdP가 보증하는 AI 에이전트)와 두 개의 서비스입니다.
사용자가 없는 서비스: `notes-indexer` 및 `nightly-report-bot`.

## access token을 얻는 세 가지 방법

### authorization code와 PKCE를 통한 사용자 위임

이것은 핵심 MCP 흐름입니다. Alice는 데스크톱 앱을 사용합니다. 앱은 PKCE challenge와 함께
브라우저를 MCP 인증 서버로 보냅니다.
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) 와 `resource`
매개변수 ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) 를 사용해
MCP server를 지정합니다. 반환되는 access token은 Alice에 관한 것이며 해당 서버 한 곳을 위한 것입니다.
서버를 위한 것입니다.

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
[단계별 추가 인증 흐름](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
을 실행하고, 이전에 요청한 권한과 challenge에서 지정한 권한의 합집합을
요청합니다. (SEP-2350). 다음을 참조하세요: [트랜스크립트 01](transcripts/01-user-delegation.md).

### client credentials 확장을 사용한 머신 간 통신

야간 작업에는 사용자가 없습니다. 서명된 클라이언트
assertion ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) 으로 자체 ID를 증명하고
합니다. 여기에는 `client_credentials` grant를 사용합니다. 브라우저도 동의 화면도 없습니다.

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

다음을 참조하세요: [트랜스크립트 02](transcripts/02-client-credentials.md). 여기에는
`notes-indexer`client secret으로 인증하는 두 번째 서비스도 나옵니다.

### 기업 관리형 인증

Alice는 이미 회사의 IdP를 통해 AI 에이전트에 로그인했으므로, 에이전트는
Alice의 ID token을 보유합니다. 에이전트는 IdP에 해당 ID token을
Identity Assertion JWT Authorization Grant ((ID-JAG)로 교환해 달라고 요청합니다.) token exchange
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))를 사용합니다. 그런 다음 에이전트는
ID-JAG를 JWT bearer grant와 함께 MCP 인증 서버에 제시합니다. Alice에게는 동의 화면이 표시되지 않으며, 에이전트가 할 수 있는 작업은 IdP의 정책에 따라 결정됩니다.
IdP의 정책에 따라 에이전트가 할 수 있는 작업이 결정됩니다.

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

다음을 참조하세요: [트랜스크립트 03](transcripts/03-enterprise-managed-authorization.md). 마지막
요청은 ID-JAG를 MCP server에 바로 보내며, MCP server는 이를 거부합니다.

## 각 토큰의 issuer와 audience 읽기

### ID-JAG 교환의 issuer와 audience

토큰 세 개, issuer 두 개, audience 세 개입니다. 각 토큰은 다음 홉에서만
유효합니다. 레이블은 픽스처의 실제 claim 값이며, 테스트에서
실제 전송된 토큰의 값과 비교합니다.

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

- 해당 **ID token**'의 audience는 SSO 클라이언트 (`notes-agent-sso`)입니다. 이 토큰은
  Alice가 에이전트에 로그인했음을 증명합니다. 다른 곳에서는 쓸 수 없습니다.
- 해당 **ID-JAG**'의 audience는 MCP 인증 서버의 issuer입니다. EMA
  명세에서는 token exchange의 `audience` "**MUST** 값이 Resource Authorization Server의 issuer
  식별자여야 한다고 명시하며, `resource`가 설정된 경우
  "**MUST** 값은 MCP Server의 Resource Identifier여야 합니다.
  ([EMA 섹션 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- 해당 **access token**'의 audience는 MCP server입니다. 인증 서버는 이를
  "**MUST**" ID-JAG의 `resource` claim
  으로 식별되는 MCP Server로만 제한해야 합니다. (EMA 섹션 5.1).

MCP server는 자체 인증 서버에서 발급한 `at+jwt` 토큰만
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) 받으며, audience는 해당 서버 자체여야 합니다. 따라서 Alice가 두 토큰 모두의 subject이더라도
ID-JAG를 절대 받아들이지 않습니다.
Alice가 두 토큰 모두의 subject이더라도 ID-JAG는 받아들이지 않습니다.

### client credentials 계약의 issuer와 audience

M2M에서는 클라이언트가 자체 assertion을 발급하며, 사용자란 존재하지 않습니다.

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

client credentials 확장에서는 assertion의 `iss` 및 `sub` 이 다음과 같아야 합니다:
client ID, 그리고 그 `aud` 값은 인증 서버의 issuer 식별자여야 합니다. 해당 값을
유일한 값으로 사용하며, token endpoint URL은 사용하지 않습니다.
([OAuth Client Credentials](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
픽스처는 token endpoint를 대상으로 지정한 assertion을 거부하며,
재사용된 assertion도 거부합니다.

### 실습에 나오는 모든 토큰

| 토큰 | Issuer (`iss`) | Subject (`sub`) | Audience (`aud`) | 대상 | 검증 주체 |
| --- | --- | --- | --- | --- | --- |
| 사용자 위임 access token | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, 다음을 통해: `notes-desktop` | MCP server A |
| 클라이언트 assertion | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | 없음. 클라이언트의 ID를 증명합니다. | MCP 인증 서버 |
| client credentials access token | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | 서비스 자체 | MCP server B |
| ID token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | 에이전트에 로그인하는 Alice | 에이전트 |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, 다음을 통해: `notes-agent` | MCP 인증 서버 |
| EMA access token | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, 다음을 통해: `notes-agent` | MCP server A |

server B용 토큰은 server A에서 거부됩니다. audience에 두 서버가 모두 포함된 토큰, 테넌트 2에서 발급된 토큰, 루트 issuer를 지정한 토큰
도 마찬가지입니다.
`https://auth.example.com`그리고 만료된 토큰도 거부됩니다. 각각
`401 invalid_token`.

## 서비스 ID와 사용자 위임 비교

두 확장 모두 브라우저를 생략하므로 혼동하기 쉽습니다. 차이는
토큰이 누구에 관한 것인가입니다. 여기서 `notes-indexer` 는 client credentials를 사용하고,
`notes-agent` 는 동일한 notes server에 EMA를 사용합니다.

| 질문 | Client credentials (서비스 ID) | 기업 관리형 인증 (사용자 위임) |
| --- | --- | --- |
| 확장 | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| 누가 시작하는가 | 사용자가 없는 예약 작업 | 로그인한 AI 에이전트를 통한 Alice |
| 호출자를 누가 보증하는가 | secret 또는 서명된 assertion을 사용하는 클라이언트 자체 | Alice에 관한 ID-JAG를 사용하는 기업 IdP |
| MCP 인증 서버의 grant | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| 브라우저 리디렉션 | 없음 | 없음. 에이전트는 MCP 인증 서버의 authorization endpoint를 방문하지 않습니다. |
| Access token `sub` | `notes-indexer`, 클라이언트가 | `00u-alice`, 사용자가 |
| Access token `client_id` | `notes-indexer` | `notes-agent` |
| Access token `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| 누가 scope를 제한하는가 | 해당 클라이언트에 허용된 인증 서버의 범위 (`notes:read`) | 사용자 그룹에 대한 IdP 정책, 그다음 인증 서버 |
| `list_my_notes` (사용자를 대신해 작동) | 403 `user_delegation_required` | 200, 다음을 대신해 작동 `00u-alice` |
| `index_stats` (서비스 도구) | 200, 사용자 없음: 서비스가 자체적으로 작동 | 200, 대신하여 작동 `00u-alice` |
| 리프레시 토큰 | 없음. 동일한 자격 증명으로 새 토큰을 요청합니다. | 없음. IdP에서 새 ID-JAG를 가져옵니다. |

클라이언트 자격 증명 토큰에는 `sub` 와 같은 `client_id`이 있습니다. notes 서버는
이를 "사용자 없음"으로 처리하고 사용자를 대신해 작동하는 도구를 거부합니다. 이는 서버
정책이지 확장의 규칙은 아닙니다. 서버는 서비스가 어떤
도구를 호출할 수 있는지 결정합니다. 우연히 사용자의 subject와 일치하는 클라이언트 ID가 해당 사용자로 작동하게 해서는 안 됩니다. 이 실습의 인증 서버는 그러한 클라이언트의
등록을 거부합니다.
등록을 거부합니다.

EMA에서도 정책은 동일하게 적용됩니다. Bob은 영업팀 소속이므로 IdP는 그에게
`notes:read` 만 허용합니다. `create_note` 을 요청하면 `notes:write`에이전트가 권한 상승을 시도하고, IdP는 여전히 읽기 전용이라고 응답하므로 에이전트는
대신
`403 insufficient_scope` 으로 중단하며 재시도하지 않습니다.

## 확장을 협상하고, 없으면 대체 동작을 사용하기

확장은 선택 사항입니다. "확장은 선택 사항이며 기본적으로 활성화되지 않습니다"
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
각 측은 지원하는 기능을 명시합니다.

- 클라이언트는 각 요청의
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`에 확장을 나열합니다.
  트랜스크립트에서는 이를 모든 `tools/call`.
- EMA의 경우 클라이언트는 MCP 인증 서버의 메타데이터에서
  `urn:ietf:params:oauth:grant-profile:id-jag` 를 확인하고
  `authorization_grant_profiles_supported` (EMA 섹션 6)에서, 그리고 IdP의
  메타데이터에서 `urn:ietf:params:oauth:token-type:id-jag` 를 확인합니다.
  `identity_chaining_requested_token_types_supported`.
- 클라이언트 자격 증명의 경우 인증 서버는 `client_credentials`
  에 나열합니다. `grant_types_supported`MCP 서버는 확장을
  기능에도 광고할 수 있으며, 확장 사양에서는 이를 선택 사항이지만 `server/discover` 권장한다고
  합니다.

한쪽이 확장을 지원하지 않을 때는 "지원하는 쪽이
핵심 프로토콜 동작으로 대체하거나, 확장이 필수인 경우 적절한 오류와 함께 요청을 거부해야 합니다"
적절한 오류와 함께 요청을 거부해야 합니다"
([우아한 성능 저하](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
이 실습에서는 두 가지 결과를 모두 테스트합니다.

| 상황 | 클라이언트 동작 | 액세스 허용 |
| --- | --- | --- |
| 인증 서버가 ID-JAG 프로필을 광고하지 않고 에이전트에 대체 동작이 있는 경우 | 핵심 인증 코드 흐름을 사용합니다. IdP를 호출하지 않습니다. | 동일하게 `notes:read` 요청했을 범위 |
| 동일하지만 에이전트에 EMA가 필수인 경우 | 요청을 보내기 전에 `ExtensionUnavailable` 오류가 발생합니다. | 없음 |
| 인증 서버가 `client_credentials` | 오류가 발생합니다. `ExtensionUnavailable`. 자격 증명은 전송되지 않습니다. | 없음 |
| MCP 서버가 클라이언트 자격 증명 확장을 광고하지 않는 경우 | 계속 작동합니다. 결정하는 것은 인증 서버 메타데이터입니다. | `reports:read` 만 |

대체 동작을 사용한다고 해서 더 많은 범위를 요청하는 것은 아닙니다. 대체 동작을 사용하는 클라이언트는
확장이 허용했을 수 있는 범위가 아니라 MCP 서버가 지정한 범위를 요청합니다. 다음을 참조하세요.
[트랜스크립트 04](transcripts/04-extension-not-advertised.md).

## 경로가 있는 발급자의 메타데이터 찾기

테넌트 1의 발급자 URL에는 경로가 있습니다. `https://auth.example.com/tenant1`. well-known
이름을 이러한 URL에 넣는 `/.well-known/` 방법은 두 가지입니다.

- **경로 삽입** 호스트와 경로 사이에 well-known 이름을 넣습니다.
- **경로 추가** 경로 뒤에 well-known 이름을 덧붙입니다.

경로 구성 요소가 있는 발급자 URL의 경우, "클라이언트는 <strong>반드시</strong> 다음 우선순위에 따라 엔드포인트를
시도해야 합니다"
([인증 서버 검색](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. 경로 삽입을 사용하는 OAuth 2.0 인증 서버 메타데이터:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. 경로 삽입을 사용하는 OpenID Connect 검색:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. 경로 추가를 사용하는 OpenID Connect 검색:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

IdP처럼 경로가 없는 발급자의 경우 클라이언트는
`/.well-known/oauth-authorization-server` 를 시도한 다음
`/.well-known/openid-configuration` 루트에서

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

픽스처는 테넌트 1의 메타데이터를 세 URL 중 어느 곳에서든 제공할 수 있습니다. 또한 호스트 루트에 발급자를
라고 지정하는 미끼 메타데이터도 제공합니다. `https://auth.example.com`
범위를 제안합니다. 클라이언트는 첫 번째 `notes:admin` 에서 검색이 성공하면 중단하며 `200`루트 URL을 요청하지 않습니다. 또한
가 정확히 `issuer` 확인 대상 발급자와 일치하지 않는 문서는 거부합니다. 사양은 발급자가 서로 다르면
"클라이언트는
해서는 안 됩니다 **메타데이터를 사용"해야 한다고 규정합니다. MCP Python SDK도 동일한** 목록을 구성하며 테스트에서 두 목록을 비교합니다. 다음을 참조하세요.
트랜스크립트 05
[, 여기서는 처음 두](transcripts/05-pathful-issuer-discovery.md)URL이 반환됩니다
을 반환합니다. `404`.

## 리프레시 토큰을 당연하게 여기지 않기

의 [리프레시 토큰 규칙](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) 은 클라이언트에 권한을 부여할 뿐, 발급을 보장하지 않습니다. 클라이언트는 "**할 수 있습니다** 을
`offline_access` 매개변수에 추가할 `scope` 수 있습니다. 인증 서버가
에 이를 나열하는 경우에 한합니다. `scopes_supported`그리고 클라이언트는 "**해서는 안 됩니다** 리프레시 토큰이 발급될 것이라고
가정해서는 안 됩니다. AS는 재량권을 유지합니다." MCP 서버는 "**해서는 안 됩니다**" 을
`offline_access` 보호된 리소스 메타데이터에 나열합니다.

테넌트 1은 `offline_access` 과 `refresh_token` 권한 부여를 나열하지만, 이
시나리오에서는 토큰 발급을 거부합니다. 대신 `notes:read` 을 부여하고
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

클라이언트는 추가 범위로 재시도하지 않으며, 보유하지도 않은 리프레시 토큰으로 리프레시
요청을 보내지도 않습니다. 액세스 토큰이 만료되면 처음 요청한 범위만 정확히 지정해 다시 권한을 부여받습니다. 다음을 참조하세요.
트랜스크립트 06
[트랜스크립트 06](transcripts/06-refresh-token-declined.md).

실습 전체에서 다음 두 가지 관련 규칙이 적용됩니다.

- 리프레시로 범위가 넓어지지는 않습니다. 원래 승인된 범위보다 더 많은 범위를 요청하는 리프레시 요청은
  거부됩니다. `invalid_scope`
  ([RFC 6749 섹션 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  리프레시 토큰은 다른 리소스로 옮길 수 없으며, 순환된 각 리프레시 토큰은 한 번만 사용할 수 있습니다. 범위를 늘리려면 언제나 사용자에게 다시 요청해야 합니다.
  범위를 늘리려면 언제나 사용자에게 다시 요청해야 합니다.
- EMA 액세스 토큰에는 리프레시 토큰이 없습니다. 인증 서버는 ID-JAG에 대해 "리프레시 토큰을 반환하지
  않는 것이 좋습니다". 액세스 토큰이 만료되면 클라이언트는 새
  ID-JAG를 받습니다.
  ([ID-JAG 섹션 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## 서로 다른 세 발급자 확인하기

"발급자"는 서로 다른 세 가지 검사에서 등장하며, 각 검사는 서로 다른
공격을 차단합니다.

| 검사 | 비교 대상 | 기준 | 규칙 | 불일치 시 |
| --- | --- | --- | --- | --- |
| 메타데이터 발급자 | `issuer` 메타데이터 문서의 | URL을 구성할 때 사용한 발급자 | [RFC 8414 섹션 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | 메타데이터를 사용하지 않음 |
| 인증 응답 발급자 | `iss` 앱으로 돌아오는 리디렉션의 | 사용자를 보낸 발급자 | [RFC 9207 섹션 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 코드를 교환하지 않고 오류도 표시하지 않음 |
| 액세스 토큰 발급자 | `iss` 토큰의 claim | MCP 서버 자체의 인증 서버 | [RFC 9068 섹션 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

두 번째 검사는 혼동 공격을 차단합니다. 이 공격에서는 악의적인 인증 서버가
앱을 속여 다른 서버의 코드를 자기 서버로 보내게 합니다. MCP 클라이언트는 "<strong>반드시</strong>
RFC 9207 섹션 2.4의 유효성 검사를 적용한 뒤
어떤 토큰 엔드포인트로든 인증 코드를 전송해야 합니다". 비교는 대소문자 변환이나
끝 슬래시 정규화 없이 단순 문자열 비교로 수행합니다.
([인증 응답 유효성 검사](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` 응답에 있음 | 클라이언트 동작 |
| --- | --- | --- |
| `true` | 있음 | 기록된 발급자와 비교 |
| `true` | 없음 | 응답 거부 |
| `false` 있거나 없음 | 있음 | 기록된 발급자와 비교 |
| `false` 있거나 없음 | 없음 | 계속 진행 |

실습 테스트는 MCP Python SDK의 표에 있는 모든 행을 검사하며,
`validate_authorization_response_iss`불일치가 있으면 토큰 요청 전에
클라이언트가 중단되는지 확인합니다. 다음의 TypeScript 예제
[MCP 보안](../../02-Security/samples/cimd-dcr-auth/README.md) 도 동일한
검사를 포함합니다.
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
"발급자가 일치하지 않으면 토큰 교환 전에 중단해야 합니다."

> [!WARNING]
> 토큰의 subject만으로는 발급자를 알 수 없습니다. ID-JAG와 액세스
> 토큰은 모두 `00u-alice`에 관한 것입니다. 항상 `iss`, `aud`와 `typ`
> 를 함께 확인하고, 구성한 발급자만 신뢰하세요.

## 인증 서버마다 한 번씩 등록하기

모든 선택 사항을 지원하는 클라이언트는 "**하는 것이 좋습니다**" 다음 순서로 등록합니다.
([클라이언트 등록](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. 해당 인증 서버에 미리 등록된 클라이언트 정보.
2. Client ID Metadata Document (CIMD)(인증 서버에서
   `client_id_metadata_document_supported`.
3. 동적 클라이언트 등록 (DCR)을 설정한 경우) 이는 더 이상 권장되지 않으며
   하위 호환성을 위해 유지됩니다.
4. 사용자에게 요청합니다.

자격 증명은 이를 발급한 인증 서버에 속합니다. 클라이언트는
"<strong>반드시</strong> 해당 자격 증명을 발급한 특정 인증 서버와 연결해야 합니다.
인증 서버의 `issuer` 식별자를 키로 사용하며,
"**해서는 안 됩니다** 다른 인증 서버의 클라이언트 자격 증명을 재사용"해서는 안 됩니다.
(같은 페이지의 인증 서버 바인딩).

에서 [트랜스크립트 07](transcripts/07-client-registration.md)notes 서버가
테넌트 1에서 테넌트 2로 이동합니다. 데스크톱 클라이언트 세 개가 테넌트 1에서 발급한 `notes-desktop`,
자격 증명을 보유하고 있으므로, 어느 클라이언트도 이를 테넌트 2에 보내지 않습니다.

- CIMD 클라이언트는 HTTPS 클라이언트 ID를 사용합니다. 이 ID는 CIMD를 지원하는 모든 인증 서버에서 작동합니다. 등록 엔드포인트를 호출하지 않습니다.
  등록 엔드포인트를 호출하지 않습니다.
- 를 생략한 DCR 클라이언트는 `application_type` 거부됩니다. OIDC에서
  이를 `web` 로 취급하며, `web` 앱은 루프백 리디렉션 URI를 사용할 수 없습니다. DCR
  클라이언트는 "<strong>반드시</strong> 적절한 `application_type`".
- 을 지정해야 합니다. 를 전송하는 DCR 클라이언트는 `application_type: "native"` 성공하고,
  새 클라이언트 ID를 테넌트 2의 발급자에 연결해 저장합니다.

DCR로도 서비스 ID를 만들 수 없습니다. 이
실습의 인증 서버는 `authorization_code` 및
`refresh_token` 권한 부여를 사용하는 공개 클라이언트만 등록하며, CIMD 문서로는 자체적으로 서비스 ID를 부여할 수 없습니다.
`client_credentials`.

## 서버가 확인할 수 있는 요청 메타데이터 보내기

트랜스크립트의 모든 MCP 요청에는 `Mcp-Method` 와 `Mcp-Name`
헤더가 JSON-RPC 본문과 함께 포함됩니다.
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
픽스처 MCP 서버는 토큰을 확인한 다음, 헤더와 본문이 서로 일치하지 않는 요청을 HTTP
및 JSON-RPC 오류 `400` 로 거부합니다. 이는 `-32020`도구를 실행하기 전에 이루어집니다.
클라이언트는
마다 프로토콜 버전과 클라이언트 정보도 `_meta` 에 포함해 전송합니다.
요청마다 전송합니다. 세션에 이러한 정보가 저장되지 않기 때문입니다.

## 실습 실행하기

을 따라 [Python 솔루션](solution/python/README.md) 설정한 다음,
에서 데모를 실행합니다. `solution/python`:

```powershell
python -W error demo.py
```

데모는 8가지 시나리오를 실행하고 JSON 보고서 하나를 출력합니다. 저장소에 포함된 HTTP
트랜스크립트에는 동일한 요청이 실제 전송 형태로 표시됩니다.

| 트랜스크립트 | 확인할 내용 |
| --- | --- |
| [01 사용자 위임](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` 리디렉션의 `notes:read notes:write` |
| [로 권한 상승](transcripts/02-client-credentials.md) | 02 클라이언트 자격 증명 `sub` 클라이언트 assertion, `client_id`, `403 user_delegation_required` |
| [은 다음과 같음](transcripts/03-enterprise-managed-authorization.md) | 03 엔터프라이즈 관리형 권한 부여 `audience`토큰 교환 |
| [, JWT bearer grant, MCP 서버에서 ID-JAG 거부](transcripts/04-extension-not-advertised.md) | 04 확장이 광고되지 않음 |
| [IdP 요청 없이 인증 코드 흐름으로 대체](transcripts/05-pathful-issuer-discovery.md) | 05 경로가 있는 발급자 검색 `404` 두 개의 응답, 이어 세 번째 URL에서 메타데이터 |
| [06 새로 고침 토큰 거부](transcripts/06-refresh-token-declined.md) | `offline_access` 요청됨, `notes:read` 부여됨, 재인증 |
| [07 클라이언트 등록](transcripts/07-client-registration.md) | CIMD, 거부된 DCR 요청, 그다음 `application_type` `native` |

### 예상 출력

보고서는 여기서 축약했습니다. 일부 키는 생략했으며 표시된 모든 값은
데모와 정확히 일치합니다. 테스트는 이 블록을 다음과 비교합니다 `demo.py`.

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

에서 `solution/python`, 실행합니다:

```powershell
python -W error -m pytest -q
```

테스트 33개가 통과할 것으로 예상됩니다. 모든 테스트는 요청 로그를 읽는 감사로 끝납니다.
로그를 확인하고 발급되거나 수락된 각 토큰을 검증한 다음, 다음에서 가져온
제한과 대조합니다. 각 MCP 서버가 정의한 범위, 각 서비스의 허용 범위, 각
그룹의 IdP 정책입니다. 새로 고침 토큰도 해당 토큰이 발급된 권한 부여와
대조하여 확인합니다. 따라서 어떤 흐름이 조용히 액세스를 확대해도 테스트가 통과할 수 없으며,
메타 테스트는 감사가 각 확대 유형을 포착하는지 입증합니다.

| 기준 | 테스트 |
| --- | --- |
| ID-JAG 교환 다이어그램의 발급자와 대상이 실제 토큰과 일치 | `test_c1_id_jag_exchange_issuers_and_audiences` |
| 클라이언트 자격 증명 계약 다이어그램의 발급자와 대상이 실제 토큰과 일치 | `test_c1_client_credentials_contract_issuers_and_audiences` |
| 서비스 ID와 사용자 위임 표가 픽스처와 일치 | `test_c2_service_identity_versus_user_delegation_table` |
| 소켓을 비활성화한 로컬 메타데이터만 사용 | `test_c3_all_metadata_comes_from_local_fixtures` |
| 경로가 포함된 발급자: SEP-2351 순서에 따라 삽입한 다음 추가 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| 권한 부여 서버가 새로 고침 토큰을 거부하면 클라이언트는 동일한 범위로 재인증 | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| PKCE를 사용하는 사용자 위임 및 `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| 서로 다른 대상 세 개, MCP 서버는 ID-JAG를 절대 수락하지 않음 | `test_c1_id_jag_exchange_issuers_and_audiences` |
| 대상이 잘못된 토큰 거부 | `test_wrong_audience_token_rejected` |
| EMA가 광고되지 않았을 때의 대체 동작 | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| 클라이언트 자격 증명 미지원 | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` 불일치는 토큰 요청 전에 거부됨 | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| 서로 구별되는 발급자 확인 세 가지 | `test_three_issuer_checks_are_distinct` |
| 새로 고침으로 범위가 확대되지 않음 | `test_refresh_never_broadens_scope` |
| EMA는 새 ID-JAG로 갱신하며 새로 고침 토큰은 사용하지 않음 | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| 권한 부여 서버는 잘못된 ID-JAG를 거부함: 잘못된 `aud`, `resource`, `client_id`, `typ`, 서명 키, 만료, 주체 없음 또는 ID-JAG 범위를 초과하는 범위 | `test_as_rejects_id_jag_claim_violations` |
| IdP는 토큰 교환 시 그룹 정책과 대상 규칙을 적용 | `test_idp_enforces_policy_on_token_exchange` |
| 클라이언트 자격 증명은 각 서비스의 허용 범위 내에 머묾 | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| 두 토큰 엔드포인트 모두 여러 클라이언트 인증 방식을 HTTP 400으로 거부 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` 및 `Mcp-Name` 본문과 일치해야 함 | `test_mcp_request_headers_must_match_body` |
| 발급자를 키로 사용하는 자격 증명 | `test_credentials_keyed_by_issuer_after_server_moves` |
| 등록 순서, CIMD 및 DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK 공급자가 픽스처에서 작동 | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| 감사가 범위 확대를 포착 | `test_audit_detects_each_kind_of_broadening` |
| 트랜스크립트와 이 README가 픽스처와 일치 | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

이 [TypeScript 포트](solution/typescript/README.md) 를 사용해 테스트를 실행합니다. 다음에서
동일한 감사를 수행합니다. 다음에서 `solution/typescript`, 실행 `npm ci`, `npm run build`, 그리고
`npm test`을 수행합니다. 여기에는 대상 세 개, 대상이 잘못된 경우의 거부,
대체 동작과 그에 따른 정상적인 실패, RFC 9207 `iss` 불일치, 거부된
새로 고침 토큰, 경로가 포함된 검색, 발급자를 키로 사용하는 자격 증명이 포함됩니다.

## 실제 테넌트에서 시도하기

실제 ID 공급자를 대상으로 실습을 반복하려면 먼저 게시된
메타데이터를 확인하세요. 다음 항목을 찾으세요. `authorization_grant_profiles_supported` MCP의
권한 부여 서버에서, 그리고 `identity_chaining_requested_token_types_supported`
IdP에서 확인하세요. 둘 중 하나라도 없으면 공급자는 EMA를 지원하지 않으므로
클라이언트는 트랜스크립트 04와 같이 대체 동작을 해야 합니다. 그런 다음 디코딩된 토큰을
의 표와 [실습의 모든 토큰](#every-token-in-the-lab).

> [!NOTE]
> 이 실습은 Microsoft Entra ID, Okta 또는 다른 어떤 호스팅 IdP에서도 실행되지 않았습니다.
> 특정 공급자가 ID-JAG를 발급하는지, 그리고 어떤 클레임과 함께 발급하는지는
> **검증되지 않음** 입니다. 실제 테넌트를 사용한 사용자 위임 설정이 작동하는 사례는 [Entra ID 강의](../mcp-security-entra/README.md)
> 에서 확인할 수 있습니다.

## 이 실습에서 확인하지 않는 사항

다음 항목은 테스트 실행 범위 밖이며, 각각에 **검증되지 않음**:

- 표시가 되어 있습니다.
- Microsoft Entra ID와 Okta를 포함한 실제 ID 공급자의 동작.
- 실제 네트워킹과 TLS. 모든 요청은 프로세스 내 함수 호출입니다.
  TypeScript 포트에서 반복하지 않은 Python 실습의 일부 항목(예:
- SDK 공급자 테스트와 CIMD 및 DCR 등록). README에 해당 항목이 나와 있습니다.
- 이 README의 Markdown 린트와 Mermaid 렌더링. `tools/call` 전체 MCP 서버 적합성. 픽스처 서버는
  만 응답합니다. `server/discover` 그 기능 객체는
  결과에 포함될 객체와 같지만, `server/discover` 메서드는 제공하지 않습니다.
- 토큰 교환 주체로서의 SAML 어설션 또는 IdP 새로 고침 토큰.
- 프로덕션 키 관리. 픽스처는 시작 시 임시 키를 생성합니다.

## 다른 강의와의 관계

- [MCP 보안](../../02-Security/README.md) 에서는 MCP용 OAuth를 소개하고
  TypeScript CIMD 및 DCR 샘플을 제공합니다.
- [Entra ID](../mcp-security-entra/README.md) 는 사용자 위임을 위해 일반적인 Entra 액세스
  토큰을 발급합니다. ID-JAG 교환은 다루지 않습니다.
- [OAuth 2.0 데모](../mcp-oauth2-demo/README.md) 에서는 Spring 권한 부여
  서버를 실행합니다 `client_credentials`. 이 데모는 클라이언트 자격 증명
  확장 기능의 계약(예: 클라이언트 어설션 대상)이 정립되기 전에 작성되었습니다.

## 출처 정보

아래 게시된 페이지를 기준으로 2026-12-03에 확인했습니다. 두 권한 부여
확장 기능은 <strong>안정</strong> 상태로
[확장 기능 개요](https://modelcontextprotocol.io/extensions/overview).

### 에 나열되어 있습니다.

| 규범적 출처 | 주제 | 출처 |
| --- | --- | --- |
| 상태 `audience` EMA: 토큰 교환 `resource` (및)액세스 토큰 대상 (MUST), 다음을 통한 검색 `authorization_grant_profiles_supported` | [EMA 개요](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA 사양 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) 섹션 4, 5.1, 6 | SEP-990, 안정 |
| ID-JAG 형식, `typ` `oauth-id-jag+jwt`, 새로 고침 토큰 없음 (SHOULD NOT), IdP 메타데이터 | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) 섹션 4.4.1, 4.4.3, 7 | IETF 인터넷 초안 |
| 클라이언트 자격 증명: 어설션 `iss`, `sub`, 및 `aud` (발급자만), 클라이언트 기능은 `_meta`에, 서버 광고는 선택 사항 | [OAuth 클라이언트 자격 증명](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [사양 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, 안정 |
| 확장 기능은 선택 사항이며, 지원되지 않으면 대체하거나 거부 | [확장 기능 개요](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | 현재 |
| 경로가 포함된 발급자 검색 순서 (MUST), 메타데이터의 정확한 발급자 (MUST) | [권한 부여 서버 검색](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (MAY), 새로 고침 토큰이 있다고 가정하지 않음 (MUST NOT), 리소스 메타데이터에 포함되지 않음 (SHOULD NOT) | [새로 고침 토큰](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| 스텝업 요청은 범위의 합집합을 요청 | [스텝업 권한 부여 흐름](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| 권한 부여 응답 `iss` 검증 (MUST), 정규화하지 않음 (MUST NOT) | [권한 부여 응답 검증](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| 등록 순서 (SHOULD), `application_type` (MUST), 발급자를 키로 사용하는 자격 증명 (MUST) | [클라이언트 등록](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR은 사용 중단됨 |
| 새로 고침으로 범위 확대 불가 | [RFC 6749 섹션 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| 메타데이터 URL과 발급자가 일치 | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) 섹션 3.1 및 3.3 | RFC |
| 액세스 토큰 `typ` `at+jwt` 및 `iss` 및 `aud` 확인 | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) 섹션 4 | RFC |
| 토큰 교환, JWT bearer 권한 부여 유형 및 클라이언트 어설션, PKCE, 리소스 지시자, 보호된 리소스 메타데이터 | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### 사양이 아닌 실습 관행

- 이 `user_delegation_required` 오류와 서비스 토큰으로 사용자 도구를 호출할 수 없다는 규칙은
  이 실습 서버의 정책입니다.
- IdP의 그룹 정책, 서비스별 범위 허용량, 그리고
  를 제외하기로 한 권한 부여 서버의 결정은 `offline_access` 모두 픽스처 설정입니다.
- 새로 고침 토큰이 거부된 후 동일한 범위로 재인증하는 것은 안전한
  관행이며 위의 MUST NOT에서 비롯됩니다. 사양은 클라이언트가 이후에
  무엇을 해야 하는지 규정하지 않습니다.
- 사용자 주체와 일치하는 클라이언트 ID 거부, 재사용된 어설션 거부,
  어설션 수명을 300초로 제한하는 것은 보안 강화
  선택 사항입니다.
- `X-Fixture-User` 은 브라우저 세션을 대신합니다. 실제 권한 부여 서버는
  쿠키와 로그인 페이지를 사용합니다.

다음으로 돌아가기: [고급 주제](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->