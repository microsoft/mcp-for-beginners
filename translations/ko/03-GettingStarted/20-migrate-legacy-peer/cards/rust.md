# Rust 마이그레이션 카드

> 이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 카드를 사용해 Rust MCP 피어를 2025-11-25 개정판에서
공식 SDK를 사용하는 2026-07-28로 `rmcp` 3.12.1. 클라이언트가 개정판을
선택하는 방법, MRTR을 인식하는 응답 유형, 서버 상태가
저장되는 위치를 다룹니다. 확장 기능 연습은 없습니다.

소스 링크는
[`rmcp-v3.12.1` 태그](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
를 가리킵니다. 경로는 다음을 기준으로 합니다: `crates/rmcp/src`.

## 진입점 선택

- **클라이언트는.** `ServiceExt::serve` 기존 `initialize`
  핸드셰이크를 (`service/client.rs`(746행))계속 실행합니다. 2026-07-28을 사용하려면
  `ClientServiceExt::serve_with_lifecycle` (768행) 의
  `ClientLifecycleMode` (749~762행)을 호출합니다.
  [rmcp-v3.0.0 릴리스 노트](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  클라이언트는 이 수명 주기를 명시적으로 선택한다고 설명합니다.( `serve_with_lifecycle` 및
  `ClientLifecycleMode::Discover` 또는 `Auto`".
- **서버는.** 지원하는 버전을 다음에서 반환합니다:
  `ServerHandler::supported_protocol_versions`목록에 버전이 없으면
  핸드셰이크 중에 rmcp는 `initialize` 를 거부하며 `-32022`
  (`service/server.rs`, `negotiate_protocol_version`478~505행)에 나와 있습니다.
  HTTP에서는 `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (에서 이름이 바뀐 `with_stateful_mode` 을 사용합니다.
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover와 Auto가 개정판을 선택하는 방식

두 모드 모두 먼저 `server/discover` 를 통해 `discover_startup`
(`service/client.rs`1070~1190행):

- 요청의 `_meta` 은 각 항목을 차례로 지정합니다: `preferred_versions` 의 항목을 차례로 지정합니다.
  의 버전은 `ClientConfig::with_protocol_version` 여기서 사용되지 않습니다.
- 에서 `DiscoverResult`rmcp는 서버가
  나열한 버전 중 우선순위가 가장 높은 것을 선택합니다 (`select_protocol_version`(326행))일치하는 버전이 없으면
  를 반환합니다 `NoCompatibleProtocolVersion` ((1126행))비어 있으면
  `preferred_versions` 를 반환합니다 `NoPreferredProtocolVersion` ((1083행)).
- 에서는 `-32022`rmcp가 오류에
  `data.supported` 나열된 다음 우선순위 버전으로 다시 시도하거나 `NoCompatibleProtocolVersion`
  ((1169행)을 반환합니다).
- 성공 응답이 `DiscoverResult`이 아닌 경우(예: `{}`)에는
  `ExpectedInitResult` ((1143행)을 반환합니다). 어느 모드도 대체 동작으로 전환하지 않습니다.
- 상관관계가 있는 다른 JSON-RPC 오류가 발생하면 피어를 레거시로 판단합니다 ((1187행)),
  와 `-32021` 는 `-32020`현대 버전의 거부 응답이므로 예외입니다
  (`is_modern_rejection_code`(973행)). 전송 오류는 반환되며, 레거시로
  취급되지 않습니다.
- Streamable HTTP에서 `server/discover` 에 대한 4xx 응답은 상관관계가 있는
  JSON-RPC 오류가 됩니다. rmcp는 서버 자체 오류를 유지하거나, 본문이 비었거나 일반 텍스트이면 `-32600`
  오류를 생성합니다. 401 및 403은 전송 오류로 유지됩니다
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  (412~454행)).

모드 간 차이는 그다음 동작뿐입니다 (`service/client.rs`,
(886~964행)):

- **`Initialize`** 는 `server/discover`를 전혀 보내지 않습니다. 대신 `initialize`
  핸드셰이크를 다음 `ClientConfig` 버전으로 실행합니다.
- **`Discover { preferred_versions }`** 은 레거시 피어의 오류를 반환합니다:
  “Discover 모드는 대체 동작으로 전환하지 않습니다” ((902행)). 내장 시간 제한이 없으므로
  응답 없는 피어를 계속 기다립니다.
- **`Auto { preferred_versions, legacy_version }`** 은 `initialize` 레거시 응답 뒤에 실행됩니다. 이것도 실패하면
  을 반환하며 `LegacyFallbackFailed` 두
  오류를 모두 포함합니다 ((924~937행)). 또한 피어가
  10초 (`DEFAULT_AUTO_DISCOVER_TIMEOUT`안에 응답하지 않아도 대체 동작으로 전환합니다(764행)). 그런 다음 늦게 도착한
  Discover 응답은 무시합니다 ((939~951행)). 대체 동작은 `initialize` 를 사용하며, 이것이
  `legacy_version` 인 경우에는 `Some`그렇지 않으면 `ClientConfig` 버전을 사용합니다
  ((926~928행 및 941~943행)).

기본 `ClientConfig` 버전은 `ProtocolVersion::LATEST`이며, 이는
2026-07-28 (`model.rs`입니다(156~159행 및 176행)). 해당 개정판에는
핸드셰이크가 없으므로, 버전을 고정하지 않은 `Auto` 대체 동작은 `initialize` 을 전송하며
`"protocolVersion": "2026-07-28"`로 고정할 수 있습니다
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`(201행)). 10초 시간 제한은 다음을 통해 설정할 수 없습니다:
`serve_with_lifecycle` (862행).

### 선택 결과 측정

이 강의의 고정된 피어를 대상으로 모든 모드를 실행했으며, `lifecycle`
예제는
[Rust 상태 비저장 코어 솔루션](../../17-stateless-core/solution/rust/README.md).
을 사용했습니다. 처음 다섯 행은 `legacy_peer.py --discover-error <reply>`을 사용합니다. HTTP
행은 `http_peer.py --discover-status <status>`을 사용합니다. 날짜는
가 보고한 개정판이고, 그 외 값은 시작 `peer_info().protocol_version` 오류입니다.
오류입니다. `Auto` 고정 버전 유무와 관계없이 동일한 결과를 보였습니다
`legacy_version`.

| 피어 응답 | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 20초가 지나도 결과 없음 | 10초 후 2025-11-25 |
| HTTP 400, 빈 본문 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust 17 서버 | `-32022` | 2026-07-28 | 2026-07-28 |

버전 고정은 이 표가 아니라 네트워크 전송에 영향을 줍니다. 대체 동작에서 버전을 고정하지 않으면 `Auto`
다음을 전송하며 `initialize` 와 함께 `"protocolVersion": "2026-07-28"`를 전송하고, 버전을 고정하면 `Auto`
2025-11-25를 전송합니다.

클라이언트에서 의미하는 바:

- `Auto` 는 다음을 포함해 레거시처럼 보이는 모든 오류에서 버전을 낮춥니다: `-32602` 및
  `-32000`그리고 응답이 느린 피어에서도 낮춥니다. 시작 후에는
  `peer_info().protocol_version` 을 확인하고 버전 하향을 기록하거나 거부하세요.
- `Auto` 는 HTTP 401 또는 403에서 버전을 낮추지 않으므로 인증 프런트엔드가 클라이언트를
  레거시 핸드셰이크로 유도할 수 없습니다.
- `Discover` 는 버전을 절대 낮추지 않지만, 응답 없는 피어에서 시간 초과되지 않습니다.
  다음을 래핑하세요: `serve_with_lifecycle` 를 `tokio::time::timeout`.
- 2026-07-28 전용 서버에는 `Initialize` 클라이언트가 연결할 수 없습니다.

## 기존 Rust HTTP 클라이언트는 Discover를 사용합니다

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
강의 06에서는 `serve_with_lifecycle` 을
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
에서 호출합니다 `StreamableHttpClientTransport` ((20~27행)). 선택된
개정판을 다음에서 출력합니다: `peer_info()` ((32행 및 40행)). 해당
`with_protocol_version(V_2026_07_28)` 호출은 ((14~18행)) Discover 선택에 영향을 주지 않습니다.
대체 동작이 없으므로 모든 레거시 피어에 대해 실패합니다. 다음 피어에서는

빈 400 응답에
`http_peer.py`오류와 함께 종료되고, `-32600` 401에는 `AuthRequired` 오류,
403에는 `InsufficientScope` 오류가 발생합니다. 스모크 테스트는
요청이 `server/discover`, `tools/list`인 다음 `tools/call`이고
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`요청별 `_meta`이며
`Mcp-Session-Id`.

## MRTR을 인식하는 응답 유형

- **서버는.** `ServerHandler::call_tool` 를 반환하며 `CallToolResponse`는 반환하지 않습니다
  `CallToolResult` (`handler/server.rs`(639행)). `get_prompt` 및
  `read_resource` 는 `GetPromptResponse` 및 `ReadResourceResponse`
  ((511행 및 553행)). `CallToolResponse` 은 `Complete`, `InputRequired`또는
  `Task` (`model/mrtr.rs`입니다(105~113행)). 또한 `CallToolResult` 을 사용해 변환합니다
  `.into()` ((115행)). rmcp는 `input_required` 를 2026-07-28 피어에만 전송합니다
  (`handler/server.rs`(86~113행)).
- **클라이언트는.** `RunningService::call_tool` 에 응답하고 `input_required` 라운드를
  을 통해 진행하며 `ClientHandler`최대 `DEFAULT_MRTR_MAX_ROUNDS` (10)회까지 반복한 뒤
  최종 `CallToolResult` (`service/client.rs`을 반환합니다(2417행).
  `model/mrtr.rs`(53행)). `Peer::call_tool` 는 한 라운드만 전송하고
  MRTR 또는 태스크 응답을 예상치 못한 응답으로 취급합니다 ((1832행))원시 응답을 확인하려면 다음을 사용하세요:
  `call_tool_once` (1583행).

강의 17의 서버는 `Complete` 결과만 반환합니다. 다음은 실행하지 않습니다:
`InputRequired` 또는 `Task`.

## 요청별 핸들러 외부에 상태 저장

rmcp-v3.0.0 릴리스 노트에는 다음과 같이 나와 있습니다. “RMCP는 각 요청마다 새로운 핸들러를 생성하므로, 지속되는 상태는 핸들러 외부에 있어야 합니다.”
문서에는 2026-07-28 요청이 레거시 세션 설정과 관계없이
`StreamableHttpServerConfig` 항상 상태 비저장 방식으로 처리된다고도 나와 있습니다
(227~230행)
(`transport/streamable_http_server/tower.rs`(227~230행)).

강의 17의 서버는 장바구니를 다음에 저장합니다: `Store` (한
`Arc<Mutex<HashMap>>`) 을 만들어 서비스 팩토리에서 각 핸들러에 복제합니다
(`replica_app` 에
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

각 핸들은 이를 만든 호출자에게 연결되므로, 복제본 간에 이동하는 클라이언트도 장바구니를 유지하며 다른 호출자는 이를 사용할 수 없습니다.
복제본 간에 이동하는 클라이언트는 장바구니를 유지하며 다른 호출자는 이를 사용할 수 없습니다.

## 등급 및 확장 기능

Rust는 [SDK 목록에서 Tier 1입니다](https://modelcontextprotocol.io/docs/sdk).
의 [SDK 등급 페이지](https://modelcontextprotocol.io/community/sdk-tiers)
에서는 Tier 1 SDK가 “실험적 기능을 제외한 모든 기능을 구현한다”고 설명하며,
“프로토콜 확장 기능( (Tasks 및 MCP Apps 등) )은 어떤
등급에서도 필수가 아니다”라고 명시합니다. rmcp 3.12.1에는 해당 확장 기능의 유형이 있지만 이 강의에서는 테스트하지 않습니다. 이 카드만 보고 Rust가 확장 기능을 `io.modelcontextprotocol/tasks`
지원한다고 주장하지 마세요.
이 카드만 보고 Rust가 확장 기능을 지원한다고 주장하지 마세요.

## 이전 피어 연습 실행

의 [Rust 이전 피어 연습](../solution/rust/README.md) 에서는 강의의
이전 피어 및/현대 피어 테스트를 고정된 Python 피어 대상으로 실행합니다.
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`에서 다음을 실행하면
`cargo test --locked` 4개의 바이너리에서 테스트 13개가 통과해야 합니다.

테스트는 측정된 선택 결과 표를 확인하고 다음 사항도 추가로 검증합니다:

- **`Discover`** 는 다음만 전송한 후 레거시 피어의 오류를 반환합니다:
  `server/discover`따라서 조용히 버전을 낮추는 일은 없습니다.
- **`Auto`** 전송하며 `initialize` 2025-11-25를 선택해 `-32601`,
  `-32602`, `-32000`빈 HTTP 400 응답과 10초간의 무응답을 유발합니다. 또한
  폴백으로 사용합니다 `-32010` 프로브에서 가져온 값을 사용합니다. 엄격한 최신 피어를 상대로 하면
  다음과 같은 결과로 끝납니다 `LegacyFallbackFailed` 두 오류가 모두 발생합니다.
- 이후 `Auto` 폴백하면, `initialize` 시간 제한이 없으므로 시작 명령을
  `tokio::time::timeout` 으로 감싸 두 모드 모두에 적용합니다.
- rmcp는 `structuredContent` 와 비교해 `outputSchema` 의
  클라이언트에서는 검증하지 않지만 연습 문제의 `try_tool` 검증기는 검증합니다.

## 동등성 검사를 실행합니다

Rust 1.100.1 및 Python 3.13.17을 사용하고 `mcp==2.3.0`. 다음에서
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

예상 결과:

- **Cargo:** `4 passed` (단위 테스트) 및 `2 passed` (`tests/wire.rs`).
- **프로토콜 테스트:** `Ran 5 tests` 및 `OK`.
- **트랜스크립트 테스트:** `Ran 1 test` 및 `OK`. 이 테스트는
  공유 와이어 트랜스크립트의 아홉 단계를 모두 재생합니다.

선택 표의 한 행을 재현하려면 다음을 실행합니다 `lifecycle` 예제를 다음
모드 (`initialize`, `discover`, `auto`, 또는 `auto-pinned`) 피어를 지정합니다:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

예상 결과 `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. 다음을
`discover`, 그리고 `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` 종료 코드는 1입니다. 실행 시간은 달라질 수 있습니다.

HTTP 피어를 사용하려면 `http_peer.py` 을 터미널 하나에서 시작합니다. 다음이 출력됩니다
`Serving http://127.0.0.1:<port>/mcp`. 두 번째 터미널에서 해당 URL을 전달합니다:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

lesson 06 클라이언트의 스모크 테스트를 실행하려면, 다음에서
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

예상 결과 `1 passed` 는 `tests/smoke.rs`.

이러한 검사는 검색, 요청별 봉투 및 버전 오류,
고정된 도구 순서의 캐시 힌트, 두 복제본에 걸쳐 호출자에 바인딩된 핸들,
그리고 고정된 피어를 대상으로 한 수명 주기 선택을 다룹니다. 다음은 다루지 않습니다:
MRTR `input_required` 라운드, `subscriptions/listen`, 리소스 또는 모든
확장 기능.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->