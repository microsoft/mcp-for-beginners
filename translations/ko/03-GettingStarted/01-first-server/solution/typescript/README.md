# 이 샘플 실행하기

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 학습할 내용

서버를 시작하고 해당 서버의 도구, 리소스, 프롬프트를 살펴봅니다.

## 사전 요구 사항

다음이 필요합니다. [Node.js](https://nodejs.org/) 26.14.0 LTS에는 `npm` 및 `npx`. 지원되는 LTS 릴리스를 사용하세요.
이 샘플은 [첫 번째 서버](../../README.md). 다음을 제공합니다.
덧셈 도구, 인사말 리소스, 코드 검토 프롬프트입니다. 다음 명령을 실행하세요.
이 디렉터리에서 실행하세요.

## 개념

도구는 작업을 수행하고, 리소스는 데이터를 제공하며, 프롬프트는 재사용 가능한 메시지를 제공합니다.
stdio는 프로세스의 표준
입력과 출력을 통해 MCP 메시지를 전송합니다.

## -1- 종속성 설치

```bash
npm ci
```

## -2- 샘플 빌드

```bash
npm run build
```

다음을 컴파일하여 `src/index.ts` 안에 넣습니다. `build/index.js`.

## -3- 샘플 실행

```bash
npm start
```

서버는 stdio 전송을 사용하므로 아무것도 출력하지 않고 stdin에서 클라이언트를 기다립니다. 서버를 중지하려면 `Ctrl+C` 을 누르세요.

## -4- 샘플 테스트

3단계에서 실행한 서버를 계속 실행해 둘 필요는 없습니다. Inspector가 자체 서버 사본을 시작합니다. 다음 명령을 실행하세요:

```bash
npm run inspector
```

그러면 샘플을 테스트할 수 있는 시각적 인터페이스가 있는 웹 서버가 시작됩니다.

서버가 연결되면:

- 도구 목록을 확인하고 `add`을 실행해 보세요. 인수에 2와 4를 입력하면 결과로 6이 표시됩니다.
- 리소스와 리소스 템플릿으로 이동하여 `greeting`을 선택하고 이름을 입력하면 입력한 이름이 포함된 인사말이 표시됩니다.
- 프롬프트로 이동하여 `review-code`을 선택하고 코드를 입력하면 코드를 검토하라는 프롬프트가 표시됩니다.

### CLI 모드에서 테스트하기

실행한 Inspector는 Node.js 앱입니다. 다음 명령을 실행하면 CLI 모드로도 시작할 수 있습니다:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

이 명령은 서버의 도구를 나열합니다. 출력에는 다음과 같은 숫자형 `add` 인수를 받는
`a` 도구와 `b` 입력이 포함됩니다. 추가 메타데이터가 표시될 수도 있습니다:

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

도구를 호출하려면 다음을 입력하세요:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

반환된 텍스트에는 `3`, 다음과 같은 내용이 포함됩니다. 추가 메타데이터
가 표시될 수도 있습니다:

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

인사말 리소스를 읽으려면 다음을 입력하세요:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

반환된 콘텐츠에는 다음과 같은 인사말이 포함됩니다. 추가
메타데이터가 표시될 수도 있습니다:

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> 자세한 내용은 [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## 문제 해결

npm 레지스트리에서 Inspector 2.18.0을 찾을 수 없다면, 다음
[소스 빌드 안내](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
를 따라 대신 CLI를 빌드하세요. 소스에서 빌드한 CLI는 웹 UI와 별개입니다.

## 이해도 확인

Inspector를 사용하려면 3단계의 서버를 계속 실행해야 하나요? 아니요. Inspector는
자체 서버를 시작합니다.

## 요약

서버는 stdio를 통해 도구, 리소스 템플릿, 프롬프트를 제공합니다.

## 다음 단계

계속해서 [첫 번째 클라이언트](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->