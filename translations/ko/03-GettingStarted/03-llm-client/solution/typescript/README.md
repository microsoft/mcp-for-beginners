# 이 예제 실행하기

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 클라이언트는 대규모 언어 모델 (LLM) 을 제공하는 공급자를 사용합니다. 클라이언트는
MCP 서버의 도구를 나열해 모델에 전달하고, 모델이 선택한 도구를 호출합니다.

## 배울 내용

MCP 도구 정의를 모델에 전달하고 모델이 선택한 도구를 실행합니다.

## 사전 요구 사항

다음이 필요합니다. [Node.js](https://nodejs.org/) 26.14.0 LTS 및 다음에 배포된 모델:
Microsoft Foundry (Azure OpenAI). 지원되는 Node.js LTS 릴리스를 사용하세요.
아래 명령을 이 디렉터리에서 실행하세요. 공급자 요청에는 요금이 부과될 수 있습니다.

## -1- 종속성 설치

```bash
npm ci
```

## -2- Microsoft Foundry 구성

오프라인으로 확인하려면 다음을 실행하세요. `npm test`. 이 명령은 예제를 빌드하고 모델을 모의 실행합니다.
로컬 호스트의 엔드포인트를 사용하며 승인 및 비대화형 거부를 테스트합니다. 이 테스트는
실제 Microsoft Foundry 배포를 확인하지 않습니다.

Microsoft Foundry에서 다음과 같은 활성 모델을 배포한 다음 `gpt-5.1` 다음 값을 설정하세요:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

PowerShell에서는 같은 값을 다음과 같이 설정합니다:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

자리 표시자를 자신의 값으로 바꾸세요. `AZURE_OPENAI_DEPLOYMENT` 은
배포 이름이며 모델 이름과 다를 수 있습니다. 키를 커밋하지 마세요.
공급자는 프롬프트와 도구 설명을 받습니다. 민감하지 않은
예제를 사용하고 공급자의 데이터 처리 정책을 검토하세요.

## -3- 예제 빌드

```bash
npm run build
```

## -4- 클라이언트 실행

```sh
npm run client
```

클라이언트는 서버를 시작하고 (`build/index.js`) 표준 입력과
출력 ((stdio)을 통해 통신한 뒤 작업이 끝나면 종료됩니다. 다음과 비슷한 결과가 표시됩니다:) 하면 됩니다.
모델이 도구를 선택하면 이름과 인수를 검토하고 다음을 입력해 `y` 승인
하세요. 거부하거나 비대화형 입력을 사용하면 안전하게 실패합니다. 모델이
도구를 선택하지 않고 응답할 수도 있습니다.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

이 예제는 도구 결과를 출력하지만, 최종 답변을 위해 그 결과를 모델에
다시 보내지는 않습니다. 로그에는 도구 인수와 결과가 포함되므로
민감하지 않은 입력을 사용하고 로그를 공유하기 전에 검토하세요.

## 문제 해결

클라이언트에서 `AZURE_OPENAI_ENDPOINT` 및
`AZURE_OPENAI_API_KEY` 이 필요하다고 보고하면 클라이언트를 실행하는 터미널에서 둘 다 설정하세요. 배포를 찾을 수 없다면 엔드포인트와
값이 Foundry 배포와 일치하는지 확인하세요.
`AZURE_OPENAI_DEPLOYMENT` 를 확인하세요.

## 이해도 확인

오프라인 테스트로 Foundry 배포가 작동하는지 확인할 수 있나요? 아니요. 이 테스트는
모델 엔드포인트를 모의 실행하며 클라우드 인증을 확인하지 않습니다.

## 요약

모델이 도구를 선택하고 MCP 클라이언트가 이를 실행합니다.

## 다음 단계

다음 내용을 이어서 살펴보세요: [VS Code에서 서버 사용하기](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->