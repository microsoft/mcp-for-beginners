# 이 샘플 실행

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 공식 C와 함께# SDK 2.4.1.

모델을 로컬 계산기 서버에 연결하는 .NET 클라이언트를 실행합니다.

## 배울 내용

MCP 도구를 모델 도구 정의로 변환하고 선택된 도구를 실행합니다.

## 필수 구성 요소

> [!NOTE]
> 다음과 같은 활성 모델을 `gpt-5.1` Microsoft Foundry에 배포하고 다음을 구성합니다
> 해당 엔드포인트, API 키 및 배포 이름.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

다음을 사용합니다 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (런타임 10.0.15).
전체 저장소를 복제하고 이 디렉터리에서 명령을 실행합니다. 모델 공급자
에 대한 요청에는 요금이 발생할 수 있습니다. 고정된 산술 프롬프트와 도구 정의는
모델 공급자에게 전송됩니다. 내용을 변경하는 경우 민감하지 않은 예시를 사용하세요.
도구 호출 인수가 출력되므로 공유하기 전에 출력을 검토하세요.

MCP 클라이언트는 프로토콜 버전을 고정합니다 `2026-07-28` 따라서 도구 검색 및 요청별 메타데이터가 레거시 핸드셰이크로 조용히 대체되지 않습니다. OpenAI 클라이언트는 모델을 직접 호출하며, 이 샘플은 서버가 시작하는 MCP 샘플링을 사용하지 않습니다.

## 서버 빌드

클라이언트는 다음 위치에서 컴파일된 .NET 서버를 시작합니다 `02-client/solution/server`, 따라서 먼저 빌드하세요:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## 라이브러리 설치

```sh
dotnet restore
```

이 명령은 OpenAI .NET 클라이언트와 Model Context Protocol SDK를 설치합니다.

## 실행

```sh
dotnet run
```

다음을 선택하는 모델을 사용하여 `add` 도구의 이름과 인수를 검토한 다음
입력하여 `y` 승인합니다. 거부하거나 비대화형 입력을 제공하면 안전을 위해 작업이 중단됩니다. 출력은
다음과 비슷할 수 있습니다. 모델의 선택과 응답은 달라질 수 있습니다.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

클라이언트는 서버 도구를 나열하고 정의를 모델에 제공하며,
모델이 도구를 선택하면 결과를 출력합니다. 이 샘플은 도구 결과를
다른 응답을 위해 모델에 다시 보내지 않습니다.

## 클라우드 자격 증명 없이 테스트

전체 저장소를 복제한 디렉터리에서 다음을 따르세요 [.NET 테스트 안내](../../../tests/dotnet/README.md). 테스트 모음은 로컬 모의 모델 엔드포인트를 시작하고, 생성된 도구 정의를 확인하며, 비대화형 도구 호출이 거부되는지 검증합니다. 클라우드 호출을 하지 않으며 자격 증명도 필요하지 않습니다.

Microsoft Foundry에서 실제로 실행하려면 자격 증명과 활성 배포가 필요합니다.
모의 환경은 클라우드 인증이나 모델 사용 가능 여부를 검증하지 않습니다.

## 문제 해결

클라이언트가 서버를 시작할 수 없는 경우 다음이 `dotnet build` 서버 디렉터리에서 완료되었는지 확인하세요. 공급자 오류가 발생하면 동일한 터미널에서 엔드포인트, 배포 이름,
을 확인하고 API 키도 확인하세요. 키를 공유하지 마세요.
및 API 키를 동일한 터미널에서 확인하고, 키를 공유하지 마세요.

## 이해도 확인

오프라인 모의 환경이 클라우드 배포에 대한 액세스를 확인하나요? 아닙니다. 클라우드 요청 없이
클라이언트와 MCP 서버를 테스트합니다.

## 요약

클라이언트는 MCP 도구 정의를 모델에 제공하고 서버를 호출합니다.

## 다음 단계

다음 내용을 계속 확인하세요 [VS Code에서 서버 사용](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->