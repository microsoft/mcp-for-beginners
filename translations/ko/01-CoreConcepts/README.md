# MCP 핵심 개념: 호스트, 클라이언트, 서버

**이전:** [MCP 소개](../00-Introduction/README.md) ·
**다음:** [2026-07-28 개정판](./mcp-2026-07-28.md)

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![MCP 핵심 개념](../../../translated_images/ko/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

위 이미지를 선택하면 선택 사항인 강의 동영상을 볼 수 있습니다. 동영상에는
이전 프로토콜 개정판이 나올 수 있으므로, 현재 요청 모델은 이 강의를 참고하세요.

은 [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
애플리케이션이 외부 도구 및
데이터에 연결하는 표준 방법을 제공합니다. 대규모 언어 모델 (LLM) 은 도구 사용을 제안할 수 있지만,
요청을 보낼지 여부와 공유할 내용은 애플리케이션이 결정합니다.

**선수 조건:** 먼저 [소개](../00-Introduction/README.md)를 읽으세요. 이
개념 연습에는 프로그래밍 환경, 계정 또는 이전 MCP 경험이
필요하지 않습니다.

**예상 소요 시간:** 설정 및 다운로드 시간을 제외하고 20~40분입니다. 다음 내용을 읽으세요:
아키텍처, 서버 프리미티브, 정보 흐름 및 핵심 요점을 살펴본 다음
연습을 완료하세요. 프로토콜 세부 정보와 언어별 코드는
선택 사항인 참고 자료이므로 첫 번째 서버 강의를 마친 뒤 살펴보세요.

## 알아둘 용어

- **프로토콜:** 메시지를 교환하기로 합의한 규칙입니다.
- **호스트:** 사용하는 애플리케이션입니다. 호스트의 <strong>클라이언트</strong> 는 MCP 메시지를
  <strong>서버</strong>, 로 보냅니다. 서버는 기능을 제공하는 프로그램입니다.
- **전송 방식:** 메시지가 이동하는 방법입니다. 표준 입력/출력 (stdio) 는
  로컬 프로세스를 연결하고, Streamable HTTP는 HTTP를 통해 메시지를 보냅니다.
- **JSON-RPC:** 는 JSON으로 작성된 요청 및 응답 형식입니다.
  <strong>스키마</strong> 는 도구 입력과 같은 데이터의 구조와 제약 조건을 설명합니다.
- **기능:** 지원되는 기능입니다. <strong>검색</strong> 을 통해 클라이언트는
  서버가 지원하는 기능을 알 수 있습니다. **URI** 는 리소스 식별자입니다.
- **다중 왕복 요청 (MRTR):** 은 서버가
  입력 필요 결과를 반환하고, 클라이언트가 요청된 입력으로 다시 시도할 수 있는 요청입니다.

## 핵심 학습 목표

이 강의를 마치면 다음을 할 수 있습니다.

- MCP 클라이언트-서버 아키텍처를 이해합니다.
- 호스트, 클라이언트, 서버의 역할과 책임을 파악합니다.
- MCP를 유연한 통합 계층으로 만드는 핵심 기능을 분석합니다.
- MCP 생태계에서 정보가 흐르는 방식을 알아봅니다.
- 안전한 도구 요청을 설명하고 예제로 이해도를 확인합니다.

## MCP 아키텍처 자세히 살펴보기

MCP 생태계는 클라이언트-서버 모델을 기반으로 합니다. 이 모듈식 구조를 통해 AI 애플리케이션은 도구, 데이터베이스, API 및 맥락 리소스와 효율적으로 상호작용할 수 있습니다. 아키텍처를 핵심 구성 요소별로 나누어 살펴보겠습니다.

MCP의 핵심은 호스트 애플리케이션이 여러 서버에 연결할 수 있는 클라이언트-서버 아키텍처입니다.

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **MCP 호스트**: MCP를 통해 데이터에 접근하려는 VSCode, Claude Desktop, IDE 또는 AI 도구와 같은 프로그램
- **MCP 클라이언트**: 하나의 논리적 관계를 유지하는 프로토콜 구성 요소
  서버와의 관계입니다. MCP `2026-07-28` 요청은 하나의 영구적인
  연결이나 세션에 종속되지 않습니다.
- **MCP 서버**: 표준화된 Model Context Protocol을 통해 각각 특정 기능을 노출하는 경량 프로그램
- **로컬 데이터 소스**: MCP 서버가 안전하게 접근할 수 있는 컴퓨터의 파일, 데이터베이스 및 서비스
- **원격 서비스**: MCP 서버가 API를 통해 연결할 수 있는 인터넷상의 외부 시스템입니다.

MCP 사양은 날짜 기반 버전 관리를 사용하는 진화하는 표준입니다
(YYYY-MM-DD 형식). 현재 안정 프로토콜 버전은 **2026-07-28**
(2026년 12월 3일 확인)입니다. 자세한 내용은
[2026-07-28 프로토콜 사양](https://modelcontextprotocol.io/specification/2026-07-28/).

> **현재 릴리스:** MCP `2026-07-28` 는
> 핸드셰이크와 프로토콜 수준의 `initialize` 세션 ID를 제거하여 전송 계층을 상태 비저장 방식으로 만듭니다. 또한 Extensions 프레임워크를 공식화하고
> Roots, Sampling, Logging을 더 새로운 패턴으로 대체하면서 사용 중단을 선언합니다. 자세한 내용은
> 을 참조하세요.
> [MCP의 변경 사항: 2026-07-28 사양](./mcp-2026-07-28.md)
> 에서 설명과 마이그레이션 지침을 확인할 수 있습니다. 아래의 선택적 코드 예제는
> 버전을 대상으로 하며 `2026-07-28`; 릴리스 강의에는 이전 버전과의 비교가 표시되어 있습니다.

### 1. 호스트

Model Context Protocol (MCP), <strong>호스트</strong> 는 사용자가 프로토콜과 상호작용하는 기본 인터페이스 역할을 하는 AI 애플리케이션입니다. 호스트는 전용 클라이언트를 통해 여러 MCP 서버를 조정하며, 서버마다 하나의 논리적 클라이언트 관계를 맺습니다. 호스트의 예는 다음과 같습니다.

- **AI 애플리케이션**: Claude Desktop, Visual Studio Code, Claude Code
- **개발 환경**: MCP 통합 기능이 있는 IDE와 코드 편집기  
- **맞춤형 애플리케이션**: 특정 목적을 위해 제작된 AI 에이전트와 도구

<strong>호스트</strong> 는 AI 모델 상호작용을 조정하는 애플리케이션입니다. 호스트는 다음을 수행합니다.

- **AI 모델 조정**: 응답을 생성하고 AI 워크플로를 조정하기 위해 LLM을 실행하거나 상호작용합니다.
- **클라이언트 관계 관리**: 사용하는 각 MCP 서버마다 클라이언트 하나를
  만들고 관리합니다.
- **사용자 인터페이스 제어**: 대화 흐름, 사용자 상호작용 및 응답 표시를 처리합니다.  
- **보안 적용**: 권한, 보안 제약 조건 및 인증을 제어합니다.
- **사용자 동의 처리**: 데이터 공유 및 도구 실행에 대한 사용자 승인을 관리합니다.

### 2. 클라이언트

<strong>클라이언트</strong> 는 호스트가 특정 MCP 서버를 위해 만드는 프로토콜 구성 요소입니다. 이는
영구적인 네트워크 연결을 요구하는 것이 아니라 논리적인 일대일 관계입니다. MCP
에서 `2026-07-28`각 요청은 자체적으로 완결되며
어떤 서버 인스턴스에서든 처리될 수 있습니다.

<strong>클라이언트</strong> 는 호스트 애플리케이션 내의 연결 구성 요소입니다. 클라이언트는 다음을 수행합니다.

- **프로토콜 통신**: 다음과 같은 JSON-RPC 2.0 요청을 보냅니다. `tools/call`, `resources/read`및 `prompts/get`; 사용자의 채팅 메시지 자체는 MCP 요청이 아닙니다.
- **기능 검색**: 를 사용하여 `server/discover` 서버가 지원하는 프로토콜 버전, 기능 및 확장을
  확인합니다.
- **도구 실행**: 호스트가 승인한 도구 호출을 보내고 결과를 호스트에 반환합니다.
- **실시간 업데이트**: 을 통해 지원되는 변경 알림을 수신하도록 선택합니다. `subscriptions/listen`
- **응답 처리**: 프로토콜 결과를 디코딩합니다. 모델과 사용자 인터페이스에 전달할 내용은 호스트가 결정합니다.

### 3. 서버

<strong>서버</strong> 는 MCP 클라이언트에 맥락, 도구 및 기능을 제공하는 프로그램입니다. 서버는 로컬에서 실행될 수 있으며 (호스트와 동일한 컴퓨터에서) 또는 원격으로 (외부 플랫폼에서)실행될 수 있습니다. 서버는 클라이언트 요청을 처리하고 구조화된 응답을 제공하며, 표준화된 Model Context Protocol을 통해 특정 기능을 노출합니다.

<strong>서버</strong> 는 맥락과 기능을 제공하는 서비스입니다. 서버는 다음을 수행합니다.

- **기능 등록**: 사용 가능한 프리미티브를 등록하고 노출합니다. (리소스, 프롬프트, 도구를) 클라이언트에 제공합니다.
- **요청 처리**: 클라이언트의 도구 호출, 리소스 요청 및 프롬프트 요청을 받아 실행합니다.
- **맥락 제공**: 모델 응답을 개선할 맥락 정보와 데이터를 제공합니다.
- **상태 관리**: 필요한 경우 요청에 전달되는 명시적 핸들을 사용하여 애플리케이션 상태를
  유지합니다. MCP `2026-07-28` 에는 프로토콜 수준 세션이 없습니다.
- **실시간 알림**: 을 통해 수신을 선택한 클라이언트에만 변경 알림을 보냅니다. `subscriptions/listen`요청 관련 진행 상황은 해당 요청의 응답 스트림에 유지됩니다.

누구나 서버를 개발하여 특수 기능으로 모델 역량을 확장할 수 있으며, 로컬 및 원격 배포 시나리오를 모두 지원합니다.

### 4. 서버 프리미티브

Model Context Protocol (MCP) 의 서버는 풍부한 상호작용을 위한 기본 구성 요소를 정의하는 세 가지 핵심 <strong>프리미티브를</strong> 제공합니다. 이 프리미티브는 프로토콜을 통해 사용할 수 있는 맥락 정보와 동작의 유형을 지정합니다.

MCP 서버는 다음 세 가지 핵심 프리미티브 중 어떤 조합이든 노출할 수 있습니다.

#### 리소스

<strong>리소스</strong> 는 AI 애플리케이션에 맥락 정보를 제공하는 데이터 소스입니다. 모델의 이해와 의사 결정을 향상할 수 있는 정적 또는 동적 콘텐츠를 나타냅니다.

- **맥락 데이터**: AI 모델이 사용할 구조화된 정보와 맥락
- **지식 기반**: 문서 저장소, 기사, 매뉴얼 및 연구 논문
- **로컬 데이터 소스**: 파일, 데이터베이스 및 로컬 시스템 정보  
- **외부 데이터**: API 응답, 웹 서비스 및 원격 시스템 데이터
- **동적 콘텐츠**: 외부 조건에 따라 업데이트되는 실시간 데이터

리소스는 URI로 식별되며 검색에는 `resources/list` 를, 가져오기에는 `resources/read` 메서드를 사용합니다.

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

이 URI는 예시용 식별자이며 해당 시스템에 접근하라는 요청이 아닙니다.
매개변수화된 리소스는 `resources/templates/list`.
를 통해 광고됩니다. 모델 맥락에 포함할 리소스 콘텐츠는 호스트가 선택합니다.

#### 프롬프트

<strong>프롬프트</strong> 는 언어 모델과의 상호작용을 구조화하는 데 도움이 되는 재사용 가능한 템플릿입니다. 표준화된 상호작용 패턴과 템플릿 워크플로를 제공합니다.

- **템플릿 기반 상호작용**: 미리 구조화된 메시지와 대화 시작 문구
- **워크플로 템플릿**: 일반적인 작업과 상호작용을 위한 표준화된 순서
- **퓨샷 예제**: 모델 지시를 위한 예제 기반 템플릿
- **호스트 선택 지침**: 호스트가 모델 맥락에 포함할 수 있는 템플릿이며, 서버가 호스트의 시스템 지침을 재정의하는 수단은 아닙니다.
- **동적 템플릿**: 특정 맥락에 맞게 조정되는 매개변수화된 프롬프트

프롬프트는 변수 치환을 지원하며 다음을 통해 검색할 수 있습니다. `prompts/list` 가져올 때는 `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

이것은 예시용 템플릿 텍스트이며, MCP 와이어 메시지나 필수 보간
구문이 아닙니다. 인수 치환은 서버가 구현하고, 사용자는
일반적으로 호스트를 통해 프롬프트를 선택합니다.

#### 도구

<strong>도구</strong> 는 모델이 사용을 제안할 수 있는 실행 가능한 함수입니다. 호스트는 정책 및 동의 확인을 적용한 다음, MCP 클라이언트를 통해 서버에 호출을 보냅니다. 도구는 MCP 생태계의 ‘동사’에 해당합니다.

- **실행 가능한 함수**: 모델이 특정 매개변수를 사용해 호출할 수 있는 개별 작업
- **외부 시스템 통합**: API 호출, 데이터베이스 쿼리, 파일 작업, 계산
- **고유한 식별성**: 각 도구에는 고유한 이름, 설명 및 매개변수 스키마가 있습니다.
- **구조화된 입/출**: 력 도구는 검증된 매개변수를 받고 구조화된 형식의 응답을 반환합니다.
- **작업 기능**: 모델이 실제 작업을 수행하고 실시간 데이터를 검색할 수 있도록 합니다.

도구의 매개변수 검증에는 JSON Schema를 사용하며, 검색은 `tools/list` 를 통해, 실행은 `tools/call`을 통해 이루어집니다. 도구에는 더 나은 UI 표시를 위한 추가 메타데이터로 <strong>아이콘을</strong> 포함할 수도 있습니다.

**도구 주석**: 도구는 동작 주석을 지원합니다. (예: `readOnlyHint`, `destructiveHint`) 이 주석은 의도된 동작을 설명합니다. 신뢰할 수 없는 힌트일 뿐이며, 권한 부여나 안전성 증명이 아닙니다.

이 개념적 도구 정의는 프로토콜 데이터이지 SDK 등록 호출이 아닙니다.

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

서버는 인수를 검증하고 생략된 인수의 기본값을 서버
구현에서 적용합니다. JSON Schema `default` 주석은 값을 채워 넣지 않습니다.
모델 제공업체용으로 MCP 도구를 변환할 때는 전체
`inputSchema`를 보존해야 합니다. 여기에는 `$defs`참조 및 합성 키워드가 포함됩니다. 다음처럼
와 `properties` 만으로 `required`스키마를 재구성하지 마세요. 제공업체가 특정 스키마 기능을
지원하지 않는 경우 제약 조건을 조용히 누락하지 말고 해당 한계를 보고하세요.
호스트도 검증하더라도 서버 측 검증을 유지하세요.
마지막 부분의 [도구 스키마 규칙](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## 클라이언트 프리미티브

Model Context Protocol (MCP), <strong>클라이언트</strong> 는 서버가 호스트 애플리케이션에 추가 기능을 요청할 수 있게 하는 프리미티브를 노출할 수 있습니다. 이러한 클라이언트 측 프리미티브를 이용하면 AI 모델 기능과 사용자 상호작용에 접근하는 더 풍부하고 상호작용적인 서버를 구현할 수 있습니다.

### Sampling

> **MCP에서 사용 중단 예정 `2026-07-28`:** 호환성을 위해 Sampling은 계속 사용할 수 있지만, 새로운 구현에서는 LLM
> 제공업체 API를 직접 통합해야 합니다. 이 기능은 2027년 7월 28일 이후에
> 출시되는 첫 번째 사양 개정판에서 제거될 수 있습니다. 자세한 내용은
> 을 참조하세요.
> [MCP의 변경 사항: 2026-07-28 사양](./mcp-2026-07-28.md).

**Sampling** 을 사용하면 서버가 클라이언트의 AI 애플리케이션에 언어 모델 완성을 요청할 수 있습니다. 이 프리미티브를 사용하면 서버에 자체 모델 종속성을 포함하지 않고도 LLM 기능에 접근할 수 있습니다.

- **모델에 독립적인 접근**: 서버는 LLM SDK를 포함하거나 모델 접근을 관리하지 않고도 완성을 요청할 수 있습니다.
- **요청 범위의 AI**: 호스트 정책에 따라 서버는 지원되는 클라이언트 요청을 처리하는 동안 완성을 요청할 수 있습니다.
- **재귀적 LLM 상호작용**: 서버가 처리 작업에 AI 지원을 필요로 하는 복잡한 시나리오를 지원합니다.
- **동적 콘텐츠 생성**: 서버가 호스트의 모델을 사용해 맥락에 맞는 응답을 만들 수 있습니다.
- **도구 호출 지원**: 서버는 `tools` 및 `toolChoice` 매개변수를 포함하여 Sampling 중 클라이언트의 모델이 도구를 호출하도록 할 수 있습니다.

이 개정판에서는 호환성 Sampling이 `sampling/createMessage` 을
포함합니다 `InputRequiredResult`; 이는 독립적인 서버-클라이언트 RPC가 아닙니다.

### Roots

> **MCP에서 사용 중단 예정 `2026-07-28`:** 호환성을 위해 Roots는 계속 사용할 수 있지만, 새로운 구현에서는 디렉터리나 파일을 다음을 통해 전달해야 합니다.
> .
> 도구 매개변수, 리소스 URI 또는 서버 구성보다 먼저 제거 대상이 될 수 있습니다. 루트는
> 2027년 7월 28일 또는 그 이후에 발표되는 첫 번째 사양 개정판에서 제거될 수 있습니다.
> 다음을 참조하세요:
> [MCP의 변경 사항: 2026-07-28 사양](./mcp-2026-07-28.md).

<strong>루트</strong> 는 클라이언트가 파일 시스템의 위치를 식별하는 표준화된 방법을
제공하며, 해당 위치는 서버와 관련이 있습니다:

- **파일 시스템 힌트**: 요청과 관련된 디렉터리와 파일을 식별합니다
- **권한 부여와 별개**: 접근 권한을 부여하거나 보안 경계를 강제하지 않습니다
- **요청별 기능**: 클라이언트는 요청 메타데이터에서 루트 지원을 알립니다
- **URI 기반 식별**: 루트는 `file://` URI를 사용해 접근 가능한 디렉터리와 파일을 식별합니다

MCP에서 `2026-07-28`서버는 지원되는 클라이언트 요청을 처리하는 동안 `roots/list` 을 통해 루트를 요청하며
`InputRequiredResult` 클라이언트는
원래 요청을 다시 시도할 때 루트를 반환합니다.

### 엘리시테이션

<strong>엘리시테이션은</strong> 서버가 클라이언트 인터페이스를 통해 사용자에게 추가 정보나 확인을 요청할 수 있게 합니다:

- **사용자 입력 요청**: 도구 실행에 필요한 경우 서버가 추가 정보를 요청할 수 있습니다
- **확인 대화상자**: 민감하거나 영향이 큰 작업에 대해 사용자 승인을 요청합니다
- **대화형 워크플로**: 서버가 단계별 사용자 상호작용을 만들 수 있게 합니다
- **동적 매개변수 수집**: 도구 실행 중 누락되었거나 선택적인 매개변수를 수집합니다

엘리시테이션은 `elicitation/create` 메서드를 사용하여
`InputRequiredResult` 클라이언트 인터페이스를 통해 사용자 입력을 수집합니다.
호스트는 관련 엘리시테이션 기능을 알리고 있어야 합니다. 요청을 거부하거나
취소할 수 있으며, 서버는 재시도가 이루어진다고 가정해서는 안 됩니다. 폼 엘리시테이션은
비밀번호, 토큰 또는 기타 민감한 인증 정보를 수집해서는 안 됩니다.

**URL 모드 엘리시테이션**: 서버는 대역 외 웹 상호작용을 요청할 수 있습니다.
호스트는 사용자가 검토할 수 있도록 목적지를 표시합니다. 해당 상호작용을 완료했다고 해서
그 자체로 관련 없는 도구 작업을 수행할 권한이 생기는 것은 아닙니다. 이
개정판에서 클라이언트는 원래 요청을 다시 시도하여 결과를 확인하며,
을 통해 확인하지 않습니다 `notifications/elicitation/complete`.

### 로깅

> **MCP에서 사용 중단 예정 `2026-07-28`:** 로깅은 하위 호환성을 위해 계속 사용할 수 있지만, 새 구현에서는
> 를 사용해야 합니다. stdio에는 `stderr` 를, 구조화된 관측 가능성에는 OpenTelemetry를 사용하세요.
> 로깅은 2027년 7월 28일 또는 그 이후에 발표되는 첫 번째 사양 개정판에서 제거될 수 있습니다.
> 다음을 참조하세요:
> [MCP의 변경 사항: 2026-07-28 사양](./mcp-2026-07-28.md).

**로깅을 사용하면** 서버가 디버깅, 모니터링 및 운영 상황 파악을 위해 구조화된 로그 메시지를 클라이언트에 보낼 수 있습니다:

- **디버깅 지원**: 문제 해결을 위해 서버가 상세한 실행 로그를 제공할 수 있습니다
- **운영 모니터링**: 상태 업데이트와 성능 지표를 클라이언트에 전송합니다
- **오류 보고**: 상세한 오류 맥락 및 진단 정보를 제공합니다
- **감사 추적**: 서버 작업 및 결정에 대한 포괄적인 로그를 생성합니다

하위 호환성 로깅에는 `io.modelcontextprotocol/logLevel` 가 필요하며
이는 원래 요청의 `_meta`에 있어야 합니다. 그렇지 않으면 서버는
`notifications/message`. `logging/setLevel` 를 내보내서는 안 됩니다. 진단
로그를 stdio 서버의 stdout에 기록하지 마세요. stdout은 프로토콜 메시지 전용입니다.

## MCP의 정보 흐름

모델 컨텍스트 프로토콜 (MCP) 은 호스트, 클라이언트, 서버 및 모델 간의 구조화된 정보 흐름을 정의합니다. 이 흐름을 이해하면 사용자 요청이 처리되는 방식과 외부 도구 및 데이터가 모델 응답에 통합되는 방식을 명확히 파악할 수 있습니다.

- **호스트가 클라이언트 생성**
  호스트는 두 가지 표준 전송 방식인 stdio 또는 Streamable HTTP를 사용해 서버용 프로토콜 클라이언트를 생성합니다. 사용자 지정 전송 방식에는 명시적인 합의가 필요하며, WebSocket은 표준 MCP 전송 방식이 아닙니다.

- **버전 및 기능 검색**
  클라이언트는 서버가 지원하는 버전과 기능을 확인하기 위해 `server/discover` 를 호출할 수 있습니다. 모든 요청에는 버전과 클라이언트 기능이 `_meta`에 포함됩니다. 초기화 핸드셰이크로 세션을 설정하지 않습니다.

- **사용자 요청**  
  사용자는 호스트와 상호작용합니다 (예: 프롬프트나 명령 입력). 호스트가 모델 대화를 조율하며, MCP 클라이언트는 호스트를 대체하거나 호스트를 대신해 모델을 호출하지 않습니다.

- **리소스 또는 도구 사용**  
  - 클라이언트는 서버에 추가 컨텍스트나 리소스를 요청할 수 있습니다 (예: 파일, 데이터베이스 항목 또는 지식 베이스 문서) 이를 통해 모델의 이해를 돕습니다.
  - 모델이 도구를 제안하면 (예: 데이터를 가져오거나 계산을 수행하는 도구)호스트는 클라이언트가 이름과 인수를 서버에 보내기 전에 권한 및 필요한 승인을 확인합니다.

- **서버 실행**  
  서버는 리소스 또는 도구 요청을 받고 필요한 작업을 실행합니다 (예: 함수 실행, 데이터베이스 조회 또는 파일 검색)한 다음 구조화된 형식으로 결과를 클라이언트에 반환합니다.

- **응답 생성**  
  클라이언트는 프로토콜 결과를 호스트에 반환합니다. 호스트는 서버 콘텐츠를 신뢰할 수 없는 데이터로 취급하고 모델 상호작용에 포함할 내용을 결정합니다.

- **결과 표시**  
  호스트는 모델의 응답과 관련 도구 또는 리소스 결과를 사용자에게 표시합니다. MCP는 모델 공급자 API나 호스트 사용자 인터페이스를 표준화하지 않습니다.

이 흐름을 통해 MCP는 모델을 외부 도구 및 데이터 소스와 원활하게 연결하여 고급 대화형 컨텍스트 인식 AI 애플리케이션을 지원합니다.

## 프로토콜 아키텍처 및 계층

MCP는 완전한 통신 프레임워크를 제공하기 위해 함께 작동하는 두 개의 서로 다른 아키텍처 계층으로 구성됩니다:

### 데이터 계층

는 **데이터 계층** 에서 핵심 MCP 프로토콜을 구현하며, **JSON-RPC 2.0** 을 기반으로 합니다. 이 계층은 메시지 구조, 의미 체계 및 상호작용 패턴을 정의합니다:

#### 핵심 구성 요소

- **JSON-RPC 2.0 프로토콜**: 모든 통신은 메서드 호출, 응답 및 알림에 표준화된 JSON-RPC 2.0 메시지 형식을 사용합니다
- **버전 관리 및 검색**: 요청마다 프로토콜 버전과 클라이언트 기능을 선언하며, `server/discover` 서버 지원 기능을 제공합니다
- **서버 프리미티브**: 서버가 도구, 리소스 및 프롬프트를 통해 핵심 기능을 제공할 수 있게 합니다
- **클라이언트 입력**: 사용자 정보 요청에는 MRTR을 사용합니다 (추가 입력 요청); Sampling과 Roots는 사용 중단 예정인 하위 호환성 기능으로 유지됩니다
- <strong>알림</strong>: 선택적 변경 구독과 요청 관련 진행 상태를 분리합니다

#### 주요 기능

- **프로토콜 버전 협상**: 날짜 기반 버전 관리를 사용합니다 (YYYY-MM-DD) 호환성을 보장하기 위해
- **기능 검색**: 클라이언트는 각 요청에서 서버 기능을 검색하고 자체 기능을 선언할 수 있습니다
- **명시적 애플리케이션 상태**: 상태는 숨겨진 프로토콜 세션이 아니라 서버가 발급한 장바구니 핸들과 같은 일반 인수를 통해 지정됩니다. 핸들이 권한 부여를 대체하지는 않습니다

### 전송 계층

는 **전송 계층** 에서 MCP 참여자 간의 통신 채널, 메시지 프레이밍 및 인증을 관리합니다:

#### 지원되는 전송 메커니즘

1. **STDIO 전송**:
   - 표준 입력과/출력을 통한 프로세스 간 직접 통신에 줄바꿈으로 구분된 JSON-RPC를 사용합니다
   - HTTP 리스너 없이 같은 시스템의 로컬 프로세스에서 사용하기 적합합니다
   - 로컬 MCP 서버 구현에서 흔히 사용됩니다

2. **Streamable HTTP 전송**:
   - 클라이언트에서 서버로 보내는 메시지에 HTTP POST를 사용합니다  
   - JSON 또는 요청 범위의 Server-Sent Events (SSE) 응답을 반환합니다. 이는 HTTP를 통한 이벤트 스트림이며, HTTP 클라이언트는 두 방식을 모두 지원해야 합니다
   - 네트워크를 통해 원격 서버와 통신할 수 있습니다
   - 보호된 원격 서버에는 MCP의 OAuth 권한 부여 사양을 사용합니다
   - 독립적인 GET 이벤트 스트림은 없습니다. 선택적으로 구독한 변경 사항은 POST `subscriptions/listen` 응답 스트림을 사용합니다

#### 전송 추상화

전송 계층은 데이터 계층에서 통신 세부 사항을 추상화하여 모든 전송 메커니즘에서 동일한 JSON-RPC 2.0 메시지 형식을 사용할 수 있게 합니다. 이 추상화를 통해 애플리케이션은 로컬 서버와 원격 서버 간에 원활하게 전환할 수 있습니다.

### 보안 고려 사항

MCP 구현은 모든 프로토콜 작업에서 안전하고 신뢰할 수 있는 상호작용을 보장하기 위해 몇 가지 핵심 보안 원칙을 준수해야 합니다:

- **사용자 동의 및 제어**: 데이터에 접근하거나 작업을 수행하기 전에 사용자의 명시적 동의를 받아야 합니다. 사용자는 어떤 데이터가 공유되고 어떤 작업이 승인되는지 명확히 제어할 수 있어야 하며, 활동을 검토하고 승인하기 쉬운 직관적인 사용자 인터페이스가 제공되어야 합니다.

- **데이터 개인정보 보호**: 사용자 데이터는 명시적 동의가 있을 때만 노출해야 하며 적절한 접근 제어로 보호해야 합니다. MCP 구현은 무단 데이터 전송을 방지하고 모든 상호작용에서 개인정보가 보호되도록 해야 합니다.

- **도구 안전성**: 사용 가능한 도구와 호출 내역을 사용자에게 표시하고, 사용자가 도구 사용을 거부할 수 있게 하며, 민감하거나 중대한 작업은 확인을 받으세요. MCP는 모든 호출마다 별도의 확인 대화상자를 요구하지 않습니다. 호스트가 호출을 승인했더라도 서버 측 권한 부여는 여전히 필요합니다.

이는 구현상의 책임이며, 단순히
MCP를 사용한다고 보장되는 것은 아닙니다. HTTP의 경우 `Origin`를 검증하고, 로컬 개발 리스너를
루프백에 바인딩하며, 보호된 요청을 인증하세요. 다음을 참조하세요:
[전송 보안 요구 사항](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## 코드 예제: 주요 구성 요소

다음 완전한 stdio 서버는 `add` 도구를 노출합니다. 산술 예제는
결정론적입니다. 날씨 API, 인증 정보 또는 모델 공급자 계정이 필요하지 않습니다.
각 SDK는 프레이밍, 검색, 요청별 메타데이터 및 결과 봉투를 처리합니다.
MCP용으로 구성된 클라이언트를 사용하세요 `2026-07-28`이 아니라 `initialize`만 지원하는 클라이언트를 사용하세요.
이는 개념 설명을 위한 필수 조건이 아니라 참조 구현입니다.
안내에 따라 설정하려면 다음을 실행하세요:
[첫 번째 서버 강의](../03-GettingStarted/01-first-server/README.md) 를 대신 참조하세요. 여기에는
환경과 테스트 워크플로가 포함되어 있습니다.

### .NET: 특성과 의존성 주입

.NET SDK 10을 사용해 콘솔 프로젝트를 만들고 고정된 버전의 패키지를 추가합니다:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

를 `Program.cs` 로 바꾸세요:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

다음 명령으로 빌드하세요 `dotnet build`. MCP 클라이언트가 `dotnet` 를
컴파일된 `ConceptsServer.dll` 경로를 인수로 사용해 실행하도록 구성하세요. stdout의 빌드 출력이 프로토콜을 손상시키지 않도록
대신 `dotnet run` 컴파일된 DLL을 사용하세요.
특성은 도구를 설명하고, .NET 제네릭 호스트는 도구를 등록하고
서버 프로세스 종료를 관리합니다. 이 .NET 호스팅 추상화는 앞서 강의에서
설명한 AI 호스트가 아닙니다.
명시적 프로토콜 버전은 레거시 초기화를 거부합니다.

출처: [C# SDK v2.4.0 빠른 시작](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
및 [프로토콜 버전 옵션](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: 최신 서버 기능

Java SDK에서는 최신 프로토콜을
`io.modelcontextprotocol.modern`로 분리합니다. 도구 기능은 목록 작업과
이름 조회를 모두 제공하며, 전송 방식은 초기화
핸드셰이크 없이 프로토콜을 제공합니다.

JDK 25와 Maven을 사용해 빈 프로젝트 디렉터리를 만들고 다음 파일을
`pom.xml` 그 안에 넣으세요:

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

를 생성하고 `src/main/java` 프로젝트 안에 디렉터리를 만든 다음 이를
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

로 저장하세요. 클래스를 빌드하고 런타임 종속성을 복사합니다:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

클라이언트가 `java` 를 인수로 사용해 `-cp`,
`target/classes;target/dependency/*`와 `AddServer`를 실행하도록 구성하고, 프로젝트
디렉터리를 작업 디렉터리로 사용하세요. Linux와 macOS에서는 클래스 경로 구분자로 `:` 대신
`;` 을 사용하세요. 기능은 핸들러가 실행되기 전에 인수를 검증합니다. stdin이 닫힐 때까지
를 사용해 프로세스를 유지하세요. `start().block()` 합니다.

프레임워크 기반 Java 프로젝트와 빌드 안내는 다음을 사용하세요:
[첫 번째 서버 Java 솔루션](../03-GettingStarted/01-first-server/solution/java/README.md).
출처: [최신 stdio 서버 픽스처](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
및 [검증된 도구 기능](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: 타입 힌트와 데코레이터

Python 3.13.17과 공식 `mcp` 패키지를 사용하세요. 별도의
서드파티 `fastmcp` 패키지는 사용하지 마세요:

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

설치 명령은 다음을 지원하는 최신 pip로 실행하세요: `--python`, 또는
를 활성화한 다음 `.venv` 을 실행하세요 `python -m pip install "mcp==2.3.0"`.
다음 이름으로 저장하세요 `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

클라이언트가 가상 환경의 Python 인터프리터를 실행하도록 구성하고
절대 경로를 `server.py` 로 지정하세요. 타입 힌트가 인수 스키마를 생성하고,
데코레이터가 함수를 등록합니다. 이 서버는 최신 요청을 지원합니다.
SDK는 레거시 클라이언트도 지원하므로, 이 강의에서 확인할 때는 클라이언트를 명시적으로
`2026-07-28` 에 맞게 구성하세요.

출처: [Python SDK v2.3.0 최소 서버](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
및 [서버 구현](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: 스키마와 서버 팩토리

Node.js 26.14.0을 사용하세요. 빈 디렉터리에서 모듈식 서버
패키지와 Zod를 설치합니다:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

다음 이름으로 저장하세요 `server.mjs` (의 `.mjs` 확장자는 ES 모듈을 활성화합니다):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

클라이언트가 `node` 절대 경로를 `server.mjs` 사용해 실행하도록 구성하세요.
`registerTool` 은 검증된 스키마를 구현과 연결합니다.
`serveStdio` 는 최신 서비스 동작을 선택합니다. 이 SDK에서 서버를 직접 연결하는 방식은
`StdioServerTransport` 버전이
로 구성되어 있더라도 레거시 경로입니다. `legacy: "reject"` 은 우발적인 폴백을 방지합니다.

출처: [TypeScript SDK v2.4.0 등록 예제](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
및 [최신 stdio 진입점](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### 여러 언어에서 동일한 작업 시도해 보기

이미 최신 클라이언트를 구성했다면 다음을 보내고 `server/discover`그런 다음 `tools/list`을 호출합니다 `add`
을 사용해 `{"a": 2, "b": 3}`. 결과는 다음을 나타내야 합니다 `5`. SDK는
기본 결과를 다르게 래핑할 수 있으므로 `content` 그리고 있는 경우
`structuredContent` 도 살펴보세요. 모든 SDK가 동일한 텍스트를 반환한다고 가정하지 마세요.
또한 숫자가 아닌 인수를 보내 성공적인 합계를 생성하는 대신 실패하는지 확인하세요.
검색 기능이 지원하는 버전과 실제 요청
메타데이터를 확인하세요. 프로세스가 실행 중이라는 사실만으로는 어떤 프로토콜을 제공하는지 증명되지 않습니다.

네 개의 인라인 서버는 모두 stdio를 사용하고 클라이언트 입력을 기다립니다. 일반 터미널에서 실행해도 채팅 응답은 출력되지 않습니다.
stdout은 MCP 메시지 전용으로 유지하고
진단 정보에는 stderr를 사용하세요. 클라이언트가
서버를 시작할 수 없다면 실행 파일과 스크립트 또는 DLL의 절대 경로, 작업
디렉터리, 설치된 SDK 버전을 확인하세요. 검색에 실패한다면
클라이언트가 다음을 사용하는지 확인하세요 `2026-07-28` 이전 초기화 핸드셰이크가 아니라
실행 중인 프로세스가 응답한다고 가정하지 말고 서버의 stderr를 확인하세요. 안내에 따라 클라이언트를 만들어 보려면
를 참조하세요
[클라이언트 학습](../03-GettingStarted/02-client/README.md).

## 보안 및 권한 부여

MCP에는 프로토콜 전반에서 보안 및 권한 부여를 관리하기 위한 여러 기본 제공 개념과 메커니즘이 있습니다:

1. **도구 권한 제어**:  
  클라이언트는 각 요청 또는 워크플로에서 모델이 사용할 수 있는 도구를 지정할 수 있습니다.
  이를 통해 모델에 대한 우발적인 노출을 줄일 수 있지만 서버 측 접근
  제어는 아닙니다. 서버는 각 요청에서 호출자를 별도로 승인해야 합니다.

2. <strong>인증</strong>:  
  보호된 원격 서버는 MCP OAuth 권한 부여 사양을 따릅니다.
  대상 리소스에 대한 베어러 토큰을 검증하고,
  인증 (누가 호출하는지) 와 권한 부여 (무엇을 할 수 있는지).

3. **를 구분하세요**:  
  각 도구는 예상 유형과 제약 조건을 정의하며, 서버는 실행 전에
  인수를 검증해야 합니다. 스키마 검증만으로는 인젝션을 방지할 수 없습니다:
  매개변수화된 데이터베이스 쿼리, 안전한 하위 프로세스 API, 명시적인 경로
  경계를 구현에 사용하세요.

4. **속도 제한**:  
  악용을 방지하고 서버 리소스를 공정하게 사용하도록 MCP 서버는
  도구 호출 및 리소스 접근에 속도 제한을 구현할 수 있습니다. 속도 제한은
  사용자, 자격 증명, 작업별 또는 전체적으로 적용할 수 있습니다.

이러한 메커니즘을 결합함으로써 MCP는 언어 모델을 외부 도구 및 데이터 소스와 통합하기 위한 안전한 기반을 제공하며, 사용자와 개발자가 접근 및 사용을 세밀하게 제어할 수 있도록 합니다.

## 프로토콜 메시지 및 통신 흐름

MCP 통신은 구조화된 **JSON-RPC 2.0** 메시지를 사용하여 호스트, 클라이언트, 서버 간의 명확하고 안정적인 상호 작용을 지원합니다. 프로토콜은 다양한 작업 유형에 대한 구체적인 메시지 패턴을 정의합니다:

### 핵심 메시지 유형

#### 요청 메타데이터 및 검색

- **요청별 메타데이터**: 모든 `2026-07-28` 요청은 독립적으로 완결됩니다.
  프로토콜 버전과 클라이언트 기능은 `_meta` 에 필수입니다. 클라이언트
  신원 (`clientInfo`) 은 SHOULD 항목입니다. 이 과정의 예제에서는 관례적으로 이를 보내며
  이 없어도 요청을 허용합니다. 이 세 가지는 모두 클라이언트가 자체 선언한
  주장이지 인증이 아닙니다. 이를 근거로 요청을 승인하지 마세요.
  의 `identity-is-optional` 단계는
  [3.17 와이어 트랜스크립트](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  에서 이를 테스트합니다.
- **`server/discover` 요청**: 클라이언트가 필요로 할 때 지원되는 프로토콜 버전, 서버
  신원, 기능 및 확장 기능을 가져옵니다.
- **Streamable HTTP 헤더**: HTTP 요청에는 `MCP-Protocol-Version` 및
  `Mcp-Method`; `tools/call`, `resources/read`가 포함되며, `prompts/get` 도 포함합니다
  `Mcp-Name`. 이는 본문의 `name` 또는 리소스 `uri`와 일치합니다. 프로토콜 헤더는
  본문의 버전 메타데이터와 일치해야 합니다.

이전 프로토콜 버전의 `initialize`/`notifications/initialized` 핸드셰이크와 프로토콜 수준 세션 ID는
에 속하며 MCP의 일부가 아닙니다 `2026-07-28`.

#### 검색 메시지

- **`tools/list` 요청**: 서버에서 사용 가능한 도구를 검색합니다
- **`resources/list` 요청**: 사용 가능한 리소스를 나열합니다 (데이터 소스)
- **`prompts/list` 요청**: 사용 가능한 프롬프트 템플릿을 가져옵니다

#### 실행 메시지

- **`tools/call` 요청**: 제공된 매개변수로 특정 도구를 실행합니다
- **`resources/read` 요청**: 특정 리소스의 콘텐츠를 가져옵니다
- **`prompts/get` 요청**: 선택적 매개변수와 함께 프롬프트 템플릿을 가져옵니다

#### 클라이언트 측 입력 요청

- **`elicitation/create`**: 서버가 클라이언트를 통해 사용자 입력을 요청합니다
  클라이언트 요청을 처리하는 동안 인터페이스를 사용합니다.
- **`sampling/createMessage`**: LLM 완료를 요청하는 더 이상 사용되지 않는 서버 요청입니다.
- **`roots/list`**: 클라이언트 파일 시스템 루트를 요청하는 더 이상 사용되지 않는 서버 요청입니다.

에 따라 `2026-07-28`서버에서 클라이언트로 보내는 입력 요청은 지속적인 세션에 의존하지 않고 다중 왕복
`InputRequiredResult` 패턴을 사용합니다.

#### 알림 메시지

변경 알림에는 지원되는 `subscriptions/listen` 요청과
해당하는 명시적 구독 필터 및 확인 응답이 필요합니다. 알림은 연결된 모든 클라이언트에
브로드캐스트되지 않습니다:

- **`notifications/tools/list_changed`**: 서버가 도구 변경 사항을 클라이언트에 알립니다
- **`notifications/resources/list_changed`**: 서버가 리소스 변경 사항을 클라이언트에 알립니다  
- **`notifications/prompts/list_changed`**: 서버가 프롬프트 변경 사항을 클라이언트에 알립니다

요청 범위의 `notifications/progress` 에는 클라이언트가 제공하는 진행 토큰이 필요하며
변경 구독 스트림이 아니라 원래 요청과 연결된 상태로 유지됩니다.
캐시 가능한 검색, 목록 및 리소스 읽기 결과가 완료되면
이 필요합니다 `ttlMs` 및 `cacheScope`를 적용하세요. 공지된
최신성 기준을 따르고, 비공개 캐시는 사용자만이 아니라 권한 부여 맥락별로 분리하세요. MRTR 중간 결과나 다음을 포함한 재시도 결과는 캐시하지 마세요
또는
`inputResponses` 을 포함하는 결과 `requestState`. 참조:
[구독](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
및 [캐싱](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### 메시지 구조

모든 MCP 메시지는 다음 항목을 포함하는 JSON-RPC 2.0 형식을 따릅니다:

- **요청 메시지**: 포함 `id` 및 `method`최신 MCP 요청에는 다음도 필요합니다 `params._meta`기본 JSON-RPC에서는 `params` 선택 사항이지만
- **응답 메시지**: 포함 `id` 및 `result` 또는 `error`  
- **알림 메시지**: 포함 `method` 및 선택적 `params` (없음 `id` 응답이 예상됨)

성공한 결과 객체에도 다음이 필요합니다 `resultType`: `"complete"` 최종
결과의 경우, 또는 `"input_required"` MRTR 중간 결과의 경우. 누락된
`resultType` 을 `"complete"` 이전 프로토콜 버전의 서버에서만 허용되는 것으로 간주하세요
개정 버전; 2026-07-28 서버는 반드시 이를 보내야 합니다. 클라이언트는
`resultType` 인식하지 못하는 값을 유효하지 않은 것으로 간주해야 합니다. 프로토콜 오류는
JSON-RPC를 사용합니다 `error`도구 실행 실패는 대신 완료된
도구 결과에 포함될 수 있습니다 `isError: true`. 어느 쪽도 성공적인 출력으로 취급하지 마세요.

이러한 구조화된 통신은 실시간 업데이트, 도구 연결, 견고한 오류 처리와 같은 고급 시나리오를 지원하는 안정적이고 추적 가능하며 확장 가능한 상호 작용을 보장합니다.

### Tasks 확장

MCP에서 `2026-07-28`Tasks는 실험적 핵심 기능이 아니라 공식 확장입니다.
이는 새롭게 설계된 `tasks/get`, `tasks/update`를 사용하며
`tasks/cancel` 수명 주기를 따릅니다. `tasks/list` 은 제거되었습니다. 실험적
`2025-11-25` Tasks API는 이 확장과 하위 호환되지 않습니다. 참조:
[MCP의 변경 사항: 2026-07-28 사양](./mcp-2026-07-28.md).

**Tasks는** 지연된 결과 검색을 위한 내구성 있는 실행 래퍼와
상태 추적을 제공합니다:

- **장기 실행 작업**: 비용이 큰 계산, 워크플로 자동화, 일괄 처리를 추적합니다
- **지연된 결과**: 작업 상태를 폴링하고 작업이 완료되면 결과를 가져옵니다
- **상태 추적**: 정의된 수명 주기 상태를 통해 작업 진행 상황을 모니터링합니다
- **다단계 작업**: 여러 상호 작용에 걸친 복잡한 워크플로를 지원합니다

Tasks는 즉시 완료할 수 없는 작업에 비동기 실행 패턴을 지원하기 위해 표준 MCP 요청을 래핑합니다.

## 핵심 요점

- <strong>아키텍처</strong>: MCP는 호스트가 서버에 대한 여러 클라이언트 연결을 관리하는 클라이언트-서버 아키텍처를 사용합니다
- <strong>참여자</strong>: 생태계에는 호스트가 포함됩니다 (AI 애플리케이션)과 클라이언트가 (프로토콜 커넥터)및 서버가 포함됩니다 (기능 제공자)
- **전송 메커니즘**: 통신은 stdio (로컬) 및 Streamable
  HTTP (원격); `2026-07-28` 독립 실행형 GET 이벤트 스트림을 제거합니다
- **핵심 프리미티브**: 서버는 도구를 제공합니다 (실행 가능한 함수), 리소스 (데이터 소스)및 프롬프트 (템플릿)
- **클라이언트 프리미티브**: Elicitation은 사용자 입력을 지원하며, Sampling 및
  Roots는 더 이상 사용되지 않는 호환성 기능으로만 유지됩니다
- **확장 기능**: 공식 Tasks 확장은 내구성 있는 실행
  래퍼를 통해 장기 실행 작업을 지원합니다
- **프로토콜 기반**: 날짜 기반 버전 관리를 사용하는 JSON-RPC 2.0 기반
  (현재: `2026-07-28`)
- **실시간 기능**: 선택적 변경 구독 및 요청 범위의 진행 알림을 지원합니다
- **보안 우선**: 명시적인 사용자 동의, 데이터 프라이버시 보호, 안전한 전송은 핵심 요구 사항입니다

## 연습 문제

아무것도 설치하지 않고 연습해 보세요:

1. 사용자가 어시스턴트에게 2와 3을 더해 달라고 요청합니다. 이 시나리오에서 호스트, 클라이언트, 서버,
   도구, 입력, 결과를 식별하세요.
2. 중요한 도구를 호출하기 전에 호스트가 취해야 할 조치를 하나 말해 보세요.
3. 여러분의 분야에서 유용한 도구를 설계해 보세요. 도구 이름, 입력 매개변수,
   예상 출력, 모델이 이를 제안할 수 있는 상황을 작성하세요.

**답안 확인:** 어시스턴트 애플리케이션은 호스트이고, 그 MCP 구성 요소는
클라이언트이며 계산기 프로그램은 서버입니다. 서버의 `add` 도구는
를 받아 `2` 와 `3` 을 반환합니다 `5`. 호스트는 작업을 보여 주고, 민감하거나 중대한 작업이라면 확인을 요청해야 합니다.
서버도 여전히 요청을 승인해야 합니다.
여러분이 만든 도구의 답은 다양할 수 있습니다.

---

## 다음 단계

계속해서 [2026-07-28 개정판](./mcp-2026-07-28.md) 을 살펴보며
현재 요청 모델을 이해하고 이전 예제를 알아보세요. 그런 다음
[첫 번째 서버](../03-GettingStarted/01-first-server/README.md)를 만드세요. 이어서
[보안 학습](../02-Security/README.md) 을 진행한 뒤 입문 실습
과정을 마무리하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->