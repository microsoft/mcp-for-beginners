# GitHub Copilot 에이전트 모드에서 서버 사용하기

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 초급. **예상 소요 시간:** 설정 시간 제외 45~90분.
**선수 조건:** [클라이언트 만들기](../02-client/README.md), 로컬 MCP
서버, Visual Studio Code, GitHub Copilot 확장 프로그램.
이 실습에서는 Node.js 26.14.0 LTS와 저장소 전체 클론을 사용합니다.

**학습 과정:** [이전: LLM이 포함된 클라이언트](../03-llm-client/README.md) |
[다음: stdio 전송 방식](../05-stdio-server/README.md).

GitHub Copilot이 포함된 Visual Studio Code는 MCP 호스트입니다. 호스트는
각 서버마다 MCP 클라이언트를 생성하여 해당 서버의 도구를
편집기에서 사용할 수 있게 합니다. 예를 들어 GitHub MCP 서버를 통해
터미널에서 모든 명령을 입력하는 대신 프롬프트를 사용해 GitHub에서 작업할 수 있습니다.

## 개요

이 강의에서는 Visual Studio Code의 Copilot 세션에 MCP 서버를 연결하는 방법을
다룹니다.

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다:

- Visual Studio Code에서 MCP 서버 사용하기.
- GitHub Copilot을 통해 도구와 같은 기능 실행하기.
- MCP 서버를 찾고 관리하도록 Visual Studio Code 구성하기.

## 사용법

VS Code 인터페이스를 사용해 Copilot 세션에 서버를 추가합니다. 서버를 시작하기 전에
서버의 명령과 권한을 확인하세요.

### 이전 인터페이스 예시

이 스크린샷은 이전 인터페이스를 보여 줍니다. Copilot 세션에는 아래의
최신 단계를 따르세요.

![에이전트가 선택된 이전 채팅 모드 메뉴.](../../../../translated_images/ko/chat-mode-agent.729a22473f822216.webp)
![fetch 및 memory 서버 도구가 표시된 이전 도구 선택기.](../../../../translated_images/ko/agent-mode-select-tools.522c7ba5df0848f8.webp)
![중지된 fetch 및 memory 서버가 표시된 이전 서버 목록.](../../../../translated_images/ko/mcp-list-servers.fce89eefe3f30032.webp)

다음 섹션에서 시각적 인터페이스를 사용하는 방법을 더 자세히 살펴보겠습니다.

## 접근 방식

높은 수준에서 접근하는 방법은 다음과 같습니다:

- MCP 서버를 찾을 수 있도록 파일을 구성합니다.
- 시작하고/해당 서버에 연결하여 서버가 제공하는 기능을 확인합니다.
- GitHub Copilot Chat 인터페이스를 통해 해당 기능을 사용합니다.

좋습니다. 이제 작업 흐름을 이해했으니, 실습을 통해 Visual Studio Code에서 MCP 서버를 사용해 보겠습니다.

## 실습: 서버 사용하기

이 실습에서는 GitHub Copilot Chat 인터페이스에서 사용할 수 있도록 Visual Studio Code가 MCP 서버를 찾도록 구성합니다.

### -1- 서버 빌드하기

이 예제에서는 이 저장소를 VS Code에서 열었다고 가정하며, 먼저
[TypeScript 첫 번째 서버](../01-first-server/solution/typescript/README.md).
를 자체 프로젝트 폴더에서 빌드합니다:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Copilot에 서버 추가하기

1. VS Code 채팅 세션에서 **Copilot** 을 세션 대상으로 선택합니다.
1. 명령 팔레트를 열고 **MCP: Add Server**, 를 실행한 다음 **Command
   (stdio)**.
1. 를 선택합니다. `node` 그 뒤에 빌드된 파일의 절대 경로를
   `01-first-server/solution/typescript/build/index.js` 체크아웃한 저장소 내에서 입력합니다.
   경로에 공백이 있으면 따옴표로 묶으세요.
1. 서버 이름을 `hello-mcp`지정하고 **Global** > **Copilot Global**.
   서버 신뢰 확인 메시지를 검토한 후 승인하세요.

안내에 따른 설정에서는 Copilot의 기본 구성을 사용합니다. 이전
`.vscode/mcp.json` `servers` 형식은 편집기에서 관리되며
사용 중단된 Local 하네스에 속합니다. 기존 항목 중 적격한 것은 전달할 수 있지만,
새 Copilot 설정의 기본값으로 사용해서는 안 됩니다. 자세한 내용은
[구성 참조](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
에서 작업 영역 공유 및 호환성에 관한 내용을 확인하세요.

### -3- 도구 실행하기

1. Copilot에 `hello-mcp` 덧셈 도구를 사용해 22와 1을 더하라고 요청합니다.
1. 메시지가 표시되면 도구 호출을 검토하고 승인하세요. 도구 호출 세부 정보를 확인하여
   을 사용했는지 `add` 확인하고 23을 반환했는지 확인합니다.

서버가 시작되지 않으면 절대 경로를 확인하고, `node` 이
PATH에 있는지 확인한 다음, 서버 출력을 확인하세요. **MCP: List Servers**. 도움이
더 필요하면 [MCP 문제 해결](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## 과제

서버를 Copilot에 추가하고 해당 `add` 도구를 호출한 다음 결과를 확인합니다.
더 이상 필요하지 않으면 서버를 비활성화하세요.

## 해답

[해답](./solution/README.md)

## 핵심 요점

이 장의 핵심 내용은 다음과 같습니다:

- GitHub Copilot이 포함된 Visual Studio Code는 연결된 각 MCP 서버마다
  클라이언트를 생성하는 호스트입니다.
- 서버와 상호 작용할 때는 GitHub Copilot Chat 인터페이스를 사용합니다.
- Copilot의 기본 구성은 이전의 편집기 관리 형식과 다릅니다.
  공유 구성 파일에 API 키를 넣지 마세요.

## 이해도 확인

채팅 응답뿐 아니라 도구 호출도 확인해야 하는 이유는 무엇일까요? 도구 호출 세부 정보에는
호출된 MCP 도구와 도구가 반환한 결과가 표시됩니다.

## 샘플

- [Java 계산기](../samples/java/calculator/README.md)
- [.NET 계산기](../samples/csharp/README.md)
- [JavaScript 계산기](../samples/javascript/README.md)
- [TypeScript 계산기](../samples/typescript/README.md)
- [Python 계산기](../samples/python/README.md)

## 추가 자료

- [Visual Studio 문서](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## 다음 단계

- 다음: [stdio 서버 만들기](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->