# 기본 계산기 MCP 서비스

> [!NOTE]
> 이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Java 25 LTS를 사용합니다 (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 및 LangChain4j 1.24.1.
> 전송은 `MODERN` 에서 독립적인 POST 요청을 처리합니다 `/mcp`.

이 서비스는 Model Context Protocol을 통해 기본 계산기 작업을 제공합니다 (MCP) WebFlux Streamable HTTP 전송을 사용하는 Spring Boot 기반입니다. MCP 구현을 배우는 초보자를 위한 간단한 예제로 설계되었습니다.

자세한 내용은 [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) 참조 문서를 확인하세요.

## 배울 내용

로컬 계산기 서버를 구축하고 도구를 검색하며,
오프라인 프로토콜 테스트와 모델 기반 클라이언트의 차이를 알아봅니다.

## 사전 요구 사항

다음을 검토하고 [첫 번째 서버 강의](../../../01-first-server/README.md) Java 25를 설치하세요.
포함된 Maven 래퍼는 필요한 경우 Maven을 다운로드합니다.
Inspector를 사용하려면 Node.js 26.14.0이 필요합니다. 선택 사항인 모델 클라이언트에는
Microsoft Foundry 배포와 자격 증명도 필요합니다.

## 개요

이 서비스는 다음을 보여 줍니다.
- Streamable HTTP 전송 지원 (`/mcp` 엔드포인트)
- Spring AI의 `@Tool` 어노테이션을 사용한 자동 도구 등록
- 기본 계산기 기능:
  - 덧셈, 뺄셈, 곱셈, 나눗셈
  - 거듭제곱 계산 및 제곱근
  - 모듈로 (나머지) 및 절댓값
  - 연산 설명을 위한 도움말 기능

## 서비스 사용

서비스는 MCP 프로토콜을 통해 다음 API 엔드포인트를 제공합니다.

- `add(a, b)`: 두 수를 더합니다
- `subtract(a, b)`: 첫 번째 수에서 두 번째 수를 뺍니다
- `multiply(a, b)`: 두 수를 곱합니다
- `divide(a, b)`: 첫 번째 수를 두 번째 수로 나눕니다 ((0인지 확인))
- `power(base, exponent)`: 수의 거듭제곱을 계산합니다
- `squareRoot(number)`: 제곱근을 계산합니다 ((음수인지 확인))
- `modulus(a, b)`: 나눗셈의 나머지를 계산합니다
- `absolute(number)`: 절댓값을 계산합니다
- `help()`: 사용 가능한 연산에 대한 정보를 가져옵니다

## 테스트 클라이언트

간단한 테스트 클라이언트가 `com.microsoft.mcp.sample.client` 패키지에 포함되어 있습니다. 이 `SDKClient` 클래스는 계산기 서비스에서 제공하는 연산을 보여 줍니다.

## LangChain4j 클라이언트 사용

프로젝트에는 LangChain4j 예제 클라이언트가 포함되어 있습니다:
`com.microsoft.mcp.sample.client.LangChain4jClient` 이 클라이언트는
계산기 서비스를 Microsoft Foundry 모델과 통합하는 방법을 보여 줍니다.

### 사전 요구 사항

1. Microsoft Foundry 리소스를 만들고 다음과 같은 활성 모델을 배포합니다.
   `gpt-5.1`.
2. 모델 엔드포인트, API 키 및 배포 이름을 설정합니다.

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   PowerShell에서는 다음을 사용합니다.

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. 배포를 선택하기 전에
   [Microsoft Foundry 모델 사용 중단 일정](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   을 확인하세요.
4. 계산기 서버가 다음 주소에서 실행 중인지 확인합니다. `localhost:8080`.

### LangChain4j 클라이언트 실행

이 예제에서는 다음을 보여 줍니다.
- Streamable HTTP 전송을 통해 계산기 MCP 서버에 연결 (`http://localhost:8080/mcp`)
- LangChain4j를 사용해 계산기 연산을 활용하는 챗봇 만들기
- 배포된 Microsoft Foundry 모델과 통합

클라이언트는 기능을 보여 주기 위해 다음 예제 질의를 보냅니다.
1. 두 수의 합 계산
2. 수의 제곱근 구하기
3. 사용 가능한 계산기 연산에 대한 도움말 정보 가져오기

서버를 실행한 상태에서 이 프로젝트 디렉터리의 두 번째 터미널을 열고
클라이언트를 실행합니다. 클라이언트는 테스트 소스에 있으므로 테스트
클래스 경로가 필요합니다.

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

PowerShell에서는 다음을 사용합니다.

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

콘솔 출력을 확인해 모델이 계산기 도구를 사용하는 방식을 살펴보세요.
응답은 배포된 모델에 따라 다릅니다. 클라이언트는 요청과
응답을 기록하므로 민감한 정보가 포함된 로그를 공유하지 마세요.

### Microsoft Foundry 모델 구성

LangChain4j 클라이언트는 Microsoft Foundry가 제공하는
Azure OpenAI v1 호환 엔드포인트를 사용합니다.

```java
String endpoint = System.getenv("AZURE_OPENAI_ENDPOINT");
ChatModel model = OpenAiOfficialChatModel.builder()
   .baseUrl(endpoint.replaceAll("/+$", "") + "/openai/v1/")
   .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
   .isMicrosoftFoundry(true)
   .modelName(System.getenv().getOrDefault("AZURE_OPENAI_DEPLOYMENT", "gpt-5.1"))
    .timeout(Duration.ofSeconds(60))
    .build();
```

`AZURE_OPENAI_DEPLOYMENT` 은 모델에 할당된 이름과 일치해야 합니다.
이 이름은 기본 모델 이름과 다를 수 있습니다.

## 종속성

프로젝트에는 다음과 같은 주요 종속성이 필요합니다.

```xml
<!-- Pinned BOMs manage the Spring AI and LangChain4j module versions -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<!-- For MCP Server -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>

<!-- For LangChain4j integration (version managed by the BOM) -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mcp</artifactId>
</dependency>

<!-- For Microsoft Foundry's OpenAI-compatible endpoint -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-official</artifactId>
</dependency>
```

서버는 다음에서 Streamable HTTP 전송으로 전환됩니다: `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## 프로젝트 빌드

Maven을 사용해 프로젝트를 빌드합니다.
```bash
./mvnw clean verify
```

Windows에서는 다음을 실행합니다 `.\mvnw.cmd clean verify`. 테스트는 임의의 루프백
포트를 사용하며 MCP Java SDK 2.2.0과 LangChain4j 1.24.1을 사용해
모든 계산기 도구를 검색하고 호출합니다.
클라우드 자격 증명은 필요하지 않습니다. 실시간 Microsoft Foundry 호출은
자격 증명이 필요한 별도 단계입니다.

서버는 다음에 바인딩하고 `127.0.0.1` Host 및 Origin 헤더가 루프백 허용 목록과 일치하는지 검사합니다. 각 요청에는 자체 버전과 기능이 포함됩니다.
요청마다 자체 버전과 기능이 포함됩니다.

## 서버 실행

### Java 사용

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### MCP Inspector 사용

MCP Inspector는 MCP 서비스와 상호 작용하는 데 유용한 도구입니다. 이 계산기 서비스에서 사용하려면 다음과 같이 합니다.

1. **MCP Inspector 설치 및 실행** 새 터미널 창에서 실행합니다.
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **웹 UI에 접속** 앱에 표시된 URL을 클릭합니다 (일반적으로 http://localhost:6274)

3. **연결 구성**:
   - 전송 유형을 "Streamable HTTP"로 설정합니다
   - URL을 실행 중인 서버의 MCP 엔드포인트로 설정합니다. `http://127.0.0.1:8080/mcp`
   - "Connect"를 클릭합니다

4. **도구 사용**:
   - "List Tools"를 클릭해 사용 가능한 계산기 연산을 확인합니다
   - 도구를 선택한 다음 "Run Tool"을 클릭해 연산을 실행합니다

다음은 이전 Inspector v0.10.2 스크린샷으로, `divide`
결과만 보여 줍니다. 해당 SSE 전송과 `/sse` URL은 위에서 설명한 현재 설정이 아닙니다.

![나눗셈 1 ÷ 2의 결과가 0.50으로 성공적으로 표시된 이전 Inspector 화면.](../../../../../../translated_images/ko/tool.c75a0b2380efcf1a.webp)

현재 프로토콜을 결정적으로 확인하려면 프로토콜 시기를 명시적으로 전달합니다.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

도구는 `5.00 + 3.00 = 8.00`을 반환합니다. 별도로 지정하지 않은 Inspector 대상은
기본적으로 이전 프로토콜 시기를 사용합니다.

### Docker 사용

프로젝트에는 컨테이너 배포를 위한 Dockerfile이 포함되어 있습니다.

1. **Docker 이미지 빌드**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Docker 컨테이너 실행**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

다음 작업이 수행됩니다.
- Maven 3.9.16 및 Eclipse Temurin 25를 사용해 다단계 Docker 이미지를 빌드합니다
- 최적화된 컨테이너 이미지를 만듭니다
- 서비스를 포트 8080에서 노출합니다
- 컨테이너 내부에서 MCP 계산기 서비스를 시작합니다

서비스는 다음 주소에서 이용할 수 있습니다 `http://localhost:8080` 컨테이너가 실행되면.
`SERVER_ADDRESS` 은 컨테이너 포트 전달을 허용하며, 게시된 호스트 포트
는 루프백에서만 접근할 수 있습니다. 로컬이 아닌 곳에 배포하기 전에 허용 목록과 권한 부여를 검토하세요.
컨테이너 실행은 Maven 테스트와 별개입니다.

## 문제 해결

### 일반적인 모델 연결 문제

1. **인증 오류**: 다음이 `AZURE_OPENAI_API_KEY` 에 속하는지 확인합니다.
   다음으로 식별되는 리소스 `AZURE_OPENAI_ENDPOINT`.
2. **배포를 찾을 수 없음**: 다음이 `AZURE_OPENAI_DEPLOYMENT` 와 정확히 일치하는지 확인합니다.
   Microsoft Foundry의 배포 이름입니다.
3. **속도 제한**: 배포 할당량을 확인하고 서비스에서 반환된
   간격이 지난 후 다시 시도하세요.
4. **계산기 연결 거부**: 서버가 포트에서 실행 중인지 확인합니다:
   8080. LangChain4j 클라이언트는 `localhost`을 사용하지만 서버는 다음에서 수신 대기합니다:
   IPv4 루프백 (`127.0.0.1`). 만약 `localhost` 이 컴퓨터에서 IPv6 주소로 확인된다면
   Maven 클라이언트를 시작하기 전에 Java가 IPv4를 우선 사용하도록 설정합니다.

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   POSIX 셸에서는 다음을 사용합니다.
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` 을 대신 사용합니다.

추가 도움말은 다음을 참조하세요.
[LangChain4j 문서](https://github.com/langchain4j/langchain4j) 및
[Microsoft Foundry 문서](https://learn.microsoft.com/azure/ai-foundry/).

## 이해도 확인

로컬 테스트가 통과하려면 실시간 모델 배포가 필요한가요? 아닙니다. Maven 테스트는
로컬 픽스처를 사용하며, 실시간 모델 호출에는 별도의 자격 증명과 배포가 필요합니다.

## 요약

계산기는 로컬 Streamable HTTP를 통해 산술 도구를 제공합니다. 오프라인
테스트는 선택 사항인 모델 클라이언트와 별도로 MCP 서비스를 테스트합니다.

## 다음 단계

다음 내용을 계속 진행하세요: [첫 번째 클라이언트](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->