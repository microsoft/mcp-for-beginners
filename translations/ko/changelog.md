# 변경 기록: 초보자를 위한 MCP 커리큘럼

이 문서는 Model Context Protocol (MCP) 초보자용 커리큘럼의 주요 변경 사항을 기록합니다. 변경 사항은 최신순으로 (정리합니다).

## 2026년 12월 10일

### 도구, 모델 예제 및 종속성 새로 고침

- 선택 사항인 [로컬 코드 조회 연습](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  폐기 가능한 저장소와 Python stdio 클라이언트 및 서버를 사용하도록 추가했습니다. 이 연습에서는
  프로세스 권한, 로컬 캐시 및 모델 데이터 노출을 설명합니다.
- 현재 Inspector 안내와 실행 가능한 명령을 패치된
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  에 맞게 업데이트했습니다. 이전 2.17.0 릴리스는
  [업스트림 권고](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  의 영향을 받습니다. 과거 검증 기록에는 테스트한 버전이 그대로 유지됩니다.
- Foundry Toolbox 구성의 더 이상 사용되지 않는 모델 예제를
  및 [직접 생성 강의](./05-AdvancedTopics/mcp-sampling/README.md)
  에서 `gpt-5.6-sol`로 교체했습니다. 생성 예제는 temperature 대신 Responses API의 reasoning
  effort를 사용하고 출력 토큰 한도를 설명합니다.
- 영향을 받는 예제의 OpenAI, httpx2 및 Azure Identity 종속성을 업데이트했습니다.
  모듈 10에서는 이제 잠금 파일의 일관성을 확인하고 고정된 `uv` 및
  해시 검증된 `pip` 설치를 CI에서 검증합니다.
- 모듈 11의 `httpx2` 를 `2.17.1`로 고정했습니다. 이는 문서화된
  Python 3.13 런타임과 호환되며, 비동기 Azure Identity에 필요한 `aiohttp`도 추가했습니다.
- 다음 항목의 링크를 수정했습니다: [C# 클라이언트 강의에서](./03-GettingStarted/02-client/README.md)
  공식 프롬프트 및 리소스 예제를 가리키는 링크.

## 2026년 12월 5일

### 공개 준비 상태 관련 조사 결과 해결

- 변경 불가능한 `cross-spawn` 오버라이드를 업스트림 7.1.1 릴리스에 맞게 업데이트했습니다.
  커밋을 반영하고 영향을 받는 npm 잠금 파일을 새로 고쳐
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  새로 공개된 권고에 따라 이전 7.1.0 완화 조치를 대체합니다.
  날짜가 명시된 마이그레이션 기록은 변경하지 않았습니다.
- 공급자 요청을 전달하기 전에 승인되지 않은 baggage 속성을 제거하고,
  로컬 토큰 엔드포인트 모두에서 클라이언트 인증 방식이 여러 개면 거부하도록 했습니다.
  Python 및 TypeScript 회귀 테스트 사례가 수정 사항을 다룹니다.
- Microsoft 보안 보고 템플릿을 새로 고치고 로컬
  환경 변형, 중첩 빌드 출력 및 pytest 캐시는 무시하도록 하되
  환경 템플릿은 유지했습니다.
- 생성된 MCP Apps 파일 세 개를 소스 관리에서 제거했습니다. 샘플의
  안내에서는 이제 시작 전에 UI 번들을 빌드합니다. 깨끗한 빌드와
  SDK 기반 리소스 테스트가 필요한 출력물을 다시 생성합니다.
- 현재 적합성 요약을 바로잡고 README의 샘플 CI
  증거를 최신 37/37 main-branch 실행으로 새로 고쳤으며, 작동하지 않는 Watch
  및 Star 배지 대상 두 개를 교체했습니다. 이전 날짜가 표시된 감사 결과는 그대로 유지됩니다.

### 클라이언트/서버 적합성 게이트 완성

- 실패 기준선 없이 업스트림 클라이언트 필수 시나리오 32개를 모두 실행하는 루프백 전용 Python SDK 드라이버를 추가하고 시나리오별 와이어 기록을 유지했습니다.
  실패 기준선 없이 업스트림 클라이언트 필수 시나리오 32개를 모두 실행하는 루프백 전용 Python SDK 드라이버를 추가하고 시나리오별 와이어 기록을 유지했습니다.
- 정확한 메타데이터 누락 검사를 통과하지 못해야 하는 부정 테스트용 클라이언트를 추가했습니다.
  실행기 테스트는 증거 누락, 예상치 못한 통과 및 무관한 실패를 거부합니다.
- 표준 Python 게이트웨이에서 구독 응답이 버퍼링되던 문제를 수정하고
  복제본 식별 메타데이터를 추가했습니다. 이제 네 가지 검사를 통과해 기준선이
  34개에서 30개로 줄었습니다. 나머지 격차는 명시되어 있으며, 완전한 적합성을 주장하지 않습니다.
- 이후 루프백 Origin 수정으로 기준선은 29개 검사로 줄었으며,
  각 항목에 `not implemented in lesson scope`레이블이 붙습니다. 별도의 참조
  픽스처는 필수 서버 시나리오 37개를 기준선 없이 모두 통과합니다./37개 필수 서버 시나리오를 기준선 없이 통과하지만, 그
  결과가 basket 강의 샘플의 적합성을 인증하는 것은 아닙니다.
- 업데이트한 항목: [게이트 문서](./.github/conformance/README.md)와 테스트
  강의, 기능 매트릭스 및 구현 보고서입니다. 이 내용은 이전의
  서버 전용 게이트 주장을 대체하며, 과거 결과는 Git 기록에 남아 있습니다.

### 날짜가 명시된 원격 상호 운용성 증거 유지

- 추가: [Microsoft Learn 와이어 관찰 기록](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  7월의 탐색 프로브 거부 사례와 별도의 명시적 레거시 연결 사례입니다. 후자는
  2025-06-18을 협상하고 도구 목록을 표시했습니다. 도구 호출이나 자격 증명은 없습니다.
- 선택적으로 실행할 수 있는 관찰자와 오프라인 테스트 5개를 추가해 자동 강등과
  별개의 권한 부여 실패를 감지하고 레거시 카탈로그를
  7월의 증거로 설명하지 못하게 했습니다. 샘플 CI는 캡처가 변경될 때도 이를 다시 실행합니다.
- 기능 매트릭스 및 구현 보고서를 업데이트하면서
  Foundry 호스팅 엔드포인트 관련 주의 사항과 12월 3일 관찰 기록은 유지했습니다.

## 2026년 12월 4일

### 의사 결정 요약의 프로덕션 관련 공백 해소

- 각각 로컬 픽스처와 부정 테스트를 갖춘 실습을 추가했습니다:
  - [Durable Tasks](./05-AdvancedTopics/mcp-tasks/README.md)(선택 사항):
    영구 저장된 핸들, `tasks/update` 입력, 취소 의도 및
    다른 호출자는 거부됩니다.
  - [게이트웨이 정책](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    라우팅 및 `Mcp-Param-*` 본문과 대조해 검사하는 헤더, 범위 승격,
    W3C 추적 컨텍스트.
  - [엔터프라이즈 인증 선택 과목](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    사용자 위임, 클라이언트 자격 증명 및 EMA ID-JAG 교환을 포함하며,
    서로 구별되는 대상이 세 개 있습니다.
  - [탐색은 신뢰를 의미하지 않음](./06-CommunityContributions/discover-vs-trust/README.md):
    로컬 `server.json` 검증, 단계별로 표시된 Beta 확장 및
    신뢰할 수 있는 스킬과 변경된 스킬을 비교하는 Skills 선택 과목.
  - [11월의 피어 마이그레이션](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    이전 및 신규 추적 기록, 자동 강등 시 실패, 언어별 마이그레이션 카드
    Python, TypeScript, C#, Rust 및 Java 솔루션은 자체 SDK로 동일한 고정 피어를 구동하며, 각각 권한
    오류가 이전 리비전을 선택하지 않음을 입증합니다.
    오류가 이전 리비전을 선택하지 않음을 입증합니다.
  - [실제 복제본 두 개](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    및 [도구 설계](./08-BestPractices/tool-design/README.md).
- 기존 강의를 확장했습니다:
  - 3.18에 URL 모드 동의 절차를 추가했습니다.
  - 3.19에 애플리케이션 수준 중복 제거 및 와이어 레코더를 추가했습니다.
  - 5.4에서는 명시적 인수, 리소스 URI 및 권한 부여를 먼저 다룹니다.
  - 5.6의 제목을 "모델 직접 호출"로 바꿨습니다.
  - 3.2 및 3.13의 수명 주기 관련 문장에서 보편적으로 첫 번째
    요청이 발생한다고 주장하지 않도록 했습니다.
- 상태 비저장 핵심 강의를 Java와 Rust로, 여러 번 왕복하는
  강의를 Java로 이식했습니다. 이제 다섯 언어 모두 샘플 CI에서 공유 와이어 기록 하나를 재생합니다.
  강의를 Java로 이식했습니다. 이제 다섯 언어 모두 샘플 CI에서 공유 와이어 기록 하나를 재생합니다.
- TypeScript SDK 2.4.0의 `serveStdio` 이 첫 번째 최신 요청 이후에는 프로토콜 버전 검사를 중단한다는 사실을 발견했습니다.
  TypeScript 상태 비저장 핵심 샘플은 요청마다 레이블이 지정된 검사를 추가해
  를 반환하며, `-32022`를 반환하며,
  [TypeScript 마이그레이션 카드](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  에서 그 이유를 설명합니다.
- C# 샘플과 테스트를 `ModelContextProtocol` 2.4.0에서 2.4.1로 업데이트했습니다.
- 다음 버전에 고정된 업스트림 적합성 워크플로를 추가했습니다:
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. 이 워크플로는 강의 3.17
  서버를 알려진 실패의 기록된 기준선과 대조해 실행하고, 픽스처
  서버가 필수 시나리오를 모두 통과하도록 요구하며, 의도적으로 손상된
  서버가 버전 검사를 통과하지 못하도록 요구합니다.
- 다음을 업데이트했습니다: `AGENTS.md`00–12 범위, 날짜가 명시된 SDK 매트릭스, 그리고
  Inspector, 패키지 복원 및 적합성 결과의 구분.
- 다음 항목을 TypeScript로 이식했습니다:
  [캐싱 실습](./04-PracticalImplementation/caching/typescript/README.md),
  와 [게이트웨이 정책 실습](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  및
  [엔터프라이즈 인증 선택 과목의 핵심 계약](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  각 항목은 샘플 CI에서 실행됩니다.
- 다음 항목에 캡처한 추적 기록을 추가했습니다: [실시간 스트리밍](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  및 [신뢰성 사이드카](./08-BestPractices/reliability-sidecars/README.md):
  "나중에 다시 요청", "카탈로그가 변경되면 알려 줘", "이 요청의 진행 상황을
  알려 줘"를 나란히 보여 주며, 각각 실패 추적 기록 하나를 포함합니다.
- 다음을 추가했습니다: [기능 매트릭스](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  각 언어별 칸에 증거 또는 UNVERIFIED 사유를 명시합니다.

### 구독 및 캐싱 실습 추가

- 추가: [강의 3.19](./03-GettingStarted/19-subscriptions/README.md) 의
  Python 예제: `subscriptions/listen` 리소스 필터가 있는 스트림,
  승인된 필터 및 구독 ID, 정상적인 서버 종료 시 캐시 제거, 놓친 `ResourceUpdated`,
  이벤트는 재생되지 않으므로 다시 가져오며 다시 수신 대기하는 흐름입니다. 8개의 SDK 테스트가 CI에서 실행되며, 여기에는 예기치 않은 전송
  EOF, 새 연결, 오래된 캐시 조정 및 복구 후 업데이트가 포함됩니다.
  EOF, 새 연결, 오래된 캐시 조정 및 복구 후 업데이트가 포함됩니다.
- 다음을 추가했습니다: [캐싱 실습](./04-PracticalImplementation/caching/README.md) 을
  모듈 4에 추가했습니다: `ttlMs` 및 `cacheScope` 힌트, `use`/`refresh`/`bypass` 캐시
  모드, 오래된 커서 제거 및 분할된 공유 저장소입니다. 비공개 캐시
  파티션에는 사용자 ID뿐 아니라 검증된 자격 증명과 유효 권한 부여
  컨텍스트도 포함됩니다. 회귀 테스트는 범위 축소, 토큰 교체,
  동일한 주체에 대한 정책 변경 및 테넌트 변경을 다룹니다.
- Inspector 메시지 로그 설명을 수정했습니다: (검색 우선 예제이지
  필수 핸드셰이크가 아닙니다). 클라이언트 강의의 `ping` 및 검색 관련 참고 사항,
  보안 강의의 `_meta` 요구 사항 및 OAuth 강화 항목, 그리고
  2026-07-28 가이드의 구독 복구 표현과 확장 단계도 수정했습니다.
  모범 사례에는 이제 `task` Tasks 확장의 결과 유형이 나열됩니다.

### 새 게이트웨이를 통해 청크 방식 요청 전달

- 강의 3.17의 TypeScript 게이트웨이가 유효한 청크 방식 요청에 HTTP 500을 반환하던 문제를 수정했습니다.
  전달하기 전에 수신된 transfer-encoding 헤더를 제거하고 본문을 버퍼링했습니다.
  교차 복제본 테스트는 이제 테스트 레코더 없이 청크 방식 요청을 각 언어의 게이트웨이
  각 언어의 게이트웨이를 통해 직접 전송합니다.

### 새 샘플의 프로세스 실행 종속성 패치

- 새 TypeScript 샘플 두 개의 전이적 `cross-spawn` 종속성을
  검증된 업스트림 7.1.0 릴리스 커밋에 고정해 기존 샘플과 일치시켰습니다.
  이로써 다음 문제를 해결했습니다: [Windows 배치 파일 명령 삽입](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  및 [Windows 인수 삽입](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  MCP SDK 고정 버전을 변경하지 않았습니다.

### 여러 차례 왕복하는 elicitation 샘플 추가

- 추가: [강의 3.18](./03-GettingStarted/18-multi-round-trip/README.md) 의
  Python, TypeScript 및 C 예제:#명시적인 사용자
  결정, 보호된 상태, 새 재시도 ID 및 정확한 상태 에코를 사용한 민감하지 않은 스타일 선택.
- 실제 SDK 서버 및/클라이언트를 대상으로 기능, 수락/거부
  호출자/인수 바인딩 및 재생 검사를 추가했습니다. 미리 보기는 읽기 전용이며 상태 보호는 일회성 사용을 강제하지 않습니다.
  인수 바인딩 및 재생 검사를 추가했습니다. 미리 보기는 읽기 전용이며 상태 보호는 일회성 사용을 강제하지 않습니다.
- 새 elicitation 및 명시적 컨텍스트 강의를 다음 항목에서 연결했습니다:
  [Sampling 대체 안내](./03-GettingStarted/14-sampling/README.md).
  직접 공급자를 사용하는 예제를 생성 기능의 권장 대체 방식으로 유지합니다.

### 최신 상태 비저장 샘플 추가

- 추가: [강의 3.17](./03-GettingStarted/17-stateless-core/README.md) Python,
  TypeScript 및 C 예제:#실제 검색, 독립적인 요청 메타데이터, 명시적으로
  호출자에 연결된 basket 핸들, 허용 목록 문서 및 라운드 로빈 게이트웨이 뒤의 SDK 리스너 두 개.
  호출자에 연결된 basket 핸들, 허용 목록 문서 및 라운드 로빈 게이트웨이 뒤의 SDK 리스너 두 개.
- 복제본 간 이어하기, 소유권, 헤더 일관성, 버전 오류 및 비공개 캐시 힌트를 대상으로 와이어 및 SDK 클라이언트 테스트를 추가했습니다.
  이 예제는 루프백 교육용 ID와 프로세스 내 공유 저장소를 사용하며, 프로덕션 인증이나 분산 저장은 사용하지 않습니다.
  이 예제는 루프백 교육용 ID와 프로세스 내 공유 저장소를 사용하며, 프로덕션 인증이나 분산 저장은 사용하지 않습니다.
  이 예제는 루프백 교육용 ID와 프로세스 내 공유 저장소를 사용하며, 프로덕션 인증이나 분산 저장은 사용하지 않습니다.

### 취약한 dotenv 종속성 패치

- Python 모델 클라이언트 및 범위 지정 인증 솔루션을
  `python-dotenv==1.2.1` 에서 `1.2.2`로 업데이트했습니다. 이는
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  의 첫 번째 패치 릴리스입니다. 해당 권고는 `.env` 다시 쓰기 중 심볼릭 링크를 따라가는 문제에 관한 것입니다. 이
  샘플은 영향을 받는 쓰기 API를 호출하지 않고 환경 파일을 불러옵니다.
- 나머지 두 dotenv 경고는 제거 계층에서 삭제된 강의 3.14 매니페스트를 가리켰습니다.
  GitHub는 이제 경고 1602/및 1603이 제거 후 수정된 것으로 보고합니다.
  기본 브랜치에 반영된 뒤의 결과이며, 수동으로 해제한 경고는 아닙니다.

### 잘못된 독립형 MCP 샘플 제거

- 고아 Rust 클라이언트 목록을 제거했습니다. 해당 항목의 레거시 수명 주기와 존재하지 않는
  형제 경로는 실행 가능한
  [최신 Rust 클라이언트로 대체되었습니다.](./03-GettingStarted/02-client/solution/rust/README.md).
- 강의 3.14의 독립형 Sampling 코드, 제품 할당 및
  중복된 직접 공급자 비교를 제거했습니다. MRTR 안에서도 Sampling은 계속 사용 중단 상태입니다.
  MRTR 안에서도 Sampling은 계속 사용 중단 상태입니다. [이를 대체한 내용은](./03-GettingStarted/14-sampling/README.md)
  직접 공급자 클라이언트, 직접 생성 및 최신 elicitation으로 연결됩니다.
- 탐색 및 샘플 모음 구성을 업데이트했습니다. 연속성 무결성,
  만료, 요청/호출자 바인딩 및 재전송 검사는
  elicitation 전용 테스트 픽스처에 그대로 두었습니다. 더 이상 사용되지 않는 Sampling 페이로드는 필요하지 않습니다.
- 유지된 [변경 사항](./01-CoreConcepts/mcp-2026-07-28.md),
  강의 내용, Module 05의 명시적 컨텍스트 및 직접 생성 강의, 그리고 아래의 이전
  항목입니다. SDK 버전은 변경되지 않았으며 새 교육과정 샘플도 추가되지 않았습니다.
- 번역 파일은 수정하지 않았습니다. 정확한 삭제 항목, 대체 링크,
  검증 한계 및 재생성 출처는
  [마이그레이션 기록](./working/mcp-2026-07-28-migration.md#removal-ledger).

### MCP 2026-07-28 샘플 마이그레이션 감사

각 샘플을 대상으로 한 감사에서 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
저장소가 이미 대상 SDK를 사용하고 있는 것으로 확인되어 마이그레이션 범위는 작습니다. 전체
목록 및 결과는
[작업/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **데이터베이스 실습 서버는 (`11-MCPServerHandsOnLabs/solution`)** 더 이상 SDK에서 사용 중단된 프로토콜 로그 도우미를 호출하지 않습니다.
  보고서 도구는 Python의
  모듈을 사용해 정제된 행 수를 stderr에 기록합니다. 2026-07-28에서는 로깅 `logging` 기능이
  사용 중단되었기 때문입니다. 이에 맞춰 와이어 테스트와 영어 실습
  텍스트를 업데이트했으며, 이제 사용 중단
  경고를 오류로 처리해도 테스트 모음이 통과합니다.
- **TypeScript stdio 서버의 (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  패키지 설명에서 사양 버전을 2025-11-25 대신 2026-07-28로 명시했습니다.
  코드는 이미 최신 `serveStdio` 진입점을 사용하고 있었습니다.
- SDK 버전은 변경되지 않았습니다. 기존 고정 버전이 이미 현재 대상과 일치합니다.

## 2026년 12월 3일

이 날짜의 항목은 최신순으로 나열되어 있습니다.

### Microsoft Foundry Toolbox 적용 범위 (1~3단계)

2026년 12월 3일에 세 개의 PR을 순차적으로 병합했습니다.
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (1단계),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (2단계) 및
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (3단계),
각 단계는 이전 단계에 기반합니다.

- **강의 3.7에서 Foundry Toolkit, Toolbox 및 MCP 브리지의 차이를 설명하고** 강의
  5.13을 추가했습니다. Foundry Toolkit, Foundry Toolbox 및 MCP 브리지에 대한 상호 링크가 있는 용어집 항목도 추가하여
  용어집을
  [45개 용어로](./00-Introduction/glossary.md) 확장했습니다. (#1335).
- **선택 강의 3.16을 추가했습니다.
  [Foundry Toolbox란 무엇인가요?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  다음과 같이 표시했습니다. *선택 사항 – 클라우드 필요*. MCP Inspector와 Python 클라이언트로 Toolbox의 도구를 나열합니다.
  또한 다음을 설명합니다. `require_approval=always`
  엔드포인트에서 호출을 차단하지 않는다는 점을 다루고 정리 단계도 포함합니다. 오프라인
  테스트는 `03-GettingStarted/tests/python/test_toolbox.py`에 있으며, 실제 Toolbox를 대상으로 한 실행은
  수행하지 않았습니다. (#1336).
- **선택 강의 5.18을 추가했습니다.
  [Foundry Toolbox를 사용하는 호스팅 에이전트](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  다음과 같이 표시했습니다. *선택 사항 – 클라우드 필요*, Python 및 .NET 샘플만 제공합니다.
  호출자는 승인이 필요한 도구를 사용하기 전에 사용자에게 묻고,
  응답할 수 있는 사람이 없으면 거부합니다. 또한 버전 고정, 도구 검색 및
  사용자를 대신한 로그인 방법을 다루며, 미리 보기 기능을 표시하고
  정리 단계도 포함합니다. 오프라인 승인 테스트는 CI에서 실행합니다. (Python용 pytest와
  .NET 스모크 러너를 사용합니다.)실제 Toolbox를 대상으로 한 실행은 수행하지 않았습니다.
  (#1337).
- **두 강의 모두 다음과 같이 표시했습니다. *선택 사항 – 클라우드 필요*** 루트 README,
  학습 가이드, Module 03 및 Module 05 강의 목록에 추가했습니다. 각 목록에는
  강의에 Azure (유료 리소스가 필요하다고 명시되어 있습니다.)샘플 검증 레지스트리에
  (`.github/samples.json`) 이제 강의 3.16의 Python 샘플과
  강의 5.18의 .NET 프로젝트가 포함되며, Dependabot은
  `05-AdvancedTopics`.
- **기본 브랜치 검증에서 NuGet 패키지를 확인합니다.:** 커밋 `main` 에서 `8c13e61`샘플 검증 실행은
  [31개 작업을 모두 통과했습니다.](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  선택 작업 하나와 샘플 프로젝트 작업 30개입니다. (여기에는 강의 3.16을 포함하는 Module 03 Python 테스트와 5.18)Python 및 .NET 작업이 포함됩니다.
  CodeQL 실행도
  6개 언어 분석을 모두 통과했습니다. 이전 두 병합 커밋의 샘플 검증 실행은 새 푸시가 도착하면 진행 중인 실행을 취소하는 워크플로 때문에 취소되었습니다. 샘플 테스트는 오프라인으로 실행되며 실제
  [Toolbox, Azure 리소스 또는 배포된 모델은 사용하지 않았습니다.](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  이 과정에서는 MCP와 Toolbox의 호환성을
  테스트하지 않았습니다. 추적 이슈인
  은
  검증 후속 조치를 Toolbox 팀과 진행 중이라는 메모와 함께
- 종료되었습니다. 여기에 기록된 호환성 테스트 결과는 없습니다. `2026-07-28` 영어 원문을 변경하면 새
  강의 및 샘플 README를 포함해 자동 재번역이 필요합니다.
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)생성된 번역본과 번역된 이미지는
  수정하지 않았습니다.
  초보자 학습 과정 및 현재 상태
- 영역별 PR을 통해 병합했습니다.
  주로 문서 변경이었지만, PR 네 개에서는 코드, 노트북 또는 테스트도 변경했습니다.
  아래에 나열되어 있습니다.

### 루트 README를 빠른 시작, 학습 목표, 5단계

학습 과정, 수준 및 예상 소요 시간, 필수 배경지식 중심으로 재구성했습니다. [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
유지관리자 상태 관련 내용은 학습자용 텍스트에서 이 [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)변경 기록과
개선 보고서로 옮겼습니다.
42개 핵심 용어의 용어집을 (추가하고).

- **학습 경로를 포함하도록** 학습 가이드를 업데이트했습니다. 여기에는
  다음과 같은 빠른 학습 경로가 포함됩니다.
  00, 01, 03.01, 03.02, 03.13, 그리고 02
  각 모듈의 소요 시간도 함께 제시했습니다. [초보자를 위해 13개 모듈을 모두](./REMEDIATION_REPORT.md).
- **더 명확한 목표,** 선수 조건 및 다음 단계가 포함되도록 수정했습니다. 각 모듈 PR에는 변경된 영어
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) 원문이 나열되어 있습니다.
  강의와 함께 코드 및 테스트도 변경했습니다. [LLM 클라이언트 솔루션에서 모델이 제안한 도구 호출은 이제 모두 승인을 받아야 합니다.](./study_guide.md) 5개 언어 모두에서 적용되며, MCP Apps 강의에서는 컨트롤에
  레이블을 표시합니다. (간단한 인증 기능을 사용하는 TypeScript 솔루션은 전용) 모듈에서 토큰 파일을 처리하며 토큰 테스트를 포함합니다.
- **Python 계산기 테스트를 추가하고 (00-12)** 데이터베이스 실습 문서 테스트도 추가했습니다.
  Module 05 노트북 두 개를 수정했으며 샘플 검증
  레지스트리와
- **그 테스트도 업데이트했습니다.:**
  - 기본 브랜치 검증
    커밋
    (#1332).
  - 에서
    샘플 검증 실행은 (#1332).
  - 작업 29개를 모두 통과했습니다.
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) 선택 작업 하나와 샘플 프로젝트 작업 28개입니다.
    또한
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - CodeQL 실행은 6개 언어 분석을 모두 통과했습니다. 이 수치는 해당 워크플로에만 적용됩니다. (#1323) 모든 강의 코드 조각이 실행된다는 증거가 아니며, 실제
    공급자, 그래픽 도구 또는 보조 기술, Windows 토큰 파일 (`.github/samples.json`) 개인정보 보호, 보안 경고의 종료 여부도 다루지 않습니다. (#1332).
- **영어 원문을 변경하면 자동 재번역이 필요합니다. 12월 2일 이후 번역 변경 사항이:** 병합되지 않았으므로 번역본이 이러한 `main` 업데이트보다 뒤처져 있을 수 있습니다. 생성된 번역본과 번역된 이미지는 수정하지 않았습니다. `5fea3b7`MCP 2026-07-28 마이그레이션, CI 적용 범위 및 종속성 업데이트
  [2026년 12월 3일에 다음 PR들을 통해 병합했습니다.](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  퍼스트파티 강의와 샘플을 Module 00~12에서 MCP (로 마이그레이션했습니다.)상태 비저장 요청,
  [요청 메타데이터,](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  수정된 권한 부여 및 보안 지침을 적용했습니다. 모듈 PR은 다음과 같습니다.
  구식이거나 지원되지 않는 예제를
  가상의 API, 레거시
  백채널, 지원되지 않는 통계 및 규정 준수 주장을
- 실행 가능한 최신 예제로 교체했습니다.
  모듈별 종속성 업데이트를
  Module 02, 03, 04 및

### 에 대해 병합했습니다.

Module 04의
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) 전체 마이그레이션인
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **1301은 최소한의** 1282 업데이트를 대체합니다.
  `2026-07-28`샘플 검증 및 업데이트 적용 범위를 `server/discover`PR에서 추가했습니다.
  `resultType`샘플 레지스트리, 경로 필터링을 적용한 네이티브 검증, 매니페스트 검색 및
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
- **누락된 명령, 0이 아닌 종료 코드 및 테스트 검색 결과가 비어 있는 경우에는 건너뛰지 않고 실패 처리합니다.** (이전 문서 업데이트를
  PR에서 병합했습니다.) 일반 종속성 업데이트를 병합했습니다.
  CIMD의 2.1.0,
- **DCR 인증 샘플의** 버전입니다.
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)Spring Boot 스타터 부모 버전 4.2.0,
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))그리고 pydantic, httpx 및 python-dotenv
  1314부터 #까지 병합된 패치가 GitHub 보안 경고를 종료했음을 입증하지는 않습니다. #유지관리자는 보안 탭에 접근할 권한을 사용해 경고 상태, 비밀 정보 검사 및 유효한
- **CodeQL 설정을 확인해야 합니다. 자세한 내용은 이** 공개 파일에 포함하지 않습니다.
  [과거 기준선 및 개선 사항 탐색 #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)감사
  보고서를 원래 수치나 샘플 결과를 다시 쓰지 않은, 12월 2일자 과거
  기준선으로 표시했습니다. [이후](./REMEDIATION_REPORT.md).
  변경 사항, 현재 검증 범위 및 남은 차단 요인을 확인할 수 있도록 개선 보고서를
  링크했습니다. 이 보조 문서는
- **PR에서 병합했습니다.** 루트 README와 학습 가이드에서 호스트, 클라이언트, 서버 및 모델의 역할을 명확히 했습니다.
  [SDK 버전만으로는 적합성을 입증할 수 없습니다. #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **12월 3일 초의 페이지네이션된 Dependabot 경고 스냅샷을:** `@modelcontextprotocol/node` 기록했습니다.
  반환된 레코드는 두 개였으며, 그중 하나는 이미 수정된 상태였습니다./이는 현재 (#1304)경고 상태가 아니라 과거 기록입니다. 열려 있는 패치가 실제 경고 종료를 뜻하지는 않으며, 접근할 수 없는 비밀 정보 검사와 (#1313),
  보안 설정은 아직 검증되지 않았습니다. (#2026년 12월 2일 #1317).
- 검증 감사 및 프로토콜 명확화
  날짜가 포함된
  감사 보고서를 추가했습니다.
  공식 출처 기준선, 샘플 목록, 관찰된 명령 결과, 적용 범위의 공백 및

### 우선순위가 지정된 후속 작업을 담았습니다. 이는 부분 감사이며 보안 인증이나 모든 샘플이 작동한다는

- 주장이 아닙니다. [MRTR 예제, 필수 결과 및 캐시 필드,](./AUDIT_REPORT.md) 전송 방식 삭제, 검색 요구 사항 및 권한 부여 응답 발급자
  확인을 수정했습니다. 반환된 상태의 무결성 보호와 호출자 바인딩도 명확히 했습니다.
- 의도적으로 유지한 레거시 SDK 예제와 현재 SDK [지원 여부를 구분하고 학습 가이드의 Tasks 및 SSE 레이블을 수정했습니다.](./REMEDIATION_REPORT.md) 열린 경고가 종료되었다는 의미는 아닙니다.
  초기 12월 3일 페이지네이션된 Dependabot 경고 스냅샷을
  기록했습니다.
  [반환된 레코드 두 개 중 하나는 이미 수정된 상태였습니다. #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- 이는 현재 경고 상태가 아닌 과거 기록입니다. 열려 있는 패치가 실제 경고 종료를 뜻하지는 않으며, 접근할 수 없는 비밀 정보 검사 및 보안 설정은 아직 검증되지 않았습니다.
  역사적 기준선 및 개선 탐색
- 날짜가 포함된 (185
  감사 보고서를 추가했습니다.) 공식 출처
  기준선, 샘플 목록, 관찰된 명령 결과, 적용 범위의 공백 및
  우선순위가 지정된 후속 작업을 포함합니다. 이는 부분 감사이며 보안 인증

## 또는 모든 샘플이 작동한다는 주장이 아닙니다.

### MRTR 예제, 필수 결과 및 캐시 필드,

- 전송 방식 삭제, 검색 요구 사항 및 권한 부여 응답 발급자 [확인을 수정했습니다. 반환된 상태의 무결성 보호와 호출자 바인딩도 명확히 했습니다.](./AUDIT_REPORT.md) 의도적으로 유지한 레거시 SDK 예제와 현재 SDK
  지원 여부를 구분하고 학습 가이드의 Tasks 및 SSE 레이블을 수정했습니다.
  검증 감사 및 프로토콜 명확화
  공식 출처 기준선, 샘플 목록, 관찰된 명령 결과, 적용 범위의 공백 및
- 우선순위가 지정된 후속 작업이 담긴 날짜별 `2026-07-28` 감사 보고서를 추가했습니다.
  이는 부분 감사이며 보안 인증이나 모든 샘플이 작동한다는 주장이 아닙니다.
  MRTR 예제, 필수 결과 및 캐시 필드,
- 전송 방식 삭제, 검색 요구 사항 및 권한 부여 응답 발급자 확인을 수정했습니다. 반환된 상태의 무결성 보호와 호출자 바인딩도 명확히 했습니다.
  의도적으로 유지한 레거시 SDK 예제와 현재 SDK 지원 여부를 구분하고 학습 가이드의 Tasks 및 SSE 레이블을 수정했습니다.
- 별도로 모듈 범위의 종속성 및 계산기 수정 사항을 준비했으며, 해당 수정의
  검증 및 병합 상태는 감사 보고서에 기록되어 있고, 이후 마이그레이션의 경우
  에는 [개선 보고서](./REMEDIATION_REPORT.md).
- 12월 2일에 다음 사항도 병합했습니다. Python 클라이언트가 이제 도구 카탈로그
  페이지네이션을 따르며 ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  깨진 고급 보안 리소스 링크를 수정하고
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), Python
  예제를 지원되는 MCP SDK 버전에 맞췄으며
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272))그리고
  일상적인 종속성 업데이트를 반영했습니다 (#1257부터 #1269 및 #1273부터
  #1276).
- 영어 원문 변경 사항은 자동으로 다시 번역해야 합니다. 생성된 번역과
  번역된 이미지는 수정하지 않았습니다.

## 2026년 9월 9일

### MCP 2026-07-28 최종 사양 정렬

영어 교육과정을 릴리스 후보 및 `2025-11-25`
기준 지침에서 최종 MCP `2026-07-28` 사양에 맞게 업데이트했습니다.

- <strong>업데이트</strong>: 현재 버전 참조, 사양 링크, 무상태
  요청 지침, `server/discover`Streamable HTTP 헤더, Tasks
  확장 수명 주기를 38개 영어 문서 파일 전반에 적용했습니다.
- <strong>수정</strong>: Elicitation은 이제 `elicitation/create`을 사용하고, Sampling은
  `sampling/createMessage`을 사용하며, `InputRequiredResult.resultType` 은
  `"input_required"`.
- <strong>대체</strong>: 부정확한 Root Context 대화 상태 강의를, 정보 제공용 파일 시스템 힌트,
  현재의 여러 왕복 흐름, 보안 경계 및 마이그레이션 옵션을 다루는
  프로토콜에 정확한 Roots 강의로 대체했습니다.
- <strong>명확화</strong>: Roots, Sampling, Logging 및 Dynamic Client Registration은
  에서 더 이상 사용되지 않으며, 이에 대한 권장 대체 항목과 가장 이른 `2026-07-28`지원 종료 날짜를
  문서화했습니다.
- <strong>표시</strong>: 여전히 MCP에 의존하는 샘플 `2025-11-25`, HTTP+SSE,
  초기화 핸드셰이크 또는 프로토콜 세션을 사용하는 샘플은 현재 구현으로
  소개하지 않고 레거시 호환성 예제로 유지했습니다.
- **보안 지침**: 독립형 보안 가이드를 업데이트해
  요청별 권한 부여 및 명시적 애플리케이션 상태 핸들을 사용하도록 하고,
  제거된 프로토콜 세션 ID 사용을 없앴습니다. 이제 Client ID Metadata Documents를
  권장 등록 경로로 삼고 DCR은 호환성 용도로만 문서화했습니다.
- **보조 자료**: 학습 가이드, 기여자 체크리스트,
  Publora 사례 연구 및 APIM 사례 연구를 업데이트했습니다. APIM 안내에서는 이제
  현재 Streamable HTTP `/mcp` 엔드포인트를 더 이상 사용되지 않는 `/sse`.
- **정식 링크**: 영어 원본 Markdown에서 폐기된 사양 URL과 초안 사양 URL을
  버전이 명시된 링크로 교체하면서, `2026-07-28` 샘플이 이전 도구에 고정된 경우 해당
  레거시 버전 링크는 명시적으로 유지했습니다.
- **안정적인 파일 이름**: 최종 사양 가이드와 보안 가이드 두 개의 이름에서 릴리스 후보 및 연도 접미사를
  제거한 다음, 모든 영어 하이퍼링크를 안정적인 경로로
  업데이트했습니다.
- **새로운 권한 부여 샘플**: 테스트를 거친
  [TypeScript MCP `2026-07-28` 리소스 서버를](./02-Security/samples/cimd-dcr-auth/README.md)
  추가했습니다. 이 서버는 권장되는 Client ID Metadata Documents와 더 이상 사용되지 않는 Dynamic
  Client Registration 대체 경로를 비교합니다. 샘플에는 RFC 9728 검색, JWKS
  검증, 도구별 범위, 테스트 12개 및 Auth0 설정 안내가 포함됩니다.
- **번역 범위**: 영어 원본 파일만 수정했으며 생성된
  번역과 번역된 이미지는 자동 번역 대상이므로 변경하지 않았습니다.

## 2026년 7월 29일

### 새로운 Module 08 보충 자료: 신뢰성 사이드카 및 안전한 재시도

실제 세계에 영향을 미치는 MCP 도구를 위한 벤더 중립적인 보충 강의를
최종 `2026-07-28` 사양에 맞춰 추가했습니다.

- <strong>신규</strong>: 이 [신뢰성 사이드카 보충 강의는][reliability-sidecar]
  지원 티켓 사례 하나, Mermaid 다이어그램 두 개 및 재시도 결정
  흐름을 사용해 안정적인 작업 키, 원자적 중복 요청 승인,
  조정, 증거 및 Tasks 확장의 경계를 설명합니다.
- <strong>신규</strong>: 표준 라이브러리만 사용하는 Python 및 SQLite 장애 주입 연습에서는
  작업 저장소와 티켓 저장소를 분리해 외부 효과가 커밋된 후 응답이 유실되는
  상황을 보여줍니다. 결정론적 테스트 6개로 단순한
  중복 실행, 보호된 재시작 복구, 페이로드 충돌, 캐시된 결과,
  활성 요청 점유 및 동시 중복 요청 승인을 다룹니다.
- <strong>업데이트</strong>: Module 08은 이제 보충 강의 링크를 포함하고, 다음 항목을 식별합니다.
  최종 `2026-07-28` 무상태 요청 모델을 설명하고, OpenTelemetry
  관측 가능성과 더 이상 사용되지 않는 MCP 로깅 기능을 구분하며,
  일반적인 재시도 예제를 읽기 전용 작업으로 한정합니다.
- **선택 사항**: 강의에서는 이식 가능한 개념을 태그가 지정된 커뮤니티
  구현 하나에 연결하되, 호스팅 서비스나 네트워크 호출을 연습의 일부로
  포함하지 않습니다.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2026년 7월 2일

### 새 강의: 2026-07-28 MCP 사양 릴리스 후보

곧 공개될 `2026-07-28` MCP 사양 릴리스 후보에 대한 내용을 추가했습니다. (2026년 5월 21일 발표, 최종 릴리스는 2026년 7월 28일 예정), 다음 자료를 요약했습니다. [공식 발표 블로그 게시물](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). 새 버전이 출시될 때까지 교육과정의 기준은 **MCP 사양 2025-11-25** 이므로, 기존 강의를 다시 쓰는 대신 향후를 위한 지침으로 제시했습니다.

- <strong>신규</strong>: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — 무상태 프로토콜 핵심을 다루는 전체 강의 (의 제거, `initialize` 핸드셰이크 및 `Mcp-Session-Id`), 새로운 `Mcp-Method`/`Mcp-Name` 라우팅 헤더, `ttlMs`/`cacheScope` 캐싱 메타데이터, W3C Trace Context를 `_meta`에서 사용하는 방법, 공식 Extensions 프레임워크, (MCP Apps와 새로운 Tasks 확장,)권한 부여 강화 SEP 6개, Roots의 지원 중단,/Sampling/Logging, 그리고 도구 스키마에 JSON Schema 2020-12를 전면 도입하는 내용을 다룹니다.
- <strong>업데이트</strong> 새 강의로 연결되는 향후 계획 안내를 추가했습니다.
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): 프로토콜 버전 참고 사항, Sampling/Roots/Logging/Tasks 섹션 및 "다음 단계"
  - [02-Security/README.md](./02-Security/README.md): 권한 부여 강화 안내
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): 무상태 전송 안내
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): Sampling 지원 중단 안내
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): Logging 지원 중단 및 Tasks 확장 안내
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): 무상태/세션 라우팅 안내
  - [README.md](./README.md): 사양 섹션의 "앞으로의 방향" 메모 및 새로운 `1.1` 교육과정 모듈 표 항목
  - [study_guide.md](./study_guide.md): Core Concepts 개요 아래의 향후 계획 글머리 항목 및 날짜가 명시된 부록 메모
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): 다음 항목에 대한 안내 `mcp-session-id` 무상태 요청 모델에 앞서 소개하는 전송 맵
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): Root Contexts에 대한 모듈 개요 안내/Sampling 지원 중단 및 Tasks 확장
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): 권한 부여 강화 안내

## 2026년 6월 24일

### 새 강의: Copilot 앱에서 MCP 사용하기

- [도구 섹션](./12-tooling/README.md) 도구 섹션을 추가했습니다.
- [Copilot 앱에서 MCP 사용하기](./12-tooling/01-copilot-app/README.md)

## 2026년 6월 16일

### MCP 사양 정렬 및 샘플 검증

교육과정을 현재 **MCP 사양 2025-11-25** 에 맞춰 검증하고 최신 공식 SDK를 기준으로 확인한 다음, 남아 있던 오래된 사양 참조를 수정하고 핵심 샘플이 계속 빌드되고 실행되는 것을 확인했습니다.

#### 사양 버전 수정 (2025-06-18 / 2025-03-26 → 2025-11-25)

영어 콘텐츠에서 이전 사양 개정판이 여전히 현재 *버전이자/최신* 표준이라고 기술한 부분을 업데이트하고 링크를 정식 `modelcontextprotocol.io` 사양 경로로 변경했습니다:
- **05-AdvancedTopics/mcp-security/README.md**: "현재 표준" 배너, 소개, 핵심 보안 원칙 제목, 필수 요구 사항 제목, Microsoft Entra ID 섹션, 참고 자료 링크 및 마지막 보안 안내를 업데이트했습니다 (참조 8개를) 2025-11-25로 변경
- **05-AdvancedTopics/mcp-transport/README.md**: 추가 리소스 사양 링크와 "현재 표준" 배너를 2025-11-25로 업데이트했습니다
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: 오래된 `2025-03-26` security-and-trust 링크를 현재의 2025-11-25 보안 모범 사례 페이지로 교체했습니다
- **03-GettingStarted/14-sampling/README.md**: 공식 Sampling 문서 링크를 2025-11-25 버전으로 업데이트했습니다
- **03-GettingStarted/05-stdio-server/README.md**: 현재 시제로 작성된 "현재 MCP 사양" 참조와 추가 리소스 사양 링크를 2025-11-25 버전으로 업데이트했습니다 (정확성을 위해 과거 SSE 지원 중단 관련 메모는 그대로 두었습니다)

#### 현재 SDK를 기준으로 샘플 검증

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` 확인했으며 `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` 유형 오류 없이 통과했습니다. 기존 `McpServer`/`StdioServerTransport` API는 여전히 유효합니다
- **Python (03-GettingStarted/01-first-server/solution/python)**: 격리된 환경에서 검증했습니다. `.venv` 에서 `mcp[cli]` (1.27.2); `py_compile` 통과했고 `FastMCP.list_tools()` 를 올바르게 반환했으며 `add` 및 `subtract` 도구를 확인했습니다
- 모든 샘플의 `@modelcontextprotocol/sdk` 버전 범위가 (`>=1.26.0` / `^1.26.0` / `^1.27.0`) 현재 버전으로 문제없이 확인되며 `1.29.0` 호환성을 깨는 API 변경 사항이 없음을 확인했습니다

#### 종속성 버전 고정 정렬 (버전 격차 해소)

오래된 SDK 버전 고정 값을 업데이트해 모든 샘플이 현재 MCP 릴리스를 사용하도록 했으며, 저장소 전체의 규칙에 맞췄습니다:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: 버전 고정 값을 업데이트해 `@modelcontextprotocol/sdk` 에서 `^1.8.0` → `>=1.26.0` 오래된 `"updated for MCP 2025-06-18"` 패키지 설명을 다음으로 업데이트했습니다. `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** 및 **lab4/code/github_mcp_server/pyproject.toml**: 정확한 버전 고정 값을 업데이트하고 `mcp==1.23.0` → `mcp>=1.26.0`두 `uv.lock` 파일을 (`uv lock`) 재생성해 잠금 파일이 현재 버전으로 확인되도록 했으며 `mcp 1.27.2` 매니페스트와 동기화된 상태를 유지합니다

#### 교육과정 격차 분석 — 최신 사양 기능 범위

교육과정에서 이미 도입된 모든 기본 요소를 다루고 있음을 확인했습니다./MCP 2025-11-25에서 확장된 내용까지 포함하므로 콘텐츠 누락은 없습니다:
- **Sampling**: 강의 03-GettingStarted/14-sampling 및 05-AdvancedTopics/mcp-sampling
- **Elicitation (URL 모드 포함)**: 01-CoreConcepts 및 05-AdvancedTopics에 문서화/mcp-protocol-features
- **Roots**: 00-Introduction, 01-CoreConcepts 및 05-AdvancedTopics에 문서화/mcp-root-contexts
- **Tasks (실험적 장기 실행 작업)**: 01-CoreConcepts 및 05-AdvancedTopics에 문서화/mcp-protocol-features
- **도구 주석** (`readOnlyHint` / `destructiveHint`): 01-CoreConcepts 및 05-AdvancedTopics에 문서화/mcp-protocol-features

### 보안 강화 및 종속성 취약점 개선

모든 종속성 매니페스트와 샘플 소스 코드를 대상으로 전체 보안 검토를 실시한 뒤, 보고된 모든 npm 권고 사항과 코드 수준 문제 한 건을 해결했습니다. 수정 후 `npm audit` 보고서에는 **취약점이 0개로** 감사 대상 모든 디렉터리에서 확인되었습니다.

#### npm 종속성 취약점 (전이적) — 수정 완료

커밋된 파일 15개를 모두 `package-lock.json` 감사했습니다. 취약점은 MCP Inspector 개발 도구, OpenAI 클라이언트 및 MCP SDK가 가져오는 전이적 종속성에만 한정되었으며, 이제 샘플을 손상시키지 않고 모두 해결되었습니다:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** 및 **lab3/code/weather_mcp/inspector**: 업그레이드하여 `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), 번들에 포함된 `ajv`, `brace-expansion`, `diff`, `path-to-regexp` 및 `ws` 남아 있던 중요 보안 권고를 해결하기 위해 패치된 `overrides` 을 강제로 적용하는 npm `shell-quote@1.8.4` 항목을 추가했습니다. 남아 있던 중요 보안 권고는 `concurrently`에 포함되어 있었습니다. 두 잠금 파일을 다시 생성했습니다 (현재 취약점 0개)
- **03-GettingStarted/samples/typescript**: `npm audit fix` 간접 의존성을 업데이트해 `qs` (중간 수준) 의 패치 버전을 적용했습니다
- **03-GettingStarted/samples/javascript**: `npm audit fix` 간접 의존성을 업데이트해 `hono` (중간 수준) 의 패치 버전을 적용했습니다
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` 간접 의존성을 업데이트해 `form-data` (높은 수준) 의 패치 버전을 적용했습니다
- **03-GettingStarted/11-simple-auth/solution/typescript**: 누락된 `package-lock.json` 을 생성해 프로젝트를 재현하고 감사할 수 있도록 했습니다 (취약점 0개)

#### 코드 수준 보안 수정 (OWASP A03: 인젝션)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: 제거했습니다 `shell=True` 도구에서 `open_in_vscode` 이전 구현은 `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` 폴더 경로의 셸 메타 문자가 `cmd.exe` (명령 인젝션 벡터로 해석되도록 허용했습니다). 이제 확인된 `Code.exe` 을 셸 없이 폴더를 인수로 전달해 직접 실행합니다. 기능은 동일하며 안전합니다

#### Python 의존성 감사

- 다음을 사용해 모든 Python requirements 구성을 감사했습니다 `pip-audit`. `05-AdvancedTopics` 그리고 `03-GettingStarted/samples/python` 다음과 같이 보고했습니다 **알려진 취약점 없음** (해당 `mcp` / `httpx` / `pydantic` / `python-dotenv` 범위의 의존성은 현재 패치된 릴리스로 확인됩니다)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` 간접 의존성에 대한 경고를 표시했습니다 **`werkzeug` 3.1.1** 세 건의 `safe_join` Windows 장치 이름 관련 DoS 권고가 있었습니다 — `CVE-2025-66221`, `CVE-2026-21860`, 그리고 `CVE-2026-27199` (모두 3.1.6에서 수정되었습니다). 명시적인 보안 버전 고정을 추가해 `werkzeug>=3.1.6` 패치된 릴리스가 적용되도록 했습니다. 다음을 사용해 제약 조건이 문제없이 적용되는지 확인했습니다 `chainlit` / `mcp` / `semantic-kernel` 스택

### 제품 이름 리브랜딩

Microsoft 제품의 리브랜딩을 반영해 모든 커리큘럼 콘텐츠를 업데이트했습니다:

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
- **README.md**: 주요 커리큘럼 참조 업데이트
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: 모듈 제목, 개요 및 모든 모듈 헤더 업데이트
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: 제목, 학습 목표, 설정 안내 및 리소스 업데이트
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: 제목, 학습 목표, MCP 호스트 표 및 상호 참조 업데이트
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: 제목, 배지, 사전 요구 사항 및 리소스 업데이트
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Agent Builder 참조 및 피드백 링크 업데이트
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: 사전 요구 사항 및 확장 프로그램 참조 업데이트

---

## 2026년 4월 11일

### 새 강의, 문서 수정 및 의존성 업데이트

#### 새 커리큘럼 콘텐츠 추가

**모듈 05 - 고급 주제**
- **강의 5.17: MCP를 활용한 적대적 다중 에이전트 추론** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): 다중 에이전트 시스템을 위한 적대적 토론 패턴을 다루는 종합 가이드
  - Mermaid 아키텍처 다이어그램: 두 에이전트 → 공유 MCP 서버 → 토론 기록 → 심판 → 판정
  - 공유 MCP 도구 서버 (`web_search` + `run_python`) Python 및 TypeScript로 구현
  - 대립하는 시스템 프롬프트 (찬성 / 반대 / 심판) 명시적인 도구 사용 요구 사항 포함
  - Python, TypeScript 및 C로 작성된 토론 오케스트레이터# 라운드를 관리하고 주장을 전달
  - MCP `ClientSession` 오케스트레이터를 실제 도구 호출에 연결하는 구성
  - 사용 사례 표 (환각 탐지, 위협 모델링, API 설계 검토, 사실 확인, 기술 선택)
  - 보안 고려 사항: 샌드박스 실행, 도구 호출 검증, 속도 제한, 감사 로깅
  - 세 가지 실용적인 시나리오를 포함한 구조화된 연습 (코드 검토, 아키텍처 결정, 콘텐츠 조정)

#### 문서 수정

**모듈 03 - 시작하기**
- **05-stdio-server/README.md**: 불완전했던 TypeScript stdio 서버 예제를 수정했습니다 — 누락된 전송 인스턴스화를 추가했습니다 (`new StdioServerTransport()`) 및 `server.connect(transport)` 같은 섹션의 Python 및 .NET 예제와 일치하도록 호출을 추가했습니다
- **14-sampling/README.md**: 오타를 수정했습니다 — 다음을 바로잡았습니다 `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### 커리큘럼 업데이트

**기본 README.md**
- 항목 5.17 추가 (MCP를 활용한 적대적 다중 에이전트 추론) 새 강의로 연결되는 직접 링크와 함께 커리큘럼 표에 추가했습니다

**05-AdvancedTopics/README.md**
- 강의 표에 강의 5.17 행을 추가했습니다

**study_guide.md**
- 마인드맵과 고급 주제 설명에 적대적 다중 에이전트 추론 주제를 추가했습니다

#### 코드 및 보안 수정

**모듈 05 - 적대적 에이전트 (`mcp-adversarial-agents`)**
- **보안 수정 — 명령 인젝션**: 셸 보간을 `execSync` 대신 `execFile` + `promisify` TypeScript `run_python` 도구에 적용해 명령 인젝션 가능성을 제거했습니다 (LLM이 제어하는 코드를 셸을 거치지 않는 리터럴 argv 요소로 전달합니다)
- **MCP 도구 루프 연결**: Python 토론 오케스트레이터를 업데이트해 다음을 사용하도록 했습니다 `AsyncAnthropic` 클라이언트 (차단 방식의 동기 호출을 대체하고 `Anthropic`), 활성 상태의 `ClientSession` 을 각 에이전트 턴에 직접 전달하며, 다음을 통해 도구 정의를 가져오고 `session.list_tools()` 매 턴마다 다음을 디스패치합니다 `tool_use` 블록을 사용해 `session.call_tool()` 모델이 최종 텍스트 응답을 출력할 때까지 반복합니다

#### 의존성 업데이트

- 업그레이드했습니다 `hono` 여러 패키지에서 4.12.12로 (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- 업그레이드했습니다 `@hono/node-server` TypeScript 패키지에서 1.19.11에서 1.19.13으로
- 업그레이드했습니다 `cryptography` Python 패키지에서 46.0.5에서 46.0.7로 (10-StreamliningAIWorkflows의 lab3 및 lab4)
- 업그레이드했습니다 `lodash` 10-StreamliningAIWorkflows inspector에서 4.17.23에서 4.18.1로

#### 번역

- 최신 소스 변경 사항을 반영해 48개 이상의 언어 번역을 동기화했습니다 (i18n 업데이트)

---

## 2026년 2월 5일

### 저장소 전체 검증 및 탐색 기능 개선

#### 새 커리큘럼 콘텐츠 추가

**모듈 03 - 시작하기**
- **12-mcp-hosts/README.md**: MCP 호스트 설정을 위한 새로운 종합 가이드
  - Claude Desktop, VS Code, Cursor, Cline, Windsurf 설정 예제
  - 주요 호스트 전체를 위한 JSON 구성 템플릿
  - 전송 유형 비교 표 (stdio, SSE/HTTP, WebSocket)
  - 일반적인 연결 문제 해결
  - 호스트 구성 보안 모범 사례

- **13-mcp-inspector/README.md**: MCP Inspector를 위한 새로운 디버깅 가이드
  - 설치 방법 (npx, npm 전역 설치, 소스에서 설치)
  - stdio 및 HTTP를 통한 서버 연결/SSE
  - 도구, 리소스 및 프롬프트 워크플로 테스트
  - MCP Inspector와 VS Code 통합
  - 해결 방법을 포함한 일반적인 디버깅 시나리오

**모듈 04 - 실전 구현**
- **pagination/README.md**: 새로운 페이지네이션 구현 가이드
  - Python, TypeScript, Java의 커서 기반 페이지네이션 패턴
  - 클라이언트 측 페이지네이션 처리
  - 커서 설계 전략 (불투명 방식과 구조화 방식 비교)
  - 성능 최적화 권장 사항

**모듈 05 - 고급 주제**
- **mcp-protocol-features/README.md**: 새로운 프로토콜 기능 심층 분석
  - 진행 알림 구현
  - 요청 취소 패턴
  - URI 패턴을 사용한 리소스 템플릿
  - 서버 수명 주기 관리
  - 로깅 수준 제어
  - JSON-RPC 코드를 사용한 오류 처리 패턴

#### 탐색 기능 수정 (24개 이상의 파일 업데이트)

**주요 모듈 README**
 이제 첫 번째 강의와 다음 모듈 모두에 링크합니다

**02-Security 하위 파일**
- 보안 보충 문서 5개 모두에 이제 "다음 단계" 탐색 기능이 있습니다:

**09-CaseStudy 파일**
- 이제 모든 사례 연구 파일에 순차 탐색 기능이 있습니다:

**10-StreamliningAI 실습**
모듈 10 개요와 모듈 11에 다음 단계 섹션을 추가했습니다

#### 코드 및 콘텐츠 수정

**SDK 및 의존성 업데이트**
비어 있던 openai 버전을 다음 버전으로 수정했습니다 `^4.95.0`
SDK를 다음 버전에서 업데이트했습니다 `^1.8.0` 에서 `>=1.26.0`
mcp 버전 고정 값을 다음으로 업데이트했습니다 `>=1.26.0`

**코드 수정**
잘못된 모델을 다음으로 수정했습니다 `gpt-4o-mini` 에서 `gpt-4.1-mini`

**콘텐츠 수정**
잘못된 링크를 수정하고 `READMEmd` → `README.md`커리큘럼 헤더를 수정하고 `Module 1-3` → `Module 0-3`대소문자를 구분하는 경로를 수정했습니다
손상된 사례 연구 5 중복 콘텐츠를 제거했습니다

**초보자 안내 개선**
초보자를 위한 적절한 소개, 학습 목표 및 사전 요구 사항을 추가했습니다

#### 커리큘럼 업데이트

**기본 README.md**
- 다음 항목을 추가했습니다: 3.12 (MCP 호스트), 3.13 (MCP Inspector), 4.1 (페이지네이션), 5.16 (프로토콜 기능) 커리큘럼 표에 추가했습니다

**모듈 README**
강의 목록에 강의 12와 13을 추가했습니다
페이지네이션 링크가 포함된 실용 가이드 섹션을 추가했습니다
강의 5.15 추가 (사용자 지정 전송) 및 5.16 추가 (프로토콜 기능)

**study_guide.md**
- MCP 호스트 설정, MCP Inspector, 페이지네이션 전략, 프로토콜 기능 심층 분석 등 새 주제를 모두 반영해 마인드맵을 업데이트했습니다

## 2026년 1월 28일

### MCP 사양 2025-11-25 준수 검토

#### 핵심 개념 보강 (01-CoreConcepts/)
- **새 클라이언트 프리미티브 - Roots**: 서버가 파일 시스템 경계와 액세스 권한을 이해할 수 있도록 Roots 클라이언트 프리미티브에 관한 종합 문서를 추가했습니다
- **도구 주석**: 도구 동작 주석에 관한 문서를 추가했습니다 (`readOnlyHint`, `destructiveHint`) 도구 실행 결정을 개선하기 위한 내용입니다
- **샘플링에서의 도구 호출**: 샘플링 문서를 업데이트해 다음을 포함했습니다 `tools` 및 `toolChoice` 샘플링 요청 중 모델 주도 도구 호출을 위한 매개변수
- **URL 모드 유도**: 서버가 시작하는 외부 웹 상호작용을 위한 URL 기반 유도 문서를 추가했습니다
- **작업 (실험적)**: 지속 실행 래퍼 및 지연된 결과 검색을 위한 실험적 Tasks 기능을 설명하는 새 섹션 추가
- **아이콘 지원**: 도구, 리소스, 리소스 템플릿 및 프롬프트에 추가 메타데이터로 아이콘을 포함할 수 있음을 명시

#### 문서 업데이트
- **README.md**: MCP 사양 2025-11-25 버전 참조 및 날짜 기반 버전 관리 설명 추가
- **study_guide.md**: 핵심 개념 섹션에 Tasks와 Tool Annotations를 포함하도록 커리큘럼 맵을 업데이트하고 문서 타임스탬프 수정

#### 사양 준수 검증
- **프로토콜 버전**: 모든 문서 참조가 최신 MCP 사양 2025-11-25를 가리키는지 확인
- **아키텍처 정합성**: 2계층 아키텍처 확인 (데이터 계층 + 전송 계층) 문서의 정확성
- **기본 요소 문서**: 서버 기본 요소 검증 (리소스, 프롬프트, 도구) 및 클라이언트 기본 요소 (샘플링, 이끌어내기, 로깅, 루트)
- **전송 메커니즘**: STDIO 및 Streamable HTTP 전송 문서의 정확성 확인
- **보안 지침**: 현재 MCP 보안 모범 사례 문서와의 정합성 확인

#### 문서화된 MCP 2025-11-25 주요 기능
- **OpenID Connect 검색**: OIDC를 통한 인증 서버 검색
- **OAuth 클라이언트 ID 메타데이터 문서**: 권장 클라이언트 등록 메커니즘
- **JSON Schema 2020-12**: MCP 스키마 정의의 기본 방언
- **SDK 계층화 시스템**: SDK 기능 지원 및 유지 관리 요구 사항 공식화
- **거버넌스 구조**: MCP 거버넌스의 작업 그룹 및 관심 그룹 공식화

### 보안 문서 대규모 업데이트 (02-Security/)

#### MCP 보안 서밋 워크숍 (Sherpa) 통합
- **새로운 실습 교육 자료**: 다음과의 포괄적인 통합 추가: [MCP 보안 서밋 워크숍 (Sherpa)](https://azure-samples.github.io/sherpa/) 전체 보안 문서에 걸쳐
- **원정 경로 범위**: 베이스 캠프에서 정상까지의 캠프 간 전체 진행 과정 문서화
- **OWASP 정합성**: 모든 보안 지침을 OWASP MCP Azure Security Guide의 위험 항목에 매핑

#### OWASP MCP Top 10 통합
- **새 섹션**: 주요 보안 README에 Azure 완화 방안을 포함한 OWASP MCP Top 10 보안 위험 표 추가
- **위험 기반 문서**: 각 보안 영역에 OWASP MCP 위험 참조를 추가하도록 mcp-security-controls-2025.md 업데이트
- **참조 아키텍처**: OWASP MCP Azure Security Guide의 참조 아키텍처 및 구현 패턴 링크 추가

#### 업데이트된 보안 파일
- **README.md**: Sherpa 워크숍 개요, 원정 경로 표, OWASP MCP Top 10 위험 요약, 실습 교육 섹션 추가
- **mcp-security-controls-2025.md**: 머리글을 2026년 2월로 업데이트하고 OWASP 위험 참조 추가 (MCP01-MCP08)사양 버전 불일치 수정
- **mcp-security-best-practices-2025.md**: Sherpa 및 OWASP 리소스 섹션 추가, 타임스탬프 업데이트
- **mcp-best-practices.md**: Sherpa 및 OWASP 링크를 포함한 실습 교육 섹션 추가
- **azure-content-safety-implementation.md**: OWASP MCP06 참조, Sherpa 캠프 3 정합성, 추가 리소스 섹션 추가

#### 추가된 새 리소스 링크
- [MCP 보안 서밋 워크숍 (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- 개별 OWASP MCP 위험 페이지 (MCP01-MCP10)

### 커리큘럼 전반의 MCP 사양 2025-11-25 정합성

#### 모듈 03 - 시작하기
- **SDK 문서**: 공식 SDK 목록에 Go SDK 추가, 모든 SDK 참조를 MCP 사양 2025-11-25에 맞게 업데이트
- **전송 방식 명확화**: 명시적인 사양 참조를 포함하도록 STDIO 및 HTTP Streaming 전송 설명 업데이트

#### 모듈 04 - 실용적인 구현
- **SDK 업데이트**: Go SDK 추가, 사양 버전 참조와 함께 SDK 목록 업데이트
- **권한 부여 사양**: MCP 권한 부여 사양 링크를 현재 버전인 2025-11-25로 업데이트

#### 모듈 05 - 고급 주제
- **새로운 기능**: MCP 사양 2025-11-25의 새로운 기능에 대한 참고 사항 추가 (Tasks, Tool Annotations, URL Mode Elicitation, Roots)
- **보안 리소스**: 추가 참고 자료에 OWASP MCP Top 10 및 Sherpa 워크숍 링크 추가

#### 모듈 06 - 커뮤니티 기여
- **SDK 목록**: Swift 및 Rust SDK 추가, 사양 링크를 2025-11-25로 업데이트
- **사양 참조**: MCP 사양 링크를 사양 직접 URL로 업데이트

#### 모듈 07 - 초기 도입 사례에서 얻은 교훈
- **리소스 업데이트**: 추가 리소스에 MCP 사양 2025-11-25 링크 및 OWASP MCP Top 10 추가

#### 모듈 08 - 모범 사례
- **사양 버전**: MCP 사양 참조를 2025-11-25로 업데이트
- **보안 리소스**: 추가 참고 자료에 OWASP MCP Top 10 및 Sherpa 워크숍 추가

#### 모듈 10 - AI 워크플로 간소화
- **배지 업데이트**: MCP 버전 배지를 SDK 버전에서 변경 (1.9.3) 사양 버전으로 (2025-11-25)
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
  - 모든 사양 URL이 최신 문서를 가리키는지 확인
- **콘텐츠 검증**: 최신 표준에 따라 보안 모범 사례를 포괄적으로 검증
  - **Microsoft 보안 솔루션**: Prompt Shields의 최신 용어 및 링크 확인 (이전 명칭은 "탈옥 위험 감지")Azure Content Safety, Microsoft Entra ID 및 Azure Key Vault
  - **OAuth 2.1 보안**: 최신 OAuth 보안 모범 사례와의 정합성 확인
  - **OWASP 표준**: OWASP Top 10 for LLMs 참조가 최신 상태인지 검증
  - **Azure 서비스**: 모든 Microsoft Azure 문서 링크 및 모범 사례 확인
- **표준 정합성**: 참조된 모든 보안 표준이 최신 상태인지 확인
  - NIST AI 위험 관리 프레임워크
  - ISO 27001:2022
  - OAuth 2.1 보안 모범 사례
  - Azure 보안 및 규정 준수 프레임워크
- **구현 리소스**: 모든 구현 가이드 링크 및 리소스 검증
  - Azure API Management 인증 패턴
  - Microsoft Entra ID 통합 가이드
  - Azure Key Vault 비밀 관리
  - DevSecOps 파이프라인 및 모니터링 솔루션

### 문서 품질 보증
- **사양 준수**: 모든 필수 MCP 보안 요구 사항이 (반드시/반드시 해서는 안 됨) 최신 사양과 일치하도록 확인
- **리소스 최신성**: Microsoft 문서, 보안 표준 및 구현 가이드의 모든 외부 링크 확인
- **모범 사례 범위**: 인증, 권한 부여, AI 관련 위협, 공급망 보안 및 엔터프라이즈 패턴을 포괄적으로 다루는지 확인

## 2025년 10월 6일

### 시작하기 섹션 확장 – 고급 서버 사용 및 간단한 인증

#### 고급 서버 사용 (03-GettingStarted/10-advanced)
- **새 장 추가**: 일반 서버 아키텍처와 저수준 서버 아키텍처를 모두 다루는 고급 MCP 서버 사용에 대한 포괄적인 가이드 소개
  - **일반 서버와 저수준 서버**: 두 접근 방식에 대한 Python 및 TypeScript의 상세한 비교와 코드 예제
  - **핸들러 기반 설계**: 확장 가능하고 유연한 서버 구현을 위한 핸들러 기반 도구/리소스/프롬프트 관리에 대한 설명
  - **실용적인 패턴**: 고급 기능 및 아키텍처에 저수준 서버 패턴이 유용한 실제 시나리오

#### 간단한 인증 (03-GettingStarted/11-simple-auth)
- **새 장 추가**: MCP 서버에서 간단한 인증을 구현하는 단계별 가이드
  - **인증 개념**: 인증과 권한 부여 및 자격 증명 처리에 대한 명확한 설명
  - **기본 인증 구현**: Python에서 미들웨어 기반 인증 패턴 (Starlette) 및 TypeScript (Express)의 코드 예제 포함
  - **고급 보안으로의 발전**: 간단한 인증으로 시작해 OAuth 2.1 및 RBAC로 발전하는 방법과 고급 보안 모듈 참조 안내

이러한 추가 자료는 더욱 견고하고 안전하며 유연한 MCP 서버 구현을 구축하는 데 필요한 실용적인 실습 지침을 제공하고, 기초 개념과 고급 프로덕션 패턴을 연결합니다.

## 2025년 9월 29일

### MCP 서버 데이터베이스 통합 랩 - 포괄적인 실습 학습 경로

#### 11-MCPServerHandsOnLabs - 완전한 데이터베이스 통합 커리큘럼 추가
- **13개 랩으로 구성된 전체 학습 경로**: PostgreSQL 데이터베이스 통합을 통해 프로덕션에 바로 사용할 수 있는 MCP 서버를 구축하는 포괄적인 실습 커리큘럼 추가
  - **실제 구현**: 엔터프라이즈급 패턴을 보여주는 Zava Retail 분석 사용 사례
  - **체계적인 학습 진행**:
    - **랩 00-03: 기초** - 소개, 핵심 아키텍처, 보안 및 멀티테넌시, 환경 설정
    - **랩 04-06: MCP 서버 구축** - 데이터베이스 설계 및 스키마, MCP 서버 구현, 도구 개발  
    - **랩 07-09: 고급 기능** - 시맨틱 검색 통합, 테스트 및 디버깅, VS Code 통합
    - **랩 10-12: 프로덕션 및 모범 사례** - 배포 전략, 모니터링 및 관측 가능성, 모범 사례 및 최적화
  - **엔터프라이즈 기술**: FastMCP 프레임워크, pgvector를 사용하는 PostgreSQL, Azure OpenAI 임베딩, Azure Container Apps, Application Insights
  - **고급 기능**: 행 수준 보안 (RLS)시맨틱 검색, 멀티테넌트 데이터 액세스, 벡터 임베딩, 실시간 모니터링

#### 용어 표준화 - 모듈에서 랩으로 전환
- **포괄적인 문서 업데이트**: 11-MCPServerHandsOnLabs의 모든 README 파일에서 "Module" 대신 "Lab" 용어를 사용하도록 체계적으로 업데이트
  - **섹션 머리글**: 13개 랩 전체에서 "이 모듈에서 다루는 내용"을 "이 랩에서 다루는 내용"으로 업데이트
  - **콘텐츠 설명**: 문서 전체에서 "이 모듈은 ...을 제공합니다"를 "이 랩은 ...을 제공합니다"로 변경
  - **학습 목표**: "이 모듈을 마치면..."을 "이 랩을 마치면..."으로 업데이트 
  - **탐색 링크**: 상호 참조 및 탐색에서 모든 "Module XX:" 참조를 "Lab XX:"로 변경
  - **완료 추적**: "이 모듈을 완료한 후..."를 "이 랩을 완료한 후..."로 업데이트
  - **기술 참조 유지**: 구성 파일의 Python 모듈 참조 유지 (예: `"module": "mcp_server.main"`)

#### 학습 가이드 개선 (study_guide.md)
- **시각적 커리큘럼 맵**: 랩 구조를 종합적으로 시각화한 새 "11. 데이터베이스 통합 랩" 섹션 추가
- **저장소 구조**: 상세한 11-MCPServerHandsOnLabs 설명을 포함하도록 주요 섹션을 10개에서 11개로 업데이트
- **학습 경로 안내**: 00-11 섹션을 다루도록 탐색 안내 개선
- **기술 범위**: FastMCP, PostgreSQL 및 Azure 서비스 통합 세부 정보 추가
- **학습 성과**: 프로덕션용 서버 개발, 데이터베이스 통합 패턴 및 엔터프라이즈 보안 강조

#### 주요 README 구조 개선
- **랩 기반 용어**: 11-MCPServerHandsOnLabs의 기본 README.md를 업데이트하여 "Lab" 구조를 일관되게 사용
- **학습 경로 구성**: 기초 개념부터 고급 구현을 거쳐 프로덕션 배포까지 명확하게 진행
- **실제 사례 중심**: 엔터프라이즈급 패턴과 기술을 활용한 실용적인 실습 학습 강조

### 문서 품질 및 일관성 개선
- **실습 학습 강조**: 문서 전반에서 실용적인 랩 기반 접근 방식 강화
- **엔터프라이즈 패턴 중점**: 프로덕션에 바로 적용할 수 있는 구현 및 엔터프라이즈 보안 고려 사항 강조
- **기술 통합**: 최신 Azure 서비스 및 AI 통합 패턴을 포괄적으로 다룸
- **학습 진행**: 기본 개념부터 프로덕션 배포까지 명확하고 체계적인 경로

## 2025년 9월 26일

### 사례 연구 개선 - GitHub MCP Registry 통합

#### 사례 연구 (09-CaseStudy/) - 생태계 개발 중점
- **README.md**: 포괄적인 GitHub MCP Registry 사례 연구를 대폭 확장
  - **GitHub MCP Registry 사례 연구**: 2025년 9월 GitHub의 MCP Registry 출시를 살펴보는 새로운 포괄적 사례 연구
    - **문제 분석**: MCP 서버 검색 및 배포의 파편화 문제를 상세히 살펴봄
    - **솔루션 아키텍처**: 원클릭 VS Code 설치를 지원하는 GitHub의 중앙 집중식 레지스트리 접근 방식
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
  - **종합 결론**: 여러 MCP 구현 차원을 아우르는 7가지 사례 연구를 강조하도록 결론 섹션을 다시 작성
    - 엔터프라이즈 통합, 다중 에이전트 오케스트레이션, 개발자 생산성
    - 생태계 개발, 교육 애플리케이션 분류
    - 아키텍처 패턴, 구현 전략 및 모범 사례에 대한 통찰 강화
    - 성숙하고 프로덕션에 바로 사용할 수 있는 프로토콜로서의 MCP 강조

#### 학습 가이드 업데이트 (study_guide.md)
- **시각적 교육과정 맵**: 사례 연구 섹션에 GitHub MCP Registry를 포함하도록 마인드맵 업데이트
- **사례 연구 설명**: 일반적인 설명을 7가지 종합 사례 연구의 상세한 분석으로 강화
- **저장소 구조**: 구체적인 구현 세부 사항을 포함한 포괄적인 사례 연구를 반영하도록 섹션 10 업데이트
- **변경 로그 통합**: GitHub MCP Registry 추가 및 사례 연구 개선을 기록하는 2025년 9월 26일 항목 추가
- **날짜 업데이트**: 최신 개정 내용을 반영하도록 바닥글 타임스탬프 업데이트 (2025년 9월 26일)

### 문서 품질 개선
- **일관성 강화**: 7가지 예제 전체에서 사례 연구 형식 및 구조 표준화
- **포괄적인 범위**: 이제 사례 연구가 엔터프라이즈, 개발자 생산성 및 생태계 개발 시나리오를 아우름
- **전략적 포지셔닝**: 에이전트 시스템 배포를 위한 기반 플랫폼으로서 MCP에 더욱 집중
- **리소스 통합**: GitHub MCP Registry 링크를 포함하도록 추가 리소스 업데이트

## 2025년 9월 15일

### 고급 주제 확장 - 사용자 지정 전송 및 컨텍스트 엔지니어링

#### MCP 사용자 지정 전송 (05-AdvancedTopics/mcp-transport/) - 새로운 고급 구현 가이드
- **README.md**: 사용자 지정 MCP 전송 메커니즘의 완전한 구현 가이드
  - **Azure Event Grid 전송**: 서버리스 이벤트 기반 전송 구현에 대한 포괄적인 설명
    - C#, Azure Functions 통합을 위한 TypeScript 및 Python 예제
    - 확장 가능한 MCP 솔루션을 위한 이벤트 기반 아키텍처 패턴
    - 웹후크 수신기 및 푸시 기반 메시지 처리
  - **Azure Event Hubs 전송**: 고처리량 스트리밍 전송 구현
    - 지연 시간이 짧은 시나리오를 위한 실시간 스트리밍 기능
    - 파티셔닝 전략 및 체크포인트 관리
    - 메시지 일괄 처리 및 성능 최적화
  - **엔터프라이즈 통합 패턴**: 프로덕션 환경에 바로 적용할 수 있는 아키텍처 예제
    - 여러 Azure Functions에 분산된 MCP 처리
    - 여러 전송 유형을 결합한 하이브리드 전송 아키텍처
    - 메시지 내구성, 안정성 및 오류 처리 전략
  - **보안 및 모니터링**: Azure Key Vault 통합 및 관측 가능성 패턴
    - 관리 ID 인증 및 최소 권한 액세스
    - Application Insights 원격 분석 및 성능 모니터링
    - 서킷 브레이커 및 내결함성 패턴
  - **테스트 프레임워크**: 사용자 지정 전송을 위한 포괄적인 테스트 전략
    - 테스트 대역 및 모킹 프레임워크를 사용한 단위 테스트
    - Azure Test Containers를 사용한 통합 테스트
    - 성능 및 부하 테스트 고려 사항

#### 컨텍스트 엔지니어링 (05-AdvancedTopics/mcp-contextengineering/) - 부상하는 AI 분야
- **README.md**: 새롭게 부상하는 분야로서 컨텍스트 엔지니어링을 포괄적으로 살펴봄
  - **핵심 원칙**: 완전한 컨텍스트 공유, 작업 결정 인식 및 컨텍스트 윈도 관리
  - **MCP 프로토콜과의 연계**: MCP 설계가 컨텍스트 엔지니어링 과제를 해결하는 방식
    - 컨텍스트 윈도 제한 및 점진적 로드 전략
    - 관련성 판단 및 동적 컨텍스트 검색
    - 멀티모달 컨텍스트 처리 및 보안 고려 사항
  - **구현 접근 방식**: 단일 스레드 아키텍처와 다중 에이전트 아키텍처
    - 컨텍스트 분할 및 우선순위 지정 기법
    - 점진적 컨텍스트 로드 및 압축 전략
    - 계층형 컨텍스트 접근 방식 및 검색 최적화
  - **측정 프레임워크**: 컨텍스트 효과 평가를 위한 새로운 지표
    - 입력 효율성, 성능, 품질 및 사용자 경험 고려 사항
    - 컨텍스트 최적화를 위한 실험적 접근 방식
    - 실패 분석 및 개선 방법론

#### 교육과정 탐색 업데이트 (README.md)
- **모듈 구조 개선**: 새로운 고급 주제를 포함하도록 교육과정 표 업데이트
  - 컨텍스트 엔지니어링 (5.14) 및 사용자 지정 전송 (5.15) 항목 추가
  - 모든 모듈에서 일관된 형식 및 탐색 링크 제공
  - 현재 콘텐츠 범위를 반영하도록 설명 업데이트

### 디렉터리 구조 개선
- **이름 표준화**: 다른 고급 주제 폴더와 일관성을 갖도록 "mcp transport"를 "mcp-transport"로 이름 변경
- **콘텐츠 구성**: 모든 05-AdvancedTopics 폴더가 이제 일관된 이름 지정 패턴을 따름 (mcp-[topic])

### 문서 품질 개선
- **MCP 사양과의 일치**: 모든 새 콘텐츠에서 최신 MCP Specification 2025-06-18 참조
- **다중 언어 예제**: C#, TypeScript 및 Python으로 작성한 포괄적인 코드 예제
- **엔터프라이즈 중심**: 전반에 걸쳐 프로덕션 환경에 바로 적용할 수 있는 패턴과 Azure 클라우드 통합 제공
- **시각적 문서**: 아키텍처 및 흐름 시각화를 위한 Mermaid 다이어그램

## 2025년 8월 18일

### 문서 전면 업데이트 - MCP 2025-06-18 표준

#### MCP 보안 모범 사례 (02-Security/) - 전면 현대화
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: MCP Specification 2025-06-18에 맞춰 전면 재작성
  - **필수 요구 사항**: 공식 사양의 MUST/MUST NOT 요구 사항을 명확한 시각적 표시와 함께 명시적으로 추가
  - **12가지 핵심 보안 관행**: 15개 항목 목록을 포괄적인 보안 영역으로 재구성
    - 외부 ID 공급자 통합을 통한 토큰 보안 및 인증
    - 암호화 요구 사항을 포함한 세션 관리 및 전송 보안
    - Microsoft Prompt Shields 통합을 통한 AI 특화 위협 방어
    - 최소 권한 원칙을 적용한 액세스 제어 및 권한
    - Azure Content Safety 통합을 통한 콘텐츠 안전 및 모니터링
    - 포괄적인 구성 요소 검증을 통한 공급망 보안
    - PKCE 구현을 통한 OAuth 보안 및 혼동된 대리인 방지
    - 자동화 기능을 포함한 사고 대응 및 복구
    - 규정 준수를 위한 컴플라이언스 및 거버넌스
    - 제로 트러스트 아키텍처를 적용한 고급 보안 제어
    - 포괄적인 솔루션을 제공하는 Microsoft 보안 생태계 통합
    - 적응형 관행을 통한 지속적인 보안 발전
  - **Microsoft 보안 솔루션**: Prompt Shields, Azure Content Safety, Entra ID 및 GitHub Advanced Security에 대한 통합 지침 강화
  - **구현 리소스**: 공식 MCP 문서, Microsoft 보안 솔루션, 보안 표준 및 구현 가이드별로 포괄적인 리소스 링크 분류

#### 고급 보안 제어 (02-Security/) - 엔터프라이즈 구현
- **MCP-SECURITY-CONTROLS-2025.md**: 엔터프라이즈급 보안 프레임워크로 전면 개편
  - **9가지 포괄적인 보안 영역**: 기본 제어에서 상세한 엔터프라이즈 프레임워크로 확장
    - Microsoft Entra ID 통합을 통한 고급 인증 및 권한 부여
    - 포괄적인 검증을 통한 토큰 보안 및 전달 방지 제어
    - 세션 탈취 방지 기능을 포함한 세션 보안 제어
    - 프롬프트 인젝션 및 도구 오염 방지를 위한 AI 특화 보안 제어
    - OAuth 프록시 보안을 통한 혼동된 대리인 공격 방지
    - 샌드박싱 및 격리를 통한 도구 실행 보안
    - 종속성 검증을 통한 공급망 보안 제어
    - SIEM 통합을 통한 모니터링 및 탐지 제어
    - 자동화 기능을 포함한 사고 대응 및 복구
  - **구현 예제**: 상세한 YAML 구성 블록 및 코드 예제 추가
  - **Microsoft 솔루션 통합**: Azure 보안 서비스, GitHub Advanced Security 및 엔터프라이즈 ID 관리에 대한 포괄적인 설명

#### 고급 주제 보안 (05-AdvancedTopics/mcp-security/) - 프로덕션 환경에 바로 적용할 수 있는 구현
- **README.md**: 엔터프라이즈 보안 구현을 위해 전면 재작성
  - **최신 사양에 맞춘 정렬**: 필수 보안 요구 사항을 포함한 MCP Specification 2025-06-18에 맞게 업데이트
  - **인증 강화**: 포괄적인 .NET 및 Java Spring Security 예제를 통한 Microsoft Entra ID 통합
  - **AI 보안 통합**: 상세한 Python 예제를 포함한 Microsoft Prompt Shields 및 Azure Content Safety 구현
  - **고급 위협 완화**: 다음 항목에 대한 포괄적인 구현 예제
    - PKCE 및 사용자 동의 검증을 통한 혼동된 대리인 공격 방지
    - 대상 그룹 검증 및 안전한 토큰 관리를 통한 토큰 전달 방지
    - 암호화 바인딩 및 행동 분석을 통한 세션 탈취 방지
  - **엔터프라이즈 보안 통합**: Azure Application Insights 모니터링, 위협 탐지 파이프라인 및 공급망 보안
  - **구현 체크리스트**: Microsoft 보안 생태계의 이점과 함께 필수 보안 제어와 권장 보안 제어를 명확히 구분

### 문서 품질 및 표준 준수
- **사양 참조**: 모든 참조를 최신 MCP Specification 2025-06-18로 업데이트
- **Microsoft 보안 생태계**: 모든 보안 문서에서 통합 지침 강화
- **실용적 구현**: 엔터프라이즈 패턴을 적용한 .NET, Java 및 Python의 상세한 코드 예제 추가
- **리소스 구성**: 공식 문서, 보안 표준 및 구현 가이드를 포괄적으로 분류
- **시각적 표시**: 필수 요구 사항과 권장 사례를 명확히 표시


#### 핵심 개념 (01-CoreConcepts/) - 전면 현대화
- **프로토콜 버전 업데이트**: 날짜 기반 버전 관리를 사용하는 최신 MCP Specification 2025-06-18을 참조하도록 업데이트 (YYYY-MM-DD 형식)
- **아키텍처 개선**: 현재 MCP 아키텍처 패턴을 반영하도록 호스트, 클라이언트 및 서버 설명 강화
  - 호스트를 여러 MCP 클라이언트 연결을 조정하는 AI 애플리케이션으로 명확히 정의
  - 클라이언트를 일대일 서버 관계를 유지하는 프로토콜 커넥터로 설명
  - 로컬 및 원격 배포 시나리오를 포함하도록 서버 설명 강화
- **프리미티브 재구성**: 서버 및 클라이언트 프리미티브 전면 개편
  - 서버 프리미티브: 리소스 (데이터 원본), 프롬프트 (템플릿), 도구 (실행 가능한 함수) 에 대한 상세한 설명과 예제 제공
  - 클라이언트 프리미티브: 샘플링 (LLM 완성), 엘리시테이션 (사용자 입력), 로깅 (디버깅/모니터링)
  - 최신 검색 방식 (`*/list`), 검색 (`*/get`), 실행 (`*/call`) 패턴을 반영하도록 업데이트
- **프로토콜 아키텍처**: 2계층 아키텍처 모델 도입
  - 데이터 계층: 수명 주기 관리 및 프리미티브를 포함한 JSON-RPC 2.0 기반
  - 전송 계층: STDIO (로컬) 및 SSE를 지원하는 Streamable HTTP (원격) 전송 메커니즘
- **보안 프레임워크**: 명시적 사용자 동의, 데이터 개인정보 보호, 도구 실행 안전성 및 전송 계층 보안을 포함하는 포괄적인 보안 원칙
- **통신 패턴**: 초기화, 검색, 실행 및 알림 흐름을 보여주도록 프로토콜 메시지 업데이트
- **코드 예제**: 다중 언어 예제 새로 정비 (.NET, Java, Python, JavaScript) 현재 MCP SDK 패턴을 반영

#### 보안 (02-Security/) - 포괄적인 보안 전면 개편  
- **표준 정렬**: MCP Specification 2025-06-18 보안 요구 사항에 완전히 부합
- **인증의 발전**: 사용자 지정 OAuth 서버에서 외부 ID 공급자 위임으로의 발전을 문서화 (Microsoft Entra ID)
- **AI 특화 위협 분석**: 최신 AI 공격 벡터에 대한 설명 강화
  - 실제 사례를 포함한 상세한 프롬프트 인젝션 공격 시나리오
  - 도구 오염 메커니즘 및 "미끼 후 바꿔치기" 공격 패턴
  - 컨텍스트 윈도 오염 및 모델 혼란 공격
- **Microsoft AI 보안 솔루션**: Microsoft 보안 생태계에 대한 포괄적인 설명
  - 고급 탐지, 강조 표시 및 구분 기호 기법을 적용한 AI Prompt Shields
  - Azure Content Safety 통합 패턴
  - 공급망 보호를 위한 GitHub Advanced Security
- **고급 위협 완화**: 다음에 대한 상세한 보안 제어
  - MCP 특화 공격 시나리오 및 암호화 세션 ID 요구 사항을 포함한 세션 탈취
  - 명시적 동의 요구 사항을 포함한 MCP 프록시 시나리오의 혼동된 대리인 문제
  - 필수 검증 제어를 통한 토큰 전달 취약점
- **공급망 보안**: 기반 모델, 임베딩 서비스, 컨텍스트 공급자 및 타사 API를 포함하도록 AI 공급망 범위 확장
- **기반 보안**: 제로 트러스트 아키텍처 및 Microsoft 보안 생태계를 포함한 엔터프라이즈 보안 패턴과의 통합 강화
- **리소스 구성**: 유형별로 포괄적인 리소스 링크 분류 (공식 문서, 표준, 연구 자료, Microsoft 솔루션, 구현 가이드)

### 문서 품질 개선
- **체계적인 학습 목표**: 구체적이고 실행 가능한 결과를 포함하도록 학습 목표 강화 
- **상호 참조**: 관련 보안 주제와 핵심 개념 주제 간 링크 추가
- **최신 정보**: 모든 날짜 참조 및 사양 링크를 최신 표준에 맞게 업데이트
- **구현 지침**: 두 섹션 전반에 구체적이고 실행 가능한 구현 지침 추가

## 2025년 7월 16일

### README 및 탐색 개선
- README.md의 교육과정 탐색 기능을 전면 재설계
- 다음 대체 `<details>` 태그를 접근성이 더 높은 표 기반 형식으로 변경
- 새로운 "alternative_layouts" 폴더에 대체 레이아웃 옵션 생성
- 카드형, 탭 스타일 및 아코디언 스타일 탐색 예제 추가
- 최신 파일을 모두 포함하도록 저장소 구조 섹션 업데이트
- 명확한 권장 사항을 포함하도록 "이 교육과정을 사용하는 방법" 섹션 개선
- MCP 사양 링크가 올바른 URL을 가리키도록 업데이트
- 컨텍스트 엔지니어링 섹션 추가 (5.14) 교육과정 구조에 포함

### 학습 가이드 업데이트
- 현재 저장소 구조에 맞게 학습 가이드 전면 개정
- MCP 클라이언트 및 도구, 인기 MCP 서버를 위한 새 섹션 추가
- 모든 주제를 정확히 반영하도록 시각적 교육과정 맵 업데이트
- 모든 전문 분야를 다루도록 고급 주제 설명 개선
- 실제 예제를 반영하도록 사례 연구 섹션 업데이트
- 이 종합 변경 로그 추가

### 커뮤니티 기여 (06-CommunityContributions/)
- 이미지 생성용 MCP 서버에 대한 상세 정보 추가
- VSCode에서 Claude 사용에 관한 포괄적인 섹션 추가
- Cline 터미널 클라이언트 설치 및 사용 지침 추가
- 인기 있는 모든 클라이언트 옵션을 포함하도록 MCP 클라이언트 섹션 업데이트
- 더욱 정확한 코드 샘플로 기여 예제 개선

### 고급 주제 (05-AdvancedTopics/)
- 모든 전문 주제 폴더를 일관된 이름 지정 방식으로 정리
- 컨텍스트 엔지니어링 자료 및 예제 추가
- Foundry 에이전트 통합 문서 추가
- Entra ID 보안 통합 문서 개선

## 2025년 6월 11일

### 최초 작성
- MCP for Beginners 교육 과정의 첫 번째 버전을 공개
- 10개 주요 섹션의 기본 구조를 생성
- 탐색을 위한 Visual Curriculum Map 구현
- 여러 프로그래밍 언어로 초기 샘플 프로젝트 추가

### 시작하기 (03-GettingStarted/)
- 첫 번째 서버 구현 예제 작성
- 클라이언트 개발 지침 추가
- LLM 클라이언트 통합 지침 포함
- VS Code 통합 문서 추가
- 서버 전송 이벤트를 구현한 (SSE) 서버 예제

### 핵심 개념 (01-CoreConcepts/)
- 클라이언트-서버 아키텍처에 대한 자세한 설명 추가
- 주요 프로토콜 구성 요소에 대한 문서 작성
- MCP의 메시징 패턴 문서화

## 2025년 5월 23일

### 저장소 구조
- 기본 폴더 구조로 저장소 초기화
- 각 주요 섹션의 README 파일 작성
- 번역 인프라 설정
- 이미지 에셋 및 다이어그램 추가

### 문서
- 교육 과정 개요가 담긴 초기 README.md 작성
- 추가 CODE_OF_CONDUCT.md 및 SECURITY.md
- 도움말을 받는 방법에 대한 지침을 포함한 SUPPORT.md 설정
- 예비 학습 가이드 구조 작성

## 2025년 4월 15일

### 계획 및 프레임워크
- MCP for Beginners 교육 과정의 초기 계획 수립
- 학습 목표와 대상 독자 정의
- 교육 과정의 10개 섹션 구조 개요 작성
- 예제와 사례 연구를 위한 개념적 프레임워크 개발
- 핵심 개념을 위한 초기 프로토타입 예제 작성

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->