# Rust의 무상태 코어

> 이 강의는 다음을 대상으로 합니다 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

검색, 호출별 메타데이터, 명시적 핸들 및 복제본 간
공식 Rust SDK를 사용한 권한 부여 (`rmcp`)를 참조하세요. 다음을 읽고
[강의와 로컬 전용 ID 경고](../../README.md) HTTP
모드를 실행하기 전에 확인하세요. 이 포트는 Python,
TypeScript 및 C# 솔루션과 동일한 도구, 와이어 동작 및 테스트를 사용합니다.

## 사전 요구 사항 및 설정

Rust 1.100.1을 사용하세요 (edition 2024, `rust-version = "1.100"`)크레이트에서 고정한
`rmcp = "=3.12.1"`; `Cargo.lock` 이 커밋되어 있으므로 항상 `--locked`를 전달하세요. 이 디렉터리에서:
이 디렉터리에서:

```powershell
cargo build --locked
```

클라이언트를 실행하기 전에 빌드하세요. 클라이언트는 형제 디렉터리의 `server` 바이너리를
동일한 `target` Python 3.13.17과 `mcp==2.3.0` 은 다음에만 필요합니다
공유 프로토콜 테스트를 실행하는 데 [확인](#verify).

## 다음을 실행하세요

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

HTTP의 경우 이 서버를 계속 실행해 두세요. 서버는
`{"url":"http://127.0.0.1:8017/mcp"}`를 출력합니다. 임시 포트를 사용하려면 `--port 0` 을 전달하세요.

```powershell
cargo run --locked --quiet --bin server -- --http
```

다른 터미널에서 다음을 실행하세요:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

다음과 동일한 줄이 출력됩니다. 단, `Created on A; continued on B` (순서는
반대일 수)있습니다. Ctrl+C를 눌러 서버를 중지하세요.

## 확인

이 디렉터리에서 다음 명령을 실행하세요. 그 전에 `cargo build --locked`을 실행하세요. macOS 또는 Linux에서는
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

다음이 예상됩니다 `4 passed` (단위 테스트) 및 `2 passed` (`tests/wire.rs`) Cargo에서 실행된 테스트, 통과한 프로토콜 테스트 5개, 통과한 트랜스크립트 테스트 1개,
통과한 프로토콜 테스트 5개, 통과한 트랜스크립트 테스트 1개 (개의 와이어 단계)와 도구 2개
나열된 도구. 결과에는 `tools/call` 결과에 `basket_id` 와
`"replica": "stdio"`.

Python 하네스가 빌드된 바이너리를 사용하도록 지정하세요. 다음은 사용하지 마세요 `cargo run`각 하네스는
각 응답을 15초 동안 기다립니다. 콜드 `cargo run` 컴파일도 이 시간에 포함됩니다
해당 대기 시간에 포함됩니다.

## 여기서 rmcp가 하는 일과 하지 않는 일

rmcp 3.12.1은 이 예제에 추가 코드 없이 다음 기능을 제공합니다:

- `server/discover` 및 요청별 `_meta` 검사. 지원되지 않는 버전은
  을 반환합니다. 메타데이터가 누락되면 `-32022`을 반환합니다. 캐시 힌트 필드, `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`및 `Mcp-Method`/`Mcp-Name`
  헤더 검증 (`-32020`).
- 클라이언트 수명 주기, 요청별 메타데이터, MRTR 라운드
  `RunningService::call_tool`및 표준 HTTP 헤더.
- 루프백 `Host` 및 `Origin` 검사; HTTP를 사용하는 경우에만 `localhost` 및 `127.0.0.1` 원본
  이 허용됩니다.

이 예제는 다음을 구현합니다:

- **도구 순서.** `ToolRouter::list_all()` 도구를 이름순으로 정렬합니다
  (`handler/server/router/tool.rs`), 따라서 `list_tools` 를 앞에 오도록 수동으로 작성했습니다
  `create_basket` 앞에 `add_document`. 다음을 설정합니다 `ttlMs: 0` 및
  `cacheScope: "private"`.
- **의도적인 `1900-01-01` 프로브.** STDIO에서는 클라이언트가 한 요청에 대해
  `_meta` 을 `PeerRequestOptions::with_meta`로 재정의합니다. HTTP에서는
  원시 POST를 전송합니다. SDK 전송 계층은 `Mcp-Method` 만 추가합니다
  2026-07-28 이상 (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **ID, 복제본 및 게이트웨이.** axum 미들웨어는 다음을 적용합니다
  교육용 토큰을 사용하고 루프백 Origin만 허용합니다. rmcp는 HTTP 요청을 요청 컨텍스트에 복사하며, 이를 통해 핸들러가 호출자를 읽습니다.
  `Parts` 요청 컨텍스트로 복사하며, 이를 통해 핸들러가 호출자를 읽습니다.
  두 복제본과 라운드 로빈 게이트웨이는 rmcp가 아니라 axum으로 구현됩니다.
- **핸들.** 저장소, 24바이트 무작위 핸들, 5분 만료 및
  바구니 100개 제한은 `Store`에 있으며, 다음을 통해 공유됩니다 `Arc`.

이 예제는 리소스를 노출하지 않으므로 다음이 `resources/read`
을 반환하는지 확인하지 않습니다 `-32602` 리소스가 없을 때. 또한 MRTR
`input_required` 결과, `subscriptions/listen`또는 Tasks 확장 기능도 실행해 보지 않습니다. rmcp에는
이 모두를 위한 타입이 있지만, 이 강의에서는 이를 검증하지 않습니다.

### Windows GNU 도구 모음 참고 사항

다음을 사용해 검증했습니다 `x86_64-pc-windows-gnu`, MSVC 도구 모음에는
Visual Studio Build Tools가 필요하기 때문입니다. GNU 도구 모음에서는 다음과 같습니다:

- 종속성에는 `windows-link` 이 필요합니다 `dlltool`, 여기에는 Rust GNU 도구 모음에 포함되지 않은 어셈블러가 필요합니다. 도구 모음의
  (`as.exe`) 은
  `dlltool` 자체 디렉터리에서 실행되며 `as` 에서 실행되는 것이 아니므로 MinGW-w64 `PATH`를 복사하세요
  binutils `as.exe` (와 DLL 파일을 그 옆에) 로 복사하세요
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. 다시 실행한 결과
  를 배치하고 `as.exe` 만 `PATH` 에 둔 경우 다음 오류가 발생했습니다 `CreateProcess`.
- MinGW `dlltool` 는 260자를 넘는 경로에서 실패합니다. 빌드에서
  가 보고되면 `Can't open def file`짧은 `CARGO_TARGET_DIR`를 설정하세요. 예를 들면
  `C:\t`입니다. 그러면 바이너리는 원래 위치가 아니라 이 경로에 생성됩니다 `target\debug`.

이 단계는 Windows GNU 도구 모음에만 적용됩니다. Linux, macOS 및 MSVC
빌드는 이 예제에서 실행하지 않았습니다.

## 마이그레이션 차이

다음은 2025-11-25 시대의 rmcp 2.x 서버 및 클라이언트에서 이
2026-07-28 예제로 변경된 사항입니다. rmcp 3.0.0은 2026-07-28 지원을 처음 도입한 릴리스였습니다.

- **클라이언트 시작.** rmcp 2.x에서는 `client_config.serve(transport)` 이 실행된 다음
  `initialize`이 실행됩니다. 이 클라이언트는 `notifications/initialized`을 호출합니다
  `serve_with_lifecycle` 와 함께
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  이를 전송하고 `server/discover` 서버가 나열한 선호 버전 중 첫 번째 버전을 선택합니다.
  서버가 나열합니다.
- **핸드셰이크.** 2025-11-25 세션은 한 번 협상됩니다. 2026-07-28에는
  핸드셰이크가 없습니다. 이 서버는 2026-07-28만 나열하므로 rmcp는 레거시
  `initialize` 를 다음과 함께 거부합니다 `-32022`.
- **요청 메타데이터.** 2025-11-25에서는 세션에 버전과
  기능이 포함됩니다. 이제 모든 요청에는 `_meta` 프로토콜 버전,
  클라이언트 정보 및 클라이언트 기능이 포함됩니다. 서버는 지원되지 않는
  버전 (`-32022`) 또는 누락된 필드를 거부합니다 (`-32602`).
- **HTTP.** 2025-11-25 서버는 `Mcp-Session-Id`및 GET 스트림, 그리고
  `with_stateful_mode`을 사용합니다. 이 서버는 세션 헤더를 전송하지 않습니다. 대신
  `with_legacy_session_mode(false)` (에서 이름이 변경된 `with_stateful_mode`) 및
  `with_stateless_protocol_metadata_required(true)`.
- **서버 상태.** 핸들러 상태는 세션 동안 유지되었습니다. HTTP에서는 rmcp가
  이제 요청마다 새 핸들러를 생성하므로 바구니 저장소는
  외부에 있습니다.
- **도구 결과.** `call_tool` 는 이전에 `CallToolResult`을 반환했습니다. 이제
  MRTR을 반영한 `CallToolResponse`; `.into()` 을 반환합니다
  `CallToolResult`.
- **버전 정책.** 버전은 이전에 암묵적이었습니다. 이제
  `supported_protocol_versions()` 및 `get_info().with_protocol_version(...)`
  은 2026-07-28을 나타냅니다. 클라이언트는 `Discover`을 사용하며 `Auto`을 사용하지 않으므로 레거시 피어는
  조용히 다운그레이드되지 않고 오류가 됩니다.

방법에 관해 `Discover` 및 `Auto` 가 프로토콜을 선택하는지 알아보려면
[Rust 마이그레이션 카드](../../../20-migrate-legacy-peer/cards/rust.md)를 참조하세요. 직접
모드를 비교하려면 다음을 실행하세요 `lifecycle` 피어를 대상으로 한 예제:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

예상 출력 `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`.
모드는 `initialize`, `discover`, `auto`, 그리고 `auto-pinned`입니다. HTTP
피어의 경우 다음을 전달하세요 `http <url>` 명령 대신.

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