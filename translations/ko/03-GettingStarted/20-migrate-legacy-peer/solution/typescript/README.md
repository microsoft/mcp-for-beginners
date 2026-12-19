# TypeScript의 이전 피어 테스트

> 이 강의는 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 강의의 이전 피어/현대 피어 테스트의 TypeScript 버전입니다.
공식 TypeScript 클라이언트를 동일한 고정 피어에 연결합니다. 피어는
[Python solution](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) 에서 사용하는 것과 같으며, 와이어에서 실행된 프로토콜
버전을 확인합니다. 테스트에서는 SDK 2.4.0이 2025-11-25로 폴백하는 경우와
연결을 거부하는 경우, 그리고 조용한 다운그레이드를 실패로 처리하는 방법을 보여 줍니다.

먼저 [lesson](../../README.md) 및
[TypeScript migration card](../../cards/typescript.md) 를 읽으세요. 두 문서에서는
이 테스트에서 확인하는 규칙을 설명합니다.

## 필요한 항목

- Node.js 26.14.0.
- Python 3.10 이상을 `PATH` as `python`에서 사용합니다. 피어는
  Python 표준 라이브러리만 사용하므로 피어를 위해 별도로 설치할 것은 없습니다. 인터프리터 이름이
  python `python3`이라면 실행 전에 `PYTHON=python3` 을 설정하세요.
  테스트를 실행하세요.

클라이언트는 `@modelcontextprotocol/client` 2.4.0으로 고정되어 있습니다. TypeScript는
6.0.3으로, `@types/node` 은 26.0.0으로 고정되어 있습니다. 이 `cross-spawn` 오버라이드는 업스트림 7.1.1 릴리스 커밋을 고정하며,
업스트림 7.1.1 릴리스 커밋을 `f408280b07671b1c24d22c7282259016da80403a`,
동일한 저장소 규칙을 따릅니다. 이 규칙은 [stateless core solution](../../../17-stateless-core/solution/typescript/README.md)
에서 사용합니다. npm은 잠금 파일의 아카이브 무결성을 확인합니다.

## 테스트 실행

이 폴더에서 실행하세요:

```powershell
npm ci
npm run build
npm test
```

예상 시간은 `tests 30`, `pass 30` 및 `fail 0` 을 포함해 15초 미만입니다. 각 테스트는
자체 피어 프로세스를 시작하고 테스트가 끝나면 중지합니다.

## 테스트 모음의 작동 방식

테스트에는 MCP 서버가 포함되어 있지 않습니다. 테스트는 다음 위치의 Python 피어를 시작합니다.
`../python` 에서 `python <peer>.py`:

| 피어 | 설명 |
| --- | --- |
| `auth_error_peer.py` | 엄격한 2026-07-28 stdio 서버입니다. `get_forecast` 에는 `WEATHER_TOKEN=let-me-in`이 필요하며, 그렇지 않으면 `-32010`을 반환합니다. 이 서버는 `initialize` 으로 응답합니다. `-32022`. |
| `legacy_peer.py` | 고정된 2025-11-25 stdio 서버입니다. `--discover-error` 응답 방식을 선택합니다. `server/discover`. |
| `broken_peer.py` | 응답하지 않거나 잘못된 데이터를 쓰는 중단된 피어입니다. |
| `http_peer.py` | 400, 401 또는 403으로 응답하는 고정된 2025-11-25 Streamable HTTP 서버입니다. `server/discover` 으로 응답합니다. |

의 헬퍼가 실습에서 필요한 작업을 수행합니다: `src` 은 실습에서 필요한 작업을 수행합니다:

- `trace.ts` stdio에서 모든 JSON-RPC 메시지를 기록합니다. (`recordTransport`) 또는
  HTTP (`recordingFetch`). `proveRevision()` 는 트레이스만으로
  실행된 버전을 판별합니다. `requireModern()` 는 `SilentDowngradeError` 를 만족하지 않으면
  성공적인 `server/discover` 이 확인되고 이후의 모든 요청에
  이 포함되었음을 `2026-07-28` 으로 `_meta`기록하지 않는 한 예외를 발생시킵니다. CI 가드로 사용하세요.
- `peers.ts` 는 피어를 시작합니다. `InPlaceStdioClientTransport` 는 비어 있는
  의 하위 클래스입니다. `StdioClientTransport`SDK 2.4.0은 기본 클래스에 대해서만 짧게 실행되는 별도의 프로세스에서 stdio 프로브를 수행하므로, 이 하위 클래스는
  프로브를 세션 프로세스에서 수행합니다. 따라서 트레이스에서 프로브를
  확인할 수 있습니다.
- `outcomes.ts` 는 다음과 같은 경우를 보고합니다. `unsupported` 피어가 기능을 알리지 않거나 도구를 나열하지 않는 경우 요청을 보내지 않습니다. 또한 요청이
  전송된 경우를 보고하며,
  `failed` 요청이 전송된 뒤 실패한 경우도 보고합니다.
- `policy.ts` 에는 실습의 권한 규칙이 들어 있으며, 해당 규칙은
  [SDK에서 관찰된 동작](#observed-sdk-behavior).

## 각 테스트가 입증하는 내용

테스트 이름은 `suite > test`.

| 테스트 | 입증하는 내용 | 규칙 |
| --- | --- | --- |
| 자동 모드의 2026-07-28 피어 > 는 2026-07-28을 검색하고 initialize는 보내지 않으며, 스키마에 유효한 구조화 콘텐츠를 받습니다. | `mode: 'auto'` 는 `getProtocolEra() === 'modern'` 및 `2026-07-28`을 제공합니다. 트레이스는 `server/discover`, `tools/list`, `tools/call`이고, 모든 요청에는 `2026-07-28` 이 포함되며, `_meta`은 `requireModern()` 을 통과합니다. | stdio: 두 시대를 모두 지원하는 클라이언트 "**해야 합니다** 을 사용해 프로브한 후 다른 요청을 보내야 합니다" `server/discover` 을 전송하기 전에 프로브해야 합니다" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| 자동 모드의 2026-07-28 피어 > 는 기본 StdioClientTransport를 사용해 별도 프로세스에서 프로브하므로 세션 트레이스로는 프로토콜 시대를 입증할 수 없습니다. | 기본 `StdioClientTransport`을 사용하면 세션 트레이스는 `tools/list`에서 시작하므로 `proveRevision()` 은 `unproven` 및 `requireModern()` 를 반환하고 예외를 발생시킵니다. 하지만 `getProtocolEra()` 은 `modern`. | 실습: 기록한 와이어 트레이스로 프로토콜 시대를 입증하세요 |
| 자동 모드의 2025-11-25 피어 > 서버의/discover가 method-not-found, invalid-params, 구현 정의 오류 또는 빈 결과를 반환하면 initialize로 폴백합니다. (개 테스트에서) | `-32601`, `-32602`, `-32000` 그리고 빈 결과 모두 `initialize` 에서 `2025-11-25`으로 폴백합니다. 호출은 여전히 작동하지만 `requireModern()` 는 예외를 발생시킵니다. | stdio: "폴백은 **안 됩니다** 특정 오류 코드 하나만을 기준으로 해서는 안 됩니다" |
| 자동 모드의 2025-11-25 피어 > 기본 StdioClientTransport가 별도 프로세스에서 프로브하면 initialize는 표시되지만 프로브는 표시되지 않습니다. | 별도 프로브를 사용하면 세션 트레이스에 `initialize` 및 `notifications/initialized` 이 표시되며, `server/discover`. | 는 표시되지 않습니다. 위의 실습과 동일합니다. |
| 조용한 다운그레이드는 실패해야 합니다 > 핀 모드는 initialize 전에 2025-11-25 피어를 거부합니다. | `{ pin: '2026-07-28' }` 는 다음과 함께 거부합니다: `SdkError` 코드 `EraNegotiationFailed`. 전송된 것은 `server/discover` 뿐입니다. | [버전 관리](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): 최신 클라이언트와 레거시 서버의 조합: "stdio에서 클라이언트는 **해야 합니다** 을 보내야 합니다 `server/discover` 결정적인 실패를 위해 먼저" |
| 조용한 다운그레이드는 실패해야 합니다 > 별도 프로브를 사용하는 핀 모드는 세션 자체의 프로세스를 시작하지 않습니다. | 별도 프로브를 사용하면 세션 프로세스가 아무것도 보내기 전에 핀 모드가 실패합니다. | 위와 같은 버전 관리 규칙 |
| 조용한 다운그레이드는 실패해야 합니다 > 기본 모드는 프로브 없이 2025-11-25를 사용하며, 트레이스 가드가 이를 감지합니다. | 기본 모드는 (`'legacy'`) 을 전송하고 `initialize` 에서 연결되며 호출이 작동합니다. 이를 감지하는 것은 `2025-11-25`뿐입니다. `requireModern()` 실습: 실습의 트레이스 가드 | 조용한 다운그레이드는 실패해야 합니다 |
| 기본 모드는 2026-07-28만 지원하는 피어와 연결할 때 명확하게 실패합니다. > 엄격한 피어는 | 를 사용해 거부하고 `initialize` 및 `UnsupportedProtocolVersionError` (`-32022`) 을 반환하므로 `supported: ['2026-07-28']`가 거부합니다. `connect()` 버전 관리 | [: 레거시 클라이언트와 최신 서버의 조합은 실패하며 오류 코드는 구현 정의입니다. 최신 버전만 지원하는 서버는](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)해야 합니다 "**이 반환하는 오류에 지원하는 프로토콜 버전을 명시해야 합니다** 요청에 대해 반환하는 모든 오류에 지원되는 프로토콜 버전을 명시해야 합니다 `initialize` 요청" |
| 프로브에 응답하지 않는 피어 > 는 자동 모드에서 500ms 프로브 시간 초과 후 stdio에서 레거시로 간주됩니다. | 이내에 응답이 없으면 `probe.timeoutMs` 으로 폴백합니다. `initialize`. | stdio: "합리적인 시간 초과 내에 응답하지 않으면 서버는 레거시입니다" |
| 프로브에 응답하지 않는 피어 > 는 폴백하는 대신 핀 모드에서 실패합니다. | 동일한 무응답은 핀 모드에서 다음과 함께 거부됩니다: `EraNegotiationFailed` 위와 같은 버전 관리 규칙: 결정적으로 실패 | 프로브에 응답하지 않는 피어 |
| 피어가 중단되면 제한 시간 내에 실패합니다. > 무응답, 잘못된 데이터 (중단된 피어는) | 와 함께 거부되고 `SdkError` 코드로 `RequestTimeout` 프로브 및 요청 시간 초과 내에 처리됩니다. 트레이스는 `unproven`. | 실습: 모든 대기에 제한 시간을 설정하세요 |
| 인증은 Streamable HTTP에서 프로토콜 시대를 선택하는 데 사용되지 않습니다 > 프로브에 대한 401 응답은 연결을 거부합니다() 그리고 initialize를 보내지 않습니다 | 401 응답은 `SdkHttpError` 코드로 `ClientHttpAuthentication`거부됩니다. 상태 코드는 401입니다. 유일한 HTTP 통신은 프로브입니다. | 실습: 401과 403은 [권한 부여](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)에서 비롯되며, 버전 관리와는 무관합니다 |
| 인증은 Streamable HTTP에서 프로토콜 시대를 선택하는 데 사용되지 않습니다 > 프로브에 대한 insufficient_scope 가 포함된 403 응답은 InsufficientScopeError로 전달되며 initialize를 보내지 않습니다 | 가 포함된 403 응답은 `WWW-Authenticate: Bearer error="insufficient_scope"` 와 함께 거부됩니다. 이는 `InsufficientScopeError`가 아닙니다 `SdkError`은 없습니다. `initialize`. | 위와 동일합니다 |
| 인증은 Streamable HTTP에서 프로토콜 시대를 선택하는 데 사용되지 않습니다 > 프로브에 대한 헤더가 없는 403 응답은 ClientHttpForbidden으로 거부됩니다. | 해당 헤더가 없는 403 응답은 `SdkHttpError` 코드로 `ClientHttpForbidden`거부됩니다. 테스트에서는 로컬 `fetch` 스텁으로 프로브에 응답합니다. | 위와 동일합니다 |
| Streamable HTTP에서 서비스 중단은 프로토콜 시대의 증거가 아닙니다 > 프로브에 대한 500 응답은 EraNegotiationFailed로 거부됩니다 | 500 응답은 `SdkHttpError` 코드로 `EraNegotiationFailed`거부됩니다. 상태 코드는 500입니다. 스텁을 사용합니다. | 실습: 서비스 중단은 프로토콜 시대의 증거가 아닙니다 |
| Streamable HTTP에서 서비스 중단은 프로토콜 시대의 증거가 아닙니다 > 프로브 시간 초과까지 응답이 없으면 RequestTimeout으로 거부됩니다 | 응답이 없는 프로브는 `SdkError` 코드로 `RequestTimeout` HTTP에서 거부됩니다. 폴백하지 않습니다. 스텁을 사용합니다. | 위와 동일합니다 |
| 프로브에 대한 빈 400 응답 > 은 자동 모드에서 2025-11-25로 폴백합니다 | 빈 400 응답은 `initialize`으로 폴백한 다음 `tools/list` 및 `tools/call` 이 작동합니다. | Streamable HTTP: 400 응답에서 클라이언트는 "**해야 합니다** 응답 본문을 확인해야 합니다". 본문이 비어 있으면 "다음으로 폴백합니다 `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| 프로브에 대한 빈 400 응답 > 은 폴백하는 대신 핀 모드에서 실패합니다 | 동일한 400 응답은 `EraNegotiationFailed` 으로 거부됩니다. | 위와 동일합니다 |
| 지원되지 않음은 실패가 아닙니다 > 누락된 기능과 도구를 지원되지 않는 항목으로 보고하며, 해당 요청을 보내지 않습니다 | `resources` 및 `get_alerts` 은 `unsupported`입니다. 어느 쪽도 `resources/list` 또는 `tools/call` 전송되지 않습니다. | 실습: 지원되지 않음과 실패에는 서로 다른 해결 방법이 필요합니다 |
| 권한 오류는 실패이며, 절대로 다운그레이드해서는 안 됩니다 > 거부된 tools/호출은 실패로 처리되고 세션은 2026-07-28을 유지합니다 | `-32010` 에 대한 `tools/call` 은 `failed`이므로 프로토콜 시대는 `modern`으로 유지되고 `initialize` 는 전송되지 않습니다. 토큰이 있으면 호출은 `ok`. | 실습: 다운그레이드하지 말고 자격 증명을 수정하세요 |
| 권한 오류는 실패이며, 절대로 다운그레이드해서는 안 됩니다 > SDK 2.4.0 자동 모드는 거부된 stdio 프로브를 레거시로 간주하고 initialize를 전송합니다 | 를 사용하면 `--guard-discover`프로브는 `-32010`을 반환하고 `'auto'` 그래도 전송합니다. `initialize` SDK 동작을 기록합니다. | stdio의 문언 그대로: "그 밖의 모든 오류 ... 서버는 레거시입니다" |
| 권한 오류는 실패이며, 절대로 다운그레이드해서는 안 됩니다 > 실습의 가드는 initialize 전에 거부된 stdio 프로브를 차단합니다 | `refusePermissionFallback()` 는 `connect()` 와 함께 거부되며 `PermissionDeniedError` 가 전송되기 전에 `initialize` 을 보냅니다. | 실습: 문언을 의도적으로 따르지 않는 부분 |
| 권한 오류는 실패이며, 절대로 다운그레이드해서는 안 됩니다 > 핀 모드에서도 initialize 전에 거부된 stdio 프로브를 차단합니다 | 핀 모드는 `EraNegotiationFailed`와 함께 거부되며, 전송된 것은 `server/discover` 뿐입니다. | 위와 같은 버전 관리 규칙: 결정적으로 실패 |
| 출력 스키마를 위반하는 구조화된 콘텐츠 > 클라이언트에서 거부되고 실패로 보고된다 (최신, 레거시) | 에서는 `--bad-output`, `callTool()` 에서 예외가 발생한다 `ProtocolError` `-32602` 두 세대 모두에서 "구조화된 콘텐츠가 도구의 출력 스키마와 일치하지 않습니다"라는 오류가 발생한다. 잘못된 콘텐츠가 전송되므로 도구는 실제로 실행된 것이다. | [도구](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): "서버는 <strong>반드시</strong> 이 스키마를 따르는 구조화된 결과를 제공해야 한다"고 규정하고, "클라이언트는 **하는 것이 좋으며** 이 스키마에 따라 구조화된 결과를 검증해야 한다"고 규정한다 |
| 출력 스키마를 위반하는 구조화된 콘텐츠 > callTool이() listTools보다 먼저 실행되면 SDK 2.4.0에서 검사하지 않는다() | 앞선 호출이 없으면 `listTools()`, `callTool()` 오류 없이 잘못된 콘텐츠를 반환한다. SDK의 동작을 기록한다. | 위와 동일 |

## 관찰된 SDK 동작

다음은 SDK 2.4.0, Node.js 26.14.0
및 Python 3.13.14를 사용해 2026-12-05에 Windows에서 테스트를 실행한 결과다.

- **stdio 프로브는 별도의 프로세스에서 실행된다.** 기본
  `StdioClientTransport` 는 수명이 짧은 두 번째 프로세스에서 프로브를 실행하므로, 사용자의
  세션 추적 로그에는 표시되지 않는다 `server/discover`. 같은 하위 클래스를 사용하세요. 예를 들어
  `InPlaceStdioClientTransport`, 프로브를 동일한 추적 로그에 포함해야 하는 경우에 사용할 수 있다.
- **HTTP의 인증은 실행 방식을 선택하지 않는다.** 401 응답은
  `SdkHttpError(ClientHttpAuthentication)` 빈 403 응답은
  `SdkHttpError(ClientHttpForbidden)`. 다음과 같이
  `error="insufficient_scope"` 포함된 403 응답은 `InsufficientScopeError` 대신 다음을 반환한다. 이때
  전송 계층의 범위 단계적 인증 경로는 구성된
  OAuth 공급자가 없으면 이를 예외로 발생시키며, 오류는 `connect()` 변경 없이 전달된다. 403을 처리한다면 둘 다 잡아야 한다.
  Python SDK 2.3.0은 응답 본문이 없는 401에서 대체 동작을 수행하지만, TypeScript SDK
  2.4.0은 그렇지 않다.
- **stdio 프로브의 권한 오류는 실행 방식을 선택한다.** `'auto'`
  는 `-32010` 다른 미인식 오류와 동일하게 처리하고 `initialize`.
  이는 stdio 규칙을 문언 그대로 따르지만, 실제 문제를 감춘다.
  고정 모드를 사용하거나 다음과 같은 가드를 사용하세요. `refusePermissionFallback()`.
- **출력 검증에는 미리 채워진 캐시가 필요하다.** `callTool()` 는
  `structuredContent` 이전에 `outputSchema` 호출되어 캐시된
  `listTools()`를 두 실행 방식 모두에서 검증한다. 해당 호출이 없으면 검증하지 않는다. 그래서
  도구 목록을 `tryTool()` 먼저 가져온다.
- **응답이 없는 stdio 피어는 다음 결과로 이어진다 `initialize`.** stdio 프로브가 아무 응답도 하지 않으면
  레거시로 간주되므로 `'auto'` 다음을 전송하고 `initialize` 이후 다음 오류로 시간 초과된다
  `RequestTimeout`. 다음을 전달해 `{ timeout }` 에 `connect()` 기다리는 시간을 제한하세요.

## 다루지 않은 항목

**검증되지 않음:**

- **Linux 및 macOS.** 테스트 모음은 Windows에서만 실행되었다. 샘플 CI에서는 Linux에서 실행되지만, 아직 실제 CI 실행은
  한 번도 이루어지지 않았다.
- **의 `-32022` 수정 재시도.** Python 테스트 모음은 클라이언트가
  다음에 서로 지원하는 버전으로 한 번 재시도하는지 확인한다 `-32022`. 이 포트에서는 그렇게 하지 않는다. 그렇게 하려면
  알 수 없는 버전을 먼저 제시하는 클라이언트가 필요하기 때문이다. SDK의
  `supportedProtocolVersions` 옵션으로 가능할 수도 있지만, 시도해 보지는 않았다.
- **`-32020` 및 `-32021` 프로브에서.** 이를 전송하는 고정 피어가 없으므로
  SDK가 이를 처리하는 방식은 테스트하지 않았다.
- **공개 `npm ci`.** 잠금 파일에는
  다른 커밋된 잠금 파일에서 사용하는 내부 npm 프록시가 기록되어 있다. `npm ci` 공개 레지스트리에서 가져오는 작업은
  실행되지 않았다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->