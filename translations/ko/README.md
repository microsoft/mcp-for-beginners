# 초보자를 위한 모델 컨텍스트 프로토콜 (MCP) 가이드

![초보자를 위한 MCP](../../translated_images/ko/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub 기여자](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub 이슈](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub 풀 리퀘스트](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![풀 리퀘스트 환영](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP 인기 목록](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub 감시자](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub 포크](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub 별점](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

이 오픈 소스 커리큘럼은 모델 컨텍스트 프로토콜의 기본 개념을 소개합니다 (MCP) .NET을 비롯한 여러 언어의 실제 사례를 통해 (C#), Java, TypeScript, JavaScript, Rust, Python을 다룹니다. 개발자를 위해 설계되었으며, 요청 기반 서버의 첫 구축부터 검색, 권한 부여, 테스트, 배포, 라우팅 및 확장에 이르기까지 모듈식의 확장 가능하고 안전한 AI 워크플로를 구축하는 실용적인 기법에 중점을 둡니다.

## 학습 내용

- MCP 호스트, 클라이언트, 서버 및 각 요소의 기능을 설명합니다.
- MCP의 무상태 요청 기반 모델이 작동하는 방식을 설명합니다. 설정해야 할 세션은 없으며, 서버는 `server/discover`를 통해 자체 정보를 설명하고 각 요청에는 자체 메타데이터가 포함됩니다.
- MCP 서버를 구축하고 테스트한 다음 클라이언트를 연결합니다.
- MCP 애플리케이션에 보안 모범 사례를 적용합니다.
- 실제 프로젝트에서 MCP를 사용하고 고급 패턴을 살펴봅니다.

## 빠른 시작

기본적인 프로그래밍 지식, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)및 [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/)가 필요합니다. npm도 포함되어 있습니다.

1. 저장소를 복제하고 VS Code에서 엽니다:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   번역 없이 다운로드하려면 [다국어 지원](#multi-language-support).
2. 를 참조하세요. 다음을 설치하고 빌드합니다: [TypeScript 첫 번째 서버 샘플](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. 샘플에 설명된 대로 `npm run inspector` 를 실행합니다. 패치된 Inspector 2.18.0 릴리스를 사용하고, 최신 프로토콜을 선택한 뒤 연결하여 `add` 를 `1` 및 `2`와 함께 호출합니다. 결과는 `3`여야 합니다. [Inspector 가이드](./03-GettingStarted/13-mcp-inspector/README.md) 에서 도구와 2.17.0 보안 권고를 설명합니다.

   Inspector 패키지를 레지스트리에서 사용할 수 없다면 [소스 빌드 안내](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)를 따르고, 샘플 디렉터리에서 다음 명령을 실행합니다. 여기서 `<inspector-cli-path>` 는 빌드된 CLI 경로로 바꾸세요:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. 이어서 [첫 번째 서버 강의](./03-GettingStarted/01-first-server/README.md) 와 [학습 과정](#your-learning-journey)을 진행합니다. 다른 언어를 사용하려면 다음과 같은 [계산기 샘플](#basic-mcp-calculator-samples)을 선택하세요: [Python 계산기](./03-GettingStarted/samples/python/README.md).

## MCP 버전

이 커리큘럼은 다음을 대상으로 합니다: [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP는 날짜 기반 프로토콜 버전을 사용합니다. 자세한 내용은 [사양 버전 관리](https://modelcontextprotocol.io/specification/versioning) 및 [MCP의 변경 사항](./01-CoreConcepts/mcp-2026-07-28.md) 을 참조하세요.

버전 `2026-07-28` 을 사용하면 `initialize` 핸드셰이크와 `Mcp-Session-Id` 프로토콜 세션이 사라집니다. 도구를 호출하기 전에 세션을 열 필요가 없습니다. 각 요청에는 프로토콜 버전과 클라이언트 기능이 포함되며, 클라이언트는 서버가 지원하는 기능을 알아보기 위해 먼저 `server/discover` 를 호출할 수 있습니다. 애플리케이션은 자체 상태를 계속 유지할 수 있습니다. MCP에서 프로토콜이 상태를 전달하도록 요구하지 않을 뿐입니다. 의도적으로 이전 동작을 유지하는 강의에는 레거시라고 표시되어 있습니다.

## 현재 상태

2026년 12월 4일 기준으로 모듈 00~12의 강의와 1차 샘플은 MCP `2026-07-28`를 대상으로 합니다. 강의에서 언급하는 외부 서버, 호스트 및 공급자는 다른 개정판을 지원할 수 있습니다.

- **자동 검사:** 의 [샘플 검증 워크플로](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([정의는](../../.github/workflows/samples-ci.yml)) 에서 60개 작업을 통과했습니다. `main` 커밋 기준 `7977ad14`. 조건부 작업 하나는 건너뛰었습니다. Rust, Java, JavaScript와 TypeScript, .NET, Python이 포함됩니다. 일부 작업은 여러 샘플을 다루는 공용 테스트 모음입니다. 이후 변경 사항은 각 변경 사항의 풀 리퀘스트에서 검증됩니다.
- **검사로 입증되지 않는 사항:** 오프라인 빌드와 테스트를 실행합니다. 강의의 모든 코드 조각을 실행하지 않으며, 실제 모델 또는 클라우드 공급자, 로그인 흐름이나 그래픽 도구를 테스트하지도 않습니다. 계정이나 리소스가 필요한 단계는 각 강의의 사전 요구 사항을 확인하세요.
- **세부 정보 및 기록:** 의 [변경 로그](./changelog.md) 에는 날짜별 커리큘럼 변경 사항이 나열되어 있습니다. [수정 보고서](./REMEDIATION_REPORT.md) 에는 검증 범위와 남은 공백이 기록되어 있으며, [감사 보고서](./AUDIT_REPORT.md) 는 12월 2일의 과거 기준선을 나타냅니다.
- **번역:** 영어 파일만 수동으로 업데이트합니다. 번역본은 자동 생성되므로 최신 영어 변경 사항이 반영되지 않을 수 있습니다.

## 학습 과정

다음 단계를 순서대로 진행하거나 커리큘럼 표에서 주제를 선택하세요.

1. **이해하기:** 다음부터 시작하세요: [소개](./00-Introduction/README.md) 및 [핵심 개념](./01-CoreConcepts/README.md).
2. **구축하기:** 다음을 만듭니다: [첫 번째 서버](./03-GettingStarted/01-first-server/README.md), [클라이언트](./03-GettingStarted/02-client/README.md)및 [LLM 클라이언트](./03-GettingStarted/03-llm-client/README.md). 그런 다음 다음을 살펴봅니다: [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)및 [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). 선택 사항으로 다음을 사용해 볼 수 있습니다: [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) 및 기타 [MCP 호스트](./03-GettingStarted/12-mcp-hosts/README.md).
3. **보안 강화하기:** 다음을 학습합니다: [보안](./02-Security/README.md), [간단한 인증](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)및 [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **적용하기:** 다음을 살펴봅니다: [테스트](./03-GettingStarted/08-testing/README.md), [배포](./03-GettingStarted/09-deployment/README.md), [실용적인 구현](./04-PracticalImplementation/README.md), [모범 사례](./08-BestPractices/README.md)및 [사례 연구](./09-CaseStudy/README.md).
5. **더 깊이 알아보기:** 다음 항목 중에서 선택합니다: [고급 주제](./05-AdvancedTopics/README.md), [커뮤니티 기여](./06-CommunityContributions/README.md), [얼리 어답터 강의](./07-LessonsfromEarlyAdoption/README.md), [워크숍](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [데이터베이스 실습](./11-MCPServerHandsOnLabs/README.md)및 [도구](./12-tooling/README.md). 선택 사항으로 다음을 살펴봅니다: [고급 서버 사용](./03-GettingStarted/10-advanced/README.md), [MRTR 유도](./05-AdvancedTopics/mcp-protocol-features/README.md)및 [MCP 앱](./03-GettingStarted/15-mcp-apps/README.md).

## 전체 커리큘럼

시간은 실제 측정값이 아닌 대략적인 계획 추정치이며, 설정, 다운로드 및 클라우드 프로비저닝 시간은 포함하지 않습니다. 색인은 탐색용이며 별도의 학습 시간으로 계산되지 않습니다. <strong>초급</strong> 은 MCP 경험이 없다고 가정하고, <strong>중급</strong> 은 로컬 도구를 구축할 수 있다고 가정하며, <strong>고급</strong> 은 도구를 안전하게 보호하고 테스트할 수 있다고 가정합니다. 각 강의에는 자체 사전 요구 사항이 있습니다.

| 모듈 | 주제 | 설명 | 링크 | 수준 | 예상 시간 |
|--------|-------|-------------|------|-------|----------------|
| 00 | MCP 소개 | 모델 컨텍스트 프로토콜의 개요와 AI 파이프라인에서의 중요성 | [자세히 보기](./00-Introduction/README.md) | 초급 | 20~40분 |
| 0.1 | MCP 용어집 | 호스트, 클라이언트, 서버, 검색, 권한 부여 및 기타 핵심 용어를 알기 쉽게 설명 | [용어집](./00-Introduction/glossary.md) | 초급 | 참고 자료 |
| 01 | 핵심 개념 설명 | 핵심 MCP 개념에 대한 심층 탐구 | [자세히 보기](./01-CoreConcepts/README.md) | 초급 | 20~40분 |
| 1.1 | MCP의 변경 사항 (2026-07-28) | 현재 사양의 무상태 프로토콜, 확장 프레임워크 및 기능 지원 중단 | [가이드](./01-CoreConcepts/mcp-2026-07-28.md) | 초급 | 20~40분 |
| 02 | MCP 보안 | 보안 위협과 모범 사례. 엔터프라이즈 체크리스트는 선택 사항입니다. | [자세히 보기](./02-Security/README.md) | 초급 | 20~40분 |
| 2.1 | CIMD 및 DCR 권한 부여 | 보호된 MCP 서버를 사용해 우선 권장되는 CIMD 등록과 더 이상 사용되지 않는 DCR 대체 방식을 비교합니다. | [샘플](./02-Security/samples/cimd-dcr-auth/README.md) | 고급 | 60~120분 |
| 03 | MCP 시작하기 | 환경 설정, 기본 서버/클라이언트 및 통합 | [자세히 보기](./03-GettingStarted/README.md) | 초급 | 탐색 |
| 3.1 | 첫 번째 서버 | 첫 MCP 서버 만들기 | [가이드](./03-GettingStarted/01-first-server/README.md) | 초급 | 45~90분 |
| 3.2 | 첫 번째 클라이언트 | 기본 MCP 클라이언트 개발 | [가이드](./03-GettingStarted/02-client/README.md) | 초급 | 45~90분 |
| 3.3 | LLM을 사용하는 클라이언트 | 대규모 언어 모델 통합 | [가이드](./03-GettingStarted/03-llm-client/README.md) | 초급 | 45~90분 |
| 3.4 | VS Code 통합 | VS Code에서 MCP 서버 사용 | [가이드](./03-GettingStarted/04-vscode/README.md) | 초급 | 45~90분 |
| 3.5 | stdio 서버 | stdio 전송을 사용한 서버 만들기 | [가이드](./03-GettingStarted/05-stdio-server/README.md) | 초급 | 45~90분 |
| 3.6 | HTTP 스트리밍 | MCP에서 HTTP 스트리밍 구현 | [가이드](./03-GettingStarted/06-http-streaming/README.md) | 초급 | 45~90분 |
| 3.7 | Microsoft Foundry Toolkit | MCP에서 Microsoft Foundry Toolkit 사용 | [가이드](./03-GettingStarted/07-aitk/README.md) | 초급 | 45~90분 |
| 3.8 | 테스트 | MCP 서버 구현 테스트 | [가이드](./03-GettingStarted/08-testing/README.md) | 중급 | 45~90분 |
| 3.9 | 배포 | MCP 서버를 프로덕션 환경에 배포 | [가이드](./03-GettingStarted/09-deployment/README.md) | 중급 | 60~120분 |
| 3.10 | 고급 서버 사용 | 고급 기능을 사용하고 아키텍처를 개선하기 위해 고급 서버 사용 | [가이드](./03-GettingStarted/10-advanced/README.md) | 고급 | 60~120분 |
| 3.11 | 간단한 인증 | 처음부터 인증과 RBAC를 소개하는 장 | [가이드](./03-GettingStarted/11-simple-auth/README.md) | 중급 | 60~120분 |
| 3.12 | MCP 호스트 | Claude Desktop, Cursor, Cline 및 기타 MCP 호스트 구성 | [가이드](./03-GettingStarted/12-mcp-hosts/README.md) | 초급 | 45~90분 |
| 3.13 | MCP Inspector | Inspector 도구로 MCP 서버 디버그 및 테스트 | [가이드](./03-GettingStarted/13-mcp-inspector/README.md) | 초급 | 30~45분 |
| 3.14 | 사용자 또는 모델에게 묻기 (이동됨) | 이전 북마크용으로 유지: 3.18에서는 사용자에게 묻고, 5.6 또는 3.3에서는 모델에게 묻습니다. | [다음에 볼 항목](./03-GettingStarted/14-sampling/README.md) | 참고 자료 | 5분 |
| 3.15 | MCP 앱 | MCP 앱 구축 | [가이드](./03-GettingStarted/15-mcp-apps/README.md) | 고급 | 60~120분 |
| 3.16 | Foundry Toolbox란? | **선택 사항 – 클라우드 필요.** MCP Inspector와 Python을 사용해 Microsoft Foundry 도구 상자의 도구를 나열합니다. Azure가 필요합니다. (유료 리소스) | [가이드](./03-GettingStarted/16-foundry-toolbox/README.md) | 중급 | 30~45분 |
| 3.17 | 상태 비저장 요청과 명시적 핸들 | 검색, 메타데이터, 호출자에 바인딩된 바스켓, 라운드 로빈 라우팅 뒤의 두 복제본; Python, TypeScript, C#, 그리고 핵심 교환 기능의 Java 및 Rust 포트 | [가이드](./03-GettingStarted/17-stateless-core/README.md) | 중급 | 45~60분 |
| 3.18 | 여러 차례 왕복하는 사용자 입력 | 정보 요청, 명시적 동의, 보호된 이어하기 상태, 안전한 재시도; URL 모드는 자격 증명을 노출하지 않고 브라우저에서 요청; Python, TypeScript, C#, 그리고 Java URL 모드 호환 클라이언트 | [가이드](./03-GettingStarted/18-multi-round-trip/README.md) | 중급 | 45~60분 |
| 3.19 | 구독 및 변경 이벤트 | 변경 사항 수신, 확인, 필터링, 스트림이 끊긴 후 재구독, 작업 키로 재시도 중복 제거; Python | [가이드](./03-GettingStarted/19-subscriptions/README.md) | 중급 | 30~45분 |
| 3.20 | 11월 피어 마이그레이션 | 이전 피어와 새 피어를 탐색하고, 허용된 경우에만 대체 경로를 사용하며 권한 오류 발생 시에는 대체하지 않고, 와이어 추적으로 실행된 리비전을 입증합니다. Python 실습과 Python, TypeScript, C용 마이그레이션 카드#, Java 및 Rust | [가이드](./03-GettingStarted/20-migrate-legacy-peer/README.md) | 고급 | 60~75분 |
| 04 | 실용적 구현 | SDK, 디버깅, 테스트, 재사용 가능한 프롬프트 템플릿 | [자세히 보기](./04-PracticalImplementation/README.md) | 중급 | 60~120분 |
| 4.1 | 페이지 매김 | 커서 기반 페이지 매김으로 대규모 결과 집합 처리 | [가이드](./04-PracticalImplementation/pagination/README.md) | 중급 | 45~90분 |
| 4.2 | 캐싱 | 테넌트 데이터를 공유하지 않고 카탈로그 캐시하기: `ttlMs`, `cacheScope`, 권한 부여 컨텍스트별 비공개 캐시 및 변경 시 무효화 | [가이드](./04-PracticalImplementation/caching/README.md) | 중급 | 30~45분 |
| 05 | MCP 고급 주제 | 멀티모달 AI, 확장, 엔터프라이즈 사용 | [자세히 보기](./05-AdvancedTopics/README.md) | 고급 | 탐색 |
| 5.1 | Azure 통합 | Azure와 MCP 통합 | [가이드](./05-AdvancedTopics/mcp-integration/README.md) | 고급 | 60~120분 |
| 5.2 | 멀티모달 | 여러 모달리티 다루기 | [가이드](./05-AdvancedTopics/mcp-multi-modality/README.md) | 고급 | 60~120분 |
| 5.3 | OAuth2 데모 | OAuth2 인증 구현 | [가이드](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 중급 | 60~120분 |
| 5.4 | 명시적 컨텍스트 | 인수, 리소스 URI, 서버에서 발급한 핸들을 사용합니다. 레거시 Roots는 MCP에서 더 이상 사용되지 않습니다 `2026-07-28` | [가이드](./05-AdvancedTopics/mcp-root-contexts/README.md) | 고급 | 60~120분 |
| 5.5 | 라우팅 | MCP 라우팅 전략 | [가이드](./05-AdvancedTopics/mcp-routing/README.md) | 고급 | 60~120분 |
| 5.6 | 모델 직접 호출 | 비용 한도와 별도의 동의를 적용하여 모델 제공자를 통해 직접 생성합니다. 레거시 Sampling은 MCP에서 더 이상 사용되지 않습니다 `2026-07-28` | [가이드](./05-AdvancedTopics/mcp-sampling/README.md) | 고급 | 60~120분 |
| 5.7 | 확장 | MCP 구현 확장 | [가이드](./05-AdvancedTopics/mcp-scaling/README.md) | 고급 | 60~120분 |
| 5.8 | 보안 | 고급 보안 고려 사항 | [가이드](./05-AdvancedTopics/mcp-security/README.md) | 고급 | 60~120분 |
| 5.9 | 웹 검색 | 웹 검색 기능 구현 | [가이드](./05-AdvancedTopics/web-search-mcp/README.md) | 고급 | 60~120분 |
| 5.10 | 실시간 스트리밍 | 실시간 스트리밍 기능 구축 | [가이드](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | 고급 | 60~120분 |
| 5.11 | 실시간 검색 | 실시간 검색 구현 | [가이드](./05-AdvancedTopics/mcp-realtimesearch/README.md) | 고급 | 60~120분 |
| 5.12 | Entra ID 인증 | Microsoft Entra ID를 사용한 인증 | [가이드](./05-AdvancedTopics/mcp-security-entra/README.md) | 중급 | 60~120분 |
| 5.13 | Foundry 통합 | Microsoft Foundry와 통합 | [가이드](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | 고급 | 60~120분 |
| 5.14 | 컨텍스트 엔지니어링 | 효과적인 컨텍스트 엔지니어링 기법 | [가이드](./05-AdvancedTopics/mcp-contextengineering/README.md) | 고급 | 60~120분 |
| 5.15 | MCP 사용자 지정 전송 | 사용자 지정 전송 구현 | [가이드](./05-AdvancedTopics/mcp-transport/README.md) | 고급 | 60~120분 |
| 5.16 | 프로토콜 기능 | 진행 알림, 취소, 리소스 템플릿 | [가이드](./05-AdvancedTopics/mcp-protocol-features/README.md) | 고급 | 60~120분 |
| 5.17 | 적대적 다중 에이전트 추론 | 두 에이전트가 공유 MCP 도구를 사용해 상반된 입장을 주장하고 심판 에이전트가 평가합니다 | [가이드](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | 고급 | 60~120분 |
| 5.18 | Foundry Toolbox를 사용하는 호스팅 에이전트 | **선택 사항 – 클라우드 필요.** 호출자 측 승인 확인, 버전 고정 및 도구 검색을 사용하는 Python 또는 .NET 호스팅 에이전트; Azure 필요 (유료 리소스) | [가이드](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | 고급 | 60~90분 |
| 5.19 | 베타 확장 기능 | **선택 과목.** 수명 주기 단계별로 Skills, Server Cards, Events를 비교하고 로컬 폴링 모드 Events 픽스처를 실행합니다 | [가이드](./05-AdvancedTopics/mcp-beta-extensions/README.md) | 고급 | 45~60분 |
| 5.20 | Tasks 확장 기능 | 약속이 아닌 작업을 반환합니다. 사용 설정, 폴링, 입력 제공, 취소를 수행하고 재시작 후 이어서 진행합니다 (베타 확장 기능); Python, C# | [가이드](./05-AdvancedTopics/mcp-tasks/README.md) | 고급 | 60~75분 |
| 5.21 | 게이트웨이 정책 | 게이트웨이가 실제로 전달하는 요청을 승인합니다. 라우팅과 `Mcp-Param-*` 헤더를 본문과 대조하고, 토큰을 기준으로 승인하며, 범위를 상향하고, W3C 추적 컨텍스트를 전파하고, 유실된 쓰기를 안전하게 재시도합니다. Python, TypeScript; 선택 사항인 APIM 정책 | [가이드](./05-AdvancedTopics/mcp-gateway-policy/README.md) | 고급 | 75~90분 |
| 5.22 | 엔터프라이즈 인증 (선택 과목) | 이 토큰은 누가 발급했고 누구를 위한 것인가요? 사용자 위임, 클라이언트 자격 증명 (M2M) 및 Enterprise-Managed Authorization ID-JAG 교환을 발급자와 대상 기준으로 비교합니다. 로컬 발급자만 사용합니다. Python, TypeScript | [가이드](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | 고급 | 60~90분 |
| 06 | 커뮤니티 기여 | MCP 에코시스템에 기여하는 방법 | [가이드](./06-CommunityContributions/README.md) | 중급 | 20~40분 |
| 6.1 | 검색은 신뢰와 다릅니다 | 레지스트리 항목을 검증하고, 도구 정의를 고정하며, 검색을 권한 부여와 별도로 유지합니다 | [가이드](./06-CommunityContributions/discover-vs-trust/README.md) | 중급 | 45~60분 |
| 07 | 초기 도입에서 얻은 인사이트 | 실제 구현 사례 | [가이드](./07-LessonsfromEarlyAdoption/README.md) | 중급 | 20~40분 |
| 7.1 | Microsoft MCP 서버 | Microsoft MCP 서버 예제 살펴보기 | [가이드](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 중급 | 20~40분 |
| 08 | MCP 모범 사례 | 성능, 내결함성, 복원력 | [가이드](./08-BestPractices/README.md) | 중급 | 20~40분 |
| 8.1 | 신뢰성 사이드카 | 신뢰성 패턴 살펴보기 | [가이드](./08-BestPractices/reliability-sidecars/README.md) | 중급 | 60~120분 |
| 8.2 | 도구 설계 | 모델이 선택할 수 있고 클라이언트가 신뢰할 수 있는 도구를 설계합니다: 구조화된 결과, 스키마 제한, 정의 고정 | [가이드](./08-BestPractices/tool-design/README.md) | 중급 | 60~90분 |
| 09 | MCP 사례 연구 | 실용적인 구현 예제 | [가이드](./09-CaseStudy/README.md) | 중급 | 20~40분 |
| 9.1 | 문서화 MCP 사례 연구 | 문서화 서버 시나리오 살펴보기 | [가이드](./09-CaseStudy/docs-mcp/README.md) | 중급 | 45~90분 |
| 10 | 실습 워크숍 | Microsoft Foundry Toolkit으로 MCP 서버 구축 | [워크숍](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | 중급 | 탐색 |
| 10.1 | 모델 및 에이전트 | 모델 및 에이전트 살펴보기 | [실습 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 중급 | 45~90분 |
| 10.2 | 브라우저 에이전트 | 브라우저 에이전트 연결 | [실습 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 중급 | 45~90분 |
| 10.3 | 날씨 서버 | 날씨 서버 구축 | [실습 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 중급 | 45~90분 |
| 10.4 | 개발 워크플로 | Git 및 편집기 워크플로 자동화 | [실습 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 중급 | 45~90분 |
| 11 | MCP 서버 데이터베이스 통합 | PostgreSQL 통합을 위한 13개 실습 종합 학습 경로 | [실습](./11-MCPServerHandsOnLabs/README.md) | 고급 | 탐색 |
| 11.1 | 소개 | 데이터베이스 통합 및 소매 분석 사용 사례를 통한 MCP 개요 | [실습 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 고급 | 각 45~90분 |
| 11.2 | 핵심 아키텍처 | MCP 서버 아키텍처, 데이터베이스 계층 및 보안 패턴 이해 | [실습 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 고급 | 각 45~90분 |
| 11.3 | 보안 및 멀티테넌시 | 행 수준 보안, 인증 및 멀티테넌트 데이터 액세스 | [실습 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | 고급 | 각 45~90분 |
| 11.4 | 환경 설정 | 개발 환경, Docker, Azure 리소스 설정 | [실습 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 고급 | 각 45~90분 |
| 11.5 | 데이터베이스 설계 | PostgreSQL 설정, 소매 스키마 설계 및 샘플 데이터 | [실습 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | 고급 | 각 45~90분 |
| 11.6 | MCP 서버 구현 | 데이터베이스 통합 서버 구축 | [실습 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 고급 | 각 45~90분 |
| 11.7 | 도구 개발 | 데이터베이스 쿼리 도구 및 스키마 인트로스펙션 생성 | [실습 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 고급 | 각 45~90분 |
| 11.8 | 시맨틱 검색 | Azure OpenAI와 pgvector를 사용한 벡터 임베딩 구현 | [실습 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 고급 | 각 45~90분 |
| 11.9 | 테스트 및 디버깅 | 테스트 전략, 디버깅 도구 및 검증 방법 | [실습 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 고급 | 각 45~90분 |
| 11.10 | VS Code 통합 | VS Code MCP 통합 및 AI Chat 사용 구성 | [실습 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 고급 | 각 45~90분 |
| 11.11 | 배포 전략 | Docker 배포, Azure Container Apps 및 확장 고려 사항 | [실습 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 고급 | 각 45~90분 |
| 11.11a | 실제 복제본 두 개 | **선택 과목.** 공유 저장소를 사용하는 두 복제본 프로세스에서 동일한 호출을 실행하고, 하나를 재시작한 뒤 안전하게 재시도하고 추적을 연관시킵니다. 선택 사항인 예산 제한 Azure 템플릿 | [가이드](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 고급 | 45~60분 |
| 11.12 | 모니터링 | Application Insights, 로깅, 성능 모니터링 | [실습 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 고급 | 각 45~90분 |
| 11.13 | 모범 사례 | 성능 최적화, 보안 강화 및 프로덕션 팁 | [실습 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 고급 | 각 45~90분 |
| 12 | 도구 | MCP 서버를 호스트 애플리케이션에 연결 | [가이드](./12-tooling/README.md) | 중급 | 20~40분 |
| 12.1 | Copilot 앱 | Copilot 앱에서 MCP 서버 사용 | [가이드](./12-tooling/01-copilot-app/README.md) | 중급 | 45~90분 |

## 샘플 코드 프로젝트

계산기 샘플을 선택해 시작한 다음, 실용적인 구현을 살펴보세요.

### 기본 MCP 계산기 샘플

| 언어 | 설명 | 링크 |
|----------|-------------|------|
| C# | MCP 서버 예제 | [코드 보기](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP 계산기 | [코드 보기](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP 데모 | [코드 보기](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP 서버 | [코드 보기](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP 예제 | [코드 보기](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP 예제 | [코드 보기](./03-GettingStarted/samples/rust/README.md) |

### 고급 MCP 구현

| 언어 | 설명 | 링크 |
|----------|-------------|------|
| C# | 고급 샘플 | [코드 보기](./04-PracticalImplementation/samples/csharp/README.md) |
| Java with Spring | 컨테이너 앱 예제 | [코드 보기](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | 고급 샘플 | [코드 보기](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | 복잡한 구현 | [코드 보기](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | 컨테이너 샘플 | [코드 보기](./04-PracticalImplementation/samples/typescript/README.md) |

## 필수 배경 지식

MCP는 정보를 교환하기 위한 공통 규칙 집합인 프로토콜입니다. MCP <strong>호스트</strong> 는 모델과의 상호작용을 관리하고 각 MCP <strong>클라이언트</strong> 를 연결하는 MCP <strong>서버</strong> 마다 생성하는 애플리케이션입니다. 각 클라이언트는 정확히 하나의 서버와 통신합니다. 서버는 도구, 리소스, 프롬프트와 같은 기능을 제공합니다. 모델 자체는 MCP 클라이언트가 아닙니다.

## 도움말 및 리소스

- 시각적 안내와 추천 학습 경로는 [학습 가이드](./study_guide.md) 를, 익숙하지 않은 용어는 [용어집](./00-Introduction/glossary.md) 을, 교육과정 업데이트는 [변경 로그](./changelog.md) 를 참고하세요.
- MCP에 관해 논의하려면 [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) 에 참여하거나, 제품에 대한 의견과 오류를 전달하려면 [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum) 을 방문하세요.
- 다음 자료를 살펴보세요: [MCP 문서](https://modelcontextprotocol.io/) 및 [MCP 커뮤니티](https://modelcontextprotocol.io/community/communication).

### 다국어 지원

#### 다음 도구를 사용해 관리되는 번역: [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[아랍어](../ar/README.md) | [벵골어](../bn/README.md) | [불가리아어](../bg/README.md) | [버마어 (미얀마어)](../my/README.md) | [중국어 (간체)](../zh-CN/README.md) | [중국어 (번체, 홍콩)](../zh-HK/README.md) | [중국어 (번체, 마카오)](../zh-MO/README.md) | [중국어 (번체, 대만)](../zh-TW/README.md) | [크로아티아어](../hr/README.md) | [체코어](../cs/README.md) | [덴마크어](../da/README.md) | [네덜란드어](../nl/README.md) | [에스토니아어](../et/README.md) | [핀란드어](../fi/README.md) | [프랑스어](../fr/README.md) | [독일어](../de/README.md) | [그리스어](../el/README.md) | [히브리어](../he/README.md) | [힌디어](../hi/README.md) | [헝가리어](../hu/README.md) | [인도네시아어](../id/README.md) | [이탈리아어](../it/README.md) | [일본어](../ja/README.md) | [칸나다어](../kn/README.md) | [크메르어](../km/README.md) | [한국어](./README.md) | [리투아니아어](../lt/README.md) | [말레이어](../ms/README.md) | [말라얄람어](../ml/README.md) | [마라티어](../mr/README.md) | [네팔어](../ne/README.md) | [나이지리아 피진어](../pcm/README.md) | [노르웨이어](../no/README.md) | [페르시아어 (파르시어)](../fa/README.md) | [폴란드어](../pl/README.md) | [포르투갈어 (브라질)](../pt-BR/README.md) | [포르투갈어 (포르투갈)](../pt-PT/README.md) | [펀자브어 (구르무키 문자)](../pa/README.md) | [루마니아어](../ro/README.md) | [러시아어](../ru/README.md) | [세르비아어 (키릴 문자)](../sr/README.md) | [슬로바키아어](../sk/README.md) | [슬로베니아어](../sl/README.md) | [스페인어](../es/README.md) | [스와힐리어](../sw/README.md) | [스웨덴어](../sv/README.md) | [타갈로그어 (필리핀어)](../tl/README.md) | [타밀어](../ta/README.md) | [텔루구어](../te/README.md) | [태국어](../th/README.md) | [터키어](../tr/README.md) | [우크라이나어](../uk/README.md) | [우르두어](../ur/README.md) | [베트남어](../vi/README.md)

> **로컬에서 복제하려면?**
>
> 이 저장소에는 50개 이상의 언어 번역이 포함되어 있어 다운로드 크기가 크게 늘어납니다. 번역을 제외하고 복제하려면 sparse checkout을 사용하세요:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> 이 방법을 사용하면 다운로드 시간을 크게 줄이면서도 과정을 완료하는 데 필요한 모든 파일을 받을 수 있습니다.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 학습 커뮤니티에 기여하기

여러분과 같은 학습자의 기여로 교육과정은 더욱 발전합니다! 오타를 수정하거나, 더 명확한 설명을 제안하거나, 새 예제를 추가하는 등 여러분의 기여는 다른 초보 학습자들이 성공적으로 학습하는 데 도움이 됩니다.

Microsoft MVP [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) 의 코드 샘플 기여에 감사드립니다.

기여 절차는 누구나 편안하고 부담 없이 참여할 수 있도록 설계되었습니다. 대부분의 기여에는 기여자 라이선스 계약 (CLA)이 필요하지만, 자동화된 도구가 원활하게 절차를 안내해 드립니다.

## 📜 오픈 소스 학습

이 교육과정 전체는 MIT [라이선스](../../LICENSE)에 따라 제공되므로 자유롭게 사용하고 수정하고 공유할 수 있습니다. 이를 통해 전 세계 개발자들이 MCP 지식을 쉽게 이용할 수 있도록 하려는 우리의 사명을 지원합니다.
## 🤝 기여 가이드라인

이 프로젝트는 기여와 제안을 환영합니다. 대부분의 기여에는 다음 사항에 동의해야 합니다:
기여자 라이선스 계약 (CLA) 즉, 여러분에게 권리를 부여할 권한이 있으며 실제로 다음 권리를 부여한다는 것을 선언하는 계약입니다:
여러분의 기여물을 사용할 권리. 자세한 내용은 다음을 참조하세요 <https://cla.opensource.microsoft.com>.

풀 리퀘스트를 제출하면 CLA 봇이 자동으로 제공 여부를 확인합니다:
CLA를 제출해야 하는지 확인하고 PR에 적절한 표시를 추가합니다 (예: 상태 검사, 댓글). 안내에 따라
봇이 제공하는 지침을 따르세요. CLA를 사용하는 모든 저장소에서 이 절차를 한 번만 진행하면 됩니다.

이 프로젝트에는 다음이 적용됩니다: [Microsoft 오픈 소스 행동 강령](https://opensource.microsoft.com/codeofconduct/).
자세한 내용은 다음을 참조하세요: [행동 강령 FAQ](https://opensource.microsoft.com/codeofconduct/faq/) 또는
문의하세요 [opencode@microsoft.com](mailto:opencode@microsoft.com) 추가 질문이나 의견이 있으면 연락해 주세요.

---

*MCP 여정을 시작할 준비가 되셨나요? 다음으로 시작하세요: [모듈 00 - MCP 소개](./00-Introduction/README.md) 그리고 모델 컨텍스트 프로토콜 개발의 세계에 첫발을 내디뎌 보세요!*



## 🎒 기타 강좌
저희 팀은 다른 강좌도 제작합니다! 다음 강좌를 확인해 보세요:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![초보자를 위한 LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![초보자를 위한 LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![초보자를 위한 LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / 에이전트
[![초보자를 위한 AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 AI 에이전트](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### 생성형 AI 시리즈
[![초보자를 위한 생성형 AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![생성형 AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![생성형 AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![생성형 AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### 핵심 학습
[![초보자를 위한 머신러닝](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 데이터 과학](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 사이버 보안](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![초보자를 위한 웹 개발](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![초보자를 위한 XR 개발](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot 시리즈
[![AI 페어 프로그래밍을 위한 Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C용 Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot 어드벤처](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->