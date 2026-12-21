# Python에서 11월 피어 마이그레이션

> 이 강의는 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

고정된 구형 및 신형 MCP 피어를 탐색하고, 허용한 경우에만 2025-11-25로 대체하며
실제 전송 데이터로 어떤 리비전이 실행됐는지 입증합니다. 먼저
[강의 개요](../../README.md) 를 읽으세요.

## 사전 요구 사항 및 설정

Python 3.13.17을 사용하세요. 이 디렉터리에서:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS에서는/Linux에서는 다음을 사용해 활성화하고 `source .venv/bin/activate` 대신 사용하세요. 유일한
고정 버전은 MCP SDK 2.3.0입니다. 테스트에서는 또한 `jsonschema`를 사용합니다. SDK에서 이미
의존 항목으로 사용합니다. pytest로 테스트를 실행하려면 이것도 `"pytest>=9.2.0,<10"` 설치하세요.

## 이 폴더의 구성

| 파일 | 역할 |
| --- | --- |
| `modern_peer.py` | 마이그레이션된 서버입니다. `MCPServer` SDK 2.3.0에서 2026-07-28을 제공하며, 여전히 다음 핸드셰이크를 수락합니다. `initialize` 핸드셰이크입니다. |
| `legacy_peer.py` | 고정된 2025-11-25 서버입니다. `--discover-error` 응답 방식을 선택합니다 `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`또는 `silent`. |
| `broken_peer.py` | 응답하지 않거나 (`--mode silent`) 비 JSON 데이터를 쓰는 피어입니다. (`--mode garbage`). |
| `auth_error_peer.py` | 엄격한 2026-07-28 피어로, 다음이 설정되지 않으면 호출을 -32010으로 거부합니다. `WEATHER_TOKEN=let-me-in` 가 설정되어 있습니다. `--guard-discover` 탐색 요청도 거부합니다. |
| `http_peer.py` | 탐색 요청에 401, 403 또는 빈 400으로 응답하는 로컬 Streamable HTTP 피어입니다. 테스트 전용입니다. |
| `frozen_wire.py` | 고정 피어용 표준 라이브러리 JSON-RPC 도우미입니다. SDK를 가져오지 않으므로 업그레이드해도 전송 바이트는 바뀌지 않습니다. |
| `probe_client.py` | 클라이언트: 기록용 전송, 폴백 정책, 그리고 `prove_revision`. |
| `observe_learn.py` | 선택적으로 명시적인 `--live` 공개 Learn 엔드포인트 관찰: 탐색 또는 별도로 선택한 레거시 카탈로그 목록이며, 도구 호출은 하지 않습니다. |
| `traces/*.jsonl` | 커밋된 이전, 이후 및 폴백 추적 기록입니다. |
| `test_migration.py` | 날짜가 지정된 원격 증거의 해석을 포함한 오프라인 테스트 25개입니다. |

## 실행

각 피어를 테스트해 보세요. 기본 탐색 시간 제한은 10초입니다. 콜드
`MCPServer` 시작에는 몇 초가 걸릴 수 있기 때문입니다.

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

두 번째 및 네 번째 명령은 종료 코드 1로 끝납니다. 다음을 추가하세요. `--trace my-run.jsonl` 를
모든 명령에 추가하면 JSON Lines 추적 기록이 유지됩니다.

커밋된 추적 기록을 다시 작성하려면 다음을 실행하세요. `python -W error probe_client.py --record-traces`.
출력은 바이트 단위로 안정적이므로 `git diff traces` SDK 또는
피어가 전송 데이터를 바꾸지 않는 한 비어 있습니다.

선택적 [원격 관찰](../../remote-observations/README.md) 은
고정 피어를 날짜가 지정된 공개 엔드포인트와 대조합니다. 네트워크 명령을 실행하려면
`--live`가 필요합니다. 아래 테스트는 해당 서비스에 연결하지 않습니다.

## 검증

```powershell
python -W error -m unittest -v test_migration
```

또는 pytest가 설치되어 있다면 `python -m pytest -q`를 실행하세요. 다음을 예상합니다.
`Ran 25 tests` 및 `OK`입니다. 테스트
제품군은 약 20~60초가 걸리며, 대부분은 피어 프로세스를 시작하는 데 소요됩니다. 모든 피어는
로컬에서 실행되므로 네트워크가 필요하지 않습니다. 응답 없는 피어를 기다리는 테스트는
테스트에서 전달하는 0.5초 시간 제한을 사용하며, sleep은 사용하지 않습니다.

| 테스트 | 검증 내용 |
| --- | --- |
| `test_discover_success_runs_modern` | (a) 는 `DiscoverResult` 2026-07-28을 선택하며, 도구를 사용하기 전 유일한 요청은 다음입니다. `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) 인식된 `-32022` 는 `data.supported` 상호 지원되는 버전으로 한 번 재시도하며 다음을 전송하지 않습니다. `initialize`SDK 피어 및 엄격한 피어에서 실행됩니다. |
| `test_no_mutual_version_never_falls_back` | (b) 상호 지원되는 버전이 없는 `-32022` 는 `NoMutualVersionError`를 발생시키며, 폴백하지 않습니다. |
| `test_other_modern_errors_never_fall_back` | `-32020` 및 `-32021` 는 피어가 최신 버전임을 입증하므로 폴백을 유발하지 않습니다. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 및 탐색 결과가 아닌 응답은 모두 폴백을 유발하므로, 폴백이 특정 오류 코드 하나에 좌우되지 않습니다. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) 주입된 시간 제한 내에 응답이 없으면 허용된 경우 폴백하고, 그렇지 않으면 거부합니다. |
| `test_dead_peer_fails_within_the_bound` | 탐색 요청에도 응답하지 않고 `initialize` 하는 피어는 제한 시간 내에 실패하며, 추적 기록은 입증되지 않은 상태로 유지됩니다. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | 조용한 다운그레이드는 실패합니다. 2026-07-28을 요구하는 클라이언트는 `DowngradeRefusedError`를 발생시키며, `require_modern` 를 발생시킵니다. `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` 는 탐색 요청을 보내지 않습니다. 구형 피어는 `tools/call`를 실행하고, SDK는 이어서 응답을 거부하며, 추적 기록 가드가 이를 감지합니다. |
| `test_permission_error_on_the_probe_never_falls_back` | 탐색 요청에 대한 -32010 권한 오류는 절대 `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | 를 유발하지 않습니다. 최신 버전 환경에서 거부된 호출은 다운그레이드 사유가 아니라 실패입니다. 토큰이 있으면 동일한 호출이 성공합니다. |
| `test_http_401_and_403_never_trigger_downgrade` | 탐색 요청에 대한 HTTP 401 및 403은 `PermissionDeniedError` 레거시가 허용된 경우에도 발생합니다. |
| `test_http_empty_400_falls_back_only_when_allowed` | 빈 HTTP 400은 레거시 증거이므로 허용된 경우에만 폴백합니다. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | 실험실 정책이 더 엄격한 이유를 설명합니다. SDK 2.3.0은 `mode="auto"` 단순한 401 응답만으로 다운그레이드합니다. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` 광고된 `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | 에 따라 검증합니다. 부정 사례: 스키마를 위반하는 콘텐츠는 두 버전 환경 모두에서 거부됩니다. |
| `test_unsupported_feature_is_reported_not_failed` | 누락된 기능 또는 도구는 다음으로 보고되며 `unsupported` 아무것도 전송하지 않습니다. |
| `test_committed_traces_prove_old_and_new` | 커밋된 추적 기록은 2025-11-25가 (이전), 2026-07-28 (이후)및 의도적인 폴백을 입증합니다. |
| `test_fresh_captures_match_the_committed_traces` | 새로 캡처한 결과가 커밋된 추적 기록과 일치하므로, 전송 데이터에 조용한 변경이 있으면 CI가 실패합니다. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` 도구를 `float` 매개변수에서 등록하면 `InvalidSignature` 를 발생시킵니다. |
| `test_observer_refuses_legacy_without_sending_initialize` | 최신 버전 관찰이 실패해도 레거시 핸드셰이크를 조용히 시작하지 않습니다. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | 별도의 레거시 옵트인으로 협상된 리비전을 기록하고 도구를 실행하지 않은 채 카탈로그 페이지를 나열합니다. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 및 403은 성공적인 호환성 관찰이 아니라 오류로 남습니다. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | 를 생략하면 `--live` 네트워크 연결이나 출력 파일 생성 전에 실패합니다. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | 날짜가 지정된 Learn 캡처 결과는 7월 전송 증거 관문을 통과할 수 없습니다. |

폴더의 컴파일을 확인하려면 다음을 실행하세요. `python -m compileall -q .`.

다음으로 돌아가기: [강의 개요](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->