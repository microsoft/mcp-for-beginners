# OAuth로 보호되는 MCP 인사말

이 강의는 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
및 MCP Java SDK 2.2.0을 사용합니다. Spring Boot 버전은 [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**3단계 · 중급 · 예상 소요 시간 60~120분**, 설정,
다운로드 및 클라우드 프로비저닝 시간 제외. 먼저 [모듈 02 보안](../../02-Security/README.md)
및 [간단한 인증](../../03-GettingStarted/11-simple-auth/README.md).

을 완료하세요. OAuth를 사용하면 클라이언트가 보호된 리소스에 대한 액세스 토큰을 얻을 수 있습니다. 여기서
리소스는 MCP 엔드포인트이며 토큰의 대상은 해당
엔드포인트를 식별합니다. 이 예제는 프로그램이 자체 권한으로 동작하는
클라이언트 자격 증명 권한 부여 방식을 사용하며, 사용자의 로그인 과정을 보여주지는 않습니다.
액세스 토큰은 JSON Web Token (JWT)입니다. 여기에는 발급자, 의도한 대상, 권한 등을 포함한 서명된 클레임이 들어 있습니다.
범위는 클라이언트가 요청하는 권한을 나타냅니다.
범위는 클라이언트가 요청하는 권한을 나타냅니다.

토큰 <strong>발급자</strong> 는 토큰을 발급하는 권한 부여 서버입니다.
**Bearer 토큰** 은 클라이언트가 의도한 리소스에 액세스할 때 제시하는 토큰이므로
비밀로 유지해야 합니다. 보호된 리소스 메타데이터는 클라이언트에 어떤 리소스가 보호되는지, 그리고 해당 리소스의 권한 부여 서버를 어디서 찾을 수 있는지 알려줍니다.
이 예제는 로컬에서 실행하는 머신 간 학습용 샘플이며, 프로덕션용 ID 공급자가 아닙니다. 클라이언트와 토큰은 메모리에 저장되고 서명 키는

> [!WARNING]
> 시작 시 변경됩니다. 공유되거나 소스 코드 관리에 포함된 클라이언트 암호를 배포에 사용하지 마세요.
> 시작 시 변경됩니다. 공유되거나 소스 코드 관리에 포함된 클라이언트 암호를 배포에 사용하지 마세요.
> 시작 시 변경됩니다. 공유되거나 소스 코드 관리에 포함된 클라이언트 암호를 배포에 사용하지 마세요.

## 학습 목표

- OAuth 클라이언트 자격 증명 권한 부여 방식으로 액세스 토큰을 발급합니다.
- RFC 9728을 사용해 보호된 리소스 메타데이터를 검색합니다.
- RFC 8707의 `resource` 매개변수를 사용해 MCP 리소스용 토큰을 요청합니다.
- MCP 요청에서 JWT 발급자, 대상 및 `mcp.access` 범위를 검증합니다.
- 공식 SDK와 Bearer 인증을 사용해 실제 MCP 도구를 호출합니다.

MCP 도구는 `hello` 에서 사용할 수 있습니다 `/mcp`. 세션이나 시작 시 핸드셰이크는 없습니다. SDK는 요청마다 메타데이터와 HTTP 헤더를 제공합니다.
세션이나 시작 시 핸드셰이크는 없습니다. SDK는 요청마다 메타데이터와 HTTP 헤더를 제공합니다.

## 설정

PowerShell을 열고 `05-AdvancedTopics\mcp-oauth2-demo`로 이동합니다.
`OAUTH_CLIENT_SECRET` 을 고유한 로컬 값으로 설정하되, 소스
파일과 셸 기록에는 남기지 마세요. 프롬프트에 값을 입력합니다:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` 설정을 나열합니다.
Spring Boot는 자동으로 `.env` 파일을 불러오지 않습니다.

```powershell
mvn clean verify
```

테스트는 임시 로컬 암호를 제공하고, 임의의 로컬 포트를 시작한 다음 토큰을 얻고, 공식 SDK를 사용해 인사말 도구를 검색하고 호출합니다.
테스트는 임시 로컬 암호를 제공하고, 임의의 로컬 포트를 시작한 다음 토큰을 얻고, 공식 SDK를 사용해 인사말 도구를 검색하고 호출합니다.
Azure 자격 증명이나 외부 권한 부여 공급자는 사용하지 않습니다.
빌드가 `BUILD SUCCESS`로 끝나야 합니다. Maven이나 Java를 찾을 수 없다면
위에 나열된 버전을 설치하고 터미널을 다시 여세요. 빌드에 실패하면 서버 명령을 실행하기 전에 첫 번째 Maven 오류를 확인하세요.
위에 나열된 버전을 설치하고 터미널을 다시 여세요. 빌드에 실패하면 서버 명령을 실행하기 전에 첫 번째 Maven 오류를 확인하세요.

## 로컬에서 실행

이 디렉터리에서 `OAUTH_CLIENT_SECRET` 을 설정한 상태로 실행합니다:

```powershell
mvn spring-boot:run
```

서비스는 `127.0.0.1:8081`에 바인딩됩니다. MCP 전송은 루프백
Host 및 Origin 헤더만 허용합니다. Bearer 토큰이 없으면 보호된 리소스 메타데이터로 연결되는 챌린지와 함께 401을 반환합니다:
`WWW-Authenticate` 보호된 리소스 메타데이터로 연결되는 챌린지와 함께 401을 반환합니다:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

다른 PowerShell 터미널에서 동일한 로컬 `OAUTH_CLIENT_SECRET`,
을 설정한 다음 토큰을 파일에 기록하지 않고 요청합니다:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

권한 부여 서버는 리소스 표시자가 없거나 다른 경우 요청을 거부합니다.
리소스 서버는 이 데모의 키로 서명되고, 구성된 발급자와 MCP 리소스를 대상으로 하며, 필수 범위를 포함한 JWT만 허용합니다.
리소스 서버는 이 데모의 키로 서명되고, 구성된 발급자와 MCP 리소스를 대상으로 하며, 필수 범위를 포함한 JWT만 허용합니다.

`OAuthMcpProtocolTest.java` 은 토큰을 공식 SDK의 모든 요청에 첨부하는 방법을 보여줍니다:
은 토큰을 공식 SDK의 모든 요청에 첨부하는 방법을 보여줍니다:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

을 호출한 다음 `client.discover()`, `client.tools().list()`을 호출합니다. 인사말은
`client.tool("hello").arguments(Map.of()).call()`이고 도구 결과에는
`Hello from MCP OAuth2 Demo!`가 있습니다. `resultType: "complete"`.
리소스와 프롬프트는 비어 있습니다.

동일한 메모리 내 `$token`을 사용하여 Inspector에서 인사말을 확인합니다:
이 선택적 단계에는 Node.js **26.14.0** 와 네트워크를 통한
지정된 Inspector 패키지 설치가 필요합니다.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

프로토콜 시대를 명시적으로 지정하고 토큰을 파일과 소스 코드 관리에 포함하지 마세요.
프로토콜 시대를 명시적으로 지정하고 토큰을 파일과 소스 코드 관리에 포함하지 마세요. `--stored-auth-only` 은 예기치 않은 대화형 로그인을 방지합니다. 이
명령은 브라우저 OAuth를 사용하지 않고 Bearer 토큰을 직접 제공합니다.
완료된 도구 결과에 `Hello from MCP OAuth2 Demo!` 가 표시되어야 합니다. 401 오류가 발생하면
서버가 실행 중인지, 두 터미널에서 동일한 암호를 사용하는지, 토큰이
용으로 요청되었는지 확인하세요. `http://127.0.0.1:8081/mcp`작업을 마치면 Ctrl+C를 눌러 서버를
중지하세요.

## 이해도 확인

여기서 다른 API용 액세스 토큰으로는 왜 충분하지 않을까요? 서버는 토큰 대상을 자체 MCP 리소스와 비교해 확인합니다. 로컬 샘플은
이 경계를 검증하지만, 프로덕션용 ID 서비스를 구축하지는 않습니다.
이 경계를 검증하지만, 프로덕션용 ID 서비스를 구축하지는 않습니다.

## 컨테이너

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

컨테이너는 Java 25를 사용합니다. 공개된 호스트 포트는 루프백에서만 사용할 수 있습니다.
컨테이너 실행은 Maven 테스트와 별개입니다.
가 설정된 `OAUTH_CLIENT_SECRET` 터미널에서 실행하고 Ctrl+C를 눌러 중지하세요.

로컬 또는 선택적 컨테이너 실습을 마친 후 각 PowerShell 터미널에서 변수와
환경 설정을 지웁니다:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## 프로덕션 및 대화형 로그인

대화형 클라이언트에는 외부 OAuth 2.1 권한 부여 서버를 사용하고,
PKCE를 적용한 권한 부여 코드 방식, 발급자 확인, 영구 키, 만료 시간이 짧은 리소스 범위 지정 토큰, 관리형 자격 증명을 사용하세요. 이 샘플의
클라이언트 자격 증명 권한 부여 방식은 브라우저 로그인, PKCE, CIMD 또는 DCR을 구현하지 않습니다.
클라이언트 자격 증명 권한 부여 방식은 브라우저 로그인, PKCE, CIMD 또는 DCR을 구현하지 않습니다.
동적 클라이언트 등록 (DCR) 은 권한 부여
서버에 클라이언트를 등록합니다. 이 데모에서는 모델 공급자 토큰을 MCP 서버에 전달하지 않습니다.
PKCE는 권한 부여 코드를 요청한 클라이언트에 해당 코드를 결합합니다. S256 방식은 SHA-256 해시 함수를 사용해 챌린지를 생성합니다. CIMD는
클라이언트를 게시된 메타데이터로 설명합니다.
(클라이언트 ID 메타데이터 문서) 는 클라이언트를 게시된 메타데이터로 설명합니다.
자세한 내용은 [Entra 강의](../mcp-security-entra/README.md) 에서 대화형
흐름을 확인하세요.

로컬 주소를 변경하는 경우 토큰 요청 및 메타데이터의 `DEMO_OAUTH_ISSUER` 를 일관되게 구성하고
`DEMO_OAUTH_RESOURCE` HTTP 허용 목록을 검토하세요. 이 프로세스 내 권한 부여 서버를 프로덕션 서비스로 노출하지 마세요. 실제 Entra ID, 외부 공급자, Azure 배포 및 컨테이너 흐름은 별도의 자격 증명이 필요한 검증 과정으로 남아 있습니다.
HTTP 허용 목록을 검토하세요. 이 프로세스 내 권한 부여 서버를 프로덕션 서비스로 노출하지 마세요. 실제 Entra ID, 외부 공급자, Azure 배포 및 컨테이너 흐름은 별도의 자격 증명이 필요한 검증 과정으로 남아 있습니다.
HTTP 허용 목록을 검토하세요. 이 프로세스 내 권한 부여 서버를 프로덕션 서비스로 노출하지 마세요. 실제 Entra ID, 외부 공급자, Azure 배포 및 컨테이너 흐름은 별도의 자격 증명이 필요한 검증 과정으로 남아 있습니다.
HTTP 허용 목록을 검토하세요. 이 프로세스 내 권한 부여 서버를 프로덕션 서비스로 노출하지 마세요. 실제 Entra ID, 외부 공급자, Azure 배포 및 컨테이너 흐름은 별도의 자격 증명이 필요한 검증 과정으로 남아 있습니다.

최신 [권한 부여 요구 사항](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 다음 단계

**이전:** [간단한 인증](../../03-GettingStarted/11-simple-auth/README.md) ·
**다음:** [Microsoft Entra ID 및 MCP 권한 부여](../mcp-security-entra/README.md).
선택적으로 더 자세히 살펴보려면 [Azure 배포 설계](./apimoauth.md) 를 확인하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->