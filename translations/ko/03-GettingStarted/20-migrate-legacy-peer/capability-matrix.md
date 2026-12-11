# 기능 매트릭스: 각 언어가 입증하는 내용

이 강의의 기준은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 페이지에서는 어떤 MCP `2026-07-28` 동작을 이 강의가 각
언어에서 어떤 방식으로 입증하는지 보여 줍니다. 각 셀은 다음 중 하나입니다:

- <strong>테스트됨</strong>: 샘플 CI의 테스트에서 해당 동작을 실행하고 올바른
  이유로 실패합니다. 셀에 테스트 이름이 표시됩니다.
- **지원되지 않는 것으로 예상됨**: 고정된 SDK에서 이 기능을 제공하지 않습니다. 이는
  실패가 아니라 알려진 한계입니다.
- **구현되지 않음**: 이 조합에 대한 샘플이 강의에 없습니다. 셀에
  그 이유가 표시됩니다.
- **검증되지 않음**: 샘플이나 코드 조각은 있지만 이 저장소의 테스트에서 해당
  동작을 실행하지 않습니다. 셀에 그 이유가 표시됩니다.

Go는 참고용 열일 뿐입니다. 강의에는 Go 트랙이 없으므로 Go 셀은
평가하지 않습니다. 자세한 내용은 [Go 및 Ruby 참고 사항](cards/reference-go-ruby.md).

마지막 확인 날짜: 2026-12-05. 다음의 고정 버전을 기준으로 확인했습니다: [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, Node 어댑터 2.1.2를 사용하는 TypeScript 2.4.0, C# 2.4.1, Java
2.2.0, Rust `rmcp` 3.12.1. 모든 '테스트됨' 셀은 로컬 샘플 CI
실행에서 2026-12-04 및 2026-12-05에 통과했습니다.

> [!IMPORTANT]
> 이 매트릭스가 모든 셀을 보장하는 것은 아닙니다. Java 2.2.0의 최신 API는 Tasks를
> 지원하지 않으며, 호스팅된 Foundry 엔드포인트 두 곳은 와이어 개정판을 증명하지 않고,
> 강의에는 Go 모듈이 없습니다. 이 페이지는 태그가 지정된 안정적인
> MCP 개정판만을 기준으로 다시 설정하세요.

## 핵심 프로토콜

| 동작 | Python | TypeScript | C# | Java | Rust | Go (참고) |
| --- | --- | --- | --- | --- | --- | --- |
| 공통 9단계 와이어 트랜스크립트: 검색, `_meta`, `-32022`, `tools/list` 첫 번째 최신 요청으로, identity는 선택 사항 | 테스트됨: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) 기준 `solution/python` | 테스트됨: `npm test` 실행 `test_transcript.py` 기준 `solution/typescript` | 테스트됨: `test_transcript.py` 기준 `solution/dotnet` | 테스트됨: `test_transcript.py` 기준 `solution/java` | 테스트됨: `test_transcript.py` 기준 `solution/rust` | 참고 전용 |
| 복제본 간 호출자에 바인딩되는 무상태 핸들 (M1) | 테스트됨: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | 테스트됨: 동일한 스크립트를 통해 `npm test` | 테스트됨: 동일한 스크립트를 대상으로 `solution/dotnet` | 테스트됨: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | 테스트됨: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | 참고 전용 |
| stdio에서 요청별 버전 확인 (M2) | 테스트됨: `17 test_protocol.py` | 테스트됨, 명시된 우회 방법 포함: SDK 2.4.0은 `serveStdio` 첫 번째 요청만 확인합니다. 자세한 내용은 [TypeScript 카드](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | 테스트됨: `17 test_protocol.py` | 테스트됨: `17 test_protocol.py` | 테스트됨: `17 test_protocol.py` | 참고 전용 |
| SDK 클라이언트가 개정판을 고정함 (`ProtocolVersion`, nullable 구조화 출력, 주석이 달린 콘텐츠) | 테스트됨: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | 테스트됨: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | 테스트됨: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | 검증되지 않음: Java 카드는 최신 클라이언트를 보여 주지만, 서버와 URL 클라이언트에만 테스트가 있습니다 | 테스트됨: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | 참고 전용 |
| 이전 피어 폴백, 자동 다운그레이드 방지, 지원되지 않음과 실패의 구분 (강의 3.20) | 테스트됨: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 날짜가 있는 원격 증거 확인을 포함한 테스트 25개 | 테스트됨: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` 사례. 권한 오류가 발생해도 다운그레이드하지 않는 경우와 잘못된 `structuredContent` | 테스트됨: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 검사 7개. SDK가 stdio `-32010` 프로브 오류 시 폴백하므로 실습 래퍼가 이를 거부합니다 | 테스트됨: [`solution/java`](solution/java/README.md), SDK 2.2.0 최신 API에 대한 JUnit 테스트 19개. 자동 폴백은 없으므로 다운그레이드는 명시적으로 선택해야 하며 엄격한 클라이언트는 오류를 명확히 보고합니다 | 테스트됨: [`solution/rust`](solution/rust/README.md), 13 `cargo test` 사례; `Discover` 거부 `-32010`, `Auto` 폴백 | 참고 전용 |
| 업스트림 적합성, `0.2.0-alpha.12` 기준 `c37eec8` | 양쪽 역할에 필요한 SDK 클라이언트 시나리오 32개와 부정 제어 테스트를 [`conformance.yml`](../../../../.github/workflows/conformance.yml)포함하여 테스트됨. 참고 픽스처는 37개/기준 없이 필수 서버 시나리오 37개를 통과합니다. 이는 '레거시'로 표시된 검사 29개를 유지하는 표준 바스켓 서버를 인증하는 것은 아닙니다 `not implemented in lesson scope`. [클라이언트 하네스의 모의 객체 하나는 명시적으로 레거시입니다](../../.github/conformance/README.md#sdk-client-and-negative-client) | 구현되지 않음: 설계상 표준 언어는 하나뿐입니다 | 구현되지 않음: 설계상 표준 언어는 하나뿐입니다 | 구현되지 않음: 설계상 표준 언어는 하나뿐입니다 | 구현되지 않음: 설계상 표준 언어는 하나뿐입니다 | 참고 전용 |

## 상호작용 패턴

| 동작 | Python | TypeScript | C# | Java | Rust | Go (참고) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, 새 요청 ID, 불투명한 바인딩 상태 (M7) | 테스트됨: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | 테스트됨: `npm test` 실행 `18 test_protocol.py` | 테스트됨: `18 test_protocol.py` 기준 `solution/dotnet` | 구현되지 않음: Java 3.18 샘플은 URL 모드 클라이언트만 제공합니다 | 구현되지 않음: Rust 3.18 샘플이 없습니다. [Rust 카드](cards/rust.md) MRTR 인식 응답 유형을 명시합니다 | 참고 전용 |
| 알 수 없음 `resultType` 거부됨. 이전 피어에 한해서만 누락된 경우 완료로 간주합니다 (M8) | 테스트됨: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | 구현되지 않음 | 구현되지 않음 | 테스트됨: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) 하나를 다시 작성 `resultType` | 구현되지 않음 | 참고 전용 |
| URL 모드 elicitation: 정확한 대상, 동의, 미리 가져오지 않기, 결과 재시도 (m11) | 테스트됨: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | 구현되지 않음 | 구현되지 않음 | 테스트됨 (클라이언트 동등성): `UrlClientTest` 및 `parity_check.py` | 구현되지 않음 | 참고 전용 |
| `subscriptions/listen`: 승인, 필터, 다시 구독, 재생 없음; 호출 스트림에서 진행 상황 보고 (M4, M9) | 테스트됨: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | 구현되지 않음: 요청 사항은 TS 또는 Python입니다 | 구현되지 않음 | 구현되지 않음 | 구현되지 않음 | 참고 전용 |
| 인증 컨텍스트 간 비공개 캐시; `listChanged` 한 번 무효화 (m5) | 테스트됨: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | 테스트됨: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | 구현되지 않음 | 구현되지 않음 | 구현되지 않음 | 참고 전용 |

## 확장

| 동작 | Python | TypeScript | C# | Java | Rust | Go (참고) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (안정) 텍스트 대체 항목 포함 | 구현되지 않음 | 테스트됨: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | 구현되지 않음 | 구현되지 않음 | 구현되지 않음 | 참고 전용 |
| Tasks (베타): 선택적 사용, 폴링, `tasks/update`, 취소, 호출자 바인딩, 재시작 (M6) | 테스트됨: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | 구현되지 않음 | 테스트됨: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) 사용 `ModelContextProtocol.Extensions.Tasks` | 지원되지 않는 것으로 예상됨: Java SDK 2.2.0의 최신 API는 Tasks를 지원하지 않습니다 | 구현되지 않음 | 참고 전용 |
| 확장 기능을 포함하거나 포함하지 않은 확장 협상 (m1) | 테스트됨: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | 구현되지 않음 | 테스트됨: `SelfTest.cs` | 지원되지 않는 것으로 예상됨: Java 확장 기능을 실행하는 항목이 없습니다 | 구현되지 않음 | 참고 전용 |
| 이벤트 (베타) 선택 사항 | 테스트됨: `test_events.py` | 구현되지 않음 | 구현되지 않음 | 구현되지 않음 | 구현되지 않음 | 참고 전용 |
| 엔터프라이즈 관리형 권한 부여 및 클라이언트 자격 증명 (안정) | 테스트됨: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | 테스트됨: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), 핵심 계약에 한함 | 구현되지 않음 | 구현되지 않음 | 구현되지 않음 | 참고 전용 |

## 전송, 게이트웨이 및 권한 부여

| 동작 | Python | TypeScript | C# | Java | Rust | Go (참고) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` 본문과 일치; `400` 포함 `-32020` (m4) | 테스트됨: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | 테스트됨: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | 구현되지 않음 | 구현되지 않음 | 구현되지 않음 | 참고 전용 |
| 투영된 헤더는 권한을 부여하지 않음; 범위 거부 및 상향 인증 | 테스트됨: `test_gateway.py` | 테스트됨: `gateway.test.ts` | 구현되지 않음 | 구현되지 않음 | 구현되지 않음 | 참고 전용 |
| 홉을 거치는 W3C 추적 컨텍스트 (m2) | 테스트됨: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | 테스트됨: `gateway.test.ts` | 구현되지 않음 | 구현되지 않음 | 구현되지 않음 | 참고 전용 |
| RFC 9207 `iss` 토큰 요청 전에 확인 (m7) | 테스트됨: `test_gateway.py` 상향 인증 테스트; `test_enterprise_auth.py` | 테스트됨: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | 구현되지 않음 | 구현되지 않음 | 구현되지 않음 | 참고 전용 |
| CIMD를 우선 사용하고, 호환성 폴백으로 DCR 사용 (D4, m8) | 테스트됨: `test_enterprise_auth.py` 등록 테스트 | 테스트됨: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | 구현되지 않음 | 구현되지 않음 | 구현되지 않음 | 참고 전용 |

## 원격 관찰 결과

기준: **2026-12-05 01:47 UTC**, Python `mcp==2.3.0` 공개 Microsoft
Learn 엔드포인트를 관찰했습니다. [날짜가 표시된 캡처 및 재현 자료는](remote-observations/README.md)
최신 프로브의 실패와 명시적으로 선택된 레거시 연결을 구분합니다.

| 원격 동작 | 증거 및 상태 |
| --- | --- |
| 7월 `server/discover` | 지원되지 않는 것으로 관찰됨: HTTP 200 응답에 `-32601`이 포함되어 있었습니다. 엄격한 클라이언트는 다운그레이드를 거부했습니다. 7월 당시 지원 여부는 확인되지 않았습니다. |
| 레거시 초기화 및 카탈로그 목록 조회 | 별도 연결에서 다음을 협상한 것으로 관찰됨: **2025-06-18** 공개 도구 3개를 나열했습니다. 도구는 호출하지 않았습니다. |
| 권한 부여, 구독, 확장 기능 및 도구 실행 | 검증되지 않음: 메타데이터만 확인했으며, 광고된 기능은 실행해 보지 않았습니다. |
| Foundry Toolbox 호스팅 엔드포인트 | 검증되지 않음: 프로젝트 엔드포인트나 자격 증명을 사용하지 않았습니다. [3.16](../16-foundry-toolbox/README.md) 및 [5.x Foundry toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) 에는 관련 주의 사항이 있으며, 해당 클라이언트는 CI에서 로컬 픽스처를 사용합니다. |
| Inspector, VS Code 및 기타 대화형 호스트 | 이 관찰로는 검증되지 않음: 이러한 호스트가 아니라 Python SDK 클라이언트를 사용합니다. |

로컬 `RemoteObservationTests` 은 이러한 캡처를 외부에 접속하지 않고 확인합니다
Microsoft Learn, 부정적 주장 포함. 어느 쪽도 입증하지 못하는 사항: 7월
지원. 호스팅된 엔드포인트는 해당 SDK나 이러한
스냅샷과 별개로 변경될 수 있으므로, 관찰된 내용을 프로토콜 보장 사항으로 간주하지 마세요.

## 이 페이지를 업데이트하는 방법

1. 샘플 CI에서 실행하는 테스트나 명시된
   UNVERIFIED 사유가 있는 경우에만 셀을 추가하거나 변경하세요.
2. 확인한 날짜와 SDK 고정 버전을 기록하세요.
3. SDK에 이전에 다음 상태였던 기능이 추가되면: **지원되지 않을 것으로 예상됨**, 셀을 변경하세요.
   단, 테스트를 통과한 후에만 변경하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->