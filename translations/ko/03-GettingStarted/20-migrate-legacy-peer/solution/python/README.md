# Python에서 11월 피어 마이그레이션

> 이 강의는 [MCP 사양 2026-07-28을 대상으로 합니다](https://modelcontextprotocol.io/specification/2026-07-28).

동결된 구형 및 신형 MCP 피어를 프로브하고, 허용하는 경우에만 2025-11-25로 폴백하며
와이어에서 어떤 리비전이 실행되었는지 입증합니다. 먼저
[강의 개요를](../../README.md) 읽으세요.

## 사전 요구 사항 및 설정

Python 3.13.17을 사용하세요. 이 디렉터리에서:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS에서는/Linux에서는 `source .venv/bin/activate` 대신 사용하세요. 유일한
고정 버전은 MCP SDK 2.3.0입니다. 테스트에는 `jsonschema`도 사용되며, SDK가 이미
의존성으로 포함하고 있습니다. pytest로 실행하려면 `"pytest>=9.2.0,<10"` 도 설치하세요.

## 이 폴더의 구성

| 파일 | 역할 |
| --- | --- |
| `modern_peer.py` | 마이그레이션된 서버입니다. `MCPServer` SDK 2.3.0의 서버는 2026-07-28을 제공하면서도 `initialize` 핸드셰이크를 계속 허용합니다. |
| `legacy_peer.py` | 동결된 2025-11-25 서버입니다. `--discover-error` 응답 방식을 결정합니다 `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`또는 `silent`. |
| `broken_peer.py` | 전혀 응답하지 않거나 (`--mode silent`) 비 JSON을 기록하는 피어입니다 (`--mode garbage`). |
| `auth_error_peer.py` | 엄격한 2026-07-28 피어입니다. 설정되지 않으면 -32010으로 호출을 거부합니다 `WEATHER_TOKEN=let-me-in` 가 설정되어 있습니다. `--guard-discover` 프로브도 거부합니다. |
| `http_peer.py` | 프로브에 401, 403 또는 빈 400으로 응답하는 로컬 Streamable HTTP 피어입니다. 테스트 전용입니다. |
| `frozen_wire.py` | 동결된 피어를 위한 표준 라이브러리 JSON-RPC 헬퍼입니다. SDK를 가져오지 않으므로 업그레이드해도 바이트가 바뀌지 않습니다. |
| `probe_client.py` | 클라이언트: 기록용 전송 계층, 폴백 정책, 그리고 `prove_revision`. |
| `observe_learn.py` | 선택적이고 명시적인 `--live` 공개 Learn 엔드포인트 관찰: 검색 또는 별도로 선택한 레거시 카탈로그 목록 조회이며, 도구 호출은 하지 않습니다. |
| `traces/*.jsonl` | 커밋된 이전, 이후 및 폴백 추적 기록입니다. |
| `test_migration.py` | 날짜가 지정된 원격 증거의 해석을 포함한 오프라인 테스트 25개입니다. |

## 실행

각 피어를 시도해 보세요. 기본 프로브 제한 시간은 10초입니다. 차가운
`MCPServer` 을 시작하는 데 몇 초 걸릴 수 있기 때문입니다.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

예상 출력 순서:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)

PermissionDeniedError: server/discover was refused with -32010: Permission denied: set WEATHER_TOKEN
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (no reply to server/discover within 1s)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

두 번째 및 네 번째 명령은 종료 코드 1을 반환합니다. 추가하세요 `--trace my-run.jsonl` 어떤 명령에든 추가하면 JSON Lines 추적 기록을 유지할 수 있습니다.
어떤 명령에든 추가하면 JSON Lines 추적 기록을 유지할 수 있습니다.

커밋된 추적 기록을 다시 작성하려면 다음을 실행하세요 `python -W error probe_client.py --record-traces`.
출력은 바이트 단위로 안정적이므로 `git diff traces` SDK 또는
피어가 와이어에 전송되는 내용을 바꾸지 않는 한 비어 있습니다.

선택적 [원격 관찰은](../../remote-observations/README.md) 다음과 대조합니다
동결된 피어를 날짜가 지정된 공개 엔드포인트와 비교합니다. 네트워크 명령을 사용하려면
`--live`이 필요합니다. 아래 테스트 중 어느 것도 해당 서비스에 접속하지 않습니다.

## 검증

```powershell
python -W error -m unittest -v test_migration
```

또는 pytest를 설치한 경우, `python -m pytest -q`를 실행하세요. 다음을 예상하세요
`Ran 25 tests` 그리고 `OK`을 확인하세요.
테스트
전체 실행에는 약 20~60초가 걸리며, 대부분은 피어 프로세스 시작에 소요됩니다. 모든 피어는
로컬에서 실행되므로 네트워크가 필요하지 않습니다. 응답하지 않는 피어를 기다리는 테스트는 테스트에서 전달하는 0.5초 제한 시간을 사용하며, sleep은 사용하지 않습니다.

| 테스트 | 검증하는 내용 |
| --- | --- |
| `test_discover_success_runs_modern` | (a) A `DiscoverResult` 는 2026-07-28을 선택하며, 도구 사용 전의 유일한 요청은 `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) 인식된 `-32022` 를 사용하면 `data.supported` 서로 호환되는 버전으로 한 번 재시도하며, 다음을 전송하지 않습니다 `initialize`. SDK 피어 및 엄격한 피어에서 실행됩니다. |
| `test_no_mutual_version_never_falls_back` | (b) A `-32022` 서로 호환되는 버전이 없으면 `NoMutualVersionError`을 발생시키며, 폴백하지 않습니다. |
| `test_other_modern_errors_never_fall_back` | `-32020` 와 `-32021` 는 피어가 최신임을 입증하므로 폴백을 유발하지 않습니다. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 및 검색 결과 없음은 모두 폴백을 유발하므로, 폴백은 단일 오류 코드에 종속되지 않습니다. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) 주입된 제한 시간 내에 응답이 없을 때는 허용된 경우 폴백하고, 그렇지 않으면 거부합니다. |
| `test_dead_peer_fails_within_the_bound` | 프로브에도 응답하지 않고 `initialize` 도 반환하지 않는 피어는 제한 시간 내에 실패하며, 추적 기록은 입증되지 않은 상태로 유지됩니다. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | 조용한 다운그레이드는 실패합니다. 2026-07-28을 요구하는 클라이언트는 `DowngradeRefusedError`을 발생시키며, `require_modern` 을 발생시킵니다 `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` 프로브를 보내지 않습니다. 구형 피어는 `tools/call`를 실행하고, SDK가 응답을 거부하며, 추적 가드가 이를 탐지합니다. |
| `test_permission_error_on_the_probe_never_falls_back` | 프로브의 -32010 권한 오류는 `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | 절대 유발하지 않습니다. 최신 시대에는 거부된 호출이 실패이며, 다운그레이드할 이유가 아닙니다. 토큰이 있으면 같은 호출이 성공합니다. |
| `test_http_401_and_403_never_trigger_downgrade` | 프로브에서 HTTP 401 및 403은 `PermissionDeniedError` 레거시가 허용된 경우에도 오류를 발생시킵니다. |
| `test_http_empty_400_falls_back_only_when_allowed` | 빈 HTTP 400은 레거시 증거이므로, 허용된 경우에만 폴백합니다. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | 실험실의 정책이 더 엄격한 이유를 설명합니다. SDK 2.3.0은 `mode="auto"` 맨몸의 401에서 다운그레이드합니다. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` 광고된 `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | 에 대해 유효성을 검사합니다. 부정 사례입니다. 스키마를 깨뜨리는 콘텐츠는 두 시대 모두에서 거부됩니다. |
| `test_unsupported_feature_is_reported_not_failed` | 누락된 기능 또는 도구는 `unsupported` 로 보고되며 아무것도 전송하지 않습니다. |
| `test_committed_traces_prove_old_and_new` | 커밋된 추적 기록은 2025-11-25를 입증합니다 (이전), 2026-07-28 (이후)그리고 의도적인 폴백을 포함합니다. |
| `test_fresh_captures_match_the_committed_traces` | 새로 캡처한 기록이 커밋된 추적 기록과 일치하므로, 와이어의 조용한 변경도 CI에서 실패합니다. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` 매개변수에 `float` 오류가 발생합니다 `InvalidSignature` 도구를 등록할 때. |
| `test_observer_refuses_legacy_without_sending_initialize` | 최신 관찰이 실패해도 레거시 핸드셰이크가 조용히 시작되지는 않습니다. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | 별도의 레거시 옵트인은 협상된 리비전을 기록하고 도구를 실행하지 않은 채 카탈로그 페이지를 나열합니다. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 및 403은 호환성 관찰이 성공한 것으로 처리되지 않고 계속 오류로 남습니다. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | 을 생략하면 `--live` 네트워크에 연결하거나 출력 파일을 생성하기 전에 실패합니다. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | 날짜가 지정된 Learn 캡처는 7월 와이어 증거 게이트를 통과할 수 없습니다. |

폴더의 컴파일 여부를 확인하려면 다음을 실행하세요 `python -m compileall -q .`.

돌아가기: [강의 개요](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->