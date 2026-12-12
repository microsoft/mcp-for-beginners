# Java의 이전 피어 연습

> 이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 강의의 이전 피어/및 최신 피어 연습의 Java 버전입니다. 다음을
공식
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
을 Python 솔루션에서 사용하는 [Python 솔루션](../python/README.md) 과
동일한 고정 피어에 연결한 다음, 실제 통신을 통해 어떤 프로토콜 버전이 실행되었는지 확인합니다. 핵심 기능만 다루며
Java용 확장 연습은 없습니다.

Java SDK 2.2.0에는 자동 대체 동작이 없습니다. 최신 클라이언트는
(`io.modelcontextprotocol.modern.client`) 2026-07-28만 사용하며
전송하지 않습니다 `initialize`합니다. 레거시 클라이언트는 (`io.modelcontextprotocol.client`)
2025 버전만 사용하며 항상 다음으로 시작합니다 `initialize`합니다. 어느 쪽도
다른 쪽으로 전환하지 않습니다. 따라서 이 솔루션에서는 다운그레이드를 명시적으로
선택하도록 하며, 테스트를 통해 2026-07-28이 필요한 클라이언트는 이전 피어에서 2025-11-25를 조용히 실행하는 대신
오류를 분명히 보고 실패한다는 점을 보여 줍니다.

먼저 [강의](../../README.md) 와
[Java 마이그레이션 카드](../../cards/java.md) 를 읽어 보세요. 두 자료에서는 이
테스트 모음이 확인하는 규칙을 설명합니다.

## 사전 요구 사항

- Temurin JDK 25 (25.0.5.1+2에서 확인) 및 Maven 3.9.x (다음 버전에서 확인
  3.9.11).
- 사용 중인 환경에 Python 3.10 이상이 `PATH` 로 `python`설정되어 있어야 합니다. 피어는
  Python 표준 라이브러리만 사용하므로 피어를 위해 따로 설치할 것은 없습니다. 사용 중인
  인터프리터의 이름이 다르다면 `PYTHON` 환경 변수를 설정하세요. 예를
  들면 `$env:PYTHON = "python3"`.

프로젝트에서 로그용 `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20과 JUnit 6.1.3을 고정합니다.

## 테스트 실행

이 폴더에서 다음을 실행하세요:

```powershell
mvn -B -ntp verify
```

다음 항목이 `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` 및
`BUILD SUCCESS` 약 20초 안에 출력됩니다. 각 테스트는 자체 피어 프로세스를 시작하고
테스트가 끝나면 프로세스를 종료합니다. 특정 클래스를 실행하려면 다음을 추가하세요
`-Dtest=SilentDowngradeTest`.

실행 중에는 의도적으로 SDK 로그도 출력됩니다. 다음은 예상된 출력입니다:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: 레거시 피어가 프로브에 다음으로 응답함 `{}`.
- `Ignoring a malformed message from the server` 및
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  쓰레기 데이터를 보내는 피어. 최신 전송 계층에서 시작해 레거시 전송 계층에서 확인합니다.
- `Tool call result validation failed`: 레거시 클라이언트가 다음을 거부함
  `--bad-output`.
- `MCP server process failed with code 1`: Windows에서는 레거시 클라이언트가 피어를 중지할 때 이 종료 코드를 보고합니다
  때

## 테스트 모음의 작동 방식

이 테스트 모음에는 MCP 서버가 포함되어 있지 않습니다. 테스트에서 Python 피어를
경로에서 `../python` 사용합니다 `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| 피어 | 설명 |
| --- | --- |
| `auth_error_peer.py` | 엄격한 2026-07-28 stdio 서버입니다. `get_forecast` 다음을 요구하며 `WEATHER_TOKEN=let-me-in`을 반환합니다 `-32010`로 응답합니다 `initialize` 를 사용합니다 `-32022`토큰이 있으면 최신 피어입니다. |
| `legacy_peer.py` | 고정된 2025-11-25 stdio 서버입니다. `--discover-error` 응답 방식을 선택합니다 `server/discover`: `-32601`, `-32602`, `-32000`, `{}`또는 아무 응답도 하지 않습니다. |
| `broken_peer.py` | 응답이 없거나 쓰레기 데이터를 보내는 죽은 피어입니다. |
| `http_peer.py` | 고정된 2025-11-25 Streamable HTTP 서버로, `server/discover` 400, 401 또는 403으로 응답합니다. |
<!-- markdownlint-enable MD013 -->

안의 클래스들이 `src/main/java/com/microsoft/mcp/sample/migration` 실습의 핵심 작업을
수행합니다:

- `Negotiator` 은 연결 정책입니다. 최신 클라이언트를 통해 `server/discover`
  로 프로브를 보내고 응답을 바탕으로 시대를 판별합니다. 다음 경우에만
  이 참이면 `Options.allowLegacy()` 레거시 클라이언트로 대체합니다.
  `Options.strict()` 대체하지 않습니다.
- `RecordingTransport` 와 `RecordingLegacyTransport` 는 SDK 자체
  전송 계층을 감싸고 모든 JSON-RPC 메시지를 하나의 `WireTrace`.
- `RevisionProof.prove()` 에 기록합니다. 추적 정보만으로 실행된 버전을 판별합니다.
  `requireModern()` 는 `SilentDowngrade` 추적 정보에 다음이 표시되지 않으면 예외를 발생시킵니다
  성공적인 `server/discover` 그리고 그 이후의 모든 요청에 `2026-07-28`
  가 포함됨 `_meta`를 확인하세요. CI 검사로 사용하면 됩니다.
- `Exercise.tryTool()` 와 `tryResources()` 는 피어가 기능을 광고하지 않거나 도구를 나열하지 않으면 `Outcome`:
  `unsupported` 을 반환합니다
  (아무것도 전송되지 않았을 때), `failed` 요청이 전송된 뒤 실패했을 때는 `ok`.
- `NegotiationException` 에는 정책의 각 결과에 해당하는 하위 클래스가 있습니다:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, 그리고 `SilentDowngrade`입니다. 테스트는 단순히
  무언가 실패했는지가 아니라 예외 유형을 확인합니다.

### 통신 내용 기록 방식

두 SDK 클라이언트 모두 직접 빌드해 전달하는 전송 계층을 사용합니다. 최신 클라이언트의
`McpClientTransport` 메서드는 하나뿐이며, `exchange()`이므로 `RecordingTransport`
요청을 실제 전송 계층에 전달하기 전에 각각 기록하고
돌아오는 각 메시지도 기록합니다. `RecordingLegacyTransport` 도
레거시 클라이언트의 `sendMessage()` 및 `connect()` 메서드에 대해 동일하게 작동합니다.

클라이언트가 보내는 모든 메시지는 래퍼를 통과하므로 전송된
메서드 목록은 완전합니다. 테스트에서 클라이언트가 정확히
`server/discover`, `tools/list`및 `tools/call`를 전송했음을 확인하면 다음이 전송되지 않았음이 입증됩니다:
`initialize` 피어가 협조할 필요는 없습니다.

## 각 테스트에서 확인하는 내용

테스트 이름은 다음과 같이 표시됩니다 `Class.method`. 각 클래스는 Python의 해당 클래스를 따릅니다
안에 있는 [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) 이름이
`Tests` 대신 `Test`으로 끝납니다. 예를 들어, `StdioCompatibilityTest` 은 다음을 따릅니다
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| 테스트 | 확인하는 내용 | 규칙 |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | 최신 피어를 대상으로 엄격한 클라이언트는 `2026-07-28`을 협상합니다. 클라이언트는 정확히 `server/discover`, `tools/list`, `tools/call`만 전송하므로 `initialize`. `structuredContent` 이 `outputSchema`와 일치하고 `requireModern()` 통과합니다. | 시대가 다른 두 버전을 지원하는 클라이언트는 "**SHOULD** 다른 요청을 보내기 전에 `server/discover` 으로 프로브해야 합니다" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | 다음 목록을 제공하는 `-32022` 은 `2026-07-28` SDK가 한 번 재시도하게 합니다. 레거시가 허용된 경우에도 대체 동작 없이 최신 버전 결과를 얻습니다. 스텁 전송 계층을 사용합니다. `server/discover` "클라이언트는 | SHOULD **목록에서 상호 지원되는 버전을 선택하고 요청을 재시도해야 합니다"** 버전 관리 `supported` 만 나열하는 ([은](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | 을 발생시킵니다 `-32022` , 레거시가 허용된 경우에도 마찬가지입니다. 스텁을 사용합니다. `2099-01-01` 버전 관리: "호환되는 버전이 없으면 사용자에게 오류를 표시"; stdio: " `NoMutualVersion`하지 | 않음 **으로 대체** 하고 `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` 을 발생시킵니다. 스텁을 사용합니다. `-32021` "인식된 최신 JSON-RPC 오류 ...는 최신 서버임을 나타냅니다" `ModernPeer`버전 관리 | , 그리고 ([은 모두 레거시가 허용된 경우](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`에서 `{}` 로 대체합니다 `initialize` . 추적 정보는 `2025-11-25` 이며 `server/discover`, `initialize`, `notifications/initialized`, `tools/list`은 이를 `requireModern()` 로 판정합니다 `legacy`. | "대체 동작은 특정 오류 코드 하나에 <strong>반드시</strong> 의존해서는 안 됩니다" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | 1초 프로브 제한 시간 내에 응답이 없으면 허용된 경우 대체 동작을 수행합니다. 엄격한 클라이언트는 `DowngradeRefused` ("서버 검색에 대한 응답이 1초 안에 없음"/대신 예외를 발생시킵니다.) "합리적인 제한 시간 내에 응답하지 않으면 서버는 레거시입니다" | stdio (응답이 없거나 쓰레기 데이터를 보내는 피어는) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | 대체 동작 후에도 7초 안에 `PeerUnavailable` 예외를 발생시킵니다. 추적 상태는 그대로 유지됩니다 `unproven`. | 실습: 모든 대기 시간에 제한을 두세요 |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | 대상으로 한 엄격한 클라이언트는 `legacy_peer` (`-32601` 및 `-32000`) 을 발생시키며 `DowngradeRefused` 메시지는 "서버/검색이 -32601로 실패함 (메서드를 찾을 수 없음)입니다. 피어는 2025-11-25 서버일 수 있지만, 이 클라이언트에는 2026-07-28이 필요하며 initialize로 대체 동작을 하지 않습니다." 전송된 것은 `server/discover` 뿐입니다. | 레거시 서버를 대상으로 한 최신 클라이언트: "stdio에서는 클라이언트가 **SHOULD** 을 먼저 전송해 결정적으로 실패해야 합니다. 그런 다음 클라이언트는 사용자가 조치를 취할 수 있도록 오류를 표시합니다" `server/discover` 버전 관리 ([프로브가 없는 기본 최신 클라이언트는](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | 을 `tools/call` 로 전송합니다 `legacy_peer`. 피어는 이를 2025 규칙에 따라 실행하고, SDK는 오류 없이 예보를 반환합니다. 오직 `requireModern()` 만 다음을 감지합니다: "추적 정보에서 입증되지 않음이 확인됨: 요청에는 응답이 있었지만 핸드셰이크나 검색은 성공하지 않음". | "프로빙은 여전히 **RECOMMENDED**: 입니다. 일부 레거시 서버는 시대가 모호한 메서드를 처리할 수 있습니다 (예를 들면 `tools/call`) 을 레거시 의미 체계에 따라 처리할 수 있습니다" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK의 레거시 클라이언트는 `initialize` 및 `notifications/initialized` 을 전송하고 `2025-11-25`을 받습니다. 이 패키지를 선택해야만 2025 버전을 사용하게 됩니다. `requireModern()` 도 추적을 다음과 같이 판정해 여전히 거부합니다 `legacy`. | 실습: 다운그레이드를 명시적으로 선택하세요 |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | 및 `server/discover` 가 모두 `initialize` 성공한 추적 정보는 `conflict`을 입증하며 `requireModern()` 은 이를 거부합니다. | 실습: 실습용 추적 검사기 |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` 프로브에서 (`--guard-discover`) 을 발생시킵니다 `PermissionDenied`, 레거시가 허용된 경우에도 마찬가지입니다. | 사양의 문언을 의도적으로 따르지 않는 실습 동작입니다. 자세한 내용은 다음을 참조하세요: [대체 시점 결정](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | 토큰이 없으면 버전은 최신으로 유지되고 `get_forecast` 은 `failed` "JSON-RPC 오류 -32010: 권한 거부: 다음을 설정하세요 WEATHER_TOKEN". `requireModern()` 도 계속 통과합니다. | 실습: 자격 증명을 수정하고 다운그레이드하지 마세요 |
| `PermissionTest.http401And403NeverTriggerDowngrade` | 프로브에서 HTTP 401 및 403이 발생하면 `PermissionDenied`예외를 발생시키고, 오직 `server/discover` 만 전송됩니다. SDK의 `McpHttpStatusException` 는 `WWW-Authenticate` challenge (`resource_metadata=` 또는 `insufficient_scope`). | 실습: 401 및 403은 다음에서 비롯됩니다 [인증](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), 버전 관리가 아니라 |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | 빈 400 응답이면 엄격한 클라이언트는 예외를 발생시킵니다 `DowngradeRefused`. 레거시를 허용하면 레거시 HTTP 클라이언트는 같은 URL에서 대체 동작을 수행하며, `get_forecast` 자격 증명이 전혀 없어도 작동합니다. 이것이 대체 동작이 기본적으로 비활성화된 이유입니다. | " `400 Bad Request`에서는 클라이언트가 <strong>반드시</strong> 대체 동작을 수행하기 전에 응답 본문을 검사해야 합니다"; "본문이 비어 있거나 인식된 최신 JSON-RPC 오류가 아니면 `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | 유효한 `structuredContent` 은 `ok` 두 시대 모두에서 유효합니다. | "서버는 <strong>반드시</strong> 이 스키마를 따르는 구조화된 결과를 제공해야 합니다" ([도구](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | 에서는 `--bad-output`최신 클라이언트가 잘못된 콘텐츠를 검사하지 않고 반환하므로, `Exercise` 이를 검증하고 다음 오류를 보고합니다: `failed` ("잘못된 구조화된 콘텐츠: ..."). 레거시 클라이언트는 자체적으로 이를 거부하며 ("도구 호출 결과 검증 실패")가 발생합니다. 잘못된 콘텐츠가 실제 전송되었으므로 도구는 실행되었습니다. | "클라이언트는 <strong>반드시</strong> 이 스키마에 따라 구조화된 결과를 검증해야 합니다" (도구) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | 두 시대 모두에서, `resources` 와 `get_alerts` 도구는 `unsupported`입니다. 연결 후 전송되는 요청은 `tools/list`뿐이며, `resources/list` 도 `tools/call` 전송되지 않습니다. | 실무 팁: 미지원과 실패에는 서로 다른 해결 방법이 필요합니다. 다음을 참조하세요: [미지원은 실패가 아닙니다](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Java 추적 가드는 다음 트랜스크립트에서 Python 추적 가드와 동일하게 동작합니다: `../python/traces`: `before` 은 `legacy` 에서 `2025-11-25`, `after` 는 `requireModern()` 없이 `initialize`그리고 `fallback` 은 `legacy` 프로브 응답 후 `-32601` 입니다. | 실무 팁: 모든 언어에서 동일한 트랜스크립트로 확인하세요 |
<!-- markdownlint-enable MD013 -->

## 관찰된 SDK 동작

이 결과는 2026-12-05에 Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11, Python 3.13.14를 사용해 Windows에서 테스트한 것입니다.

- **자동 대체 동작 없음.** 최신 클라이언트는 `initialize`를 전송하지 않으며,
  버전 목록은 변경할 수 없습니다. 해당 `protocolVersions()` 빌더 메서드는
  패키지 전용이고 (`McpClient.java` L165)이며, 목록의 기본값은
  `[2026-07-28]` (L91)입니다. 레거시 클라이언트는 항상 `initialize`를 전송합니다. 두 시대를 모두
  지원하려면 코드에서 클라이언트를 선택해야 하며, `Negotiator` 도 마찬가지입니다.
- **자동 프로브 없음.** 최신 클라이언트는 `server/discover` 를 호출하는 경우에만
  을 호출합니다. 이를 호출하지 않으면 이전 피어에 대한 호출이 `discover()`성공해도
  이를 보여 주듯 `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` 조용히 지나갈 수 있습니다.
- **없는 `resultType` 으로 간주됩니다 `complete`.** 2025 응답에는
  `resultType`가 없지만 최신 클라이언트는 이를 허용합니다. 다음
  [lesson 18 Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  에도 같은 차이가 설명되어 있습니다.
- **응답은 `{}` 으로 디코딩됩니다 `DiscoverResult`.** SDK가 기본값을 채워 넣고
  경고를 기록합니다. `Negotiator` 는 원시 응답에서
  `supportedVersions`를 확인하므로, `{}` 은 레거시로 간주됩니다.
- **최신 클라이언트는 확인하지 않지만 `outputSchema`.** `Exercise` 는 SDK 자체의
  `structuredContent` 를 사용해 검증합니다 `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **레거시 클라이언트는 `outputSchema`** 를 활성화하면
  `enableCallToolSchemaCaching(true)`을 확인합니다. 그러면 다음 오류를 발생시킵니다:
  `IllegalArgumentException` ("도구 호출 결과 검증 실패").
  캐싱이 켜져 있으면 다음도 전송합니다: `tools/list` 내부의 `initialize()`. 이것이
  대체 동작 추적의 마지막 항목이 `tools/list`.
- **`-32022` 한 번 재시도됩니다** 클라이언트 버전 목록에서 첫 번째로
  오류의 `supported` 목록에 포함된 버전으로 재시도됩니다. 그렇지 않으면 클라이언트는
  `McpException`. `-32021` 로 전달되는 `McpMissingClientCapabilityException`,
  의 하위 클래스인 `McpException`.
- **HTTP 오류에는 세부 정보가 유지됩니다.** `McpHttpStatusException` 에는
  `statusCode()`, `headers()`와 `body()`가 포함되므로,
  `WWW-Authenticate` 인증 관련 응답을 확인하고 인증 흐름을 시작할 수 있습니다.
- **최신 stdio 전송 계층은 JSON-RPC가 아닌 줄을 버립니다**, 따라서
  잘못된 데이터를 보내는 피어는 응답이 없는 피어처럼 보입니다. 프로브는 다음으로 끝납니다:
  `McpTimeoutException`.
- **stdio 대체 동작은 피어를 다시 시작합니다.** 두 클라이언트는 동일한 전송 계층을 공유하지 않으므로
  레거시 클라이언트는 새 프로세스를 시작합니다. HTTP에서는
  같은 URL을 다시 사용합니다.

## 예상된 미지원 기능

Java SDK 2.2.0에서 제공되지 않는 기능입니다. 테스트에서는 이를
실패가 아닌 예상 결과로 취급합니다:

- **자동 이중 시대 모드.** Python의 `mode="auto"` 와 TypeScript의
  `versionNegotiation: { mode: 'auto' }` 에 해당하는 Java 기능은 없습니다. 그
  근거는 [관찰된 SDK 동작](#observed-sdk-behavior)에 있습니다. 따라서
  Python의 `test_sdk_auto_mode_downgrades_on_a_bare_401` 에 해당하는 Java 기능은
  없습니다. 자동으로 하위 프로토콜로 전환하는 모드가 없습니다.
- **최신 클라이언트에서 프로토콜 버전 선택.**
- **최신 클라이언트의 출력 스키마 검증.** `Exercise` 가 이를 수행합니다.
- **없는 `resultType`.** 디코딩된 결과에는
  필드가 누락되었는지 여부가 표시되지 않으므로 추적 가드만이 확인 수단입니다.
- **Tasks를 포함한 확장 기능.** 다음을 참조하세요:
  [카드](../../cards/java.md#tier-and-extensions).

## LangChain4j가 아닌 공식 SDK

이 테스트 모음은 `io.modelcontextprotocol.sdk:mcp`를 사용합니다. 이는
에 있는 공식 Java SDK입니다. [SDK 목록](https://modelcontextprotocol.io/docs/sdk)에 나와 있습니다. LangChain4j는 공식 MCP SDK가 아니며, LangChain4j 샘플은 2026-07-28
적합성을 보여 주지 않습니다. Spring AI 2.1.0은 공식 SDK를 기반으로 하지만,
설정하지 않으면 레거시 프로토콜을 사용합니다. 자세한 내용은
를 설정하세요. 다음을 참조하세요: `protocol: MODERN`카드
[미검증](../../cards/java.md#choose-the-library).

## 샘플 CI

- **폴더는.** 에 등록되어 있으며, `.github/samples.json`은
  `python .github/scripts/samples_ci.py --run` 로컬에서 통과했습니다 (19개 테스트).
  아직 GitHub Actions에서 실행된 적은 없습니다. Maven 작업에서 피어를 시작하려면
  러너에 Python이 필요합니다.
- **macOS 및 Linux.** Windows에서만 실행했습니다. 피어와 타임아웃은 운영체제에
  좌우되지 않지만 로그 줄은 다를 수 있습니다.
- **Spring AI `protocol: MODERN`.** 테스트 모음은 SDK를 직접 사용합니다.
- **`-32022`, `-32020`와 `-32021` 실제 피어를 대상으로 한.** 테스트 고정용 피어는 이를 전송하지 않으므로 이 테스트에서는 스텁 전송 계층을 사용합니다.
  HTTP 5xx, 405, 3xx 및 HTTP 타임아웃
- **은 이를.** `Negotiator` 장애로 처리하지만
  테스트 고정용 피어가 이를 전송하지 않아 어떤 테스트도 (`PeerUnavailable`)이를
  다루지 않습니다.
- **추적에 나타나는 잘못된 데이터 줄.** 최신 stdio 전송 계층은 이를
  가 `RecordingTransport` 확인하기 전에 버리므로 추적에 나타나지 않습니다.
- **`modern_peer.py`.** Python SDK가 필요합니다. 이 테스트 모음에서는
  표준 라이브러리의 `auth_error_peer.py` 를 최신 피어로 토큰과 함께 사용하므로
  Python용 항목을 설치할 필요가 없습니다.
- **Python의 다른 검사.** `RegistrationTests` Python 서버의
  `x-mcp-header` 등록을 확인하고
  `test_fresh_captures_match_the_committed_traces` Python SDK로 트랜스크립트를 다시 기록합니다.
  이 테스트 모음은 클라이언트 전용이므로 둘 다 포함하지 않습니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->