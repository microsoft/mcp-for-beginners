# Rust의 상태 비저장 코어

> 이 강의는 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

디스커버리, 호출별 메타데이터, 명시적 핸들, 복제본 간
공식 Rust SDK를 사용한 권한 부여 (`rmcp`)을 다룹니다. 실행하기 전에
[강의 및 로컬 전용 ID 경고](../../README.md) 를 읽고 HTTP
모드를 실행하세요. 이 포트는 Python,
TypeScript, C# 솔루션과 동일한 도구, 와이어 동작 및 테스트를 제공합니다.

## 사전 요구 사항 및 설정

Rust 1.100.1을 사용하세요 (edition 2024, `rust-version = "1.100"`)입니다. 크레이트는
`rmcp = "=3.12.1"`; `Cargo.lock` 가 커밋되어 있으므로 항상 `--locked`을 전달하세요. 이
디렉터리에서 실행합니다:

```powershell
cargo build --locked
```

클라이언트를 실행하기 전에 빌드하세요. 클라이언트는 형제 디렉터리에 있는 `server` 바이너리를
같은 `target` 폴더에서 실행합니다. Python 3.13.17과 `mcp==2.3.0` 은
의 공유 프로토콜 테스트에만 필요합니다 [확인](#verify).

## 실행

```powershell
cargo run --locked --quiet --bin client
```

예상 출력:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

HTTP의 경우 이 서버를 계속 실행해 두세요. 서버는 다음을 출력합니다
`{"url":"http://127.0.0.1:8017/mcp"}`; 임시 포트에는 `--port 0` 을 전달하세요.

```powershell
cargo run --locked --quiet --bin server -- --http
```

다른 터미널에서 실행합니다:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

같은 줄이 출력되어야 하지만 `Created on A; continued on B` (순서는
반대일 수 있습니다). Ctrl+C를 눌러 서버를 중지하세요.

## 확인

이 폴더에서 다음을 실행하세요. 이후에는 `cargo build --locked`가 있어야 합니다. macOS 또는 Linux에서는
를 사용하세요 `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

예상 결과: `4 passed` (단위 테스트) 및 `2 passed` (`tests/wire.rs`) Cargo에서 가져온 결과, 통과한 프로토콜 테스트 5개, 통과한 트랜스크립트 테스트 1개,
통과한 프로토콜 테스트 5개와 통과한 트랜스크립트 테스트 1개 (개의 와이어 단계)그리고
개의 나열된 도구입니다. 결과에는 `tools/call` 가 포함되며 `basket_id` 그리고
`"replica": "stdio"`.

Python 하네스가 빌드된 바이너리를 가리키도록 설정하세요. `cargo run`은 지정하지 마세요. 각 하네스는
응답마다 15초를 기다리며, 초기 `cargo run` 컴파일 시간도
그 대기 시간에 포함됩니다.

## 여기서 rmcp가 하는 일과 하지 않는 일

rmcp 3.12.1은 이 샘플에 추가 코드 없이 다음을 제공합니다:

- `server/discover` 및 요청별 `_meta` 검사. 지원되지 않는 버전은
  을 반환하고, 메타데이터가 없으면 `-32022`을 반환합니다. 캐시 힌트 필드 `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`와 `Mcp-Method`/`Mcp-Name`
  헤더 유효성 검사 (`-32020`).
- 클라이언트 수명 주기, 요청별 메타데이터, MRTR 라운드(
  `RunningService::call_tool`에 있음) 및 표준 HTTP 헤더입니다.
- 루프백 `Host` 및 `Origin` 검사. 허용되는 것은 HTTP를 사용하는 `localhost` 및 `127.0.0.1` origin뿐입니다
  .

이 샘플에서 구현하는 항목:

- **도구 순서.** `ToolRouter::list_all()` 도구 이름순으로 도구를 정렬합니다
  (`handler/server/router/tool.rs`), 따라서 `list_tools` 은 다음보다
  `create_basket` 앞에 오도록 `add_document`수동으로 작성했습니다. 이는 `ttlMs: 0` 및
  `cacheScope: "private"`.
- **을 설정합니다 `1900-01-01` 프로브.** STDIO에서는 클라이언트가 한 요청에 대해
  `_meta` 을 `PeerRequestOptions::with_meta`으로 재정의합니다. HTTP에서는
  원시 POST를 보냅니다. SDK 전송 계층은 `Mcp-Method` 을
  2026-07-28 이상 버전에만 추가합니다 (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **ID, 복제본 및 게이트웨이.** axum 미들웨어는
  교육용 토큰을 적용하고 루프백 Origin만 허용합니다. rmcp는 HTTP 요청을 요청 컨텍스트에 복사하며, 이것이 핸들러가 호출자를 읽는 방식입니다.
  `Parts` 두 복제본과 라운드 로빈 게이트웨이는 rmcp가 아니라 axum으로 구현되었습니다.
  핸들
- **저장소, 24바이트 무작위 핸들, 5분 만료 및.** 개 장바구니 제한은
  에 있으며 `Store`을 통해 공유됩니다 `Arc`.

이 샘플은 리소스를 노출하지 않으므로 `resources/read`
없는 리소스에 대해 `-32602` 을 반환하는지 확인하지 않습니다. 또한 MRTR
`input_required` 결과, `subscriptions/listen`또는 Tasks 확장도 테스트하지 않습니다. rmcp에는
이 모두를 위한 타입이 있지만, 이 강의에서는 검증하지 않습니다.

### Windows GNU 툴체인 참고 사항

검증에는 `x86_64-pc-windows-gnu`을 사용했습니다. MSVC 툴체인에는
Visual Studio Build Tools가 필요하기 때문입니다. GNU 툴체인을 사용하는 경우:

- 의존성에는 `windows-link` 가 필요하며, 여기에는 어셈블러가 필요합니다 `dlltool`. Rust GNU 툴체인에는 이 어셈블러가 포함되어 있지 않습니다. 툴체인의
  (`as.exe`) 은
  `dlltool` 자체 폴더에서 실행되며 `as` 에서 실행되지 않으므로 MinGW-w64 `PATH`binutils
  와 DLL을 그 옆에 복사하세요 `as.exe` (를) 로 복사합니다. 다시 실행하면
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`다시 실행했을 때
  만 `as.exe` 에 넣은 경우에는 `PATH` 다음 오류가 발생했습니다 `CreateProcess`.
- MinGW `dlltool` 는 260자를 넘는 경로에서 실패합니다. 빌드에서
  가 보고되면 `Can't open def file`짧은 `CARGO_TARGET_DIR`를 설정하세요. 예를 들면
  `C:\t`입니다. 그러면 바이너리는 `target\debug`.

대신 해당 위치에 생성됩니다
이 단계는 Windows GNU 툴체인에만 적용됩니다. 이 샘플에서는 Linux, macOS 및 MSVC 빌드를 실행하지 않았습니다.

## 마이그레이션 변경 사항

다음은 2025-11-25 무렵의 rmcp 2.x 서버 및 클라이언트에서 이
2026-07-28 샘플로 변경된 사항입니다. rmcp 3.0.0은 2026-07-28을 지원한 첫 릴리스였습니다.

- **클라이언트 시작.** rmcp 2.x에서는 `client_config.serve(transport)` 을 실행한 다음
  `initialize`을 실행합니다. 이 클라이언트는 `notifications/initialized`를 호출하고
  `serve_with_lifecycle` 을 사용해
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  를 전송한 뒤 서버가 나열한 선호 버전 중 첫 번째 버전을 선택합니다 `server/discover` 합니다
  .
- **핸드셰이크.** 2025-11-25 세션은 한 번 협상합니다. 2026-07-28에는 핸드셰이크가 없습니다. 이 서버는 2026-07-28만 나열하므로 rmcp는 레거시
  를 거부합니다
  `initialize` 합니다 `-32022`.
- **요청 메타데이터.** 2025-11-25에서는 세션에 버전과
  기능이 포함됩니다. 이제 모든 요청에는 프로토콜 버전, `_meta` 클라이언트 정보 및 클라이언트 기능이 포함된
  이 전달됩니다. 서버는 지원되지 않는
  버전 (`-32022`) 이나 필드 누락을 거부합니다 (`-32602`).
- **HTTP.** 2025-11-25 서버는 `Mcp-Session-Id`, GET 스트림 및
  `with_stateful_mode`을 사용합니다. 이 서버는 세션 헤더를 보내지 않습니다. 서버는
  `with_legacy_session_mode(false)` (에서 이름이 변경된 `with_stateful_mode`) 과
  `with_stateless_protocol_metadata_required(true)`.
- **서버 상태.** 핸들러 상태는 세션 동안 유지되었습니다. HTTP에서는 이제 rmcp가
  요청마다 새 핸들러를 생성하므로 장바구니 저장소는 핸들러 외부에 있습니다
  .
- **도구 결과.** `call_tool` 는 이전에 `CallToolResult`을 반환했습니다. 이제
  MRTR을 인식하는 `CallToolResponse`; `.into()` 을 반환합니다
  `CallToolResult`.
- **버전 정책.** 버전은 이전에 암묵적으로 정해졌습니다. 이제
  `supported_protocol_versions()` 와 `get_info().with_protocol_version(...)`
  은 2026-07-28을 지정합니다. 클라이언트는 `Discover`이 아니라 `Auto`를 사용하므로 레거시 피어는
  조용히 다운그레이드되는 대신 오류가 됩니다.

방법과 `Discover` 이 `Auto` 프로토콜을 선택하는 방식은
[Rust 마이그레이션 카드](../../../20-migrate-legacy-peer/cards/rust.md)를 참조하세요. 직접 비교하려면
피어를 대상으로 `lifecycle` 예제를 실행하세요:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

예상 결과: `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`입니다. 다음
모드를 사용할 수 있습니다 `initialize`, `discover`, `auto`, 그리고 `auto-pinned`입니다. HTTP
피어의 경우 명령 대신 `http <url>` 을 전달하세요.

출처:

- [rmcp-v3.0.0 릴리스 노트](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  및 [RMCP 3.0 마이그레이션 가이드](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 릴리스](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  및 해당 [변경 로그](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- 사양 [변경 로그](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [수명 주기](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  및 [Streamable HTTP 전송](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->