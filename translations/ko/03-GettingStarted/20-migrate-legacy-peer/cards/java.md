# Java 마이그레이션 카드

> 이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 카드를 사용해 Java MCP 피어를 2025-11-25 개정판에서
2026-07-28로 옮기세요. 핵심 기능의 동등성만 다루며 확장 연습은 없습니다.

## 라이브러리 선택

- **공식 SDK.** MCP Java SDK 2.2.0을 사용하세요 (`io.modelcontextprotocol.sdk:mcp`).
  2026-07-28 API는 `io.modelcontextprotocol.modern.server` (엔트리
  포인트 `McpServer`) 및 `io.modelcontextprotocol.modern.client` (엔트리 포인트
  `McpClient`). 레거시 `io.modelcontextprotocol.server` 및
  `io.modelcontextprotocol.client` 패키지는 변경되지 않았으며 여전히
  이전 개정판을 사용합니다. 패키지를 선택해 프로토콜을 선택하세요. 자세한 내용은
  [2.2.0 릴리스 노트](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  및
  [최신 서버 가이드](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** 최신 프로토콜을 명시적으로 선택하세요. 설정을 지정하지 않으면
  서버나 연결은 레거시 프로토콜을 계속 사용합니다:
  - 서버: `spring.ai.mcp.server.protocol=MODERN`. 자세한 내용은
    [MCP 2026-07-28 ("최신") 서버](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - 클라이언트: 다음을 설정하세요 `protocol: MODERN` 각각의
    `spring.ai.mcp.client.streamable-http.connections.<name>` 엔트리에서. 자세한 내용은
    [MCP 2026-07-28 ("최신") 연결](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** 는 공식 MCP SDK가 아닙니다.
  [SDK 목록](https://modelcontextprotocol.io/docs/sdk) 에는 Java용
  `modelcontextprotocol/java-sdk` 가 명시되어 있습니다. LangChain4j 샘플은
  2026-07-28 적합성을 보여주지 않습니다.

## 레거시 무상태는 7월의 무상태와 다릅니다

SDK의 레거시 무상태 서버는 (`McpStatelessSyncServer` 를 사용하며
`HttpServletStatelessServerTransport`) 2025-11-25 및 그 이전
개정판을 사용합니다. 세션 없이 실행해도 2026-07-28 서버가 되는 것은 아닙니다.
2.2.0 릴리스 노트에서는 새 프로토콜을 자체 패키지에 넣은 이유를 다음과 같이 설명합니다. "이
'최신 무상태' 프로토콜을 '레거시 무상태'
구현과 구분하기 위해서".

## 변경 사항

- 다음은 없습니다: `initialize` 핸드셰이크. 최신 서버는 `initialize`
  지원되지 않는 버전 오류로 거부합니다. 클라이언트는 `server/discover`를 호출하거나
  요청을 직접 보냅니다.
- 모든 요청에는 프로토콜 버전, 클라이언트 기능 및 클라이언트
  정보가 포함됩니다 `_meta`. 봉투가 누락되면 Invalid Params (`-32602`)오류가 발생하고,
  지원되지 않는 버전이면 `-32022`.
- 다음은 없습니다: `Mcp-Session-Id` 헤더. 상태는 호출자에 연결된 서버 발급 핸들에
  저장됩니다.
- HTTP 클라이언트는 `Mcp-Method` 및 `Mcp-Name`를 보내고, 서버는 이를
  본문과 대조해 확인합니다 (`-32020` 일치하지 않으면).
- 서버가 시작하는 요청은 다중 왕복 요청으로 대체됩니다. 서버는 다음이
  포함된 결과를 반환합니다: `resultType: "input_required"`. 루트,
  샘플링 및 로깅은
  [지원 중단 예정입니다](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  자세한 내용은
  [변경 로그](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## 티어 및 확장

Java는 다음에서 티어 2입니다: [SDK 목록](https://modelcontextprotocol.io/docs/sdk).
의 [SDK 티어 페이지](https://modelcontextprotocol.io/community/sdk-tiers) 에 따르면
티어 2 SDK는 "활발히 유지 관리되며 사양을 완전히 지원하기 위해 노력 중"입니다. 티어는 확장 지원을 보장하지 않습니다. 같은 페이지에서는
작업과 같은 프로토콜 확장은 "어느 티어에서도 필수 사항이 아니다"라고 합니다. Java SDK
2.2.0은 작업을 "아직 지원되지 않음"으로 표시합니다. 자세한 내용은
서버
[를 참조하세요](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
클라이언트에는 "작업을 포함한 확장"이
[포함되어 있다고 나와 있습니다.](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
이 카드만으로 Java의 확장 지원을 주장하지 마세요.

## 동등성 확인 실행

Java로 포팅한
[무상태 핵심 강의](../../17-stateless-core/solution/java/README.md) 은
Python, TypeScript, C 솔루션과 동일한 언어 중립 테스트를 실행합니다.# 솔루션.
Temurin JDK 25.0.5.1+2, Maven 3.9.x, Python 3.13.17을 사용하세요. 다음 위치에서
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

기대 결과:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **프로토콜 테스트:** `Ran 5 tests` 및 `OK`.
- **전송 기록 테스트:** `Ran 1 test` 및 `OK`. 테스트는 공유 와이어 전송 기록의 아홉 단계를 모두 재생합니다
  합니다.

이 검사에서는 탐색, 요청별 봉투와 버전 오류, 고정된 도구 순서에 따른 캐시 힌트, 그리고
두 복제본에 걸쳐 호출자에 연결된 핸들을 확인합니다. 다중 왕복 요청,
리소스 또는 확장은 확인하지 않습니다.
`subscriptions/listen`도 확인하지 않습니다.

## 이전 피어 연습 실행

다음 [Java 이전 피어 연습](../solution/java/README.md) 은 SDK 2.2.0의
최신 및 레거시 클라이언트를 Python 솔루션과 동일한 고정된 Python 피어에 연결하고 와이어 통신을 확인합니다. 동일한 JDK와 Maven을 사용하고 Python 3.10 이상을
사용하세요. 자세한 내용은
다음과 같습니다: `python`에서
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

기대 결과 `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`입니다. 테스트에서
SDK 2.2.0에 대해 다음 사항이 관찰되었습니다:

- **자동 대체는 없습니다.** 최신 클라이언트는
  `initialize`를 전송하지 않고, 레거시 클라이언트는 항상 전송합니다. 패키지를 선택하는 것은 시대를 선택하는 것이므로
  솔루션은 사용자가 선택한 경우에만 대체 동작을 합니다.
- **최신 클라이언트는 자체적으로 탐색하지 않습니다.** 먼저 `discover()` 를 호출하세요.
  그렇지 않으면 `tools/call` 2025-11-25 피어에 대한 요청이 오류 없이 성공합니다.
  클라이언트가 누락된 `resultType` 를 완료된 것으로 처리하기 때문입니다. 추적
  가드만 이를 감지합니다.
- **최신 클라이언트는 다음을 검증하지 않습니다: `structuredContent`** 를
  `outputSchema`기준으로 검증합니다. 솔루션은 SDK의
  `JsonSchemaValidator`를 사용해 검증합니다. 레거시 클라이언트는 다음을 호출한 경우에만 검증합니다:
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 및 403은 다음과 같이 전달됩니다: `McpHttpStatusException`** 상태 코드,
  헤더 및 본문과 함께 전달되므로 `WWW-Authenticate` 챌린지가 유지됩니다.
  솔루션은 그 뒤에 `initialize` 를 절대 보내지 않습니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->