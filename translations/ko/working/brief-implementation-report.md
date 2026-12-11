# 프로덕션 격차 브리프: 구현 보고서

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**보고서 날짜:** 2026-12-05.
**브리프:** "초보자를 위한 MCP: 현재 강의에서 프로덕션까지 부족한 부분",
감사 기준 `063e064` 안정 버전 2026-07-28을 기준으로.
**브랜치 기준점:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**범위:** 모듈 00–12의 영어 원문, 루트 문서 및 CI. 다음 경로 아래의 파일은 수정하지 않았습니다
`translations/` 또는 `translated_images/` .

> [!NOTE]
> 이 보고서는 다음 문서에 있는 미해결 격차 관련 설명을 대체합니다
> [2026-07-28 마이그레이션 인벤토리](mcp-2026-07-28-migration.md) 두 문서의 내용이
> 서로 다를 경우에 한합니다. 해당 인벤토리는 날짜가 지정된 감사 이력으로 변경 없이 보존됩니다.

## 결과 읽는 방법

**누락된 클라이언트/서버 관문이 이제 구현되었습니다.** 계획 대조
12월 5일에 확인한 결과, 원래 관문은 서버만 테스트했습니다. 후속 작업에서는
필수 업스트림 클라이언트 시나리오 32개와 부정 클라이언트 하나를 추가하고,
증거도 보존했습니다. 매트릭스의 36개 행은 아래 교육용/픽스처
기준에 따라 OK이며, 프로덕션 준비 인증을 의미하지는 않습니다. 표준
서버 실패 5건은 수정했고, **나머지 29건은 명시적으로
강의 범위에서 미구현 상태로 기준화되어 있습니다**.

- <strong>테스트됨</strong> 이란 체크인된 테스트가 아래 환경에서 해당 동작을 실행하고 통과했음을
  의미합니다.
- <strong>교육됨</strong> 이란 강의에서 규칙을 설명하지만, 강의 샘플에는 이를 실행할 수 있는
  수단이 없음을 의미합니다. 이유도 명시되어 있습니다.
- <strong>미검증</strong> 은 실행되지 않은 검사와 그 이유를 뜻합니다.
- 격차 매트릭스의 OK 상태는 브리프에서 권장한 조치를
  이행했고 해당 픽스처 또는 테스트가 통과했음을 의미합니다. 강의의 모든
  구현을 인증하는 것은 아닙니다.

## 환경

| 도구 | 사용 버전 | 저장소 대상 버전 |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (빌드 머신에서 사용할 수 없음. 정확한 패치에서는 미검증) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| 업스트림 적합성 | `@modelcontextprotocol/conformance@0.2.0-alpha.12` 기준 `c37eec8` | 참조 [적합성 고정 버전](#open-decisions-and-defaults) |

모든 로컬 실행은 Windows 11에서 수행했습니다. 패키지는 내부 미러에서 복원했으므로
공용 npm 또는 PyPI 복원은 미검증입니다.

위 로컬 환경은 다음과 구분됩니다
[관찰된 GitHub Actions 실행](#observed-github-actions). 다음
[날짜가 지정된 원격 관찰](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
은 자격 증명이나 도구 호출 없이 동일한 Python 클라이언트를 사용했습니다.

## 섹션 10 재현

| 명령 | 결과 |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 테스트 5개 통과. localhost/127.0.0.1 Origin 허용 및 외부 Origin 거부 포함 |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 테스트 5개 통과 |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8개 통과 |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18개 통과 |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6개 통과 |

원격 관찰 변경 후 12월 5일에 명령 5개를 모두 다시 실행했습니다.
루프백 Origin 변경 후 3.17 프로토콜 테스트와 두 업스트림
서버 실행을 다시 수행했습니다. 강의 서버는 알려진 항목 29개, 예기치 않은 항목 0개, 오래된
기준 항목 0개이며, 참조 픽스처는 기준선 없이 필수 시나리오 37개를 모두 통과합니다.
확장 마이그레이션 제품군도 별도로 통과했습니다 **테스트 25개,
하위 테스트 21개**; 관찰 테스트 5개는 루프백 또는 고정 프레임만 사용합니다.

3.18 HTTP 준비 상태 프로브는 이제 첫 콜드 실행에서 시간 초과되지 않습니다. 수정 사항은
다음에 있습니다 [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
어떤 어설션도 완화하지 않았습니다.

### 샘플 CI 및 언어별 테스트 제품군

샘플 러너는 [`samples_ci.py`](../../../.github/scripts/samples_ci.py)이며,
다음이 [`samples.json`](../../../.github/samples.json)구동합니다. 자체 단위 테스트가 통과했습니다 (55개 OK,
원격 캡처가 변경될 때 오프라인 마이그레이션 제품군이 선택되는 경우 포함).
이는 제품군별 결과이며, 강의 전체의 통과율이 아닙니다.

| 에코시스템 | 결과 | 실행하지 않은 이유 |
| --- | --- | --- |
| npm (TypeScript) | 통과 | 없음 |
| pip (Python) | 통과 | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` 미검증 (AI Toolkit 호스트가 필요함). 모듈 05의 제품군 명령은 통과합니다 (33개 통과), 하지만 미러가 뒤처져 CI 설치는 미검증입니다 `openai==3.61.0`, 업스트림 Dependabot 고정 버전 |
| NuGet (.NET) | 통과 | 없음 |
| Maven (Java) | 통과 | 없음 |
| Cargo (Rust) | 통과 | `03-llm-client` 그리고 `06-http-streaming` HTTP 서버를 빌드하려면 C 컴파일러가 필요하므로 `ring`/`aws-lc-sys`이 머신에서는 미검증 |
| 업스트림 적합성 | 후속 로컬 실행: 필수 클라이언트 시나리오 32개 통과 (검사 402개)필수 픽스처 서버 시나리오 37개 통과, 두 부정 대조군은 예상대로 정확히 실패, 표준 서버는 알려진 실패 29개, 예기치 않은 실패 0개, 오래된 실패 0개 | 이전 GitHub Actions 실행은 `def2bac38` 서버만 다뤘으며 표준 실패 34건을 포함했습니다. 후속 작업을 입증하지는 않습니다 |

기본 `pytest` 실행은 `05-AdvancedTopics` 실습 폴더를 수집하는 데 사용되었습니다
재귀적으로 수집하여 `client.py` 와 `server.py` 이름이 충돌합니다.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) 이제 수집 범위를 제한합니다
모듈 제품군으로 한정해 CI 명령과 일치시킵니다. 실습은 자체
`unittest` 명령을 유지합니다.

### 관찰된 GitHub Actions

해당 [적합성 실행](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
성공적으로 완료되었습니다: **2026-12-05 01:58:02 UTC** 대상은
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. 로그에는 다음이 표시됩니다:

- 표준 서버: 기준화된 알려진 실패 34개, 예기치 않은 실패 0개, 오래된 실패 0개.
- 픽스처 서버: 필수 검사 실패 없음.
- 부정 픽스처: 예상한 버전 검사 세 건에서만 종료 코드 1.

해당 [샘플 CI 실행](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
도 동일한 리비전에서 성공적으로 완료되었습니다: **2026-12-05 02:08:12 UTC**:
전체 **작업 58개가** 모두 성공했습니다 (선택 작업과 샘플 작업 57개). 여기에는 다음이 포함됩니다
TypeScript 인증 테스트, 와이어 드라이버, Python/.NET 계약 테스트 및 Java/Rust 제품군.
워크플로는 다음에서 실행되었습니다 `ubuntu-24.04`; 새 오프라인 원격 관찰 테스트를 포함한 강의 3.20 언어별 작업 5개가
통과했습니다. 이는 워크플로 작업별
결과이지 강의 전체 테스트 케이스 통과율이 아닙니다.

이 실행들은 다음의 이전 증거를 대체합니다 `da9ffd081`, 보고서의
기존 Linux 검증 대기 관련 단서도 포함됩니다. 이 증거는 명시된 리비전만 입증합니다.
대기 중인 작업이나 이전 리비전의 통과 결과가 최신 커밋을 인증하지는 않습니다.

### 적합성 후속 조치, 12월 5일

새로운 [클라이언트 관문](../.github/conformance/README.md#sdk-client-and-negative-client)
에는 실패 기준선이 없습니다. 필수 시나리오 32개가 모두 통과했으며, 여기에는
발급자 부정 사례, 범위 단계 상향, 메타데이터, 헤더 미러링 및 MRTR이 포함됩니다.
추가 정보용 시나리오 7개는 이 드라이버에서 지원하지 않는다고 명시되어 있으며,
해당 업스트림 실패는 별도로 보존됩니다.

메타데이터 누락 클라이언트는 다음 경우에만 실패합니다
`request-metadata:sep-2575-client-populates-meta`. 러너 테스트 7개는
결과 누락, 예상치 못한 통과 및 잘못된 실패를 검사합니다. 실제 게이트웨이 테스트
2개는 수정된 구독 스트림과 ID 메타데이터를 검사합니다. §10 명령 5개 모두
변경 후에도 기록된 통과 횟수를 유지합니다.

버퍼링된 listen 응답 수정,
복제본 버전 메타데이터 추가, 3.17 HTTP 언어별 포트에서 루프백 전용 Origin 허용으로
표준 기준선이 34개에서 29개로 줄었습니다.
나머지 항목은 각각 다음과 같이 표시되어 있습니다 `not implemented in lesson scope`;
두 도구 바스켓 샘플은 해당 업스트림 픽스처 기능을 제공하지 않습니다.
이와 별도로 전체 참조 픽스처는 기준선 없이 필수 서버 시나리오 37개를 모두 통과합니다.
이 픽스처 결과는 강의 샘플을 인증하지 않습니다.

고정된 `json-schema-ref-no-deref` 클라이언트 모의 객체에는 명시적으로
선택된 이전 라이프사이클이 필요합니다. 통과는 안전한 처리를 입증할 뿐, 7월 와이어 `$ref` 지원을 입증하지는 않습니다. 드라이버는 해당 예외를 다른 와이어 증거와 함께
기록합니다.

## 업데이트된 격차 매트릭스

각 행은 해당 영역에 대한 브리프의 표현을 유지합니다. 브리프에 기재된 줄 번호는
감사 대상 커밋을 기준으로 합니다.

| 사양 영역 | 이전 | 현재 | 증거 | 잔여 항목 또는 차단 요인 |
| --- | --- | --- | --- | --- |
| 최신 요청 봉투 및 버전 오류 | OK | OK | 주석이 추가된 요청 봉투는 [첫 번째 서버](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) 검사에 있습니다 `-32022` 그리고 `supported`/`requested` | 없음 |
| 클라이언트가 먼저 검색해야 하는가? | 잘못됨 | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) 는 이제 "이 클라이언트가 먼저 검색한다"고 설명하고 유효한 최초 요청 두 가지를 보여줍니다. [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) 를 `tools/list` 언어 5개의 최신 방식 첫 요청으로 전송합니다 | 없음 |
| 인증과 구분되는 ID 필드 | 일관되지 않음 | OK | [보안](../02-Security/README.md) 및 [핵심 개념](../01-CoreConcepts/README.md) 은 ID가 SHOULD이며 샘플의 규칙이라는 데 동의합니다. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | 없음 |
| Stdio 호환성 및 대체 방식 | 피상적 | OK | 고정된 피어는 다음에 있습니다 [강의 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (원격 관찰 보호를 포함한 테스트 25개) 및 TypeScript, C#, Rust 및 Java 포트. 권한 오류는 대체 동작과 별도로 유지됩니다 | 원격 관찰은 호스팅된 7월 지원을 입증하지 않습니다 |
| 세션 없음, 서버 발급 핸들 | OK | OK | "클레임 티켓" 표현은 다음에 있습니다 [3.17](../03-GettingStarted/17-stateless-core/README.md); 호출자 A의 핸들은 호출자 B에게 거부됩니다 [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | 없음 |
| 필수 HTTP 헤더 및 더 이상 사용되지 않는 GET | OK | OK | 부정 헤더 사례를 다음에서 재사용합니다 [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), 포함 항목 `test_tools_list_without_mcp_name_passes` | 없음 |
| 사용자 지정 매개변수 미러링 및 게이트웨이 정책 | 피상적 | OK | [게이트웨이 실습](../05-AdvancedTopics/mcp-gateway-policy/README.md): 비밀이 아닌 항목에 주석 추가 `region`, 유효한/유효하지 않은 주석, 본문 불일치; Python (테스트 44개) 및 [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | 선택적 APIM 정책은 실제 게이트웨이에 적용되지 않았습니다 (미검증. 유료 리소스 없음) |
| 삭제된 SSE 응답, 재시도 | 피상적 | OK | 게이트웨이의 응답 삭제 테스트 (새 요청 ID로 쓰기 작업을 반복하지 않음); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [실시간 추적](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | 실시간 추적은 메모리 내 전송을 사용합니다 |
| 요청 알림과 구독 | 피상적 | OK | [강의 3.19](../03-GettingStarted/19-subscriptions/README.md): 확인 응답, 필터, 구독 ID, 종료 후 재연결, `test_graceful_close_then_relisten_and_refetch`; [와이어 레코더](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Python만 |
| 캐시 필드 및 안정적인 도구 순서 | OK | OK | 3.17 검사; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | 없음 |
| 비공개 캐시, 페이지 매김, 프롬프트 캐시 비용 | 피상적 | OK | [캐싱 실습](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: 콜드/웜/만료 횟수, 서로 다른 커서, 호출자 전환, 단일 `listChanged` 무효화, MRTR은 캐시하지 않음, 프롬프트 접두부 안정성을 별도로 측정); [TypeScript 포트](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | 프롬프트 접두부 안정성은 바이트 단위로 측정하며, 공급자 캐시 적중 여부는 측정하지 않습니다. |
| 리소스 및 예약 오류 | 정상 | 정상 | 오류 빠른 참조는 [2026-07-28 가이드](../01-CoreConcepts/mcp-2026-07-28.md) 에서 다루는 `-32021`, 이전 서버 `-32002` 및 예약 범위 | 없음 |
| 제거된 메서드 및 사용 중단된 Logging | 정상 | 정상 | 참조 카드의 로그 수준 참고 사항; `ping` 및 `logging/setLevel` 반환 `404` 와 함께 `-32601` 에 있음 [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | 없음 |
| MCP 홉에서의 추적 전파 | 얕음 | 정상 | W3C `traceparent`/`tracestate`/`baggage` 게이트웨이 테스트의 검증; 두 프로세스 간 상관관계가 있는 추적 [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | 내보내기 백엔드는 실행하지 않음 |
| MRTR 및 `resultType` | 정상 | 정상 | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) 알 수 없는 값을 거부하고 "없음은 전체를 의미함"을 이전 피어에만 적용 | 없음 |
| URL 모드 요청 | 얕음 | 정상 | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): 정확한 대상, 동의, 미리 가져오지 않음, 프레임에 비밀 정보 없음, 결과를 위한 재시도, 없음 `elicitation/complete`; Java와 동등 [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | 브라우저를 실행하지 않음; 대상은 루프백 픽스처 |
| Roots/Sampling을 호환성 개념으로 취급 | 정상 | 정상 | [3.14](../03-GettingStarted/14-sampling/README.md) URL과 리디렉션을 유지함; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) 명시적 인수를 우선함; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) 은 "모델 직접 호출"임 | 없음 |
| 일반 확장 협상 | 얕음 | 정상 | 확장 기능이 있을 때와 없을 때의 동일한 요청을 [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) 에서 비교 [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); EMA 미지원 대체 동작 | 없음 |
| 확장 기능 릴리스 정책 | 오래됨 | 정상 | Experimental, Beta 및 Stable, 그리고 패키지 대 와이어 대 호스트 지원을 [2026-07-28 가이드](../01-CoreConcepts/mcp-2026-07-28.md) | 없음 |
| 비동기 작업 | 얕음 | 정상 | [Tasks 실습](../05-AdvancedTopics/mcp-tasks/README.md): 옵트인, 즉시 실행 대 작업, 재시작, 지터를 적용한 폴링, `tasks/update`, 최종 결과, 취소 의도, 잘못된 호출자; Python (21개 테스트) 및 C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | 고정된 Tasks 사양 `ext-tasks@cc9aaac`; TypeScript 또는 Rust Tasks 실습은 없음 |
| MCP Apps | 정상 | 정상 | UI가 없는 호스트와의 비교를 [3.15](../03-GettingStarted/15-mcp-apps/README.md) | 에서 확인 |
| 엔터프라이즈 관리형 인증 및 M2M 확장 | 누락 | 정상 | [엔터프라이즈 선택 항목](../05-AdvancedTopics/mcp-enterprise-auth/README.md): HTTP 트랜스크립트 7개, Python (33개 테스트) 및 TypeScript (13); 서로 다른 대상 사용자 3종, 잘못된 대상 사용자 거부 및 미지원 대체 동작 | 로컬 발급자만 사용: 실제 Entra 및 Okta, SAML 어설션과 픽스처의 `server/discover` 은 검증되지 않음 |
| Skills, Server Cards, Events | 누락 | 정상 | [단계와 날짜가 포함된 비교 페이지](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) 와 하나의 범위 제한된 선택 항목 [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17개 테스트); 카드 및 스킬 검사 [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | 스킬은 호스트 측에서만 테스트 |
| OAuth, 리소스 메타데이터, CIMD/DCR | 정상 | 정상 | 등록 순서는 [보안](../02-Security/README.md)에 명시; DCR 대체 동작 테스트는 유지 | 없음 |
| RFC 9207 혼합 공격 검사 | 정상 | 정상 | 이 교훈에서는 `flow.test.ts` 사례를 연결하고 발급자 세 곳을 명시 | 없음 |
| 범위 및 단계적 인증 | 얕음 | 정상 | 범위의 합집합, 제한된 재시도, 거부 시 기존 액세스 유지: 게이트웨이 단계적 인증 테스트 | PKCE 브라우저 흐름 없음 (검증되지 않음) |
| 리프레시 토큰 및 경로 기반 발급자 검색 | 얕음 | 정상 | 엔터프라이즈 테스트에서 경로가 포함된 발급자 검색 순서와 거부된 리프레시 토큰을 확인; 어느 쪽도 액세스 권한을 확대하지 않음 | 없음 |
| 토큰 전달, 대리자, SSRF, 핸들 탈취 | 정상 | 정상 | 최신 엔드포인트의 "상태 핸들 탈취"를 [보안](../02-Security/README.md) | 에서 확인 |
| 도구 오염, 삽입된 도구 출력, 공급망 | 얕음 | 정상 | 오프라인 게이트 [검색과 신뢰 구분](../06-CommunityContributions/discover-vs-trust/README.md): 설명이 바뀌면 새 승인이 필요하고 출력은 데이터로 유지됨; 도구 설계 검사 | 없음 |
| 레지스트리/검색/게시 | 얕음 | 정상 | 로컬에서 `server.json` 고정된 스키마에 대해 검증됨; 패키지 ID와 네임스페이스를 대조함; 공개 제출은 하지 않음 | 없음 |
| Inspector, 계약 및 회귀 | 얕음 | 정상 | [`conformance.yml`](../../../.github/workflows/conformance.yml) 이제 SDK 클라이언트 필수 시나리오 32개와 픽스처 서버 필수 시나리오 37개, 보존된 와이어 기록, 두 역할 모두에 대한 정확한 실패 네거티브 제어를 포함함; [후속 결과](#conformance-follow-up-december-5) | 표준 서버에는 라벨이 붙은 검사 29개가 유지됨 `not implemented in lesson scope`; 픽스처의 정상 결과가 서버를 인증하는 것은 아님. 업스트림 클라이언트 모의 항목 하나는 명시적으로 레거시이며, 정보 제공용 시나리오 7개는 이 드라이버에서 지원하지 않음. Inspector 2.17.0은 여전히 검증되지 않음 |
| 수평 확장, 서버리스 및 비용/지연 시간 | 얕음 | 정상 | [복제본 2개 실습](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): 분리된 프로세스, 공유 저장소, 재활용된 복제본, 지연 시간 및 상관관계가 있는 추적 (테스트 7개) | ACA 배포는 선택적 항목이며 실행하지 않음 (검증되지 않음; 유료) |
| 도구 설계 및 구조화된 결과 | 얕음 | 정상 | [도구 설계](../08-BestPractices/tool-design/README.md) (테스트 37개): 배열 및 스칼라 출력, 스키마 실패, 제한된 구성, 로컬 전용 `$ref` | 모델의 도구 선택에는 실시간 모델이 아닌 결정론적 스텁을 사용 |
| 빈 페이지 매김 커서 | 정상 | 정상 | 빈 커서와 생략된 커서를 [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | 에서 각각 별도로 테스트 |
| 언어 간 마이그레이션 | 불일치 | 정상 | 하나의 [공유 와이어 트랜스크립트](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [카드](../../../03-GettingStarted/20-migrate-legacy-peer/cards) 를 언어별로 제공; [기능 매트릭스](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) 와 [날짜가 표시된 Learn 캡처](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) 및 지원되지 않을 것으로 예상되는 최신 프로브 | Go와 Ruby는 참고 자료만 제공; Foundry 호스팅 리비전은 여전히 검증되지 않음 |
| 기여자 안내 및 증거 최신성 | 오래됨 | 정상 | [AGENTS.md](../AGENTS.md) 은 00–12, C의# 2.4.1 행 및 명시적 대체 규칙을 사용 | 없음 |

## 규범 체크리스트의 적용 범위

| 체크리스트 항목 | 강의 | 테스트 | 결과 |
| --- | --- | --- | --- |
| M1 세션 없음; 핸들은 권한 부여 수단이 아님 | [3.17](../03-GettingStarted/17-stateless-core/README.md), [보안](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (호출자 B가 호출자 A의 핸들을 사용할 수 없음을 확인); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | 테스트됨 |
| M2 초기화 없음; 요청별 `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [첫 번째 서버](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | 테스트됨 |
| M3 `server/discover`; stdio 프로브 규칙 | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) 및 포트 | 테스트됨 |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | 테스트됨 (Python) |
| M5 없음 `ping`/`logging/setLevel`; 요청별 `logLevel` | [2026-07-28 가이드](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | 테스트됨 |
| M6 Tasks 옵트인; 가져오기/업데이트/취소 | [Tasks 실습](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | 테스트됨 |
| M7 MRTR `input_required`, 새 ID, 불투명하고 범위가 제한된 상태 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | 테스트됨 |
| M8 `resultType`; 알 수 없는 값은 거부; 이전 피어에만 없음 허용 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | 테스트됨 |
| M9 SSE 재개 없음; 새 ID; 애플리케이션 수준의 재생 안전성 | [게이트웨이 실습](../05-AdvancedTopics/mcp-gateway-policy/README.md), [사이드카](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | 테스트됨 |
| m1 확장 협상 | [Tasks 실습](../05-AdvancedTopics/mcp-tasks/README.md), [Beta 선택 항목](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | 테스트됨 |
| m2 W3C 추적 키를 `_meta` | [게이트웨이 실습](../05-AdvancedTopics/mcp-gateway-policy/README.md), [복제본 2개](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | 테스트됨 |
| m3 결정론적 `tools/list` 순서 | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | 테스트됨 |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; 자격 증명 아님 | [게이트웨이 실습](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | 테스트됨 |
| m5 `ttlMs`/`cacheScope`; 비공개 캐시; TTL은 폴링이 아님 | [캐싱 실습](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | 테스트됨 |
| m6 누락된 리소스 `-32602`; 이전 방식 수락 `-32002` | [2026-07-28 가이드](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` 테스트됨; 수락 `-32002` 을 설명함 (이전 리소스 서버 픽스처 없음) |
| m7 RFC 9207 `iss` | [보안](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; 엔터프라이즈 테스트 | 테스트됨 |
| m8 DCR `application_type` | [보안](../02-Security/README.md), [엔터프라이즈 트랜스크립트 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR 테스트; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | 테스트됨 |
| m9 발급자별로 키가 지정된 자격 증명 | [보안](../02-Security/README.md) | `flow.test.ts`; 엔터프라이즈 Python 및 TypeScript 테스트 | 테스트됨 |
| m10 JSON Schema 2020-12; 모든 JSON 값; 네트워크 없음 `$ref`; 제한된 조합 | [도구 설계](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); 3.20 출력 스키마 테스트 | 테스트됨 |
| m11 아니요 `elicitation/complete`; 민감한 입력에 URL 모드 사용 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | 테스트됨 |
| m12 오류 할당 | [2026-07-28 가이드](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` 게이트웨이, `-32021` 작업, `-32022` 3.17 | 테스트됨; “절대 출력하지 않음 `-32002` 또는 `-32042`”이라고 가르침 |
| D1 Roots, 샘플링, 프로토콜 로깅 | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | 테스트된 대체 항목: 다음에서 명시적으로 핸들 거부 `test_advanced.py`; 요청별 `logLevel` 내 [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | 대체 항목 테스트됨; 2027-07-28 적격성 날짜를 가르치며 제거를 약속하지 않음 |
| D2 기존 HTTP+SSE | [2026-07-28 가이드](../01-CoreConcepts/mcp-2026-07-28.md) | 기존의 독립형 `404` 내 `05-AdvancedTopics/tests/conftest.py` | 테스트됨 |
| D3 샘플링 `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | 없음 | 교육 내용: 현재 샘플은 Sampling을 보내지 않음 |
| D4 DCR 호환성 전용 | [보안](../02-Security/README.md) | DCR 폴백 테스트 유지 | 테스트됨 |
| PR 2710 숫자 범위 | [2026-07-28 가이드](../01-CoreConcepts/mcp-2026-07-28.md) | 없음 | 교육 내용: 런타임 표면이 없는 스키마 생성기 수정 |
| SEP-2596 수명 주기, SEP-1850 프로세스 | [2026-07-28 가이드](../01-CoreConcepts/mcp-2026-07-28.md) | 없음 | RPC가 아닌 프로세스로 가르침 |
| SEP-2207 새로 고침 토큰 | [엔터프라이즈 선택 과목](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | 새로 고침 토큰 테스트 거부됨 | 테스트됨 |
| SEP-2350 범위 누적 | [게이트웨이 실습](../05-AdvancedTopics/mcp-gateway-policy/README.md) | 단계별 상향 테스트 | 테스트됨 |
| SEP-2351 AS 메타데이터 순서 | [엔터프라이즈 선택 과목](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | 경로가 포함된 발급자 테스트 | 테스트됨 |
| PR 2463 목록 = 승인된 집합이며 비어 있을 수 있음 | [2026-07-28 가이드](../01-CoreConcepts/mcp-2026-07-28.md), [캐싱 실습](../04-PracticalImplementation/caching/README.md) | 호출자 전환 `test_caching.py` | 교육 내용: 호출자별 목록을 실습하지만, 승인된 목록이 비어 있는 경우는 다루지 않음 |
| 페이지네이션: 빈 커서, 단일 범위, 지터/백오프 | [페이지네이션](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | 테스트됨 |
| 취소 및 HTTP 프레이밍 | [프로토콜 기능](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` 빈 값) | 테스트됨 |
| SSE 연결 유지, `X-Accel-Buffering: no` | [프로토콜 기능](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | 테스트됨 |
| stdio 수명 주기, 종료, 요청 ID 고유성 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [실시간](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin 닫힘 테스트; 요청 ID 테스트는 다음에 있음 [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | 테스트됨 |
| 폼에 비밀 정보 없음; Roots는 강제하지 않음; completions는 100개로 제한 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | 프레임 내 비밀 정보 테스트는 다음에 있음 `test_url_mode.py` | 폼 테스트 완료; 100개 제한은 교육 내용 (과정 샘플은 completion을 구현하지 않음) |
| SEP-2484는 SEP 통과 관문 | [적합성 README](../.github/conformance/README.md) | 없음 | 교육 내용 |
| 확장: Apps (안정) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | 기존 Apps 호스트 프로젝트 | UI 없는 호스트와 비교하여 교육 |
| 확장: EMA, Client Credentials (안정) | [엔터프라이즈 선택 과목](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | 테스트됨 (로컬 발급자) |
| 확장: Tasks (베타) | [Tasks 실습](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` 은 작업 ID이며, 취소는 완료를 의미하지 않음 | 테스트됨 |
| 확장: Skills, Server Cards, Events (베타) | [비교 페이지](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | 테스트됨 (선택 과목) |
| 확장: Experimental | [비교 페이지](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | 없음 | 교육 내용: 리비전 고정, 선택 과목에만 적용 |

## 변경 사항 요약

| 간략한 섹션 | 항목 | 변경 내용 | 파일 | 테스트 | 결과 |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | 격차 1: 비공개 캐싱 | 두 주체를 사용하는 캐시 클라이언트; 한 번 `listChanged` 무효화; MRTR은 캐시하지 않음 | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | 통과 |
| §1, §6.2 | 격차 2: 수신 대기 및 복구 | 캡처된 스트림 두 개, 재수신 대기, 작업 키를 다루는 3.19과 | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | 통과 |
| §1, §6.3 | 격차 3: 영속 Tasks | Python 및 C의 Tasks 실습# (2.4.1 Tasks 패키지) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | 통과 |
| §1, §6.5 | 격차 4: 게이트웨이 | `x-mcp-header` 미러링, 인증된 정책, 단계적 상향 및 W3C 추적 | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | 통과 |
| §1, §6.7 | 격차 5: 마이그레이션 관문 | 5개 언어의 고정된 피어를 다루는 3.20과 | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | 통과 |
| §2 | SDK 마이그레이션 카드 | TypeScript, Python, C#, Rust 및 Java 카드; Go/Ruby 참고 문서; 티어 및 도구 관련 노트 | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | 3.20과 테스트 스위트 | 통과 |
| §2, §4 | C# 2.4.1 | 회귀 테스트 후 핀을 2.4.0에서 이동; Tasks 패키지 추가 | `.csproj` 모듈 03–05의 파일 | NuGet 테스트 스위트 | 통과 |
| §3 | 격차 매트릭스 행 | 이제 잔여 노트를 포함한 모든 36개 행이 OK | 참조 [격차 매트릭스](#updated-gap-matrix) | 목록에 명시됨 | 통과 |
| §4 | 3.18 준비 상태 프로브 | 프로브는 실제 응답을 기다림; 어설션을 완화하지 않음 | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 실행 | 통과 |
| §4 | Java 및 Rust 동등성 | 코어만 포함된 Java 3.17/3.18 픽스처와 Java 3.20의 기존 피어 포트; Discover 선택 기능을 사용하는 Rust 3.17 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven 및 Cargo 테스트 스위트 | 통과 |
| §4 | 호스팅 관련 주의 사항 | Foundry 페이지에는 호스팅된 엔드포인트의 리비전이 증명되지 않았다고 명시 | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | 없음 (문구) | 완료 |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | 기존 탐색 레이블은 폐기하고 URL은 유지; 수명 주기 문장 재작성 | 강의 README | 없음 (문구) | 완료 |
| §5 | 실시간 및 사이드카 | “나중에 다시 물어보기”, “변경되면 알려주기”, “진행 상황 알려주기”를 나란히 표시하고, 각각 실패 추적 하나씩 | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | 통과 |
| §6.4 | URL 모드 동의 | 폼과 URL 모드, 정확한 대상, 동의, 사전 가져오기 금지, 결과 확인을 위한 재시도 | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | 통과 |
| §6.6 | Discover는 신뢰가 아님 | 레지스트리, Server Cards, `server/discover` 및 `tools/list` 비교됨; 로컬 `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | 통과 |
| §6.8 | 엔터프라이즈 선택 과목 | 사용자 위임, M2M, EMA ID-JAG, 세 가지 대상, 폴백 | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | 통과 |
| §6.9 | 복제본 두 개 | 별도 프로세스, 공유 저장소, 재사용된 복제본, 지연 시간 및 추적 | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | 통과; ACA 미검증 |
| §3 | 도구 설계 | 구조화된 결과와 스키마 안전성 | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | 통과 |
| §3 | 베타 확장 | 단계 레이블이 지정된 비교 및 Events 선택 과목 하나 | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | 통과 |
| §3, §7 | 적합성 관문 | 고정된 클라이언트 및 서버 테스트 스위트; 부정 대조군; 스트리밍/정체성/표준 서버의 출처 수정 | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [게이트웨이](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 클라이언트 시나리오 32개, 픽스처 서버 시나리오 37개, 두 부정 대조군 및 게이트웨이 회귀 테스트 | 픽스처 테스트 통과; 강의 샘플은 명시적으로 범위를 한정한 기준 검사 29개를 유지 |
| §7 이후 | 날짜가 기록된 원격 관측 | 거부된 7월 검색 프로브와 별도로 선택한 기존 연결이 2025-06-18을 협상한 내용을 캡처; 자격 증명이나 도구 호출 없음 | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | 5개 `RemoteObservationTests` 마이그레이션 테스트 25개 중; 로컬 피어와 보존된 프레임만 사용 | 통과; 7월 원격 지원을 주장하지 않음 |
| §8 | 범위 | 모든 체크리스트 항목에 매핑됨 | 참조 [범위](#coverage-of-the-normative-checklist) | 목록에 명시됨 | 완료 |
| §0.7 | 기여자 안내 | 00–12 범위, 날짜가 명시된 SDK 표, 대체 규칙 | [AGENTS.md](../AGENTS.md), [변경 기록](../changelog.md) | 없음 (문구) | 완료 |
| §10 | 컬렉션 수정 | 모듈 05의 독립형 `pytest` 은 모듈 테스트 스위트만 실행 | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33개 통과 | 통과 |

## 로드맵 완료 정의

| 단계 | 완료 정의 | 상태 |
| --- | --- | --- |
| 현재 | 학습자 경로에서 보편적 핸드셰이크나 첫 호출 주장을 하지 않음 | 충족: Inspector 및 클라이언트 강의를 다시 작성함; 공유 트랜스크립트가 전송 `tools/list` 첫 번째 |
| 현재 | 키가 주체 간에 공유되면 캐시 테스트 실패 | 충족: `test_caching.py` 분할 및 호출자 전환 테스트 |
| 현재 | CI에서 정확한 업스트림 버전, 리비전 및 시나리오를 명시; 부정 픽스처가 작업 실패를 유발 | 충족: `conformance.yml` 버전, 리비전, 요구 사항 집합을 고정함; `broken_server.py` 실패함 `sep-2575`. [GitHub Actions 증거](#observed-github-actions) 명시된 리비전에서 |
| 현재 | .NET 패치 평가 완료 | 충족: 2.4.1 검토 및 고정 버전 업데이트 완료 |
| 다음 | 서로 분리된 두 스트림 캡처 완료 | 충족: 3.19 와이어 레코더 |
| 다음 | 작업은 클라이언트 재시작 후에도 유지됩니다. 명시적 활성화(opt-in) 없이는 Tasks를 사용하지 않습니다. | 충족: `test_tasks.py` |
| 다음 | 헤더/본문 일관성 및 식별 정보 검증 완료 | 충족: 게이트웨이 테스트 |
| 다음 | 테스트에 프로덕션 자격 증명이 필요하지 않음 | 충족: 로컬 발급자, 루프백 피어 및 동결 데이터만 사용 |
| 나중 | 모든 셀에 근거 또는 UNVERIFIED 사유를 기재한 기능 지원 매트릭스 | 충족: [기능 지원 매트릭스](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| 나중 | 날짜가 명시된 원격 관찰 결과 | 공개 Learn 엔드포인트에서 충족: [UTC 날짜가 명시된 프레임 및 재현 절차](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) 예상된 미지원 7월 프로브와 2025-06-18 카탈로그를 구분합니다. Foundry 및 대화형 호스트는 여전히 UNVERIFIED 상태입니다 |
| 나중 | 게시 후 Beta 확장 기능과 2027년 3월 목표를 재확인 | 요청서에 명시된 대로 태그가 지정된 안정 버전이 나올 때까지 보류 |

### 구현 승인 항목 조정 완료

Now 단계의 서버 스모크 게이트만으로는 §3 권고 사항을 모두 충족하지 못했습니다. 후속 작업에서
시나리오를 고려한 SDK 클라이언트, 필수 클라이언트 시나리오 32개 모두, 별도의 클라이언트 CI 작업 및 보존된 결과를
추가했습니다. 적합성
[제한 사항](../.github/conformance/README.md#read-the-results-with-care)
은 전체 픽스처 적용 범위와 표준 바스켓 서버를 여전히 구분하며,
정보 제공용 미지원 시나리오와 필수 실패 시나리오도 구분합니다.

이전에 미해결이었던 구현 항목을 해당 커밋과 실행 증거에 비추어 조정했습니다.
사용자 요청에 따라 번역 추적은 제외합니다.
번역은 자동으로 생성되기 때문입니다.

## 미결정 사항 및 기본값

유지관리자는 다음 기본값을 확인해야 합니다.

1. **필수 상호 운용성 게이트:** Python 및 TypeScript. 표준
   적합성 대상은 lesson 3.17 Python 서버입니다.
2. **보장되는 확장 기능:** Apps (Stable) 및 Tasks (Beta). 그 외의 모든 항목은
   선택 사항입니다.
3. **유료 클라우드 배포:** 평가 결과물이 아닌 선택형 항목입니다.
4. **모든 셀에 대한 보장 없음:** Java의 확장 기능 제한, 두 가지 호스팅 관련
   주의 사항 및 Go 모듈 누락은 기능 지원 매트릭스에 명시되어 있습니다.
5. **적합성 버전 고정:** 요청서에 지정된 v0.1.16은 7월
   요구사항 세트보다 이전 버전입니다. 게이트는 다음을 고정합니다 `0.2.0-alpha.12` 에 `c37eec8` 를 기준으로
   `--requirements 2026-07-28`. 7월 요구사항 세트를
   포함하는 최초의 안정 버전으로 교체하세요.

### 유지관리자 참고 사항

- TypeScript, C# 및 Rust `Auto` 는 다음으로 폴백합니다 `initialize` stdio 이후
  `-32010`로 이어집니다. 실습은 이러한 다운그레이드를 방지하지만, 이 보호 장치는 실습용이며
  사양 규칙은 아닙니다. 아직 업스트림 이슈는 제출되지 않았습니다.
- 일부 lockfile에는 내부 npm 프록시가 `resolved` URL로 표시됩니다.
- Aspire 및 Foundry 샘플은 여전히 이전 MCP 패키지를 전이적으로 가져옵니다.
- `openai==3.61.0` (업스트림 Dependabot 고정 버전) 은 빌드 머신의
  미러에 없었습니다. 모듈 05의 CI 설치를 로컬에서 재현할 수 없었습니다.
- markdownlint (기본 규칙에서는) 기준 커밋과 비교해 새로운 규칙 위반이 없음을 보여 줍니다. 단, 줄 길이
  예외는 있습니다. (MD013은 기존 기준선이며,) 또한 MD034 위반 한 건이
  `08-BestPractices/tool-design/README.md`에 있습니다. 해당 이메일 주소는 의도적으로 그대로 둡니다:
  `test_lesson_readme_lists_every_fixture_request` README가
  각 픽스처 요청을 원문 그대로 포함하는지 확인합니다.

## UNVERIFIED 항목

| 항목 | 사유 |
| --- | --- |
| Python 3.13.17을 사용한 로컬 Windows 실행 | 로컬에서는 3.13.14만 사용할 수 있었습니다. 관찰된 Linux 워크플로는 3.13.17로 구성되어 있습니다 |
| 공개 npm 및 PyPI 복원 | 복원에는 내부 미러를 사용했습니다 |
| 클라이언트 게이트의 정보 제공용 시나리오 | 구현되지 않은 확장 기능 7개의/출시 후 사례는 미지원으로 유지되며 7월 평가 점수에 포함되지 않습니다. 필수 시나리오는 테스트합니다 |
| Inspector 2.17.0 | 대화형 브라우저 세션 필요 |
| APIM 정책 | 적용되지 않음. 유료 게이트웨이가 필요합니다 |
| ACA 2개 복제본 배포 | 선택형 유료 항목 |
| 실제 Entra 또는 Okta, SAML, PKCE 브라우저 흐름 | 설계상 로컬 발급자만 사용 |
| C 컴파일러가 필요한 로컬 Windows Rust 샘플 | 로컬 머신에 컴파일러가 없습니다. 해당 샘플의 CI 작업은 명시된 버전의 Linux에서 통과했습니다 |
| 모듈 10 AI Toolkit 호스트 통합 | 오프라인 샘플 CI 작업은 통과했지만, 실제 AI Toolkit 호스트를 테스트한 것은 아닙니다 |
| Foundry 호스팅 버전 및 대화형 호스트 상호 운용성 | 날짜가 명시된 원격 관찰은 공개 Learn 엔드포인트와 Python SDK 클라이언트만 다룹니다. 테넌트 엔드포인트, 실제 자격 증명, Inspector 또는 VS Code는 사용하지 않았습니다 |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` 실제 피어에서 | 테스트 모음은 SDK를 직접 사용합니다. 해당 오류를 보내는 동결 피어가 없으므로 스텁 전송 계층으로 이를 처리합니다 |
| Tasks 사양은 다음을 제외합니다 `ext-tasks@cc9aaac` | Beta 확장 기능은 변경될 수 있습니다 |
| TypeScript 또는 Rust의 Tasks, Rust 3.18, 비-Python 구독 | 요청서의 필수 언어에 포함되지 않음 |

## 번역 후속 작업

사용자 요청에 따라 제외: 번역은 자동으로 생성됩니다.
번역된 파일이나 번역 설정은 변경하지 않았습니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->