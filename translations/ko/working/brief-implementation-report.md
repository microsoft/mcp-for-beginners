# 프로덕션 격차 브리프: 구현 보고서

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**보고서 날짜:** 2026-12-05.
**브리프:** "초보자를 위한 MCP: 현재 강의에서 프로덕션 수준으로 나아가기 위해 부족한 점",
안정 버전 기준으로 `063e064` 2026-07-28 개정판을 대상으로 감사했습니다.
**브랜치 기준:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**범위:** 모듈 00–12의 영어 원본, 루트 문서 및 CI. 다음 경로 아래의 파일은
`translations/` 또는 `translated_images/` 수정하지 않았습니다.

> [!NOTE]
> 이 보고서는 다음에 기재된 미해결 격차 설명을 대체합니다.
> [2026-07-28 마이그레이션 인벤토리](mcp-2026-07-28-migration.md) 두 문서가
> 서로 다른 내용을 담고 있는 경우에 한합니다. 해당 인벤토리는 날짜가 명시된 감사 이력으로 변경하지 않고 보존합니다.

## 결과 읽는 법

**누락되었던 클라이언트/서버 게이트가 이제 구현되었습니다.** 계획 조정
12월 5일에 확인한 결과, 원래 게이트는 서버만 테스트했습니다. 후속 작업에서는
필수 업스트림 클라이언트 시나리오 32개와 부정 클라이언트를 추가했으며,
증거도 보존했습니다. 36개 매트릭스 행은 아래의 강의용/픽스처
기준에서 OK이며, 프로덕션 준비 인증을 의미하지 않습니다. 표준
서버 실패 5건은 수정했고, **29건은 명시적으로 강의 범위에서
구현되지 않은 항목으로 기준선에 남겨 두었습니다**.

- <strong>테스트됨</strong> 은 체크인된 테스트가 해당 동작을 검증했고 아래
  환경에서 통과했다는 뜻입니다.
- <strong>교육됨</strong> 은 강의에서 규칙을 설명하지만, 강의 샘플에 이를 실행할
  수 있는 표면이 없다는 뜻입니다. 사유도 명시했습니다.
- **검증되지 않음** 은 실행하지 않은 검사와 그 사유를 뜻합니다.
- 격차 매트릭스의 OK 상태는 브리프에서 권장한 조치를
  수행했고 픽스처 또는 테스트가 통과했다는 뜻입니다. 강의의 모든
  구현을 인증하는 것은 아닙니다.

## 환경

| 도구 | 사용 버전 | 저장소 대상 버전 |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (빌드 머신에서 사용할 수 없음. 정확한 패치 기준으로 검증되지 않음) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| 업스트림 적합성 | `@modelcontextprotocol/conformance@0.2.0-alpha.12` 기준 `c37eec8` | 참조 [적합성 고정 버전](#open-decisions-and-defaults) |

모든 로컬 실행은 Windows 11에서 수행했습니다. 패키지 복원은 내부 미러를 사용했으므로
공개 npm 또는 PyPI 복원은 검증되지 않았습니다.

위 로컬 환경은 다음과 별개입니다:
[확인된 GitHub Actions 실행](#observed-github-actions).
[날짜가 기록된 원격 관측](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
에서는 자격 증명이나 도구 호출 없이 동일한 Python 클라이언트를 사용했습니다.

## 섹션 10 재현

| 명령 | 결과 |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 테스트 5개 OK. localhost/127.0.0.1 Origin 허용 및 외부 Origin 거부 포함 |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 테스트 5개 OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8개 통과 |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18개 통과 |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6개 통과 |

원격 관측 변경 후 12월 5일에 명령 5개를 모두 다시 실행했습니다.
루프백 Origin 변경 후 3.17 프로토콜 테스트와 두 업스트림
서버 실행을 다시 수행했습니다. 강의 서버에는 알려진 기준선 검사 29건, 예기치 않은 검사 0건, 오래된 검사 0건이 있으며,
참조 픽스처는 기준선 없이 필수 시나리오 37개를 모두 통과합니다. 확장 마이그레이션 제품군도 별도로
통과했습니다: **테스트 25개,
하위 테스트 21개**; 관측 테스트 5개는 루프백 또는 고정 프레임만 사용합니다.

3.18 HTTP 준비 상태 프로브는 이제 최초 실행 시 콜드 스타트로 시간 초과되지 않습니다. 수정 사항은
다음에 있습니다: [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
어설션을 약화하지 않았습니다.

### 샘플 CI 및 언어별 테스트 제품군

샘플 실행기는 [`samples_ci.py`](../../../.github/scripts/samples_ci.py)이며,
이 [`samples.json`](../../../.github/samples.json)구동합니다. 자체 단위 테스트는 통과했습니다: (55개 OK,
원격 캡처가 변경되면 오프라인 마이그레이션 제품군을 선택하는 동작 포함).
이는 각 테스트 제품군의 결과이지, 강의 전체 통과율이 아닙니다.

| 생태계 | 결과 | 실행하지 않음 및 사유 |
| --- | --- | --- |
| npm (TypeScript) | 통과 | 없음 |
| pip (Python) | 통과 | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` 검증되지 않음 (AI Toolkit 호스트가 필요함). 모듈 05의 테스트 제품군 명령은 통과하지만 (33개 통과)미러의 동기화가 늦어 CI 설치는 검증되지 않았습니다. `openai==3.61.0`, 업스트림 Dependabot 고정 버전 |
| NuGet (.NET) | 통과 | 없음 |
| Maven (Java) | 통과 | 없음 |
| Cargo (Rust) | 통과 | `03-llm-client` 그리고 `06-http-streaming` HTTP 서버는 다음을 위해 C 컴파일러가 필요합니다: `ring`/`aws-lc-sys`이 머신에서는 검증되지 않음 |
| 업스트림 적합성 | 후속 로컬 실행: 필수 클라이언트 시나리오 32개 통과 (검사 402개)필수 픽스처 서버 시나리오 37개 통과. 부정 제어 두 건은 예상대로 정확히 실패. 표준 서버는 알려진 항목 29건, 예기치 않은 항목 0건, 오래된 실패 0건 | 이전 GitHub Actions 실행(기준) `def2bac38` 은 서버만 다뤘고 표준 실패 34건을 기록했습니다. 후속 작업을 증명하지는 않습니다 |

기본 `pytest` 을 `05-AdvancedTopics` 사용해 실습 폴더를 수집하면
재귀적으로 처리되어 `client.py` 및 `server.py` 이름이 충돌합니다.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) 이제 수집 범위를 제한합니다
모듈 테스트 제품군으로 한정하여 CI 명령과 일치시켰습니다. 실습 폴더는 자체
`unittest` 명령을 유지합니다.

### 확인된 GitHub Actions

적합성 실행 [은](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
성공적으로 완료되었습니다: **2026-12-05 01:58:02 UTC** 대상
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. 로그에는 다음이 표시됩니다:

- 표준 서버: 기준선상 알려진 실패 34건, 예기치 않은 실패 0건, 오래된 실패 0건.
- 픽스처 서버: 필수 검사 실패 없음.
- 부정 픽스처: 예상된 버전 검사 정확히 3건에서 종료 코드 1.

동일한 개정의 [샘플 CI 실행](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
은 **2026-12-05 02:08:12 UTC**:
에서 성공적으로 완료되었으며 **작업 58개가** 모두 성공했습니다 (선택 실행 1개와 샘플 작업 57개). 여기에는
TypeScript 인증 테스트, 와이어 드라이버, Python/.NET 계약 테스트 및 Java/Rust 테스트 제품군이 포함됩니다.
워크플로는 `ubuntu-24.04`에서 실행되었으며, 새로운 오프라인 원격 관측 테스트를 포함한 강의 3.20의 언어 작업 5개가
통과했습니다. 이는 워크플로 작업의
결과이지, 강의 전체 테스트 케이스 통과율이 아닙니다.

이 실행 결과는 `da9ffd081`에 있는 이전 증거를 대체하며, 보고서의
기존 Linux 검증 대기 주의 사항도 포함합니다. 이 결과는 명시된 개정 버전만 증명합니다.
대기 중인 작업이나 이전 개정 버전의 통과 결과가 최신 커밋을 인증하지는 않습니다.

### 적합성 후속 작업, 12월 5일

새로운 [클라이언트 게이트](../.github/conformance/README.md#sdk-client-and-negative-client)
에는 실패 기준선이 없습니다. 필수 시나리오 32개가 모두 통과했으며,
발급자 부정 사례, 범위 단계 상향, 메타데이터, 헤더 미러링 및 MRTR이 포함됩니다.
추가 정보용 시나리오 7개는 이 드라이버에서 명시적으로 지원하지 않으며, 해당 업스트림 실패는 별도로 보존했습니다.
누락된 메타데이터 클라이언트는 오직

에서만 실패합니다. 실행기 테스트 7개는
`request-metadata:sep-2575-client-populates-meta`누락 결과, 예기치 않은 통과 및 잘못된 실패를 검증합니다. 실제 게이트웨이 테스트 2개는
수정된 구독 스트림과 ID 메타데이터를 검증합니다. §10 명령 5개는 모두
변경 후에도 기록된 통과 건수를 유지합니다.
변경 후에도 기록된 통과 건수를 유지합니다.

표준 기준선은 버퍼링된 수신 응답 수정, 복제본 버전 메타데이터 추가,
그리고 3.17 HTTP 언어 포트에서 루프백 전용 Origin 허용을 통해 실패 34건에서 29건으로 줄었습니다.
3.17 HTTP 언어 포트에서 루프백 전용 Origin 허용을 통해 실패 34건에서 29건으로 줄었습니다.
남은 각 항목에는 `not implemented in lesson scope`이라고 표시되어 있습니다. 해당 업스트림 픽스처 기능은
두 도구 바구니 샘플에서 제공되지 않습니다.
별도로, 전체 참조 픽스처는 기준선 없이 필수 서버 시나리오 37개를 모두 통과합니다.
픽스처 결과가 강의 샘플을 인증하는 것은 아닙니다.

고정된 `json-schema-ref-no-deref` 클라이언트 모의 객체는 명시적으로
선택된 이전 수명 주기를 요구합니다. 통과 결과는 안전한 `$ref` 처리를 증명할 뿐, 7월 와이어 프로토콜
지원을 증명하지는 않습니다. 드라이버는 이 예외를 다른 와이어 증거와 함께 기록합니다.

## 업데이트된 격차 매트릭스

각 행은 해당 영역에 대한 브리프의 문구를 유지합니다. 브리프의 줄 번호는
감사 대상 커밋을 기준으로 합니다.

| 사양 영역 | 이전 | 현재 | 증거 | 잔여 항목 또는 차단 요인 |
| --- | --- | --- | --- | --- |
| 최신 요청 봉투 및 버전 오류 | OK | OK | 다음의 주석이 포함된 봉투: [첫 번째 서버](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) 검사 `-32022` 에 `supported`/`requested` | 없음 |
| 클라이언트가 먼저 검색해야 하는가? | 잘못됨 | OK | [인스펙터](../03-GettingStarted/13-mcp-inspector/README.md) 는 이제 "이 클라이언트가 먼저 검색합니다"라고 표시하고, 올바른 첫 요청 두 가지를 보여 줍니다. [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) 을 `tools/list` 5개 언어에서 첫 최신 요청으로 전송합니다 | 없음 |
| 인증과 ID 필드 | 일치하지 않음 | OK | [보안](../02-Security/README.md) 및 [핵심 개념](../01-CoreConcepts/README.md) 은 일치합니다. ID는 SHOULD이며 샘플의 관례입니다. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | 없음 |
| Stdio 호환성 및 대체 동작 | 피상적 | OK | 다음의 고정된 피어: [강의 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (원격 관측 안전장치를 포함한 테스트 25개) 및 TypeScript, C#, Rust와 Java 포트. 권한 오류는 대체 동작과 별도로 유지됩니다 | 원격 관측은 호스팅된 7월 지원을 인증하지 않습니다 |
| 세션 없음, 서버 발급 핸들 | OK | OK | 다음의 "클레임 티켓" 문구: [3.17](../03-GettingStarted/17-stateless-core/README.md); 호출자 A의 핸들은 호출자 B에게 거부됩니다: [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | 없음 |
| 필수 HTTP 헤더 및 구식 GET | OK | OK | 다음에서 재사용된 부정 헤더 사례: [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), 다음을 포함 `test_tools_list_without_mcp_name_passes` | 없음 |
| 사용자 지정 매개변수 미러링 및 게이트웨이 정책 | 피상적 | OK | [게이트웨이 실습](../05-AdvancedTopics/mcp-gateway-policy/README.md): 비밀이 아닌 주석 `region`, 유효/잘못된 주석, 본문 불일치. Python (테스트 44개) 및 [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | 선택적 APIM 정책은 실제 게이트웨이에 적용되지 않았습니다 (검증되지 않음. 유료 리소스 없음) |
| SSE 응답 손실, 재시도 | 피상적 | OK | 게이트웨이 응답 손실 테스트 (새 요청 ID를 사용해도 쓰기를 반복하지 않음); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [실시간 추적](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | 실시간 추적은 메모리 내 전송을 사용합니다 |
| 구독과 요청 알림 | 피상적 | OK | [강의 3.19](../03-GettingStarted/19-subscriptions/README.md): 확인 응답, 필터, 구독 ID, 연결 종료 후 다시 수신 대기, `test_graceful_close_then_relisten_and_refetch`; [와이어 기록기](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Python만 |
| 캐시 필드 및 안정적인 도구 순서 | OK | OK | 3.17 검사; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | 없음 |
| 비공개 캐시, 페이지네이션, 프롬프트 캐시 비용 분석 | 피상적 | OK | [캐싱 실습](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: 콜드/웜/만료 횟수, 서로 다른 커서, 호출자 전환, 한 번의 `listChanged` 무효화. MRTR은 캐시하지 않으며, 프롬프트 접두부 안정성은 별도로 측정); [TypeScript 포트](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | 프롬프트 접두부 안정성은 공급자의 캐시 적중률이 아니라 바이트 단위로 측정합니다. |
| 리소스 및 예약 오류 | 정상 | 정상 | 오류 빠른 참조는 [2026-07-28 가이드](../01-CoreConcepts/mcp-2026-07-28.md) 에서 `-32021`, 이전 서버 `-32002` 및 예약 범위를 다룹니다 | 없음 |
| 제거된 메서드 및 사용 중단된 Logging | 정상 | 정상 | 참조 카드의 로그 수준 참고 사항; `ping` 및 `logging/setLevel` 반환 `404` 다음과 함께 `-32601` 안에 [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | 없음 |
| MCP 홉의 트레이스 전파 | 피상적 | 정상 | W3C `traceparent`/`tracestate`/`baggage` 게이트웨이 테스트의 어설션; 두 프로세스 간 상관관계가 있는 트레이스 [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | 내보내기 백엔드는 실행하지 않음 |
| MRTR 및 `resultType` | 정상 | 정상 | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) 알 수 없는 값을 거부하고 "없음은 완전함을 의미"하는 범위를 이전 피어로 한정합니다 | 없음 |
| URL 모드 유도 | 피상적 | 정상 | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): 정확한 대상, 동의, 미리 가져오지 않음, 프레임에 비밀 정보 없음, 결과에 대한 재시도, `elicitation/complete`없음; Java 동등성 [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | 브라우저는 실행하지 않습니다. 대상은 루프백 픽스처입니다 |
| Roots/Sampling은 호환성 개념으로 취급 | 정상 | 정상 | [3.14](../03-GettingStarted/14-sampling/README.md) URL 및 리디렉션을 유지합니다; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) 명시적 인수를 우선합니다; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) 은 "모델을 직접 호출"입니다 | 없음 |
| 일반 확장 협상 | 피상적 | 정상 | 확장 기능이 있을 때와 없을 때의 동일한 요청을 [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) 에서 확인 [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); EMA 미지원 대체 동작 | 없음 |
| 확장 기능 릴리스 정책 | 오래됨 | 정상 | Experimental, Beta 및 Stable, 그리고 패키지/와이어/호스트 지원은 [2026-07-28 가이드](../01-CoreConcepts/mcp-2026-07-28.md) | 없음 |
| 비동기 작업 | 피상적 | 정상 | [Tasks 실습](../05-AdvancedTopics/mcp-tasks/README.md): 선택 동의, 즉시 실행과 작업 실행, 재시작, 지터를 적용한 폴링, `tasks/update`, 종료 결과, 취소 의도, 잘못된 호출자; Python (21개 테스트) 및 C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | 에 고정된 Tasks 사양 `ext-tasks@cc9aaac`; TypeScript 또는 Rust Tasks 실습 없음 |
| MCP Apps | 정상 | 정상 | UI 없는 호스트와의 비교는 [3.15](../03-GettingStarted/15-mcp-apps/README.md) | 에서 확인 |
| 엔터프라이즈 관리형 인증 및 M2M 확장 | 누락 | 정상 | [엔터프라이즈 선택 항목](../05-AdvancedTopics/mcp-enterprise-auth/README.md): HTTP 트랜스크립트 7개, Python (33개 테스트) 및 TypeScript (13); 서로 다른 대상 그룹 3개, 잘못된 대상 그룹 거부 및 미지원 대체 동작 | 로컬 발급자만 사용: 실제 Entra 및 Okta, SAML 어설션과 픽스처의 `server/discover` 은 검증되지 않음 |
| Skills, Server Cards, Events | 누락 | 정상 | [비교 페이지](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) 의 단계 및 날짜; 다음의 범위가 제한된 선택 항목 하나 [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17개 테스트); Skills의 카드 및 스킬 검사는 [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills는 호스트 측에서만 테스트됩니다 |
| OAuth, 리소스 메타데이터, CIMD/DCR | 정상 | 정상 | 등록 순서는 [보안](../02-Security/README.md)에 명시되어 있습니다; DCR 대체 동작 테스트는 유지됩니다 | 없음 |
| RFC 9207 혼선 검사 | 정상 | 정상 | 강의에서는 `flow.test.ts` 사례를 연결하고 세 발급자를 명시합니다 | 없음 |
| 범위 및 단계적 인증 | 피상적 | 정상 | 범위의 합집합, 제한된 재시도, 기존 액세스를 유지하는 거부: 게이트웨이 단계적 인증 테스트 | PKCE 브라우저 흐름 없음 (검증되지 않음) |
| 리프레시 토큰 및 경로 기반 발급자 검색 | 피상적 | 정상 | 엔터프라이즈 테스트의 경로 기반 발급자 검색 순서 및 거부된 리프레시 토큰; 어느 쪽도 액세스 범위를 넓히지 않음 | 없음 |
| 토큰 전달, 대리자, SSRF, 핸들 탈취 | 정상 | 정상 | 현대 엔드포인트의 "상태 핸들 탈취"는 [보안](../02-Security/README.md) | 에 나옵니다 |
| 도구 포이즈닝, 주입된 도구 출력, 공급망 | 피상적 | 정상 | 오프라인 게이트는 [탐색과 신뢰 구분](../06-CommunityContributions/discover-vs-trust/README.md)에서 확인: 설명이 변경되면 새 승인이 필요하고, 출력은 데이터로 유지됩니다; 도구 설계 검사 | 없음 |
| 레지스트리/검색/게시 | 피상적 | 정상 | 로컬 `server.json` 고정된 스키마에 대해 검증됨; 패키지 ID와 네임스페이스를 대조함; 공개 제출 없음 | 없음 |
| Inspector, 계약 및 회귀 | 피상적 | 정상 | [`conformance.yml`](../../../.github/workflows/conformance.yml) 이제 필수 SDK 클라이언트 시나리오 32개와 필수 픽스처 서버 시나리오 37개, 보존된 와이어 기록, 두 역할 모두에 대한 정확한 실패 네거티브 컨트롤을 포함합니다; [후속 결과](#conformance-follow-up-december-5) | 표준 서버에는 29개 검사가 계속 표시되며 `not implemented in lesson scope`; 픽스처에서 정상 결과가 나와도 서버가 인증되는 것은 아닙니다. 업스트림 클라이언트 모의 하나는 명시적으로 레거시이며, 정보 제공용 시나리오 7개는 이 드라이버에서 지원되지 않습니다. Inspector 2.17.0은 여전히 검증되지 않음 |
| 확장 배포, 서버리스 및 비용/지연 시간 | 피상적 | 정상 | [복제본 2개 실습](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): 별도 프로세스, 공유 저장소, 재활용된 복제본, 지연 시간 및 상관관계가 있는 트레이스 (테스트 7개) | ACA 배포는 선택 항목이며 실행하지 않음 (검증되지 않음; 유료) |
| 도구 설계 및 구조화된 결과 | 피상적 | 정상 | [도구 설계](../08-BestPractices/tool-design/README.md) (테스트 37개): 배열 및 스칼라 출력, 스키마 실패, 제한된 조합, 로컬 전용 `$ref` | 모델의 도구 선택에는 실제 모델이 아니라 결정론적 스텁을 사용합니다 |
| 빈 페이지 매김 커서 | 정상 | 정상 | 빈 커서와 생략된 커서를 [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | 에서 별도로 테스트합니다 |
| 언어 간 마이그레이션 | 불일치 | 정상 | 하나의 [공유 와이어 트랜스크립트](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [카드](../../../03-GettingStarted/20-migrate-legacy-peer/cards) 언어별; [기능 매트릭스](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) 및 [날짜가 표시된 Learn 캡처](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) 와 지원되지 않을 것으로 예상되는 최신 프로브 | Go 및 Ruby는 참고 자료에만 있습니다. Foundry 호스팅 리비전은 여전히 검증되지 않음 |
| 기여자 지침 및 증거 최신성 | 오래됨 | 정상 | [AGENTS.md](../AGENTS.md) 는 00–12와 C의# 2.4.1 행, 명시적 대체 규칙을 사용합니다 | 없음 |

## 규범 체크리스트의 적용 범위

| 체크리스트 항목 | 강의 | 테스트 | 결과 |
| --- | --- | --- | --- |
| M1 세션 없음; 핸들은 권한 부여 수단이 아님 | [3.17](../03-GettingStarted/17-stateless-core/README.md), [보안](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (호출자 B는 호출자 A의 핸들이 거부됨); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | 테스트 완료 |
| M2 초기화 없음; 요청별 `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [첫 서버](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | 테스트 완료 |
| M3 `server/discover`; stdio 프로브 규칙 | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) 및 포트 | 테스트 완료 |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | 테스트 완료 (Python) |
| M5 없음 `ping`/`logging/setLevel`; 요청별 `logLevel` | [2026-07-28 가이드](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | 테스트 완료 |
| M6 Tasks 선택 동의; 가져오기/업데이트/취소 | [Tasks 실습](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | 테스트 완료 |
| M7 MRTR `input_required`, 새 ID, 불투명하고 제한된 상태 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | 테스트 완료 |
| M8 `resultType`; 알 수 없는 값은 거부됨; 없음은 이전 피어에만 허용 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | 테스트 완료 |
| M9 SSE 재개 없음; 새 ID; 앱 수준 재생 안전성 | [게이트웨이 실습](../05-AdvancedTopics/mcp-gateway-policy/README.md), [사이드카](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | 테스트 완료 |
| m1 확장 협상 | [Tasks 실습](../05-AdvancedTopics/mcp-tasks/README.md), [Beta 선택 항목](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | 테스트 완료 |
| m2의 W3C 트레이스 키는 `_meta` | [게이트웨이 실습](../05-AdvancedTopics/mcp-gateway-policy/README.md), [복제본 두 개](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | 테스트 완료 |
| m3 결정론적 `tools/list` 순서 | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | 테스트 완료 |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; 자격 증명 아님 | [게이트웨이 실습](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | 테스트 완료 |
| m5 `ttlMs`/`cacheScope`; 비공개 캐시; TTL은 폴링이 아님 | [캐싱 실습](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | 테스트 완료 |
| m6 누락된 리소스 `-32602`; 이전 버전 허용 `-32002` | [2026-07-28 가이드](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` 테스트됨; 허용 `-32002` 을 가르칩니다 (이전 리소스 서버 픽스처 없음) |
| m7 RFC 9207 `iss` | [보안](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; 엔터프라이즈 테스트 | 테스트 완료 |
| m8 DCR `application_type` | [보안](../02-Security/README.md), [엔터프라이즈 트랜스크립트 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR 테스트; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | 테스트 완료 |
| m9 발급자별로 키가 지정된 자격 증명 | [보안](../02-Security/README.md) | `flow.test.ts`; 엔터프라이즈 Python 및 TypeScript 테스트 | 테스트 완료 |
| m10 JSON Schema 2020-12; 모든 JSON 값; 네트워크 없음 `$ref`; 제한된 합성 | [도구 설계](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); 3.20 출력 스키마 테스트 | 테스트됨 |
| m11 없음 `elicitation/complete`; 민감한 입력에 URL 모드 사용 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | 테스트됨 |
| m12 오류 할당 | [2026-07-28 가이드](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` 게이트웨이, `-32021` 작업, `-32022` 3.17 | 테스트됨; "절대 출력하지 않음 `-32002` 또는 `-32042`"을 학습함 |
| D1 루트, 샘플링, 프로토콜 로깅 | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | 대체 항목 테스트됨: 다음에서 명시적으로 핸들 거부 `test_advanced.py`; 요청별 `logLevel` 에서 [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | 대체 항목 테스트됨; 2027-07-28 자격 날짜를 가르치지만 제거를 약속하지는 않음 |
| D2 기존 HTTP+SSE | [2026-07-28 가이드](../01-CoreConcepts/mcp-2026-07-28.md) | 기존의 일반 `404` 에서 `05-AdvancedTopics/tests/conftest.py` | 테스트됨 |
| D3 샘플링 `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | 없음 | 현재 샘플은 Sampling을 전송하지 않는다고 설명함 |
| D4 DCR 호환성 전용 | [보안](../02-Security/README.md) | DCR 대체 테스트 유지 | 테스트됨 |
| PR 2710 숫자 범위 | [2026-07-28 가이드](../01-CoreConcepts/mcp-2026-07-28.md) | 없음 | 런타임 표면이 없는 스키마 생성기 수정으로 설명함 |
| SEP-2596 수명 주기, SEP-1850 프로세스 | [2026-07-28 가이드](../01-CoreConcepts/mcp-2026-07-28.md) | 없음 | RPC가 아닌 프로세스로 설명함 |
| SEP-2207 새로 고침 토큰 | [엔터프라이즈 선택 과목](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | 새로 고침 토큰 테스트 거부 | 테스트됨 |
| SEP-2350 범위 누적 | [게이트웨이 실습](../05-AdvancedTopics/mcp-gateway-policy/README.md) | 승격 테스트 | 테스트됨 |
| SEP-2351 AS 메타데이터 순서 | [엔터프라이즈 선택 과목](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | 경로가 있는 발급자 테스트 | 테스트됨 |
| PR 2463 목록 = 승인된 집합이며 비어 있을 수도 있음 | [2026-07-28 가이드](../01-CoreConcepts/mcp-2026-07-28.md), [캐싱 실습](../04-PracticalImplementation/caching/README.md) | 호출자 전환 `test_caching.py` | 학습함; 호출자별 목록을 실습하지만, 비어 있는 승인 목록은 실습하지 않음 |
| 페이지 매김: 빈 커서, 단일 범위, 지터/백오프 | [페이지 매김](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | 테스트됨 |
| 취소 및 HTTP 프레이밍 | [프로토콜 기능](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` 비어 있음) | 테스트됨 |
| SSE 연결 유지 메시지, `X-Accel-Buffering: no` | [프로토콜 기능](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | 테스트됨 |
| stdio 수명 주기, 종료, 요청 ID 고유성 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [실시간](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin 종료 테스트; 요청 ID 테스트는 다음에 있음 [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | 테스트됨 |
| 폼에 비밀 정보 없음; Roots는 적용을 강제하지 않음; 완성 결과는 100개로 제한 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | 프레임 내 비밀 정보 테스트는 다음에 있음 `test_url_mode.py` | 폼 테스트됨; 100개 제한을 학습함 (과정 샘플에서 완성 기능을 구현하지 않음) |
| SEP-2484는 SEP 게이트임 | [적합성 README](../.github/conformance/README.md) | 없음 | 학습함 |
| 확장: Apps (안정) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | 기존 Apps 호스트 프로젝트 | UI가 없는 호스트와 비교하여 학습함 |
| 확장: EMA, 클라이언트 자격 증명 (안정) | [엔터프라이즈 선택 과목](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | 테스트됨 (로컬 발급자) |
| 확장: Tasks (베타) | [Tasks 실습](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` 은 작업 ID임; 취소는 완료를 의미하지 않음 | 테스트됨 |
| 확장: Skills, Server Cards, Events (베타) | [비교 페이지](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | 테스트됨 (선택 과목) |
| 확장: 실험적 기능 | [비교 페이지](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | 없음 | 리비전 고정 및 선택 과목만 다룬다고 설명함 |

## 변경 사항 요약

| 간략한 섹션 | 항목 | 변경 내용 | 파일 | 테스트 | 결과 |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | 공백 1: 비공개 캐싱 | 두 주체 캐시 클라이언트; 한 번의 `listChanged` 무효화; MRTR은 절대 캐시되지 않음 | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | 통과 |
| §1, §6.2 | 공백 2: 수신 대기 및 복구 | 캡처된 스트림 2개, 다시 수신 대기, 작업 키를 다루는 3.19 강의 | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | 통과 |
| §1, §6.3 | 공백 3: 영속 Tasks | Python 및 C Tasks 실습# (2.4.1 Tasks 패키지) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | 통과 |
| §1, §6.5 | 공백 4: 게이트웨이 | `x-mcp-header` 미러링, 인증된 정책, 단계별 승격 및 W3C 추적 | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | 통과 |
| §1, §6.7 | 공백 5: 마이그레이션 게이트 | 다섯 언어의 고정 피어를 다루는 3.20 강의 | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | 통과 |
| §2 | SDK 마이그레이션 카드 | TypeScript, Python, C#, Rust 및 Java 카드; Go/Ruby 참조 참고 사항; 계층 및 도구 참고 사항 | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | 3.20 강의 테스트 스위트 | 통과 |
| §2, §4 | C# 2.4.1 | 회귀 테스트 후 고정 버전을 2.4.0에서 이동; Tasks 패키지 추가 | `.csproj` 모듈 03–05 아래의 파일 | NuGet 테스트 스위트 | 통과 |
| §3 | 공백 매트릭스 행 | 잔여 참고 사항을 포함해 이제 36개 행 모두 OK | 참조 [공백 매트릭스](#updated-gap-matrix) | 기재된 대로 | 통과 |
| §4 | 3.18 준비 상태 프로브 | 프로브는 실제 응답을 기다림; 어설션을 완화하지 않음 | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 실행 | 통과 |
| §4 | Java 및 Rust 동등성 | 코어 전용 Java 3.17/3.18 픽스처 및 Java 3.20 기존 피어 포트; Discover 선택 항목이 포함된 Rust 3.17 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven 및 Cargo 테스트 스위트 | 통과 |
| §4 | 호스팅 관련 주의 사항 | Foundry 페이지에는 호스팅 엔드포인트의 리비전이 증명되지 않았다고 명시됨 | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | 없음 (문장) | 완료 |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | 이전 탐색 레이블은 폐기하고 URL은 유지; 수명 주기 문장 다시 작성 | 강의 README | 없음 (문장) | 완료 |
| §5 | 실시간 및 사이드카 | "나중에 다시 묻기", "변경되면 알려주기", "진행 상황을 알려주기"를 나란히 다루고 각각 실패 추적 하나씩 포함 | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | 통과 |
| §6.4 | URL 모드 동의 | 폼 모드와 URL 모드, 정확한 대상, 동의, 사전 가져오기 없음, 결과 확인을 위한 재시도 | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | 통과 |
| §6.6 | Discover는 신뢰가 아님 | 레지스트리, Server Cards, `server/discover` 및 `tools/list` 을 비교; 로컬 `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | 통과 |
| §6.8 | 엔터프라이즈 선택 과목 | 사용자 위임, M2M, EMA ID-JAG, 대상 3개, 대체 방식 | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | 통과 |
| §6.9 | 복제본 2개 | 별도 프로세스, 공유 저장소, 재활용된 복제본, 지연 시간 및 추적 | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | 통과; ACA UNVERIFIED |
| §3 | 도구 설계 | 구조화된 결과 및 스키마 안전성 | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | 통과 |
| §3 | 베타 확장 | 단계 레이블이 있는 비교 및 Events 선택 과목 하나 | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | 통과 |
| §3, §7 | 적합성 게이트 | 고정된 클라이언트 및 서버 테스트 스위트; 부정 제어; 스트리밍/ID/정식 서버에서 원본 복구 | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [게이트웨이](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 클라이언트 시나리오 32개, 픽스처 서버 시나리오 37개, 부정 제어 2개 및 게이트웨이 회귀 테스트 | 픽스처는 문제없이 통과; 강의 샘플은 범위를 명시한 기준 검사 29개를 유지 |
| §7 이후 | 날짜가 명시된 원격 관찰 | 거부된 7월 Discover 프로브와 독립적으로 선택한 기존 연결이 2025-06-18을 협상한 내용을 캡처함; 자격 증명이나 도구 호출 없음 | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | 다섯 개 `RemoteObservationTests` 25개 마이그레이션 테스트 중; 로컬 피어 및 보존된 프레임만 사용 | 통과; 원격의 7월 지원을 주장하지 않음 |
| §8 | 범위 | 모든 체크리스트 항목이 매핑됨 | 참조 [범위](#coverage-of-the-normative-checklist) | 기재된 대로 | 완료 |
| §0.7 | 기여자 안내 | 00–12 범위, 날짜가 명시된 SDK 표, 대체 규칙 | [AGENTS.md](../AGENTS.md), [변경 기록](../changelog.md) | 없음 (문장) | 완료 |
| §10 | 컬렉션 수정 | 일반 `pytest` 모듈 05에서 모듈 테스트 스위트만 실행 | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33개 통과 | 통과 |

## 로드맵 완료 정의

| 단계 | 완료 정의 | 상태 |
| --- | --- | --- |
| 현재 | 학습자 경로에서 보편적 핸드셰이크나 첫 호출을 주장하지 않음 | 충족: Inspector 및 클라이언트 강의를 다시 작성; 공유 트랜스크립트는 `tools/list` 첫 번째 항목을 전송 |
| 현재 | 키가 주체 간에 공유되면 캐시 테스트가 실패함 | 충족: `test_caching.py` 분할 및 호출자 전환 테스트 |
| 현재 | CI가 정확한 업스트림 버전, 리비전 및 시나리오를 명시; 부정 픽스처로 작업 실패 확인 | 충족: `conformance.yml` 버전, 리비전 및 요구 사항 집합을 고정; `broken_server.py` 실패함 `sep-2575`. [GitHub Actions 증거](#observed-github-actions) 명시된 리비전에서 |
| 현재 | .NET 패치 평가 완료 | 충족: 2.4.1 검토 및 고정 버전 업데이트 완료 |
| 다음 | 별도의 두 스트림 캡처 완료 | 충족: 3.19 와이어 레코더 |
| 다음 | 클라이언트 재시작 후에도 작업이 유지됨. 명시적으로 활성화하지 않으면 Tasks를 사용하지 않음 | 충족: `test_tasks.py` |
| 다음 | 헤더/본문 일관성 및 ID 확인 완료 | 충족: 게이트웨이 테스트 |
| 다음 | 테스트에 프로덕션 자격 증명이 필요하지 않음 | 충족: 로컬 발급자, 루프백 피어 및 동결된 데이터만 사용 |
| 나중에 | 모든 셀에 근거 또는 UNVERIFIED 사유를 포함한 기능 매트릭스 | 충족: [기능 매트릭스](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| 나중에 | 날짜가 포함된 원격 관찰 결과 | 공개 Learn 엔드포인트에 대해 충족: [UTC 날짜가 포함된 프레임 및 재현 절차](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) 예상된 미지원 7월 프로브와 2025-06-18 카탈로그를 구분합니다. Foundry 및 대화형 호스트는 여전히 UNVERIFIED입니다 |
| 나중에 | 게시 후 Beta 확장 기능과 2027년 3월 목표를 다시 확인 | 요구 사항에 따라 태그가 지정된 안정 버전이 나올 때까지 연기 |

### 조정된 구현 승인

현재 단계의 서버 스모크 게이트는 §3 권고 사항의 전부가 아니었습니다. 후속 작업에서
시나리오를 고려한 SDK 클라이언트, 필수 클라이언트 시나리오 32개, 별도의 클라이언트 CI 작업 및 보존된 결과를 제공합니다. 적합성 관련
시나리오, 별도의 클라이언트 CI 작업 및 보존된 결과를 제공합니다. 적합성 관련
[제한 사항](../.github/conformance/README.md#read-the-results-with-care)
은 여전히 전체 픽스처 적용 범위와 정식 바스켓 서버를 구분하고,
미지원 정보 제공 시나리오와 필수 실패 시나리오도 구분합니다.

이전에 미결 상태였던 구현 항목을 커밋 및 실행 증거와 대조해 조정했습니다.
사용자 요청에 따라 번역 추적은 제외했습니다.
번역은 자동으로 생성되기 때문입니다.

## 미결정 사항 및 기본값

유지 관리자는 이 기본값을 확인해야 합니다.

1. **필수 상호 운용성 게이트:** Python 및 TypeScript. 정식
   적합성 기준은 lesson 3.17 Python 서버입니다.
2. **보장되는 확장 기능:** Apps (안정) 및 Tasks (Beta)입니다. 그 외 항목은 모두
   선택 사항입니다.
3. **유료 클라우드 배포:** 평가 결과가 아닌 선택 과제입니다.
4. **모든 셀에 대한 보장 없음:** Java의 확장 기능 제한, 호스팅 관련 두 가지
   주의 사항 및 누락된 Go 모듈은 기능 매트릭스에 명시되어 있습니다.
5. **적합성 버전 고정:** 요구 사항에는 7월
   요구 사항 세트보다 앞선 v0.1.16이 명시되어 있었습니다. 게이트는 `0.2.0-alpha.12` 버전에 `c37eec8` 고정하며
   `--requirements 2026-07-28`7월 요구 사항 세트를 포함하는 첫 번째 안정 버전으로 교체합니다.
   하십시오.

### 유지 관리자 참고 사항

- TypeScript, C# 및 Rust `Auto` 는 다음으로 대체됩니다. `initialize` stdio
  `-32010`이후. 랩은 이러한 하향 전환을 방지하지만, 이 검사는 실습용이지
  명세 규칙은 아닙니다. 아직 업스트림 이슈는 제출하지 않았습니다.
- 일부 잠금 파일의 URL에는 내부 npm 프록시가 `resolved` 표시됩니다.
- Aspire 및 Foundry 샘플은 여전히 오래된 MCP 패키지를 전이적으로 가져옵니다.
- `openai==3.61.0` (업스트림 Dependabot 버전 고정은) 빌드 머신의
  미러에 없었습니다. 모듈 05의 CI 설치를 로컬에서 재현할 수 없었습니다.
- markdownlint (기본 규칙에서는 기준) 커밋과 비교해 새 규칙 위반이 나타나지 않습니다.
  단, 줄 길이 (MD013은 기존 기준이며) MD034 위반 하나는
  `08-BestPractices/tool-design/README.md`에 있습니다. 이 이메일 주소는 의도적으로 그대로 두었습니다.
  `test_lesson_readme_lists_every_fixture_request` README에 각 픽스처 요청이
  원문 그대로 포함되어 있는지 확인합니다.

## 확인되지 않은 항목

| 항목 | 사유 |
| --- | --- |
| Python 3.13.17을 사용한 로컬 Windows 실행 | 로컬에서 사용할 수 있는 버전은 3.13.14뿐이었습니다. 관찰된 Linux 워크플로는 3.13.17로 구성되어 있습니다 |
| 공개 npm 및 PyPI 복원 | 복원 작업에는 내부 미러를 사용했습니다 |
| 클라이언트 게이트의 정보 제공 시나리오 | 구현되지 않은 확장 기능 관련 사례 7개는/출시 후 사례로 보존하고 7월 평가에서는 점수를 매기지 않습니다. 필수 시나리오는 테스트합니다 |
| Inspector 2.17.0 | 대화형 브라우저 세션이 필요합니다 |
| APIM 정책 | 적용되지 않음. 유료 게이트웨이가 필요합니다 |
| ACA 2개 복제본 배포 | 선택 가능한 유료 과제 |
| 실제 Entra 또는 Okta, SAML, PKCE 브라우저 흐름 | 설계상 로컬 발급자만 사용 |
| C 컴파일러가 필요한 로컬 Windows Rust 샘플 | 로컬 머신에 컴파일러가 없습니다. 명시된 버전의 Linux에서는 해당 샘플 CI 작업이 통과했습니다 |
| 모듈 10 AI Toolkit 호스트 통합 | 오프라인 샘플 CI 작업은 통과했지만, 실제 AI Toolkit 호스트를 테스트한 것은 아닙니다 |
| Foundry 호스팅 버전 및 대화형 호스트 상호 운용성 | 날짜가 명시된 원격 관찰은 공개 Learn 엔드포인트와 Python SDK 클라이언트만 다룹니다. 테넌트 엔드포인트, 실제 자격 증명, Inspector 또는 VS Code는 사용하지 않았습니다 |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` 실제 피어에서 | 테스트 스위트는 SDK를 직접 사용합니다. 해당 오류를 보내는 동결된 피어가 없으므로 스텁 전송 계층으로 테스트합니다 |
| 다음 범위를 벗어난 Tasks 사양 `ext-tasks@cc9aaac` | Beta 확장은 변경될 수 있음 |
| TypeScript 또는 Rust Tasks, Rust 3.18, 비-Python 구독 | 요구된 언어 범위에 포함되지 않음 |

## 번역 후속 작업

사용자 요청에 따라 제외했습니다. 번역은 자동으로 생성됩니다.
번역된 파일이나 번역 설정은 변경하지 않았습니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->