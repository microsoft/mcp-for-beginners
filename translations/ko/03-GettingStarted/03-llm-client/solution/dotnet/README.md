# 이 샘플 실행하기

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 공식 C# SDK 2.4.1.

모델을 로컬 계산기 서버에 연결하는 .NET 클라이언트를 실행합니다.

## 배울 내용

MCP 도구를 모델 도구 정의로 변환하고 선택한 도구를 실행합니다.

## 필수 조건

> [!NOTE]
> 다음과 같은 활성 모델을 배포합니다 `gpt-5.1` 을 Microsoft Foundry에서 구성하고
> 해당 엔드포인트, API 키 및 배포 이름을 설정합니다.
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

다음 버전을 사용합니다 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (런타임 10.0.15).
전체 저장소를 복제하고 이 디렉터리에서 명령을 실행합니다. 공급자
요청에는 요금이 발생할 수 있습니다. 고정된 산술 프롬프트와 도구 정의가
모델 공급자로 전송되므로 이를 변경할 경우 민감하지 않은 예시를 사용하세요.
도구 호출 인수가 출력되므로 공유하기 전에 출력을 확인하세요.

MCP 클라이언트는 프로토콜 버전을 `2026-07-28` 로 고정하므로 도구 검색과 요청별 메타데이터가 기존 핸드셰이크 방식으로 조용히 되돌아가지 않습니다. OpenAI 클라이언트는 모델을 직접 호출합니다. 이 샘플에서는 서버가 시작하는 MCP 샘플링을 사용하지 않습니다.

## 서버 빌드

클라이언트는 컴파일된 .NET 서버를 다음 경로에서 시작하므로 `02-client/solution/server`에서 먼저 빌드해야 합니다:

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

다음을 선택하는 모델을 사용하여 `add` 도구의 이름과 인수를 확인한 다음
승인하려면 `y` 를 입력하세요. 거부하거나 비대화형 입력을 사용하면 작업이 안전하게 차단됩니다. 출력은
다음과 비슷할 수 있으며, 모델의 선택과 응답은 달라질 수 있습니다.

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

클라이언트는 서버 도구를 나열하고 해당 정의를 모델에 제공한 다음,
모델이 도구를 선택하면 결과를 출력합니다. 이 샘플은 도구 결과를
다른 응답을 생성하도록 모델에 다시 보내지 않습니다.

## 클라우드 자격 증명 없이 테스트하기

전체 저장소를 복제한 상태에서 [.NET 테스트 안내](../../../tests/dotnet/README.md)를 따르세요. 테스트 모음은 로컬 모의 모델 엔드포인트를 시작하고, 생성된 도구 정의를 확인하며, 비대화형 도구 호출이 거부되는지 검증합니다. 클라우드 호출을 하지 않으며 자격 증명도 필요하지 않습니다.

Microsoft Foundry에서 실제 실행하려면 자격 증명과 활성 배포가 필요합니다.
모의 테스트는 클라우드 인증이나 모델 가용성을 검증하지 않습니다.

## 문제 해결

클라이언트가 서버를 시작하지 못하면 `dotnet build` 서버 디렉터리에서 완료되었는지 확인하세요.
공급자 오류가 발생하면 같은 터미널에서 엔드포인트, 배포 이름 및 API 키를 확인하세요. API 키를 공유하지 마세요.
API 키를 공유하지 마세요.

## 이해도 확인

오프라인 모의 테스트로 클라우드 배포에 대한 액세스를 확인할 수 있나요? 아닙니다. 이 테스트는
클라이언트와 MCP 서버를 테스트하며 클라우드 요청을 보내지 않습니다.

## 요약

클라이언트는 MCP 도구 정의를 모델에 제공하고 서버를 호출합니다.

## 다음 단계

다음 내용을 이어서 살펴보세요 [VS Code에서 서버 사용하기](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->