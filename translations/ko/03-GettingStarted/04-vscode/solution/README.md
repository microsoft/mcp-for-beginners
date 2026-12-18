# VS Code 구성 예시

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

VS Code에서 Copilot용 로컬 서버를 구성한 다음, 기존의
편집기 관리 구성 형식과 비교합니다.

## 배울 내용

stdio 서버를 추가하고 도구 호출 결과를 확인합니다.

## 사전 요구 사항

Copilot이 포함된 VS Code와 전체 저장소 복제본에서 만든 [TypeScript 첫 번째 서버](../../01-first-server/solution/typescript/README.md)
를 사용합니다.

## 현재 Copilot 설정

을 빌드합니다. [TypeScript 첫 번째 서버](../../01-first-server/solution/typescript/README.md).
Copilot 세션에서 **MCP: Add Server**, 를 실행하고 **Command (stdio)**,
를 선택한 다음 `node` 빌드된 파일의 절대 경로를 입력합니다. `build/index.js`.
이름을 지정하고 `hello-mcp` 을 선택합니다. **Global** > **Copilot Global**. Copilot에
해당 서버의 `add` 도구를 사용하도록 요청하고 도구 결과를 확인합니다. 전체 단계는 [강의](../README.md)
를 참조하세요.

## 기존 구성 예시

아래 구성은 더 이상 사용되지 않는
Local harness를 위한 이전 편집기 관리 예시입니다. 조건을 충족하는 항목은 Copilot으로 전달할 수 있지만,
.NET 예시의 Local 전용 입력 프롬프트는 전달할 수 없습니다. 재사용하기 전에
[구성 참조](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
를 확인하세요.

### 기존 편집기 관리 mcp.json

참고용으로 사용할 파일은 다음과 같습니다. [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). 이 파일을 VS Code에서 여는 작업 공간의 `.vscode` 폴더에 복사합니다.

필요에 따라 서버 항목을 변경해 서버를 가리키도록 하세요. 여기에는 서버를 실행할 전체 명령이 포함됩니다. 절대 경로를 사용하거나 `${workspaceFolder}`: 다음과 같은 상대 경로를 사용할 수 있습니다. `build/index.js` 이 경로는 연 작업 공간이 서버 자체의 폴더일 때만 작동합니다.

앞서 언급한 예시 파일에서 서버 항목은 다음과 같습니다. 이 저장소를 작업 공간으로 열었다고 가정하고, TypeScript 서버를 [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript)에서 시작하므로 먼저 해당 서버를 빌드해야 합니다:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

명령에서 가져올 수 있는 GitHub 저장소 루트를 입력해야 할 수도 있습니다. `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

node.js 항목은 다음 명령을 실행하는 것과 같습니다. `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`.NET 항목도 저장소를 작업 공간으로 열었을 때 `${workspaceFolder}` 대신 `${input:repository-root}` 를 사용해도 작동합니다.

- 서버 파일의 위치나 선택한 런타임 및 서버 위치에 따라 서버를 시작하는 데 필요한 사항에 맞게 이 서버 항목을 변경하세요.

## 기존 서버의 기능 사용

- 아이콘을 클릭하세요. `play` 을 추가한 후 *mcp.json* 을 *.vscode* 폴더에 추가하면 됩니다.

    사용 가능한 도구 수가 늘어나도록 도구 아이콘이 바뀌는지 확인하세요. 도구 아이콘은 GitHub Copilot의 채팅 입력란 바로 위에 있습니다.

## 기존 인터페이스에서 도구 실행하기

- 채팅 창에 도구 설명과 일치하는 프롬프트를 입력합니다. 예를 들어 도구를 실행하려면 `add` "20에 3을 더해"와 같은 내용을 입력하세요.

    도구 실행을 선택하라는 메시지가 채팅 입력란 위에 표시됩니다. 다음 그림과 같습니다.

    ![이전 채팅 인터페이스에서 add 도구 실행 승인을 요청하는 모습.](../../../../../translated_images/ko/vscode-agent.d5a0e0b897331060.webp)

    앞서 설명한 프롬프트를 입력했다면 도구를 선택했을 때 "23"이라는 숫자 결과가 표시됩니다.

## 문제 해결

Copilot에서 서버를 시작할 수 없다면 서버가 빌드되었는지, 그리고
구성된 절대 경로가 다음을 가리키는지 확인하세요. `build/index.js`.

## 이해도 확인

편집기 관리 예시에서 `${workspaceFolder}` 는 무엇을 가리키나요? 이는 VS Code에서 연
폴더를 의미하므로 서버 경로는 해당
폴더를 기준으로 한 상대 경로여야 합니다. 기본 Copilot 구성은 다른 형식을 사용합니다.

## 요약

현재 Copilot 설정과 기존 편집기 관리 구성은 서버를 등록할 때 서로 다른
형식을 사용합니다.

## 다음 단계

계속해서 [stdio 전송](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->