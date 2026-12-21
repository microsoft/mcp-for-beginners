# Azure로 OAuth 보호 MCP 배포 계획하기

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps가 컨테이너를 호스팅하고, Azure API Management (APIM) 는
MCP 엔드포인트 앞단의 게이트웨이 역할을 합니다.

**Stage 5 · 고급 · 예상 소요 시간 60~120분**, 설정, 다운로드,
및 클라우드 프로비저닝은 제외합니다. 먼저 완료하세요 [Module 02 보안](../../02-Security/README.md),
과 [로컬 OAuth 강의](README.md), 그리고 [Module 09](../../09-CaseStudy/README.md).
APIM은 백엔드에 도달하기 전에 요청을 인증하고 라우팅할 수 있는 게이트웨이입니다.
백엔드의 권한 부여 검사를 대체하지는 않습니다.
교차 출처 리소스 공유 (CORS) 는 어떤 브라우저 출처에서 읽을 수 있는지
응답을 제어하며, 권한 부여를 대신하지 않습니다.
OpenID Connect (OIDC) 는 OAuth 위에 구축된 ID 계층입니다.

> [!IMPORTANT]
> 이 부록은 배포 설계 점검 목록이지, 테스트를 거친 Azure 배포
> 절차가 아닙니다. 변경되지 않은 로컬 데모는
> 외부 공개 진입에 사용할 준비가 되어 있지 않습니다. 로컬 테스트에서는 Container App, APIM 정책, 외부 ID
> 공급자 또는 클라우드 자격 증명을 사용해 검증하지 않았습니다.

## 학습 목표

- 공개 MCP 리소스와 권한 부여 서버 발급자를 식별합니다.
- 게이트웨이와 백엔드에서 필요한 검사를 설명합니다.
- 배포를 프로덕션에 사용할 준비가 되었다고 판단하기 전에 승인 테스트를 계획합니다.

## 대상 버전 및 테스트한 소스

| 구성 요소 | 대상 |
|---|---|
| MCP 사양 | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | 참조: [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Inspector용 Node.js | 26.14.0 |

다음부터 시작하세요: [로컬 설정 및 Inspector 안내](README.md). 실제
구현을 두 번째 구성 예시보다 기준으로 삼으세요:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) 는
  인사말 도구와 루프백 Host/및 Origin 허용 목록을 등록합니다.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  는 권한 부여 서버 필터와 리소스 서버 필터를 분리하고,
  보호된 리소스 메타데이터를 게시하며, 발급자, 리소스 대상 및 범위를 검증합니다.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) 는
  로컬 발급자, 리소스 및 포트를 정의합니다.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  는 로컬 토큰 발급, 메타데이터, 인증된 MCP 호출 및
  전송 거부 사례를 테스트합니다.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  는 클라이언트 구성을 확인하고 잘못된 JWT 발급자와 대상을 거부합니다.

이 테스트만으로 게이트웨이가 동일한 동작을 유지한다고 볼 수는 없습니다.
이 실습은 배포 가능한 APIM 정책을 제공하지 않습니다.

## 공개 리소스와 발급자 선택

토큰에 서명하는 권한 부여 서버를 <strong>발급자</strong> 가 식별합니다.
토큰이 액세스할 수 있는 API는 **리소스 대상** 이 식별합니다. 클라이언트 ID는
호출 애플리케이션을 식별하며, MCP 리소스 대상이 아닙니다.

예를 들어 다음은 배포된 엔드포인트가 아니라 설계상 자리 표시자입니다:

| 설정 | 예시 | 필수 합의 항목 |
|---|---|---|
| 공개 MCP 리소스 | `https://mcp.example.com/mcp` | 클라이언트의 `resource` 매개변수, JWT 대상, APIM 대상 검사 및 백엔드 대상 검사 |
| 권한 부여 서버 발급자 | `https://login.example.com/tenant` | 공급자 메타데이터, JWT 발급자, APIM 신뢰 및 백엔드 신뢰 |
| 필수 권한 | `mcp.access` | 토큰 권한 및 게이트웨이와/백엔드의 권한 부여 규칙 |
| 보호된 리소스 메타데이터 | MCP 챌린지에서 광고하는 공개 HTTPS URL | 메타데이터의 `resource` 는 공개 MCP 리소스이고, `authorization_servers` 는 신뢰할 수 있는 발급자를 지정합니다 |

APIM이 다른 비공개 백엔드 호스트 이름에 연결하더라도 공개 MCP 리소스 URI를 대상으로 사용하세요.
유효성 검사를 완화해 클라이언트 ID나 관련 없는 다른 API의 토큰을 허용하지 말고
이 값을 일관되게 유지하세요.

샘플은 로컬 클라이언트 자격 증명 허가 방식, 메모리 내 클라이언트 레지스트리
및 시작 시 생성되는 서명 키를 사용합니다. 다음을 변경해도 `DEMO_OAUTH_ISSUER` 또는
`DEMO_OAUTH_RESOURCE` 데모 주소만 바뀔 뿐, 외부
ID 공급자와 통합되거나 키를 영구 저장하거나 프로덕션 신뢰를 구성하지는 않습니다.

프로덕션에 배포하기 전에 영구 키 순환 및 자격 증명 관리를 포함하는
전용 권한 부여 서버 통합을 구현하고 검증하세요.
대화형 클라이언트에는 PKCE를 사용하는 OAuth 2.1 권한 부여 코드 방식,
권한 부여 응답 발급자 검증, 최신 클라이언트 등록
요건이 필요하며, 사용 중단된 DCR 대신 CIMD를 우선해야 합니다. 로컬 머신 간
데모는 이러한 대화형 흐름을 구현하지 않습니다. 다음을 따르세요:
[최신 MCP 권한 부여 요건](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Container App 경계 준비

이 맞춤 Java 서버에는 독립형 컨테이너 앱을 사용하세요. 컨테이너를
호스팅한다고 해서 MCP 권한 부여가 자동으로 추가되거나 업그레이드되는 것은 아닙니다.

1. 다음을 사용해 프로젝트를 로컬에서 빌드하고 검증한 다음 [README](README.md)을 확인하고,
   Dockerfile [을 Docker가 설치된 환경에서](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) 빌드하세요. 컨테이너
   실행은 로컬 Maven 테스트 범위에 포함되지 않습니다.
2. 수신 대상 포트는 **8081**, 이 샘플과 일치하도록 계획하세요. 기본값인
   `SERVER_ADDRESS=127.0.0.1` 은 컨테이너 포트 전달을 통해 접근할 수 없습니다.
   컨테이너 내부에서 `SERVER_ADDRESS=0.0.0.0` 에 바인딩해야
   수신 트래픽을 처리할 수 있지만, 그렇다고 애플리케이션을 공개 사용에 적합하게 만드는 것은 아닙니다.
3. SDK 헤더 검증기를 유지하세요. 로컬 전용 허용 목록을 검토된 명시적 백엔드
   및 게이트웨이의/Host 값과 선택한 토폴로지에 승인된 브라우저 Origin으로 교체하세요.
   라우팅을 작동시키기 위해 검증을 제거하거나 제한 없는
   와일드카드를 사용하지 마세요. 제어하는 게이트웨이에서 전달된 헤더만
   신뢰하세요.
4. APIM이 접근할 수 있는 비공개 백엔드를 사용하거나 백엔드 수신을
   의도한 게이트웨이 네트워크로 제한하세요. 게이트웨이 구성을 간단하게 하려고
   Container App을 공개적으로 접근 가능하게 만들지 마세요.
5. 공개 경계에서 HTTPS를 요구하고 백엔드 TLS 인증서를 검증하세요.
   자격 증명은 이미지 계층, 명령 또는 소스 파일이 아닌 관리형 비밀이나 Key Vault에
   저장하세요.
6. 복제본을 추가하기 전에 키 영구 저장 및 공급자 통합 문제를 해결하세요.
   변경되지 않은 데모의 프로세스별 서명 키는 공유 ID
   서비스가 아니며 재시작할 때마다 바뀝니다.

지원되는 호스팅 및 수신 옵션은 다음을 참조하세요:
[Container Apps의 MCP](https://learn.microsoft.com/azure/container-apps/mcp-overview)
및 [Container Apps 수신](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## APIM 경계 구성

APIM을 사용해 기존 MCP HTTP 엔드포인트를 보호하고 라우팅하세요. 관리형
MCP 기능을 활성화하면 백엔드 프로토콜이 업그레이드된다고 가정하지 마세요.

**양쪽 경계에서 검증.** 적절한 토큰 검증
정책을 구성하여 신뢰할 수 있는 서명, 발급자, 만료, 공개 MCP 대상
및 필수 권한을 확인한 후 도구 요청을 라우팅하세요. 공급자의 실제 범위 또는
애플리케이션 권한 클레임 형식에 맞추세요. APIM이 같은 요청을 검증하더라도 백엔드의 JWT 및
권한 검증을 계속 활성화하세요.

APIM의 `validate-jwt` 정책은 공급자의 OpenID Connect 검색
문서를 사용해 서명 키를 찾을 수 있습니다. 실제 공급자가 지원하는 메타데이터
및 키 순환 구성을 사용하세요. 이 데모에서는 OIDC 검색을 활성화하지 않습니다:
존재한다고 가정하지 마세요 `/.well-known/openid-configuration` 를 사용한다고 가정하지 말고,
권한 부여 서버 검색과 MCP 보호 리소스 메타데이터를 혼동하지 마세요.

**검색 엔드포인트에 접근할 수 있도록 유지.** 클라이언트가 얻으려는 액세스 토큰을
요구하지 않고 보호된 리소스 메타데이터로 라우팅하세요. 401
`WWW-Authenticate` 챌린지와 해당 `resource_metadata` URL을 유지하세요. 챌린지
및 메타데이터에는 루프백이나 비공개 컨테이너 주소가 아니라 접근 가능한 공개 HTTPS URL이 포함되어야 합니다. APIM이 요청을 백엔드에 전달하기 전에
거부한다면, APIM 자체의 401 응답에서 적절한 메타데이터 챌린지를 제공해야 합니다.
적절한 메타데이터 챌린지를 제공해야 합니다.
권한 부여 서버 검색 및 토큰 엔드포인트는 MCP 도구
경로의 액세스 토큰 요구 사항에서 제외하세요. 단, 토큰 엔드포인트에는 여전히
해당 공급자의 클라이언트 인증이 필요합니다.

통합 로컬 데모는 두 역할이 하나의 오리진을 공유하므로 로컬 발급자를 사용해
메타데이터 챌린지를 구성합니다. 권한 부여 서버를
MCP 리소스와 분리하려면 이 로직을 조정하고 게이트웨이를 통해 테스트해야 합니다.
주소 속성만 변경하는 것으로는 충분하지 않습니다.

**프로토콜 유지.** POST `/mcp`및
요청별 `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`를 포함한 JSON 본문과
필수 콘텐츠 협상 헤더를 전달하세요. JSON-RPC 오류와 스트리밍 POST 응답을 그대로 유지하고, 완료될 때까지 진행 상황을 버퍼링하거나
로그인 HTML로 대체하거나 부적절한 시간 제한을 적용하지 마세요. 시작 핸드셰이크,
세션 헤더 또는 재개 가능한 GET 전송을 추가하지 마세요. 인증된
MCP 결과를 호출자 간에 공유 캐시하지 마세요.
호출자 간에 공유 캐시하지 마세요.

**관련 없는 토큰을 전달하지 마세요.** 동일한 MCP 리소스에 바인딩된 전달자
토큰은 APIM을 거쳐 자체 MCP 백엔드로 전달될 수 있으며, 백엔드에서 다시 검증됩니다.
이는 하나의 논리적 리소스를 위한 게이트웨이 전달이지, 다른 API용으로 발급된 토큰을 허용하거나
다운스트림 서비스로 중계해도 된다는 뜻이 아닙니다. 다운스트림 호출에는 별도로 승인되고
올바른 대상으로 지정된 자격 증명을 얻으세요.
토큰을 허용하기 위해 백엔드 검증을 비활성화하거나 대상 검사를
대체하지 마세요.

다음 참조: [APIM에서 MCP 액세스 보호](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
및 [validate-jwt 정책 참조](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## 배포 승인 점검 목록

공개 게이트웨이를 대상으로 다음 검사를 실행하고, 배포가 작동한다고 설명하기 전에 실제 명령과
출력을 기록하세요:

- 토큰이 없으면 접근 가능한 보호 리소스 메타데이터 챌린지와 함께 401이 반환됩니다.
  메타데이터는 공개 리소스와 신뢰할 수 있는 발급자를 지정합니다.
- 잘못된 발급자, 대상, 권한, 만료된 토큰 및 유효하지 않은 서명은
  APIM과 백엔드 모두에서 거부됩니다. 검사를 우회하는 다른 경로는 없습니다.
- 현재 프로토콜을 사용하는 권한 있는 클라이언트가 서버를 검색하고 목록을 조회한 뒤
  `hello`를 호출하여 APIM을 통해 예상한 인사말을 받습니다.
- 원시 응답은 `resultType`을 유지하며, 지원되지 않는 버전은 거부됩니다.
  Origin/및 Host 보호와 POST 전용 동작도 계속 적용됩니다.
- 사용하는 경우 스트리밍에서 진행 상황과 완료가 보존됩니다. 게이트웨이 캐싱,
  CORS, 오류 정책 및 시간 제한이 MCP 계약을 변경하지 않습니다.
- 재시작, 서명 키 순환 및 복제본 테스트에서도 토큰을 로그에 노출하지 않고
  의도한 권한 부여 동작이 유지됩니다.

로컬 Java 및 Inspector 결과는 로컬 샘플에만 적용되며 Azure 배포 동작을
입증하지 않습니다. 직접 구성한 배포를 기준으로 Azure 리소스, 라우팅, 정책,
공급자 신뢰 및 배포 비용을 확인하세요.

## 확인 및 다음 단계

게이트웨이가 토큰을 검증한다면 백엔드는 자체 대상 및
권한 검사를 생략해도 될까요? 아니요. 양쪽 경계에서 권한 부여를 적용하고 검증하세요.
이 부록은 배포 절차가 아니라 설계 실습입니다. 다음으로 돌아가
[고급 주제 색인](../README.md) 에서 다른 Stage 5 주제를 선택하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->