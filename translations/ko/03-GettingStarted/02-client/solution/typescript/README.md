# 이 샘플 실행하기

이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

로컬 MCP 서버를 시작하고 통신하는 클라이언트를 실행합니다.

## 배울 내용

프롬프트를 가져오고, 리소스를 읽고, 도구를 호출합니다.

## 사전 요구 사항

다음이 필요합니다: [Node.js](https://nodejs.org/) 26.14.0 LTS. 지원되는 LTS 릴리스를 사용하세요.
이 샘플은 다음 강의와 함께 제공됩니다: [클라이언트 강의](../../README.md).
아래 명령을 이 디렉터리에서 실행하세요.

## -1- 종속 항목 설치

```bash
npm ci
```

## -2- 샘플 빌드

```bash
npm run build
```

이 명령은 서버를 컴파일하고 (`src/index.ts`) 클라이언트도 (`src/client.ts`)
로 만듭니다 `build/`.

## -3- 클라이언트 실행

```sh
npm run client
```

클라이언트는 표준 입력과 출력을 통해 서버를 시작합니다 (표준 입출력), 따라서
별도의 서버 터미널은 필요하지 않습니다. 프롬프트를 가져옵니다 (재사용 가능한 메시지),
리소스 템플릿을 나열합니다 (리소스 주소 패턴), 읽고
`greeting://hello` 리소스를, 도구를 호출하고 `add` 종료합니다.

다음과 비슷한 결과가 표시됩니다:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

도구 결과에는 추가 메타데이터가 포함될 수 있습니다.

## 문제 해결

클라이언트가 서버를 찾지 못하면 다음 명령을 실행하세요 `npm ci` 그리고 `npm run build` 이
디렉터리에서 먼저 실행하세요. 클라이언트가 실행하는 것은 `build/index.js` 자체입니다.

## 이해도 확인

별도의 서버 터미널이 필요한가요? 아니요. 클라이언트가 표준 입출력 서버를 시작합니다.

## 요약

클라이언트는 서버를 시작하고, 해당 서버의 프롬프트와 리소스 및 도구를 사용한 다음 종료합니다.

## 다음 단계

다음 강의를 계속 진행하세요: [LLM 클라이언트 강의](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->