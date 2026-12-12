# 실전 MCP: 실제 사례 연구

[![실전 MCP: 실제 사례 연구](../../../translated_images/ko/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(위 이미지를 클릭하면 이 수업의 동영상을 볼 수 있습니다)_

Model Context Protocol (MCP) 은 AI 애플리케이션이 데이터, 도구, 서비스와 상호작용하는 방식을 바꾸고 있습니다. 이 섹션에서는 다양한 기업 환경에서 MCP를 실제로 활용한 사례를 소개합니다.

## 개요

이 섹션에서는 조직이 복잡한 비즈니스 문제를 해결하기 위해 MCP를 어떻게 활용하는지 구체적인 구현 사례를 통해 살펴봅니다. 이러한 사례를 검토하면서 실제 환경에서 MCP가 제공하는 다용도성, 확장성, 실질적인 이점을 이해할 수 있습니다.

이 수업이 대상으로 하는 버전은 [MCP 사양 2026-07-28입니다](https://modelcontextprotocol.io/specification/2026-07-28).
외부 서버는 다른 개정판을 지원할 수 있으므로 연결하기 전에
호환성을 확인하세요. 로컬 문서 예제는 대상 개정판을 지원합니다.

## 사례 학습 경로

다음 모듈을 마친 후: [모듈 8](../08-BestPractices/README.md), 다음 사례부터 시작하세요:
[문서 사례](./docs-mcp/README.md). 오프라인 실습에는 Python이 필요하지만
클라우드 계정은 필요하지 않습니다. 그런 다음 관심 있는 사례를 선택하세요. 다른 사례는
주로 설계 탐구를 다루며, 선택적으로 수행하는 실시간 워크플로에는
외부 서비스가 필요하고 비용이 발생할 수 있습니다.

| 사례 | 실습 내용 | 수준 및 소요 시간 |
|---|---|---|
| [문서 검색](./docs-mcp/README.md) | 로컬 클라이언트를 실행하고 오프라인 결과를 실시간 문서와 비교합니다. | 중급, 45~90분 |
| [여행 에이전트](./travelagentsample.md) | 애플리케이션과 MCP 도구를 거치는 요청의 흐름을 추적합니다. | 중급, 20~40분 |
| [Azure DevOps 및 YouTube](./UpdateADOItemsFromYT.md) | 승인을 받고 개정판을 확인하는 업데이트를 설계합니다. | 중급, 20~40분 |
| [API Management](./apimsample.md) | REST 작업을 도구로 노출하고 접근 제어를 검토합니다. | 중급, 20~40분 |
| [소셜 게시](./publora-social-publishing.md) | 외부 데이터를 변경하는 도구의 안전장치를 설계합니다. | 중급, 20~40분 |
| [GitHub MCP 디렉터리](#7-github-mcp-registry--accelerating-agentic-integration) | 통합을 신뢰하기 전에 평가합니다. | 중급, 20~40분 |

예상 시간에는 설치, 다운로드, 계정 설정 및 클라우드
프로비저닝이 포함되지 않습니다. 목록은 탐색용이며 별도의 시간제 수업이 아닙니다.
시작하기 전에 다음 모듈의 핵심 서버 및 클라이언트 실습을 완료하고
[모듈 3](../03-GettingStarted/README.md) 다음 내용을 복습하세요:
[보안](../02-Security/README.md). MCP <em>호스트</em> 는 MCP 클라이언트를 사용해
서버와 통신하는 애플리케이션이고, <em>도구</em> 는 서버가 노출하는
작업입니다. 내용을 다시 확인하려면 다음을 참조하세요: [핵심 개념](../01-CoreConcepts/README.md) .

## 주요 학습 목표

이 사례들을 살펴보면서 다음을 수행합니다.

- MCP를 적용해 특정 비즈니스 문제를 해결하는 방법 이해
- 다양한 통합 패턴과 아키텍처 접근 방식 학습
- 기업 환경에서 MCP를 구현하기 위한 모범 사례 파악
- 실제 구현 과정에서 마주치는 문제와 해결책에 대한 통찰 습득
- 자신의 프로젝트에 유사한 패턴을 적용할 기회 찾기

## 주요 사례 연구

### 1. [Azure AI Travel Agents – 참조 구현](./travelagentsample.md)

애플리케이션 오케스트레이터와 독립적으로
호스팅되는 MCP 도구를 거치는 여행 요청의 흐름을 추적합니다. 오케스트레이터는 에이전트를 조율하고 MCP는
클라이언트와 서버 간 도구 경계를 제공합니다.

### 2. [YouTube 데이터로 Azure DevOps 항목 업데이트](./UpdateADOItemsFromYT.md)

YouTube 조회수를 사용해 Azure DevOps 작업 항목을 승인된 방식으로 업데이트하는
계획을 세웁니다. 쓰기 작업 전에 출처, 조회수, 타임스탬프, 항목 개정판을 검토합니다.

### 3. [MCP를 활용한 실시간 문서 검색](./docs-mcp/README.md)

로컬에서 선별된 문서 서버를 대상으로 Python 클라이언트를 실행합니다. 선택적으로
명시적인 레거시 호환성을 사용해 실시간 Microsoft Learn 검색 결과와
비교합니다.

### 4. [MCP를 활용한 대화형 학습 계획 생성기](./docs-mcp/README.md)

같은 문서 사례에서 주제와 기간을 입력해 검색 결과를 바탕으로 주간
섹션을 만듭니다. 출력은 LLM이 생성한 답변이나
검증된 자격증 강의 계획이 아닙니다.

### 5. [VS Code에서 MCP Server를 활용한 편집기 내 문서](./docs-mcp/README.md)

같은 문서 사례에는 선택적인 VS Code 연습 과정이 있습니다.
원격 서버를 구성하고 읽기 전용 검색을 요청한 다음 출처를 확인합니다.

### 6. [APIM MCP Server 생성](./apimsample.md)

도구로 노출할 API 작업을 선택하고 접근 제어를 검토합니다.
선택적인 연습 과정에서는 Azure API Management를 사용하며 (APIM), 비용이 발생할 수 있습니다.

### 7. [GitHub MCP Registry — 에이전트 기반 통합 가속화](https://github.com/mcp)

GitHub MCP 디렉터리는 서버 통합을 찾는 데 도움이 됩니다.

#### 개요
서버는 애플리케이션을 외부 도구 및 데이터에 연결합니다. 디렉터리는
후보를 찾는 데 도움이 되지만 안전성이나 호환성을 보장하지는 않습니다.

#### 문제 정의
서버마다 게시자, 권한, 품질 및 지원하는 프로토콜 버전이 다릅니다.
익숙하지 않은 통합은 연결하기 전에 검토해야 합니다.

#### 솔루션 아키텍처
목록과 게시자의 소스 및 설정 지침을 살펴봅니다. 연결하기 전에
요청된 권한과 클라이언트와의 호환성을 확인합니다.

#### 잠재적 이점
목록을 이용하면 구성 세부 정보를 더 쉽게 찾을 수 있습니다. 목록은 평가의
출발점일 뿐 보증이 아닙니다.

#### 전략적 가치
검토한 버전과 권한을 기록해 다른 사람도
평가를 반복할 수 있도록 합니다.

#### 직접 해보기: 목록 항목 평가

다음 디렉터리를 열고 [GitHub MCP 디렉터리](https://github.com/mcp), 항목 하나를 선택한 후
게시자, 소스 리포지토리, 요청된 권한 및
문서화된 프로토콜 버전을 기록합니다. 이 실습에서는 설치하지 마세요. 이러한
정보 중 누락된 것이 있으면 알 수 없음으로 표시하고 연결하기 전에 게시자의
문서를 살펴보세요. 디렉터리 목록은 검색을 돕는 수단일 뿐
서버가 안전하거나 특정 프로토콜 개정판을 지원한다는 증거는 아닙니다.

### 8. [에이전트에서 소셜 네트워크에 게시](./publora-social-publishing.md)

이 사례 연구에서는 **쓰기 기능이 있는 원격 MCP 서버** 를 살펴봅니다. 이 서버의 도구는
외부 작업을 수행할 수 있으며, 소셜 게시를 구체적인 예로 사용합니다.
실제 게시 없이 초안, 사람의 승인 및 예약을 검토합니다.

권한 부여, 사람의 승인, 안전한 재시도 및 격리된 테스트를 고려하세요.
도구 주석은 참고 정보일 뿐 권한을 강제하지 않습니다.

## 결론

이 사례들은 문서 읽기, 기존 API 연결,
외부 데이터를 변경할 수 있는 작업 조율 등 MCP의 다양한 용도를 보여줍니다.
이 패턴을 운영 환경에 바로 사용할 수 있다는 보증이 아닌 출발점으로 활용하세요.
각 통합을 실행하려는 환경에서 선택한 프로토콜 개정판, SDK, 공급자 동작 및 권한 부여를
검증하세요.

## 추가 자료

- [Azure AI Travel Agents GitHub 리포지토리](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Azure DevOps MCP 도구](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP 도구](https://github.com/microsoft/playwright-mcp)
- [Microsoft Docs MCP Server](https://github.com/MicrosoftDocs/mcp)
- [GitHub MCP Registry — 에이전트 기반 통합 가속화](https://github.com/mcp)
- [MCP 커뮤니티 예제](https://github.com/microsoft/mcp)

## 이해도 확인

사례 하나를 선택하고 어떤 애플리케이션이 작업을 조율하는지, 어떤
작업이 MCP 도구인지, 도구에 어떤 권한이 필요한지 설명하세요. 예를 들어
문서 사례에서는 Python 클라이언트가 읽기 전용 검색 도구를 호출하며
서버가 학습 계획을 조율하지는 않습니다.

## 다음 단계

- 이전: [모듈 8: 모범 사례](../08-BestPractices/README.md)
- 시작: [문서 검색](./docs-mcp/README.md)
- 사례 학습 후: [모듈 5: 고급 주제](../05-AdvancedTopics/README.md)
- 나중에 선택적으로 수행할 실습: [모듈 10: AI 워크플로](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->