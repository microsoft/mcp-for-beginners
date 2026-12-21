# MCP 커리큘럼 검증 감사

> **과거 기준선, 2026년 12월 2일:** 이 부분 보고서는
> 원래 감사 스냅샷과 표본 결과를 보존합니다. 현재 마이그레이션
> 상태 보고서나 보안 승인 보고서가 아닙니다. 이후 변경 사항, 현재
> [수정 보고서](./REMEDIATION_REPORT.md) 에서 확인 범위와 남은 차단 요소를 확인하세요. 해당 보고서는
> 별도로
> 전달되며, [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> 의 상대 링크는 해당 PR이 병합되어야 유효합니다.
>
> **정정, 2026년 12월 3일:** 조정 감사에서
> 각 기록의 실제 상태를 조사한 결과, 185개 기록이 담긴 두 내보내기 모두
> **미해결 알림은 184개였습니다** (심각 21개, 높음 45개, 중간 96개, 낮음 22개) 였으며 중간 심각도의 알림 하나는
> 이번 감사 전에 이미 10월 23일에 수정되었습니다. 페이지네이션을 적용한 독립
> 쿼리에서도 이러한 상태가 확인되었습니다. 푸시 배너의 184개 집계는
> 정확했으며, 반환된 기록 185개가 미해결 알림 185개를 뜻하지는 않습니다. 제안된 패치에
> 실시간 해결 건수는 반영되지 않았습니다. 아래 원래 집계는
> 수정된 현재 상태 합계가 아니라 과거 보고 수치로 유지됩니다. 최종 대조는
> [수정 보고서](./REMEDIATION_REPORT.md) 를 참조하세요.
> 해제된 Dependabot
> 알림, 미해결 코드 스캔 알림, 저장소 권고는 각각 0개였습니다.
> 이 수치로 스캐너 범위가 입증되지는 않습니다. 비밀 정보 스캔은
> HTTP 404를 반환했고, 보안 설정은 HTTP 403/404를 반환했으므로
> 상태는 여전히 **확인되지 않음**. 미해결 PR의 패치는 실시간 알림 해결로 간주되지 않습니다.

## 요약

**상태: 부분 완료. 보안 승인 아님.** 이 감사는
`main` 부터 시작하여 `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` 2026년 12월 2일에 진행했습니다.
2026. 생성된 번역 및 번역된 이미지는 제외했습니다.
수정 설명은 이미 병합된 변경 사항이 아니라 준비된 풀 리퀘스트를 가리킵니다.
에 병합됨 `main`.

현재 사양은 여전히 **2026-07-28**. 테스트한 예제 중 일부는
해당 버전을 사용합니다. 테스트한 JavaScript/TypeScript 서버 8개는 여전히
2025-11-25를 협상합니다. 이는 레거시 호환성 예제이지, 현재 프로토콜을
구현한 예제가 아닙니다.

페이지네이션을 적용한 두 GitHub 스냅샷에는 **미해결 Dependabot 알림이 185개 있습니다**.
알림은 해제되지 않았고, 풀 리퀘스트는 병합되지 않았으며, 비밀 정보도
교체되지 않았습니다. 비밀 정보 스캔에는 접근할 수 없었으며, 빈 코드 스캔 알림
응답만으로 CodeQL이 저장소를 검사한다고 입증되지는 않습니다.

| 심각도 | 라이브 이전 | 라이브 이후 | 로컬에서 원래 범위를 벗어나게 된 항목 | 감사 대상 기본 브랜치에서 이미 해결됨 | 로컬에서 여전히 영향받거나 업그레이드되지 않음 |
|---|---:|---:|---:|---:|---:|
| 심각 | 21 | 21 | 4 | 2 | 15 |
| 높음 | 45 | 45 | 36 | 0 | 9 |
| 중간 | 97 | 97 | 89 | 1 | 7 |
| 낮음 | 22 | 22 | 20 | 0 | 2 |
| 합계 | 185 | 185 | 149 | 3 | 33 |

이는 **알림 인스턴스 수**, 이며 고유 취약점 수가 아닙니다. 로컬
범위 비교는 GitHub에서의 해결, 새로 수행한 포괄적 권고 스캔, 또는 악용 가능성의
증명이 아닙니다. 유지관리자가 해당 변경 사항을 병합하고 GitHub가 알림을 다시 계산할 때까지
GitHub 집계는 바뀌지 않습니다.

접근 제한된 부록 보고서에는 185행의 알림 등록부, 원본 및
최종 버전 비교, 권고 식별자, 수정 그룹, 개별
차단 요소, 전체 인벤토리가 포함됩니다. 인증된 원시 알림 내보내기와
비밀 정보 스캔에서 나온 편집된 후보 항목은 의도적으로 **이 공개
저장소에 커밋하지 않았습니다**, 에 따라 [SECURITY.md](./SECURITY.md).
부록 보고서와 명령 증거는 감사 세션과 함께 보관됩니다.

## 기준선

공식 출처는 **2026-12-02 UTC**. 패키지 버전은
프로토콜 버전이 아니며, 릴리스 공지로 샘플의 빌드 가능성이 입증되지는 않습니다.

| 구성 요소 | 확인된 최신 안정 버전 | 출처 및 조건 |
|---|---|---|
| MCP 사양 | 2026-07-28 | [사양](https://modelcontextprotocol.io/specification), [릴리스](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [변경 로그](https://modelcontextprotocol.io/specification/2026-07-28/changelog). 페이지네이션으로 전체 릴리스 이력을 확인한 결과, 더 최신 릴리스나 RC는 없었습니다. 2026-07-28-RC는 최종 릴리스보다 앞선 버전입니다. |
| Python `mcp` | 2.3.0 | [공식 릴리스](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 이상. |
| TypeScript 분리형 SDK | 2.4.0 | [공식 릴리스](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core, server-legacy는 별도 패키지입니다. Node 어댑터 릴리스는 2.1.2입니다. |
| TypeScript 단일형 `@modelcontextprotocol/sdk` | 1.32.2 | [공식 릴리스](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). 존재하지 않는 단일형 SDK 2.4.0을 설치하지 마세요. |
| C# `ModelContextProtocol` | 2.4.0 | [공식 릴리스](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). 런타임 실행은 여기서 검증되지 않았습니다. |
| Java SDK | 2.2.0 | [공식 릴리스](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [공식 릴리스](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI와 기반 Java SDK는 버전 번호가 서로 다릅니다. |
| Rust `rmcp` | 3.12.1 | [공식 릴리스](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | 없음 | 감사 대상 영어 모듈에서 추적되는 Go 의존성 매니페스트를 찾지 못했습니다. |
| MCP Inspector | 2.17.0 릴리스 | [공식 릴리스](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). 설정된 npm 미러는 2.16.0을 보고했습니다. 게시 버전 동등성 및 Inspector 2.17.0 실행은 **확인되지 않음**. |
| 권한 부여 | 2026-07-28 | [공식 권한 부여 요구 사항](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| 보안 모범 사례 | 2026-07-28 | [공식 보안 지침](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## 알림 등록부

접근 제한된 등록부에는 모든 실시간 알림이 한 행씩 포함되며, 출처,
번호, GHSA/CVE, 심각도 및 제공된 CVSS 점수, 패키지, 생태계, 매니페스트,
모듈, 영향 범위, 패치 버전, 의존성 관계와 범위,
Dependabot PR, UTC 기준 경과 일수, 기준선 버전, 최종 버전 및 처리 결과가 기록됩니다.
누락된 필드는 **확인되지 않음**, 으로 표시하며 추론하지 않습니다.

내보내기에는 미해결 및 해제된 Dependabot 알림 전체 페이지, 미해결
코드 스캔 알림, 저장소 권고가 포함됩니다. 두 스냅샷의 결과:

| 출처 | 확인된 결과 |
|---|---|
| 미해결 Dependabot 알림 | 185개: npm 179개, pip 2개, Rust 4개 |
| 해제된 Dependabot 알림 | 0 |
| 미해결 코드 스캔 알림 | 0개. 스캐너 활성화 및 언어 범위는 확인되지 않음 |
| 미해결 비밀 정보 스캔 알림 | **확인되지 않음: HTTP 404**, 비활성화되었거나 접근할 수 없음 |
| 저장소 보안 권고 | 0 |
| 미해결 Dependabot PR | 0개. 검토하거나 병합할 Dependabot PR이 없음 |

실시간 알림 중 세 개는 감사 대상 `main` 잠금 파일과 비교해 오래된 상태입니다. 접근 제한된
부록에는 정확한 증거가 기록되어 있으며,
해제하기 전에 재계산을 `inaccurate` 검토할 것을 권고합니다. 이러한 항목은 수정 사항의 성과로 반영되지 않습니다.
그 밖의 미해결 그룹에는 담당자 역할, 명시적인 차단 요소,
임시 완화책이 지정되어 있습니다. 저장소에서 개인 담당자는 지정되지 않았습니다.

### 준비된 풀 리퀘스트

| 범위 | 풀 리퀘스트 | 원래 알림 중 새로 처리된 인스턴스 수 | 제한 사항 |
|---|---|---:|---|
| 모듈 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | 인증 테스트 12개가 모두 통과했습니다. 이것이 npm audit 결과가 깨끗하다는 주장은 아닙니다. |
| 모듈 03 npm 및 계산기 | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | 자리표시자 테스트 명령 두 개가 실패합니다. basic-host의 깔끔한 설치가 차단되어 있으며, 레거시 SDK 마이그레이션이 완료되지 않았습니다. |
| 모듈 10 랩 잠금 파일 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | 이미 패치된 고아 잠금 항목 두 개도 제거했습니다. 외부 Git/데스크톱 작업은 실행하지 않았습니다. |

네이티브 패키지 관리자 해석을 사용했습니다. 변경되지 않은 npm 아티팩트의 기존 SHA512 무결성
값은 그대로 보존했습니다. Python 잠금 파일은 원래의
공개 아티팩트 URL과 해시를 보존하며, 의존성 그래프는 네이티브 `uv`
재생성 결과와 일치합니다. 미러 전용 레지스트리 URL은 의도적으로 추가하지 않았습니다.
모듈 04는 의존성 순변경이 없습니다. 시도한 업데이트로는
남은 알림이 해결되지 않았습니다.

## 인벤토리

정적 인벤토리에는 후보 샘플 루트 **77개와/랩 루트** 및 **46
의존성 매니페스트가** 모듈 00~12 전반에 걸쳐 포함됩니다. 일부 루트는 상위
강의 또는 코드가 내장된 랩이며, 독립 실행 가능한 앱이 77개라거나
모든 펜스 코드 조각을 빠짐없이 열거했다는 뜻은 아닙니다.

<!-- audit:inventory-summary -->

| 감지된 유형 | 후보 루트 수 |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/내장 코드 조각 | 16 |
| 노트북 | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

접근 제한된 인벤토리에는 요청된 루트별 필드가 포함됩니다. 모듈, 경로,
언어, 선언된 런타임, MCP SDK 선언 및 확인 가능한 경우 해결된 버전,
언급된 프로토콜 버전과 관찰된 프로토콜 버전, 전송 신호, 인증
검토 상태, 테스트 감지 여부, README/실행 단계 검토 상태, 심각도별 알림 수
가 포함됩니다. 키워드 일치는 올바른 권한 부여
또는 전송 동작을 입증하지 않는다는 점을 명시합니다.

### 버전 고정 및 호환성 결정

- 인증 샘플의 현재 모듈형 TypeScript 패키지는 SDK 2.4.0으로 해석되며,
  매니페스트 범위는 해당 안정 버전 계열과 호환됩니다.
- 테스트한 단일형 SDK 1.x 예제는 레거시로 유지됩니다. 가져오기, API, 매니페스트,
  클라이언트, 프로토콜 검사를 함께 마이그레이션할 때까지 해당 레이블을 유지하세요.
  TypeScript 빌드 통과만으로는 충분하지 않습니다.
- 사례 연구의 Python `<2` 상한은 Chainlit/Semantic Kernel
  호환성을 보호합니다. 새로 제약 조건을 적용해 의존성을 해석한 결과는 통과했습니다 `pip-audit`. 통합을 실행해 확인하지 않은 상태에서
  상한을 제거하는 것은 **확인되지 않음**.
- 입니다. Rust `rmcp` 의 2.1.0 선언은 안정 버전 3.12.1보다 오래되었습니다. Spring
  AI 2.0.2를 사용하는 Java 예제는 2.1.0보다 오래되었습니다. 이러한 제약 아래의 호환성과 수정에는
  누락된 툴체인이 필요합니다. 테스트되지 않은 주요 버전 업그레이드는 적용하지 않았습니다.
- C# 의 2.4.0 선언은 관찰된 SDK 기준선과 일치하지만, 패키지 복원,
  빌드, 테스트 및 프로토콜 실행은 여전히 **확인되지 않음**.
- 입니다. Inspector 의존성에는 더 오래된 SDK 구성 요소와 사전 릴리스 SDK 구성 요소가 포함됩니다.
  미러 간 차이로 인해 최신 Inspector가 설치되었다고 단정할 수 없습니다.

접근 제한된 부록에는 출처별 버전 고정 색인과 결정 사항이 포함되어 있습니다.
문서에 언급된 내용을 자동으로 강제 적용되는 의존성 상한으로 간주하지 않습니다.

## 사양 적합성

아래 상태는 인용된 <strong>증거에만</strong>, 적용되며 저장소의 모든 항목에
적용되는 것은 아닙니다. 문서가 정확하다는 것과 런타임 적합성은 별개입니다.

<!-- audit:conformance -->

| 요구 사항 | 평가 | 파일/줄 근거 | 조건 |
|---|---|---|---|
| 상태 비저장 코어 및 요청 메타데이터 | 가이드에서는 정확함. 레거시 코드는 여전히 존재 | `01-CoreConcepts/mcp-2026-07-28.md:73` | 최신 Python 검색 검사 7개가 통과했습니다. 테스트한 JS/TS 대상 8개는 여전히 레거시 핸드셰이크를 사용합니다. |
| 검색 및 버전 오류 | 가이드 및 테스트한 최신 하위 집합에서 정확함 | `01-CoreConcepts/mcp-2026-07-28.md:73` | 대상 7개에서 지원되지 않는 버전 요청에 -32022로 응답했습니다. |
| 라우팅 헤더 및 제거된 GET/재개 가능성 | 가이드에서는 정확함. 다른 HTTP 샘플은 확인되지 않음 | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | 인증 HTTP 테스트는 통과했지만 저장소 전체의 HTTP 적합성 검사는 없습니다. |
| MRTR 입력 요청 및 응답 | 잘못된 예제를 수정함 | `01-CoreConcepts/mcp-2026-07-28.md:106` | 예제는 이제 method/params와 객체 스키마를 사용합니다. InputRequiredResult는 MCP 2.3.0 유형에 따라 검증했습니다. |
| 필수 resultType | 설명 추가됨. 테스트한 하위 집합은 정확함 | `01-CoreConcepts/mcp-2026-07-28.md:135` | 관찰된 최신 성공 스모크 응답은 모두 complete를 포함합니다. |
| 제거된 ping 및 로깅/setLevel | 설명 추가됨 | `01-CoreConcepts/mcp-2026-07-28.md:151` | 요청별 로그 수준을 문서화했습니다. 이러한 메서드가 없는지 전체적으로 빠짐없이 테스트하지는 않았습니다. |
| 태스크 및 확장 | 가이드에서 정확함. 학습 가이드 레이블 수정됨 | `01-CoreConcepts/mcp-2026-07-28.md:170` | 실험 단계의 Tasks 통합은 완전히 실행하지 않았습니다. |
| 캐시 필드 및 결정론적 목록 | 불완전한 설명을 수정했습니다. 테스트한 하위 집합에서 확인됨 | `01-CoreConcepts/mcp-2026-07-28.md:144` | 캐시 가능한 최신 스모크 응답을 검사했습니다. 반복된 도구 목록은 각 프로세스 내에서 순서를 유지했습니다. |
| 리소스 누락 오류 -32602 | 가이드에서는 정확함. 런타임 오류 범위는 확인되지 않음 | `01-CoreConcepts/mcp-2026-07-28.md:225` | 모든 서버의 리소스 누락 분기를 실행했다고 주장하지 않습니다. |
| 3.14 샘플링 | 폐기 예정 안내 및 대체 항목이 올바름 | `03-GettingStarted/14-sampling/README.md:4` | 자격 증명이 없으면 공급자 기반 대체 호출은 검증되지 않음. |
| 5.4 루트 | 폐기 예정 안내 및 대체 항목이 올바름 | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | 루트는 접근 제어 수단이 아님을 명시함. |
| 5.6 샘플링 | 폐기 예정 안내 및 대체 항목이 올바름 | `05-AdvancedTopics/mcp-sampling/README.md:4` | 튜닝/공급자 예제가 빠짐없이 실행되지는 않음. |
| 명시적 교차 호출 핸들 | 가이드에 올바르게 반영됨. 권한 부여 관련 설명을 추가함 | `01-CoreConcepts/mcp-2026-07-28.md:93` | 호출자 바인딩, 작업별 권한 부여, 만료 및 취소를 문서화함. |
| 호스트/클라이언트/서버/모델 용어 | 샘플링된 핵심 정의는 올바름. 전역 검토는 검증되지 않음 | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | 호스트는 클라이언트 구성 요소를 생성하며, 모델의 의도만으로 MCP 전송 구현이 성립하는 것은 아님. |

<!-- /audit:conformance -->

7개의 Python 대상은 2026-07-28 검색을 수락하고 지원되지 않는
버전과 함께 `-32022`; 8개의 JavaScript/TypeScript 대상은 대신 레거시를 협상함
동등한 방식도 `tools/list` 요청은 테스트한 각 프로세스 내에서 안정적인 순서를 유지함
이는 인스턴스 간 순서나 모든
적합성 테스트 모음 시나리오를 입증하지 않음.

## 샘플 결과

<strong>통과</strong> 아래 표시는 명시된 검사가 통과했다는 뜻이지, 요청한 모든
엔드투엔드 시나리오가 통과했다는 뜻은 아님. <strong>수정됨</strong> 재현 후 수정한
결함을 나타냄. <strong>실패</strong> 실행한 검사에서 실패했음을 의미함. <strong>차단됨</strong> 필수
검증 범위가 불완전함을 의미함. 루트별 전체 매트릭스는 아래와 같음.

<!-- audit:sample-results -->

| 루트 | 실행한 검사 | 상태 | 조건 |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm 번들 통과 | 차단됨 | 빌드/설치 검사는 통과함. 전체 샘플/통합 검증 범위는 여전히 불완전함 |
| `03-GettingStarted/01-first-server/solution/dotnet` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/01-first-server/solution/java` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/01-first-server/solution/python` | stdio 통과 (2026-07-28) | 차단됨 | stdio 스모크 테스트는 통과했으나 전체 README/클라우드/HTTP 검증은 아님 |
| `03-GettingStarted/01-first-server/solution/rust` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/01-first-server/solution/typescript` | npm 번들 통과; stdio 통과 (2025-11-25) | 차단됨 | stdio 스모크 테스트는 통과했으나 전체 README/클라우드/HTTP 검증은 아님 |
| `03-GettingStarted/02-client` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/02-client/solution/dotnet` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/02-client/solution/java` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/02-client/solution/python` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/02-client/solution/rust` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/02-client/solution/server` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/02-client/solution/typescript` | npm 번들 통과; stdio 통과 (2025-11-25) | 차단됨 | stdio 스모크 테스트는 통과했으나 전체 README/클라우드/HTTP 검증은 아님 |
| `03-GettingStarted/03-llm-client/solution/dotnet` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/03-llm-client/solution/java` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/03-llm-client/solution/python` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/03-llm-client/solution/rust` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm 번들 통과; stdio 통과 (2025-11-25) | 차단됨 | stdio 스모크 테스트는 통과했으나 전체 README/클라우드/HTTP 검증은 아님 |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio 통과 (2026-07-28) | 차단됨 | stdio 스모크 테스트는 통과했으나 전체 README/클라우드/HTTP 검증은 아님 |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm 번들 통과; stdio 통과 (2025-11-25) | 차단됨 | stdio 스모크 테스트는 통과했으나 전체 README/클라우드/HTTP 검증은 아님 |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/06-http-streaming/solution/python` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/10-advanced/code/python` | stdio 통과 (2026-07-28) | 차단됨 | stdio 스모크 테스트는 통과했으나 전체 README/클라우드/HTTP 검증은 아님 |
| `03-GettingStarted/10-advanced/code/typescript` | npm 번들 실패 | 실패 | 빌드는 통과했으나 선언된 테스트는 실패하는 자리표시자임 |
| `03-GettingStarted/11-simple-auth/code/basic/python` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm 번들 통과 | 차단됨 | 빌드/설치 검사는 통과함. 전체 샘플/통합 검증 범위는 여전히 불완전함 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm 번들 통과 | 차단됨 | 빌드/설치 검사는 통과함. 전체 샘플/통합 검증 범위는 여전히 불완전함 |
| `03-GettingStarted/11-simple-auth/solution/python` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm 번들 통과 | 차단됨 | 빌드/설치 검사는 통과함. 전체 샘플/통합 검증 범위는 여전히 불완전함 |
| `03-GettingStarted/14-sampling/code/python` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/14-sampling/solution/python` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm 번들 실패 | 실패 | 빌드는 통과했으나 선언된 테스트는 실패하는 자리표시자임 |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm 번들 실패 | 차단됨 | 필수 미러 아티팩트를 사용할 수 없어 새로 설치할 수 없음 |
| `03-GettingStarted/samples/csharp/src` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/samples/java/calculator` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/samples/javascript` | npm 번들 통과; stdio 통과 (2025-11-25) | 수정됨 | 재현된 stdout 프로토콜 실패를 수정함. 산술 및 0으로 나누기 회귀 테스트 통과 |
| `03-GettingStarted/samples/python` | stdio 통과 (2026-07-28); pytest 테스트 2개 및 직접 프로토콜/함수 검사 통과 | 통과 | 계산기 stdio 검사는 통과했으나 일반 적합성 인증은 아님 |
| `03-GettingStarted/samples/rust` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `03-GettingStarted/samples/typescript` | npm 번들 통과; stdio 통과 (2025-11-25) | 수정됨 | 재현된 stdout 프로토콜 실패를 수정함. 산술 및 0으로 나누기 회귀 테스트 통과 |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `04-PracticalImplementation/samples/java/containerapp` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `04-PracticalImplementation/samples/javascript` | npm 번들 통과; stdio 통과 (2025-11-25) | 차단됨 | stdio 스모크 테스트는 통과했으나 전체 README/클라우드/HTTP 검증은 아님 |
| `04-PracticalImplementation/samples/python` | stdio 통과 (2026-07-28) | 차단됨 | stdio 스모크 테스트는 통과했으나 전체 README/클라우드/HTTP 검증은 아님 |
| `04-PracticalImplementation/samples/typescript` | npm 번들 통과; stdio 통과 (2025-11-25) | 차단됨 | stdio 스모크 테스트는 통과했으나 전체 README/클라우드/HTTP 검증은 아님 |
| `05-AdvancedTopics` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `05-AdvancedTopics/mcp-oauth2-demo` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `05-AdvancedTopics/web-search-mcp` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `08-BestPractices/reliability-sidecars/python` | unittest 사례 6개 통과 | 통과 | 문서화된 로컬 안정성 테스트를 수행함. 호스팅 서비스 통합은 주장하지 않음 |
| `09-CaseStudy/docs-mcp/solution/python` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio 통과 (2026-07-28) | 차단됨 | stdio 스모크 테스트는 통과했으나 전체 README/클라우드/HTTP 검증은 아님 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm 번들 통과 | 차단됨 | 빌드/설치 검사는 통과함. 전체 샘플/통합 검증 범위는 여전히 불완전함 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio 차단됨 (2026-07-28) | 차단됨 | 검색/모의 날씨 검사는 통과함. 외부 Git 및 VS Code 도구는 의도적으로 호출하지 않음 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm 번들 통과 | 차단됨 | 빌드/설치 검사는 통과함. 전체 샘플/통합 검증 범위는 여전히 불완전함 |
| `11-MCPServerHandsOnLabs/00-Introduction` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `11-MCPServerHandsOnLabs/01-Architecture` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `11-MCPServerHandsOnLabs/02-Security` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `11-MCPServerHandsOnLabs/03-Setup` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `11-MCPServerHandsOnLabs/04-Database` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | 런타임 미검증, 정적 목록만 확인 | 차단됨 | 필수적인 README만으로 하는 깨끗한 설정, 런타임/도구 호출 또는 통합을 완전히 시험하지 않음 |
| `11-MCPServerHandsOnLabs/06-Tools` | 검증되지 않은 런타임; 정적 인벤토리만 수행 | 차단됨 | 필수적인 README만 사용한 클린 설정, 런타임/도구 호출 또는 통합을 완전히 실행하지 못함 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | 검증되지 않은 런타임; 정적 인벤토리만 수행 | 차단됨 | 필수적인 README만 사용한 클린 설정, 런타임/도구 호출 또는 통합을 완전히 실행하지 못함 |
| `11-MCPServerHandsOnLabs/08-Testing` | 검증되지 않은 런타임; 정적 인벤토리만 수행 | 차단됨 | 필수적인 README만 사용한 클린 설정, 런타임/도구 호출 또는 통합을 완전히 실행하지 못함 |
| `11-MCPServerHandsOnLabs/09-VS-Code` | 검증되지 않은 런타임; 정적 인벤토리만 수행 | 차단됨 | 필수적인 README만 사용한 클린 설정, 런타임/도구 호출 또는 통합을 완전히 실행하지 못함 |
| `11-MCPServerHandsOnLabs/10-Deployment` | 검증되지 않은 런타임; 정적 인벤토리만 수행 | 차단됨 | 필수적인 README만 사용한 클린 설정, 런타임/도구 호출 또는 통합을 완전히 실행하지 못함 |
| `11-MCPServerHandsOnLabs/11-Monitoring` | 검증되지 않은 런타임; 정적 인벤토리만 수행 | 차단됨 | 필수적인 README만 사용한 클린 설정, 런타임/도구 호출 또는 통합을 완전히 실행하지 못함 |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | 검증되지 않은 런타임; 정적 인벤토리만 수행 | 차단됨 | 필수적인 README만 사용한 클린 설정, 런타임/도구 호출 또는 통합을 완전히 실행하지 못함 |

<!-- /audit:sample-results -->

### 명령 및 관찰된 출력

| 검사 항목 | 명령 | 관찰된 증거 |
|---|---|---|
| npm 프로젝트 검사 | 17개 프로젝트 각각에서: `npm ci --ignore-scripts --no-audit --no-fund`선언된 빌드, 있는 경우 선언된 테스트 | 명령 묶음 14개 통과, 3개 실패. 대부분의 프로젝트에는 테스트가 없습니다. 수명 주기 스크립트는 의도적으로 비활성화했으므로 README 설정 절차를 모두 그대로 실행한 것은 아닙니다. |
| 계산기 회귀 테스트 | JavaScript `npm test`; TypeScript `npm test` 빌드한 다음 공유 테스트 실행 | 둘 다 통과했습니다. 수정 전에는 stdout 시작 메시지로 인해 JSON 파싱이 실패했습니다. 네 가지 산술 도구와 0으로 나누기를 검사합니다. |
| TypeScript 인증 | `npm run build` 및 `npm test` | 빌드와 테스트 12개가 통과했습니다. 외부 인증 제공자 로그인을 실행하지는 않았습니다. |
| Python 계산기 | `python -m pytest -q`; 기존 `test_calculator.py` | pytest 테스트 2개 및 직접 프로토콜/기능 검사가 통과했습니다. |
| 신뢰성 사이드카 | `python -m unittest discover` 예제 디렉터리에서 | 실패 후/재시작/동시성 사례를 포함해 테스트 6개가 통과했습니다. |
| Stdio 프로토콜 스모크 테스트 | 세션별로 `smoke-stdio.py` 각 서버를 시작하고 JSON-RPC를 전송 | PASS 14개, BLOCKED 1개. 검색 또는 기존 초기화, 도구 목록 반복 조회, 검토된 안전한 도구 호출, 노출된 리소스/템플릿과 프롬프트를 실행했습니다. 필수 최신 `resultType` 및 캐시 필드를 확인했습니다. |
| Python 구문 | 추적 대상인 모든 영어 Python 파일을 파싱 `ast.parse` | 파일 39개를 파싱했습니다. 이것만으로 런타임 정확성이 입증되지는 않습니다. |
| 실습 환경 잠금 파일 복원 | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | 최종 표준 잠금 파일 두 개를 모두 복원했습니다. 각각 패키지 38개입니다. 스모크 검사는 이 정확한 실습 환경에서 수행했습니다. |

고급 TypeScript 프로젝트와 MCP Apps my-app 프로젝트는 빌드되지만, 선언된
테스트 스크립트는 실패하는 자리표시자입니다. basic-host는 설정된 미러에서 필수 아티팩트에 대해 404를 반환하므로
클린 설치를 완료할 수 없습니다.
이러한 실패를 조용히 제거하거나 샘플을 완전히 테스트했다고 표현하지 마세요.

격리된 감사 도구 환경에서 Node 24.23.0과 Python 3.13.14를 사용했습니다. 호스트에는
.NET 런타임이 있었지만 .NET SDK는 없었으며, Java/Maven 또는 Rust/Cargo 도구 체인도 없었습니다.
해당 빌드, 테스트, 네이티브 스캐너 및 실시간 프로토콜 검사는 **검증되지 않았습니다**.
공유 머신의 전역 런타임은 변경하지 않았습니다.

클라우드 연동 코드, 모델 사용 중단/배포 가용성, Azure
구성, 실시간 OAuth 제공자 흐름, 데이터베이스 RLS 격리, VS Code
상호작용 및 인증 테스트 범위 밖의 HTTP 동작은 여전히 **검증되지 않았습니다**.
자격 증명은 제공되지 않았습니다. 배포 별칭이
표준 모델 ID라고 가정해서는 안 됩니다. 모든 README 코드 조각을 컴파일하거나 구현과 대조한 것은 아니며, 모든 실습에 누락된 스모크 테스트를 추가하지도 않았습니다.
누락된 스모크 테스트를 모든 실습에 추가하지도 않았습니다.

## 보안 조사 결과

### 콘텐츠 검토

기존 [소스 보안 가이드](./02-Security/mcp-security-best-practices.md)
에는 이미 토큰 대상 검증, 전달 금지, 호출자에 바인딩된 핸들,
최소 권한, 입력 경계, 도구 정의 변경 및 프록시 동의가 다뤄져 있습니다.
해당 [인증 샘플](./02-Security/samples/cimd-dcr-auth/README.md) 은 다음을 구분합니다:
리소스 서버 검증과 클라이언트/인증 서버의 책임을 구분하고,
CIMD를 우선하며 PKCE와 SSRF 통제를 문서화하고 JWT 및
범위 테스트를 실행했습니다. 이 관찰 내용이 모든 보안 코드 조각에 대한 전체 검토를 의미하지는 않습니다.

<!-- audit:security-coverage -->

| 주제 | 평가 | 파일/줄 증거 |
|---|---|---|
| OAuth 2.1 / PKCE | 인증 설정에 있음; 실시간 제공자 흐름은 검증되지 않음 | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| 보호된 리소스 메타데이터 및 리소스 지시자 | 인증 안내에 있음; 제공자 간 상호 운용성은 검증되지 않음 | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| 대상 검증 / 전달 금지 | 있음; JWT/범위 테스트가 인증 샘플에서 통과 | `02-Security/mcp-security-best-practices.md:42` |
| RFC 9207 발급자 검증 | 조건부 발급자 누락 규칙을 수정함; 클라이언트 브라우저 흐름은 검증되지 않음 | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD 우선 / DCR 사용 중단 | 있음; 메커니즘 분류 테스트 완료 | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| 혼란스러운 대리인 | 있음; 전체 프록시 구현은 검증되지 않음 | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | 인증 서버의 책임으로 문서화됨; 구현 범위는 검증되지 않음 | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| 세션 및 핸들 탈취 | 핸들에 대해 있음; 유지된 모든 레거시 세션은 검증되지 않음 | `02-Security/mcp-security-best-practices.md:56` |
| 프롬프트 인젝션, 포이즈닝 및 러그 풀 | 경계/메타데이터 변경 통제가 있음; 효과는 검증되지 않음 | `02-Security/mcp-security-best-practices.md:76` |
| 최소 권한 및 입력 검증 | 있음; 내장된 모든 예제가 이를 적용한다는 증거는 아님 | `02-Security/mcp-security-best-practices.md:83` |
| 루프백 / Origin / DNS 리바인딩 | 모든 HTTP 예제에 대해 검증되지 않음 | `03-GettingStarted/11-simple-auth/README.md:235` |
| 비밀 정보 처리 및 토큰/PII 로깅 | 스캐너 검사 범위 일부; 기록 이력 및 모든 로깅 경로는 검증되지 않음 | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID 및 데이터베이스 RLS | 선택된 텍스트를 검사함; 테넌트 격리 및 실시간 ID 흐름은 검증되지 않음 | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

수정된 설명 텍스트에서는 조건부 발급자 누락 시`iss` 거부,
무결성 보호 MRTR 상태 및 모든 핸들 작업에 대한 권한 부여를 설명합니다.
데이터베이스, 고급 OAuth, Entra ID 및 기타 대규모 내장 예제는
여전히 런타임 검증과 줄 단위 의미 검토가 필요합니다. 다음 모두가
안전하다고 주장하지 않습니다: 권한 부여, 셸, SQL, 파일 경로, Origin, 토큰 로깅 또는 PII 처리
는 안전하다고 주장하지 않습니다.

### 코드 검토 범위

이 환경에서 사용할 수 있는 보안 검토 도우미는 변경된 파일만 허용했고, 초기 diff가 비어 있어 기준선 검토를 거부했습니다. 따라서
해당 도우미의 빈 diff 응답은
기준선 취약점 평가가 <strong>아닙니다</strong> 라는 의미입니다.
여기서는 독립적으로 확인된 새로운 기준선 소스 취약점을 주장하지 않습니다.

| # | 심각도 | 파일 | 줄 | 취약점 | 신뢰도 |
|---|----------|------|-------|---------------|------------|

비어 있는 표는 **기준선 검토가 불완전함을 기록하며,**, 저장소에 위험이 없다는 뜻은 아닙니다.
알려진 종속성 경고는 제한된 Alert Register에 모두 열거되어 있습니다.
잠재적으로 민감한 소스 관련 조사 결과는 공개 이슈가 아니라 MSRC 절차를 따라야 합니다.

### 종속성 및 비밀 정보 스캐너

| 스캐너 | 결과 | 검사 범위의 한계 |
|---|---|---|
| `npm audit --package-lock-only --json` | npm 매니페스트 17개 모두를 대상으로 시도했으나, 설정된 감사 서비스에서 HTTP 429가 발생해 대부분 차단됨 | 이후 성공한 인증 프로젝트 감사에서도 해결되지 않은 알려진 권고가 보고되었습니다. 레지스트리에 직접 접속할 때 TLS 오류가 발생했습니다. 실패했다고 취약점이 없다는 뜻은 아닙니다. 새 권고 검사 여부는 검증되지 않았습니다. |
| `pip-audit` | 검토한 Python 매니페스트 5개의 모든/해결 대상에 알려진 취약점 없음 | 계산기 환경, 고급 요구 사항, 제약이 있는 사례 연구 요구 사항, 정확히 고정된 두 실습 환경. 도구 환경에서 처음에 오래된 pip를 격리 환경 내에서 업그레이드하고 다시 감사했습니다. 식별된 항목에 대해 새로 해결했거나 정확한 환경을 검사한 것이며, 과거의 모든 잠금 파일을 스캔한 것은 아닙니다. |
| NuGet 네이티브 스캔 | **검증되지 않음** | `dotnet list package --vulnerable --include-transitive` 필요한 SDK가 없습니다. |
| OWASP dependency-check | **검증되지 않음** | Java/Maven 도구가 없습니다. |
| `cargo audit` | **검증되지 않음** | Rust/Cargo 도구가 없습니다. Rust 경고 4개는 계속 문서화되어 있습니다. |
| `govulncheck` | 해당 없음 | Go 매니페스트가 감지되지 않았습니다. |
| Gitleaks 8.30.1 | 작업 트리에서 편집된 후보 3개 | 비공개 분류 결과, 비밀 정보가 아닌 셸 치환 1개와 만료된 문서용 JWT 2개가 확인되었습니다. 서명의 유효성과 해당 토큰의 현재 수락 여부는 검증되지 않았으며, 실제 사용 중인 자격 증명으로 확인된 항목은 없습니다. 생성된 번역, 종속성 및 빌드는 제외했습니다. Git 기록은 스캔하지 않았습니다. |

완료된 보충 스캔에서 실시간 레지스터 이외에 확인된 새 애플리케이션 권고는 없었습니다.
네이티브 스캔이 불완전하므로 GitHub가 모든 문제를 찾았다는 증거는 아닙니다. 후보 항목이 실제 자격 증명이라면
유출된 것으로 간주하세요. 소유자는 즉시 교체하고 기록
재작성 여부를 결정해야 합니다. 토큰 값을 이슈, PR 또는 이 보고서에 복사하지 마세요.
토큰 값을 이슈, PR 또는 이 보고서에 복사하지 마세요.

### 저장소 보안 설정

설정은 검사만 했으며 변경하지 않았습니다.

| 설정 | 관찰 내용 | 권장 조치 |
|---|---|---|
| Dependabot 알림 | 실시간 알림 185개에 대한 읽기 권한 작동; 설정 엔드포인트는 HTTP 404 | 관리자가 설정을 확인하고 병합 후 재계산을 허용해야 합니다. |
| 보안 업데이트 | **검증되지 않음: HTTP 404** | 관리자 확인이 필요합니다. 열려 있는 Dependabot PR이 없다고 해서 업데이트가 비활성화된 증거는 아닙니다. |
| 버전 업데이트 | 추적 중인 `.github/dependabot.yml` 또는 `.yaml` 발견된 항목 없음 | 관리자 검토 후 모든 매니페스트 디렉터리와 생태계에 대한 검사를 추가하세요. |
| CodeQL 기본 설정/언어 | **검증되지 않음: HTTP 403**, 관리자 권한이 필요함; 추적 중인 CodeQL 워크플로가 발견되지 않음 | 현재 설정과 사용 언어에 대한 검사 범위를 확인하세요. |
| 비밀 정보 스캔/푸시 보호 | **검증되지 않음**: 알림 엔드포인트 404, 응답에 저장소 보안 설정 없음 | 관리자는 기능이 비활성화된 것인지 접근 권한이 부족한 것인지 구분해야 합니다. |
| 비공개 취약점 보고 | API에서 명시적으로 반환함 `enabled: false` | 관리자와 정책을 확인하세요. 문서에 기재된 보고 경로는 MSRC입니다. 승인 없이 경쟁 보고 경로를 활성화하지 마세요. |

## 문서 관련 문제

링크 검사기에서 파싱한 **영문 Markdown 파일 158개에서**, 확인된 **로컬 링크
개와<strong> 외부 대상 </strong>개입니다.** 새 보고서 작성 전 기준입니다.
기존 로컬 경로 583개와 경로 누락 사례 16개를 발견했습니다. 외부 링크는
530개 연결 가능, HTTP 404 응답 34개,/GET으로 확인한 410 후보,
검증되지 않은 HTTP 응답 27개, 네트워크 오류 9개, 건너뛴 예제/로컬 URL 1개였습니다.
인증이 필요하거나 문맥에 따라 달라지는 404는 리소스가 폐기되었다는 뜻이 아닐 수 있습니다.

<!-- audit:links -->

| 출처 | 대상 | 조사 결과 |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | 경로 누락 (4회 발생) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | 경로 누락 (2회 발생) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | 경로 누락 (2회 발생) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | 경로 누락 (4회 발생) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | 경로 누락 (2회 발생) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | 경로 누락 (2회 발생) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 404; 대체 경로 검증되지 않음 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 404; 대체 경로 검증되지 않음 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 404; 대체 경로 검증되지 않음 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 404; 대체 경로 검증되지 않음 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 404; 대체 경로 검증되지 않음 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 404; 대체 경로 검증되지 않음 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 404; 대체 경로 검증되지 않음 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 404; 대체 경로 검증되지 않음 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 404; 대체 경로 검증되지 않음 |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 404; 대체 경로 검증되지 않음 |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 404; 대체 경로 검증되지 않음 |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 404; 대체 경로 검증되지 않음 |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 404; 대체 경로 검증되지 않음 |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 404; 대체 경로 검증되지 않음 |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; 대체 항목 검증되지 않음 |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; 대체 항목 검증되지 않음 |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; 대체 항목 검증되지 않음 |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; 대체 항목 검증되지 않음 |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; 대체 항목 검증되지 않음 |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; 대체 항목 검증되지 않음 |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; 대체 항목 검증되지 않음 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; 대체 항목 검증되지 않음 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; 대체 항목 검증되지 않음 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; 대체 항목 검증되지 않음 |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; 대체 항목 검증되지 않음 |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; 대체 항목 검증되지 않음 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; 대체 항목 검증되지 않음 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; 대체 항목 검증되지 않음 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; 대체 항목 검증되지 않음 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; 대체 항목 검증되지 않음 |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; 대체 항목 검증되지 않음 |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; 대체 항목 검증되지 않음 |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; 대체 항목 검증되지 않음 |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; 대체 항목 검증되지 않음 |

<!-- /audit:links -->

원시 HTML 링크, 제목 앵커, 동적으로 생성된 URL, 그리고 다음 내부의 URL
펜스 코드 예제는 빠짐없이 확인하지 않았습니다. 제한된 증거 자료에는
모든 URL/원본 매핑이 포함되어 있습니다. 단순히 검사를 통과시키기 위해 대체 URL을
추측하지 않았습니다.

최상위 README와 학습 안내서는 이제 이 감사를 링크하고, 레거시
예제와 현재 SDK 이용 가능 여부를 구분합니다. 변경 기록에는 이러한 수정 사항이 기록되어 있습니다.
두 계산기 README에는 실제 레거시 프로토콜, 테스트 및
stderr 요구 사항이 설명되어 있습니다. 다른 스니펫과 전체 커리큘럼 표는
변경된 모든 종속 항목과 대조해 빠짐없이 확인하지 않았습니다.

PR #1279에서는 첫 서버, 클라이언트 및 LLM 클라이언트 TypeScript README의
최소 요구 버전을 Node.js 20으로 올립니다. 이는 Node.js 18 호환성을 약속하는 대신
잠금된 Hono 어댑터에 맞춘 것입니다. 해당 프로젝트의 모든 잠금된 Node 엔진 버전 범위는
20.0.0을 허용합니다. 이는 메타데이터 확인이며 Node.js 20에서 실행한 결과가 아닙니다.

## 우선순위가 지정된 개선 조치

| 우선순위 | 조치 | 담당 모듈/역할 | 작업량 |
|---|---|---|---|
| 긴급 | 범위가 지정된 PR 세 건을 검토하고 병합한 뒤 알림을 다시 조회합니다. 자동으로 종료된다고 가정하지 마세요. | 모듈 02, 03, 10 유지관리자 | M |
| 긴급 | 남은 권고 그룹을 해결하고 영향을 받는 모든 경로를 검증합니다. 차단 요인은 제한된 등록부에 있습니다. | 모듈 03, 04, 10 및 Rust 예제 유지관리자 | L |
| 높음 | 비밀 정보 후보와 접근할 수 없는 비밀 정보 스캔 알림을 비공개로 분류합니다. 실제 자격 증명이 확인된 경우에만 교체합니다. | 저장소 보안 담당자, 자격 증명 소유자 | M |
| 높음 | 기준 소스 보안 검토, 네이티브 생태계 스캔, HTTP 확인, 클라우드/데이터베이스 확인, README만 사용하는 클린 설치를 완료합니다. | 모든 예제 담당자 | L |
| 높음 | 프로토콜 수준 회귀 테스트를 통해 레거시 SDK 예제를 이전합니다. 검증이 끝날 때까지 명시적인 레거시 표시를 유지합니다. | 모듈 03, 04, 09, 10 | L |
| 보통 | 실패하는 대체 테스트를 교체하고 누락된 스모크 테스트를 추가합니다. 샘플별 실행 증거를 완성합니다. | 모듈 03 및 나머지 실습 | L |
| 보통 | 정당한 사유에 따른 알림 해제를 하기 전에 오래된 알림 세 건을 기본 브랜치 종속성 그래프와 대조합니다. | 저장소 보안 관리자 | S |
| 보통 | 보안 설정을 확인하고 유지관리자 검토를 거쳐 버전 업데이트 적용 범위를 추가합니다. | 저장소 관리자 | M |
| 낮음 | 확인된 로컬 링크를 수정하고 외부 404 후보에 대한 대체 링크를 검증합니다. | 모듈 02~12 및 최상위 탐색 | M |
| 낮음 | 승인된 영어 원본 변경 사항이 병합된 뒤 번역을 다시 생성합니다. | 번역 자동화 담당자 | S |

## 사람의 판단이 필요한 사항

- 해결되지 않은 알림 그룹과 미완료 샘플 실행에 책임을 질 담당자를 지정합니다.
  이 보고서에는 담당자 역할만 기재되어 있으며, 실명 담당자를 지정한 것은 아닙니다.
- 레거시 강의를 유지할지, 완전히 검증된 SDK 이전을 위한 예산을 확보할지 결정합니다.
- 접근할 수 없는 패치된 아티팩트에 대한 접근을 복구하거나, 호환성 검토 후 지원되는
  대체 항목을 선택합니다. 인증서 검사를 우회하지 마세요.
- 제한된 적용 가능성
  증거를 검토한 뒤에만 알림 해제를 결정합니다. 이 작업에서는 해제하지 않았습니다.
- 비밀 정보 후보가 실제 정보라면 이를 교체하고 기록을 다시 작성해야 하는지
  결정합니다. 자격 증명 교체나 기록을 파괴하는 작업은 시도하지 않았습니다.
- 관리자에게 접근할 수 없는 스캐너 설정을 확인하고
  MSRC 정책에 따라 비공개 보고 기능을 비활성화한 것이 의도된 것인지 결정하도록 합니다.
- 승인된 클라우드/데이터베이스 테스트 환경과 자격 증명을
  남은 실시간 검증을 위해 보안 채널을 통해 제공합니다.

## 증거 및 결론

감사 세션에는 타임스탬프가 기록된 알림 내보내기 전후 결과,/API 오류,
공식 릴리스 메타데이터, 인벤토리 및 고정 버전 JSON, npm 명령 로그,
`pip-audit` 출력, 정확한 stdin/stdout 요청 검사 결과, 링크 검사 결과, 그리고
편집된 Gitleaks 보고서가 보존되어 있습니다. 제한된 보조 자료에는 자격 증명이나 원시 인증 보안 기록을 커밋하지 않고
이 아티팩트에 대한 참조가 포함되어 있습니다.

**최신 MCP 사양 기준으로 최신 상태인가: 부분적으로 그렇습니다. 모든 샘플이 작동하는가:
확인되지 않았습니다. 안전한가: 확인되지 않았습니다.** 기준선은 최신 상태이며
구체적인 교육 및 계산기 결함은 수정되었지만, 관찰된 서버 8대는 여전히
레거시 프로토콜을 사용하고 상당한 실행/보안 범위가
검증되지 않았습니다. 마지막 실시간 조회에서도 열린 Dependabot 알림은 **185건입니다:
긴급 21건, 높음 45건, 보통 97건, 낮음 22건**. 새로 생성된 PR 세 건은 원래 알림 인스턴스 149건을 로컬에서 보고된 범위 밖으로 이동시킵니다.
다른 실시간 알림 세 건은 감사된 main에서 이미 해결된 상태였으며, 33건은 여전히 영향을 받거나
로컬에서 수정되지 않았습니다.
비밀 정보 스캔 건수는 0이 아니라 알 수 없습니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->