# Java를 사용한 무상태 코어

> 이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

검색, 요청별 메타데이터, 명시적 핸들, 복제본 간
공식 MCP Java SDK를 사용한 권한 부여를 살펴봅니다. HTTP
[강의 및 로컬 전용 ID 경고](../../README.md) 를 확인한 후 HTTP
모드로 실행하세요.

이 포트는 SDK의 최신 API만 사용하며, `io.modelcontextprotocol.modern`을 사용합니다. 이는
레거시 `io.modelcontextprotocol.server` 및
`io.modelcontextprotocol.client` 패키지나 Spring을 사용하지 않습니다. Python,
TypeScript, C# 솔루션과 동일하게 동작하며 언어에 종속되지 않는 동일한 테스트를 통과합니다.

## 사전 요구 사항 및 설정

Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x, 그리고
표준 라이브러리 테스트 실행기에 필요한 Python 3.13.17을 사용하세요. 이 디렉터리에서:

```powershell
mvn -B -ntp clean verify
```

다음 명령은 `--release 25`을 사용해 컴파일하고, JUnit 테스트 세 개를 실행하며, 다음 두 개의
실행 가능한 jar를 빌드합니다: `target\server.jar` 및 `target\client.jar`을 포함합니다. 컴파일 시
경고를 오류로 처리합니다.

버전은 다음과 같이 고정되어 있습니다:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` 와 Jackson 3 JSON
  매퍼).
- `tomcat-embed-core` SDK 실행에 사용되는 서블릿 컨테이너인 11.0.29,
  `HttpServletMcpTransport`.
- `slf4j-simple` STDIO를 깨끗하게 유지하기 위해 stderr에 로그를 기록하는 2.0.20.
- JUnit 6.1.3.

SDK 자체는 `reactor-core` 3.9.0-RC1을 가져오며, 이는
`mcp-core` 2.2.0에서 선언하는 버전입니다. 이 샘플은 이를 재정의하지 않습니다.

소스 파일은 다음 위치에 있습니다: `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` 두 도구와 공유 바스켓 저장소가 있습니다:
  호출자에 연결된 서버 발급 핸들, 300초 만료 시간,
  바스켓 100개 제한.
- `StatelessServer.java` STDIO에서 SDK의 `McpServer` 하나를 실행하거나, `--http`
  게이트웨이 뒤에 Tomcat 복제본 두 개를 실행합니다.
- `LocalBoundary.java` Origin, Host 및
  교육용 토큰을 확인하는 서블릿 필터입니다. 전송
  컨텍스트를 통해 호출자를 SDK에 전달합니다.
- `Gateway.java` 각 응답에 `X-Replica` 헤더를 추가하는
  라운드 로빈 HTTP 게이트웨이입니다.
- `StatelessClient.java` 검색, 지원되지 않는 버전
  프로브, 캐시 힌트, 그리고 다른 복제본에서도 이어서 사용할 수 있는 핸들을 제공하는 SDK 클라이언트입니다.

## 실행

```powershell
java -jar target\client.jar
```

클라이언트가 `target\server.jar` 를 STDIO를 통해 시작하고 다음을 출력합니다:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

클라이언트는 개정 버전을 고정하고 실제 검색을 수행하며, 레거시
대체 동작은 없습니다.

HTTP의 경우 이 서버를 계속 실행해 두세요:

```powershell
java -jar target\server.jar --http
```

다음을 출력합니다 `{"url":"http://127.0.0.1:8017/mcp"}`. 사용 `--port 0` 을 사용해
사용 가능한 포트를 선택하세요. 다른 터미널에서:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

다음을 예상하세요 `Created on A; continued on B` (또는 `B` 그런 다음 `A`) 그리고
`Documents: guide`. Ctrl+C를 눌러 서버를 중지하세요.

## 확인

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

다음을 예상하세요:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **프로토콜 테스트:** 테스트 5개 통과.
- **트랜스크립트 테스트:** 공유 와이어 트랜스크립트의 9단계를 모두 재생하는 테스트 1개 통과.
  공유 와이어 트랜스크립트.
- **인스펙터:** 다음 순서로 도구 두 개가 표시됩니다: `create_basket` 다음
  `add_document`.

테스트가 자체 서버를 시작하고 종료합니다. API 출처 및 근거
제한 사항은 [강의](../../README.md#inspector-and-source-provenance).

## 여기서 Java SDK가 하는 일과 하지 않는 일

SDK가 프로토콜 코어를 처리합니다. 이 샘플은 다음 기능을 SDK에 맡깁니다:

- `server/discover` 그리고 요청별 `_meta` 엔벨로프. 요청에
  `_meta` 가 없으면 Invalid Params를 반환합니다 (`-32602`). 지원되지 않는 버전에는
  `-32022`이 반환되며, 지원되는 버전은 `data.supported`.
- 에 나열됩니다. `ToolsFeature.ofSync` 캐시 힌트. `tools/list` 기본값은 `ttlMs=0` 이고
  `cacheScope=private`입니다. 저장소는 도구를 고정된 순서로 반환합니다.
- 확인 `Mcp-Method` 및 `Mcp-Name` 헤더가 본문과 일치하는지 확인하고,
  `-32020` 일치하지 않으면
- 각 도구의 입력
  및 출력 스키마에 따라 도구 인수와 구조화된 결과를 검증합니다.
- 를 통한 Host 헤더 검사 `DefaultServerTransportSecurityValidator`.
- HTTP에서는 세션 헤더가 없습니다. 각 요청은 독립적으로 처리되므로
  게이트웨이는 어느 복제본으로든 요청을 보낼 수 있습니다.

샘플이 직접 추가하는 기능도 있고, 구현되지 않은 부분도 있습니다:

- **Origin 검증.** 강의에서는 다음 `http` Origin만 허용합니다:
  `localhost` 또는 `127.0.0.1`이며, 비어 있거나 루프백이 아닌 Origin은 403을 반환합니다.
- **호출자 ID.** Bearer 토큰을 호출자에 매핑하는 코드는 샘플 코드이며,
  문서화된 로컬 교육용 토큰 두 개만 허용합니다. SDK는 호출자를 도구에 전달하는
  `contextExtractor` 훅을 제공합니다. STDIO에는
  헤더가 없으므로 호출자는 `local-process`.
- **지원되지 않는 버전 프로브.** SDK 클라이언트는 항상 자체 프로토콜
  버전을 전송합니다. 클라이언트는 `1900-01-01` 요청 엔벨로프를 직접 구성한 다음
  SDK 전송의 `exchange` 메서드를 통해 전송합니다.
- **복제본 및 게이트웨이.** 두 복제본은 하나의 JVM에서 실행되며 바스켓
  저장소와 여러 왕복 요청 상태를 보호하는 키를 공유합니다. 서로
  다른 프로세스로 구성된 서버 팜에는 데이터베이스와 설정된 공유 키가 필요합니다. 이
  게이트웨이는 샘플 코드이며 SDK의 일부가 아닙니다.
- **실행하지 않은 기능.** 여러 왕복이 필요한 요청 (`input_required`),
  `subscriptions/listen`및 리소스는 SDK에서 지원하지만 이 강의에서는 사용하지
  않으므로 테스트에서도 확인하지 않습니다.
- **지원되지 않음.** Java SDK 2.2.0은 Tasks 확장을 지원하지 않습니다
  ([서버](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [클라이언트](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  이 샘플은 확장 지원을 주장하지 않습니다.
- **API 안정성.** 최신 API는 3.0이 출시될 때까지 마이너 릴리스에서 변경될 수 있습니다.
- **임시 디렉터리.** Tomcat은 다음 위치에 비어 있는 임시 디렉터리를 만듭니다:
  `%TEMP%\mcp-for-beginners-17-java`. 실행 후에는 삭제해도 됩니다.

## 마이그레이션 변경 사항

다음은 2025-11-25 개정판을 대상으로 작성된 Java 서버에서 변경된 사항입니다.
출처:
[Java SDK 2.2.0 릴리스 노트](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
및 [사양 변경 로그](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
2.x 계열 내부의 API 변경 사항은
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **API 선택.** 2025-11-25 시기의 서버는 레거시
  `io.modelcontextprotocol.server.McpServer`를 사용합니다. 이 서버는
  `io.modelcontextprotocol.modern.server.McpServer`를 사용합니다. 프로토콜은
  패키지를 선택해 지정하며, 자동으로 전환되는 것은 없습니다.
- **핸드셰이크.** 와 `initialize` 간의 `notifications/initialized` 교환은
  사라졌습니다. 최신 서버는 `initialize` 에 대해 지원되지 않는 버전
  오류를 반환합니다. 클라이언트는 `server/discover`를 호출하거나 요청을 직접 전송합니다.
- **기능 및 버전.** 이 값들은 이전에는 연결당 한 번 협상되었습니다. 이제
  모든 요청이 이를 `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`에 포함하고,
  `clientInfo`).
- **세션.** 헤더는 없으며 `Mcp-Session-Id` 세션별 상태도 없습니다.
  서버는 세션 헤더를 보내지 않습니다. 상태는 호출자에 연결된 서버 발급 핸들에
  저장됩니다.
- **HTTP 헤더.** 클라이언트는 `Mcp-Method` 및 `Mcp-Name`를 전송하고, 서버는
  이를 본문과 대조합니다.
- **카탈로그.** 서버에 등록하는 사양 대신
  직접 구현하는 저장소를 사용합니다. 예를 들어 `McpSyncToolRepository`는 캐시
  힌트를 제공합니다.
- **서버에서 클라이언트로 보내는 요청.** 샘플링, 정보 요청, 루트 및 ping은
  결과로 `input_required` 대체됩니다. 루트, 샘플링 및 로깅은
  더 이상 사용되지 않습니다.

레거시 무상태 옵션 (`McpStatelessSyncServer` 와 함께 사용하는
`HttpServletStatelessServerTransport`) 은 2026-07-28 프로토콜이 아닙니다. 여전히
2025-11-25 및 그 이전 개정판을 사용합니다. 2.2.0 릴리스 노트에 따르면 최신
패키지는 "이 '최신 무상태' 프로토콜을
'레거시 무상태' 구현과 구분하기 위해" 존재합니다. Spring AI 2.1.0을 사용한다면
`MODERN` 모드를 명시적으로 선택하세요. 레거시 기본값은 서버를 다음 규격에 부합하게 만들지 않습니다:
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->