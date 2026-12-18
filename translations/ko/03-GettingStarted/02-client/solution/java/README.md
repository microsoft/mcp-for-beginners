# MCP Java 계산기 클라이언트

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Spring AI 2.1.0을 통해 관리되는 공식 MCP Java SDK 2.2.0을 사용하며,
Spring Boot 4.1.2를 기반으로 합니다.

## 학습 내용

- 서버를 검색하고 도구 목록을 가져옵니다.
- 형식이 지정된 SDK 요청 빌더를 사용해 각 계산기 도구를 호출합니다.
- 세션이나 시작 핸드셰이크 없이 독립적인 HTTP 요청을 보냅니다.

## 사전 요구 사항

- Temurin 25.0.5.1+2와 같은 Java 25 LTS.
- Maven 3.9.16 또는 포함된 Maven 래퍼.
- 1장 계산기 서버인 [1장 계산기 서버](../../../01-first-server/solution/java/README.md)
  에서 실행 중이어야 합니다 `http://127.0.0.1:8080/mcp` 을 사용합니다 `spring.ai.mcp.server.protocol=MODERN`.
- 첫 번째 클라이언트 강의를 [검토하세요](../../README.md).

## 빌드 및 테스트

이 디렉터리에서 실행합니다:

```powershell
.\mvnw.cmd clean verify
```

macOS 또는 Linux에서는 다음을 사용하세요 `./mvnw clean verify`.

## 실행

다른 터미널에서 계산기 서버를 계속 실행해 두세요:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

클라이언트는 검색 결과, 도구 목록, 덧셈 결과를 출력합니다.
뺄셈, 곱셈, 나눗셈, 거듭제곱, 제곱근, 나머지,
절댓값 및 도움말도 출력합니다. 예를 들어 덧셈 결과는 `5.00 + 3.00 = 8.00`.
소수점 구분자는 로캘 설정을 따릅니다.

## 요청 처리 방식

`SDKClient.java` 공식 SDK의 최신 패키지를 사용합니다:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

동기식 클라이언트를 만들고 서버를 검색합니다:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

도구를 호출합니다:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDK는 요청별 버전 및 기능 메타데이터와
`MCP-Protocol-Version`, `Mcp-Method` 그리고 `Mcp-Name` HTTP 헤더를 제공합니다.
서버는 다음을 포함한 결과를 반환합니다 `resultType: "complete"` 그리고 검색 및 목록 조회를 위한 캐시 메타데이터
를 제공합니다.

## 문제 해결

연결이 거부되면 먼저 1장 서버를 시작하세요. 검색이
실패하면 Spring AI 2.1.0을 사용하며 `MODERN`레거시 세션 기반 전송 방식이 아닌지 확인하세요
이 클라이언트는 임베디드 서버를 시작하지 않습니다.

## 이해도 확인

왜 계산기 서버를 별도로 시작해야 할까요? 이 클라이언트는 서버 프로세스를
실행하는 대신 Streamable HTTP 엔드포인트에 연결합니다.

## 요약

클라이언트는 실행 중인 HTTP 서버를 검색하고 계산기 도구를 호출합니다.

## 다음 단계

다음 강의인 [LLM 클라이언트 강의](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->