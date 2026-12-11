# 무상태 코어와 Java

> 이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

검색, 요청별 메타데이터, 명시적 핸들, 복제본 간
권한 부여를 공식 MCP Java SDK로 학습합니다. 실행하기 전에
[강의와 로컬 전용 ID 관련 경고를](../../README.md) 읽고 HTTP
모드를 실행하세요.

이 포트는 SDK의 최신 API만 사용하며, `io.modelcontextprotocol.modern`. 이는
레거시 `io.modelcontextprotocol.server` 및
`io.modelcontextprotocol.client` 패키지나 Spring을 사용하지 않습니다. Python,
TypeScript 및 C# 솔루션과 동일하게 동작하고 언어에 종속되지 않는 동일한 테스트를 통과합니다.

## 필수 조건 및 설정

Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x, 표준 라이브러리 테스트 실행용
Python 3.13.17을 사용하세요. 이 디렉터리에서 다음을 실행합니다.

```powershell
mvn -B -ntp clean verify
```

다음으로 컴파일하고 `--release 25`JUnit 테스트 세 개를 실행하며, 실행 가능한 JAR 두 개를 빌드합니다.
다음과 같습니다. `target\server.jar` 및 `target\client.jar`입니다. 컴파일 시
경고를 오류로 처리합니다.

고정된 버전은 다음과 같습니다.

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` 그리고 Jackson 3 JSON
  매퍼).
- `tomcat-embed-core` 11.0.29, SDK를 실행하는 서블릿 컨테이너
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20. STDIO를 깨끗하게 유지하도록 stderr에 로그를 기록합니다.
- JUnit 6.1.3.

SDK 자체에는 `reactor-core` 3.9.0-RC1이 포함되어 있으며, 이는
`mcp-core` 2.2.0에서 선언한 버전입니다. 이 샘플에서는 이를 재정의하지 않습니다.

소스 파일은 다음 위치에 있습니다. `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` 두 도구와 공유 바스켓 저장소를 포함합니다.
  호출자에 연결된 서버 발급 핸들, 300초 만료 시간 및
  바스켓 100개 제한입니다.
- `StatelessServer.java` STDIO에서 SDK `McpServer` 하나를 실행하거나, `--http`
  게이트웨이 뒤에서 Tomcat 복제본 두 개를 실행합니다.
- `LocalBoundary.java` Origin, Host 및
  교육용 토큰을 검사하는 서블릿 필터입니다. 전송
  컨텍스트를 통해 호출자를 SDK에 전달합니다.
- `Gateway.java` 라운드 로빈 HTTP 게이트웨이로, 각 응답에 `X-Replica` 헤더를 추가합니다.
  를 추가합니다.
- `StatelessClient.java` SDK 클라이언트입니다. 검색, 지원되지 않는 버전
  확인, 캐시 힌트 및 다른 복제본에서도 계속 사용할 수 있는 핸들을 처리합니다.

## 실행

```powershell
java -jar target\client.jar
```

클라이언트는 `target\server.jar` 을 STDIO로 실행하고 다음을 출력합니다.

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

클라이언트는 리비전을 고정하고 레거시 대체 방식 없이 실제 검색을 수행합니다.
대체 방식은 없습니다.

HTTP의 경우 이 서버를 계속 실행해 두세요.

```powershell
java -jar target\server.jar --http
```

다음이 출력됩니다. `{"url":"http://127.0.0.1:8017/mcp"}`. `--port 0` 사용 가능한 포트를
선택하세요. 다른 터미널에서 다음을 실행합니다.

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

다음이 출력됩니다. `Created on A; continued on B` (또는 `B` 다음이 출력되고 `A`) 및
`Documents: guide`가 출력됩니다. Ctrl+C로 서버를 중지하세요.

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

다음이 출력되어야 합니다.

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **프로토콜 테스트:** 테스트 5개가 통과합니다.
- **대화 기록 테스트:** 다음의 9단계를 모두 재생하는 테스트 1개가 통과합니다.
  공유 와이어 대화 기록입니다.
- **인스펙터:** 다음 순서로 도구 두 개가 표시됩니다. `create_basket` 그다음
  `add_document`.

테스트는 자체 서버를 실행하고 중지합니다. API 출처와 근거의
제한 사항은 [강의에서 확인할 수 있습니다.](../../README.md#inspector-and-source-provenance).

## 여기서 Java SDK가 하는 일과 하지 않는 일

SDK가 프로토콜 코어를 처리합니다. 이 샘플은 다음 작업을 SDK에 맡깁니다.

- `server/discover` 및 요청별 `_meta` 외피입니다. 다음이 없는 요청은
  `_meta` Invalid Params를 반환합니다. (`-32602`). 지원되지 않는 버전은
  `-32022`을 반환하며, 지원되는 버전이 함께 나열됩니다. `data.supported`.
- 캐시 힌트. `ToolsFeature.ofSync` 기본값은 `tools/list` 이며 `ttlMs=0` 및
  `cacheScope=private`입니다. 저장소는 도구를 고정된 순서로 반환합니다.
- 및 `Mcp-Method` 헤더가 본문과 일치하는지 확인하고, `Mcp-Name` 불일치 시
  `-32020` 를 반환합니다.
- 각 도구의 입력
  및 출력 스키마에 따라 도구 인수와 구조화된 결과를 검증합니다.
- 를 통한 Host 헤더 검사. `DefaultServerTransportSecurityValidator`.
- HTTP에서는 세션 헤더가 없습니다. 각 요청은 독립적으로 처리되므로
  게이트웨이는 어느 복제본으로든 요청을 보낼 수 있습니다.

샘플은 일부 기능을 직접 추가하며, 구현되지 않은 부분도 있습니다.

- **Origin 검증.** 이 강의에서는 다음 `http` Origin만 허용합니다.
  `localhost` 또는 `127.0.0.1`입니다. 비어 있거나 루프백이 아닌 Origin은 403을 받습니다.
- **호출자 ID.** Bearer 토큰을 호출자에 매핑하는 코드는 샘플 코드이며,
  문서화된 로컬 교육용 토큰 두 개만 허용합니다. SDK는 호출자를 도구에
  `contextExtractor` 전달하는 훅을 제공합니다. STDIO에는
  헤더가 없으므로 호출자는 `local-process`.
- **지원되지 않는 버전 확인.** SDK 클라이언트는 항상 자체 프로토콜
  버전을 전송합니다. 클라이언트는 `1900-01-01` 요청 외피를 직접 구성하고
  이를 SDK 전송의 `exchange` 메서드로 전송합니다.
- **복제본 및 게이트웨이.** 두 복제본은 하나의 JVM에서 실행되며 바스켓
  저장소와 여러 차례 왕복하는 요청 상태를 보호하는 키를 공유합니다. 별도의
  프로세스로 구성된 시스템에는 데이터베이스와 설정된 공유 키가 필요합니다. 이
  게이트웨이는 샘플 코드이며 SDK의 일부가 아닙니다.
- **테스트하지 않은 기능.** 여러 차례 왕복하는 요청 (`input_required`),
  `subscriptions/listen`및 리소스는 SDK에서 지원되지만
  이 강의에서는 사용하지 않으므로 테스트에서도 검사하지 않습니다.
- **지원되지 않는 기능.** Tasks 확장은 Java SDK 2.2.0에서 지원되지 않습니다.
  ([서버](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [클라이언트](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  이 샘플은 확장 기능 지원을 주장하지 않습니다.
- **API 안정성.** 최신 API는 3.0이 출시되기 전까지 마이너 릴리스에서 변경될 수 있습니다.
- **임시 디렉터리.** Tomcat은 다음 위치에 비어 있는 임시 디렉터리를 만듭니다.
  `%TEMP%\mcp-for-beginners-17-java`. 실행 후 삭제해도 됩니다.

## 마이그레이션 차이

다음은 2025-11-25 리비전을 대상으로 작성된 Java 서버에서 변경된 사항입니다.
출처:
[Java SDK 2.2.0 릴리스 노트](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
및 [사양 변경 기록](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
2.x 계열 내 API 변경 사항은 다음을 참조하세요.
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **API 선택.** 2025-11-25 시기의 서버는 레거시
  `io.modelcontextprotocol.server.McpServer`를 사용합니다. 이 서버는
  `io.modelcontextprotocol.modern.server.McpServer`를 사용합니다. 프로토콜은
  패키지를 선택하는 방식으로 지정하며 자동 전환은 없습니다.
- **핸드셰이크.** 및 `initialize` 교환은 `notifications/initialized` 사라졌습니다. 최신 서버는
  를 지원되지 않는 버전 `initialize` 오류와 함께 거부합니다. 클라이언트는
  를 호출하거나 요청을 직접 전송합니다. `server/discover`를 호출합니다.
- **기능 및 버전.** 이전에는 연결당 한 번 협상했습니다. 이제
  모든 요청에 포함되며 `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`에 들어갑니다.
  `clientInfo`).
- **세션.** 은 없습니다. `Mcp-Session-Id` 헤더도 세션별 상태도 없습니다.
  서버는 세션 헤더를 보내지 않습니다. 상태는 호출자에
  연결된 서버 발급 핸들에 저장됩니다.
- **HTTP 헤더.** 클라이언트는 `Mcp-Method` 및 `Mcp-Name`를 전송하며 서버는
  이를 본문과 대조합니다.
- **카탈로그.** 서버에 등록된 사양은
  다음과 같이 구현하는 `McpSyncToolRepository`캐시
  힌트를 포함한 저장소로 대체됩니다.
- **서버에서 클라이언트로 보내는 요청.** 샘플링, elicitation, roots 및 ping은
  결과로 `input_required` 대체됩니다. Roots, 샘플링 및 로깅은
  사용 중단되었습니다.

레거시 무상태 옵션은 (`McpStatelessSyncServer` 와 함께 사용해도
`HttpServletStatelessServerTransport`) 2026-07-28 프로토콜이 아닙니다. 이 옵션은 여전히
2025-11-25 및 그 이전 리비전을 사용합니다. 2.2.0 릴리스 노트에 따르면 최신
패키지는 이 '최신 무상태' 프로토콜을
'레거시 무상태' 구현과 구분하기 위해 존재합니다. Spring AI 2.1.0을 사용한다면
`MODERN` 모드를 명시적으로 선택하세요. 기본 레거시 설정으로는 서버가 다음 사양을 준수하게 되지 않습니다.
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->