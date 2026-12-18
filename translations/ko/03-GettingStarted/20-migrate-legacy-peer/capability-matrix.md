# 언어별 기능 검증 매트릭스

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 페이지에서는 각 언어에서 이 강의가 어떤 MCP `2026-07-28` 동작을 어떤 방식으로 검증하는지
보여 줍니다. 각 셀은 다음 중 하나입니다:

- <strong>테스트됨</strong>: 샘플 CI의 테스트가 해당 동작을 실행하고
  정확한 이유로 실패합니다. 셀에는 테스트 이름이 표시됩니다.
- **미지원 예상**: 고정된 SDK에서 이 기능을 제공하지 않습니다. 이는
  실패가 아니라 알려진 제한 사항입니다.
- <strong>미구현</strong>: 이 조합에 대한 샘플이 강의에 없습니다. 셀에
  이유가 표시됩니다.
- <strong>미검증</strong>: 샘플이나 코드 조각은 있지만 이 저장소의 테스트가 해당 동작을
  실행하지 않습니다. 셀에 이유가 표시됩니다.

Go는 참고용 열일 뿐입니다. 강의에는 Go 과정이 없으므로 Go 셀은
평가하지 않습니다. 자세한 내용은 [Go 및 Ruby 참고 사항](cards/reference-go-ruby.md).

다음에 고정된 버전을 기준으로 2026-12-05에 마지막 확인: [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, Node 어댑터 2.1.2를 사용하는 TypeScript 2.4.0, C# 2.4.1, Java
2.2.0, Rust `rmcp` 3.12.1. 모든 "테스트됨" 셀은 2026-12-04 및 2026-12-05에
로컬 샘플 CI 실행을 통과했습니다.

> [!IMPORTANT]
> 이 매트릭스가 모든 셀의 지원을 보장하지는 않습니다. Java 2.2.0의 최신 API는 Tasks를
> 지원하지 않고, 호스팅 Foundry 엔드포인트 두 곳은 와이어 버전을 증명하지 않으며,
> 강의에는 Go 모듈이 없습니다. 이 페이지는 태그가 지정된 안정적인
> MCP 개정판을 기준으로만 다시 설정하세요.

## 핵심 프로토콜

| 동작 | Python | TypeScript | C# | Java | Rust | Go (참고용) |
| --- | --- | --- | --- | --- | --- | --- |
| 공통 9단계 와이어 기록: 검색, `_meta`, `-32022`, `tools/list` 최초의 최신 요청으로, ID는 선택 사항 | 테스트됨: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) 기준 `solution/python` | 테스트됨: `npm test` 실행 `test_transcript.py` 기준 `solution/typescript` | 테스트됨: `test_transcript.py` 기준 `solution/dotnet` | 테스트됨: `test_transcript.py` 기준 `solution/java` | 테스트됨: `test_transcript.py` 기준 `solution/rust` | 참고 전용 |
| 복제본 간에 호출자에 바인딩된 상태 비저장 핸들 (M1) | 테스트됨: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | 테스트됨: 동일한 스크립트를 사용해 `npm test` | 테스트됨: 동일한 스크립트로 테스트 `solution/dotnet` | 테스트됨: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | 테스트됨: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | 참고 전용 |
| stdio에서 요청별 버전 확인 (M2) | 테스트됨: `17 test_protocol.py` | 라벨이 붙은 해결 방법으로 테스트됨: SDK 2.4.0은 `serveStdio` 첫 요청만 확인합니다. 자세한 내용은 [TypeScript 카드](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | 테스트됨: `17 test_protocol.py` | 테스트됨: `17 test_protocol.py` | 테스트됨: `17 test_protocol.py` | 참고 전용 |
| SDK 클라이언트가 버전을 고정 (`ProtocolVersion`, nullable 구조화된 출력, 주석이 달린 콘텐츠) | 테스트됨: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | 테스트됨: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | 테스트됨: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | 미검증: Java 카드에는 최신 클라이언트가 표시되지만, 서버와 URL 클라이언트에만 테스트가 있습니다 | 테스트됨: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | 참고 전용 |
| 이전 피어 폴백, 자동 강등 방지, 미지원과 실패의 구분 (3.20과 강의) | 테스트됨: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 날짜가 지정된 원격 증거 확인을 포함한 테스트 25개 | 테스트됨: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` 사례. 권한 오류가 발생해도 강등되지 않는 경우와 잘못된 `structuredContent` | 테스트됨: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 검사 7개. SDK는 stdio `-32010` 프로브 오류 시 폴백하므로 랩 래퍼에서 이를 거부합니다 | 테스트됨: [`solution/java`](solution/java/README.md), SDK 2.2.0 최신 API의 JUnit 테스트 19개. 자동 폴백은 없으므로 강등은 명시적으로 선택해야 하며 엄격한 클라이언트는 오류를 분명히 표시합니다 | 테스트됨: [`solution/rust`](solution/rust/README.md), 13 `cargo test` 사례; `Discover` 거부 `-32010`, `Auto` 폴백 | 참고 전용 |
| 업스트림 적합성, `0.2.0-alpha.12` 기준 `c37eec8` | 양쪽 역할에 필요한 SDK 클라이언트 시나리오 32개와 부정 테스트가 테스트됨 [`conformance.yml`](../../../../.github/workflows/conformance.yml). 참고 픽스처는 37개를 통과합니다/기준 없이 필요한 서버 시나리오 37개를 테스트합니다. 이는 검증에 29개 검사가 남아 있는 정식 바스켓 서버를 인증하지 않습니다 `not implemented in lesson scope`. [클라이언트 하네스 모의 객체 하나는 명시적으로 레거시입니다](../../.github/conformance/README.md#sdk-client-and-negative-client) | 미구현: 설계상 정식 언어는 하나입니다 | 미구현: 설계상 정식 언어는 하나입니다 | 미구현: 설계상 정식 언어는 하나입니다 | 미구현: 설계상 정식 언어는 하나입니다 | 참고 전용 |

## 상호작용 패턴

| 동작 | Python | TypeScript | C# | Java | Rust | Go (참고용) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, 새 요청 ID, 불투명하게 바인딩된 상태 (M7) | 테스트됨: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | 테스트됨: `npm test` 실행 `18 test_protocol.py` | 테스트됨: `18 test_protocol.py` 기준 `solution/dotnet` | 미구현: Java 3.18 샘플은 URL 모드 클라이언트 전용입니다 | 미구현: Rust 3.18 샘플이 없습니다. [Rust 카드](cards/rust.md) 에는 MRTR 인식 응답 유형이 명시되어 있습니다 | 참고 전용 |
| 알 수 없음 `resultType` 거부됨. 값이 없는 경우 이전 피어에서만 완료를 의미합니다 (M8) | 테스트됨: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | 미구현 | 미구현 | 테스트됨: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) 하나를 다시 작성 `resultType` | 미구현 | 참고 전용 |
| URL 모드 요청: 정확한 대상, 동의, 사전 가져오기 금지, 결과 재시도 (m11) | 테스트됨: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | 미구현 | 미구현 | 테스트됨 (클라이언트 동등성): `UrlClientTest` 및 `parity_check.py` | 미구현 | 참고 전용 |
| `subscriptions/listen`: 확인 응답, 필터, 다시 수신, 재생 없음; 호출 스트림의 진행률 (M4, M9) | 테스트됨: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | 미구현: 요청 사양은 TS 또는 Python을 요구합니다 | 미구현 | 미구현 | 미구현 | 참고 전용 |
| 인증 컨텍스트 간 비공개 캐시; `listChanged` 한 번 무효화 (m5) | 테스트됨: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | 테스트됨: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | 미구현 | 미구현 | 미구현 | 참고 전용 |

## 확장

| 동작 | Python | TypeScript | C# | Java | Rust | Go (참고용) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (안정) 텍스트 대체 기능 포함 | 미구현 | 테스트됨: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | 미구현 | 미구현 | 미구현 | 참고 전용 |
| Tasks (베타): 선택적 사용, 폴링, `tasks/update`, 취소, 호출자 바인딩, 재시작 (M6) | 테스트됨: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | 미구현 | 테스트됨: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) 를 사용 `ModelContextProtocol.Extensions.Tasks` | 미지원 예상: Java SDK 2.2.0의 최신 API는 Tasks를 지원하지 않습니다 | 미구현 | 참고 전용 |
| 확장 기능을 사용하거나 사용하지 않는 확장 협상 (m1) | 테스트됨: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | 미구현 | 테스트됨: `SelfTest.cs` | 미지원 예상: 확장을 테스트하는 Java 코드가 없습니다 | 미구현 | 참고 전용 |
| 이벤트 (베타) 선택 사항 | 테스트됨: `test_events.py` | 미구현 | 미구현 | 미구현 | 미구현 | 참고 전용 |
| 엔터프라이즈 관리형 인증 및 클라이언트 자격 증명 (안정) | 테스트됨: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | 테스트됨: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), 핵심 계약만 해당 | 미구현 | 미구현 | 미구현 | 참고 전용 |

## 전송, 게이트웨이 및 인증

| 동작 | Python | TypeScript | C# | Java | Rust | Go (참고용) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` 본문과 일치; `400` 포함 `-32020` (m4) | 테스트됨: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | 테스트됨: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | 미구현 | 미구현 | 미구현 | 참고 전용 |
| 투영된 헤더는 인증에 사용되지 않음; 범위 거부 및 단계별 인증 | 테스트됨: `test_gateway.py` | 테스트됨: `gateway.test.ts` | 미구현 | 미구현 | 미구현 | 참고 전용 |
| 홉을 통과하는 W3C 추적 컨텍스트 (m2) | 테스트됨: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | 테스트됨: `gateway.test.ts` | 미구현 | 미구현 | 미구현 | 참고 전용 |
| RFC 9207 `iss` 토큰 요청 전에 확인 (m7) | 테스트됨: `test_gateway.py` 단계별 인증 테스트; `test_enterprise_auth.py` | 테스트됨: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | 미구현 | 미구현 | 미구현 | 참고 전용 |
| CIMD 우선, 호환성 폴백으로 DCR 사용 (D4, m8) | 테스트됨: `test_enterprise_auth.py` 등록 테스트 | 테스트됨: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | 미구현 | 미구현 | 미구현 | 참고 전용 |

## 원격 관찰 결과

에서 **2026-12-05 01:47 UTC**, Python이 `mcp==2.3.0` 공개 Microsoft Learn
엔드포인트를 관찰했습니다. 다음 [날짜가 표시된 캡처와 재현 자료는](remote-observations/README.md)
최신 프로브의 실패와 명시적으로 선택된 레거시 연결을 구분합니다.

| 원격 동작 | 증거 및 상태 |
| --- | --- |
| 7월 `server/discover` | 미지원 관찰: HTTP 200 응답에 `-32601`이 포함되었습니다. 엄격한 클라이언트가 강등을 거부했습니다. 7월 지원은 확인되지 않았습니다. |
| 레거시 초기화 및 카탈로그 목록 조회 | 관찰됨: 별도의 연결에서 협상하여 **2025-06-18** 공개 도구 세 개를 나열했습니다. 도구는 호출하지 않았습니다. |
| 인증, 구독, 확장 및 도구 실행 | 미검증: 메타데이터만 확인했으며, 광고된 기능은 테스트하지 않았습니다. |
| Foundry Toolbox 호스팅 엔드포인트 | 미검증: 프로젝트 엔드포인트나 자격 증명을 사용하지 않았습니다. [3.16](../16-foundry-toolbox/README.md) 및 [5.x Foundry toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) 에는 계속 주의 사항이 적용됩니다. 해당 클라이언트는 CI에서 로컬 픽스처를 사용합니다. |
| Inspector, VS Code 및 기타 대화형 호스트 | 이 관찰 결과에서는 미검증입니다. 해당 호스트가 아니라 Python SDK 클라이언트를 사용합니다. |

로컬 `RemoteObservationTests` 은 이러한 캡처를 외부에 접속하지 않고 확인합니다.
Microsoft Learn을 포함해, 어느 쪽도 7월
지원 여부를 입증하지 않는다는 부정적 주장입니다. 호스팅된 엔드포인트는 SDK나 이 스냅샷과 독립적으로 변경될 수 있으므로, 관찰 내용을 프로토콜 보장으로 격상하지 마세요.
페이지를 업데이트하는 방법

## 이 페이지를 업데이트하는 방법

1. 샘플 CI에서 실행되는 테스트를 함께 추가하거나 변경하거나, 명시된
   UNVERIFIED 사유를 제시하세요.
2. 확인한 날짜와 SDK 버전을 기록하세요.
3. SDK에 기능이 추가되었는데, 그 기능이 **지원되지 않을 것으로 예상되던 경우**, 셀을 변경하세요
   테스트를 통과한 후에만.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->