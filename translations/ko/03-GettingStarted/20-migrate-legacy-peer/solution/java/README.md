# Java의 구형 피어 실습

> 이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 강의의 구형 피어와/최신 피어 실습을 Java로 구현한 버전입니다. 다음을
공식
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
을 [Python 솔루션](../python/README.md) 에서 사용하는 것과 동일한 고정 피어에 연결한 다음,
실제 통신 내용을 바탕으로 어떤 프로토콜 리비전이 실행되었는지 입증합니다. 핵심 기능만 다룹니다
Java용 확장 실습은 없습니다.

Java SDK 2.2.0에는 자동 폴백이 없습니다. 최신 클라이언트는
(`io.modelcontextprotocol.modern.client`) 2026-07-28만 사용하며 절대
전송하지 않습니다 `initialize`. 레거시 클라이언트는 (`io.modelcontextprotocol.client`)
2025 리비전을 사용하며 항상 다음으로 시작합니다 `initialize`. 둘 중 어느 쪽도
서로 전환하지 않습니다. 따라서 이 솔루션은 다운그레이드를 명시적인
옵트인 선택으로 만들고, 테스트를 통해 2026-07-28을 요구하는 클라이언트가
조용히 2025-11-25를 실행하는 대신 구형 피어에서 명확하게 실패하는지 보여줍니다.

먼저 [강의](../../README.md) 와
[Java 마이그레이션 카드](../../cards/java.md) 를 읽으세요. 여기에는 이
테스트 모음이 확인하는 규칙이 설명되어 있습니다.

## 필수 조건

- Temurin JDK 25 (25.0.5.1+2로 확인됨) 및 Maven 3.9.x (3.9.11로 확인됨
  3.9.11).
- 컴퓨터에 Python 3.10 이상이 `PATH` 필요합니다 `python`. 피어는
  Python 표준 라이브러리만 사용하므로 피어를 위해 별도로 설치할 것은 없습니다. 인터프리터의
  이름이 다르다면 `PYTHON` 환경 변수를 설정하세요. 예를
  들면 `$env:PYTHON = "python3"`.

프로젝트에서 고정한 버전은 `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
로그용 2.0.20과 JUnit 6.1.3입니다.

## 테스트 실행

이 폴더에서 다음을 실행하세요:

```powershell
mvn -B -ntp verify
```

다음 항목이 `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` 및
`BUILD SUCCESS` 약 20초 안에 표시됩니다. 각 테스트는 자체 피어 프로세스를 시작하고
테스트가 끝나면 이를 중지합니다. 클래스 하나만 실행하려면 다음을 추가하세요:
`-Dtest=SilentDowngradeTest`.

실행 중에는 SDK 로그도 일부러 출력됩니다. 다음은 예상된 로그입니다:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: 레거시 피어가 프로브에 다음으로 응답함 `{}`.
- `Ignoring a malformed message from the server` 및
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  가비지 피어. 최신 전송 계층, 그다음 레거시 전송 계층에서 확인됩니다.
- `Tool call result validation failed`: 레거시 클라이언트가 다음을 거부함
  `--bad-output`.
- `MCP server process failed with code 1`: Windows에서는 이 종료 코드가 표시됨
  레거시 클라이언트가 피어를 중지할 때

## 테스트 모음의 작동 방식

테스트 모음에는 MCP 서버가 포함되어 있지 않습니다. 테스트는 Python 피어를
에서 `../python` 가져와 실행합니다 `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| 피어 | 설명 |
| --- | --- |
| `auth_error_peer.py` | 엄격한 2026-07-28 stdio 서버입니다. `get_forecast` 이 필요하며 `WEATHER_TOKEN=let-me-in`을 `-32010`로 응답하거나 아무 응답도 하지 않습니다 `initialize` 를 사용해 응답합니다 `-32022`. 토큰이 있으면 최신 피어입니다. |
| `legacy_peer.py` | 고정된 2025-11-25 stdio 서버입니다. `--discover-error` 응답 방식을 선택합니다 `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, 또는 아무 응답도 하지 않습니다. |
| `broken_peer.py` | 응답이 없거나 가비지를 보내는 중단된 피어입니다. |
| `http_peer.py` | 고정된 2025-11-25 Streamable HTTP 서버로, `server/discover` 에 400, 401 또는 403으로 응답합니다. |
<!-- markdownlint-enable MD013 -->

의 클래스가 `src/main/java/com/microsoft/mcp/sample/migration` 실습
작업을 수행합니다:

- `Negotiator` 은 연결 정책입니다. 다음을 사용해 프로브를 수행합니다 `server/discover`
  최신 클라이언트로 응답을 확인하고 어느 시대의 프로토콜인지 판단합니다. 폴백은
  이 true인 경우에만 레거시 클라이언트로 `Options.allowLegacy()` 전환합니다
  `Options.strict()` 은 절대 폴백하지 않습니다.
- `RecordingTransport` 와 `RecordingLegacyTransport` SDK 자체의
  전송 계층을 감싸고 모든 JSON-RPC 메시지를 하나의 `WireTrace`.
- `RevisionProof.prove()` 기록에서만 판단해 어떤 리비전이 실행되었는지 결정합니다.
  `requireModern()` 를 발생시킵니다 `SilentDowngrade` 기록에
  성공적인 `server/discover` 그리고 이후 모든 요청에 `2026-07-28`
  가 포함되었음이 확인되지 않으면 `_meta`에서 실패합니다. CI 검사로 사용하세요.
- `Exercise.tryTool()` 및 `tryResources()` 를 반환합니다 `Outcome`:
  `unsupported` 피어가 기능을 광고하지 않거나 도구를 나열하지 않는 경우
  (아무것도 전송되지 않았을 때), `failed` 요청이 전송된 후 실패했을 때, 또는 `ok`.
- `NegotiationException` 에는 정책 결과별로 하위 클래스가 하나씩 있습니다:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, 그리고 `SilentDowngrade`. 테스트는 단순히
  무언가 실패했는지가 아니라 유형을 확인합니다.

### 통신 내용 기록 방식

두 SDK 클라이언트 모두 직접 구성해 전달하는 전송 계층을 사용합니다. 최신 클라이언트의
`McpClientTransport` 메서드는 하나이며, `exchange()`따라서 `RecordingTransport`
요청을 실제 전송 계층에 넘기기 전에 각 요청을 기록하고,
돌아오는 각 메시지도 기록합니다. `RecordingLegacyTransport` 은
레거시 클라이언트의 `sendMessage()` 및 `connect()` 메서드에서도 같은 작업을 합니다.

클라이언트가 보내는 모든 메시지는 래퍼를 거치므로, 전송된
메서드 목록은 완전합니다. 테스트에서 클라이언트가 정확히 다음을 보냈다고 확인하면
`server/discover`, `tools/list`, 그리고 `tools/call`, 다음 항목이
`initialize` 전송되지 않았음이 입증됩니다. 피어의 협조는 필요하지 않습니다.

## 각 테스트가 입증하는 내용

테스트 이름은 다음과 같이 표시됩니다 `Class.method`. 각 클래스는 Python 클래스를 그대로 반영합니다
의 [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) 이름이
`Tests` 대신 `Test`로 끝납니다. 예를 들어 `StdioCompatibilityTest` 는 다음을 반영합니다
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| 테스트 | 입증 내용 | 규칙 |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | 최신 피어를 대상으로 엄격한 클라이언트는 다음을 협상합니다 `2026-07-28`. 클라이언트는 정확히 다음만 전송하므로 `server/discover`, `tools/list`, `tools/call`, 어떤 `initialize`. `structuredContent` 도 `outputSchema`와 일치하고 `requireModern()` 통과합니다. | 시대가 다른 두 프로토콜을 지원하는 클라이언트는 "**SHOULD** 다른 요청을 보내기 전에 다음으로 프로브해야 합니다 `server/discover` " ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | 다음 항목을 나열하는 `-32022` 은 `2026-07-28` SDK가 한 번 재시도하도록 합니다 `server/discover` . 레거시가 허용된 경우에도 폴백 없이 최신 방식으로 처리됩니다. 스텁 전송 계층을 사용합니다. | 클라이언트는 **SHOULD** 에서 상호 지원되는 버전을 선택해야 합니다 `supported` 목록에서 요청을 재시도합니다" ([버전 관리](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | 다음 항목만 나열하는 `-32022` 은 `2099-01-01` 을 발생시킵니다 `NoMutualVersion`. 레거시가 허용된 경우에도 마찬가지입니다. 스텁을 사용합니다. | 버전 관리: "호환되는 버전이 없으면 사용자에게 오류를 표시합니다"; stdio: " <strong>폴백하지</strong> 않고 `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` 및 `-32021` 을 발생시킵니다 `ModernPeer`. 스텁을 사용합니다. | "인식된 최신 JSON-RPC 오류 ...는 최신 서버임을 나타냅니다" ([버전 관리](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, 그리고 `{}` 모두 폴백하여 `initialize` 을 사용합니다 `2025-11-25` 레거시가 허용된 경우 `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, 그리고 `requireModern()` 해당 응답을 `legacy`. | 로 거부합니다 <strong>폴백은</strong> 특정 오류 코드 하나를 기준으로 해서는 안 됩니다" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | 1초 프로브 제한 시간 내에 응답이 없으면 허용된 경우 폴백합니다. 엄격한 클라이언트는 `DowngradeRefused` ("서버 탐색에 대한 응답이/1초 안에 없음") 대신 오류를 발생시킵니다. | "합리적인 제한 시간 안에 응답하지 않음: 서버는 레거시임" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | 응답이 없거나 가비지를 보내는 피어는 `PeerUnavailable` 폴백 후에도 7초 이내에 오류를 발생시킵니다. 기록은 계속 `unproven`. | 모범 사례: 모든 대기에 제한 시간을 설정하세요 |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | 다음을 대상으로 하는 엄격한 클라이언트 `legacy_peer` (`-32601` 및 `-32000`) 은 `DowngradeRefused` 다음 메시지와 함께 오류를 발생시킵니다: "서버/탐색이 -32601로 실패함 (메서드를 찾을 수 없음). 피어는 2025-11-25 서버일 수 있지만, 이 클라이언트는 2026-07-28을 요구하므로 initialize로 폴백하지 않습니다." 전송된 것은 `server/discover` 뿐입니다. | 레거시 서버를 대상으로 하는 최신 클라이언트: "stdio에서는 클라이언트가 **SHOULD** 을 전송해 `server/discover` 결정론적으로 실패해야 합니다. 그러면 클라이언트는 사용자가 조치할 수 있는 오류를 표시합니다" ([버전 관리](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | 프로브가 없는 기본 최신 클라이언트는 다음을 전송합니다 `tools/call` 을 `legacy_peer`에 보냅니다. 피어는 이를 2025 규칙에 따라 처리하고, SDK는 오류 없이 일기예보를 반환합니다. 다음 항목만 `requireModern()` 알립니다: "기록에서 입증되지 않은 상태가 확인됨: 요청에는 응답이 있었지만 핸드셰이크 또는 탐색에는 성공하지 못함". | "프로브는 여전히 <strong>권장됩니다</strong>: 일부 레거시 서버는 시대가 모호한 메서드를 처리할 수 있습니다 (예를 `tools/call`) 들면 레거시 의미 체계에 따라" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK의 레거시 클라이언트는 다음을 전송합니다 `initialize` 및 `notifications/initialized` 그리고 다음 응답을 받습니다 `2025-11-25`. 패키지를 선택해야만 2025를 사용할 수 있습니다. `requireModern()` 도 여전히 해당 기록을 다음과 같이 거부합니다 `legacy`. | 모범 사례: 다운그레이드는 명시적으로 선택하게 하세요 |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | 과 `server/discover` 가 모두 `initialize` 성공한 기록은 다음을 입증합니다 `conflict`, 그리고 `requireModern()` 이를 거부합니다. | 모범 사례: 실습의 기록 검사기 |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` 프로브에서 (`--guard-discover`) 을 발생시킵니다 `PermissionDenied`. 레거시가 허용된 경우에도 마찬가지입니다. | 사양의 문언에서 의도적으로 벗어난 실습 방식입니다. 자세한 내용은 다음을 참조하세요: [폴백 시점 결정](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | 토큰이 없으면 프로토콜 시대는 최신 상태로 유지되고 `get_forecast` 은 `failed` 다음 메시지와 함께 표시됩니다: "JSON-RPC 오류 -32010: 권한 거부됨: 다음을 설정하세요 WEATHER_TOKEN". `requireModern()` 도 여전히 통과합니다. | 모범 사례: 자격 증명을 수정하고 절대 다운그레이드하지 마세요 |
| `PermissionTest.http401And403NeverTriggerDowngrade` | 프로브에서 HTTP 401 및 403이 반환되면 `PermissionDenied`오류가 발생하며, `server/discover` 만 `McpHttpStatusException` 전송되었습니다. SDK의 `WWW-Authenticate` 는 문제를 (`resource_metadata=` 또는 `insufficient_scope`). | 모범 사례: 401 및 403은 다음에서 비롯됩니다 [인증](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)이지 버전 관리가 아닙니다 |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | 빈 400 응답이면 엄격한 클라이언트에서 예외가 발생합니다 `DowngradeRefused`레거시가 허용되면 레거시 HTTP 클라이언트는 동일한 URL에서 대체 동작을 수행하며 `get_forecast` 자격 증명이 전혀 없어도 작동합니다. 그래서 대체 동작은 옵트인입니다. | "On `400 Bad Request`에서는 클라이언트가 **SHOULD** 대체 동작을 수행하기 전에 응답 본문을 검사해야 합니다"; "본문이 비어 있거나 인식된 최신 JSON-RPC 오류가 아니면 `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | 유효한 `structuredContent` 것은 `ok` 두 프로토콜 세대 모두에서 | 서버는 **MUST** 이 스키마에 부합하는 구조화된 결과를 제공해야 합니다" ([도구](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | 를 사용하면 `--bad-output`최신 클라이언트는 잘못된 콘텐츠를 검사하지 않고 반환하므로 `Exercise` 이를 검증하고 다음을 보고합니다 `failed` ("잘못된 구조화 콘텐츠: ..."). 레거시 클라이언트는 자체적으로 이를 거부합니다 ("도구 호출 결과 검증에 실패했습니다"). 잘못된 콘텐츠가 전송되었으므로 도구는 실제로 실행되었습니다. | 클라이언트는 **SHOULD** 이 스키마에 따라 구조화된 결과를 검증해야 합니다" (도구) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | 두 프로토콜 세대 모두에서 `resources` 와 `get_alerts` 도구는 `unsupported`입니다. 연결 후 전송되는 유일한 요청은 `tools/list`도 아니고 `resources/list` 도 아닌 `tools/call` 입니다. | 실무 팁: 지원되지 않는 경우와 실패한 경우에는 서로 다른 해결 방법이 필요합니다. 다음을 참조하세요 [지원되지 않음은 실패가 아닙니다](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Java 추적 가드는 다음 트랜스크립트에 대해 Python 추적 가드와 동일한 결과를 보입니다 `../python/traces`: `before` 은 `legacy` 에 `2025-11-25`, `after` 통과하며 `requireModern()` 이 없고 `initialize`그리고 `fallback` 는 `legacy` 프로브 응답 이후의 `-32601` 입니다. | 실무 팁: 모든 언어를 하나의 트랜스크립트로 확인하세요 |
<!-- markdownlint-enable MD013 -->

## 관찰된 SDK 동작

이는 2026-12-05에 Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11, Python 3.13.14를 사용해 Windows에서 테스트한 결과입니다.

- **자동 대체 동작 없음.** 최신 클라이언트는 절대 전송하지 않으며 `initialize`그리고
  버전 목록은 변경할 수 없습니다: `protocolVersions()` 빌더 메서드는
  패키지 전용이며 (`McpClient.java` L165)이고, 목록의 기본값은
  `[2026-07-28]` (L91)입니다. 레거시 클라이언트는 항상 전송합니다 `initialize`. 두 프로토콜 세대를 모두
  지원하려면 코드에서 클라이언트를 선택합니다. 여기서도 `Negotiator` 같은 방식으로 처리합니다.
- **자동 프로브 없음.** 최신 클라이언트는 `server/discover` 다음의 경우에만 호출합니다
  직접 호출할 때 `discover()`입니다. 이를 사용하지 않으면 구형 피어에 대한 호출이 성공해도
  조용히 지나갈 수 있습니다. 이는 `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` 에서 확인할 수 있습니다.
- **누락된 `resultType` 으로 간주됩니다 `complete`.** 2025년 응답에는
  `resultType`이 없지만 최신 클라이언트는 이를 허용합니다.
  [lesson 18 Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  에도 같은 차이가 설명되어 있습니다.
- **응답은 `{}` 로 디코딩됩니다 `DiscoverResult`.** SDK가 기본값을 채우고
  경고를 기록합니다. `Negotiator` 은 원시 응답에서
  `supportedVersions`을 확인하므로 `{}` 은 레거시로 간주됩니다.
- **최신 클라이언트는 확인하지 않지만 `outputSchema`.** `Exercise` 은 SDK 자체의
  `structuredContent` 를 사용해 검증합니다 `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **레거시 클라이언트는 `outputSchema`** 을 활성화하면 확인합니다
  `enableCallToolSchemaCaching(true)`. 그런 다음 다음 예외를 발생시킵니다
  `IllegalArgumentException` ("도구 호출 결과 검증에 실패했습니다").
  캐싱이 켜져 있으면 다음도 전송합니다 `tools/list` 안에 `initialize()`가 포함됩니다. 그래서
  대체 추적의 마지막에는 `tools/list`.
- **`-32022` 이 한 번 재시도됩니다** 클라이언트 버전 중 첫 번째 버전으로
  오류의 `supported` 목록에 포함되어 있습니다. 그렇지 않으면 클라이언트는 다음 예외를 발생시킵니다
  `McpException`. `-32021` 로 도착합니다 `McpMissingClientCapabilityException`,
  의 하위 클래스 `McpException`.
- **HTTP 오류는 세부 정보를 유지합니다.** `McpHttpStatusException` 에는
  `statusCode()`, `headers()`와 `body()`가 있으므로
  `WWW-Authenticate` 인증 챌린지를 확인하고 인증 흐름을 시작할 수 있습니다.
- **최신 stdio 전송은 JSON-RPC가 아닌 줄을 버립니다**, 따라서
  쓰레기 데이터만 보내는 피어가 응답이 없는 피어처럼 보입니다. 프로브는 다음과 같이 끝납니다
  `McpTimeoutException`.
- **stdio 대체 동작은 피어를 다시 시작합니다.** 두 클라이언트는
  전송을 공유하지 않으므로 레거시 클라이언트는 새 프로세스를 시작합니다. HTTP에서는
  URL을 재사용합니다.

## 예상된 미지원 항목

다음은 Java SDK 2.2.0에서 제공되지 않는 기능입니다. 테스트에서는 이를
실패가 아닌 예상된 결과로 취급합니다:

- **자동 이중 프로토콜 세대 모드.** Python의 `mode="auto"` 및 TypeScript의
  `versionNegotiation: { mode: 'auto' }` 에는 이에 해당하는 Java 기능이 없습니다. 관련
  근거는 다음에서 확인할 수 있습니다 [관찰된 SDK 동작](#observed-sdk-behavior). 따라서
  Python의 `test_sdk_auto_mode_downgrades_on_a_bare_401` 에는 Java
  에 해당하는 기능이 없습니다. 자동으로 하위 버전으로 전환하는 모드가 없습니다.
- **최신 클라이언트에서 프로토콜 버전 선택.**
- **최신 클라이언트에서 출력 스키마 검증.** `Exercise` 이 이를 수행합니다.
- **누락된 `resultType`.** 을 거부하기
  디코딩된 결과만으로는 필드가 누락되었는지 알 수 없으므로 추적 가드만이 유일한 확인 방법입니다.
- **Tasks를 포함한 확장 기능.** 다음을 참조하세요
  [카드](../../cards/java.md#tier-and-extensions).

## LangChain4j가 아닌 공식 SDK

이 테스트 모음은 `io.modelcontextprotocol.sdk:mcp`를 사용합니다. 이는
에 있는 공식 Java SDK입니다 [SDK 목록](https://modelcontextprotocol.io/docs/sdk). LangChain4j는
공식 MCP SDK가 아니며 LangChain4j 샘플은 2026-07-28 적합성을 보여 주지 않습니다.
Spring AI 2.1.0은 공식 SDK를 기반으로 하지만
을 설정하지 않으면 레거시 프로토콜을 사용합니다. 다음을 참조하세요 `protocol: MODERN`카드
[카드](../../cards/java.md#choose-the-library).

## 검증되지 않음

- **샘플 CI.** 폴더는 `.github/samples.json`에 등록되어 있으며
  `python .github/scripts/samples_ci.py --run` 로컬에서 통과했습니다 (개 테스트).
  아직 GitHub Actions에서는 실행되지 않았습니다. Maven 작업에서 피어를 시작하려면
  러너에 Python이 필요합니다.
- **macOS 및 Linux.** Windows에서만 실행했습니다. 피어와 시간 제한은
  OS에 종속되지는 않지만 로그 줄은 달라질 수 있습니다.
- **Spring AI `protocol: MODERN`.** 테스트 모음은 SDK를 직접 사용합니다.
- **`-32022`, `-32020`와 `-32021` 실제 피어에서.** 전송하는 고정된 피어가 없으므로
  이 테스트에서는 스텁 전송을 사용합니다.
- **HTTP 5xx, 405, 3xx 및 HTTP 시간 초과.** `Negotiator` 이를
  중단 상태 (`PeerUnavailable`)로 처리하지만, 이를 전송하는 고정된 피어가 없으므로 테스트도
  이를 다루지 않습니다.
- **추적에 나타나는 쓰레기 데이터 줄.** 최신 stdio 전송은 이를
  하기 전에 `RecordingTransport` 이 확인하므로 추적에는 나타나지 않습니다.
- **`modern_peer.py`.** Python SDK가 필요합니다. 이 테스트 모음은
  표준 라이브러리 `auth_error_peer.py` 를 최신 피어로 사용하므로
  Python용으로 아무것도 설치하지 않아도 됩니다.
- **Python의 다른 검사.** `RegistrationTests` 는 Python 서버의
  `x-mcp-header` 등록을 확인하고
  `test_fresh_captures_match_the_committed_traces` Python SDK를 사용해 트랜스크립트를 다시 기록합니다
  . 이 테스트 모음은 클라이언트 전용이며 둘 다 포함하지 않습니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->