# HTTP를 통한 스트리밍 MCP 계산 진행 상황

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

HTTP를 통해 계산 진행 상황을 스트리밍하는 Java 서버와 클라이언트를 실행합니다.

## 사전 요구 사항

Java 25 LTS를 사용하세요 (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 및 MCP Java SDK 2.2.0.
먼저 [Streamable HTTP 강의](../../README.md) 를 살펴보세요.

## 배울 내용

- Streamable HTTP를 통해 산술 연산을 실제 MCP 도구로 제공합니다.
- 계산이 완료되기 전에 진행 상황 알림을 보냅니다.
- 공식 SDK로 스트리밍되는 진행 상황과 최종 결과를 받습니다.
- 잘못된 연산에 대해 명시적인 도구 오류를 반환합니다.

**레거시 관련 참고 사항:** 이전의 임시 `GET /calculate` SSE 시연은
로 대체되었습니다 `POST /mcp`. SSE는 여전히 스트리밍 POST 응답의 프레이밍에 사용되지만,
별도의 레거시 전송 방식이나 재개 가능한 GET 연결은 아닙니다.

## 설정

디렉터리에서 `calculator-server` 를 실행합니다:

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

서버는 `127.0.0.1:8080` 에 바인딩되며 Host 및 Origin 헤더가 루프백만 허용되도록 합니다
세션이나 초기화 핸드셰이크는 필요하지 않습니다.
이 로컬 예제에는 인증이 없습니다. 공개적으로 노출하지 마세요.

다른 터미널에서 `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

macOS 및 Linux에서는 JAR 경로에 `/` 를 사용하세요.

## 스트리밍 작동 방식

`CalculatorController.calculate` 은 `@McpTool` 메서드입니다. 해당
`McpSyncNotifier` 매개변수는 Spring AI에 응답을 스트리밍하도록 지시합니다.
`notifier.progress` 는 도구가
최종 MCP 결과를 반환하기 전에 진행 상황 알림을 내보냅니다. SDK가 HTTP 프레이밍과 요청 메타데이터를 처리합니다.

클라이언트는 서버를 검색한 다음 다음을 호출합니다:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

다음을 확인할 수 있습니다 `Calculating: 7.0 mul 5.0`, `Calculation complete`, 그리고 최종
을 포함하는 도구 결과 `35.0`입니다. 각 결과에는 `resultType`.

## 연산 및 오류

도구는 `calculate` 숫자 형식의 `a`값, 숫자 형식의 `b`값, 그리고 `op` 문자열이 필요합니다:
`add`, `sub`, `mul`, 또는 `div`입니다. 0으로 나누기와 알 수 없는 연산은
성공적인 도구 결과 대신 오류를 반환합니다 `NaN`.

## 테스트

`mvn clean verify` 서버에서 명령을 실행하면 임의의 로컬 포트를 사용하고
공식 SDK 클라이언트를 실행합니다. 검색, 도구 목록, 네 가지 연산,
순서가 지정된 진행 상황 이벤트, 오류 사례, 비어 있는 리소스/프롬프트 목록을 확인합니다.
자격 증명이나 외부 서비스가 필요하지 않습니다.

서버가 실행 중인 상태에서 명령줄을 통해 도구를 살펴보세요:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

프로토콜 버전을 명시하면 Inspector가 임시
대상에 대해 사용하던 이전 기본값을 피할 수 있습니다. 최종 도구 콘텐츠는 `35.0`.

클라이언트는 `127.0.0.1:8080` 를 고정 엔드포인트로 사용합니다. 포트 8080이
사용 중이면, 본인이 관리하는 다른 서비스를 중지한 다음 서버를 시작하세요. 서비스를 중지하려면
각 서비스를 실행 중인 터미널에서 Ctrl+C를 누르세요.

## 문제 해결

클라이언트가 연결할 수 없다면 서버가 다음 주소에서 실행 중인지 확인하세요
`127.0.0.1:8080`. Maven 명령을 찾을 수 없다면 Maven 3.9.16을 설치하고
경로에 포함되어 있는지 확인하세요.

## 이해도 확인

클라이언트는 언제 진행 상황 알림을 받나요? 요청이 진행되는 동안,
최종 도구 결과가 반환되기 전에 받습니다.

## 요약

서버는 도구 결과를 반환하기 전에 진행 상황 알림을 스트리밍합니다.

## 다음 단계

다음 내용을 계속 살펴보세요: [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->