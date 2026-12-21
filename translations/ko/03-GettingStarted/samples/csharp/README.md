# 기본 계산기 MCP 서비스

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 의 공식 C# SDK 2.4.1.

이 서비스는 Model Context Protocol을 통해 기본적인 계산기 연산을 제공합니다 (MCP). MCP 구현을 배우는 초보자를 위한 간단한 예제로 설계되었습니다.

자세한 내용은 다음을 참조하세요 [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## 학습 내용

호스트를 로컬 계산기에 연결하고 도구 결과를 확인합니다.

## 사전 요구 사항 및 자동화된 테스트

다음을 사용하세요 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (런타임 10.0.15)전체 저장소를 복제한 후 다음을 따르세요 [.NET 테스트 안내](../../tests/dotnet/README.md) 샘플을 빌드하고 산술 연산 단위 테스트와 엄격한 `2026-07-28` stdio 스모크 테스트를 실행합니다.
다음을 살펴보세요 [첫 번째 서버 강의](../../01-first-server/README.md).

SDK는 검색, 요청별 메타데이터 및 결과 래퍼를 처리합니다. 스모크 테스트는 모든 도구를 호출하고 0으로 나누면 도구 오류가 반환되는지 확인합니다.

## 기능

이 계산기 서비스는 다음 기능을 제공합니다:

1. **기본 산술 연산**:
   - 두 수의 덧셈
   - 한 수에서 다른 수를 뺍니다
   - 두 수의 곱셈
   - 한 수를 다른 수로 나눕니다 (0으로 나누는지 확인)

## 구성

새 Copilot 세션을 시작하려면 다음을 따르세요 [VS Code 강의](../../04-vscode/README.md)
을 추가하려면 **명령 (stdio)** 서버. 다음을 사용합니다 `dotnet run --project` 뒤에
의 절대 경로를 지정합니다 `03-GettingStarted/samples/csharp/src/calculator.csproj`
체크아웃한 저장소에서. 경로에 공백이 있으면 따옴표로 묶으세요.

다음 편집기 관리 구성은 더 이상 사용되지 않는 Local
하네스를 위한 것입니다. 입력 프롬프트는 Copilot으로 전달할 수 없습니다. 재사용하기 전에 다음을 참조하세요
[구성 참조](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
.

1. **레거시 MCP 서버 구성**:
   - VS Code에서 작업 영역을 엽니다.
   - 다음을 만듭니다 `.vscode/mcp.json` 작업 영역 폴더에 MCP 서버를 구성할 파일을 만듭니다. 구성 예시:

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
             "${input:repository-root}/03-GettingStarted/samples/csharp/src/calculator.csproj"
           ]
         }
       }
     }
     ```

   - GitHub 저장소 루트를 입력하라는 메시지가 표시됩니다. 이 경로는 다음 명령을 통해 가져올 수 있습니다, `git rev-parse --show-toplevel`.

## 서비스 사용

서비스는 MCP 프로토콜을 통해 다음 API 엔드포인트를 제공합니다:

- `add(numberA, numberB)`: 두 수를 더합니다
- `subtract(numberA, numberB)`: 첫 번째 수에서 두 번째 수를 뺍니다
- `multiply(numberA, numberB)`: 두 수를 곱합니다
- `divide(numberA, numberB)`: 첫 번째 수를 두 번째 수로 나눕니다 (0으로 나누는지 확인)
- `is_prime(number)`: 수가 소수인지 확인합니다

## VS Code의 Github Copilot Chat에서 테스트

1. MCP 프로토콜을 사용해 서비스에 요청해 보세요. 예를 들어 다음과 같이 요청할 수 있습니다:
   - "5와 3을 더해 줘"
   - "10에서 4를 빼 줘"
   - "6과 7을 곱해 줘"
   - "8을 2로 나눠 줘"
   - "37854는 소수야?"
2. Copilot에서 구성된 계산기 서버의 도구를 선택합니다. 다음을 검토하세요
   도구 호출 세부 정보와 결과를 확인하여 도구가 실행되었는지 확인합니다.


## 컨테이너 버전

이전 해결 방법은 .NET SDK가 설치되어 있고 모든 종속성이 준비되어 있을 때 적합합니다. 하지만 해결 방법을 공유하거나 다른 환경에서 실행하려면 컨테이너 버전을 사용할 수 있습니다.

1. Docker를 시작하고 실행 중인지 확인합니다.
1. 터미널에서 폴더로 이동합니다 `03-GettingStarted\samples\csharp\src` 
1. 계산기 서비스의 로컬 Docker 이미지를 빌드하려면 다음을 실행합니다:
   ```bash
   docker build -t mcp-calculator .
   ``` 

이미지 게시에는 레지스트리와 적절한 액세스 권한이 필요하며 선택 사항입니다.
로컬 예시에서는 업로드가 필요하지 않습니다.

## 레거시 구성을 사용해 Docker 버전 실행

다음 `servers` 및 `envFile` 예시는 편집기에서 관리되며
네이티브 Copilot 구성이 아닙니다. 새 Copilot 세션을 시작하려면 대신 다음 명령을 추가하세요
`docker run --rm -i mcp-calculator` 을 사용하여 **MCP: 서버 추가** 를 사용합니다.

1. 다음 `.vscode/mcp.json` 파일에서 서버 구성을 다음 내용으로 바꿉니다:
   ```json
    {
      "servers": {
        "mcp-calculator": {
          "command": "docker",
          "args": [
            "run",
            "--rm",
            "-i",
            "mcp-calculator"
          ],
          "envFile": "",
          "env": {}
        }
      }
    }
   ```
   이 `--rm` 플래그는 컨테이너가 종료된 후 제거하고 `-i` 는
   MCP 메시지를 위해 표준 입력을 열린 상태로 유지합니다. 마지막 인수는 로컬 이미지입니다.

## Docker 버전 테스트

레거시 편집기 관리 구성에서 서버의 다음 항목을 사용해 서버를 시작합니다
<strong>시작</strong> 작업. Copilot 세션에서는 대신 구성된 명령을 사용합니다.
그런 다음 계산기에 연산을 요청하고 도구 결과를 확인합니다.

## 문제 해결

서버가 시작되지 않으면 프로젝트 경로와 선택한 .NET SDK를 확인하세요.
컨테이너 옵션을 사용하는 경우 Docker가 실행 중이고 로컬 이미지가
성공적으로 빌드되었는지 확인하세요.

## 이해도 확인

Docker 명령에서 다음을 사용하는 이유는 무엇인가요 `-i`? 표준 입력을 MCP
메시지용으로 열린 상태로 유지합니다.

## 요약

로컬 계산기는 stdio를 통해 산술 연산 및 소수 확인 도구를 제공합니다.

## 다음 단계

다음 내용을 계속 진행하세요 [첫 번째 클라이언트](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->