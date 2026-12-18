# Rust에서 구형 피어 연습하기

> 이 레슨의 대상은 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 Cargo 프로젝트는 레슨의 구형 피어와/최신 피어 연습을
공식 Rust SDK인 `rmcp` 3.12.1로 실행합니다. 테스트는 고정된 Python 피어를
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)에서 시작하고, 각 rmcp 수명 주기 모드로 연결해
모든 JSON-RPC 메시지를 기록합니다. 실행된 리비전을 입증하고, 조용한
다운그레이드가 발생하면 실패하며, 지원되지 않는 기능과 실패를 서로 다르게 보고합니다.
먼저 [레슨](../../README.md) 과
[Rust 마이그레이션 카드](../../cards/rust.md) 를 읽으세요.

## 사전 요구 사항

- Rust 1.100.1 (에디션 2024, `rust-version = "1.100"`). 크레이트는
  `rmcp = "=3.12.1"`를 고정하고, `Cargo.lock` 가 커밋되어 있으므로 항상 전달하세요
  `--locked`.
- 의 Python 3.13을 `PATH` 로 `python`지정합니다. 피어는 표준 라이브러리만 사용하므로
  설치할 것이 없습니다. 다른 인터프리터를 사용하려면 `PYTHON`
  환경 변수를 해당 경로로 설정하세요.

HTTP 테스트는 TLS 없이 rmcp의 reqwest 전송을 사용하므로 빌드에
C 컴파일러가 필요하지 않습니다. Windows GNU 툴체인에서는 레슨 17의
[Windows GNU 툴체인 참고 사항](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
을 따르세요.

## 테스트 실행

이 폴더에서 다음을 실행하세요:

```powershell
cargo test --locked
```

테스트 바이너리마다 하나씩, 총 네 줄의 결과가 나와야 합니다:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` 약 13초가 걸립니다. `Auto` 는
조용한 피어에 대해 10초를 기다렸다가 대체 동작을 수행하기 때문입니다. 모든 시작 과정에는 시간 제한이 적용되므로,
피어가 잘못되면 테스트가 멈추지 않고 실패합니다.

## 프로젝트 구성

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) 에는 헬퍼가 있습니다. 이 헬퍼는
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` 모든 rmcp 클라이언트 전송을 래핑하고 각 메시지를
    `Trace`에 기록하며, `{"dir", "message"}` Python 추적과 같은 형식을 사용합니다.
  - `connect` 은 `serve_with_lifecycle` 내에서 호출됩니다 `tokio::time::timeout`.
  - `refuse_downgrade` rmcp가 2026-07-28을 선택하지 않으면 실패합니다.
  - `prove_revision` 와 `require_modern` 는 추적만으로 어떤
    리비전이 실행됐는지 판별합니다.
  - `try_tool` 와 `try_resources` 를 반환합니다 `ok`, `unsupported`, 또는 `failed`.
  - `check_output` 는 `structuredContent` 도구의
    `outputSchema`에 대해 확인합니다. 여기에는 `type`, `properties`, `required`가 포함되며, `items`,
    이 레슨의 도구에는 이것으로 충분합니다. 프로덕션 환경에서는 완전한 JSON Schema 검증기를 사용하세요.
    하세요.
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) 는 `Discover` 가 리비전을 선택하는 방식을 다룹니다. `Auto`
  는 Streamable HTTP 응답을 다룹니다.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) 는 지원되지 않는 경우와 실패
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) 결과 및 출력 스키마를 다룹니다.
  피어는 다음과 같습니다:

피어

| 동작 | 및 |
| --- | --- |
| `auth_error_peer.py` 가 포함된 `WEATHER_TOKEN=let-me-in` | 엄격한 2026-07-28 서버입니다. 이 서버는 `initialize` 가 포함된 `-32022`요청을 거부합니다. 토큰이 없으면 `get_forecast` 를 반환합니다 `-32010`. |
| `legacy_peer.py --discover-error <reply>` | 2025-11-25 고정 서버이며 `tools` 기능만 있습니다. `<reply>` 응답 방식을 설정합니다 `server/discover`. |
| `broken_peer.py --mode silent` | 요청을 읽고 응답하지 않습니다. |
| `http_peer.py --discover-status <status>` | 2025-11-25 고정 Streamable HTTP 서버이며, 다음을 포함한 요청에 응답합니다 `server/discover` 및 `<status>`. |

## 각 테스트가 입증하는 내용

| 테스트 | 입증하는 내용 | 사양 규칙 |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` 은 2026-07-28을 선택합니다. 와이어 형식에는 `server/discover`, `tools/list`, `tools/call`가 포함되고, `initialize`. `get_forecast` 는 `structuredContent` 해당 `outputSchema`과 일치하는 것을 반환하며, `require_modern` 추적을 승인합니다. | 양쪽 시대를 지원하는 클라이언트는 "**해야 합니다** 를 사용해 `server/discover` 다른 요청을 보내기 전에 먼저 확인" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | 를 사용하는 경우, `-32601`, `-32602`를 전송하고 `-32000`, `Discover` 만 전송한 뒤 피어의 오류를 반환합니다. `server/discover`. `Auto` 는 `initialize` 2025-11-25에서 확인하고 2025-11-25를 선택하며, `refuse_downgrade` 이를 포착합니다. `{}` 결과는 두 모드를 모두 `ExpectedInitResult`로 중단합니다. 최신 피어에서는 `Auto` 도 2026-07-28을 선택합니다. | "대체 동작은 **해서는 안 됩니다** 특정 오류 코드 하나에만 종속되어서는" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))입니다. 구형 서버를 대상으로 하는 최신 전용 클라이언트는 실패합니다: "stdio에서 클라이언트는 **해야 합니다** 를 먼저 전송해 결정적으로 실패하도록 해야 합니다. 그러면 클라이언트는 사용자에게 실행 가능한 오류를 표시합니다" `server/discover` 버전 관리 ([가 없으면](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | 를 사용하지 않고는 대체 동작이 `legacy_version`2026-07-28을 요청하고, `initialize` 버전을 사용합니다. 구형 피어는 여전히 2025-11-25로 응답합니다. `ClientConfig` SDK 동작입니다. 자세한 내용은 | 카드를 참조하세요 [추적 가드는 도구 호출이 성공했더라도 2025-11-25 추적을 거부합니다. 실패한](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | 추적은 입증되지 않은 상태로 남으며, 가드는 이것도 거부합니다. `Discover` 동일한 버전 관리 규칙입니다. 실행 중 조용히 넘어가지 말고 실행 가능한 오류를 표시하세요. | 는 10초 동안 응답이 없으면 대체 동작을 수행합니다. |
| `silent_peers_are_bounded` | `Auto` 는 자체적으로 반환되지 않으므로 호출자의 제한 시간인 `Discover` 여기서는 3초 (에 중단됩니다. 이후) 가 대체 동작을 수행하면 자체 제한 시간이 없는 `Auto` 에서 기다리므로, 응답하지 않는 피어는 호출자의 제한 시간인 `initialize` 여기서는 13초 (에만 중단됩니다.). | "합리적인 시간 제한 내에 응답하지 않는" 피어는 구형입니다 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | 에 대한 401 또는 403은 `server/discover` 두 모드를 모두 중단하며, `WWW-Authenticate` 의 챌린지를 사용합니다 `auth_challenge()`. 어느 쪽도 전송하지 않습니다 `initialize`. | 401과 403은 [인증](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)에서 비롯된 것이지 버전 관리에서 비롯된 것이 아니므로, 시대를 판별하는 증거가 아닙니다 (레슨 정책). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp는 빈 400 응답을 `-32600`. `Discover` 로 변환해 반환하며, `Auto` 는 2025-11-25로 대체 동작을 수행합니다. | 양쪽 시대를 지원하는 클라이언트는 "**할 수 있습니다** 최신 요청을 먼저 시도하여 서버가 구현하는 시대를 감지합니다. `400 Bad Request`의 경우 클라이언트는 **해야 합니다** 대체 동작을 하기 전에 응답 본문을 확인" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | 구형 피어에는 `resources` 기능도 `get_alerts` 도 없습니다. 둘 다 `unsupported`이며, 와이어 형식에는 `resources/list` 이 없고 `tools/call`가 하나뿐입니다. 따라서 `get_forecast`. | 양쪽 당사자는 **해야 합니다** "성공적으로 협상된 기능만 사용하세요" ([2025-11-25 수명 주기](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | 토큰이 없으면 `get_forecast` 를 반환합니다 `-32010`. 결과는 `failed`이고, 클라이언트는 2026-07-28을 유지하며, 어느 모드에서도 `initialize`를 전송하지 않습니다. | 시대는 프로브만으로 결정됩니다. 호출 실패는 조사 실패일 뿐입니다 (레슨 정책). |
| `a_guarded_discover_fails_both_modes` | 피어가 `server/discover` 를 포함한 요청을 거부하면 `-32010`, `Discover` 를 반환합니다 `-32010`. `Auto` 이를 구형으로 간주하고 `initialize`를 전송한 뒤 `LegacyFallbackFailed` 와 `-32010` 엄격한 피어의 `-32022`. | 를 반환합니다 ([버전 관리](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). 레슨 정책은 권한 오류에 대해 대체 동작을 수행하지 않습니다. Rust에서는 이를 위해 `Discover` 를 사용하세요. |
| `output_that_breaks_the_schema_is_a_failure` | 를 사용하면 `--bad-output`rmcp의 `call_tool` 는 잘못된 `structuredContent` 값을 성공으로 반환합니다. `try_tool` 는 `failed`를 보고합니다. 두 시대 모두 동일합니다. | "서버는 <strong>반드시</strong> 이 스키마를 따르는 구조화된 결과를 제공해야 합니다. 클라이언트는 **하는 것이 좋습니다** 이 스키마에 따라 구조화된 결과를 검증할" ([도구](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

의 두 단위 테스트는 `src/lib.rs` 를 확인하고 `check_output` 또한 2026-07-28
`prove_revision` 버전이 없는 요청을 표시하는지 확인합니다. `_meta` rmcp가 수행하는 것과 수행하지 않는 것

## rmcp 3.12.1에서 다음 동작을 관찰했습니다. 소스 코드 줄은

에 있습니다
[Rust 마이그레이션 카드](../../cards/rust.md).

- `Discover` 는 대체 동작을 하지 않습니다. 피어의 오류를 반환하며 자체
  제한 시간도 없습니다.
- `Auto` 는 프로브 요청에 대한 모든 JSON-RPC 오류에서 대체 동작을 수행합니다. 단, 최신
  오류는 예외입니다 `-32022`, `-32021`, 그리고 `-32020`. 테스트에서는 `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)에서 이를 보여 주며, `-32010`를 사용합니다. 또한
  10초 동안 응답이 없으면 대체 동작을 수행합니다. 이 제한 시간은 설정할 수 없습니다.
- 이후 `Auto` 가 대체 동작을 수행하면 `initialize` 요청에는 제한 시간이 없습니다. 따라서
  를 사용해 `tokio::time::timeout` 두 모드 모두에서 시작 과정을 감싸세요.
- 성공 응답이 `DiscoverResult`가 아닌 경우, 예를 들어 `{}`인 경우, 두 모드를 모두
  로 중단합니다 `ExpectedInitResult`. 레슨의 stdio 표에서는 이 응답을
  구형으로 판정하므로, `Auto` 레슨에서 허용한 상황에서도 대체 동작을 하지 않습니다.
- HTTP에서는 401 또는 403이 전송 오류로 유지되므로 `Auto` 는
  다운그레이드하지 않습니다. `auth_challenge()` 는 `WWW-Authenticate` 값을 두 경우 모두 반환하지만,
  는 `is_authorization_required()` 401에 대해서만 `true` 적용됩니다.
- rmcp는 `structuredContent` 를 `outputSchema` 클라이언트에서 확인하지 않습니다. 따라서
  직접 검증하세요. `try_tool` 도 그렇게 합니다.

## 미검증

- **기타 플랫폼.** 테스트는
  `x86_64-pc-windows-gnu` 툴체인을 사용하는 Windows에서만 실행했습니다. Linux, macOS 및 MSVC 빌드는
  실행하지 않았습니다.
- **포맷 및 린트.** `rustfmt` 와 `clippy` 는
  검증 툴체인에 설치되어 있지 않아 `cargo fmt --check` 와 `cargo clippy` 를
  실행하지 않았습니다.
- **포함되지 않은 항목.** 테스트에서는 `-32022` 재시도,
  `-32020` 또는 `-32021` 프로브에서의 MRTR `input_required` 라운드나
  Tasks 확장을 다루지 않습니다. 이 레슨의 고정 피어는 그러한 응답을 생성하지 않습니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->