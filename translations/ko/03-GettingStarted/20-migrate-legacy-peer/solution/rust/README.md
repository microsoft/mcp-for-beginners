# Rust에서 구형 피어 연습

> 이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 Cargo 프로젝트는 강의의 구형 피어와/신형 피어 연습을
공식 Rust SDK인 `rmcp` 3.12.1을 사용해 실행합니다. 테스트는 고정된 Python 피어를
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)에서 시작하고, 각 rmcp 수명 주기 모드로 연결해
모든 JSON-RPC 메시지를 기록합니다. 어떤 리비전이 실행되었는지 입증하고, 조용한
다운그레이드를 실패로 처리하며, 지원되지 않는 기능과 실패한 기능을 구분해 보고합니다.
먼저 [강의](../../README.md) 와
[Rust 마이그레이션 카드](../../cards/rust.md) 를 읽으세요.

## 사전 요구 사항

- Rust 1.100.1 (에디션 2024 `rust-version = "1.100"`)입니다. 크레이트는
  `rmcp = "=3.12.1"`를 고정하며, `Cargo.lock` 가 커밋되어 있으므로 항상 전달하세요.
  `--locked`.
- Python 3.13을 `PATH` 의 `python`값으로 사용합니다. 피어는 표준 라이브러리만 사용하므로
  설치할 것이 없습니다. 다른 인터프리터를 사용하려면 `PYTHON`
  환경 변수에 해당 경로를 설정하세요.

HTTP 테스트는 TLS 없이 rmcp의 reqwest 전송을 사용하므로 빌드에
C 컴파일러가 필요하지 않습니다. Windows GNU 툴체인에서는 강의 17의
[Windows GNU 툴체인 참고 사항](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
을 따르세요.

## 테스트 실행

이 폴더에서 실행하세요:

```powershell
cargo test --locked
```

테스트 바이너리마다 하나씩, 결과 네 줄이 표시됩니다:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` 약 13초가 걸립니다. 왜냐하면 `Auto` 은 조용한 피어를 10초간 기다린 뒤
대체 동작으로 넘어가기 때문입니다. 모든 시작 과정에는 시간 제한이 적용되므로
피어가 고장 나면 테스트가 멈추지 않고 실패합니다.

## 프로젝트 구성

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) 에는 헬퍼가 있습니다. 이 헬퍼는
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` 임의의 rmcp 클라이언트 전송을 감싸고 각 메시지를
    `Trace`에 기록합니다. Python 추적 로그와 동일한 `{"dir", "message"}` 형식입니다.
  - `connect` 은 `serve_with_lifecycle` 내에서 호출됩니다. `tokio::time::timeout`.
  - `refuse_downgrade` rmcp가 2026-07-28을 선택하지 않으면 실패합니다.
  - `prove_revision` 와 `require_modern` 만으로 어떤
    리비전이 실행되었는지 판단합니다.
  - `try_tool` 와 `try_resources` 을 반환합니다. `ok`, `unsupported`또는 `failed`.
  - `check_output` 은 `structuredContent` 도구의
    `outputSchema`에 대해 검사합니다. 여기서는 `type`, `properties`, `required`와 `items`,
    만 있으면 충분합니다. 프로덕션에서는 완전한 JSON Schema 검증기를 사용하세요.
    프로덕션 환경에서는 완전한 JSON Schema 검증기를 사용하세요.
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) 은 `Discover` 이 `Auto`
  리비전을 선택하는 방식을 다룹니다.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) 은 Streamable HTTP 응답을 다룹니다.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) 은 지원되지 않는 경우와 실패
  결과, 출력 스키마를 다룹니다.

피어는 다음과 같습니다:

| 피어 | 동작 |
| --- | --- |
| `auth_error_peer.py` 을 사용하는 `WEATHER_TOKEN=let-me-in` | 엄격한 2026-07-28 서버입니다. 이 서버는 `initialize` 을 포함하지 않는 `-32022`을 거부합니다. 토큰이 없으면 `get_forecast` 을 반환합니다. `-32010`. |
| `legacy_peer.py --discover-error <reply>` | 기능만 있는 고정된 2025-11-25 서버입니다. `tools` 기능을 사용합니다. `<reply>` 응답 방식을 결정합니다. `server/discover`. |
| `broken_peer.py --mode silent` | 요청을 읽고 응답하지 않습니다. |
| `http_peer.py --discover-status <status>` | 을 반환하는 고정된 2025-11-25 Streamable HTTP 서버입니다. `server/discover` 을 포함하는 `<status>`. |

## 각 테스트가 입증하는 내용

| 테스트 | 입증하는 내용 | 사양 규칙 |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` 은 2026-07-28을 선택합니다. 와이어 형식은 `server/discover`, `tools/list`, `tools/call`이며, `initialize`. `get_forecast` 은 `structuredContent` 과 일치하는 `outputSchema`을 반환하고, `require_modern` 은 추적 로그를 받아들입니다. | 시대 호환 클라이언트는 "**해야 합니다.** 를 사용해 탐색한 뒤 다른 요청을 보내야 합니다 `server/discover` " ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | 를 사용하면 `-32601`, `-32602`을 포함하며, `-32000`, `Discover` 은 `server/discover`. `Auto` 을 하나만 보낸 뒤 피어의 오류를 반환합니다. `initialize` 는 2025-11-25에서 `refuse_downgrade` 를 포착하고, `{}` 결과는 두 모드를 모두 중단합니다. `ExpectedInitResult`현대 피어에서는 `Auto` 도 2026-07-28을 선택합니다. | 대체 동작은 **해서는 안 됩니다.** 특정 오류 코드 하나에 좌우되어서는 안 됩니다 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))전용 클라이언트가 레거시 서버에 연결되면 실패합니다. "stdio에서 클라이언트는 **해야 합니다.** 를 먼저 보내 결정적으로 실패하게 해야 합니다. 그러면 클라이언트는 사용자에게 조치 가능한 오류를 표시합니다" `server/discover` 를 ([버전 관리](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | 이 없으면 `legacy_version`대체 동작은 `initialize` 2026-07-28을 요청하며, 이는 `ClientConfig` 버전입니다. 레거시 피어는 여전히 2025-11-25로 응답합니다. | SDK 동작. 자세한 내용은 [카드](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | 를 참조하세요. 추적 가드는 도구 호출이 성공했더라도 2025-11-25 추적 로그를 거부합니다. 실패한 `Discover` 호출은 입증되지 않은 추적 로그를 남기며, 가드는 이 역시 거부합니다. | 동일한 버전 관리 규칙입니다. 조치 가능한 오류를 표시하고, 조용히 실행하지 마세요. |
| `silent_peers_are_bounded` | `Auto` 은 10초간 응답이 없으면 대체 동작을 수행합니다. `Discover` 은 자체적으로 반환하지 않으므로 호출자의 제한 시간이 (여기서는 3초) 후 중단시킵니다. 대체 동작을 수행한 뒤 `Auto` 은 `initialize` 에서 대기하며 자체 제한 시간은 없으므로, 응답하지 않는 피어는 호출자의 제한 시간으로만 중단됩니다 (여기서는 13초). | 피어가 "합리적인 시간 제한 내에 응답하지 않는 경우"는 레거시로 간주됩니다 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | 의 401 또는 403은 `server/discover` 두 모드를 모두 중단하며, `WWW-Authenticate` 요청을 통해 받은 `auth_challenge()`응답입니다. 어느 쪽도 `initialize`. | 401과 403은 [인증](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)에서 비롯되며 버전 관리 때문이 아니므로, 시대를 판별할 근거가 아닙니다 (강의 정책). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp는 빈 400 응답을 `-32600`. `Discover` 으로 변환하고, `Auto` 은 2025-11-25로 대체 동작을 수행합니다. | 시대 호환 클라이언트는 "**할 수 있습니다.** 먼저 현대식 요청을 시도해 서버가 어느 시대를 구현하는지 감지할 수 있습니다. `400 Bad Request`에서는 클라이언트가 **해야 합니다.** 대체 동작을 하기 전에 응답 본문을 확인해야 합니다" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | 레거시 피어에는 `resources` 기능도 `get_alerts` 도 없습니다. 둘 다 `unsupported`이며 와이어 형식에는 `resources/list` 도 하나만 있습니다. `tools/call`이므로 `get_forecast`. | 양측은 **해야 합니다.** 성공적으로 협상된 기능만 사용해야 합니다" ([2025-11-25 수명 주기](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | 토큰이 없으면 `get_forecast` 을 반환합니다. `-32010`결과는 `failed`이며, 클라이언트는 2026-07-28을 유지하고 어느 모드에서도 `initialize`를 보내지 않습니다. | 시대는 탐색 요청만으로 판별합니다. 호출 실패는 조사를 위한 실패입니다 (강의 정책). |
| `a_guarded_discover_fails_both_modes` | 피어가 `server/discover` 을 거부하면 `-32010`, `Discover` 은 `-32010`. `Auto` 을 전송하고 이를 레거시로 간주하며, `initialize`을 반환합니다. `LegacyFallbackFailed` 와 `-32010` 엄격한 피어의 `-32022`. | 인식된 현대식 오류가 아닌 모든 응답은 "레거시 서버를 식별"합니다 ([버전 관리](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions))를 참조하세요. 강의 정책은 권한 오류에 대해 대체 동작을 수행하지 않습니다. Rust에서는 이를 위해 `Discover` 를 사용하세요. |
| `output_that_breaks_the_schema_is_a_failure` | 이 있을 때 `--bad-output`의 `call_tool` 는 잘못된 `structuredContent` 을 성공으로 반환합니다. `try_tool` 은 `failed`을 양 시대 모두에서 보고합니다. | 서버는 **해야 합니다.** 이 스키마에 부합하는 구조화된 결과를 제공해야 합니다. 클라이언트는 **해야 합니다.** 구조화된 결과가 이 스키마에 부합하는지 검증해야 합니다" ([도구](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

의 단위 테스트 두 개는 `src/lib.rs` 를 확인하며, `check_output` 은
`prove_revision` 2026-07-28 버전이 없는 요청을 표시합니다. `_meta` 를 참조하세요.

## rmcp의 동작과 한계

rmcp 3.12.1에서 다음 동작을 확인했습니다. 소스 코드 행은
[Rust 마이그레이션 카드](../../cards/rust.md).

- `Discover` 는 대체 동작을 하지 않습니다. 피어의 오류를 반환하며 자체
  제한 시간도 없습니다.
- `Auto` 은 탐색 요청에서 발생한 모든 JSON-RPC 오류에 대해 대체 동작을 합니다. 단, 현대식
  오류는 제외합니다 `-32022`, `-32021`와 `-32020`에 대해서는 테스트에서 확인했습니다. `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)와 `-32010`를 포함합니다. 또한
  10초간 응답이 없으면 대체 동작을 합니다. 이 제한 시간은 설정할 수 없습니다.
- 이후 `Auto` 가 대체 동작을 수행하면 `initialize` 요청에는 제한 시간이 없습니다. 양쪽 모드 모두에서
  시작 과정을 `tokio::time::timeout` 로 감싸세요.
- 이 아닌 성공 응답은 `DiscoverResult`와 같은 `{}`두 모드를 모두 중단하고
  를 반환합니다. `ExpectedInitResult`강의의 stdio 표에서는 이 응답을
  레거시로 간주하므로 `Auto` 강의에서 허용하는 상황에서도 대체 동작을 하지 않습니다.
- HTTP에서는 401 또는 403이 전송 오류로 유지되므로 `Auto` 는
  다운그레이드하지 않습니다. `auth_challenge()` 은 두 경우 모두 `WWW-Authenticate` 값을 반환하지만,
  은 `is_authorization_required()` 401에 대해서만 `true` 적용됩니다.
- rmcp는 클라이언트에서 `structuredContent` 을 `outputSchema` 에 대해 검사하지 않습니다.
  직접 검증하세요. 이는 `try_tool` 에서 하는 방식과 같습니다.

## 검증되지 않음

- **기타 플랫폼.** 테스트는
  `x86_64-pc-windows-gnu` 툴체인을 사용하는 Windows에서만 실행했습니다. Linux, macOS, MSVC 빌드는
  실행하지 않았습니다.
- **포맷 및 린트.** `rustfmt` 와 `clippy` 은 검증용 툴체인에 설치되지 않았으므로,
  와 `cargo fmt --check` 는 `cargo clippy` 설치되지 않아
  실행하지 않았습니다.
- **다루지 않은 항목.** 테스트에서는 다음을 확인하지 않습니다: `-32022` 재시도,
  `-32020` 또는 `-32021` 탐색 요청의 MRTR `input_required` 라운드나
  Tasks 확장 기능. 이 강의의 고정 피어는 이러한 응답을 생성하지 않습니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->