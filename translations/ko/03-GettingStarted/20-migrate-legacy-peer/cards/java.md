# Java 마이그레이션 카드

> 이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 카드를 사용해 Java MCP 피어를 2025-11-25 개정판에서
2026-07-28로 전환하세요. 이 카드는 핵심 기능의 동등성만 다루며 확장 기능 연습은 포함하지 않습니다.

## 라이브러리 선택

- **공식 SDK.** MCP Java SDK 2.2.0을 사용하세요 (`io.modelcontextprotocol.sdk:mcp`).
  2026-07-28 API는 다음 패키지에 있습니다 `io.modelcontextprotocol.modern.server` (진입
  점 `McpServer`) 및 `io.modelcontextprotocol.modern.client` (진입점
  `McpClient`). 레거시 `io.modelcontextprotocol.server` 및
  `io.modelcontextprotocol.client` 패키지는 변경되지 않았으며 여전히 다음을 사용합니다
  이전 개정판. 패키지를 선택해 사용할 프로토콜을 정하세요. 자세한 내용은 다음을 참조하세요
  [2.2.0 릴리스 노트](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  및
  [최신 서버 가이드](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** 최신 프로토콜을 명시적으로 선택하세요. 다음
  설정이 없으면 서버나 연결은 레거시 프로토콜을 계속 사용합니다:
  - 서버: `spring.ai.mcp.server.protocol=MODERN`. 다음을 참조하세요
    [MCP 2026-07-28 ("최신") 서버](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - 클라이언트: 다음을 설정하세요 `protocol: MODERN` 각
    `spring.ai.mcp.client.streamable-http.connections.<name>` 진입점에서. 다음을 참조하세요
    [MCP 2026-07-28 ("최신") 연결](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** 는 공식 MCP SDK가 아닙니다.
  [SDK 목록](https://modelcontextprotocol.io/docs/sdk) 에는 다음이 나와 있습니다
  `modelcontextprotocol/java-sdk` Java용. LangChain4j 샘플은 다음에 대한 증거가 아닙니다
  2026-07-28 사양 준수.

## 레거시 무상태와 7월 무상태는 다릅니다

SDK의 레거시 무상태 서버는 (`McpStatelessSyncServer` 와 함께 사용해도
`HttpServletStatelessServerTransport`) 2025-11-25 및 이전 개정판을 사용합니다
. 세션 없이 실행해도 2026-07-28 서버가 되는 것은 아닙니다.
2.2.0 릴리스 노트에서는 새 프로토콜을 별도의 패키지에 넣어
이 '최신 무상태' 프로토콜을 '레거시 무상태'
구현과 구분한다고 설명합니다.

## 변경 사항

- 다음은 없습니다: `initialize` 핸드셰이크. 최신 서버는 지원되지 않는 버전 오류와 함께 요청을 거부합니다. 클라이언트는 `initialize`
  을 호출하거나 `server/discover`또는 다음을
  직접 요청합니다.
- 모든 요청에는 프로토콜 버전, 클라이언트 기능 및 클라이언트
  정보가 포함됩니다 `_meta`. 엔벌로프가 없으면 Invalid Params가 반환되며 (`-32602`), 그리고
  지원되지 않는 버전에는 다음이 반환됩니다 `-32022`.
- 다음은 없습니다: `Mcp-Session-Id` 헤더. 상태는 서버가 발급한 핸들에 저장되며
  호출자에 바인딩됩니다.
- HTTP 클라이언트는 다음을 전송하며 `Mcp-Method` 및 `Mcp-Name`, 서버는 이를 확인합니다
  본문과 대조하고 (`-32020` 일치하지 않으면).
- 서버가 시작하는 요청은 다중 왕복 요청으로 대체됩니다. 서버는
  다음이 포함된 결과를 반환합니다 `resultType: "input_required"`루트,
  샘플링 및 로깅은
  [더 이상 사용되지 않습니다](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  다음을 참조하세요
  [변경 로그](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## 등급 및 확장 기능

Java는 다음에서 Tier 2입니다 [SDK 목록](https://modelcontextprotocol.io/docs/sdk).
의 [SDK 등급 페이지에는](https://modelcontextprotocol.io/community/sdk-tiers) 다음과 같이 나와 있습니다
Tier 2 SDK는 "활발히 유지 관리되고 있으며 사양을 완전히 지원하기 위해 노력하고 있습니다". 등급은 확장 기능 지원을 보장하지 않습니다. 같은 페이지에는
Tasks와 같은 프로토콜 확장 기능은 "어떤 등급에서도 필수가 아닙니다"라고 나와 있습니다. Java SDK
2.2.0에서는 Tasks가
"아직 지원되지 않음"에 포함되어 있습니다. 다음의
[서버](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
에는 "Tasks를 포함한 확장 기능"이 기재되어 있고
[클라이언트](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
이 카드만으로 Java의 확장 기능 지원을 주장하지 마세요.

## 동등성 검사 실행

다음 강의의 Java 포트는
[무상태 핵심 강의](../../17-stateless-core/solution/java/README.md) 다음과 같은 테스트를
Python, TypeScript 및 C 솔루션과 동일한 언어 중립 테스트를 실행합니다# .
Temurin JDK 25.0.5.1+2, Maven 3.9.x 및 Python 3.13.17을 사용하세요. 다음 위치에서 실행하세요
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

예상 결과:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **프로토콜 테스트:** `Ran 5 tests` 및 `OK`.
- **트랜스크립트 테스트:** `Ran 1 test` 및 `OK`. 이 테스트는 공유 와이어 트랜스크립트의 9단계를 모두 재생합니다
  .

이 검사는 검색, 요청별 엔벌로프 및 버전 오류,
고정된 도구 순서의 캐시 힌트, 그리고 두 복제본에 걸쳐 호출자에 바인딩된 핸들을 확인합니다. 다음은 검사하지 않습니다
다중 왕복 요청,
`subscriptions/listen`리소스 또는 확장 기능.

## 이전 피어 연습 실행

다음 [Java 이전 피어 연습](../solution/java/README.md) 은 SDK 2.2.0의
최신 및 레거시 클라이언트를 Python 솔루션과 동일한 고정된 Python 피어에 연결하고 와이어를 검사합니다. 동일한 JDK와 Maven을 사용하고 Python 3.10
이상을 사용하세요
버전에서는 `python`로 실행하세요
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

예상 결과 `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. 테스트에서
SDK 2.2.0에 대해 다음 사항을 확인했습니다:

- **자동 대체 기능이 없습니다.** 최신 클라이언트는 절대 전송하지 않고
  `initialize`레거시 클라이언트는 항상 전송합니다. 패키지를 선택하는 것은
  시대를 선택하는 것이므로 솔루션은 사용자가 선택한 경우에만 대체 동작을 합니다.
- **최신 클라이언트는 스스로 탐색하지 않습니다.** 먼저 `discover()` 를 호출하세요.
  그렇지 않으면 `tools/call` 2025-11-25 피어에 대한 요청은 오류 없이 성공합니다
  클라이언트가 없는 `resultType` 을 완료된 것으로 간주하기 때문입니다. 이를 잡아내는 것은 트레이스
  가드뿐입니다.
- **최신 클라이언트는 다음을 검증하지 않습니다 `structuredContent`** 다음과 대조하여
  `outputSchema`. 솔루션은 SDK의
  `JsonSchemaValidator`를 사용해 검증합니다. 레거시 클라이언트는 다음을 호출한 경우에만 검증합니다
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 및 403은 상태 코드, `McpHttpStatusException`** 헤더 및 본문과 함께
  도착하므로 `WWW-Authenticate` 챌린지가 유지됩니다. 솔루션은
  그 뒤에 절대 전송하지 않습니다 `initialize` .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->