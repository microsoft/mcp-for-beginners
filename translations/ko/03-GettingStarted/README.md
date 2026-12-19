# 시작하기

이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![첫 번째 MCP 서버 만들기](../../../translated_images/ko/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(위 이미지를 클릭하면 이 강의의 동영상을 볼 수 있습니다)_

## 학습 경로

먼저 [핵심 개념](../01-CoreConcepts/README.md)을 완료한 다음 다음
강의를 순서대로 진행하세요. <strong>서버</strong> 는 도구나 데이터를 제공하고, <strong>클라이언트</strong> 는 서버에 연결합니다.
대규모 언어 모델 (LLM) 은 첫 두 강의에서는 선택 사항입니다.
stdio는 표준 입력 및 출력을 뜻합니다. 호스트가 로컬 서버 프로세스와
메시지를 주고받을 때 사용하는 스트림입니다.

1. [첫 번째 서버 만들기](01-first-server/README.md).
2. [클라이언트 만들기](02-client/README.md).
3. [클라이언트에 LLM 추가하기](03-llm-client/README.md).
4. [Visual Studio Code에서 서버 사용하기](04-vscode/README.md).
5. [로컬 stdio 전송 사용하기](05-stdio-server/README.md).
6. [Streamable HTTP 사용하기](06-http-streaming/README.md).
7. [서버 검사 및 디버깅하기](13-mcp-inspector/README.md).

그다음에는 [MCP 보안](../02-Security/README.md)을 학습한 다음
[간단한 인증](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md)및
[Microsoft Entra 보안](../05-AdvancedTopics/mcp-security-entra/README.md).
으로 돌아와 [테스트](08-testing/README.md) 및
[배포](09-deployment/README.md)를 진행하고, 이어서
[실제 구현](../04-PracticalImplementation/README.md).

### 선택 학습 경로

다음 항목을 살펴보세요. [Microsoft Foundry Toolkit](07-aitk/README.md) 또는
[다른 MCP 호스트](12-mcp-hosts/README.md) 는 로컬 서버를 실행할 수 있게 된 후 사용하세요.
핵심 학습 과정을 마친 뒤 다음을 시도해 보세요. [고급 서버 사용](10-advanced/README.md),
[상태 비저장 요청과 명시적 핸들](17-stateless-core/README.md),
[여러 번 왕복하는 사용자 입력](18-multi-round-trip/README.md) (다음을 포함합니다.
URL 모드: 자격 증명을 노출하지 않고 브라우저에서 요청하기),
[구독 및 변경 이벤트](19-subscriptions/README.md),
[11월 피어를 마이그레이션하고 어떤 프로토콜이 실행되었는지 확인하기](20-migrate-legacy-peer/README.md)또는
[MCP 앱](15-mcp-apps/README.md)을 살펴보세요. 이 내용은 초급자 학습 경로를 넘어섭니다.

독립형 Sampling 데모는 제거되었습니다. 다음을 참고하세요.
[강의 3.14가 이동한 곳](14-sampling/README.md): 3.18에서 사용자에게 요청하거나
5.6에서 모델을 직접 호출하세요.

**선택 사항 – 클라우드 필요:** [Foundry Toolbox란 무엇인가요?](16-foundry-toolbox/README.md)
에는 Microsoft Foundry 도구 상자에 포함된 도구가 나열되어 있습니다. Azure (유료 리소스)
가 필요하며 무료 초급자 학습 과정에는 포함되지 않습니다.

모델 컨텍스트 프로토콜 (MCP) 은 애플리케이션이 LLM에 컨텍스트를 제공하는 방식을 표준화하는 개방형 프로토콜입니다. MCP를 AI 애플리케이션용 USB-C 포트라고 생각해 보세요. AI 모델을 다양한 데이터 소스 및 도구에 연결하는 표준화된 방법을 제공합니다.

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다.

- C에서 MCP 개발 환경 설정#, Java, Python, TypeScript 및 JavaScript
- 사용자 지정 기능을 갖춘 기본 MCP 서버 구축 및 배포 (리소스, 프롬프트 및 도구)
- MCP 서버에 연결하는 호스트 애플리케이션 만들기
- MCP 구현 테스트 및 디버깅
- 일반적인 설정 문제와 해결 방법 이해
- MCP 구현을 널리 사용되는 LLM 서비스에 연결

## MCP 환경 설정

MCP 작업을 시작하기 전에 개발 환경을 준비하고 기본 워크플로를 이해하는 것이 중요합니다. 이 섹션에서는 MCP를 원활하게 시작할 수 있도록 초기 설정 단계를 안내합니다.

### 사전 준비 사항

MCP 개발을 시작하기 전에 다음을 준비하세요.

- **개발 환경**: 선택한 언어에 맞는 환경 (C#, Java, Python, TypeScript 또는 JavaScript)
- **IDE/편집기**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm 또는 최신 코드 편집기
- **패키지 관리자**: NuGet, Maven/Gradle, pip 또는 npm/yarn
- **API 키**: 외부 AI 서비스를 호출하는 예제에만 필요합니다. 첫 번째
  로컬 서버와 클라이언트에는 필요하지 않습니다. 키를 소스 제어에 포함하지 마세요.


### 공식 SDK

다음 장에서는 Python, TypeScript,
Java 및 .NET으로 만든 솔루션을 살펴봅니다. 공식 SDK는 다음과 같습니다.

MCP용 SDK 지원 `2026-07-28` 은 언어별로 별도로 제공되고 있습니다.
예제를 실행하기 전에 패키지 버전과 SDK 릴리스 노트에서
지원되는 프로토콜 개정판을 확인하세요. 자세한 내용은
[공식 SDK 목록](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoft와 협력하여 유지 관리
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Spring AI와 협력하여 유지 관리
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - 공식 TypeScript 구현
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - 공식 Python 구현 (`MCPServer`, SDK 2.x 이전에는 `FastMCP` 라고 불렸습니다)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - 공식 Kotlin 구현
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Loopwork AI와 협력하여 유지 관리
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - 공식 Rust 구현
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) - 공식 Go 구현

## 이해도 확인

1. MCP 클라이언트와 MCP 서버의 차이는 무엇인가요?
2. 로컬 서버를 하위 프로세스로 시작하는 전송 방식은 무엇인가요?
3. 서버를 다른 사용자에게 공개하기 전에 무엇을 학습해야 하나요?

MCP 클라이언트는 도구와 같은 기능을 제공하는 서버에 연결합니다.
stdio 전송은 로컬 하위 프로세스를 사용합니다. 서버를
다른 사람이 사용할 수 있도록 공개하기 전에 보안 단계를 학습하세요.

## 핵심 요점

- 언어별 SDK를 사용하면 MCP 개발 환경을 간단히 설정할 수 있습니다.
- MCP 서버를 구축하려면 명확한 스키마를 갖춘 도구를 만들고 등록해야 합니다.
- MCP 클라이언트는 서버 및 모델에 연결하여 확장된 기능을 활용합니다.
- 안정적인 MCP 구현을 위해서는 테스트와 디버깅이 필수입니다.
- 배포 옵션은 로컬 개발부터 클라우드 기반 솔루션까지 다양합니다.

## 실습하기

이 섹션의 모든 장에서 살펴볼 연습을 보완하는 샘플 모음을 마련했습니다. 또한 각 장에는 자체 연습 및 과제도 있습니다.

- [Java 계산기](./samples/java/calculator/README.md)
- [.NET 계산기](./samples/csharp/README.md)
- [JavaScript 계산기](./samples/javascript/README.md)
- [TypeScript 계산기](./samples/typescript/README.md)
- [Python 계산기](./samples/python/README.md)

## 추가 자료

- [Azure에서 Model Context Protocol을 사용하여 에이전트 만들기](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## 다음 단계

첫 번째 강의부터 시작하세요. [첫 번째 MCP 서버 만들기](01-first-server/README.md)

Inspector를 마친 뒤에는
[학습 경로](#your-learning-path) 의 보안 및 테스트 단계를 진행한 다음 모듈 4를 계속하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->