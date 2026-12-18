# MCP 생태계의 컨텍스트 엔지니어링

이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
실행 가능한 컨텍스트 예제는 Python을 사용하며 **3.13.17** 공식
`mcp` SDK **2.3.0**, 에 고정되어 있습니다 [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5단계 · 고급 · 예상 소요 시간 60~120분**, 설정, 다운로드,
및 클라우드 프로비저닝 시간은 제외합니다. 다음을 완료하세요: [모듈 09](../../09-CaseStudy/README.md)
및 [명시적 컨텍스트 강의](../mcp-root-contexts/README.md).
토큰화는 텍스트를 모델이 처리하는 단위로 나눕니다. 토큰이 항상 단어와
일대일로 대응하는 것은 아닙니다.

MCP는 대화를 암묵적으로 지속하거나 프로토콜 세션을 초기화하지 않습니다.
선택한 컨텍스트를 도구 인수나 리소스 URI로 전달하고, 권한이 부여된
서버 발급 핸들을 사용해 호출 간 애플리케이션 상태를 유지하세요.
[명시적 컨텍스트 강의](../mcp-root-contexts/README.md) 에서는 대안을 설명합니다
폐기된 Roots 대신 사용할 수 있는 방법을 말입니다. 운영 로그는 stderr 또는
OpenTelemetry로 보내며, 폐기된 프로토콜 Logging 기능은 사용하지 않습니다.

## 개요

컨텍스트 엔지니어링은 클라이언트와 AI 서비스 간 상호작용 전반에서 정보가 어떻게 구성되고 전달되며 유지되는지 살펴보는, AI 분야에서 새롭게 부상하는 개념입니다. Model Context Protocol( (MCP) ) 생태계가 발전함에 따라 컨텍스트를 효과적으로 관리하는 방법을 이해하는 일이 점점 더 중요해지고 있습니다. 이 모듈에서는 컨텍스트 엔지니어링이라는 개념을 소개하고 MCP 구현에서의 잠재적 활용을 살펴봅니다.

## 학습 목표

이 모듈을 마치면 다음을 할 수 있습니다:

- 컨텍스트 엔지니어링이라는 새롭게 부상하는 개념과 MCP 애플리케이션에서의 잠재적 역할 이해하기
- MCP 프로토콜 설계가 해결하고자 하는 컨텍스트 관리의 주요 과제 파악하기
- 더 나은 컨텍스트 처리를 통해 모델 성능을 개선하는 기법 살펴보기
- 컨텍스트 효과를 측정하고 평가하는 접근법 검토하기
- MCP 프레임워크를 통해 AI 경험을 개선하는 데 이러한 새로운 개념 적용하기

## 컨텍스트 엔지니어링 소개

컨텍스트 엔지니어링은 사용자, 애플리케이션, AI 모델 간 정보 흐름을 의도적으로 설계하고 관리하는 데 중점을 둔 새롭게 부상하는 개념입니다. 프롬프트 엔지니어링처럼 정립된 분야와 달리, 컨텍스트 엔지니어링은 적시에 적절한 정보를 AI 모델에 제공하는 고유한 과제를 해결하기 위해 실무자들이 다듬어 가는 분야입니다.

대규모 언어 모델( (LLM) )이 발전하면서 컨텍스트의 중요성이 점점 더 분명해졌습니다. 제공하는 컨텍스트의 품질, 관련성, 구조는 모델 출력에 직접적인 영향을 줍니다. 컨텍스트 엔지니어링은 이러한 관계를 살펴보고 효과적인 컨텍스트 관리 원칙을 개발하고자 합니다.

> “2025년에는 세상의 모델들이 매우 지능적입니다. 하지만 아무리 똑똑한 사람이라도 자신이 무엇을 하도록 요청받았는지에 대한 맥락 없이는 일을 효과적으로 수행할 수 없습니다... ‘컨텍스트 엔지니어링’은 프롬프트 엔지니어링의 다음 단계입니다. 동적 시스템에서 이를 자동으로 수행하는 것입니다.” — Walden Yan, Cognition AI

컨텍스트 엔지니어링에는 다음이 포함될 수 있습니다:

1. **컨텍스트 선택**: 주어진 작업에 어떤 정보가 관련 있는지 결정하기
2. **컨텍스트 구조화**: 모델의 이해를 극대화하도록 정보 구성하기
3. **컨텍스트 전달**: 모델에 정보를 언제 어떻게 보낼지 최적화하기
4. **컨텍스트 유지 관리**: 시간이 지남에 따른 컨텍스트의 상태와 변화를 관리하기
5. **컨텍스트 평가**: 컨텍스트의 효과를 측정하고 개선하기

이러한 중점 영역은 애플리케이션이 LLM에 컨텍스트를 제공하는 표준화된 방법을 제공하는 MCP 생태계와 특히 관련이 있습니다.


## 컨텍스트 여정 관점

컨텍스트 엔지니어링을 시각화하는 한 가지 방법은 MCP 시스템을 통해 정보가 이동하는 여정을 추적하는 것입니다:

```mermaid
graph LR
    A[User Input] --> B[Context Assembly]
    B --> C[Model Processing]
    C --> D[Response Generation]
    D --> E[State Management]
    E -->|Next Interaction| A
    
    style A fill:#A8D5BA,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#7FB3D5,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#C39BD3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

### 컨텍스트 여정의 주요 단계:

1. **사용자 입력**: 사용자로부터 받은 원시 정보 (텍스트, 이미지, 문서)
2. **컨텍스트 조립**: 사용자 입력을 시스템 컨텍스트, 대화 기록 및 검색된 기타 정보와 결합하기
3. **모델 처리**: AI 모델이 조립된 컨텍스트를 처리합니다
4. **응답 생성**: 모델이 제공된 컨텍스트를 바탕으로 출력을 생성합니다
5. **상태 관리**: 시스템이 상호작용을 바탕으로 내부 상태를 업데이트합니다

이 관점은 AI 시스템에서 컨텍스트가 동적이라는 점을 강조하며, 각 단계에서 정보를 가장 잘 관리하는 방법에 관한 중요한 질문을 제기합니다.

## 컨텍스트 엔지니어링의 새로운 원칙

컨텍스트 엔지니어링 분야가 형성되면서 실무자들 사이에서 초기 원칙들이 등장하고 있습니다. 이러한 원칙은 MCP 구현 시 선택을 내리는 데 도움이 될 수 있습니다:

### 원칙 1: 관련성이 있고 권한이 있는 컨텍스트 공유

의사결정에 필요한 근거를 해당 결정을 내릴 권한이 있는 구성 요소 간에
일관되게 유지하세요. 단편화를 피하려고 전체 기록, 자격 증명,
또는 비공개 문서를 공유하지 마세요. 관련 근거를 선택하고
출처 정보를 보존하며 각 수신자의 권한을 적용하세요.

```mermaid
graph TD
    subgraph "Fragmented Context Approach"
    A1[Agent 1] --- C1[Context 1]
    A2[Agent 2] --- C2[Context 2]
    A3[Agent 3] --- C3[Context 3]
    end
    
    subgraph "Unified Context Approach"
    B1[Agent] --- D1[Authorized shared evidence]
    end
    
    style A1 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A2 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A3 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B1 fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C1 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C2 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C3 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D1 fill:#D7BDE2,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

MCP 애플리케이션에서는 권한이 있는 경계를 넘어 명시적 근거 묶음을 전달하세요.
일관성이 최소 권한 원칙보다 우선하지는 않습니다.

### 원칙 2: 동작에는 암묵적 결정이 따른다는 점 인식하기

모델이 수행하는 각 동작에는 컨텍스트를 해석하는 방식에 관한 암묵적 결정이 담겨 있습니다. 여러 구성 요소가 서로 다른 컨텍스트를 바탕으로 동작하면 이러한 암묵적 결정이 충돌하여 일관성 없는 결과를 낳을 수 있습니다.

이 원칙은 MCP 애플리케이션에 중요한 시사점을 줍니다:
- 복잡한 작업은 컨텍스트가 단편화되는 병렬 실행보다 선형 처리를 우선하세요
- 각 의사결정 지점에 해당 지점이 읽을 권한이 있는 관련 정보를 제공하세요
- 비밀 정보를 전달하지 않으면서 이전 결정과 출처 식별자를 보존하세요

### 원칙 3: 컨텍스트 깊이와 윈도우 한계 간 균형 맞추기

대화와 프로세스가 길어지면 결국 컨텍스트 윈도우가 넘칩니다. 효과적인 컨텍스트 엔지니어링은 포괄적인 컨텍스트와 기술적 한계 사이의 긴장을 관리하는 접근법을 살펴봅니다.

검토 중인 잠재적 접근법은 다음과 같습니다:
- 토큰 사용량을 줄이면서 핵심 정보를 유지하는 컨텍스트 압축
- 현재 필요와의 관련성을 기준으로 컨텍스트를 점진적으로 로드하기
- 주요 결정과 사실을 보존하면서 이전 상호작용을 요약하기

## 컨텍스트 과제와 MCP 프로토콜 설계

Model Context Protocol( (MCP) )은 컨텍스트 관리의 고유한 과제를 고려해 설계되었습니다. 이러한 과제를 이해하면 MCP 프로토콜 설계의 주요 특징을 설명하는 데 도움이 됩니다:


### 과제 1: 컨텍스트 윈도우 한계
대부분의 AI 모델은 컨텍스트 윈도우 크기가 고정되어 있어 한 번에 처리할 수 있는 정보량이 제한됩니다.

**MCP 설계의 대응:** 
- 프로토콜은 효율적으로 참조할 수 있는 구조화된 리소스 기반 컨텍스트를 지원합니다
- 리소스를 페이지 단위로 나누고 점진적으로 로드할 수 있습니다

### 과제 2: 관련성 판단
컨텍스트에 포함할 정보 중 무엇이 가장 관련 있는지 판단하기는 어렵습니다.

**MCP 설계의 대응:**
- 유연한 도구를 사용하면 필요에 따라 정보를 동적으로 검색할 수 있습니다
- 구조화된 프롬프트를 사용하면 일관된 컨텍스트 구성이 가능합니다

### 과제 3: 컨텍스트 지속성
상호작용 간 상태를 관리하려면 컨텍스트를 신중하게 추적해야 합니다.

**MCP 설계의 대응:**
- 암묵적인 프로토콜 세션이나 대화 기록이 없습니다
- 인수나 권한이 부여된 핸들로 애플리케이션 상태를 명시적으로 전달합니다
- 저장된 핸들을 확인할 때 재인증, 만료, 취소를 적용합니다

### 과제 4: 멀티모달 컨텍스트
서로 다른 데이터 유형( (텍스트, 이미지, 구조화된 데이터) )에는 각기 다른 처리가 필요합니다.

**MCP 설계의 대응:**
- 프로토콜 설계는 다양한 콘텐츠 유형을 수용합니다
- 멀티모달 정보를 표준화된 방식으로 표현합니다

### 과제 5: 보안 및 개인정보 보호
컨텍스트에는 보호해야 하는 민감한 정보가 포함되는 경우가 많습니다.

**MCP 설계의 대응:**
- 클라이언트와 서버의 책임을 명확히 구분합니다
- 데이터 노출을 최소화할 수 있는 로컬 처리 옵션을 제공합니다

이러한 과제와 MCP가 이를 다루는 방식을 이해하면 더욱 고급 컨텍스트 엔지니어링 기법을 살펴볼 기반이 마련됩니다.

## 새롭게 부상하는 컨텍스트 엔지니어링 접근법

컨텍스트 엔지니어링 분야가 발전하면서 몇 가지 유망한 접근법이 등장하고 있습니다. 이는 확립된 모범 사례가 아니라 현재의 사고를 반영하며, MCP 구현 경험이 쌓이면 계속 발전할 가능성이 큽니다.

### 1. 단일 스레드 선형 처리

컨텍스트를 분산하는 멀티 에이전트 아키텍처와 달리, 일부 실무자는 단일 스레드 선형 처리가 더 일관된 결과를 낸다는 점을 발견하고 있습니다. 이는 통합된 컨텍스트를 유지한다는 원칙과 부합합니다.
다음 다이어그램은 작업이 순차적인 세 단계를 거쳐 처리된 후
결과를 내는 과정을 보여줍니다.

```mermaid
graph TD
    A[Task Start] --> B[Process Step 1]
    B --> C[Process Step 2]
    C --> D[Process Step 3]
    D --> E[Result]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

선형 처리에서는 각 단계가 이전 단계의 결과를 받습니다. 이것이
병렬 처리보다 신뢰성이 높거나 효율적인지는 작업에 따라 달라집니다.
동일한 평가 세트로 두 접근법을 비교하세요.

### 2. 컨텍스트 분할 및 우선순위 지정

큰 컨텍스트를 관리하기 쉬운 조각으로 나누고 가장 중요한 내용에 우선순위를 부여합니다.

실행 가능한 [컨텍스트 서버](../../../../05-AdvancedTopics/samples/advanced_server.py) 와
[클라이언트](../../../../05-AdvancedTopics/samples/advanced_client.py)부터 시작하세요. 서버는 허용 목록에 있는
카탈로그와 문서 리소스 템플릿을 노출합니다. 클라이언트는 문서를 선택하고
도구 호출 간에 명시적 핸들을 전달합니다. 이 픽스처는 분할, 순위 지정, 생성을 구현하지 않습니다.

더 큰 말뭉치에서는 순위를 매기기 전에 문서에 권한을 부여하고, 문서를
크기가 제한된 조각으로 나누어 쿼리와의 관련성 순으로 정렬한 뒤,
선택한 컨텍스트를 구성할 때 출처 식별자를 유지하세요. 고정된 평가 세트로
재현율과 토큰 사용량을 측정하세요. 이는 애플리케이션의 검색 로직이지 MCP
기능이 아닙니다. 사용 가능한 모든 문서가 아니라 관련성이 있고 권한이 부여된
컨텍스트만 공유하세요.

다음 `05-AdvancedTopics`에서 예제를 실행하세요:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

이 픽스처는 공개된 로컬 문서를 사용하며, 실제 검색
인덱스를 조회하거나 모델 출력을 평가하지 않습니다. 이를 별도로 평가하려면
공급자를 구성하고 평가 데이터 세트와 결과를 비교하세요.

카탈로그 항목의 출력과 `security` 그리고 `weather`이어서
선택된 날씨 문서와 초급자용 요약문이 표시되는지 확인하세요. 컨텍스트 핸들은
서버 측 상태를 가리킵니다. 자격 증명이나 프로토콜 세션이 아닙니다.
클라이언트에서 `mcp`를 가져오지 못하면 환경을 활성화한 다음
[모듈 설정](../README.md#run-and-validate) 에 따라 다시 실행하세요.

다음 항목을 확인해 보세요. 질문이 날씨에 관한 경우 어떤 픽스처를
선택해야 하며, 카탈로그 전체를 비공개 컨텍스트로 보내야 할까요? 관련성이 있고
`weather` 권한이 부여된 정보만 선택해 보내세요. 카탈로그는
합성 데이터이므로 이를 선택한다고 해서 실제 검색 시스템의 품질이 입증되는 것은 아닙니다.

### 3. 점진적 컨텍스트 로딩

컨텍스트를 한꺼번에 모두 로드하는 대신 필요에 따라 점진적으로 로드합니다.
다음 다이어그램에서는 애플리케이션이 초기 요청을 보내고, 서버가
최소한의 컨텍스트로 모델에 요청한 뒤, 필요하면 컨텍스트를 추가하고
사용자에게 최종 응답을 반환합니다.

```mermaid
sequenceDiagram
    participant User
    participant App
    participant MCP Server
    participant AI Model

    User->>App: Ask Question
    App->>MCP Server: Initial Request
    MCP Server->>AI Model: Minimal Context
    AI Model->>MCP Server: Initial Response
    
    alt Needs More Context
        MCP Server->>MCP Server: Identify Missing Context
        MCP Server->>MCP Server: Load Additional Context
        MCP Server->>AI Model: Enhanced Context
        AI Model->>MCP Server: Final Response
    end
    
    MCP Server->>App: Response
    App->>User: Answer
```

점진적 컨텍스트 로딩은 최소한의 컨텍스트로 시작해 필요한 경우에만 확장합니다. 이렇게 하면 복잡한 질문을 처리하는 능력을 유지하면서 간단한 질의의 토큰 사용량을 크게 줄일 수 있습니다.

### 4. 컨텍스트 압축 및 요약

핵심 정보를 보존하면서 컨텍스트 크기를 줄입니다.

```mermaid
graph TD
    A[Full Context] --> B[Compression Model]
    B --> C[Compressed Context]
    C --> D[Main Processing Model]
    D --> E[Response]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

컨텍스트 압축의 주요 작업은 다음과 같습니다:
- 중복 정보 제거
- 긴 콘텐츠 요약
- 핵심 사실과 세부 정보 추출
- 중요한 컨텍스트 요소 보존
- 토큰 효율성 최적화

이 접근법은 긴 대화를 컨텍스트 윈도우 안에 유지하거나 대용량 문서를 효율적으로 처리할 때 특히 유용합니다. 일부 실무자는 대화 기록의 컨텍스트 압축과 요약만을 위해 특수 모델을 사용하고 있습니다.


## 탐색적 컨텍스트 엔지니어링 고려 사항

새롭게 부상하는 컨텍스트 엔지니어링 분야를 살펴볼 때 MCP 구현 작업에서 염두에 둘 만한 고려 사항이 몇 가지 있습니다. 이는 규범적인 모범 사례라기보다 특정 사용 사례의 개선으로 이어질 수 있는 탐구 영역입니다.

### 컨텍스트 목표 고려하기

복잡한 컨텍스트 관리 솔루션을 구현하기 전에 달성하려는 목표를 명확히 설명하세요:
- 모델이 성공적으로 작업을 수행하려면 어떤 구체적인 정보가 필요한가요?
- 어떤 정보가 필수이고 어떤 정보가 보조적인가요?
- 성능 제약은 무엇인가요 (지연 시간, 토큰 한도, 비용)?

### 계층형 컨텍스트 접근법 살펴보기

일부 실무자는 컨텍스트를 개념적 계층으로 구성해 좋은 결과를 얻고 있습니다:
- **핵심 계층**: 모델에 항상 필요한 필수 정보
- **상황별 계층**: 현재 상호작용에만 해당하는 컨텍스트
- **보조 계층**: 도움이 될 수 있는 추가 정보
- **대체 계층**: 필요한 경우에만 접근하는 정보

### 검색 전략 조사하기

컨텍스트의 효과는 정보를 검색하는 방식에 따라 달라지는 경우가 많습니다:
임베딩은 의미적 유사성을 비교하는 데 사용되는 숫자 표현입니다.

- 개념적으로 관련 있는 정보를 찾기 위한 시맨틱 검색 및 임베딩
- 구체적인 사실 정보를 찾기 위한 키워드 기반 검색
- 여러 검색 방법을 결합하는 하이브리드 접근법
- 범주, 날짜 또는 출처를 기준으로 범위를 좁히는 메타데이터 필터링

### 컨텍스트 일관성 실험하기

컨텍스트의 구조와 흐름은 모델의 이해에 영향을 줄 수 있습니다:
- 관련 정보를 함께 묶기
- 일관된 서식과 구성 사용하기
- 적절한 경우 논리적 또는 시간순 정렬 유지하기
- 모순되는 정보 피하기

### 멀티 에이전트 아키텍처의 장단점 따져보기

멀티 에이전트 아키텍처는 여러 AI 프레임워크에서 인기가 있지만, 컨텍스트 관리에는 상당한 어려움이 따릅니다:
- 컨텍스트가 단편화되면 에이전트 간 결정이 일관되지 않을 수 있습니다
- 병렬 처리로 인해 해결하기 어려운 충돌이 생길 수 있습니다
- 에이전트 간 통신 오버헤드가 성능 향상을 상쇄할 수 있습니다
- 일관성을 유지하려면 복잡한 상태 관리가 필요합니다

많은 경우 포괄적인 컨텍스트 관리를 갖춘 단일 에이전트 접근법이 컨텍스트가 분산된 여러 전문 에이전트보다 더 신뢰할 수 있는 결과를 낼 수 있습니다.

### 평가 방법 개발하기

시간이 지남에 따라 컨텍스트 엔지니어링을 개선하려면 성공을 어떻게 측정할지 고려하세요:
- A/서로 다른 컨텍스트 구조를 비교하는 B 테스트
- 토큰 사용량 및 응답 시간 모니터링
- 사용자 만족도와 작업 완료율 추적
- 컨텍스트 전략이 실패하는 시점과 이유 분석

이러한 고려 사항은 컨텍스트 엔지니어링 분야에서 활발히 탐구되고 있습니다. 분야가 성숙해짐에 따라 더욱 확실한 패턴과 실천 방법이 등장할 것입니다.

## 컨텍스트 효과 측정: 발전 중인 프레임워크

컨텍스트 엔지니어링이 개념으로 부상하면서 실무자들은 그 효과를 어떻게 측정할 수 있을지 살펴보기 시작했습니다. 아직 확립된 프레임워크는 없지만 향후 연구를 이끌 수 있는 여러 지표가 검토되고 있습니다.

### 잠재적인 측정 차원


#### 1. 입력 효율성 고려 사항

- **컨텍스트 대 응답 비율**: 응답 크기에 비해 어느 정도의 컨텍스트가 필요한가요?
- **토큰 활용도**: 제공된 컨텍스트 토큰 중 응답에 영향을 미치는 비율은 얼마인가요?
- **컨텍스트 축소**: 원시 정보를 얼마나 효과적으로 압축할 수 있나요?

#### 2. 성능 고려 사항

- **지연 시간 영향**: 컨텍스트 관리가 응답 시간에 어떤 영향을 미치나요?
- **토큰 효율성**: 토큰 사용량을 효과적으로 최적화하고 있나요?
- **검색 정밀도**: 검색된 정보는 얼마나 관련성이 있나요?
- **리소스 활용도**: 필요한 컴퓨팅 리소스는 무엇인가요?

#### 3. 품질 고려 사항

- **응답 관련성**: 응답이 질의에 얼마나 잘 부합하나요?
- **사실 정확성**: 컨텍스트 관리가 사실의 정확성을 높이나요?
- <strong>일관성</strong>: 유사한 질의에 대한 응답이 일관적인가요?
- <strong>환각률</strong>: 더 나은 컨텍스트가 모델의 환각을 줄이나요?

#### 4. 사용자 경험 고려 사항

- **후속 질문 빈도**: 사용자는 얼마나 자주 설명을 요청해야 하나요?
- **작업 완료**: 사용자가 목표를 성공적으로 달성하나요?
- **만족도 지표**: 사용자는 자신의 경험을 어떻게 평가하나요?

### 측정을 위한 탐색적 접근 방식

MCP 구현에서 컨텍스트 엔지니어링을 실험할 때 다음과 같은 탐색적 접근 방식을 고려해 보세요.

1. **기준선 비교**: 더 정교한 방법을 시험하기 전에 단순한 컨텍스트 접근 방식으로 기준선을 설정합니다

2. **점진적 변경**: 효과를 분리해 파악할 수 있도록 컨텍스트 관리의 한 가지 측면씩 변경합니다

3. **사용자 중심 평가**: 정량적 지표와 정성적 사용자 피드백을 결합합니다

4. **실패 분석**: 컨텍스트 전략이 실패한 사례를 살펴 잠재적인 개선점을 파악합니다

5. **다차원 평가**: 효율성, 품질, 사용자 경험 간의 상충 관계를 고려합니다

이러한 실험적이고 다각적인 측정 접근 방식은 새롭게 발전하는 컨텍스트 엔지니어링의 성격에 부합합니다.

## 마무리하며

컨텍스트 엔지니어링은 아직 탐색 단계에 있는 분야지만, 효과적인 MCP 애플리케이션의 핵심이 될 가능성이 있습니다. 시스템에서 정보가 어떻게 흐르는지 신중하게 고려하면 사용자에게 더 효율적이고 정확하며 가치 있는 AI 경험을 제공할 수 있습니다.

이 모듈에서 소개한 기법과 접근 방식은 이 분야의 초기 구상이며, 확립된 관행은 아닙니다. AI 역량이 발전하고 이해가 깊어지면서 컨텍스트 엔지니어링은 보다 명확한 분야로 자리 잡을 수 있습니다. 현재로서는 신중한 측정을 병행하는 실험이 가장 생산적인 접근 방식으로 보입니다.

## 향후 가능성이 있는 방향

컨텍스트 엔지니어링 분야는 아직 초기 단계이지만, 몇 가지 유망한 방향이 나타나고 있습니다.

- 컨텍스트 엔지니어링 원칙은 모델 성능, 효율성, 사용자 경험 및 신뢰성에 큰 영향을 미칠 수 있습니다
- 포괄적인 컨텍스트 관리를 적용한 단일 스레드 접근 방식은 여러 사용 사례에서 다중 에이전트 아키텍처보다 나은 성능을 보일 수 있습니다
- 특화된 컨텍스트 압축 모델이 AI 파이프라인의 표준 구성 요소가 될 수 있습니다
- 컨텍스트의 완전성과 토큰 제한 사이의 긴장은 컨텍스트 처리 방식의 혁신을 이끌 가능성이 큽니다
- 모델이 인간과 유사한 의사소통을 효율적으로 수행하는 능력을 갖추면 진정한 다중 에이전트 협업이 더욱 실현 가능해질 수 있습니다
- MCP 구현은 현재 실험에서 나타나는 컨텍스트 관리 패턴을 표준화하는 방향으로 발전할 수 있습니다

다음 다이어그램은 탐색에서 새로운
패턴이 나오고, 검증을 거쳐 확립된 관행이 되며, 적용을 통해 새로운 과제가 생기고,
혁신이 다시 탐색으로 이어지는 순환을 보여줍니다.

```mermaid
graph TD
    A[Early Explorations] -->|Experimentation| B[Emerging Patterns]
    B -->|Validation| C[Established Practices]
    C -->|Application| D[New Challenges]
    D -->|Innovation| A
    
    style A fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F4D03F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

## 자료

### 공식 MCP 자료
- [Model Context Protocol 웹사이트](https://modelcontextprotocol.io/)
- [Model Context Protocol 사양](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [MCP 문서](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - MCP 서버용 시각적 테스트 도구

### 컨텍스트 엔지니어링 관련 아티클
- [다중 에이전트를 만들지 마세요: 컨텍스트 엔지니어링 원칙](https://cognition.ai/blog/dont-build-multi-agents) - 컨텍스트 엔지니어링 원칙에 대한 Walden Yan의 통찰
- [에이전트 구축을 위한 실용 가이드](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - 효과적인 에이전트 설계에 관한 OpenAI 가이드
- [효과적인 에이전트 구축](https://www.anthropic.com/engineering/building-effective-agents) - 에이전트 개발에 대한 Anthropic의 접근 방식

### 관련 연구
- [대규모 언어 모델을 위한 동적 검색 증강](https://arxiv.org/abs/2310.01487) - 동적 검색 접근 방식에 관한 연구
- [중간에서 길을 잃다: 언어 모델은 긴 컨텍스트를 어떻게 사용하는가](https://arxiv.org/abs/2307.03172) - 컨텍스트 처리 패턴에 관한 주요 연구
- [CLIP 잠재 표현을 활용한 계층적 텍스트 조건 이미지 생성](https://arxiv.org/abs/2204.06125) - 컨텍스트 구조화에 대한 통찰을 담은 DALL-E 2 논문
- [대규모 언어 모델 아키텍처에서 컨텍스트의 역할 탐구](https://aclanthology.org/2023.findings-emnlp.124/) - 컨텍스트 처리에 관한 최근 연구
- [다중 에이전트 협업: 조사 연구](https://arxiv.org/abs/2304.03442) - 다중 에이전트 시스템과 그 과제에 관한 연구

### 추가 자료
- [대화 기록 및 컨텍스트 윈도우 관리](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: 동적 커뮤니티 선택](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Semantic Kernel 문서](https://github.com/microsoft/semantic-kernel)
- [Visual Studio Code용 Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools)

## 다음 단계 

**이전:** [Foundry 에이전트 통합](../mcp-foundry-agent-integration/README.md) ·
**다음:** [MCP 사용자 지정 전송](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->