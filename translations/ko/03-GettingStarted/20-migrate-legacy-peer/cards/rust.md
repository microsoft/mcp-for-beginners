# Rust 마이그레이션 안내서

> 이 강의는 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 안내서는 공식 SDK를 사용해 Rust MCP 피어를 2025-11-25 리비전에서
2026-07-28로 옮기는 방법을 다룹니다. 공식 SDK `rmcp` 3.12.1을 사용합니다. 클라이언트가
리비전을 선택하는 방법, MRTR 인식 응답 유형, 그리고 서버 상태가
어디에 있는지 설명합니다. 확장 기능 연습은 없습니다.

소스 링크는
[`rmcp-v3.12.1` 태그](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
경로는 `crates/rmcp/src`.

## 진입점 선택

- **클라이언트.** `ServiceExt::serve` 여전히 레거시 `initialize`
  핸드셰이크를 실행합니다 (`service/client.rs`, 746행). 2026-07-28로 통신하려면
  `ClientServiceExt::serve_with_lifecycle` (768행) 을 호출하고
  `ClientLifecycleMode` (749~762행)을 사용합니다. rmcp-v3.0.0
  [릴리스 노트](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  에서는 클라이언트가 이 수명 주기를 다음 항목으로 선택한다고 설명합니다: `serve_with_lifecycle` 및
  `ClientLifecycleMode::Discover` 또는 `Auto`".
- **서버.** 지원하는 버전을
  `ServerHandler::supported_protocol_versions`버전 목록에 포함하지 않고 핸드셰이크하면
  rmcp는 `initialize` 로 거부합니다 `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, 478~505행). HTTP를 사용할 때는
  HTTP에서 `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (을 다음으로 이름 변경하여 사용합니다 `with_stateful_mode` 에서
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover와 Auto가 리비전을 선택하는 방식

두 모드 모두 먼저 `server/discover` 를 전송하며, `discover_startup`
(`service/client.rs`, 1070~1190행):

- 요청의 `_meta` 은 `preferred_versions` 의 각 항목을 차례로 지정합니다.
  의 버전은 `ClientConfig::with_protocol_version` 여기서 사용되지 않습니다.
- 에서 `DiscoverResult`rmcp는 서버가
  목록에 포함한 첫 번째 선호 버전을 선택합니다 (`select_protocol_version`, 326행). 일치하는 버전이 없으면
  을 반환합니다 `NoCompatibleProtocolVersion` (1126행)빈
  `preferred_versions` 은 `NoPreferredProtocolVersion` (1083행).
- 에서 `-32022`rmcp는 오류의
  `data.supported` 목록에 있는 다음 선호 버전으로 재시도하거나 `NoCompatibleProtocolVersion`
  (1169행을 반환합니다).
- 성공 응답이 `DiscoverResult`이 아닌 경우(예: `{}`)에는
  `ExpectedInitResult` (1143행을 반환합니다). 어느 모드도 폴백하지 않습니다.
- 다른 상관관계가 있는 JSON-RPC 오류는 피어가 레거시임을 나타냅니다 (1187행),
  을 제외하고 `-32021` 및 `-32020`는 최신 프로토콜의 거부 응답입니다
  (`is_modern_rejection_code`, 973행). 전송 오류는 레거시로
  취급되지 않고 반환됩니다.
- Streamable HTTP에서 `server/discover` 에 대한 4xx 응답은 상관관계가 있는
  JSON-RPC 오류가 됩니다. rmcp는 서버 자체 오류를 유지하거나 `-32600`
  빈 본문 또는 일반 텍스트 본문에 대해 오류를 생성합니다. 401과 403은 전송 오류로 남습니다
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  412~454행).

두 모드의 차이는 그다음에 일어나는 일뿐입니다 (`service/client.rs`,
886~964행):

- **`Initialize`** 은 절대 전송하지 않습니다 `server/discover`. 대신 `initialize`
  핸드셰이크를 `ClientConfig` 버전으로 실행합니다.
- **`Discover { preferred_versions }`** 은 레거시 피어의 오류를 반환합니다:
  "Discover 모드는 폴백하지 않습니다" (902행). 내장 시간 제한이 없으므로
  응답하지 않는 피어를 계속 기다립니다.
- **`Auto { preferred_versions, legacy_version }`** 은 `initialize` 레거시 응답 후
  를 실행합니다. 이마저 실패하면 `LegacyFallbackFailed` 두 오류를 모두 포함한
  오류를 반환합니다 (924~937행). 또한 피어가 다음 시간 안에 응답하지 않는 경우에도 폴백합니다:
  10초 (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, 764행), 이후에는
  뒤늦게 도착한 discover 응답을 무시합니다 (939~951행). 폴백에서는 `initialize` 을 사용합니다
  `legacy_version` 인 경우 `Some`, 그렇지 않으면 `ClientConfig` 버전을 사용합니다
  (926~928행 및 941~943행).

기본 `ClientConfig` 버전은 `ProtocolVersion::LATEST`이며, 이는
2026-07-28 (`model.rs`, 156~159행 및 176행)입니다. 이 리비전에는
핸드셰이크가 없으므로, 버전을 고정하지 않은 `Auto` 폴백은 `initialize` 을 다음과 함께 전송합니다
`"protocolVersion": "2026-07-28"`. 다음을 사용해 버전을 고정합니다
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, 201행). 10초 시간 제한은
`serve_with_lifecycle` (862행).

### 측정된 선택 결과

강의에서 고정해 둔 피어를 대상으로 모든 모드를 실행했습니다. 다음을 사용했습니다: `lifecycle`
예제
[Rust 상태 비저장 코어 솔루션](../../17-stateless-core/solution/rust/README.md).
처음 다섯 행은 `legacy_peer.py --discover-error <reply>`을 사용합니다. HTTP
행은 `http_peer.py --discover-status <status>`을 사용합니다. 날짜는
가 보고한 리비전이며, 그 외 값은 시작 `peer_info().protocol_version` 오류입니다.
입니다. `Auto` 은 버전을 고정한 경우와 고정하지 않은 경우에 같은 결과를 보였습니다
`legacy_version`.

| 피어 응답 | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 20초 후에도 결과 없음 | 10초 후 2025-11-25 |
| HTTP 400, 빈 본문 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust 서버 17 | `-32022` | 2026-07-28 | 2026-07-28 |

버전 고정은 이 표가 아니라 실제 전송에 영향을 줍니다. 폴백 시 버전을 고정하지 않으면 `Auto`
은 `initialize` 을 다음과 함께 전송하고 `"protocolVersion": "2026-07-28"`, 버전을 고정하면 `Auto`
2025-11-25를 전송합니다.

클라이언트에 미치는 영향:

- `Auto` 은 `-32602` 및
  `-32000`를 포함해 레거시처럼 보이는 모든 오류와 응답 지연이 긴 피어에 대해 다운그레이드합니다. 시작 후에는
  `peer_info().protocol_version` 를 확인하고 다운그레이드를 기록하거나 거부하세요.
- `Auto` 은 HTTP 401 또는 403에서 다운그레이드하지 않으므로, 인증 프록시가 클라이언트를
  레거시 핸드셰이크로 유도할 수 없습니다.
- `Discover` 은 절대 다운그레이드하지 않지만, 응답하지 않는 피어에 대한 시간 제한도 없습니다.
  을 `serve_with_lifecycle` 로 감싸세요 `tokio::time::timeout`.
- 클라이언트로는 `Initialize` 2026-07-28만 지원하는 서버에 연결할 수 없습니다.

## 기존 Rust HTTP 클라이언트는 Discover를 사용합니다

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
강의 06의 `serve_with_lifecycle` 호출은
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
을 사용합니다 `StreamableHttpClientTransport` (, 20~27행). 선택된
리비전은 `peer_info()` (32행과 40행에서)출력됩니다
`with_protocol_version(V_2026_07_28)` 호출은 (14~18행) Discover 선택에 영향을 주지 않습니다
.

폴백이 없기 때문에 모든 레거시 피어와의 연결에 실패합니다. 다음 피어를 대상으로 실행하면:
`http_peer.py`, 빈 400 응답에는 `-32600` 을, `AuthRequired` 401 응답에는
을, 403 응답에는 `InsufficientScope` 을 반환합니다. 스모크 테스트에서는
요청이 `server/discover`, `tools/list`인지 확인한 다음 `tools/call`이어서
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`요청마다 `_meta`이 전송되고,
`Mcp-Session-Id`.

## 가 없는지도 확인합니다.

- **MRTR 인식 응답 유형.** `ServerHandler::call_tool` 서버는 `CallToolResponse`을 반환하지 않고
  `CallToolResult` (`handler/server.rs`639행). `get_prompt` 과
  `read_resource` 를 반환합니다 `GetPromptResponse` 및 `ReadResourceResponse`
  (511행과 553행). `CallToolResponse` 은 `Complete`, `InputRequired`이거나
  `Task` (`model/mrtr.rs`, 105~113행)이며 `CallToolResult` 을 사용해 변환합니다
  `.into()` (115행). rmcp는 `input_required` 2026-07-28 피어에만 전송합니다
  (`handler/server.rs`, 86~113행).
- **클라이언트는.** `RunningService::call_tool` 를 반환하며 `input_required` 라운드
  를 거쳐 `ClientHandler`최대 `DEFAULT_MRTR_MAX_ROUNDS` (10)회 실행하고
  최종 `CallToolResult` (`service/client.rs`을 반환합니다. 2417행;
  `model/mrtr.rs`, 53행). `Peer::call_tool` 은 한 라운드만 전송하고
  MRTR 또는 태스크 응답을 예상하지 못한 응답으로 처리합니다 (1832행). 원시 응답을 확인하려면
  `call_tool_once` (1583행).

강의 17의 서버는 `Complete` 결과만 반환합니다. 이 서버는
`InputRequired` 또는 `Task`.

## 별도의 요청 핸들러 밖에 상태를 유지하세요

rmcp-v3.0.0 릴리스 노트에는 다음과 같이 적혀 있습니다: "RMCP는 요청마다 새 핸들러를 생성하므로
영속 상태는 핸들러 밖에 있어야 합니다." 문서에는
`StreamableHttpServerConfig` 2026-07-28 요청은 레거시 세션 설정과 관계없이 "항상 상태 비저장 방식으로
처리된다"고도 나와 있습니다
(`transport/streamable_http_server/tower.rs`, 227~230행).

강의 17의 서버는 장바구니를 `Store` (에 보관하며
`Arc<Mutex<HashMap>>`) 서비스 팩토리에서 이를 각 핸들러에 복제합니다
(`replica_app` 안에
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

각 핸들은 이를 생성한 호출자에 바인딩되므로, 다른 복제본으로 이동하는 클라이언트도 장바구니를 유지하고 다른 호출자는 이를 사용할 수 없습니다.
입니다.

## 티어 및 확장 기능

Rust는 다음에서 Tier 1입니다: [SDK 목록](https://modelcontextprotocol.io/docs/sdk).
의 [SDK 티어 페이지](https://modelcontextprotocol.io/community/sdk-tiers)
에서는 Tier 1 SDK가 "실험 단계가 아닌 모든 기능을 구현한다"고 설명하며,
"프로토콜 확장 기능( (Tasks 및 MCP Apps 등) )은 어떤
티어에도 필수 사항이 아니다"라고 명시합니다. rmcp 3.12.1에는 `io.modelcontextprotocol/tasks`
확장 기능용 유형이 있지만, 이 강의에서는 테스트하지 않습니다. 이 안내서만 보고 Rust의 확장 기능
지원을 주장하지 마세요.

## 이전 피어 연습 실행

의 [Rust 이전 피어 연습](../solution/rust/README.md) 은 강의의
이전 피어 및/최신 피어 테스트를 고정된 Python 피어를 대상으로 실행합니다. 다음 위치에서
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`를 실행하고
`cargo test --locked` 네 개의 바이너리에서 테스트 13개가 통과하는지 확인하세요.

테스트는 측정된 선택 표의 결과를 확인하고 다음 사항을 추가로 검증합니다:

- **`Discover`** 은
  `server/discover`만 전송한 뒤 레거시 피어의 오류를 반환하므로, 조용히 다운그레이드하지 않습니다.
- **`Auto`** 전송하고 `initialize` 그리고 2025-11-25를 선택해 `-32601`,
  `-32602`, `-32000`, 빈 HTTP 400 응답, 그리고 10초간의 침묵을 보냅니다. 또한
  대체로 사용합니다 `-32010` 프로브에서 가져옵니다. 엄격한 최신 피어에서는 이것이
  끝나 `LegacyFallbackFailed` 두 오류가 모두 발생합니다.
- 후에 `Auto` 대체하면, `initialize` 시간 제한이 없으므로 시작을 다음으로 감싸세요
  `tokio::time::timeout` 두 모드 모두에서.
- rmcp는 검증하지 않지만 `structuredContent` 대해 `outputSchema` 의
  클라이언트에서는 연습의 `try_tool` 검증합니다.

## 동등성 검사를 실행하세요

Rust 1.100.1과 Python 3.13.17을 사용하고 `mcp==2.3.0`. 다음에서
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
- **트랜스크립트 테스트:** `Ran 1 test` 및 `OK`. 이 테스트는 공유 와이어 트랜스크립트의 아홉 단계를 모두 재생합니다
  공유 와이어 트랜스크립트의.

선택 표의 한 행을 재현하려면 다음을 실행하세요 `lifecycle` 다음 모드로 예제를 실행하거나
모드 (`initialize`, `discover`, `auto`, 또는 `auto-pinned`) 피어와 함께:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

예상 결과 `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. 다음과 같이 하면
`discover`, 다음이 예상됩니다 `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` 그리고 종료 코드 1입니다. 소요 시간은 달라질 수 있습니다.

HTTP 피어의 경우 다음을 시작하세요 `http_peer.py` 터미널 하나에서 실행합니다. 출력되는 내용은
`Serving http://127.0.0.1:<port>/mcp`입니다. 두 번째 터미널에서 해당 URL을 전달하세요:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

lesson 06 클라이언트의 스모크 테스트를 실행하려면 다음에서
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

예상 결과 `1 passed` 에서 `tests/smoke.rs`.

이 검사들은 검색, 요청별 봉투 및 버전 오류,
고정된 도구 순서의 캐시 힌트, 두 복제본에 걸쳐 호출자에게 바인딩된 핸들, 그리고 고정된 피어를 대상으로 한 수명 주기 선택을 다룹니다. 다루지 않는 항목은
입니다. 다루지 않는 항목은
MRTR `input_required` 라운드, `subscriptions/listen`, 리소스 또는 기타
확장입니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->