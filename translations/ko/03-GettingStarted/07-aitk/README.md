# Visual Studio Code용 Microsoft Foundry Toolkit으로 서버 사용하기

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 초급; 선택 사항. **예상 소요 시간:** 45~90분(
설정 시간 제외). **선행 조건:** [첫 번째 서버](../01-first-server/README.md).

**선택 경로:** 부터 [첫 번째 서버](../01-first-server/README.md);
그런 다음 [학습 경로](../README.md#your-learning-path).

AI 에이전트를 만들 때는 똑똑한 응답을 생성하는 것만이 전부가 아닙니다. 에이전트가 실제 작업을 수행할 수 있도록 하는 것도 중요합니다. 바로 이때 모델 컨텍스트 프로토콜 (MCP) 가 등장합니다. MCP를 사용하면 에이전트가 일관된 방식으로 외부 도구와 서비스에 쉽게 접근할 수 있습니다. 에이전트를 도구 상자에 연결해 <em>실제로</em> 사용할 수 있게 하는 것이라고 생각해 보세요.
이는 비유일 뿐 Microsoft Foundry Toolbox 제품을 뜻하는 것은 아닙니다. 자세한 내용은
[Toolkit과 Toolbox, 브리지 비교](#toolkit-vs-toolbox-vs-bridge).

에이전트를 계산기 MCP 서버에 연결한다고 가정해 보겠습니다. 그러면 “47 곱하기 89는 얼마야?”와 같은 프롬프트만 받아도 에이전트가 수학 연산을 수행할 수 있습니다. 로직을 하드코딩하거나 사용자 지정 API를 만들 필요가 없습니다.

## 개요

이 강의에서는
[Visual Studio Code용 Microsoft Foundry Toolkit](https://aka.ms/AIToolkit),
을 사용해 계산기 MCP 서버를 에이전트에 연결하고, 자연어로 수학 연산을 수행하도록 만드는 방법을 다룹니다.

Microsoft Foundry Toolkit은 로컬 및 클라우드 호스팅 모델을 사용하는 생성형
AI 애플리케이션의 개발과 테스트를 간소화합니다.

<em>참고</em>: 현재 Toolkit은 Python 및 TypeScript MCP 템플릿을 지원합니다.

## Toolkit과 Toolbox, 브리지 비교

이름은 비슷하지만 각각 다른 의미입니다
([용어집](../../00-Introduction/glossary.md#foundry-toolkit)).

| 이름 | 정의 | 사용 시기 | 자세히 알아보기 |
| --- | --- | --- | --- |
| **Foundry Toolkit** | 이 강의에서 사용하는 VS Code 확장 | 편집기에서 에이전트와 MCP 서버를 개발할 때 | [Toolkit 개요](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | MCP 서버, OpenAPI, A2A, 웹 검색 등 다양한 도구를 위한 Foundry 프로젝트의 관리형 MCP 엔드포인트 | 여러 에이전트에 하나의 관리형 엔드포인트가 필요할 때; Azure 필요 (유료 리소스) | [Toolbox 개요](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP 브리지** | 호스트 코드가 MCP 도구를 함수 도구로 Foundry 에이전트에 제공하는 강의의 패턴 | 각 호출을 코드에서 승인하고 실행하려는 경우 | [강의 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) 및 [함수 호출](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit은 Toolbox용 시작 코드를 스캐폴딩할 수 있습니다. Toolbox 도구가 다음과 같이 표시되면
`require_approval=always` 차단하지 않음 `tools/call`, 에이전트 코드에서 반드시
[사용자에게 먼저 물어봐야 합니다](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **프로토콜 참고:** MCP 2026-07-28과 Toolbox의 호환성은
> 테스트되지 않았습니다. 이 강의는 호환성에 대해 어떠한 주장도 하지 않습니다. 진행 상황은
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다.

- Microsoft Foundry Toolkit으로 MCP 서버를 사용합니다.
- MCP 서버가 제공하는 도구를 검색하고 사용할 수 있도록 에이전트 구성을 설정합니다.
- 자연어를 통해 MCP 도구를 사용합니다.

## 접근 방법

높은 수준에서 다음과 같은 순서로 진행합니다.

- 에이전트를 만들고 시스템 프롬프트를 정의합니다.
- 계산기 도구가 포함된 MCP 서버를 만듭니다.
- 에이전트 빌더를 MCP 서버에 연결합니다.
- 자연어로 에이전트의 도구 호출을 테스트합니다.

좋습니다. 이제 흐름을 이해했으니, MCP를 통해 외부 도구를 활용하도록 AI 에이전트를 구성해 기능을 향상해 보겠습니다.!

## 필수 조건

- [Visual Studio Code](https://code.visualstudio.com/)
- [Visual Studio Code용 Microsoft Foundry Toolkit](https://aka.ms/AIToolkit)
- Python 3.13.17 및 모델 배포가 포함된 Microsoft Foundry 프로젝트. 모델 요청에는 요금이 부과될 수 있습니다.
  모델 요청에는 요금이 부과될 수 있습니다.

## 실습: 서버 사용하기

이 실습에서는
Visual Studio Code에서 Microsoft Foundry Toolkit을 사용해 MCP 서버의 도구를 갖춘 AI 에이전트를 만들고 실행하며 개선합니다.

### -0- 사전 단계: Microsoft Foundry GPT-5.1 배포 추가

Microsoft Foundry 리소스를 만들고 **GPT-5.1**, 을 배포한 다음 해당 배포를
의 **내 모델**. 배포를 선택할 때
[모델 사용 중단 일정](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
을 확인하세요.

1. 엽니다 **Microsoft Foundry Toolkit** 을 **활동 표시줄**.
1. 의 <strong>카탈로그</strong> 섹션에서 <strong>모델</strong> 을 선택해 **모델 카탈로그**. 를 엽니다. <strong>모델</strong> 을 선택하면 새 편집기 탭에서 **모델 카탈로그** 가 열립니다.
1. Microsoft Foundry 프로젝트에 연결하고 **GPT-5.1** 배포를 선택합니다.
1. 를 클릭합니다 **+ 추가** 를 클릭해 배포를 **내 모델** 목록에 추가합니다.
1. 활동 표시줄 <strong>에서</strong>, 배포가 목록에 표시되는지 확인합니다.

### -1- 에이전트 만들기

에이전트 **프롬프트 (빌더) 를 사용하면 AI 기반 에이전트를 직접 만들고 사용자 지정할 수 있습니다. 이 섹션에서는 새 에이전트를 만들고 대화를 구동할 모델을 지정합니다.** 새 에이전트를 만들고 대화를 구동할 모델을 지정합니다.

1. 엽니다 **Microsoft Foundry Toolkit** 을 **활동 표시줄**.
1. 의 <strong>도구</strong> 섹션에서 **에이전트 (프롬프트) 빌더**. 를 선택합니다. **에이전트 (프롬프트) 빌더** 를 선택하면 새 편집기 탭에서 **에이전트 (프롬프트) 빌더** 가 열립니다.
1. 버튼을 클릭합니다 **+ 새 에이전트** 확장 프로그램에서 **명령 팔레트**.
1. 이름을 입력합니다 **계산기 에이전트** 를 누릅니다 **Enter**.
1. 에이전트 **프롬프트 (빌더) 에서**, GPT-5.1 **Foundry 배포를 선택합니다.** Foundry 배포를 선택합니다.

### -2- 에이전트의 시스템 프롬프트 만들기

에이전트 스캐폴딩을 만들었으니 이제 성격과 목적을 정의할 차례입니다. 이 섹션에서는 **시스템 프롬프트 생성** 기능을 사용해 에이전트의 의도된 동작, 즉 계산기 에이전트의 동작을 설명하고 모델이 시스템 프롬프트를 작성하도록 합니다.

1. 프롬프트 <strong>섹션에서</strong> 시스템 프롬프트 생성 **버튼을 클릭합니다. 이 버튼을 누르면 AI를 활용해 에이전트의 시스템 프롬프트를 생성하는 프롬프트 빌더가 열립니다.** 이 버튼을 누르면 AI를 활용해 에이전트의 시스템 프롬프트를 생성하는 프롬프트 빌더가 열립니다.
1. 창에서 **프롬프트 생성** 다음을 입력합니다. `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. 버튼을 클릭합니다 <strong>생성</strong> 버튼을 클릭합니다. 오른쪽 아래에 시스템 프롬프트를 생성 중이라는 알림이 표시됩니다. 프롬프트 생성이 완료되면 **시스템 프롬프트** 필드에 **에이전트 (프롬프트) 빌더**.
1. 의 **시스템 프롬프트** 를 검토하고 필요하면 수정합니다.

### -3- MCP 서버 만들기

에이전트의 동작과 응답을 안내하는 시스템 프롬프트를 정의했으니, 이제 실용적인 기능을 갖추도록 할 차례입니다. 이 섹션에서는 덧셈, 뺄셈, 곱셈, 나눗셈을 수행하는 도구가 포함된 계산기 MCP 서버를 만듭니다. 이 서버를 사용하면 에이전트가 자연어 프롬프트에 응답해 실시간으로 수학 연산을 수행할 수 있습니다.

![Visual Studio Code용 Microsoft Foundry Toolkit의 계산기 에이전트 인터페이스 하단 부분 스크린샷.](../../../../translated_images/ko/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit에는 MCP 서버를 만드는 템플릿이 포함되어 있습니다. 여기서는
계산기 MCP 서버용 Python 템플릿을 사용합니다.

이 로컬 실습에서는 서버를 루프백에 바인딩된 상태로 유지하세요. 민감한
데이터를 프롬프트에 입력하거나 자격 증명을 공유하지 마세요. 모델 공급자가 프롬프트를 받습니다.

<em>참고</em>: 현재 Toolkit은 Python 및 TypeScript MCP 템플릿을 지원합니다.

1. 에이전트 <strong>프롬프트</strong> 빌더의 **도구 (섹션에서) MCP 서버**, 버튼을 클릭합니다. 확장 프로그램에서 **+ 명령 팔레트** 를 통해 설정 마법사가 시작됩니다. **를 선택합니다**.
1. 서버 추가 **+ 를 선택합니다**.
1. 새 MCP 서버 만들기 **를 선택합니다**.
1. python-weather **템플릿으로 선택합니다.** 템플릿으로 선택합니다.
1. 기본 폴더 **를 선택해 MCP 서버 템플릿을 저장합니다.** MCP 서버 템플릿을 저장합니다.
1. 서버 이름을 다음과 같이 입력합니다. <strong>계산기</strong>
1. 새 Visual Studio Code 창이 열립니다. 다음을 선택합니다 **예, 작성자를 신뢰합니다**.
1. 터미널에서 (<strong>터미널</strong> > **새 터미널**)을 만든 다음 가상 환경을 만듭니다. `python -m venv .venv`
1. 터미널에서 가상 환경을 활성화합니다.
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. 엽니다 **pyproject.toml** 을 열고 `mcp` 종속성이 이 강의에서 사용하는 2.x Python SDK로 고정되어 있는지 확인합니다. `"mcp[cli]>=2.3.0,<3"`.
1. 터미널에서 종속성을 설치합니다. `pip install -e .[dev]`
1. 활동 표시줄의 <strong>탐색기</strong> 보기에서 <strong>소스</strong>, 디렉터리를 확장한 다음 **src** 를 선택해 **server.py** 파일을 편집기에서 엽니다.
1. 파일의 코드를 다음 코드로 **server.py** 바꾸고 저장합니다.

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("calculator")

    @server.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together and return the result."""
        return a + b

    @server.tool()
    def subtract(a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    @server.tool()
    def multiply(a: float, b: float) -> float:
        """Multiply two numbers together and return the result."""
        return a * b

    @server.tool()
    def divide(a: float, b: float) -> float:
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. src **src/\_\_init\_\_.py**. mcp 2.x에서는 `host` 와 `port` 가 설정되는 대신 `server.run()` 에 전달됩니다 `server.settings`. 템플릿에 `server.settings.port = port` 와 `server.settings.host = "127.0.0.1"`가 포함되어 있다면 이 두 줄을 제거하고 `server.run(...)` 호출도 같은 분기에서 변경해 서버가 더 이상 사용되지 않는 SSE 전송 대신 Streamable HTTP 전송 (엔드포인트 `/mcp`) 를 사용하도록 합니다.

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. 엽니다 **.aitk/mcp.json**. 서버 항목에서 `"type": "sse"` 로 끝나는 URL을 사용하는 경우, Agent Builder가 Streamable HTTP 엔드포인트에 연결하도록 변경합니다 `/sse`템플릿에서 생성된 서버 이름과 포트는 그대로 둡니다 (템플릿에서 생성된 서버 이름과 포트는 그대로 둡니다):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- 계산기 MCP 서버로 에이전트 실행하기

이제 에이전트에 도구가 준비되었으니 도구를 사용해 볼 차례입니다! 이 섹션에서는 에이전트에 프롬프트를 제출해 계산기 MCP 서버의 적절한 도구를 활용하는지 테스트하고 확인합니다.

![Microsoft Foundry Toolkit에서 MCP 계산기 도구를 호출하는 계산기 에이전트의 스크린샷.](../../../../translated_images/ko/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

로컬 컴퓨터에서 계산기 MCP 서버를 실행합니다. 그러면 **에이전트
빌더** 가 서버에 연결하는 MCP 클라이언트를 호스팅합니다.

1. 를 눌러 `F5` MCP 서버 디버깅을 시작합니다. 그러면 **에이전트 (프롬프트) 빌더** 가 새 편집기 탭에서 열립니다. 서버 상태는 터미널에서 확인할 수 있습니다.
1. 에이전트 <strong>프롬프트</strong> 빌더의 **사용자 프롬프트 (필드에) 다음 프롬프트를 입력합니다.**, 다음 프롬프트를 입력합니다. `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. 버튼을 클릭합니다 <strong>실행</strong> 버튼을 클릭해 에이전트 응답을 생성합니다.
1. 에이전트 출력을 확인합니다. 올바른 산술 결과는 **$55**.
1. 도구 호출 세부 정보를 확인합니다. 모델은 다른 도구를 선택하거나 도구를 사용하지 않고 답변할 수도 있습니다.
   도구를 사용하는 실행은 다음과 같은 단계를 거칠 수 있습니다.
    - 에이전트가 <strong>곱하기</strong> 및 <strong>빼기</strong> 도구를 선택합니다.
    - 각각의 `a` 및 `b` 값이 <strong>곱하기</strong> 도구에 할당됩니다.
    - 각각의 `a` 및 `b` 값이 <strong>빼기</strong> 도구에 할당됩니다.
    - 각 도구의 응답은 해당 **도구 응답**.
    - 모델의 최종 출력은 최종 **모델 응답**.
1. 에 제공됩니다. 에이전트를 더 테스트하려면 추가 프롬프트를 제출하세요. 기존 프롬프트를 수정하려면 **사용자 프롬프트** 필드를 클릭하고 기존 프롬프트를 바꾸면 됩니다.
1. 에이전트 테스트가 끝나면 <strong>터미널</strong> 에서 **CTRL/CMD+C** 를 입력해 서버를 중지할 수 있습니다.

## 문제 해결

종속성 설치에 실패하면 Python 버전과 터미널 출력을 확인한 다음
가상 환경을 활성화한 뒤 다시 시도하세요. 에이전트가
연결되지 않으면 생성된 포트와 서버의 터미널 출력을 확인하세요.

## 과제

에 **server.py** 파일에 (예: 숫자의 제곱근 반환)같은 도구 항목을 추가해 보세요. 에이전트가 새 도구 또는 기존 도구를 사용해야 하는 추가 프롬프트를 제출합니다 (또는 기존 도구)를 사용하도록 합니다. 새로 추가한 도구를 불러오려면 서버를 다시 시작해야 합니다.

## 해결 방법

[해결 방법](./solution/README.md)

## 핵심 내용

이 장의 핵심 내용은 다음과 같습니다.

- Microsoft Foundry Toolkit으로 MCP 서버와 해당 도구를 사용할 수 있습니다.
- MCP 서버에 새 도구를 추가해 변화하는 요구 사항에 맞게 에이전트의 기능을 확장할 수 있습니다.
- Microsoft Foundry Toolkit에는 사용자 지정 도구를 만들기 위한 MCP 서버 템플릿이 포함되어 있습니다.

## 이해도 확인

실행 중인 서버에 도구를 추가한 후에는 무엇을 해야 하나요? 서버를 다시 시작한 다음
호스트가 새 도구를 검색하고 호출하는지 확인합니다.

## 추가 자료

- [Microsoft Foundry Toolkit 설명서](https://aka.ms/AIToolkit/doc)

## 다음 단계

돌아가기: [학습 경로](../README.md#your-learning-path) 를 따라 계속 진행하세요
핵심 교훈과 보안 단계.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->