# 변경 기록: MCP 입문 커리큘럼

이 문서는 Model Context Protocol에 적용된 모든 주요 변경 사항을 기록합니다 (MCP) 입문 커리큘럼의 변경 사항은 역시간순으로 기록됩니다 (최신 변경 사항부터).

## 2026년 12월 10일

### 도구, 모델 예제 및 종속성 새로 고침

- 선택 사항인 [로컬 코드 조회 실습](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  일회용 저장소와 Python stdio 클라이언트 및 서버를 사용하도록 추가했습니다. 이 실습에서는
  프로세스 권한, 로컬 캐시 및 모델 데이터 노출을 설명합니다.
- 최신 Inspector 안내 및 실행 가능한 명령을 패치된
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  으로 업데이트했습니다. 이전 2.17.0 릴리스는
  [업스트림 권고](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  의 영향을 받습니다. 과거 검증 기록에는 테스트 당시 사용된 버전이 그대로 유지됩니다.
- Foundry Toolbox 구성의 더 이상 사용되지 않는 모델 예제를
  및 [직접 생성 강의에서](./05-AdvancedTopics/mcp-sampling/README.md)
  로 교체했습니다 `gpt-5.6-sol`. 생성 샘플은 temperature 대신 Responses API의 reasoning
  effort를 사용하고 출력 토큰 제한을 설명합니다.
- 영향을 받는 샘플의 OpenAI, httpx2 및 Azure Identity 종속성을 업데이트했습니다.
  모듈 10은 이제 잠금 파일의 일관성을 확인하고 고정된 `uv` 및
  해시 검증 `pip` 설치를 CI에서 검증합니다.
- 모듈 11의 `httpx2` 을 `2.17.1`로 고정했습니다. 문서화된
  Python 3.13 런타임과 호환되며 비동기 Azure Identity에 필요한 `aiohttp`도 추가했습니다.
- 다음 항목을 수정했습니다. [C# 클라이언트 강의의](./03-GettingStarted/02-client/README.md)
  공식 프롬프트 및 리소스 예제 링크를 수정했습니다.

## 2026년 12월 5일

### 공개 준비 상태 검토 결과 반영

- 변경 불가능한 `cross-spawn` 재정의를 업스트림 7.1.1 릴리스로 업데이트하고
  커밋을 반영했으며, 영향을 받는 npm 잠금 파일을 새로 고쳤습니다.
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  이는 새로 공개된 권고에 대한 이전 7.1.0 완화 조치를 대체합니다.
  날짜가 기록된 마이그레이션 기록은 변경되지 않았습니다.
- 공급자 요청을 전달하기 전에 승인되지 않은 baggage 속성을 제거하고
  로컬 토큰 엔드포인트 모두에서 클라이언트 인증 방식이 여러 개일 경우 거부하도록 했습니다.
  Python 및 TypeScript 회귀 테스트가 수정 사항을 검증합니다.
- Microsoft 보안 보고 템플릿을 새로 고치고 로컬
  환경 변형, 중첩된 빌드 출력 및 pytest 캐시를 무시하도록 했으며
  환경 템플릿은 유지했습니다.
- 생성된 MCP Apps 파일 3개를 소스 관리에서 제거했습니다. 샘플의
  안내에서는 시작 전에 UI 번들을 빌드하도록 합니다. 깨끗한 빌드와
  SDK 기반 리소스 테스트가 필요한 출력물을 다시 생성합니다.
- 최신 적합성 요약을 수정하고 README의 샘플 CI
  증거를 최신 37/37 메인 브랜치 실행으로 새로 고쳤으며, 잘못된 Watch
  및 Star 배지 대상 링크 두 개를 교체했습니다. 이전의 날짜가 기록된 감사 결과는 변경되지 않았습니다.

### 클라이언트/서버 적합성 게이트 완료

- 실패 기준선 없이 업스트림 필수 클라이언트 시나리오 32개 전체를 실행하는 루프백 전용 Python SDK 드라이버를 추가하고 시나리오별 와이어 기록을 유지했습니다.
  누락된 메타데이터 검사를 정확히 통과하지 못해야 하는 부정 테스트 클라이언트를 추가했습니다.
- 실행기 테스트는 증거 누락, 예상치 못한 통과 및 무관한 실패를 거부합니다.
  표준 Python 게이트웨이가 구독 응답을 버퍼링하는 문제를 수정하고
- 복제본 ID 메타데이터를 추가했습니다. 이제 네 가지 검사가 통과하여 기준선이
  34개에서 30개로 줄었습니다. 남은 차이는 명시되어 있으며 완전한 적합성을 주장하지 않습니다.
  이후 루프백 Origin 수정으로 기준선은 29개 검사로 줄었고,
- 각 검사는
  로 표시됩니다. 별도의 참조 `not implemented in lesson scope`픽스처는 기준선 없이 필수 서버 시나리오 37개 중 37개를 통과합니다.
  37/해당 결과가 바스켓 강의 샘플의 적합성을 인증하지는 않습니다.
  업데이트했습니다.
- 게이트 문서 [를 업데이트하고](./.github/conformance/README.md)강의, 기능 매트릭스 및 구현 보고서를 테스트했습니다. 이는
  이전의 서버 전용 게이트 주장을 대체합니다.
  과거 결과는 Git 기록에 유지됩니다.

### 날짜가 기록된 원격 상호 운용성 증거 유지

- 다음을 추가했습니다. [Microsoft Learn 와이어 관찰 기록](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  거부된 7월 검색 프로브와 별도로 명시된 레거시 연결을 추가했습니다.
  이 연결은 2025-06-18을 협상하고 도구 목록을 확인했습니다. 도구 호출이나 자격 증명은 없습니다.
- 선택적으로 활성화할 수 있는 관찰기와 오프라인 테스트 5개를 추가했습니다. 테스트는 자동 강등을 거부하고
  권한 부여 실패를 구분하며 레거시 카탈로그를
  7월 증거로 설명하지 못하게 합니다. 샘플 CI는 캡처가 변경될 때 이 테스트도 다시 실행합니다.
- 기능 매트릭스와 구현 보고서를 업데이트하면서
  Foundry 호스팅 엔드포인트의 주의 사항과 12월 3일 관찰 기록은 유지했습니다.

## 2026년 12월 4일

### 의사 결정 요약의 프로덕션 준비 미비점 해결

- 각각 로컬 픽스처와 부정 테스트를 포함한 실습을 추가했습니다.
  - [Durable Tasks](./05-AdvancedTopics/mcp-tasks/README.md): 선택적 사용,
    영구 저장된 핸들, `tasks/update` 입력, 취소 의도, 그리고
    권한이 거부되는 다른 호출자.
  - [게이트웨이 정책](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    라우팅 및 `Mcp-Param-*` 본문과 대조한 헤더 확인, 범위 상향 요청,
    W3C 추적 컨텍스트.
  - [엔터프라이즈 인증 선택 과정](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    사용자 위임, 클라이언트 자격 증명 및 EMA ID-JAG 교환을 포함하며,
    서로 다른 대상이 세 개 있습니다.
  - [검색은 신뢰가 아니다](./06-CommunityContributions/discover-vs-trust/README.md):
    로컬 `server.json` 검증, 단계별로 표시한 Beta 확장 기능, 그리고
    신뢰할 수 있는 스킬과 변경된 스킬을 비교하는 Skills 선택 과정.
  - [11월 피어 마이그레이션](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    이전 및 새 추적, 자동 강등 시 실패, 언어별 마이그레이션 카드
    를 추가했습니다. Python, TypeScript, C#, Rust 및 Java 솔루션은 자체 SDK를 사용해 동일한 고정 피어를 실행하며, 각각 권한
    오류가 이전 리비전을 선택하지 않는다는 점을 입증합니다.
    실제 복제본 두 개
  - [및](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    도구 설계 [기존 강의를 확장했습니다.](./08-BestPractices/tool-design/README.md).
- 3.18에 URL 모드 동의 흐름을 추가했습니다.
  - 3.19에 애플리케이션 수준 중복 제거와 와이어 기록 기능을 추가했습니다.
  - 5.4는 이제 명시적 인수, 리소스 URI 및 권한 부여를 우선적으로 다룹니다.
  - 5.6의 제목을 "모델 직접 호출"로 변경했습니다.
  - 3.2 및 3.13의 수명 주기 문장에서 모든 경우에 최초 요청이라고 단정하는 표현을 제거했습니다.
  - 상태 비저장 코어 강의를 Java로, 다중 왕복 강의를 Java로 포팅했습니다. 이제 다섯 언어 모두 샘플 CI에서
    공유 와이어 트랜스크립트 하나를 재생합니다.
- 상태 비저장 코어 강의를 Java 및 Rust로, 다중 왕복 강의를 Java로 포팅했습니다. 이제 다섯 언어 모두 샘플 CI에서
  공유 와이어 트랜스크립트 하나를 재생합니다.
  TypeScript SDK 2.4.0의
- 이 첫 번째 최신 요청 이후 프로토콜 버전 확인을 중단한다는 점을 발견했습니다. `serveStdio` TypeScript 상태 비저장 코어 샘플에 요청마다 실행되는 표시된 확인을 추가하여
  를 반환하도록 했으며
  TypeScript 마이그레이션 카드 `-32022`에서 그 이유를 설명합니다.
  [TypeScript 마이그레이션 카드](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  에서 그 이유를 설명합니다.
- C# 샘플과 테스트를 `ModelContextProtocol` 2.4.0에서 2.4.1로 업데이트했습니다.
- 다음 버전에 고정된 업스트림 적합성 워크플로를 추가했습니다.
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. 이 워크플로는 강의 3.17
  서버를 알려진 실패의 기록된 기준선과 대조해 실행하고, 픽스처
  서버가 모든 필수 시나리오를 통과하도록 요구하며, 의도적으로 손상시킨
  서버가 버전 검사를 통과하지 못하도록 요구합니다.
- 다음을 업데이트했습니다. `AGENTS.md`: 00–12 범위, 날짜가 표시된 SDK 매트릭스, Inspector, 패키지 복원 및 적합성 결과 간의
  차이를 명확히 했습니다.
- 다음의 TypeScript 포팅을 추가했습니다.
  [캐싱 실습](./04-PracticalImplementation/caching/typescript/README.md),
  및 [게이트웨이 정책 실습](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  그리고 다음의 핵심 계약을 추가했습니다.
  [엔터프라이즈 인증 선택 과정](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  각 항목은 샘플 CI에서 실행됩니다.
- 캡처된 추적 기록을 다음에 추가했습니다. [실시간 스트리밍](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  및 [신뢰성 보조 자료](./08-BestPractices/reliability-sidecars/README.md):
  "나중에 다시 요청", "카탈로그가 변경되면 알려줘", "이 요청이 어떻게 진행되고 있는지 알려줘"를 나란히 보여 주며, 각각 실패 추적 하나를 포함합니다.
  각각 실패 추적 하나를 포함합니다.
- 다음을 추가했습니다. [기능 매트릭스](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  각 언어 셀에 대해 증거나 UNVERIFIED 사유를 명시합니다.

### 구독 및 캐싱 실습 추가

- 다음을 추가했습니다. [강의 3.19](./03-GettingStarted/19-subscriptions/README.md) 에서
  Python: 리소스 필터가 있는 스트림, `subscriptions/listen` 확인된 필터와 구독 ID,
  정상적인 서버 종료 시 캐시 제거, 그리고 놓친 `ResourceUpdated`,
  이벤트는 재생되지 않으므로 다시 가져오기를 수행하며 다시 수신 대기합니다. CI에서는 갑작스러운 전송
  EOF, 새 연결, 오래된 캐시 조정 및 복구 후 업데이트를 포함한 SDK 테스트 8개를 실행합니다.
  캐싱 실습
- 을 [모듈 4에 추가했습니다.](./04-PracticalImplementation/caching/README.md) 모듈 4:
  및 `ttlMs` 힌트, `cacheScope` 캐시 `use`/`refresh`/`bypass` 모드, 오래된 커서 제거 및 분할된 공유 저장소를 다룹니다. 비공개 캐시
  파티션에는 사용자 ID뿐 아니라 검증된 자격 증명과 유효 권한 부여
  컨텍스트도 포함됩니다. 회귀 테스트는 동일한 주체에 대해 범위 축소, 토큰 교체,
  정책 변경 및 테넌트 변경을 다룹니다.
  Inspector 메시지 로그를 수정했습니다.
- 필수 핸드셰이크가 아니라 검색을 우선하는 예제입니다. (필수 핸드셰이크
  , 클라이언트 강의의)및 검색 관련 설명, `ping` 보안 강의의
  요구 사항 및 OAuth 강화 항목, 그리고 `_meta` 2026-07-28 가이드의 구독 복구 설명과 확장 단계도 수정했습니다.
  모범 사례에 이제 Tasks 확장의
  결과 유형을 나열합니다. `task` 새 게이트웨이에서 청크 분할 요청 전달

### 들어오는 transfer-encoding 헤더를 제거한 후 버퍼링된 본문을 전달하여 강의 3.17의 TypeScript 게이트웨이가 유효한 청크 분할

- 요청에 HTTP 500을 반환하던 문제를 수정했습니다. 이제 교차 복제본 테스트는 테스트 기록기 없이
  각 언어의 게이트웨이를 통해 청크 분할 요청을 직접 전송합니다.
  새 샘플의 프로세스 실행 종속성 패치
  새 TypeScript 샘플 두 개의 전이적

### 종속성을 검증된 업스트림 7.1.0 릴리스

- 커밋으로 고정하여 기존 샘플과 일치시켰습니다. `cross-spawn` 이렇게 하면
  Windows 배치 파일 명령 삽입
  및 [Windows 인수 삽입](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  문제를 수정하면서 MCP SDK 고정 버전은 변경하지 않습니다. [다중 왕복 사용자 확인 샘플 추가](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  다음을 추가했습니다.

### 강의 3.18

- 에서 [Python, TypeScript 및 C](./03-GettingStarted/18-multi-round-trip/README.md) : 명시적인 사용자 결정, 보호된 상태, 새 재시도 ID 및 정확한 상태 에코를 이용한 비민감 스타일 선택을 다룹니다.
  Python, TypeScript 및 C#: 비민감 스타일 선택과 명시적 사용자
  결정, 보호된 상태, 새 재시도 ID 및 정확한 상태 에코를 다룹니다.
- 기능, 수락/거부/취소, 잘못된 입력, 변조, 만료,
  호출자/인수 바인딩 및 재생 검사를 실제 SDK 서버 및 클라이언트에서 수행하도록 추가했습니다. 미리보기는 읽기 전용이며 상태 보호는 일회성 사용을 강제하지 않습니다.
  새 사용자 확인 및 명시적 컨텍스트 강의를 다음에서 링크했습니다.
- Sampling 대체 안내
  [공급자 직접 호출 예제는 생성 기능을 대체하는 권장 방식으로 유지됩니다.](./03-GettingStarted/14-sampling/README.md).
  최신 상태 비저장 샘플 추가

### 다음을 추가했습니다.

- 강의 3.17 [을 Python,](./03-GettingStarted/17-stateless-core/README.md) TypeScript 및 C
  : 실제 검색, 독립적인 요청 메타데이터, 명시적으로 호출자에 바인딩된 바스켓 핸들, 허용 목록에 포함된 문서 및 라운드 로빈 게이트웨이 뒤의 SDK 리스너 두 개를 다룹니다.#Python, TypeScript 및 C
  : 실제 검색, 독립적인 요청 메타데이터, 명시적으로 호출자에 바인딩된 바스켓 핸들, 허용 목록에 포함된 문서 및 라운드 로빈 게이트웨이 뒤의 SDK 리스너 두 개를 다룹니다.
  복제본 간 연속성, 소유권, 헤더 일관성, 버전 오류 및 비공개 캐시 힌트를 확인하는 와이어 및 SDK 클라이언트 테스트를 추가했습니다. 예제에서는 프로덕션 인증이나 분산 영속 저장소가 아닌
- 루프백 교육용 ID와 프로세스 내 공유 저장소를 사용합니다.
  루프백 교육용 ID와 프로세스 내 공유 저장소를 사용하며, 프로덕션 인증이나 분산 영속 저장소는 사용하지 않습니다.
  프로덕션 인증이나 분산 영속 저장소가 아닙니다.
  취약한 dotenv 종속성 패치

### Python 모델 클라이언트 및 범위 인증 솔루션을 다음 버전에서 업데이트했습니다.

- 에서
  `python-dotenv==1.2.1` 로 업데이트했습니다. 이는 `1.2.2`의 첫 번째 패치 릴리스입니다.
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  권고는 다시 쓰기 중 심볼릭 링크를 따라가는 문제에 관한 것입니다. `.env` 이러한
  샘플은 영향을 받는 쓰기 API를 호출하지 않고 환경 파일을 불러옵니다.
- 다른 두 dotenv 경고는 제거 계층에서 삭제된 강의 3.14 매니페스트를 가리켰습니다.
  제거가 기본 브랜치에 반영된 후 GitHub는 경고 1602/및 1603을 해결된 것으로 보고합니다.
  이 경고들을 수동으로 해제하지 않았습니다.

### 잘못된 독립형 MCP 샘플 제거

- 레거시 수명 주기와 존재하지 않는 형제 경로를 실행 가능한
  최신 Rust 클라이언트로 대체하고 고아 상태인 Rust 클라이언트 목록을 제거했습니다.
  [최신 Rust 클라이언트](./03-GettingStarted/02-client/solution/rust/README.md).
- 강의 3.14의 독립형 Sampling 코드, 제품 과제 및 중복된 공급자 직접 비교를 제거했습니다.
  MRTR 안에서도 Sampling은 계속 사용 중단 상태입니다.
  MRTR 안에서도 Sampling은 계속 사용 중단 상태이며, [이를 대체한 내용은](./03-GettingStarted/14-sampling/README.md)
  공급자 직접 호출 클라이언트, 직접 생성 및 최신 사용자 확인으로 연결됩니다.
- 업데이트된 탐색 기능과 샘플 모음 포함 항목. 연속성 무결성,
  만료, 요청/호출자 바인딩 및 재생 검사는
  elicitation 전용 테스트 픽스처에서 계속 수행되며, 더 이상 사용되지 않는 Sampling 페이로드는 필요하지 않습니다.
- 유지된 [변경 사항](./01-CoreConcepts/mcp-2026-07-28.md),
  모듈 05의 명시적 컨텍스트 및 직접 생성 강의와 아래의 과거
  항목입니다. SDK 버전은 변경되지 않았고 새 커리큘럼 샘플도 추가되지 않았습니다.
- 번역 파일은 수정하지 않았습니다. 정확한 삭제 항목, 대체 링크,
  검증 한계 및 재생성 소스는
  [마이그레이션 기록](./working/mcp-2026-07-28-migration.md#removal-ledger).

### MCP 2026-07-28 샘플 마이그레이션 감사

모든 샘플을 대상으로 한 감사 결과 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
저장소가 이미 목표 SDK를 사용하고 있는 것으로 확인되어 마이그레이션 범위는 작습니다. 전체
목록과 결과는
[작업 중인/mcp-2026-07-28-migration.md에 있습니다.](./working/mcp-2026-07-28-migration.md).

- **데이터베이스 실습 서버 (`11-MCPServerHandsOnLabs/solution`)** 더 이상 호출하지 않습니다.
  SDK에서 더 이상 사용되지 않는 프로토콜 로그 도우미를. 보고서 도구는 정제된
  행 개수를 Python의 `logging` 모듈을 통해 stderr에 기록합니다. Logging
  기능은 2026-07-28에 더 이상 사용되지 않으므로 그렇게 했습니다. 와이어 테스트와 영어 실습
  텍스트도 이에 맞게 업데이트했으며, 이제 제품군은 사용 중단
  경고를 오류로 처리해도 통과합니다.
- **TypeScript stdio 서버 (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  패키지 설명에 사양 2025-11-25 대신 2026-07-28이 명시되었습니다.
  코드는 이미 최신 `serveStdio` 진입점을 사용하고 있었습니다.
- SDK 버전은 변경되지 않았습니다. 기존 고정 버전이 이미 현재 목표와 일치합니다.

## 2026년 12월 3일

이 날짜의 항목은 최신순으로 표시됩니다.

### Microsoft Foundry Toolbox 적용 범위 (1~3단계)

2026년 12월 3일에 세 개의 PR이 차례로 병합되었습니다:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (1단계),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (2단계) 및
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (3단계),
각 단계는 이전 단계의 결과를 바탕으로 합니다.

- **강의 3.7에서 Foundry Toolkit, Toolbox, MCP 브리지의 차이를 설명하고** 강의 5.13에서도 설명했습니다. Foundry Toolkit, Foundry
  Toolbox 및 MCP 브리지의 상호 링크된 용어집 항목을 추가하여
  용어집을
  [45개 용어로 늘렸습니다.](./00-Introduction/glossary.md) 용어 수는 45개가 되었습니다. (#1335).
- **선택 강의 3.16,
  [Foundry Toolbox란 무엇인가요?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  다음과 같이 표시했습니다: *선택 사항 – 클라우드 필요*. MCP Inspector와 Python 클라이언트를 사용해 Toolbox의 도구를 나열하고,
  를 설명합니다. 또한 `require_approval=always`
  엔드포인트에서 호출을 차단하지 않는다는 점을 설명하고 정리 절차를 포함합니다. 오프라인
  테스트는 `03-GettingStarted/tests/python/test_toolbox.py`에 있으며, 실제 Toolbox를 대상으로 한 실시간 실행은
  수행하지 않았습니다. (#1336).
- **선택 강의 5.18,
  [Foundry Toolbox를 사용하는 호스팅 에이전트](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  를 다음과 같이 표시했습니다: *선택 사항 – 클라우드 필요*, Python 및 .NET 샘플만 포함합니다. 승인을 받아야 하는 도구를 호출하기 전에
  호출자는 사용자에게 확인하고 응답할 수 있는 사람이 없으면 거부합니다. 강의에서는 버전 고정, 도구 검색 및
  사용자를 대신한 로그인도 다루고, Preview 기능을 표시하며
  정리 절차도 포함합니다. 오프라인 승인 테스트는 CI에서 실행됩니다.
  CI에서 오프라인 승인 테스트를 실행합니다. (Python의 pytest와
  .NET 스모크 러너를 사용합니다.)실제 Toolbox를 대상으로 한 실시간 실행은 수행하지 않았습니다.
  (#1337).
- **두 강의를 모두 *선택 사항 – 클라우드 필요*** 로 루트 README,
  학습 가이드, 모듈 03 및 모듈 05의 강의 목록에 기재했습니다. 각 항목에는 Azure
  유료 (리소스가 필요하다고 명시되어 있습니다.)샘플 검증 레지스트리에는
  (`.github/samples.json`) 이제 강의 3.16의 Python 샘플과
  강의 5.18의 .NET 프로젝트가 포함되며, Dependabot은 다음 경로 아래의 NuGet 패키지를 검사합니다:
  `05-AdvancedTopics`.
- **기본 브랜치 검증:** 커밋 `main` 에서 `8c13e61`샘플 검증 실행은
  [31개 작업을 모두 통과했습니다.](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  선택 작업 하나와 샘플 프로젝트 작업 30개입니다. (여기에는 강의 3.16을 다루는 모듈 03의 Python 테스트와 강의 5.18의)Python 및 .NET 작업이 포함됩니다. 또한
  CodeQL 실행은
  6개 언어 분석을 모두 통과했습니다. 이전 두 병합 커밋의 샘플 검증 실행은
  [새 푸시가 도착하면 진행 중인 실행을 취소하는 워크플로 때문에 취소되었습니다. 샘플 테스트는 오프라인으로 실행되며, 실제](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  Toolbox, Azure 리소스 또는 배포된 모델은 사용하지 않았습니다.
  이 강의에서는 Toolbox와의 호환성을
  테스트하지 않았습니다. 추적 이슈인
  은
- Toolbox 팀과 후속 검증을 진행하고 있다는 메모와 함께 닫혔습니다. 여기에 호환성 테스트 결과는 기록되어 있지 않습니다. `2026-07-28` 영어 소스가 변경되었으므로 새 강의와 샘플 README를 포함해 자동 재번역이 필요합니다.
  생성된 번역과 번역된 이미지는
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)수정하지 않았습니다.
  초급 학습 여정과 현재 상태
  영역별 PR로 병합되었습니다:
- 까지, 영역마다 하나씩 PR을 올렸습니다. 대부분 문서 변경이었지만, 네 개 PR에서는 코드, 노트북 또는 테스트도
  변경했습니다.
  아래에 나열했습니다.

### 빠른 시작, 학습 목표, 5단계

학습 여정, 수준과 소요 시간 추정치, 필수 배경 지식에 초점을 맞추도록 루트 README를 개편했습니다. [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
관리자 상태 관련 내용은 학습자용 텍스트에서 옮겨 이 [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)변경 기록과
개선 보고서에 넣었습니다.
핵심 용어 42개로 구성된 용어집을 (에 추가하고).

- **학습 가이드를 학습 경로와 함께 업데이트했습니다. 여기에는 다음과 같은** 속성 과정이 포함됩니다:
  00, 01, 03.01, 03.02, 03.13, 그다음 02
  소요 시간 추정치도 포함합니다.
  초급자를 위해 13개 모듈을 모두 수정하고 목표를 [더 명확하게 했으며,](./REMEDIATION_REPORT.md).
- **선수 조건과 다음 단계를 명시했습니다. 각 모듈 PR에는 변경된 영어** 소스가 나열되어 있습니다.
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) 강의와 함께 코드 및 테스트를 변경했습니다.
  LLM 클라이언트 솔루션에서 모델이 제안한 도구 호출은 이제 5개 언어 모두에서 승인이 필요하며, MCP Apps 강의에서는 해당 컨트롤에 [승인 필요](./study_guide.md) 라고 표시합니다.
  간단한 인증 TypeScript 솔루션은 토큰 파일을 전용 (모듈에서 처리하고 토큰 테스트도 포함합니다.) Python 계산기 테스트와
- **데이터베이스 실습 문서 테스트를 추가했습니다. (00-12)** 모듈 05 노트북 두 개를 수정하고
  샘플 검증 레지스트리와
  테스트를 업데이트했습니다.
- **기본 브랜치 검증:**
  - 커밋
    에서
    (#1332).
  - 샘플 검증 실행은
    29개 작업을 모두 통과했고, (#1332).
  - 선택 작업 하나와 샘플 프로젝트 작업 28개입니다.
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) CodeQL 실행은
    6개 언어 분석을 모두 통과했습니다. 이 수치는 해당 워크플로만 대상으로 합니다.
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - 모든 강의 코드 조각이 실행된다는 증거는 아니며, 실시간 (#1323) 제공자, 그래픽 도구, 보조 기술, Windows 토큰 파일
    개인정보 보호 또는 보안 경고 종료 여부도 다루지 않습니다. (`.github/samples.json`) 영어 소스 변경 사항은 자동 재번역이 필요합니다. 12월 2일 이후 번역 변경 사항이 (#1332).
- **병합되지 않았으므로 번역본이 이:** 업데이트보다 뒤처져 있을 수 있습니다. 생성된 번역과 번역된 이미지는 수정하지 않았습니다. `main` MCP 2026-07-28 마이그레이션, CI 적용 범위 및 종속성 업데이트 `5fea3b7`2026년 12월 3일에 PR
  [부터](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  까지 병합되었습니다. (모듈 00~12의 자체 제작 강의와 샘플을 MCP)로 마이그레이션했습니다.
  [상태 비저장 요청,](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  요청 메타데이터,
  개정된 권한 부여 및 보안 지침을 적용했습니다. 모듈
  PR:
  및
- 구식이거나 지원되지 않는 예제,
  가공한 API, 레거시 백채널, 지원되지 않는 통계 및 규정 준수 주장을
  실행 가능한 최신 예제로 대체했습니다.

### 모듈별 종속성 업데이트를 모듈 02, 03, 04 및

에 병합했습니다.
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) 모듈 04의
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **1301에 있는 전체 마이그레이션이 최소한의** 1282 업데이트를 대체합니다.
  `2026-07-28`샘플 검증 및 업데이트 적용 범위를 `server/discover`PR에서 추가했습니다:
  `resultType`샘플 레지스트리, 경로 필터링이 적용된 네이티브 검증, 매니페스트 검색 및
  Dependabot 적용 범위입니다. 또한 [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
  [#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302) (01),
  [#1284](https://github.com/microsoft/mcp-for-beginners/pull/1284) (02),
  [#1289](https://github.com/microsoft/mcp-for-beginners/pull/1289) (03),
  [#1301](https://github.com/microsoft/mcp-for-beginners/pull/1301) (04),
  [#1285](https://github.com/microsoft/mcp-for-beginners/pull/1285) (05),
  [#1296](https://github.com/microsoft/mcp-for-beginners/pull/1296) (06),
  [#1298](https://github.com/microsoft/mcp-for-beginners/pull/1298) (07),
  [#1297](https://github.com/microsoft/mcp-for-beginners/pull/1297) (08),
  [#1286](https://github.com/microsoft/mcp-for-beginners/pull/1286) (09),
  [#1290](https://github.com/microsoft/mcp-for-beginners/pull/1290) (10),
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)개선 보고서도 추가했습니다.
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **누락된 명령, 0이 아닌 종료 코드, 빈 테스트 검색은 건너뛰지 않고 실패 처리됩니다.** (과거 문서 업데이트를
  PR에서 병합했습니다.) 일반 종속성 업데이트를 병합했습니다.
  CIMD의
- **DCR 인증 샘플에서 2.1.0,** Spring Boot starter parent 4.2.0,
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)그리고 pydantic, httpx, python-dotenv를 업데이트했습니다.
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))1314부터
  까지입니다. #병합된 패치만으로 GitHub 보안 경고가 종료되었다고 볼 수는 없습니다. #관리자는 권한이 있는 Security 탭 접근을 통해 경고 상태, 비밀 정보 검사, 실효성 있는 CodeQL 설정을 확인해야 합니다. 자세한 내용은 이
- **공개 파일에 포함하지 않았습니다.** 과거 기준선 및 개선 사항 탐색
  [감사 보고서를 #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)기록을 다시 작성하지 않은 채 과거 12월 2일 기준선으로
  표시했습니다. 원래의 수치나 샘플 결과는 변경하지 않았습니다.
  후속 [변경 사항, 현재 검증 적용 범위 및 남은 차단 요인을 확인할 수 있도록](./REMEDIATION_REPORT.md).
  개선 보고서에 링크했습니다. 이
  동반 문서는
- **PR에서 병합되었습니다.** 루트 README와 학습 가이드에서 호스트, 클라이언트, 서버 및 모델의 책임을 명확히 했습니다. SDK 버전만으로는 규정 준수가 입증되지 않습니다.
  [12월 3일 초기에 확인한 페이지 단위 Dependabot 경고 스냅샷을 기록했습니다. #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **반환된 레코드 중 하나는 이미 수정된 상태였습니다.:** `@modelcontextprotocol/node` 이는 현재 경고 상태가 아니라 과거 기록입니다. 열려 있는 패치가 실제 종료를 의미하지는 않으며, 접근할 수 없었던 비밀 정보 검사
  및 보안 설정은 여전히 확인되지 않았습니다./2026년 12월 2일 (#1304)검증 감사 및 프로토콜 명확화 (#1313),
  공식 출처 (#기준선, 샘플 목록, 관찰된 명령 결과, 적용 범위의 공백 및 #1317).
- 우선순위가 지정된 후속 작업이 포함된 날짜별 감사 보고서를 추가했습니다. 이는 부분 감사이며 보안 승인을 의미하지도,
  모든 샘플이 작동한다는 주장도 아닙니다.
  MRTR 예제, 필수 결과 및 캐시 필드,
  전송 제거 사항, 검색 요구사항 및 권한 부여 응답 발급자 검사를 수정했습니다. 반영된 상태의 무결성 보호와 호출자 바인딩을 명확히 했습니다.

### 현재 SDK에서 이용 가능한 기능과 의도적으로 유지된 레거시 SDK 예제를 구분하고, 학습 가이드의 Tasks 및 SSE 레이블을 수정했습니다.

- 날짜가 표시된 [감사 보고서](./AUDIT_REPORT.md) 를 기존 수치를 다시 작성하지 않은 12월 2일의
  기준선으로 표시했습니다.
- 후속 [개선 보고서에 링크하여](./REMEDIATION_REPORT.md) 변경 사항, 현재 검증 적용 범위 및 남은 차단 요인을 확인하도록 했습니다. 이
  동반 문서는
  PR에서 병합되었습니다.
  [루트 README와 학습 가이드에서 호스트, 클라이언트, 서버 및 모델의 책임을 명확히 했습니다. SDK 버전만으로는 규정 준수가 입증되지 않습니다. #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- 12월 3일 초기에 확인한 페이지 단위 Dependabot 경고 스냅샷을
  기록했습니다. 반환된 레코드 중 하나는 이미 수정된 상태였습니다.
- 현재 경고 상태가 아니라 과거 기록임을 명시했습니다. 열려 있는 패치가 실제 종료를 의미하지는 않으며, 접근할 수 없었던 비밀 정보 검사 (185
  및 보안 설정은 여전히 확인되지 않았습니다.) 2026년 12월 2일
  검증 감사 및 프로토콜 명확화
  날짜가 표시된

## 감사 보고서

### 를 추가했습니다. 여기에는 공식 출처를 기반으로 한

- 기준선, 샘플 목록, 관찰된 명령 결과, 적용 범위의 공백 및 [우선순위가 지정된 후속 작업이 포함됩니다. 이는 부분 감사이며 보안 승인을 의미하지도,](./AUDIT_REPORT.md) 모든 샘플이 작동한다는 주장도 아닙니다.
  MRTR 예제, 필수 결과 및 캐시 필드,
  전송 제거 사항, 검색 요구사항 및 권한 부여 응답 발급자 검사를 수정했습니다. 반영된 상태의 무결성 보호와 호출자 바인딩을 명확히 했습니다.
  현재 SDK에서 이용 가능한 기능과 의도적으로 유지된 레거시 SDK 예제를 구분하고, 학습 가이드의 Tasks 및 SSE 레이블을 수정했습니다.
- 2026년 12월 2일 `2026-07-28` 검증 감사 및 프로토콜 명확화
  날짜가 표시된 감사 보고서에 공식 출처 기준선, 샘플 목록, 관찰된 명령 결과, 적용 범위의 공백 및 우선순위가 지정된 후속 작업을 추가했습니다. 이는 부분 감사이며 보안 승인을 의미하지도, 모든 샘플이 작동한다는 주장도 아닙니다.
  MRTR 예제, 필수 결과 및 캐시 필드, 전송 제거 사항, 검색 요구사항 및 권한 부여 응답 발급자 검사를 수정했습니다. 반영된 상태의 무결성 보호와 호출자 바인딩을 명확히 했습니다.
- 현재 SDK에서 이용 가능한 기능과 의도적으로 유지된 레거시 SDK 예제를 구분하고, 학습 가이드의 Tasks 및 SSE 레이블을 수정했습니다.
  학습 가이드의 Tasks 및 SSE 레이블을 수정했습니다.
- 모듈별 종속성 및 계산기 수정 사항을 별도로 준비했으며, 해당
  검증 및 병합 상태는 감사 보고서에 기록되어 있고, 이후 마이그레이션의 경우에는
  후속 [시정 보고서](./REMEDIATION_REPORT.md).
- 또한 12월 2일에 다음 사항도 병합했습니다. Python 클라이언트가 이제 도구 카탈로그
  페이지네이션을 따르고, ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  Advanced Security 리소스의 잘못된 링크를 수정했으며
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), Python
  예제를 지원되는 MCP SDK 버전에 맞췄고
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)),
  정기적인 종속성 업데이트가 반영되었습니다 (#1257부터 #1269까지 및 #1273부터
  #1276).
- 영어 원문 변경 사항은 자동으로 다시 번역해야 합니다. 생성된 번역과
  번역된 이미지는 수정하지 않았습니다.

## 2026년 9월 9일

### MCP 2026-07-28 최종 사양 정렬

영어 교육 과정을 릴리스 후보 및 `2025-11-25`
기준 지침에서 최종 MCP `2026-07-28` 사양에 맞게 업데이트했습니다.

- <strong>업데이트</strong>: 현재 버전 참조, 사양 링크, 무상태
  요청 지침, `server/discover`Streamable HTTP 헤더, Tasks
  확장 수명 주기를 영어 문서 38개 파일에 반영했습니다.
- <strong>수정</strong>: Elicitation은 이제 `elicitation/create`을 사용하고, Sampling은
  `sampling/createMessage`을 사용하며, `InputRequiredResult.resultType` 을 사용하도록 했습니다
  `"input_required"`.
- <strong>대체</strong>: 부정확한 Root Context 대화 상태 강의를
  정보 제공용 파일 시스템 힌트,
  현재의 다중 왕복 흐름, 보안 경계 및 마이그레이션 옵션을 다루는 프로토콜에 부합하는 Roots 강의로 대체했습니다.
- <strong>명확화</strong>: Roots, Sampling, Logging 및 Dynamic Client Registration은
  에서 더 이상 사용되지 않으며, 각각의 권장 대체 항목과 `2026-07-28`최초
  제거 예정일을 문서화했습니다.
- <strong>표시</strong>: 여전히 MCP에 의존하는 샘플 `2025-11-25`, HTTP+SSE,
  초기화 핸드셰이크 또는 프로토콜 세션을 현재 구현으로 제시하지 않고 레거시
  호환성 예제로 유지했습니다.
- **보안 지침**: 독립형 보안 가이드를 업데이트하여
  제거된 프로토콜 세션 ID 대신 요청별 권한 부여와 명시적인 애플리케이션 상태 핸들을 사용하도록 했습니다.
  이제 Client ID Metadata Documents를 우선 등록 경로로 삼고, DCR은 호환성 용도로만
  문서화했습니다.
- **보조 자료**: 학습 가이드, 기여자 체크리스트,
  Publora 사례 연구 및 APIM 사례 연구를 업데이트했습니다. APIM 안내에서는 이제
  현재 Streamable HTTP `/mcp` 엔드포인트를 더 이상 사용되지 않는 엔드포인트 대신 권장합니다 `/sse`.
- **표준 링크**: 영어
  원본 Markdown의 폐기되었거나 초안 상태인 사양 URL을 버전이 지정된 `2026-07-28` 링크로 교체하면서, 샘플이 이전 도구에 고정된 경우에는 이전 버전으로 연결되는 명시적
  링크를 유지했습니다.
- **안정적인 파일 이름**: 최종 사양 가이드와 보안 가이드 두 개의 파일 이름에서 릴리스 후보 및 연도 접미사를 제거한 뒤, 모든 영어
  하이퍼링크를 안정적인 경로로 업데이트했습니다.
  안정적인 경로로 업데이트했습니다.
- **새 권한 부여 샘플**: 테스트를 마친
  [TypeScript MCP `2026-07-28` 리소스 서버를 추가했습니다](./02-Security/samples/cimd-dcr-auth/README.md)
  이 서버는 우선 사용되는 Client ID Metadata Documents와 더 이상 사용되지 않는 Dynamic
  Client Registration 대체 경로를 비교합니다. 샘플에는 RFC 9728 검색, JWKS
  유효성 검사, 도구별 범위, 테스트 12개 및 Auth0 설정 안내가 포함됩니다.
- **번역 범위**: 영어 원본 파일만 수정했으며 생성된
  번역과 번역된 이미지는 자동 번역 대상이므로 변경하지 않았습니다.

## 2026년 7월 29일

### 새 Module 08 보충 자료: 신뢰성 사이드카 및 안전한 재시도

실제 세계에 영향을 미치는 MCP 도구를 위한 벤더 중립적인 보충 강의를 추가했습니다.
최종 `2026-07-28` 사양에 맞춰 정렬했습니다.

- **새로 추가**: 이 [신뢰성 사이드카 보충 강의는][reliability-sidecar]
  하나의 지원 티켓 사례, 두 개의 Mermaid 다이어그램 및 재시도 의사 결정
  흐름을 사용해 안정적인 작업 키, 원자적 중복 승인,
  조정, 증거 및 Tasks 확장의 경계를 설명합니다.
- **새로 추가**: 표준 라이브러리만 사용하는 Python 및 SQLite 장애 주입 실습에서는
  작업 저장소와 티켓 저장소를 분리하여 외부 효과가 커밋된 후 응답이 유실되는 상황을 보여줍니다.
  결정론적 테스트 6개에서 순진한
  중복 처리, 보호된 재시작 복구, 페이로드 충돌, 캐시된 결과,
  활성 클레임 및 동시 중복 승인을 다룹니다.
- <strong>업데이트</strong>: Module 08에서 이제 보충 강의로 연결하고
  최종 `2026-07-28` 무상태 요청 모델을 명시하며, OpenTelemetry
  관측 가능성과 더 이상 사용되지 않는 MCP 로깅 기능을 구분하고,
  일반적인 재시도 예제를 읽기 전용 작업으로 제한합니다.
- **선택 사항**: 이 강의는 이식 가능한 개념을 태그가 지정된 커뮤니티 구현 하나에 연결해 설명하지만, 호스팅 서비스나 네트워크 호출을
  실습의 일부로 요구하지는 않습니다.
  실습의 일부로 요구하지는 않습니다.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2026년 7월 2일

### 새 강의: 2026-07-28 MCP 사양 릴리스 후보

곧 나올 `2026-07-28` MCP 사양 릴리스 후보에 대한 내용을 추가했습니다 (2026년 5월 21일 발표, 최종 릴리스는 2026년 7월 28일 예정). 내용은 다음을 바탕으로 요약했습니다. [공식 발표 블로그 게시물](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). 교육 과정의 기준은 새 버전이 출시될 때까지 **MCP 사양 2025-11-25** 이므로, 기존 강의를 다시 작성하는 대신 향후 변경 사항에 대한 지침으로 제시합니다.

- **새로 추가**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) 무상태 프로토콜 핵심을 다루는 전체 강의 (핸드셰이크의 제거와 `initialize` 새로운 `Mcp-Session-Id`)라우팅 헤더, `Mcp-Method`/`Mcp-Name` 캐싱 메타데이터, `ttlMs`/`cacheScope` 의 W3C Trace Context, `_meta`공식 Extensions 프레임워크, (MCP Apps 및 새로운 Tasks 확장,)권한 부여 강화 SEP 6개, Roots의 사용 중단,/Sampling/Logging, 그리고 도구 스키마에 완전한 JSON Schema 2020-12를 도입하는 내용을 다룹니다.
- <strong>업데이트</strong> 새 강의로 연결되는 향후 변경 사항 안내를 추가했습니다.
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): 프로토콜 버전 참고 사항, Sampling/Roots/Logging/Tasks 섹션 및 「다음 단계」
  - [02-Security/README.md](./02-Security/README.md): 권한 부여 강화 안내
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): 무상태 전송 안내
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): Sampling 사용 중단 안내
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): Logging 사용 중단 및 Tasks 확장 안내
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): 무상태/세션 라우팅 안내
  - [README.md](./README.md): 사양 섹션에 「앞으로 살펴볼 내용」 참고 사항 추가 및 교육 과정 모듈 표에 새 `1.1` 항목 추가
  - [study_guide.md](./study_guide.md): 핵심 개념 개요에 향후 변경 사항을 안내하는 글머리표와 날짜가 표시된 부록 참고 사항 추가
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): 무상태 요청 모델에 앞서 전송 맵에 안내 추가 `mcp-session-id` 무상태 요청 모델에 앞서 전송 맵에 안내 추가
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): 모듈 개요에 Root Context,/Sampling 사용 중단 및 Tasks 확장에 대한 안내 추가
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): 권한 부여 강화 안내

## 2026년 6월 24일

### 새 강의: Copilot 앱에서 MCP 사용하기

- [도구 섹션](./12-tooling/README.md) 도구 섹션을 추가했습니다.
- [Copilot 앱에서 MCP 사용하기](./12-tooling/01-copilot-app/README.md)

## 2026년 6월 16일

### MCP 사양 정렬 및 샘플 검증

교육 과정이 최신 **MCP 사양 2025-11-25** 및 최신 공식 SDK를 기준으로 하는지 검증한 뒤, 남아 있던 오래된 사양 참조를 수정하고 핵심 샘플이 계속 빌드 및 실행되는지 확인했습니다.

#### 사양 버전 수정 (2025-06-18 / 2025-03-26 → 2025-11-25)

영어 콘텐츠에서 이전 사양 개정판을 여전히 *현재/최신* 표준이라고 설명하던 부분을 업데이트하고, 링크를 표준 `modelcontextprotocol.io` 사양 경로로 변경했습니다.
- **05-AdvancedTopics/mcp-security/README.md**: 「현재 표준」 배너, 소개, 핵심 보안 원칙 제목, 필수 요구 사항 제목, Microsoft Entra ID 섹션, 참고 자료 링크 및 마지막 보안 안내를 업데이트했습니다 (참조 8개를) 2025-11-25 버전으로 변경했습니다
- **05-AdvancedTopics/mcp-transport/README.md**: 추가 리소스 사양 링크와 「현재 표준」 배너를 2025-11-25 버전으로 업데이트했습니다
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: 오래된 `2025-03-26` security-and-trust 링크를 현재 2025-11-25 보안 모범 사례 페이지로 교체했습니다
- **03-GettingStarted/14-sampling/README.md**: 공식 Sampling 문서 링크를 2025-11-25 버전으로 업데이트했습니다
- **03-GettingStarted/05-stdio-server/README.md**: 현재 시제로 작성된 「현재 MCP 사양」 참조와 추가 리소스 사양 링크를 2025-11-25 버전으로 업데이트했습니다 (정확성을 위해 과거 SSE 사용 중단 관련 참고 사항은 그대로 유지했습니다)

#### 최신 SDK를 기준으로 한 샘플 검증

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` 해결되었습니다 `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` 유형 오류 없이 통과했습니다. 기존 `McpServer`/`StdioServerTransport` API는 계속 유효합니다
- **Python (03-GettingStarted/01-first-server/solution/python)**: 격리된 환경에서 검증했습니다 `.venv` 을 사용해 `mcp[cli]` (1.27.2); `py_compile` 통과했으며 `FastMCP.list_tools()` 을 올바르게 반환했습니다 `add` 및 `subtract` 도구를
- 모든 샘플의 `@modelcontextprotocol/sdk` 버전 범위가 (`>=1.26.0` / `^1.26.0` / `^1.27.0`) 현재 버전으로 문제없이 해석되는 것을 확인했습니다 `1.29.0` 호환성을 깨는 API 변경은 없었습니다

#### 종속성 버전 고정 정렬 (버전 차이를 해소했습니다)

오래된 SDK 버전을 올려 모든 샘플이 최신 MCP 릴리스에 맞도록 하고, 저장소 전반의 규칙에 맞췄습니다.
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: 버전을 올렸습니다 `@modelcontextprotocol/sdk` 에서 `^1.8.0` → `>=1.26.0` 로 변경하고 오래된 `"updated for MCP 2025-06-18"` 패키지 설명을 업데이트했습니다 `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** 및 **lab4/code/github_mcp_server/pyproject.toml**: 정확한 버전을 올렸습니다 `mcp==1.23.0` → `mcp>=1.26.0`; 두 `uv.lock` 파일을 다시 생성하여 (`uv lock`) 잠금 파일이 현재 버전의 `mcp 1.27.2` 로 해석되고 매니페스트와 동기화되도록 했습니다

#### 교육 과정의 누락 항목 분석 — 최신 사양 기능 범위

교육 과정에서 이미 새로 도입된 모든 기본 요소를 다루는지 확인했습니다/MCP 2025-11-25에서 확장된 기능까지 포함하므로 콘텐츠 누락은 없습니다:
- **Sampling**: 강의 03-GettingStarted/14-sampling 및 05-AdvancedTopics/mcp-sampling
- **Elicitation (URL 모드 포함)**: 01-CoreConcepts 및 05-AdvancedTopics에 문서화되어 있습니다/mcp-protocol-features
- **Roots**: 00-Introduction, 01-CoreConcepts 및 05-AdvancedTopics에 문서화되어 있습니다/mcp-root-contexts
- **Tasks (실험적 장기 실행 작업)**: 01-CoreConcepts 및 05-AdvancedTopics에 문서화되어 있습니다/mcp-protocol-features
- **도구 주석** (`readOnlyHint` / `destructiveHint`): 01-CoreConcepts 및 05-AdvancedTopics에 문서화되어 있습니다/mcp-protocol-features

### 보안 강화 및 종속성 취약성 수정

모든 종속성 매니페스트와 샘플 소스 코드를 대상으로 전체 보안 점검을 수행한 뒤, 보고된 npm 권고 사항과 코드 수준 문제 하나를 모두 수정했습니다. 수정 후 `npm audit` 보고서에서 **취약점 0개가** 감사 대상 디렉터리마다 확인되었습니다.

#### npm 종속성 취약점 (전이적) — 수정됨

커밋된 파일 15개를 모두 감사했습니다 `package-lock.json` 취약점은 MCP Inspector 개발 도구, OpenAI 클라이언트 및 MCP SDK가 가져오는 전이적 종속성에 한정되어 있었으며, 샘플을 손상시키지 않고 모두 해결했습니다:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** 및 **lab3/code/weather_mcp/inspector**: 업데이트하여 `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), 번들된 `ajv`, `brace-expansion`, `diff`, `path-to-regexp` 및 `ws` 취약점을 해결했습니다. 패치된 `overrides` 를 강제하는 npm `shell-quote@1.8.4` 에 대한 엔트리를 추가해 `concurrently`에 남아 있던 나머지 치명적 취약점을 제거했습니다. 두 잠금 파일을 다시 생성했습니다 (현재 취약점 0개)
- **03-GettingStarted/samples/typescript**: `npm audit fix` 전이적 종속성을 업데이트하여 `qs` (중간 심각도 취약점을) 패치된 릴리스로 변경했습니다
- **03-GettingStarted/samples/javascript**: `npm audit fix` 전이적 종속성을 업데이트하여 `hono` (중간 심각도 취약점을) 패치된 릴리스로 변경했습니다
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` 전이적 종속성을 업데이트하여 `form-data` (높은 심각도 취약점을) 패치된 릴리스로 변경했습니다
- **03-GettingStarted/11-simple-auth/solution/typescript**: 누락된 `package-lock.json` 를 생성하여 프로젝트를 재현하고 감사할 수 있게 했습니다 (취약점 0개)

#### 코드 수준 보안 수정 (OWASP A03: 인젝션)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: 제거했습니다 `shell=True` 을 `open_in_vscode` 도구에서 제거했습니다. 이전 `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` 에서는 폴더 경로의 셸 메타 문자가 `cmd.exe` (에 의해 해석될 수 있어 명령 인젝션 취약점이 있었습니다). 이제 확인된 `Code.exe` 를 셸 없이 폴더 인수와 함께 직접 실행합니다. 기능은 동일하며 안전합니다

#### Python 종속성 감사

- 모든 Python requirements 세트를 감사했습니다. 사용한 도구는 `pip-audit`. `05-AdvancedTopics` 이며 `03-GettingStarted/samples/python` 결과는 **알려진 취약점 없음** (해당 `mcp` / `httpx` / `pydantic` / `python-dotenv` 범위가 현재 패치된 릴리스로 확인되었습니다)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` 전이적 종속성 **`werkzeug` 3.1.1** 에서 세 가지 `safe_join` Windows 장치 이름 관련 DoS 권고 사항을 발견했습니다. 이는 `CVE-2025-66221`, `CVE-2026-21860`에 해당하며 `CVE-2026-27199` (모두 3.1.6에서 수정되었습니다). 명시적 보안 고정 버전을 추가하여 `werkzeug>=3.1.6` 패치된 릴리스가 선택되도록 했습니다. 해당 제약 조건이 `chainlit` / `mcp` / `semantic-kernel` 스택에서 문제없이 해결되는 것을 확인했습니다

### 제품명 리브랜딩

Microsoft 제품 리브랜딩을 반영하도록 모든 교육과정 콘텐츠를 업데이트했습니다:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Discord 커뮤니티 링크 업데이트
- **AGENTS.md**: Discord 서버 참조 업데이트
- **README.md**: 기술 생태계 참조 업데이트
- **study_guide.md**: 사례 연구 참조 업데이트
- **05-AdvancedTopics/README.md**: 모듈 5.13 제목 및 설명 업데이트
- **05-AdvancedTopics/mcp-integration/README.md**: 섹션 제목 및 설명 업데이트
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: 모듈 제목 및 콘텐츠 전체 업데이트
- **05-AdvancedTopics/mcp-security-entra/README.md**: 상호 참조 링크 업데이트
- **07-LessonsfromEarlyAdoption/README.md**: 사례 연구 참조 업데이트
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: 섹션 9 제목, 배지 및 기능 업데이트
- **08-BestPractices/README.md**: Discord 커뮤니티 링크 업데이트
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Discord 채널 참조 업데이트
- **09-CaseStudy/docs-mcp/solution/python/README.md**: 모델 배포 참조 업데이트
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: AI 서비스 표 업데이트
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: 리소스 참조 업데이트

#### AI Toolkit / AITK → VS Code용 Microsoft Foundry Toolkit Extension
- **README.md**: 주요 교육과정 참조 업데이트
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: 모듈 제목, 개요 및 모든 모듈 헤더 업데이트
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: 제목, 학습 목표, 설정 지침 및 리소스 업데이트
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: 제목, 학습 목표, MCP 호스트 표 및 상호 참조 업데이트
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: 제목, 배지, 사전 요구 사항 및 리소스 업데이트
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Agent Builder 참조 및 피드백 링크 업데이트
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: 사전 요구 사항 및 확장 참조 업데이트

---

## 2026년 4월 11일

### 새 강의, 문서 수정 및 종속성 업데이트

#### 새 교육과정 콘텐츠 추가

**모듈 05 - 고급 주제**
- **강의 5.17: MCP를 활용한 적대적 멀티 에이전트 추론** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): 멀티 에이전트 시스템의 적대적 토론 패턴을 다루는 포괄적인 새 가이드
  - Mermaid 아키텍처 다이어그램: 에이전트 두 개 → 공유 MCP 서버 → 토론 기록 → 심판 → 판정
  - 공유 MCP 도구 서버 (`web_search` + `run_python`) Python 및 TypeScript로 구현
  - 대립하는 시스템 프롬프트 (찬성 / 반대 / 심판) 명시적인 도구 사용 요구 사항 포함
  - Python, TypeScript 및 C로 작성된 토론 오케스트레이터# 라운드를 관리하고 주장을 전달
  - MCP `ClientSession` 오케스트레이터가 실제 도구 호출을 수행하도록 연결
  - 사용 사례 표 (환각 탐지, 위협 모델링, API 설계 검토, 사실 확인, 기술 선택)
  - 보안 고려 사항: 샌드박스 실행, 도구 호출 검증, 속도 제한, 감사 로깅
  - 세 가지 실용적인 시나리오로 구성된 구조화된 연습 (코드 검토, 아키텍처 결정, 콘텐츠 조정)

#### 문서 수정

**모듈 03 - 시작하기**
- **05-stdio-server/README.md**: 불완전했던 TypeScript stdio 서버 예제를 수정했습니다. 누락된 전송 인스턴스화를 추가했습니다 (`new StdioServerTransport()`) 및 `server.connect(transport)` 같은 섹션의 Python 및 .NET 예제와 일치하도록 호출을 추가했습니다
- **14-sampling/README.md**: 오타를 수정했습니다. 다음을 바로잡았습니다 `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### 교육과정 업데이트

**기본 README.md**
- 항목 5.17 추가 (MCP를 활용한 적대적 멀티 에이전트 추론) 새 강의로 연결되는 직접 링크와 함께 교육과정 표에 추가했습니다

**05-AdvancedTopics/README.md**
- 강의 표에 강의 5.17 행 추가

**study_guide.md**
- 고급 주제의 마인드맵과 설명문에 적대적 멀티 에이전트 추론 주제 추가

#### 코드 및 보안 수정

**모듈 05 - 적대적 에이전트 (`mcp-adversarial-agents`)**
- **보안 수정 — 명령 인젝션**: 대체했습니다 `execSync` 셸 보간을 `execFile` + `promisify` TypeScript `run_python` 도구에서 사용하여 명령 인젝션 공격 표면을 제거했습니다 (LLM이 제어하는 코드를 이제 셸을 거치지 않고 리터럴 argv 요소로 전달합니다)
- **MCP 도구 루프 연결**: Python 토론 오케스트레이터를 업데이트하여 다음을 사용하도록 했습니다 `AsyncAnthropic` 클라이언트 (블로킹 동기 호출을 대체하고 `Anthropic`)실시간 `ClientSession` 를 각 에이전트 턴에 직접 전달하며, 다음을 통해 도구 정의를 가져오고 `session.list_tools()` 각 턴에서 `tool_use` 블록을 `session.call_tool()` 모델이 최종 텍스트 응답을 출력할 때까지 반복 실행합니다

#### 종속성 업데이트

- 업데이트 `hono` 여러 패키지에서 4.12.12로 (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- 업데이트 `@hono/node-server` TypeScript 패키지에서 1.19.11을 1.19.13으로
- 업데이트 `cryptography` Python 패키지에서 46.0.5를 46.0.7로 (10-StreamliningAIWorkflows의 랩 3 및 4)
- 업데이트 `lodash` 10-StreamliningAIWorkflows inspector에서 4.17.23을 4.18.1로

#### 번역

- 최신 소스 변경 사항을 반영해 48개 이상의 언어 번역을 동기화했습니다 (i18n 업데이트)

---

## 2026년 2월 5일

### 저장소 전체 검증 및 탐색 기능 개선

#### 새 교육과정 콘텐츠 추가

**모듈 03 - 시작하기**
- **12-mcp-hosts/README.md**: MCP 호스트 설정을 위한 새로운 종합 가이드
  - Claude Desktop, VS Code, Cursor, Cline, Windsurf 구성 예제
  - 주요 호스트 전체를 위한 JSON 구성 템플릿
  - 전송 유형 비교 표 (stdio, SSE/HTTP, WebSocket)
  - 일반적인 연결 문제 해결
  - 호스트 구성 보안 모범 사례

- **13-mcp-inspector/README.md**: MCP Inspector 디버깅을 위한 새 가이드
  - 설치 방법 (npx, 전역 npm, 소스에서 설치)
  - stdio 및 HTTP를 통한 서버 연결/SSE
  - 도구, 리소스 및 프롬프트 워크플로 테스트
  - MCP Inspector와 VS Code 통합
  - 일반적인 디버깅 시나리오와 해결 방법

**모듈 04 - 실전 구현**
- **pagination/README.md**: 새 페이지 매김 구현 가이드
  - Python, TypeScript, Java의 커서 기반 페이지 매김 패턴
  - 클라이언트 측 페이지 매김 처리
  - 커서 설계 전략 (불투명 방식과 구조화 방식)
  - 성능 최적화 권장 사항

**모듈 05 - 고급 주제**
- **mcp-protocol-features/README.md**: 새 프로토콜 기능 심층 분석
  - 진행률 알림 구현
  - 요청 취소 패턴
  - URI 패턴을 사용하는 리소스 템플릿
  - 서버 수명 주기 관리
  - 로깅 수준 제어
  - JSON-RPC 코드별 오류 처리 패턴

#### 탐색 기능 수정 (24개 이상의 파일 업데이트)

**주요 모듈 README**
 이제 첫 번째 강의와 다음 모듈 모두에 링크합니다

**02-Security 하위 파일**
- 보안 보충 문서 5개 모두에 이제 "다음 내용" 탐색 기능을 추가했습니다:

**09-CaseStudy 파일**
- 이제 모든 사례 연구 파일에 순차 탐색 기능을 추가했습니다:

**10-StreamliningAI 랩**
모듈 10 개요와 모듈 11에 다음 내용 섹션을 추가했습니다

#### 코드 및 콘텐츠 수정

**SDK 및 종속성 업데이트**
비어 있던 openai 버전을 수정했습니다 `^4.95.0`
SDK를 업데이트했습니다 `^1.8.0` 에서 `>=1.26.0`
mcp 버전 고정 값을 업데이트했습니다 `>=1.26.0`

**코드 수정**
잘못된 모델을 수정했습니다 `gpt-4o-mini` 에서 `gpt-4.1-mini`

**콘텐츠 수정**
잘못된 링크를 수정했습니다 `READMEmd` → `README.md`, 교육과정 헤더를 수정하고 `Module 1-3` → `Module 0-3`, 대소문자를 구분하는 경로를 수정했습니다
손상된 사례 연구 5 중복 콘텐츠 제거

**초보자 안내 개선**
초보자를 위한 적절한 소개, 학습 목표 및 사전 요구 사항을 추가했습니다

#### 교육과정 업데이트

**기본 README.md**
- 다음 항목을 추가했습니다: 3.12 (MCP 호스트), 3.13 (MCP Inspector), 4.1 (페이지 매김), 5.16 (프로토콜 기능) 교육과정 표에 추가

**모듈 README**
강의 목록에 강의 12 및 13 추가
페이지 매김 링크가 포함된 실전 가이드 섹션 추가
강의 5.15 추가 (사용자 지정 전송) 및 5.16 추가 (프로토콜 기능)

**study_guide.md**
- MCP 호스트 설정, MCP Inspector, 페이지 매김 전략, 프로토콜 기능 심층 분석 등 새 주제를 모두 반영해 마인드맵을 업데이트했습니다

## 2026년 1월 28일

### MCP 사양 2025-11-25 준수 검토

#### 핵심 개념 보강 (01-CoreConcepts/)
- **새 클라이언트 프리미티브 - Roots**: 서버가 파일 시스템 경계와 접근 권한을 이해하도록 하는 Roots 클라이언트 프리미티브에 관한 포괄적인 문서를 추가했습니다
- **도구 주석**: 도구 동작 주석에 관한 문서를 추가했습니다 (`readOnlyHint`, `destructiveHint`) 도구 실행 결정을 개선하기 위한
- **샘플링에서 도구 호출**: 샘플링 문서를 업데이트하여 다음을 포함했습니다 `tools` 및 `toolChoice` 샘플링 요청 중 모델 기반 도구 호출을 위한 매개변수
- **URL 모드 정보 요청**: 서버가 시작하는 외부 웹 상호 작용을 위한 URL 기반 정보 요청에 관한 문서를 추가했습니다
- **작업 (실험적)**: 내구성 있는 실행 래퍼와 지연된 결과 검색을 위한 실험적 Tasks 기능을 문서화하는 새 섹션 추가
- **아이콘 지원**: 도구, 리소스, 리소스 템플릿 및 프롬프트에 추가 메타데이터로 아이콘을 포함할 수 있음을 명시

#### 문서 업데이트
- **README.md**: MCP 사양 2025-11-25 버전 참조 및 날짜 기반 버전 관리 설명 추가
- **study_guide.md**: 핵심 개념 섹션에 Tasks 및 Tool Annotations를 포함하도록 커리큘럼 맵 업데이트, 문서 타임스탬프 갱신

#### 사양 준수 검증
- **프로토콜 버전**: 모든 문서에서 현재 MCP 사양 2025-11-25를 참조하는지 확인
- **아키텍처 정렬**: 2계층 아키텍처 확인 (데이터 계층 + 전송 계층) 문서 정확성
- **프리미티브 문서**: 서버 프리미티브 검증 (리소스, 프롬프트, 도구) 및 클라이언트 프리미티브 (샘플링, 엘리시테이션, 로깅, 루트)
- **전송 메커니즘**: STDIO 및 Streamable HTTP 전송 문서의 정확성 확인
- **보안 지침**: 현재 MCP 보안 모범 사례 문서와의 일치 확인

#### 문서화된 MCP 2025-11-25 주요 기능
- **OpenID Connect 검색**: OIDC를 통한 인증 서버 검색
- **OAuth 클라이언트 ID 메타데이터 문서**: 권장 클라이언트 등록 메커니즘
- **JSON Schema 2020-12**: MCP 스키마 정의의 기본 방언
- **SDK 계층화 시스템**: SDK 기능 지원 및 유지 관리 요구 사항 공식화
- **거버넌스 구조**: MCP 거버넌스의 작업 그룹 및 관심 그룹 공식화

### 보안 문서 대규모 업데이트 (02-Security/)

#### MCP Security Summit 워크숍 (Sherpa) 통합
- **새로운 실습 교육 자료**: 다음을 포괄적으로 통합 [MCP Security Summit 워크숍 (Sherpa)](https://azure-samples.github.io/sherpa/) 전체 보안 문서에 적용
- **원정 경로 범위**: 베이스 캠프에서 정상까지의 캠프 간 전체 진행 경로 문서화
- **OWASP 정렬**: 모든 보안 지침을 이제 OWASP MCP Azure Security Guide의 위험 항목에 매핑

#### OWASP MCP Top 10 통합
- **새 섹션**: Azure 완화 방안이 포함된 OWASP MCP Top 10 보안 위험 표를 기본 Security README에 추가
- **위험 기반 문서**: 각 보안 영역에 OWASP MCP 위험 참조를 포함하도록 mcp-security-controls-2025.md 업데이트
- **참조 아키텍처**: OWASP MCP Azure Security Guide 참조 아키텍처 및 구현 패턴 링크 추가

#### 보안 파일 업데이트
- **README.md**: Sherpa 워크숍 개요, 원정 경로 표, OWASP MCP Top 10 위험 요약 및 실습 교육 섹션 추가
- **mcp-security-controls-2025.md**: 머리글을 2026년 2월로 업데이트하고 OWASP 위험 참조 추가 (MCP01-MCP08), 사양 버전 불일치 수정
- **mcp-security-best-practices-2025.md**: Sherpa 및 OWASP 리소스 섹션 추가, 타임스탬프 업데이트
- **mcp-best-practices.md**: Sherpa 및 OWASP 링크가 포함된 실습 교육 섹션 추가
- **azure-content-safety-implementation.md**: OWASP MCP06 참조, Sherpa 캠프 3 정렬 및 추가 리소스 섹션 추가

#### 새 리소스 링크 추가
- [MCP Security Summit 워크숍 (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- 개별 OWASP MCP 위험 페이지 (MCP01-MCP10)

### 커리큘럼 전반의 MCP 사양 2025-11-25 정렬

#### 모듈 03 - 시작하기
- **SDK 문서**: 공식 SDK 목록에 Go SDK 추가, 모든 SDK 참조를 MCP 사양 2025-11-25에 맞게 업데이트
- **전송 방식 명확화**: STDIO 및 HTTP Streaming 전송 설명을 명시적인 사양 참조와 함께 업데이트

#### 모듈 04 - 실용적 구현
- **SDK 업데이트**: Go SDK 추가, 사양 버전 참조를 포함하도록 SDK 목록 업데이트
- **권한 부여 사양**: MCP 권한 부여 사양 링크를 최신 2025-11-25 버전으로 업데이트

#### 모듈 05 - 고급 주제
- **새 기능**: 새 MCP 사양 2025-11-25 기능에 관한 참고 사항 추가 (Tasks, Tool Annotations, URL Mode Elicitation, Roots)
- **보안 리소스**: 추가 참조에 OWASP MCP Top 10 및 Sherpa 워크숍 링크 추가

#### 모듈 06 - 커뮤니티 기여
- **SDK 목록**: Swift 및 Rust SDK 추가, 사양 링크를 2025-11-25로 업데이트
- **사양 참조**: MCP 사양 링크를 사양 URL로 직접 연결되도록 업데이트

#### 모듈 07 - 초기 도입에서 얻은 교훈
- **리소스 업데이트**: 추가 리소스에 MCP 사양 2025-11-25 링크 및 OWASP MCP Top 10 추가

#### 모듈 08 - 모범 사례
- **사양 버전**: MCP 사양 참조를 2025-11-25로 업데이트
- **보안 리소스**: 추가 참조에 OWASP MCP Top 10 및 Sherpa 워크숍 추가

#### 모듈 10 - AI 워크플로 간소화
- **배지 업데이트**: MCP 버전 배지를 SDK 버전에서 (1.9.3) 사양 버전으로 변경 (2025-11-25)
- **리소스 링크**: MCP 사양 링크 업데이트, OWASP MCP Top 10 추가

#### 모듈 11 - MCP 서버 실습 랩
- **사양 참조**: MCP 사양 링크를 2025-11-25 버전으로 업데이트
- **보안 리소스**: 공식 리소스에 OWASP MCP Top 10 추가

## 2025년 12월 18일

### 보안 문서 업데이트 - MCP 사양 2025-11-25

#### MCP 보안 모범 사례 (02-Security/mcp-best-practices.md) - 사양 버전 업데이트
- **프로토콜 버전 업데이트**: 최신 MCP 사양 2025-11-25를 참조하도록 업데이트 (2025년 11월 25일 릴리스)
  - 모든 사양 버전 참조를 2025-06-18에서 2025-11-25로 업데이트
  - 문서 날짜 참조를 2025년 8월 18일에서 2025년 12월 18일로 업데이트
  - 모든 사양 URL이 현재 문서를 가리키는지 확인
- **콘텐츠 검증**: 최신 표준을 기준으로 보안 모범 사례를 종합적으로 검증
  - **Microsoft 보안 솔루션**: Prompt Shields의 최신 용어와 링크 확인 (이전 명칭은 "탈옥 위험 감지"), Azure Content Safety, Microsoft Entra ID 및 Azure Key Vault
  - **OAuth 2.1 보안**: 최신 OAuth 보안 모범 사례와의 일치 확인
  - **OWASP 표준**: OWASP Top 10 for LLMs 참조가 최신 상태인지 검증
  - **Azure 서비스**: 모든 Microsoft Azure 문서 링크와 모범 사례 확인
- **표준 정렬**: 참조된 모든 보안 표준이 최신 상태인지 확인
  - NIST AI 위험 관리 프레임워크
  - ISO 27001:2022
  - OAuth 2.1 보안 모범 사례
  - Azure 보안 및 규정 준수 프레임워크
- **구현 리소스**: 모든 구현 가이드 링크와 리소스 검증
  - Azure API Management 인증 패턴
  - Microsoft Entra ID 통합 가이드
  - Azure Key Vault 비밀 관리
  - DevSecOps 파이프라인 및 모니터링 솔루션

### 문서 품질 보증
- **사양 준수**: 모든 필수 MCP 보안 요구 사항이 (반드시/반드시 ... 않아야 함) 최신 사양을 준수하도록 확인
- **리소스 최신성**: Microsoft 문서, 보안 표준 및 구현 가이드에 대한 모든 외부 링크 확인
- **모범 사례 범위**: 인증, 권한 부여, AI 관련 위협, 공급망 보안 및 엔터프라이즈 패턴을 포괄적으로 다루는지 확인

## 2025년 10월 6일

### 시작하기 섹션 확장 – 고급 서버 사용 및 간단한 인증

#### 고급 서버 사용 (03-GettingStarted/10-advanced)
- **새 장 추가**: 일반 서버 아키텍처와 저수준 서버 아키텍처를 모두 다루는 고급 MCP 서버 사용에 대한 포괄적인 가이드 소개.
  - **일반 서버와 저수준 서버 비교**: 두 접근 방식에 대한 Python 및 TypeScript의 상세 비교와 코드 예제.
  - **핸들러 기반 설계**: 확장 가능하고 유연한 서버 구현을 위한 핸들러 기반 도구/리소스/및 프롬프트 관리 설명.
  - **실용적인 패턴**: 고급 기능 및 아키텍처에 저수준 서버 패턴이 유용한 실제 시나리오.

#### 간단한 인증 (03-GettingStarted/11-simple-auth)
- **새 장 추가**: MCP 서버에서 간단한 인증을 구현하는 단계별 가이드.
  - **인증 개념**: 인증과 권한 부여, 자격 증명 처리에 대한 명확한 설명.
  - **기본 인증 구현**: Python 기반 미들웨어 인증 패턴 (Starlette) 및 TypeScript (Express)의 코드 예제 포함.
  - **고급 보안으로의 발전**: 간단한 인증으로 시작해 OAuth 2.1 및 RBAC로 발전하는 방법과 고급 보안 모듈 참조를 안내.

이러한 추가 사항은 더욱 견고하고 안전하며 유연한 MCP 서버 구현을 구축하기 위한 실용적인 실습 지침을 제공하여, 기초 개념과 고급 프로덕션 패턴을 연결합니다.

## 2025년 9월 29일

### MCP 서버 데이터베이스 통합 랩 - 종합 실습 학습 경로

#### 11-MCPServerHandsOnLabs - 새로 추가된 완전한 데이터베이스 통합 커리큘럼
- **13개 랩으로 구성된 완전한 학습 경로**: PostgreSQL 데이터베이스 통합을 통해 프로덕션 준비가 된 MCP 서버를 구축하는 포괄적인 실습 커리큘럼 추가
  - **실제 구현**: 엔터프라이즈급 패턴을 보여주는 Zava Retail 분석 사용 사례
  - **체계적인 학습 진행**:
    - **랩 00-03: 기초** - 소개, 핵심 아키텍처, 보안 및 멀티테넌시, 환경 설정
    - **랩 04-06: MCP 서버 구축** - 데이터베이스 설계 및 스키마, MCP 서버 구현, 도구 개발  
    - **랩 07-09: 고급 기능** - 시맨틱 검색 통합, 테스트 및 디버깅, VS Code 통합
    - **랩 10-12: 프로덕션 및 모범 사례** - 배포 전략, 모니터링 및 관측 가능성, 모범 사례 및 최적화
  - **엔터프라이즈 기술**: FastMCP 프레임워크, pgvector를 사용하는 PostgreSQL, Azure OpenAI 임베딩, Azure Container Apps, Application Insights
  - **고급 기능**: 행 수준 보안 (RLS), 시맨틱 검색, 멀티테넌트 데이터 액세스, 벡터 임베딩, 실시간 모니터링

#### 용어 표준화 - 모듈에서 랩으로 전환
- **포괄적인 문서 업데이트**: 11-MCPServerHandsOnLabs의 모든 README 파일에서 "Module" 대신 "Lab" 용어를 사용하도록 체계적으로 업데이트
  - **섹션 제목**: 13개 랩 전체에서 "이 모듈에서 다루는 내용"을 "이 랩에서 다루는 내용"으로 업데이트
  - **콘텐츠 설명**: 문서 전반에서 "이 모듈은 ... 제공합니다"를 "이 랩은 ... 제공합니다"로 변경
  - **학습 목표**: "이 모듈을 마치면..."을 "이 랩을 마치면..."으로 업데이트 
  - **탐색 링크**: 상호 참조 및 탐색에서 모든 "Module XX:" 참조를 "Lab XX:"로 변경
  - **완료 추적**: "이 모듈을 완료한 후..."를 "이 랩을 완료한 후..."로 업데이트
  - **기술 참조 유지**: 구성 파일의 Python 모듈 참조 유지 (예: `"module": "mcp_server.main"`)

#### 학습 가이드 개선 (study_guide.md)
- **시각적 커리큘럼 맵**: 종합적인 랩 구조 시각화와 함께 새로운 "11. 데이터베이스 통합 랩" 섹션 추가
- **리포지토리 구조**: 상세한 11-MCPServerHandsOnLabs 설명을 포함하도록 주요 섹션 수를 10개에서 11개로 업데이트
- **학습 경로 안내**: 섹션 00-11을 다루도록 탐색 지침 개선
- **기술 범위**: FastMCP, PostgreSQL 및 Azure 서비스 통합 세부 정보 추가
- **학습 성과**: 프로덕션 준비 서버 개발, 데이터베이스 통합 패턴 및 엔터프라이즈 보안 강조

#### 기본 README 구조 개선
- **랩 기반 용어**: 11-MCPServerHandsOnLabs의 기본 README.md를 일관되게 "Lab" 구조를 사용하도록 업데이트
- **학습 경로 구성**: 기초 개념부터 고급 구현을 거쳐 프로덕션 배포까지 명확하게 진행
- **실제 적용 중점**: 엔터프라이즈급 패턴과 기술을 활용한 실용적인 실습 학습 강조

### 문서 품질 및 일관성 개선
- **실습 학습 강조**: 문서 전반에서 실용적인 랩 기반 접근 방식 강화
- **엔터프라이즈 패턴 중점**: 프로덕션 준비 구현 및 엔터프라이즈 보안 고려 사항 강조
- **기술 통합**: 최신 Azure 서비스 및 AI 통합 패턴을 포괄적으로 다룸
- **학습 진행**: 기본 개념부터 프로덕션 배포까지 명확하고 체계적인 경로

## 2025년 9월 26일

### 사례 연구 개선 - GitHub MCP Registry 통합

#### 사례 연구 (09-CaseStudy/) - 생태계 개발 중점
- **README.md**: 포괄적인 GitHub MCP Registry 사례 연구를 대폭 확장
  - **GitHub MCP Registry 사례 연구**: 2025년 9월 GitHub MCP Registry 출시를 살펴보는 새로운 종합 사례 연구
    - **문제 분석**: MCP 서버 검색 및 배포의 파편화 문제에 대한 상세한 검토
    - **솔루션 아키텍처**: VS Code 원클릭 설치 기능을 제공하는 GitHub의 중앙 집중식 레지스트리 접근 방식
    - **비즈니스 영향**: 개발자 온보딩 및 생산성의 측정 가능한 개선
    - **전략적 가치**: 모듈식 에이전트 배포 및 도구 간 상호 운용성에 중점
    - **생태계 개발**: 에이전트 통합을 위한 기반 플랫폼으로 자리매김
  - **개선된 사례 연구 구조**: 일관된 형식과 포괄적인 설명을 적용해 7개 사례 연구 모두 업데이트
    - Azure AI Travel Agents: 멀티 에이전트 오케스트레이션 강조
    - Azure DevOps Integration: 워크플로 자동화 중점
    - 실시간 문서 검색: Python 콘솔 클라이언트 구현
    - 대화형 학습 계획 생성기: Chainlit 대화형 웹 앱
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **종합적인 결론**: 여러 MCP 구현 차원에 걸친 7가지 사례 연구를 강조하도록 결론 섹션을 다시 작성했습니다
    - 엔터프라이즈 통합, 다중 에이전트 오케스트레이션, 개발자 생산성
    - 생태계 개발 및 교육용 애플리케이션 분류
    - 아키텍처 패턴, 구현 전략 및 모범 사례에 대한 통찰을 강화했습니다
    - MCP가 성숙하고 프로덕션에 바로 사용할 수 있는 프로토콜임을 강조했습니다

#### 학습 가이드 업데이트 (study_guide.md)
- **시각적 커리큘럼 맵**: 사례 연구 섹션에 GitHub MCP Registry를 포함하도록 마인드맵을 업데이트했습니다
- **사례 연구 설명**: 일반적인 설명을 7가지 포괄적인 사례 연구의 세부 항목으로 개선했습니다
- **리포지토리 구조**: 구체적인 구현 세부 정보와 함께 포괄적인 사례 연구를 다루도록 섹션 10을 업데이트했습니다
- **변경 로그 통합**: GitHub MCP Registry 추가와 사례 연구 개선 사항을 기록하는 2025년 9월 26일 항목을 추가했습니다
- **날짜 업데이트**: 최신 개정 내용을 반영하도록 바닥글 타임스탬프를 업데이트했습니다 (2025년 9월 26일)

### 문서 품질 개선
- **일관성 개선**: 7가지 사례 모두의 형식과 구조를 표준화했습니다
- **포괄적인 범위**: 사례 연구에서 엔터프라이즈, 개발자 생산성 및 생태계 개발 시나리오를 다룹니다
- **전략적 포지셔닝**: 에이전트 시스템 배포를 위한 기반 플랫폼으로서 MCP의 역할을 더욱 강조했습니다
- **리소스 통합**: 추가 리소스에 GitHub MCP Registry 링크를 포함하도록 업데이트했습니다

## 2025년 9월 15일

### 고급 주제 확장 - 사용자 지정 전송 및 컨텍스트 엔지니어링

#### MCP 사용자 지정 전송 (05-AdvancedTopics/mcp-transport/) - 새로운 고급 구현 가이드
- **README.md**: 사용자 지정 MCP 전송 메커니즘의 전체 구현 가이드
  - **Azure Event Grid 전송**: 서버리스 이벤트 기반 전송의 포괄적인 구현
    - C#, Azure Functions 통합을 포함한 TypeScript 및 Python 예제
    - 확장 가능한 MCP 솔루션을 위한 이벤트 기반 아키텍처 패턴
    - 웹후크 수신기 및 푸시 기반 메시지 처리
  - **Azure Event Hubs 전송**: 고처리량 스트리밍 전송 구현
    - 저지연 시나리오를 위한 실시간 스트리밍 기능
    - 파티셔닝 전략 및 체크포인트 관리
    - 메시지 일괄 처리 및 성능 최적화
  - **엔터프라이즈 통합 패턴**: 프로덕션에 바로 사용할 수 있는 아키텍처 예제
    - 여러 Azure Functions에 걸친 분산 MCP 처리
    - 여러 전송 유형을 결합한 하이브리드 전송 아키텍처
    - 메시지 내구성, 안정성 및 오류 처리 전략
  - **보안 및 모니터링**: Azure Key Vault 통합 및 관찰 가능성 패턴
    - 관리 ID 인증 및 최소 권한 액세스
    - Application Insights 원격 분석 및 성능 모니터링
    - 회로 차단기 및 내결함성 패턴
  - **테스트 프레임워크**: 사용자 지정 전송을 위한 포괄적인 테스트 전략
    - 테스트 대역 및 모킹 프레임워크를 사용한 단위 테스트
    - Azure Test Containers를 사용한 통합 테스트
    - 성능 및 부하 테스트 고려 사항

#### 컨텍스트 엔지니어링 (05-AdvancedTopics/mcp-contextengineering/) - 새롭게 부상하는 AI 분야
- **README.md**: 새롭게 부상하는 분야인 컨텍스트 엔지니어링에 대한 포괄적인 탐구
  - **핵심 원칙**: 완전한 컨텍스트 공유, 작업 의사 결정 인식 및 컨텍스트 윈도 관리
  - **MCP 프로토콜과의 연계**: MCP 설계가 컨텍스트 엔지니어링의 과제를 해결하는 방식
    - 컨텍스트 윈도 제한 및 점진적 로드 전략
    - 관련성 판단 및 동적 컨텍스트 검색
    - 멀티모달 컨텍스트 처리 및 보안 고려 사항
  - **구현 접근 방식**: 단일 스레드 아키텍처와 다중 에이전트 아키텍처 비교
    - 컨텍스트 분할 및 우선순위 지정 기법
    - 점진적 컨텍스트 로드 및 압축 전략
    - 계층형 컨텍스트 접근 방식 및 검색 최적화
  - **측정 프레임워크**: 컨텍스트 효과 평가를 위한 새로운 지표
    - 입력 효율성, 성능, 품질 및 사용자 경험 고려 사항
    - 컨텍스트 최적화를 위한 실험적 접근 방식
    - 실패 분석 및 개선 방법론

#### 커리큘럼 탐색 업데이트 (README.md)
- **개선된 모듈 구조**: 새로운 고급 주제를 포함하도록 커리큘럼 표를 업데이트했습니다
  - 컨텍스트 엔지니어링 (5.14) 및 사용자 지정 전송 (5.15) 항목을 추가했습니다
  - 모든 모듈에 일관된 형식과 탐색 링크를 적용했습니다
  - 현재 콘텐츠 범위를 반영하도록 설명을 업데이트했습니다

### 디렉터리 구조 개선
- **이름 표준화**: 다른 고급 주제 폴더와 일관성을 유지하도록 "mcp transport"를 "mcp-transport"로 이름을 변경했습니다
- **콘텐츠 구성**: 모든 05-AdvancedTopics 폴더가 이제 일관된 이름 지정 패턴을 따릅니다 (mcp-[topic])

### 문서 품질 개선
- **MCP 사양과의 연계**: 모든 신규 콘텐츠에서 최신 MCP Specification 2025-06-18을 참조합니다
- **다국어 예제**: 포괄적인 코드 예제: C#, TypeScript 및 Python
- **엔터프라이즈 중심**: 전반에 걸쳐 프로덕션에 바로 사용할 수 있는 패턴과 Azure 클라우드 통합을 다룹니다
- **시각적 문서**: 아키텍처 및 흐름 시각화를 위한 Mermaid 다이어그램

## 2025년 8월 18일

### 문서 전면 업데이트 - MCP 2025-06-18 표준

#### MCP 보안 모범 사례 (02-Security/) - 전면 현대화
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: MCP Specification 2025-06-18에 맞춰 전면 재작성했습니다
  - **필수 요구 사항**: 공식 사양의 명시적인 MUST/및 MUST NOT 요구 사항을 시각적 표시와 함께 추가했습니다
  - **12가지 핵심 보안 관행**: 15개 항목 목록을 포괄적인 보안 도메인으로 재구성했습니다
    - 외부 ID 공급자 통합을 포함한 토큰 보안 및 인증
    - 암호화 요구 사항을 포함한 세션 관리 및 전송 보안
    - Microsoft Prompt Shields 통합을 포함한 AI 특화 위협 방어
    - 최소 권한 원칙을 적용한 액세스 제어 및 권한
    - Azure Content Safety 통합을 포함한 콘텐츠 안전 및 모니터링
    - 포괄적인 구성 요소 검증을 포함한 공급망 보안
    - PKCE 구현을 통한 OAuth 보안 및 혼동된 대리인 방지
    - 자동화 기능을 포함한 인시던트 대응 및 복구
    - 규제 준수를 반영한 컴플라이언스 및 거버넌스
    - 제로 트러스트 아키텍처를 적용한 고급 보안 제어
    - 포괄적인 솔루션을 포함한 Microsoft 보안 에코시스템 통합
    - 적응형 관행을 통한 지속적인 보안 발전
  - **Microsoft 보안 솔루션**: Prompt Shields, Azure Content Safety, Entra ID 및 GitHub Advanced Security에 대한 통합 지침을 강화했습니다
  - **구현 리소스**: 공식 MCP 문서, Microsoft 보안 솔루션, 보안 표준 및 구현 가이드별로 포괄적인 리소스 링크를 분류했습니다

#### 고급 보안 제어 (02-Security/) - 엔터프라이즈 구현
- **MCP-SECURITY-CONTROLS-2025.md**: 엔터프라이즈급 보안 프레임워크로 전면 개편했습니다
  - **9가지 포괄적인 보안 도메인**: 기본적인 제어에서 상세한 엔터프라이즈 프레임워크로 확장했습니다
    - Microsoft Entra ID 통합을 통한 고급 인증 및 권한 부여
    - 포괄적인 검증을 적용한 토큰 보안 및 전달 방지 제어
    - 세션 탈취 방지 기능을 포함한 세션 보안 제어
    - 프롬프트 인젝션 및 도구 오염 방지를 포함한 AI 특화 보안 제어
    - OAuth 프록시 보안을 통한 혼동된 대리인 공격 방지
    - 샌드박싱 및 격리를 통한 도구 실행 보안
    - 종속성 검증을 포함한 공급망 보안 제어
    - SIEM 통합을 통한 모니터링 및 탐지 제어
    - 자동화 기능을 포함한 인시던트 대응 및 복구
  - **구현 예제**: 상세한 YAML 구성 블록 및 코드 예제를 추가했습니다
  - **Microsoft 솔루션 통합**: Azure 보안 서비스, GitHub Advanced Security 및 엔터프라이즈 ID 관리에 대한 포괄적인 내용을 다룹니다

#### 고급 주제 보안 (05-AdvancedTopics/mcp-security/) - 프로덕션에 바로 사용할 수 있는 구현
- **README.md**: 엔터프라이즈 보안 구현을 위해 전면 재작성했습니다
  - **최신 사양과의 연계**: 필수 보안 요구 사항을 포함하도록 MCP Specification 2025-06-18에 맞게 업데이트했습니다
  - **강화된 인증**: 포괄적인 .NET 및 Java Spring Security 예제를 통한 Microsoft Entra ID 통합
  - **AI 보안 통합**: 상세한 Python 예제를 활용한 Microsoft Prompt Shields 및 Azure Content Safety 구현
  - **고급 위협 완화**: 다음 항목에 대한 포괄적인 구현 예제
    - PKCE 및 사용자 동의 검증을 통한 혼동된 대리인 공격 방지
    - 대상 그룹 검증 및 안전한 토큰 관리를 통한 토큰 전달 방지
    - 암호화 바인딩 및 행동 분석을 통한 세션 탈취 방지
  - **엔터프라이즈 보안 통합**: Azure Application Insights 모니터링, 위협 탐지 파이프라인 및 공급망 보안
  - **구현 체크리스트**: 필수 보안 제어와 권장 보안 제어를 명확히 구분하고 Microsoft 보안 에코시스템의 이점을 설명합니다

### 문서 품질 및 표준 연계
- **사양 참조**: 모든 참조를 최신 MCP Specification 2025-06-18로 업데이트했습니다
- **Microsoft 보안 에코시스템**: 모든 보안 문서 전반에 통합 지침을 강화했습니다
- **실용적인 구현**: 엔터프라이즈 패턴을 포함하는 .NET, Java 및 Python의 상세한 코드 예제를 추가했습니다
- **리소스 구성**: 공식 문서, 보안 표준 및 구현 가이드를 포괄적으로 분류했습니다
- **시각적 표시**: 필수 요구 사항과 권장 관행을 명확히 표시했습니다


#### 핵심 개념 (01-CoreConcepts/) - 전면 현대화
- **프로토콜 버전 업데이트**: 날짜 기반 버전 관리를 적용한 최신 MCP Specification 2025-06-18을 참조하도록 업데이트했습니다 (YYYY-MM-DD 형식)
- **아키텍처 개선**: 현재 MCP 아키텍처 패턴을 반영하도록 호스트, 클라이언트 및 서버 설명을 개선했습니다
  - 호스트는 이제 여러 MCP 클라이언트 연결을 조정하는 AI 애플리케이션으로 명확히 정의됩니다
  - 클라이언트는 일대일 서버 관계를 유지하는 프로토콜 커넥터로 설명됩니다
  - 서버 설명에 로컬 및 원격 배포 시나리오를 추가했습니다
- **프리미티브 재구성**: 서버 및 클라이언트 프리미티브를 전면 개편했습니다
  - 서버 프리미티브: 리소스 (데이터 소스), 프롬프트 (템플릿), 도구 (실행 가능한 함수) 에 대해 상세한 설명과 예제를 제공합니다
  - 클라이언트 프리미티브: 샘플링 (LLM 완성), 엘리시테이션 (사용자 입력), 로깅 (디버깅/모니터링)
  - 최신 검색 (`*/list`), 검색 (`*/get`)및 실행 (`*/call`) 메서드 패턴을 반영하도록 업데이트했습니다
- **프로토콜 아키텍처**: 2계층 아키텍처 모델을 도입했습니다
  - 데이터 계층: 수명 주기 관리 및 프리미티브를 갖춘 JSON-RPC 2.0 기반
  - 전송 계층: STDIO (로컬) 및 SSE를 사용하는 Streamable HTTP (원격) 전송 메커니즘
- **보안 프레임워크**: 명시적인 사용자 동의, 데이터 개인정보 보호, 도구 실행 안전성 및 전송 계층 보안을 포함하는 포괄적인 보안 원칙
- **통신 패턴**: 초기화, 검색, 실행 및 알림 흐름을 보여주도록 프로토콜 메시지를 업데이트했습니다
- **코드 예제**: 다국어 예제를 새로 정비했습니다 (.NET, Java, Python, JavaScript) 최신 MCP SDK 패턴을 반영하도록 업데이트했습니다

#### 보안 (02-Security/) - 포괄적인 보안 전면 개편  
- **표준 연계**: MCP Specification 2025-06-18의 보안 요구 사항과 완전히 일치시켰습니다
- **인증 방식의 발전**: 사용자 지정 OAuth 서버에서 외부 ID 공급자 위임으로의 발전 과정을 문서화했습니다 (Microsoft Entra ID)
- **AI 특화 위협 분석**: 최신 AI 공격 벡터에 대한 내용을 강화했습니다
  - 실제 사례를 포함한 상세한 프롬프트 인젝션 공격 시나리오
  - 도구 오염 메커니즘 및 "미끼 바꾸기(rug pull)" 공격 패턴
  - 컨텍스트 윈도 오염 및 모델 혼란 공격
- **Microsoft AI 보안 솔루션**: Microsoft 보안 에코시스템을 포괄적으로 다룹니다
  - 고급 탐지, 강조 표시 및 구분 기법을 적용한 AI Prompt Shields
  - Azure Content Safety 통합 패턴
  - 공급망 보호를 위한 GitHub Advanced Security
- **고급 위협 완화**: 다음에 대한 상세한 보안 제어
  - MCP 특화 공격 시나리오 및 암호화된 세션 ID 요구 사항을 통한 세션 탈취
  - 명시적인 동의 요구 사항을 적용한 MCP 프록시 시나리오의 혼동된 대리인 문제
  - 필수 검증 제어를 통한 토큰 전달 취약점
- **공급망 보안**: 기반 모델, 임베딩 서비스, 컨텍스트 공급자 및 타사 API를 포함하도록 AI 공급망 범위를 확장했습니다
- **기반 보안**: 제로 트러스트 아키텍처 및 Microsoft 보안 에코시스템을 포함한 엔터프라이즈 보안 패턴과의 통합을 강화했습니다
- **리소스 구성**: 유형별로 포괄적인 리소스 링크를 분류했습니다 (공식 문서, 표준, 연구, Microsoft 솔루션, 구현 가이드)

### 문서 품질 개선
- **체계적인 학습 목표**: 구체적이고 실행 가능한 성과를 포함하도록 학습 목표를 개선했습니다 
- **상호 참조**: 관련 보안 주제와 핵심 개념 주제를 연결하는 링크를 추가했습니다
- **최신 정보**: 모든 날짜 참조 및 사양 링크를 최신 표준에 맞게 업데이트했습니다
- **구현 지침**: 두 섹션 전반에 구체적이고 실행 가능한 구현 지침을 추가했습니다

## 2025년 7월 16일

### README 및 탐색 개선
- README.md의 커리큘럼 탐색 구조를 전면 재설계했습니다
- 다음 항목을 대체했습니다 `<details>` 태그를 더 접근하기 쉬운 표 형식으로 변경했습니다
- 새로운 "alternative_layouts" 폴더에 대체 레이아웃 옵션을 만들었습니다
- 카드형, 탭형 및 아코디언형 탐색 예제를 추가했습니다
- 최신 파일을 모두 포함하도록 리포지토리 구조 섹션을 업데이트했습니다
- 명확한 권장 사항을 포함하도록 "이 커리큘럼 사용 방법" 섹션을 개선했습니다
- 올바른 URL을 가리키도록 MCP 사양 링크를 업데이트했습니다
- 컨텍스트 엔지니어링 섹션을 추가했습니다 (5.14) 커리큘럼 구조에

### 학습 가이드 업데이트
- 현재 리포지토리 구조에 맞도록 학습 가이드를 전면 개정했습니다
- MCP 클라이언트 및 도구, 인기 MCP 서버에 대한 새 섹션을 추가했습니다
- 모든 주제를 정확히 반영하도록 시각적 커리큘럼 맵을 업데이트했습니다
- 모든 전문 분야를 다루도록 고급 주제 설명을 개선했습니다
- 실제 예제를 반영하도록 사례 연구 섹션을 업데이트했습니다
- 이 포괄적인 변경 로그를 추가했습니다

### 커뮤니티 기여 (06-CommunityContributions/)
- 이미지 생성을 위한 MCP 서버에 대한 상세한 정보를 추가했습니다
- VSCode에서 Claude를 사용하는 방법에 대한 포괄적인 섹션을 추가했습니다
- Cline 터미널 클라이언트 설정 및 사용 지침을 추가했습니다
- 인기 있는 클라이언트 옵션을 모두 포함하도록 MCP 클라이언트 섹션을 업데이트했습니다
- 더 정확한 코드 샘플을 사용하도록 기여 예제를 개선했습니다

### 고급 주제 (05-AdvancedTopics/)
- 일관된 이름 지정으로 모든 전문 주제 폴더를 구성했습니다
- 컨텍스트 엔지니어링 자료와 예제를 추가했습니다
- Foundry 에이전트 통합 문서를 추가했습니다
- Entra ID 보안 통합 문서를 개선했습니다

## 2025년 6월 11일

### 최초 작성
- MCP for Beginners 교육 과정의 첫 번째 버전 출시
- 10개 주요 섹션 모두의 기본 구조 생성
- 탐색을 위한 시각적 교육 과정 지도 추가
- 여러 프로그래밍 언어로 작성된 초기 샘플 프로젝트 추가

### 시작하기 (03-GettingStarted/)
- 첫 번째 서버 구현 예제 생성
- 클라이언트 개발 지침 추가
- LLM 클라이언트 통합 지침 포함
- VS Code 통합 문서 추가
- 서버 전송 이벤트 구현 (SSE) 서버 예제

### 핵심 개념 (01-CoreConcepts/)
- 클라이언트-서버 아키텍처에 대한 자세한 설명 추가
- 주요 프로토콜 구성 요소에 관한 문서 작성
- MCP의 메시징 패턴 문서화

## 2025년 5월 23일

### 저장소 구조
- 기본 폴더 구조로 저장소 초기화
- 각 주요 섹션의 README 파일 작성
- 번역 인프라 구축
- 이미지 자료 및 다이어그램 추가

### 문서
- 교육 과정 개요를 담은 초기 README.md 작성
- 추가했습니다 CODE_OF_CONDUCT.md 및 SECURITY.md
- 도움말을 받는 방법을 안내하는 SUPPORT.md 작성
- 예비 학습 가이드 구조 생성

## 2025년 4월 15일

### 계획 및 프레임워크
- MCP for Beginners 교육 과정의 초기 계획 수립
- 학습 목표와 대상 독자 정의
- 교육 과정의 10개 섹션 구조 개요 작성
- 예제와 사례 연구를 위한 개념적 프레임워크 개발
- 주요 개념을 위한 초기 프로토타입 예제 작성

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->