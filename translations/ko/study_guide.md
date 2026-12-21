# 초보자를 위한 MCP 학습 가이드

MCP 이해부터 구축, 보안 설정, 적용까지 다섯 단계를 따라가세요
나만의 통합을 만드세요. 먼저 [기본 README](./README.md)를 살펴보고, 학습 계획을 세울 때 아래
학습 경로를 활용하고, 생소한 용어가 나오면 가까이에 있는
[용어집](./00-Introduction/glossary.md) 을 참고하세요.

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
사양 및 링크된 교육과정 진입점을 확인한 날짜는
2026년 12월 3일입니다. 강의의 대상 개정판이 모든
외부 호스트나 서비스에서 지원된다는 보장은 없습니다. 해당 강의의 호환성 안내를 따르세요.

## 학습 경로 선택

- **MCP가 처음이라면:** 에서 시작하세요 [이해하기](#stage-1-understand)를 완료한 다음
  [구축하기](#stage-2-build), [보안 설정하기](#stage-3-secure)와
  [적용하기](#stage-4-apply) 를 마친 후 [더 깊이 알아보기](#stage-5-go-further) 항목을 선택하세요.
- **선택형 빠른 경로:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **예상 소요 시간 180~345분 (약 3~6시간), 설정 시간 제외.** 이 경로에서는
  구축하기 강의를 건너뜁니다. 이후 필요하면 [2단계](#stage-2-build) 에서 다시 살펴본 후
  LLM 클라이언트, 호스트 통합 또는 원격 전송을 사용하세요.
- **로컬 서버를 이미 구축했다면:** 이해하기 및 구축하기의 마일스톤을 확인한 다음
  보안 설정하기에서 시작하세요. 모든 구현 언어를 익힐 필요 없이 하나만 선택하세요.
- **클라우드 액세스 없이 학습하려면:** 이해하기와 구축하기의 로컬
  서버/클라이언트 연습을 진행하세요. 모델 공급자, ID 공급자 및
  배포 연습에는 각각 별도의 사전 요건이 있습니다. 교육과정을 읽기 위해
  서비스를 프로비저닝하지 마세요.

## 시작하기 전에

이해하기 단계에는 MCP 경험이나 클라우드 계정이 필요하지 않습니다. 구축하기 단계에서는 지원되는 언어 하나로
파일을 수정하고 터미널 명령을 실행할 수 있으면 됩니다.
언어 환경을 준비하려면 [시작하기](./03-GettingStarted/README.md) 안내를 참고하세요. 여기에는 해당 언어의
런타임, 패키지 관리자 및 편집기가 포함됩니다. 각 샘플 README에 자체
종속 항목과 명령이 안내되어 있습니다.

호스트는 [모델 액세스](./00-Introduction/glossary.md#host) 및 권한을 관리하고,
호스트의 [클라이언트는](./00-Introduction/glossary.md#client) 와 통신합니다
[서버](./00-Introduction/glossary.md#server). 모델은
[도구](./00-Introduction/glossary.md#tool) 호출을 제안할 수 있지만 MCP 클라이언트는 아닙니다.
실제 데이터나 쓰기 권한이 있는 도구를 연결하기 전에 로컬 계산기로 시작하세요.

**레벨은 시작에 필요한 기술을 나타냅니다:** 초급은 이전 MCP 작업 경험이 없음을 의미합니다.
중급은 로컬 도구를 구축하고 검사할 수 있음을 의미하며, 고급은 도구를
테스트하고 권한 부여의 경계도 설명할 수 있음을 의미합니다.

**모든 시간은 계획을 위한 예상치이며, 실제 완료 시간의 측정값이 아닙니다.** 개념 또는 사례 연구 읽기에는
20~40분, 일반적인 실습 강의에는 45~90분, 고급 통합에는 60~120분을 예상하세요.
예외는 아래에 표시되어 있습니다. 시간에는 런타임 설치, 다운로드, 클라우드 프로비저닝
및 문제 해결 시간이 포함되지 않습니다. 탐색 색인과 대체 언어 솔루션은
추가로 시간을 산정하는 강의가 아닙니다.
시간 산정 대상에 포함되지 않습니다.

## 5단계 학습 경로

| 단계 | 목표 | 다음 단계로 넘어갈 준비가 되면 할 수 있는 일... |
| --- | --- | --- |
| [1. 이해하기](#stage-1-understand) | 프로토콜과 그 경계를 설명하기 | 호스트, 클라이언트, 서버, 도구, 리소스 및 프롬프트를 구분합니다. |
| [2. 구축하기](#stage-2-build) | 로컬 서버와 클라이언트를 실행하고 검사하기 | 도구를 호출하고, 인수와 결과를 검사하며, 전송 방식을 설명합니다. |
| [3. 보안 설정하기](#stage-3-secure) | 통합을 공유하기 전에 액세스를 보호하기 | 인증과 권한 부여를 구분하고 권한이 없는 작업을 거부합니다. |
| [4. 적용하기](#stage-4-apply) | 실제 시나리오에서 통합을 테스트하고 사용하기 | 테스트 통과를 입증하고, 실패를 설명하며, 배포 제어의 근거를 제시합니다. |
| [5. 더 깊이 알아보기](#stage-5-go-further) | 전문 분야를 선택하거나 기여하기 | 선택한 분기를 완료하고 가정 및 제한 사항을 문서화합니다. |

각 강의에는 아래에 하나의 **기본 단계가 지정되어 있습니다** 폴더 번호는 고정되어 있습니다.
학습 순서가 단순히 디렉터리 순서와 같지는 않습니다. 보조 샘플 및 솔루션
README는 상위 강의와 같은 단계에 속합니다. 참고 자료와
용어집은 어느 단계에서든 다시 살펴볼 수 있습니다.

## 1단계: 이해하기

**진입 요건:** MCP 경험이 필요하지 않습니다. **레벨:** 초급.
아래 순서대로 읽으세요. 용어집은 외워야 할 항목이 아니라 참고 자료로 활용하세요.

| 순서 | 강의 | 예상 시간 |
| --- | --- | --- |
| 1 | [00 소개](./00-Introduction/README.md) | 20~40분 |
| 2 | [01 핵심 개념](./01-CoreConcepts/README.md) | 20~40분 |
| 3 | [2026-07-28 사양](./01-CoreConcepts/mcp-2026-07-28.md) | 20~40분 |

**체크포인트:** 호스트가 클라이언트를 사용해 서버를 호출하는 방식을 설명하고,
각각 하나씩 예를 들어 [리소스](./00-Introduction/glossary.md#resource),
[프롬프트](./00-Introduction/glossary.md#prompt)와 도구를 제시하세요. 도구
설명만으로 실행 권한이 부여되지 않는 이유도 설명하세요. 다음으로 구축하기를 진행하세요.

## 2단계: 구축하기

**진입 요건:** 이해하기 체크포인트 완료 및 프로그래밍 환경 하나 구성.
**레벨:** 초급. 먼저
[환경 설정](./03-GettingStarted/README.md)을 마친 다음 핵심 순서를 따르세요.
LLM 클라이언트에는 해당 강의에 설명된 공급자 구성이 필요합니다.
자격 증명을 소스 파일에 넣지 마세요.

| 순서 | 강의 | 예상 시간 |
| --- | --- | --- |
| 1 | [03.01 첫 서버 만들기](./03-GettingStarted/01-first-server/README.md) | 45~90분 |
| 2 | [03.02 클라이언트](./03-GettingStarted/02-client/README.md) | 45~90분 |
| 3 | [03.03 LLM 클라이언트](./03-GettingStarted/03-llm-client/README.md) | 45~90분 |
| 4 | [03.04 VS Code 통합](./03-GettingStarted/04-vscode/README.md) | 45~90분 |
| 5 | [03.05 stdio 전송](./03-GettingStarted/05-stdio-server/README.md) | 45~90분 |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45~90분 |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30~45분 |
| 선택 | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45~90분 |
| 선택 | [03.12 MCP 호스트 구성](./03-GettingStarted/12-mcp-hosts/README.md) | 45~90분 |
| 선택 – 클라우드 필요 | [03.16 Foundry Toolbox란?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, 유료 리소스) | 30~45분 |

03.02의 경우 [완전한 클라이언트 예제](./03-GettingStarted/02-client/complete_examples.md)
는 선택형 보조 자료이며, 시간을 별도로 산정하는 핵심 단계가 아닙니다.

선택 강의는 대체 호스트/도구 사용 연습이며,
이후 모든 강의의 사전 요건은 아닙니다. 안내된 편집기와 계정 요건을 확인하세요.
모델 공급자 계정이 없다면 먼저 로컬 서버/클라이언트
및 전송 작업을 완료하고 나중에 LLM 연습으로 돌아오세요.

Inspector에서는 패치된 2.18.0 릴리스를 사용하고 최신 프로토콜을 선택하세요.
레지스트리에 해당 버전이 없다면
[Inspector 가이드](./03-GettingStarted/13-mcp-inspector/README.md) 에서 연결하는
소스 빌드 CLI 대안을 사용하세요. 문제가 있는 2.17.0 릴리스로 대체하지 마세요.

**체크포인트:** 클라이언트를 통해 계산기를 호출하고 결과를 검사한 다음,
다음의 차이를 설명하세요: [stdio](./00-Introduction/glossary.md#stdio) 와
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
도움이 된다면 지금 [03.08 테스트](./03-GettingStarted/08-testing/README.md)
의 로컬 검사 방법을 연습하세요. 이 강의의 기본 단계는 적용하기입니다. 인증되지 않은 예제는 로컬에서만 사용하고, 민감한 데이터를 사용하거나 서버를 공유하기 전에 보안 설정하기를 진행하세요.
그런 다음 보안 설정하기를 계속 진행하세요.

## 3단계: 보안 설정하기

**진입 요건:** 구축하기 체크포인트 완료. **레벨:** 실습은 중급입니다.
보안 개요는 초급자도 볼 수 있습니다. 보조 자료의
레벨은 아래에 별도로 표시되어 있습니다.
애플리케이션에 자격 증명을 추가하기 전에 개요를 읽으세요.

| 순서 | 강의 | 예상 시간 |
| --- | --- | --- |
| 1 | [02 보안 개요](./02-Security/README.md) | 20~40분 |
| 2 | [03.11 간단한 인증](./03-GettingStarted/11-simple-auth/README.md) | 60~120분 |
| 3 | [05 OAuth 권한 부여](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60~120분 |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60~120분 |

Entra 연습을 하려면 테넌트/애플리케이션 구성이 필요합니다. 자세한 내용은 해당
README를 참고하세요. 액세스 권한이 없다면 프로비저닝 없이 설계만 읽어보세요.
기본 인증 또는 독립형
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) 시연은 대체할 수 없습니다
MCP HTTP 권한 부여 흐름을.

필요에 따라 다음 보조 자료를 읽으세요. 모두 보안 설정하기 단계에 속합니다. 엔터프라이즈
체크리스트는 선택형 참고 자료이며, 첫 로컬 서버를 위한 사전 요건은 아닙니다.

| 읽기 자료 또는 연습 | 레벨 | 예상 시간 |
| --- | --- | --- |
| [보안 모범 사례](./02-Security/mcp-security-best-practices.md) | 중급~고급 | 30분 |
| [보안 제어](./02-Security/mcp-security-controls.md) | 고급 | 40분 |
| [모범 사례 빠른 참조](./02-Security/mcp-best-practices.md) | 중급 | 30분 |
| [Azure Content Safety 개념](./02-Security/azure-content-safety.md) | 초급~중급 | 20분 |
| [Azure Content Safety 구현](./02-Security/azure-content-safety-implementation.md) (설계 참고 자료) | 중급 | 20분 |
| [CIMD 및 레거시 DCR 비교](./02-Security/samples/cimd-dcr-auth/README.md) | 고급 | 60~120분 |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) 는 다음을 설명합니다:
클라이언트 메타데이터. [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
은 더 이상 사용되지 않는 등록 대안입니다.

**체크포인트:** 다음 차이를 설명하세요: [인증](./00-Introduction/glossary.md#authentication)
과 [권한 부여](./00-Introduction/glossary.md#authorization). 다음을 식별하세요:
액세스 토큰의 대상 서비스와 로컬 연습에서 권한이 없는
요청이 거부되는 것을 보여주세요. OAuth 및 Entra 강의는
모듈 05에 저장되어 있지만 이 단계에 속합니다. 배포 강의와
ID에 종속된 더 깊이 알아보기 통합을 진행하기 전에 다시 살펴보세요.

## 4단계: 적용하기

**진입 요건:** 보안 설정하기 체크포인트 완료. **레벨:** 중급.
테스트와 배포를 위해 모듈 03으로 돌아간 다음, 모듈 04에서 해당 기술을 적용하고
모듈 08에서 안정성을 검토한 후 모듈 09에서 사례 연구를 선택하세요.
배포에는 해당 강의에 안내된 플랫폼별 사전 요건이 필요하며
비용이 발생할 수 있습니다. 배포 설계가 환경 준비를 입증하는 것은 아닙니다.

| 순서 | 강의 | 예상 시간 |
| --- | --- | --- |
| 1 | [03.08 테스트](./03-GettingStarted/08-testing/README.md) | 45~90분 |
| 2 | [03.09 배포](./03-GettingStarted/09-deployment/README.md) | 60~120분 |
| 3 | [04 실용적 구현](./04-PracticalImplementation/README.md) | 60~120분 |
| 4 | [04 페이지 매김](./04-PracticalImplementation/pagination/README.md) | 45~90분 |
| 선택형 연습 | [04 캐싱](./04-PracticalImplementation/caching/README.md) | 30~45분 |
| 5 | [08 모범 사례](./08-BestPractices/README.md) | 20~40분 |
| 선택형 연습 | [08 안정성 사이드카](./08-BestPractices/reliability-sidecars/README.md) | 60~120분 |
| 선택형 연습 | [08 도구 설계](./08-BestPractices/tool-design/README.md) | 60~90분 |
| 6 | [09 사례 연구 개요](./09-CaseStudy/README.md) | 20~40분 |

핵심 연습을 마친 다음 사례 연구를 선택하세요. 다음은 모두 선택 사항이며,
참조된 모든 서비스를 배포할 필요는 없습니다:

| 사례 연구 | 예상 시간 |
| --- | --- |
| [여행사](./09-CaseStudy/travelagentsample.md) | 20~40분 |
| [Azure DevOps 및 YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20~40분 |
| [문서 검색, 학습 계획 및 편집기 통합](./09-CaseStudy/docs-mcp/README.md) | 45~90분 |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20~40분 |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20~40분 |
| [소셜 게시](./09-CaseStudy/publora-social-publishing.md) | 20~40분 |

**체크포인트:** 선택한 샘플의 검사를 실행하고, 예상되는 실패 한 가지를 설명한 다음
외부 서비스 및 권한 요구 사항을 파악하세요.
공유하기 전에 Secure로 돌아가 구성
변경 후 Testing을 다시 진행하세요. Go further 분기로 계속 진행하되, 모든 분기를 완료할 필요는 없습니다.

## 5단계: 더 나아가기

**시작 조건:** 체크포인트를 적용하고 아래 분기의 사전 요구 사항을 충족하세요.
고급 강의를 디렉터리 순서대로 모두 읽기보다는 목표에 맞는 주제를 선택하세요.
디렉터리의 [고급 주제 색인](./05-AdvancedTopics/README.md)
및 [샘플 색인](./05-AdvancedTopics/samples/README.md) 에서 읽을거리와
구현을 연결해 볼 수 있습니다. OAuth와 Entra는 Secure 단계에서 계속 다룹니다.

### 구현 확장하기

**수준:** 고급. 테스트한 로컬 서버를 출발점으로 사용하세요.
공급자 기반 주제에는 각 강의에 명시된 자격 증명과 리소스가
필요합니다. 공급자를 직접 사용한 생성은 더 이상 사용되지 않는 MCP Sampling 기능이 아닙니다.
직접 생성 연습에서는 Responses API 및 reasoning-effort 설정과 호환되는
지원 배포를 선택하세요. 강의의
사전 요구 사항과 비용을 확인하세요. 로컬 테스트에는 클라우드 계정이 필요하지 않습니다.

| 강의 | 추가 사전 요구 사항 또는 초점 | 예상 시간 |
| --- | --- | --- |
| [03.10 고급 서버 사용법](./03-GettingStarted/10-advanced/README.md) | 도구, 리소스, 프롬프트 | 60~120분 |
| [03.14 사용자 또는 모델에게 질문하기 (이동됨)](./03-GettingStarted/14-sampling/README.md) | 이전 북마크를 위해 남겨 두었습니다. 3.18로 연결됩니다. (사용자에게 질문하기) 및 5.6 또는 3.3의 (모델에게 질문하기) | 5분 |
| [03.15 MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | Apps를 지원하는 호환 호스트 | 60~120분 |
| [03.16 Foundry Toolbox란?](./03-GettingStarted/16-foundry-toolbox/README.md) (선택 사항 – 클라우드 필요) | Azure 구독 및 Toolbox가 포함된 Foundry 프로젝트 (유료 리소스) | 30~45분 |
| [03.17 상태 비저장 요청 및 명시적 핸들](./03-GettingStarted/17-stateless-core/README.md) | 첫 번째 서버/클라이언트 강의; Python, TypeScript 또는 C# (Java 및 Rust 포트에서는 핵심 교환만 다룹니다); 클라우드 종속성 없음 | 45~60분 |
| [03.18 여러 차례 왕복하는 사용자 입력](./03-GettingStarted/18-multi-round-trip/README.md) | 상태 비저장 요청; Python, TypeScript 또는 C#; 민감하지 않은 로컬 입력; Python의 URL 모드 및 Java URL 모드 동등성 클라이언트 | 45~60분 |
| [03.19 구독 및 변경 이벤트](./03-GettingStarted/19-subscriptions/README.md) | 상태 비저장 요청 및 캐싱 실습; Python 전용; 클라우드 종속성 없음 | 30~45분 |
| [03.20 11월 피어를 마이그레이션하고 실행된 프로토콜 입증하기](./03-GettingStarted/20-migrate-legacy-peer/README.md) | 상태 비저장 요청; Python 실습 및 Python, TypeScript, C용 마이그레이션 카드#, Java 및 Rust; 클라우드 종속성 없음 | 60~75분 |
| [05 Azure 통합](./05-AdvancedTopics/mcp-integration/README.md) | 실제 작업을 위한 Azure 구성 | 60~120분 |
| [05 멀티모달](./05-AdvancedTopics/mcp-multi-modality/README.md) | 선택한 미디어에 대한 모델/공급자 지원 | 60~120분 |
| [05 OAuth 배포 설계 부록](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (선택 사항) | [로컬 OAuth 강의](./05-AdvancedTopics/mcp-oauth2-demo/README.md) 및 [사례 연구](./09-CaseStudy/README.md) | 60~120분 |
| [05 명시적 컨텍스트](./05-AdvancedTopics/mcp-root-contexts/README.md) | 리소스 URI 및 권한 부여 | 60~120분 |
| [05 라우팅](./05-AdvancedTopics/mcp-routing/README.md) | 요청 처리 및 도구 스키마 | 60~120분 |
| [05 모델 직접 호출](./05-AdvancedTopics/mcp-sampling/README.md) | 명시적 모델 공급자 구성, 비용 한도 및 동의 | 60~120분 |
| [05 확장](./05-AdvancedTopics/mcp-scaling/README.md) | 신뢰성 및 배포 강의 적용 | 60~120분 |
| [05 보안 강화](./05-AdvancedTopics/mcp-security/README.md) | 먼저 Secure를 다시 살펴보세요 | 60~120분 |
| [05 웹 검색 도구 샘플](./05-AdvancedTopics/web-search-mcp/README.md) | 실시간 검색을 위한 SerpAPI 자격 증명 | 60~120분 |
| [05 실시간 스트리밍](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Streamable HTTP 및 취소 | 60~120분 |
| [05 실시간 검색](./05-AdvancedTopics/mcp-realtimesearch/README.md) | 검색 워크플로 및 결과 처리 | 60~120분 |
| [05 Foundry 에이전트 통합](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | 실시간 통합을 위한 Foundry 구성 | 60~120분 |
| [05 컨텍스트 엔지니어링](./05-AdvancedTopics/mcp-contextengineering/README.md) | 명시적 컨텍스트 및 도구 결과 | 60~120분 |
| [05 사용자 지정 전송 방식](./05-AdvancedTopics/mcp-transport/README.md) | 표준 전송 방식 및 JSON-RPC | 60~120분 |
| [05 프로토콜 기능](./05-AdvancedTopics/mcp-protocol-features/README.md) | 검색, 메타데이터 및 오류 | 60~120분 |
| [05 적대적 멀티 에이전트 추론](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | 에이전트 오케스트레이션 및 범위가 제한된 도구 액세스 | 60~120분 |
| [05.18 Foundry Toolbox를 사용하는 호스팅 에이전트](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (선택 사항 – 클라우드 필요) | 강의 03.16; Azure 구독, Toolbox가 포함된 Foundry 프로젝트 및 배포된 모델 (유료 리소스); Python 또는 .NET 전용 | 60~90분 |
| [05.19 베타 확장 기능: Skills, Server Cards 및 Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (선택 과목) | 프로토콜 기능; Python 전용; 로컬 폴링 모드 Events 픽스처 | 45~60분 |
| [05.20 Tasks 확장: 약속이 아니라 작업 반환하기](./05-AdvancedTopics/mcp-tasks/README.md) | 프로토콜 기능; Python 또는 C#; 로컬 작업 저장소 | 60~75분 |
| [05.21 게이트웨이 정책: 게이트웨이가 실제로 전달하는 요청 승인하기](./05-AdvancedTopics/mcp-gateway-policy/README.md) | 상태 비저장 요청 및 OAuth 기초; Python 또는 TypeScript; 로컬 발급자; 선택적 APIM 정책은 적용되지 않음 | 75~90분 |
| [05.22 엔터프라이즈 인증: 이 토큰은 누가 발급했고, 누구를 위한 것인가?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | OAuth 기초 및 [보안 강의](./02-Security/README.md); Python 또는 TypeScript; 로컬 발급자만 사용하며 Entra 또는 Okta 테넌트는 사용하지 않음 | 60~90분 |

### 커뮤니티에서 배우기

**수준:** 중급. 구체적인 질문이나 논의할 작은 변경 사항을 준비하세요.
06을 읽은 다음 07을 읽으세요. 서버 가이드는 모든 통합을
보증하는 문서가 아니라 참고 자료로 사용하세요.

| 강의 | 예상 시간 |
| --- | --- |
| [06 커뮤니티 기여](./06-CommunityContributions/README.md) | 20~40분 |
| [06 발견은 신뢰와 다릅니다](./06-CommunityContributions/discover-vs-trust/README.md) | 45~60분 |
| [07 초기 도입에서 얻은 교훈](./07-LessonsfromEarlyAdoption/README.md) | 20~40분 |
| [07 Microsoft MCP 서버 가이드](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20~40분 |

### 전체 워크플로 구축하기

**수준:** 중급. 다음을 따르세요:
[모듈 10 사전 요구 사항](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
Python, Git, 편집기 및 선택한 브라우저/모델 실습에 관한 요구 사항입니다.
다음 실습을 순서대로 완료하세요:

| 실습 | 예상 시간 |
| --- | --- |
| [10.1 모델과 에이전트 살펴보기](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45~90분 |
| [10.2 브라우저 에이전트 연결하기](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45~90분 |
| [10.3 날씨 서버 구축하기](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45~90분 |
| [10.4 개발 워크플로 자동화하기](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45~90분 |

### 데이터베이스 검색 추가하기

**수준:** 고급. 다음을 사용하세요:
[데이터베이스 및 RAG 실습 개요](./11-MCPServerHandsOnLabs/README.md)
오프라인 실습이나 구성된 PostgreSQL 작업 중 하나를 선택하는 데/Azure 작업
을 위한 안내입니다. [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
와 [임베딩](./00-Introduction/glossary.md#embedding) 을 추가 MCP 기본 요소가 아니라 애플리케이션 개념으로
익히세요. 실습은 하나의 애플리케이션을 구성하므로 순서대로 진행하세요.

| 실습 | 예상 시간 |
| --- | --- |
| [11.00 소개](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45~90분 |
| [11.01 아키텍처](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45~90분 |
| [11.02 보안](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45~90분 |
| [11.03 설정](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45~90분 |
| [11.04 데이터베이스](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45~90분 |
| [11.05 MCP 서버](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45~90분 |
| [11.06 도구](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45~90분 |
| [11.07 시맨틱 검색](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45~90분 |
| [11.08 테스트](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45~90분 |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45~90분 |
| [11.10 배포](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45~90분 |
| [11.10 선택 과목: 실제 복제본 두 개](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45~60분 |
| [11.11 모니터링](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45~90분 |
| [11.12 모범 사례](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45~90분 |

### 다른 호스트 살펴보기

**수준:** 중급. 다음을 사용하세요:
[도구 개요](./12-tooling/README.md) 를 참고하고 호스트의 지원 여부를 확인하세요.
서버를 연결하기 전에 프로토콜 개정 버전과 권한 모델을 확인하세요.

| 강의 | 예상 시간 |
| --- | --- |
| [12.01 GitHub Copilot 앱의 MCP](./12-tooling/01-copilot-app/README.md) | 45~90분 |

**체크포인트:** 선택한 분기에서 추가되는 내용을 설명하고, 가능한 경우 로컬
연습을 재현한 다음 로컬 픽스처와 실제 공급자의
동작을 구분하세요. 전송 방식, 자격 증명, 데이터 액세스
또는 부작용을 변경할 때마다 Testing과 Secure를 다시 확인하세요.

## 계속 학습하기

정의는 [용어집](./00-Introduction/glossary.md) 을, 프로토콜
[공식 MCP 문서](https://modelcontextprotocol.io/) 지침은
을, SDK 및 사양 개발은 [MCP GitHub 조직](https://github.com/modelcontextprotocol)
을 참고하세요.

작은 개선 사항에 기여하려면 다음 안내를 따르세요:
[커뮤니티 기여](./06-CommunityContributions/README.md).
이 커리큘럼에는 언어별 샘플, 소스 일러스트레이션 및
자동 생성된 번역이 포함되어 있습니다. 소스 변경 작업을 시작할 때는 영어 강의와 해당 샘플의
README를 출발점으로 사용하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->