# 기본 계산기 MCP 서비스

> [!NOTE]
> 이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 및 Java 25 LTS를 사용합니다.
> 이 `MODERN` 에서 독립적인 POST 요청을 처리합니다 `/mcp`.

이 서비스는 Model Context Protocol을 통해 기본적인 계산기 작업을 제공합니다 (MCP) WebFlux Streamable HTTP 전송을 사용하는 Spring Boot 기반 서비스입니다. MCP 구현을 배우는 초보자를 위한 간단한 예제로 설계되었습니다.

## 배울 내용

로컬 HTTP 서버를 만들고 계산기 도구를 검색하거나 호출합니다.

자세한 내용은 [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) 참조 문서를 확인하세요.


## 서비스 사용

이 서비스는 MCP 프로토콜을 통해 다음 도구를 제공합니다.

- `add(a, b)`: 두 숫자를 더합니다
- `subtract(a, b)`: 첫 번째 숫자에서 두 번째 숫자를 뺍니다
- `multiply(a, b)`: 두 숫자를 곱합니다
- `divide(a, b)`: 첫 번째 숫자를 두 번째 숫자로 나눕니다 (0인지 확인)
- `power(base, exponent)`: 숫자의 거듭제곱을 계산합니다
- `squareRoot(number)`: 제곱근을 계산합니다 (음수인지 확인)
- `modulus(a, b)`: 나눗셈의 나머지를 계산합니다
- `absolute(number)`: 절댓값을 계산합니다
- `help()`: 사용 가능한 계산기 작업을 나열합니다

## 필수 조건

- Java 25 LTS (JDK), 예를 들어 [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). 포함된 Maven 래퍼가 Maven 3.9.16을 다운로드합니다.
- [Node.js 26.14.0 LTS](https://nodejs.org/) 를 사용합니다 `npx`, 서버 테스트를 위해
  MCP Inspector를 사용합니다.

아래 명령을 이 디렉터리에서 실행하세요.

## 종속성

이 프로젝트에는 다음과 같은 주요 종속성이 필요합니다.

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

전송 방식은 다음에서 선택합니다 `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

서버는 다음 주소에 바인딩됩니다 `127.0.0.1`. SDK 헤더 검증기는 루프백
Host 및 Origin 값만 허용합니다. 세션이나 초기화
핸드셰이크는 필요하지 않습니다. 각 요청에 버전과 기능이 포함됩니다.
이 로컬 예제는 호출자를 인증하지 않으므로 공개적으로 노출하지 마세요.

## 프로젝트 빌드

Maven 래퍼를 사용하여 프로젝트를 빌드하세요.

```bash
./mvnw clean verify
```

Windows에서는 다음을 사용하세요 `.\mvnw.cmd clean verify`. 테스트는 임의의 로컬 포트를 열고,
공식 SDK 클라이언트를 사용해 아홉 개 도구를 모두 검색하고 호출하며,
전송 계층 결과 유형, 캐시 정책, 버전 불일치 및 Origin 거부를 확인합니다.

## 서버 실행

### Java 사용

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

서버는 다음 주소에서 수신 대기합니다 `127.0.0.1:8080`. 테스트하는 동안 서버를 계속 실행해 두세요.
Inspector가 HTTP를 통해 서버에 연결하기 때문입니다. 다음으로 확인하세요
`curl http://127.0.0.1:8080/health`. 응답에는 다음이 포함됩니다 `"status":"UP"`.

### MCP Inspector 사용

MCP Inspector는 MCP 서비스를 이용할 때 유용한 도구입니다. 이 계산기 서비스에서 사용하려면 다음을 따르세요.

1. **MCP Inspector 설치 및 실행** 새 터미널 창에서:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **웹 UI 열기** 앱에 표시된 URL을 클릭합니다 (일반적으로 http://localhost:6274)

3. **연결 구성**:
   - 전송 유형을 "Streamable HTTP"로 설정합니다
   - URL에 실행 중인 서버의 MCP 엔드포인트를 입력합니다:
     `http://127.0.0.1:8080/mcp`
   - "Connect"를 클릭합니다

4. **도구 사용**:
   - "List Tools"를 클릭해 사용 가능한 계산기 작업을 확인합니다
   - 도구를 선택하고 "Run Tool"을 클릭해 작업을 실행합니다

이 과거 버전의 Inspector 0.10.2 이미지는 도구 호출을 보여 줍니다. 여기에는
현재 위에서 설명한 연결 설정이 아닌, 더 이상 사용되지 않는 HTTP+SSE 전송 방식이 표시되어 있습니다.

![이전 버전의 Inspector에서 나눗셈 입력과 0.50이라는 성공 결과를 보여 주는 화면입니다.](../../../../../../translated_images/ko/tool.40e180a7b0d0fe20.webp)

### MCP Inspector를 CLI 모드로 사용

서버가 실행 중일 때 명령줄에서도 테스트할 수 있습니다.

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

이 `add` 결과 텍스트는 `5.00 + 3.00 = 8.00`입니다. 기타
Inspector 출력 필드는 달라질 수 있습니다.

다음을 명시적으로 전달하세요 `--protocol-era modern` . 임시 Inspector 대상은 그렇지 않으면
기본적으로 이전 프로토콜 시대의 설정을 사용합니다. Inspector는 CLI 출력을 정규화합니다. 원시 서버 응답에는
도 포함되며, 이는 `resultType: "complete"`에서 다루는
자동화된 전송 테스트를 통해 확인됩니다.

## 문제 해결

클라이언트가 연결할 수 없다면 서버가 포트 8080에서 실행 중인지 확인하세요.
고정된 Inspector 패키지가 npm 레지스트리에 없다면
[소스 빌드 안내](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
를 CLI 전용 대안으로 사용하세요.

## 이해도 확인

Inspector를 사용할 때 Java 서버를 계속 실행해야 하는 이유는 무엇인가요? Inspector는
서버를 새로 시작하는 대신 이미 실행 중인 서버의 HTTP 엔드포인트에 연결합니다.

## 요약

로컬 서버는 Streamable HTTP를 통해 계산기 도구를 제공합니다.

## 다음 단계

다음으로 진행하세요 [첫 번째 클라이언트](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->