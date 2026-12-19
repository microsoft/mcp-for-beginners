# MCP 용어집

용어가 낯설다면 이 용어집을 참고한 다음
[학습 가이드](../study_guide.md) 또는 [소개](./README.md).
여기서 설명하는 정의는 MCP에 관한 것이며 특정 호스트 애플리케이션의 인터페이스에 국한되지 않습니다.
마지막 세 항목은 Microsoft Foundry 제품과 강의 패턴을 설명합니다.

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
아래 프로토콜 참조 자료는 2026년 12월 3일에 확인했습니다.

## 용어 찾기

[MCP](#model-context-protocol-mcp), [호스트](#host), [클라이언트](#client),
[서버](#server), [LLM](#large-language-model-llm), [에이전트](#agent),
[도구](#tool), [리소스](#resource), [프롬프트](#prompt),
[컨텍스트](#context), [전송 방식](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [스키마](#schema), [SDK](#software-development-kit-sdk),
[검색](#discovery), [기능](#capability),
[요청 메타데이터](#request-metadata), [결과 유형](#result-type),
[무상태](#stateless), [정보 요청](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [확장](#extension),
[태스크](#task), [인증](#authentication),
[권한 부여](#authorization), [OAuth](#oauth), [토큰](#access-token),
[범위](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[프롬프트 인젝션](#prompt-injection), [도구 주석](#tool-annotation),
[페이지 매김](#pagination), [RAG](#retrieval-augmented-generation-rag),
[임베딩](#embedding), [루트](#roots), [샘플링](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[MCP 브리지](#mcp-bridge)

## Model Context Protocol (MCP)

다음 사이에서 컨텍스트를 교환하고 기능을 호출하기 위한 개방형 프로토콜입니다.
애플리케이션과 서버 간의 프로토콜입니다. MCP는 클라이언트와/서버 간의 경계를 표준화할 뿐, 모델을 호출하는 데 사용하는
API를 표준화하지는 않습니다. 먼저 [소개](./README.md).

## 호스트

사용자 인터페이스, 모델 액세스, 권한 및 MCP 클라이언트를 조정하는 애플리케이션입니다.
예를 들어 편집기가 호스트일 수 있습니다. 호스트는 모델이 제안한 도구 호출을
보낼지 결정합니다. 모델 자체는 MCP 클라이언트가 아닙니다.

## 클라이언트

호스트가 MCP 서버 하나와 통신하기 위해 생성하는 프로토콜 구성 요소입니다.
호스트는 여러 클라이언트를 관리할 수 있으며 각 클라이언트는 서로 다른 서버와 연결됩니다.
차이점은 [핵심 개념](../01-CoreConcepts/README.md).

## 서버

도구, 리소스, 프롬프트와 같은 MCP 기능을 제공하는 로컬 프로세스 또는 원격 서비스입니다.
계산기 서버는 `add` LLM을 실행하지 않고도
도구를 제공할 수 있습니다. 다음을 사용해 보세요. [첫 번째 서버](../03-GettingStarted/01-first-server/README.md).

## 대규모 언어 모델 (LLM)

언어를 처리하고 생성하는 모델입니다. 애플리케이션은 LLM에 도구 설명을 제공하고
호출을 제안하도록 요청할 수 있습니다. 하지만 실행 여부와 어떤 결과를 모델과 공유할지는
여전히 애플리케이션이 제어합니다.

## 에이전트

목표 달성을 위한 행동을 선택하는 데 모델을 활용하는 애플리케이션 워크플로입니다.
에이전트는 MCP 도구를 사용할 수 있지만, MCP는 에이전트의 계획 수립 과정을 정의하거나
에이전트에 자동으로 행동 권한을 부여하지 않습니다.

## 도구

클라이언트가 구조화된 인수와 함께 호출할 수 있는 이름이 지정된 작업입니다. 예를 들면
`add(a, b)` 또는 문서 검색이 있습니다. 도구는 부작용을 일으킬 수 있습니다. 입력 스키마는
유효한 인수를 설명하지만, 해당 인수로 작업을 실행할 권한을 부여하지는 않습니다.

## 리소스

문서나 데이터베이스 스키마처럼 서버가 URI를 통해 제공하는 데이터입니다.
리소스 템플릿은 매개변수가 포함된 URI 집합을 설명합니다. 리소스 URI를 안다고 해서
그 콘텐츠에 액세스할 수 있는 것은 아닙니다.

## 프롬프트

일반적인 AI 사용에서 모델에 제공하는 입력 또는 지시입니다. 반면 **MCP 프롬프트**
는 클라이언트가 가져올 수 있도록 서버가 제공하는 재사용 가능한 메시지 템플릿이며,
인수를 선택적으로 사용할 수 있습니다. 프롬프트를 가져온다고 해서 모델이 자동으로 호출되는 것은 아닙니다.
비교해 보세요: [도구, 리소스, 프롬프트](../04-PracticalImplementation/README.md).

## 컨텍스트

문서 발췌문이나 도구 결과처럼 모델 또는 애플리케이션이 작업을 수행하도록 돕기 위해
제공하는 정보입니다. 컨텍스트를 자동으로 신뢰할 수 있는 것은 아니며
권한보다 우선하지도 않습니다. 다음에서 알아보세요:
[명시적 컨텍스트](../05-AdvancedTopics/mcp-root-contexts/README.md).

## 전송 방식

프로토콜 메시지를 전달하는 메커니즘입니다. MCP는 stdio와 Streamable
HTTP 바인딩을 정의하며, 둘 다 동일한 핵심 메시지 의미를 전달합니다. 공식
[전송 방식 개요](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

클라이언트가 실행한 하위 프로세스와 메시지를 주고받는 데 사용되는 표준 입력 및 표준 출력입니다.
진단 로그는 표준 오류로 보내야 합니다 (`stderr`),
프로토콜의 표준 출력이 아니라 (`stdout`). 다음을 사용해 보세요:
[stdio 강의](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

MCP의 표준 HTTP 전송 방식입니다. 각 메시지는 MCP 엔드포인트로 보내는 HTTP POST이며,
응답은 JSON 또는 요청 범위에 한정된 SSE 스트림일 수 있습니다. MCP 프로토콜 세션은
필요하지 않습니다. 다음을 사용해 보세요:
[HTTP 스트리밍](../03-GettingStarted/06-http-streaming/README.md).

## 서버 전송 이벤트 (SSE)

서버에서 이벤트를 스트리밍하는 HTTP 응답 형식입니다. Streamable HTTP는
SSE 프레이밍을 사용할 수 있지만, 이는 지원 중단된 HTTP+SSE 전송 방식과 다릅니다.
SSE 응답이라고 해서 모델이 생성한 텍스트를 스트리밍하고 있다는 뜻은 아닙니다.

## JSON-RPC

요청, 응답, 오류, 알림을 위한 구조화된 메시지 형식입니다.
MCP는 JSON-RPC 2.0을 사용합니다. 요청에는 응답을 연결할 수 있도록 ID가 포함되지만,
알림은 응답을 요청하지 않습니다.

## 스키마

데이터 구조를 기계가 읽을 수 있도록 설명한 것입니다. 도구 입력 스키마는
JSON Schema를 사용해 필수 속성이나 숫자 유형 같은 인수를 설명합니다.
유효성 검사는 형식을 확인할 뿐, 작업에 대한 권한을 확인하지는 않습니다.

## 소프트웨어 개발 키트 (SDK)

특정 프로그래밍 언어로 클라이언트 또는 서버를 구현하기 위한 라이브러리와 지원 도구입니다.
SDK 패키지 버전과 MCP 사양 개정 버전은
서로 다른 식별자입니다. 샘플의 종속성과 지원되는 프로토콜
개정 버전을 각각 확인하세요. 자세한 내용은 [시작하기](../03-GettingStarted/README.md).

## 검색

서버가 알리는 버전과 기능을 확인하는 것입니다.
`server/discover`입니다. 검색은 인증이 아니며, 지원한다고 알린 기능을 사용해도 된다는
권한을 의미하지 않습니다. 자세한 내용은
[서버 검색](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## 기능

클라이언트 또는 서버가 어떤 기능을 지원하는지 나타내는 선언입니다. 클라이언트는 각 요청에
자신의 기능을 포함하며, 서버는 검색을 통해 지원 기능을 알립니다.
선택적 기능을 사용하려면 양쪽 모두에서 해당 기능을 지원해야 합니다.
공식 [아키텍처](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## 요청 메타데이터

요청에 포함되는 프로토콜 정보로, 요청의 `_meta` 필드에는
버전과 클라이언트 기능이 포함됩니다. Streamable HTTP는 선택된 필드를
헤더에도 반영합니다. 메타데이터는 호출자의 신원을 증명하지 않습니다.

## 결과 유형

성공한 프로토콜 결과의 종류를 나타내는 `resultType` 필드입니다.
예를 들어 `complete` 또는 `input_required`입니다. JSON-RPC 오류는 별도의 오류
응답이며 성공한 결과가 아닙니다. 자세한 내용은
[프로토콜 기능 강의](../05-AdvancedTopics/mcp-protocol-features/README.md).

## 무상태

각 프로토콜 요청이 앞선 초기화 핸드셰이크나 프로토콜 세션에 의존하지 않고
자체적으로 완결되는 방식입니다. 애플리케이션은 권한이 부여된 핸들과 같은 방식으로
상태를 명시적으로 관리할 수 있습니다. 무상태라고 해서 모든 작업을 반복할 수 있거나
안전하게 재시도할 수 있다는 뜻은 아닙니다.

## 정보 요청

서버가 응답의 일부로 사용자에게 추가 정보를 요청하는 방식입니다.
호스트가 요청을 표시하고 승인된 입력을 수집합니다. 현재
프로토콜에서는 이때 원치 않는 서버 콜백이 아니라 MRTR 패턴을 사용합니다.

## 여러 왕복 요청 (MRTR)

서버가 `input_required`를 반환하고 클라이언트가
요청된 입력을 받은 후, 입력 응답과 불투명한 요청 상태를 포함해 작업을
다시 시도하는 패턴입니다. 새 요청에도 여전히 권한 부여가 필요합니다.
공식 [MRTR 정의](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## 확장

명시적인 기능 지원이 필요한 MCP의 선택적 추가 기능입니다.
모든 호스트나 서버에서 확장을 자동으로 사용할 수 있는 것은 아닙니다.
태스크와 MCP Apps 등이 그 예입니다. 자세한 내용은
[사양 개요](https://modelcontextprotocol.io/specification/2026-07-28).

## 태스크

선택적 Tasks 확장에서 장시간 실행되는 작업을 나타내는 핸들입니다. 클라이언트는 이
핸들을 사용해 진행 상황을 확인하고 결과를 가져올 수 있습니다.
일반적인 도구 호출이나 교육 과정의 연습 문제와는 다릅니다.
확장을 사용하기 전에 [핵심 개념](../01-CoreConcepts/README.md) 을 읽어 보세요.

## 인증

요청을 보내는 주체가 누구인지 또는 무엇인지 확인하는 과정입니다. 예를 들어 자격 증명을 검증하면
호출자의 신원을 확인할 수 있습니다. 이는 해당 신원이 어떤
특정 작업을 수행할 수 있는지 결정하는 것과 다릅니다.

## 권한 부여

인증된 호출자가 무엇에 액세스하거나 어떤 작업을 수행할 수 있는지 결정하는 것입니다. 연결 시점에만 적용하지 말고
각 작업과 요청된 리소스에 적용하세요.
먼저 살펴보세요: [MCP 보안](../02-Security/README.md).

## OAuth

액세스 토큰을 사용해 위임된 액세스를 제공하는 프레임워크입니다. MCP의 HTTP
권한 부여 흐름에서 MCP 서버는 보호된 리소스 서버이고, MCP
클라이언트는 권한 부여 서버에서 토큰을 가져옵니다. OAuth만으로는 사용자가
로그인할 수 없으며, OpenID Connect가 신원 계층을 추가합니다.
자세한 내용: [MCP 권한 부여](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
및 [OAuth 연습](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## 액세스 토큰

보호된 서비스에 제시하는 자격 증명입니다. 서버는 발급자, 대상, 만료 시각 및 해당되는
권한을 포함해 토큰을 검증해야 합니다. 토큰을 기록하지 말고, 한 서비스용 토큰을
편법으로 다른 서비스에 전달하지 마세요.
다른 서비스로 전달하지 마세요.

## 범위

권한 부여 과정에서 요청되거나 부여되는 명명된 권한입니다.
범위는 액세스를 제한하지만, 특정 데이터나 작업에 대한 확인을
대신하지는 않습니다. 필요한 권한만 요청하세요.

## 코드 교환용 증명 키 (PKCE)

권한 부여 코드 교환을 클라이언트가 생성한 코드 검증자라는 비밀 값에
연결하는 OAuth 보호 기능입니다. 권한 부여 요청에는
파생된 챌린지가 포함되고, 토큰 요청에서는 검증자를 알고 있음을 증명합니다.
MCP 권한 부여는 S256 챌린지 방식을 사용합니다.

## JSON 웹 토큰 (JWT)

클레임을 표현하는 형식으로, 액세스 토큰에 자주 사용됩니다. 서명된 JWT라도
디코딩할 수 있다는 이유만으로 신뢰할 수는 없습니다. 수락하기 전에 서명, 발급자,
대상, 만료 시각 및 해당 권한을 확인해야 합니다.
자세한 내용: [간단한 인증](../03-GettingStarted/11-simple-auth/README.md).

## 클라이언트 ID 메타데이터 문서 (CIMD)

클라이언트 ID로 HTTPS URL을 사용해 가져오는 OAuth 클라이언트 메타데이터 문서입니다.
권한 부여 서버는 문서와 등록된 리디렉션
위치를 검증합니다. 이 문서는 클라이언트를 설명할 뿐 데이터 액세스 권한을 부여하지 않습니다.
자세한 내용: [MCP 권한 부여](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 동적 클라이언트 등록 (DCR)

클라이언트를 프로그래밍 방식으로 등록하는 OAuth 메커니즘입니다. MCP 2026-07-28에서는 DCR이 지원 중단되었으며,
새 통합에서는 적절한 경우 클라이언트 ID 메타데이터 문서나
사전 등록을 사용해야 합니다.
[비교 샘플](../02-Security/samples/cimd-dcr-auth/README.md)
은 새 작업의 기본 방식이 아니라 학습을 위해 레거시 경로를 유지합니다.

## 프롬프트 인젝션

모델이나 애플리케이션이 의도된 지시에서 벗어나도록 유도하는 신뢰할 수 없는 콘텐츠입니다.
가져온 페이지나 도구 결과에 이러한 콘텐츠가 들어 있을 수 있습니다.
외부 텍스트는 데이터로 취급하고, 모델 외부에서 권한을 적용하세요.
다음에서 알아보세요: [보안 제어](../02-Security/mcp-security-controls.md).

## 도구 주석

도구에 관한 메타데이터 힌트입니다. 예를 들면 `readOnlyHint`, `destructiveHint`, 또는
`idempotentHint`입니다. 힌트는 클라이언트가 호출을 설명하거나 처리하는 데 도움이 되지만,
보안을 강제하거나 도구가 안전하다는 것을 증명하지는 않습니다.

## 페이지 매김

커서와 함께 목록의 일부를 반환해 다음 페이지를 가져올 수 있도록 하는 방식입니다.
응답 크기를 제한하고 클라이언트가 나머지 항목을 의도적으로 가져오도록 합니다.
사용해 보기 [페이지네이션](../04-PracticalImplementation/pagination/README.md).

## 검색 증강 생성 (RAG)

답변을 생성하기 전에 관련 정보를 검색해
모델에 제공하는 애플리케이션 패턴입니다. MCP는 검색 도구나 데이터를 노출할 수 있지만,
RAG 파이프라인의 품질을 정의하거나 보장하지는 않습니다.
살펴보세요 [데이터베이스 및 RAG 실습](../11-MCPServerHandsOnLabs/README.md).

## 임베딩

유사도 검색과 같은 작업에 사용되는 콘텐츠의 수치 표현입니다.
유사도가 정확성이나 결과에 대한 접근 권한을 증명하지는 않습니다.
사용해 보기 [시맨틱 검색](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

관련 파일 시스템 위치를 설명하는 데 사용되던, 더 이상 사용되지 않는 MCP 기능입니다.
Roots는 정보 제공용일 뿐, 접근 제어 경계가 아니었습니다. 새로 작업할 때는
승인된 경로를 도구 인수, 리소스 URI 또는 서버 구성으로 전달하고,
접근 권한은 별도로 적용하세요.

## 샘플링

서버가 클라이언트에 모델 생성을 요청할 수 있도록 했던, 더 이상 사용되지 않는 MCP 기능입니다.
일반적인 모델 생성이 더 이상 사용되지 않는다는 뜻은 아닙니다.
새로운 서버 측 통합에는 명시적으로 승인된 모델 제공업체
API를 사용하세요. 자세한 내용은 [직접 제공업체를 통한 생성](../05-AdvancedTopics/mcp-sampling/README.md).
공식 [사용 중단 레지스트리에서는](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
사용 중단된 기능과 제거된 기능을 구분합니다.

## Foundry Toolkit

Visual Studio Code용 Microsoft Foundry Toolkit은 편집기에서 에이전트,
모델 및 MCP 서버를 빌드하고 테스트하기 위한 확장 프로그램입니다. 이는
개발 도구이지 MCP 엔드포인트는 아니지만, 시작 코드의 뼈대를 생성할 수 있습니다.
용 [Foundry Toolbox](#foundry-toolbox)도구를 위한 것입니다. 이는 [MCP 브리지가 아닙니다](#mcp-bridge).
사용해 보세요: [Foundry Toolkit 강의](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
또는 다음을 읽어 보세요: [Learn 개요](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Microsoft Foundry 프로젝트의 관리형 MCP 엔드포인트입니다. 에이전트에 MCP 서버,
OpenAPI, A2A 및 웹 검색과 같은 여러 도구를 위한 단일 엔드포인트를 제공하며,
Azure의 (유료 리소스가 필요합니다). 도구가 다음과 같이 표시되어도 `require_approval=always`
차단되는 것은 아니므로 `tools/call`에이전트 코드에서 먼저 사용자에게 확인해야 합니다.
MCP 2026-07-28과의 호환성은 테스트되지 않았습니다
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
비교해 보세요: [Foundry Toolkit](#foundry-toolkit) 및 [MCP 브리지](#mcp-bridge), 또는
다음을 읽어 보세요: [Toolbox 개요](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP 브리지

이 과정에서는 MCP 서버의 도구를 Foundry 에이전트에 함수 도구로 제공하는 호스트 코드를 다룹니다.
호스트는 허용 목록을 확인하고, 각 호출에 대한 승인을 요청한 다음,
MCP 클라이언트로 실행하고 결과를 반환합니다. 이는 과정에서 사용하는 패턴이지
Microsoft 제품이 아니며, 다음과도 다릅니다:
[Foundry Toolbox](#foundry-toolbox) 및 [Foundry Toolkit](#foundry-toolkit).
참고: [5.13강](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
및 [Foundry 함수 호출](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## 계속 학습하기

다음으로 돌아가기: [5단계 학습 경로](../study_guide.md#five-stage-learning-path)
또는 [핵심 개념](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->