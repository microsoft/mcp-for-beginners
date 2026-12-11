# TypeScript의 오래된 피어 연습

> 이 강의는 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 강의의 오래된 피어/최신 피어 연습의 TypeScript 버전입니다.
공식 TypeScript 클라이언트를
[Python 솔루션](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) 에서 사용하는 동일한 고정 피어에 연결한 다음, 와이어에서 어떤 프로토콜
리비전이 실행되었는지 보여줍니다. 테스트는 SDK 2.4.0이 언제 2025-11-25로 폴백하는지, 언제
요청을 거부하는지, 그리고 조용한 다운그레이드를 실패하게 만드는 방법을 보여줍니다.

먼저 [강의](../../README.md) 와
[TypeScript 마이그레이션 카드](../../cards/typescript.md) 를 읽어 보세요. 이 자료에서는 테스트가 확인하는
규칙을 설명합니다.

## 준비물

- Node.js 26.14.0.
- 의 `PATH` 로 `python`Python 3.10 이상. 피어는
  Python 표준 라이브러리만 사용하므로, 피어용으로 따로 설치할 것은 없습니다. 인터프리터 이름이
  라면 `python3`을 설정하고 `PYTHON=python3` 실행하세요.
  테스트를

클라이언트는 `@modelcontextprotocol/client` 2.4.0으로 고정되어 있습니다. TypeScript는
6.0.3으로, `@types/node` 은 26.0.0으로 고정되어 있습니다. `cross-spawn` 재정의 항목은
업스트림 7.1.1 릴리스 커밋을 `f408280b07671b1c24d22c7282259016da80403a`,
가리키며, 이는 [상태 비저장 코어 솔루션](../../../17-stateless-core/solution/typescript/README.md)
과 동일한 저장소 규칙을 따릅니다. npm은 잠금 파일의 아카이브 무결성을 확인합니다.

## 테스트 실행

이 폴더에서 다음을 실행하세요.

```powershell
npm ci
npm run build
npm test
```

예상 시간은 `tests 30`, `pass 30` 및 `fail 0` 를 포함해 15초 미만입니다. 각 테스트는
자체 피어 프로세스를 시작하고 테스트가 끝나면 종료합니다.

## 테스트 구성

테스트에는 MCP 서버가 포함되어 있지 않습니다. 테스트는 다음에서 Python 피어를 시작합니다.
`../python` 의 `python <peer>.py`:

| 피어 | 설명 |
| --- | --- |
| `auth_error_peer.py` | 엄격한 2026-07-28 stdio 서버입니다. `get_forecast` 에는 `WEATHER_TOKEN=let-me-in`이 필요하며, 그렇지 않으면 `-32010`을 반환합니다. 다음으로 응답합니다. `initialize` 을 사용합니다. `-32022`. |
| `legacy_peer.py` | 고정된 2025-11-25 stdio 서버입니다. `--discover-error` 응답 방식을 선택합니다. `server/discover`. |
| `broken_peer.py` | 응답이 없거나 잘못된 데이터를 쓰는 종료된 피어입니다. |
| `http_peer.py` | 400, 401 또는 403으로 응답하는 고정된 2025-11-25 Streamable HTTP 서버입니다. `server/discover` 로 응답합니다. |

의 헬퍼가 `src` 실습을 수행합니다.

- `trace.ts` stdio에서 모든 JSON-RPC 메시지를 기록합니다. (`recordTransport`) 또는
  HTTP (`recordingFetch`). `proveRevision()` 트레이스만으로
  어떤 리비전이 실행되었는지 판별합니다. `requireModern()` 를 던집니다. `SilentDowngradeError` 다음 조건이 아니면
  성공한 `server/discover` 그리고 이후의 모든 요청에
  가 포함되었음을 `2026-07-28` 확인합니다. `_meta`CI 가드로 사용하세요.
- `peers.ts` 피어를 시작합니다. `InPlaceStdioClientTransport` 는 빈
  의 서브클래스입니다. `StdioClientTransport`SDK 2.4.0은 기본 클래스에서만 stdio 프로브를 수명이 짧은 별도 프로세스에서 실행하므로, 이 서브클래스를 사용하면
  트레이스에서 확인할 수 있는 세션 프로세스에서
  프로브를 실행합니다.
- `outcomes.ts` 는 피어가 `unsupported` 기능을 알리지 않거나 도구를 나열하지 않을 때
  요청을 보내지 않고 이를 보고합니다. 요청을 보냈다가 실패한 경우에는
  `failed` 를 보고합니다.
- `policy.ts` 에는 실습의 권한 규칙이 담겨 있으며, 이 규칙은
  [SDK에서 관찰된 동작](#observed-sdk-behavior).

## 에서 설명합니다.

테스트 이름은 `suite > test`.

| 테스트 | 검증 내용 | 규칙 |
| --- | --- | --- |
| 자동 모드의 2026-07-28 피어 > 2026-07-28을 검색하고 initialize를 보내지 않으며, 스키마에 맞는 구조화된 콘텐츠를 반환합니다. | `mode: 'auto'` 는 `getProtocolEra() === 'modern'` 와 `2026-07-28`를 제공합니다. 트레이스는 `server/discover`, `tools/list`, `tools/call`이며, 모든 요청에 `2026-07-28` 가 포함되고 `_meta`가 `requireModern()` 통과합니다. | stdio: 두 시대를 지원하는 클라이언트 "**해야 합니다.** 로 프로브해야 하며, `server/discover` 다른 요청을 보내기 전에" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| 자동 모드의 2026-07-28 피어 > 기본 StdioClientTransport로 별도 프로세스에서 프로브하므로 세션 트레이스로는 프로토콜 시대를 입증할 수 없습니다. | 기본 `StdioClientTransport`을 사용하면 세션 트레이스는 `tools/list`에서 시작하므로 `proveRevision()` 은 `unproven` 을 반환하고 `requireModern()` 오류를 던집니다. 이는 `getProtocolEra()` 이 `modern`. | 연습: 기록한 와이어 트레이스로 프로토콜 시대를 입증 |
| 자동 모드의 2025-11-25 피어 > 서버의/검색에서 method-not-found, invalid-params, 구현 정의 오류 또는 빈 결과가 발생하면 initialize로 폴백합니다. (개의 테스트에서) | `-32601`, `-32602`, `-32000` 와 빈 결과 모두 `initialize` 에서 `2025-11-25`로 폴백합니다. 호출은 여전히 성공하지만 `requireModern()` 오류를 던집니다. | stdio: "폴백은 **해서는 안 됩니다.** 특정 오류 코드 하나를 기준으로 삼아서는 안 된다" |
| 자동 모드의 2025-11-25 피어 > 기본 StdioClientTransport가 별도 프로세스에서 프로브할 때 initialize는 표시되지만 프로브는 표시되지 않습니다. | 별도 프로세스 프로브를 사용하면 세션 트레이스에 `initialize` 와 `notifications/initialized` 가 표시되고 `server/discover`. | 연습은 위와 같습니다. |
| 조용한 다운그레이드가 실패합니다. > 고정 모드는 initialize 전에 2025-11-25 피어를 거부합니다. | `{ pin: '2026-07-28' }` 다음 오류로 거부합니다. `SdkError` 코드 `EraNegotiationFailed`입니다. 전송된 것은 `server/discover` 뿐입니다. | [버전 관리](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): 최신 클라이언트와 레거시 서버의 조합: "stdio에서 클라이언트는 **해야 합니다.** 을 먼저 보내 `server/discover` 결정적으로 실패하도록 해야 합니다" |
| 조용한 다운그레이드가 실패합니다. > 별도 프로세스 프로브를 사용하는 고정 모드에서는 세션 자체의 프로세스가 시작되지 않습니다. | 별도 프로세스 프로브를 사용하면 세션 프로세스가 아무것도 보내기 전에 고정 모드가 실패합니다. | 버전 관리, 위와 같음 |
| 조용한 다운그레이드가 실패합니다. > 기본 모드는 프로브 없이 2025-11-25를 사용하며, 트레이스 가드가 이를 포착합니다. | 기본 모드는 (`'legacy'`) 을 먼저 보내고 `initialize` 에서 연결하며, 호출은 성공합니다. 이를 알아채는 것은 `2025-11-25`뿐입니다. `requireModern()` 연습: 실습의 트레이스 가드 | 조용한 다운그레이드가 실패합니다. |
| 기본 모드는 2026-07-28만 지원하는 피어에 대해 큰 오류를 발생시킵니다. > 엄격한 피어는 | 를 `initialize` 와 `UnsupportedProtocolVersionError` (`-32022`) 로 거부하므로 `supported: ['2026-07-28']`가 거부합니다. `connect()` 버전 관리 | [: 레거시 클라이언트와 최신 서버의 조합은 실패하며, 오류 코드는 구현에 따라 달라집니다. 최신 버전만 지원하는 서버는](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)반환하는 모든 오류에서 지원하는 프로토콜 버전을 "**명시해야 합니다.** 요청" `initialize` 프로브에 응답하지 않는 피어 |
| 자동 모드에서 500ms 프로브 제한 시간이 지난 뒤 stdio에서 레거시로 간주됩니다. > 내에 응답이 없으면 | 로 폴백합니다. `probe.timeoutMs` stdio: "합리적인 제한 시간 안에 응답하지 않으면 서버는 레거시다" `initialize`. | 프로브에 응답하지 않는 피어 |
| 폴백하지 않고 고정 모드에서 실패합니다. > 같은 무응답은 고정 모드에서 | 오류로 거부됩니다. `EraNegotiationFailed` 버전 관리, 위와 같음: 결정적으로 실패 | 프로브에 응답하지 않는 피어 |
| 피어가 종료된 경우 제한 시간 안에 실패합니다. > 응답이 없거나 잘못된 데이터 (종료된 피어는) | 로 거부됩니다. `SdkError` 코드 `RequestTimeout` 프로브 및 요청 제한 시간 내에 발생합니다. 트레이스는 `unproven`. | 연습: 모든 대기에 제한 시간 설정 |
| 인증은 Streamable HTTP에서 프로토콜 시대를 선택하지 않습니다. > 프로브에서 401 응답을 받으면 연결이 거부되고() initialize는 전송되지 않습니다. | 401 응답은 `SdkHttpError` 코드 `ClientHttpAuthentication`와 상태 401로 거부됩니다. 유일한 HTTP 교환은 프로브입니다. | 연습: 401 및 403은 [인증](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)에서 발생하며 버전 관리와는 관계없습니다. |
| 인증은 Streamable HTTP에서 프로토콜 시대를 선택하지 않습니다. > 프로브에서 insufficient_scope 가 포함된 403 응답을 받으면 InsufficientScopeError가 전파되고 initialize는 전송되지 않습니다. | 가 포함된 403 응답은 `WWW-Authenticate: Bearer error="insufficient_scope"` 오류로 거부되며, 이는 `InsufficientScopeError`가 아닙니다. 어떤 `SdkError`도 전송되지 않습니다. `initialize`. | 위와 같음 |
| 인증은 Streamable HTTP에서 프로토콜 시대를 선택하지 않습니다. > 프로브에서 헤더 없는 403 응답을 받으면 ClientHttpForbidden으로 거부됩니다. | 해당 헤더가 없는 403 응답은 `SdkHttpError` 코드 `ClientHttpForbidden`로 거부됩니다. 테스트에서는 로컬 `fetch` 스텁으로 프로브에 응답합니다. | 위와 같음 |
| Streamable HTTP에서 서비스 장애는 프로토콜 시대를 판별하는 근거가 아닙니다. > 프로브에서 500 응답을 받으면 EraNegotiationFailed로 거부됩니다. | 500 응답은 `SdkHttpError` 코드 `EraNegotiationFailed`와 상태 500으로 거부됩니다. 스텁을 사용합니다. | 연습: 서비스 장애는 프로토콜 시대를 판별하는 근거가 아닙니다. |
| Streamable HTTP에서 서비스 장애는 프로토콜 시대를 판별하는 근거가 아닙니다. > 프로브 제한 시간 내에 응답이 없으면 RequestTimeout으로 거부됩니다. | 응답이 없는 프로브는 `SdkError` 코드 `RequestTimeout` 로 HTTP에서 거부됩니다. 폴백하지 않습니다. 스텁을 사용합니다. | 위와 같음 |
| 프로브에 대한 빈 400 응답 > 자동 모드에서 2025-11-25로 폴백합니다. | 빈 400 응답은 `initialize`로 폴백한 다음 `tools/list` 와 `tools/call` 가 정상 작동합니다. | Streamable HTTP: 400 응답에서 클라이언트는 "**해야 합니다.** 응답 본문을 확인해야 하며, 본문이 비어 있으면 " `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| 프로브에 대한 빈 400 응답 > 폴백하지 않고 고정 모드에서 실패합니다. | 같은 400 응답은 `EraNegotiationFailed` 으로 고정 모드에서 거부됩니다. | 위와 같음 |
| 지원되지 않음은 실패가 아닙니다. > 누락된 기능과 누락된 도구를 지원되지 않음으로 보고하며, 해당 요청을 보내지 않습니다. | `resources` 와 `get_alerts` 는 `unsupported`입니다. 어느 쪽도 `resources/list` 도 `tools/call` 전송되지 않습니다. | 연습: 지원되지 않음과 실패에는 서로 다른 해결책이 필요합니다. |
| 권한 오류는 실패이지, 다운그레이드 사유가 아닙니다. > 도구 호출이 거부되면/실패로 처리되며 세션은 2026-07-28을 유지합니다. | `-32010` 에 대한 `tools/call` 은 `failed`이고, 프로토콜 시대는 `modern`로 유지되며 `initialize` 는 전송되지 않습니다. 토큰을 사용하면 호출은 `ok`. | 연습: 자격 증명을 수정하고, 다운그레이드하지 마세요. |
| 권한 오류는 실패이지, 다운그레이드 사유가 아닙니다. > SDK 2.4.0 자동 모드는 거부된 stdio 프로브를 레거시로 간주하고 initialize를 전송합니다. | 을 사용하면 `--guard-discover`프로브는 `-32010`를 받고 `'auto'` 은 그래도 `initialize` 를 전송합니다. SDK 동작을 기록합니다. | 문자 그대로의 stdio 규칙: "그 밖의 모든 오류 ... 서버는 레거시다" |
| 권한 오류는 실패이지, 다운그레이드 사유가 아닙니다. > 실습의 가드는 거부된 stdio 프로브가 initialize보다 먼저 전송되는 것을 막습니다. | `refusePermissionFallback()` 는 `connect()` 로 거부하고 `PermissionDeniedError` 전에 `initialize` 가 전송됩니다. | 연습: 문언에서 의도적으로 벗어난 실습의 동작 |
| 권한 오류는 실패이지, 다운그레이드 사유가 아닙니다. > 고정 모드에서도 거부된 stdio 프로브가 initialize보다 먼저 전송되는 것을 막습니다. | 고정 모드는 `EraNegotiationFailed`로 거부하며, 전송된 것은 `server/discover` 뿐입니다. | 버전 관리, 위와 같음: 결정적으로 실패 |
| 출력 스키마를 위반하는 구조화된 콘텐츠 > 클라이언트가 거부하고 실패로 보고합니다 (현대, 레거시) | 사용하면 `--bad-output`, `callTool()` 발생합니다 `ProtocolError` `-32602` 두 시대 모두에서 "Structured content does not match the tool's output schema"라는 오류가 발생합니다. 잘못된 콘텐츠가 전송되었으므로 도구는 실제로 실행된 것입니다. | [도구](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): 서버는 <strong>반드시</strong> 이 스키마에 부합하는 구조화된 결과를 제공해야 한다"고 하고, "클라이언트는 **하는 것이 좋습니다** 이 스키마에 따라 구조화된 결과를 검증해야 한다"고 합니다 |
| 출력 스키마를 위반하는 구조화된 콘텐츠 > callTool이() listTools보다 먼저 실행될 때 SDK 2.4.0에서는 검사되지 않습니다() | 앞서 `listTools()`, `callTool()` 오류 없이 잘못된 콘텐츠를 반환합니다. SDK 동작을 기록합니다. | 위와 동일 |

## 관찰된 SDK 동작

다음은 2026-12-05에 SDK 2.4.0 및 Node.js 26.14.0을 사용해 실행한 테스트에서 나온 결과입니다
또한 Windows에서 Python 3.13.14를 사용했습니다.

- **stdio 프로브는 별도의 프로세스에서 실행됩니다.** 기본
  `StdioClientTransport` 프로브는 수명이 짧은 두 번째 프로세스에서 실행되므로
  세션의 추적에는 표시되지 않습니다 `server/discover`. 같은 추적에서 프로브를 실행해야 한다면 다음과 같은 하위 클래스를 사용하세요
  `InPlaceStdioClientTransport`처럼요
- **HTTP 인증에서는 어떤 시대도 선택되지 않습니다.** 401 응답은
  `SdkHttpError(ClientHttpAuthentication)` 일반적인 403 응답은
  `SdkHttpError(ClientHttpForbidden)`다음을 포함한 403 응답은
  `error="insufficient_scope"` 을 반환합니다 `InsufficientScopeError` 대신 다음을 반환합니다. 이때
  전송 계층의 scope 단계적 인증 경로는
  OAuth 공급자를 구성하지 않은 경우 해당 오류를 발생시키며, 오류는 `connect()` 변경 없이 전달됩니다. 다음 두 경우를 모두 처리하세요
  403을 처리하는 경우입니다. Python SDK 2.3.0은 일반적인 401 응답에서 대체 동작을 수행하지만 TypeScript SDK
  2.4.0은 그렇지 않습니다.
- **stdio 프로브에서 발생한 권한 오류는 시대를 선택합니다.** `'auto'`
  은 `-32010` 다른 인식되지 않는 오류와 마찬가지로 처리하고 `initialize`.
  이는 stdio 규칙의 문언에는 부합하지만 실제 문제를 숨깁니다.
  고정 모드를 사용하거나 다음과 같은 가드를 사용하세요 `refusePermissionFallback()`.
- **출력 검증에는 미리 채워진 캐시가 필요합니다.** `callTool()` 검증합니다
  `structuredContent` 에 대해 `outputSchema` 앞선 호출에서 캐시된
  `listTools()`두 시대 모두에서 그렇습니다. 해당 호출이 없으면 검증하지 않습니다. 이것이 바로
  그 이유로 `tryTool()` 도구를 먼저 나열합니다
- **응답하지 않는 stdio 피어는 `initialize`.** stdio 프로브에서 응답이 없으면 레거시로 간주하므로
  전송하고 `'auto'` 그런 다음 시간 초과가 발생하며 오류는 `initialize` 입니다
  `RequestTimeout`을 전달하여 `{ timeout }` 에 `connect()` 대기 시간을 제한하세요

## 검증 범위 외

**검증되지 않음:**

- **Linux 및 macOS.** 테스트 모음은 Windows에서만 실행되었습니다. 샘플 CI에서는 이를
  Linux에서 실행하지만, 아직 실제로 실행한 CI 작업은 없습니다.
- **의 `-32022` 수정 재시도.** Python 테스트 모음은 클라이언트가 한 번 재시도하는지 확인합니다
  양측이 지원하는 버전으로 `-32022`이 포트는 그렇게 하지 않습니다. 그렇게 하려면
  SDK의
  `supportedProtocolVersions` 옵션으로 가능할 수도 있지만, 시도해 보지는 않았습니다.
- **`-32020` 및 `-32021` 프로브에서.** 전송하는 고정된 피어가 없으므로
  SDK가 이를 처리하는 방식은 테스트하지 않았습니다.
- **공개 `npm ci`.** lockfile에는 다음에서 사용하는 내부 npm 프록시가 기록되어 있습니다
  다른 커밋된 lockfile들 `npm ci` 공개 레지스트리에서 가져오는 동작은
  실행되지 않았습니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->