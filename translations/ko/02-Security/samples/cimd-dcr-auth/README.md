# CIMD 인증 샘플

이 강의는 [MCP 사양 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**선택적 고급 실습. 예상 소요 시간:** 60~120분(설정,
다운로드, 공급자 구성 및 클라우드 프로비저닝 시간 제외). 먼저
[보안 강의](../../README.md), [기본 인증](../../../03-GettingStarted/11-simple-auth/README.md),
및 [OAuth 강의](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) 를 완료하세요.
이 실습에는 호환되는 외부 인증 공급자와 공개
HTTPS 엔드포인트가 필요합니다. 로컬 테스트에는 필요하지 않습니다.
의 [고급 용어](../../README.md#terms-for-the-advanced-references)
에서는 JWT, PKCE 및 관련 인증 개념을 정의합니다.

이 TypeScript 샘플은 OAuth 클라이언트가 보호된 MCP 서버에 액세스하기 전에 ID를
얻는 두 가지 방법을 비교합니다.

- **클라이언트 ID 메타데이터 문서 (CIMD)** 에서는 안정적인 HTTPS URL을
  `client_id`로 사용합니다. 이는 클라이언트와 기존 관계가 없는 인증
  서버에 권장되는 메커니즘입니다.
- **동적 클라이언트 등록 (DCR)** 은 인증 서버에
  런타임에 불투명한 클라이언트 ID를 발급하도록 요청합니다. MCP는 `2026-07-28` 하위 호환성을 위해서만 DCR을
  유지합니다.

이 샘플은 안정적인 MCP TypeScript SDK v2와 상태 비저장
MCP `2026-07-28` 요청 모델을 사용합니다. Auth0와 같은 외부 OAuth 2.1/OpenID
Connect 인증 서버를 대상으로 설계되었습니다. MCP 서버는 리소스
서버입니다. 액세스 토큰을 검증하지만 사용자를 인증하거나 토큰을 발급하지
않습니다.

**대상:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript 서버/클라이언트/코어 **2.4.0**, Node 어댑터 **2.1.2**, 및 Express
어댑터 **2.0.2**. 서버는 레거시 트래픽을 거부합니다. 테스트 클라이언트는 자동 레거시 대체 기능을 활성화하는 대신
버전을 고정합니다. 다음을 따르세요:
[인증 요구 사항](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
및 [보안 모범 사례](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## 학습 목표

이 샘플을 완료하면 다음을 할 수 있습니다.

- 새 MCP 클라이언트에 DCR보다 CIMD가 권장되는 이유를 설명합니다.
- 공개 네이티브 클라이언트용으로 유효한 CIMD 문서를 게시합니다.
- OAuth 검색 및 JWT 검증을 위해 MCP 리소스 서버를 구성합니다.
- 동일한 MCP 서버 및 인증 서버에서 CIMD와 DCR을 시험합니다.
- MCP 도구 내에서 OAuth 범위를 적용합니다.
- 클라이언트, 리소스 서버 및 인증 서버에 각각 어떤 책임이 있는지
  파악합니다.

## 아키텍처

```mermaid
flowchart LR
    Client[MCP Inspector or client]
    CIMD[HTTPS client metadata document]
    AS[OAuth authorization server]
    MCP[MCP resource server]

    Client -->|CIMD: URL client_id| AS
    AS -->|fetch and validate| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|access token| Client
    Client -->|Bearer token and MCP request| MCP
    MCP -->|discover keys and validate token| AS
```

인증 서버가 등록 메커니즘을 선택하고 검증합니다.
MCP 서버는 검증된 결과 `client_id` 클레임만 확인합니다. 경로가 있는 HTTPS URL
은 CIMD 식별자 형식이지만, 공급자가 메타데이터 문서를 검증했다는 뜻은 아닙니다.
불투명 ID만으로 DCR을 입증할 수는 없습니다. 사전 등록된 클라이언트도 불투명 ID를 사용할 수 있기 때문입니다. 선택적
설정은
`DCR_CLIENT_ID_PREFIX` 공급자별 데모 힌트를 제공합니다.

## 등록 우선순위

모든 메커니즘을 지원하는 MCP 클라이언트는 다음 순서를 따라야 합니다.

1. 사전 등록된 클라이언트 정보를 이미 사용할 수 있으면 이를 사용합니다.
2. 인증 서버가
   `client_id_metadata_document_supported: true`.
3. 를 광고하는 경우 CIMD를 사용합니다.
   `registration_endpoint`.
4. 서버가
   를 광고하는 경우에만 DCR을 대체 수단으로 사용합니다.

## 위 방법을 사용할 수 없다면 사용자에게 사전 등록된 클라이언트 정보를 요청합니다.

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## 프로젝트 구성

- Node.js **26.14.0 LTS** 이상. 스크립트는 `--env-file` 및 `--import`.
- OAuth 2.1/OpenID Connect 인증 서버가 다음을 지원해야 합니다.
  - S256 PKCE를 사용하는 인증 코드 흐름.
  - OAuth 보호 리소스 메타데이터 및 리소스 표시자.
  - JWT 액세스 토큰 및 JWKS 엔드포인트.
  - CIMD. 레거시 대체 동작을 비교하려면 DCR도 지원해야 합니다.
- MCP Inspector **2.18.0** 또는 명시적으로 최신 MCP를 지원하는 다른 `2026-07-28` 클라이언트.
- CIMD 문서를 위한 공개 HTTPS URL. 실습에서는 개발용 터널을 사용할 수
  있지만, 프로덕션에서는 안정적인 도메인을 사용하세요.

## 설치 및 테스트

저장소 루트에서 샘플 디렉터리로 이동합니다.

```bash
cd 02-Security/samples/cimd-dcr-auth
```

PowerShell에서는 `cd 02-Security\samples\cimd-dcr-auth` 대신 사용합니다. 그런 다음 실행합니다.

```bash
npm ci
npm run build
npm test
```

테스트는 임시 로컬 서명 키, 루프백 테스트 발급자, 그리고
에서 사용하는 동일한 HTTP 애플리케이션과 JWT 검증기를 사용합니다. `npm start`인증 서버 계정은 필요하지
않습니다. 성공적으로 실행되면 실패한 테스트 없이 종료됩니다.
테스트 범위:

- CIMD 문서 형식 및 URL 제약 조건.
- URL 및 불투명 클라이언트 ID의 올바른 분류.
- DCR 요청 및 응답 처리.
- 안전하지 않은 비루프백 DCR 엔드포인트 거부.
- JWT 서명, 발급자, 대상, 만료, 클라이언트 ID 및 범위 검증.
- 실제 HTTP를 통한 검색 및 두 도구의 호출. 핸드셰이크나 세션 헤더는 사용하지 않습니다.
- `resultType`캐시 비공개 힌트, 필수 HTTP 헤더 및 `-32022` 오류.
- Host/Origin 검사, Bearer 파싱, 토큰 거부 및 HTTP `403` 범위 단계적 상향.
- RFC 8707을 사용한 S256 인증 코드 교환 `resource` 및 발급자별 키
  공식 SDK 클라이언트의 자격 증명. 픽스처는 사용자 동의를 시뮬레이션합니다.
  대화형 브라우저나 실제 공급자 로그인 테스트는 아닙니다.
- RFC 9207 검사는 코드 교환 전에 수행하며, 지원이 `iss` 광고되지 않았더라도
  존재하는 `iss` 경우와 지원이 광고되었는데도 값이 누락된 경우를 확인합니다.
- 다른 인증 서버를 선택한 후 새로 등록합니다.

픽스처는 공개 CIMD URL을 가져오거나 프로덕션용 인증 서버를 구현하지
않습니다. 공개 HTTPS 문서 호스팅 및 공급자의 동의,
CIMD 검증, 새로 고침 토큰 정책, 대시보드 구성은 여전히
수동으로 확인해야 합니다.

### Inspector 통합

를 `INSPECTOR_CLI` 설치된 Inspector 또는 소스에서 빌드한 Inspector의 CLI 진입점 절대 경로로 설정한
후 실행합니다.

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

이 명령은 격리된 루프백 서비스를 시작하고 실제 Inspector를 실행하여
`--transport http --protocol-era modern --connect-timeout 15000`로
도구를 나열하고, 검증된 테스트 JWT로 두 도구를 호출한 뒤 모두 종료합니다.
저장된 OAuth 상태는 사용하지 않습니다.

## 인증 서버 구성

정확한 컨트롤 이름은 공급자마다 다릅니다. 다음 기능을 구성하세요.

1. 식별자가 MCP
   URL과 정확히 일치하는 API 또는 리소스 서버를 생성합니다. 여기에는 `/mcp`가 포함됩니다(예: `http://127.0.0.1:3001/mcp`.
2. RS256 액세스 토큰을 사용하고 `client_id` 또는 `azp` 클레임을 포함합니다.
3. 권한 또는 범위를 `tool:greet` 추가합니다.
4. 공개 네이티브 클라이언트에 S256 PKCE를 사용하는 인증 코드 흐름을 활성화합니다.
5. 클라이언트 ID 메타데이터 문서를 활성화합니다.
6. 비교를 위해서만 동적 클라이언트 등록을 활성화합니다.
7. 인증 서버 메타데이터에 다음이 광고되는지 확인합니다.
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` DCR이 활성화된 경우
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` 응답에 RFC 9207이
     포함된 경우 `iss`

### Auth0 예시

Auth0에서는 클라이언트 ID 메타데이터 문서 등록, OIDC 동적
애플리케이션 등록 및 리소스 매개변수 호환성을 활성화합니다. 식별자가 정확한 MCP URL인 API를 생성하고
권한을 추가합니다. `tool:greet` 실습 사용자가 해당 권한을 요청할 수 있도록 허용합니다.
공급자 대시보드와 기능 지원 여부는 시간이 지나면서 바뀝니다. 이 설정을

실습 이외의 용도로 사용하기 전에 공급자 문서를 확인하세요.
샘플 구성

## 예시에서

를 생성합니다. `.env` bash 호환 셸에서는 다음을 실행합니다.

```powershell
Copy-Item .env.example .env
```

다음 값을 설정합니다.

```bash
cp .env.example .env
```

중요한 세부 사항:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

는 다음과 정확히 일치해야 합니다.

- `AUTHORIZATION_SERVER_ISSUER` 검색된 `issuer` 인증 서버 메타데이터에서 후행 슬래시를 포함하여 확인하세요.
  는 액세스 토큰 대상과 일치해야 합니다.
- `MCP_SERVER_URL` 는 HTTPS를 사용하고, 루트가 아닌 경로를 포함해야 하며, 메타데이터 경로를 제공하는
- `CLIENT_METADATA_URL` 공개 URL이어야 합니다. 쿼리 문자열과 프래그먼트는 거부되므로 경로와
  는 동일하게 유지됩니다.
  는 쉼표로 구분된 허용 목록입니다. 기본값은 MCP `client_id` Inspector 루프백 콜백입니다.
- `OAUTH_REDIRECT_URIS` 는 선택 사항이며 공급자별 설정입니다. 공급자에 신뢰할 수 있는 DCR 접두사가
  없으면 비워 두세요.
- `DCR_CLIENT_ID_PREFIX` CIMD 문서 게시
  공개 HTTPS 원본을

## 로 전달하는 터널을 시작합니다.

를 `127.0.0.1:3001`.
에 해당 원본과 `CLIENT_METADATA_URL` 를 이어 붙인 값으로 설정한 다음 실행합니다. `/client-metadata.json`두 검색 문서를 모두 확인합니다.

```bash
npm run build
npm start
```

상태 엔드포인트는

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

를 반환하고, 메타데이터 엔드포인트는 `{"status":"ok"}`JSON을 반환합니다. 클라이언트 메타데이터의
와 보호 리소스 메타데이터의 리소스 식별자가 구성한 URL과 일치하는지 확인하세요. `client_id` 공개 HTTPS 메타데이터 URL에서 반환된
는 해당 URL과 바이트 단위로 완전히 동일해야 합니다. 인증 서버는 토큰을 발급하기 전에 문서와

해당 리디렉션 URI를 검증해야 합니다. `client_id` 샘플은 실습을 간소화하기 위해 동일한 프로세스에서 클라이언트 문서와 MCP 리소스 서버를 호스팅합니다.
프로덕션에서는 MCP 클라이언트가 리소스 서버와 별도로 CIMD 문서를 소유하고 호스팅합니다.
CIMD와 DCR 비교

> [!NOTE]
> MCP Inspector를 시작합니다.
> Streamable HTTP를 사용하고
> 에 연결합니다.

## Inspector 2.18.0에서

최신

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

프로토콜 모드를 사용하고 자동 `http://127.0.0.1:3001/mcp`.
레거시 대체 모드는 선택하지 마세요. 레지스트리에 2.18.0이 아직 게시되지 않았다면 **구버전 Inspector로 대체하지 말고** 공식 릴리스 소스
를 사용하세요.
[CIMD](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
권장

### 공개 (를 OAuth Client ID로 입력합니다.)

1. 공급자에게 필요한 ID 범위를 포함하여 `CLIENT_METADATA_URL` 를 요청합니다.
2. 로그인 및 동의를 완료합니다. `tool:greet` 를 호출합니다. 결과는
3. 를 보고합니다.
4. 를 `registration-info`와 함께 호출합니다. `mechanism: "cimd"`.
5. 이면 텍스트 결과는 `greet` 입니다. `{"name":"Ada"}`해당 범위가 없으면 서버가 대신 요청에 이의를 제기합니다. `tool:greet`DCR
   `Hello, Ada.` 호환성 대체 수단

### Inspector에 저장된 OAuth 상태를 지웁니다. (Inspector가 광고된)

1. 를 사용할 수 있도록 OAuth Client ID를 비워 둡니다.
2. 로그인 및 동의를 완료합니다.
   `registration_endpoint`.
3. 를 호출합니다.
4. 가 공급자가 생성한 ID와 `registration-info`.
5. 일치하면 도구는 `DCR_CLIENT_ID_PREFIX` 를 보고합니다. 그렇지 않으면 올바르게
   라고 보고합니다. `mechanism: "dcr"`등록 요청을 직접 시연할 수도 있습니다.
   `opaque-client-id`.

도우미는 반환된 클라이언트 ID를 출력하지만 클라이언트 비밀은 출력하지 않습니다.

```bash
npm run build
npm run register:dcr
```

반환된 비밀은 민감 정보로 취급하고 적절한 비밀 저장소에 보관하세요.
문제 해결

## 환경 변수 누락

- **를 확인합니다.:** 와 `.env` 를 비교하고 `.env.example` 서버를 다시 시작합니다. 도움을 요청할 때 토큰이나 비밀을 공유하지 마세요.
  발급자 또는 대상 불일치
- **구성된 발급자가 공급자 메타데이터와 정확히 일치하는지:** 후행 슬래시를 포함해 비교합니다. 토큰 대상은
  와
  정확히 일치해야 하며 `MCP_SERVER_URL`도 포함해야 합니다. `/mcp`.
- **범위 부족:** 공급자에게서 `tool:greet` 를 요청하고 새
  토큰을 발급받은 뒤 호출합니다. `greet`.
- **CIMD를 가져오지 못함:** 공개 HTTPS 메타데이터 URL이 공급자에서
  접근 가능하고 반환된 URL과 정확히 일치하는지 확인합니다. `client_id`.
  공급자 지원 및 동의 설정은 다를 수 있습니다.
- **Inspector 패키지를 사용할 수 없음:** 위에 링크된 공식 소스 릴리스를 사용하세요.
  로컬 테스트 모음은 Inspector를 필요로 하지 않습니다.

완료되면 Ctrl+C로 서버를 중지하고 개발용 터널도 중지합니다.

## 도구

| 도구 | 필수 범위 | 용도 |
| --- | --- | --- |
| `registration-info` | 검증된 클라이언트 | 클라이언트 ID 유형 보고 |
| `greet` | `tool:greet` | 도구별 권한 부여 시연 |

## 보안 참고 사항

- 인증 서버의 JWKS 엔드포인트를 통해 JWT 서명을 검증합니다.
- 발급자와 대상이 정확히 일치하도록 요구합니다.
- 만료 및 클라이언트 ID 클레임을 요구합니다.
- 다른 리소스를 대상으로 발급된 토큰은 절대 허용하지 않습니다.
- MCP 토큰을 다운스트림 API에 절대 전달하지 않습니다.
- DCR 자격 증명을 해당 자격 증명을 생성한 발급자에 연결해 둡니다.
- 토큰과 등록 정보를 발급자별로 구분하고, 인증
  서버를 변경할 때 다시 등록합니다. 코드를 교환하기 전에 리디렉션 전에 기록한 발급자와 존재하는 값이
  `iss` 정확히 일치하는지 비교합니다. 광고되지 않았더라도 확인해야 합니다.
  메타데이터에서 지원을 광고하는데 `iss` 값이 누락되면 거부합니다.
- CIMD 리디렉션 URI를 정확히 일치하도록 검증합니다.
- 권한 부여 서버가 CIMD URL을 가져올 때 SSRF 제어를 적용합니다.
- OAuth에 대해 확인된 주소 및 리디렉션 정책을 적용하고/CIMD 가져오기는 응답 크기와
  응답 크기를/시간 제한을 설정하며 네트워크 송신을 제한합니다. 이 로컬 실습에서는
  구성된 엔드포인트 스킴과 발급자 ID를 확인하지만, 임의의 공개 메타데이터에 대한 일반적인 SSRF
  정책을 다루지는 않습니다.
- 루프백 이외의 권한 부여 및 메타데이터 엔드포인트에는 HTTPS를 사용하세요
  개발 환경에서는.
- 공급자가 신뢰할 수 있는 식별자 규칙을 문서화하지 않았다면 불투명한 클라이언트 ID로 DCR을 추론하지 마세요.
  않습니다.

## 현재 와이어 동작

각 요청에는 예약된 프로토콜 버전, 클라이언트 정보 및 기능이 포함됩니다
의 `_meta`도 필요합니다. HTTP에서는 추가로 `MCP-Protocol-Version`, `Mcp-Method`,
및 `Mcp-Name` 에 대한 `tools/call`도 필요합니다. SDK가 이러한 필드를 제공하고 검증합니다.
사용할 항목: `server/discover`대신 `initialize`을 사용하세요. GET 및 DELETE는 `405`.
서버는 `Host` 과 값이 있는 경우 `Origin`를 검증하고 각 JWT를 확인하며,
필요한 경우 호출 전에 `greet` 를 사용해 `403 insufficient_scope` 에 챌린지를 보냅니다.
`registration-info` 검증된 토큰에 `tool:greet`.

SDK는 `resultType: "complete"` 를 내보내며, 캐시 가능한 검색/목록
결과의 기본값은 `ttlMs: 0`, `cacheScope: "private"`입니다. 이 샘플은 도구만 제공합니다
리소스, 프롬프트, 구독 또는 MRTR 상호작용은 구현되지 않았습니다.
MRTR을 위한 명시적 상태 핸들, 파일 시스템 격리 및 요청별 로깅
지침은 [모듈 체크리스트를 참조하세요](../../README.md#secure-the-current-request-model).

### 레거시 참고 사항

[Roots, Sampling, Logging 및 DCR은 폐기 예정이지만 제거되지는 않았습니다](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
선택적 DCR 헬퍼는 등록 메커니즘을 비교할 뿐이며,
레거시 MCP 프로토콜 제공을 활성화하지는 않습니다. 새 클라이언트에는 CIMD 또는 사전 등록을 권장합니다.

## 참고 자료

- [MCP 권한 부여 사양](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP 클라이언트 등록](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP 보안 모범 사례](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 권한 부여 가이드](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth 동적 클라이언트 등록 (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth 클라이언트 ID 메타데이터 문서 초안](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## 감사의 말

나란히 비교하며 설명하는 접근 방식은 다음에서 영감을 받았습니다
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd)에서 영감을 받았습니다. 이
샘플은 이 커리큘럼을 위해 공식 MCP TypeScript SDK v2로 만든 독창적인 공급자 중립적 구현입니다.
입니다.

## 배운 내용

로컬 서버는 각 요청의 토큰을 검증하며 다음을 요구합니다 `tool:greet`
를 `greet`위해 사용됩니다. CIMD와 DCR은 클라이언트를 식별하거나 등록하는 방법이며, 둘 다
리소스 서버의 토큰 검증이나 권한 부여를 대체하지 않습니다.

## 다음 단계

**이전:** [보안 강의](../../README.md) 및
[OAuth 강의](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**다음:** [Microsoft Entra 보안](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->