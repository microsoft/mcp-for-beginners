# TypeScript 계산기 예제

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 배울 내용

stdio를 통해 산술 도구를 제공하는 로컬 계산기를 실행하고 테스트합니다.

## 사전 요구 사항

이 계산기는 모듈형 SDK 2.4.0과 최신 요청별 stdio를 사용합니다. 시작
메시지는 stderr로 출력되며, stdout은 MCP JSON-RPC 메시지 전용으로 사용됩니다. 다음을 사용하세요
Node.js 26.14.0 LTS.

이 선택 사항인 예제는 [첫 번째 서버](../../01-first-server/README.md).
AI 서비스나 API 키 없이 로컬 MCP 클라이언트에 산술 도구를 제공합니다.
stdio는 표준 입력과 출력을 뜻합니다. 서버는 다음을 통해 로컬 클라이언트에서
요청을 받습니다.

계산기 구현은 다음과 같습니다: [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

```typescript
// src/index.ts - Sample MCP Calculator Server implementation in TypeScript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
const server = new McpServer({
  name: "Calculator MCP Server",
  version: "1.0.0"
});

// Define calculator tools for each operation
server.registerTool(
  "add",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

server.registerTool(
  "subtract",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a - b) }]
  })
);

server.registerTool(
  "multiply",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a * b) }]
  })
);

server.registerTool(
  "divide",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => {
    if (b === 0) {
      return {
        content: [{ type: "text", text: "Error: Cannot divide by zero" }],
        isError: true
      };
    }
    return {
      content: [{ type: "text", text: String(a / b) }]
    };
  }
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("Calculator MCP Server started");
```

## 설치

에서 `03-GettingStarted/samples/typescript`를 실행합니다:

```bash
npm install
```

## 실행

```bash
npm start
```

서버는 표준 입력으로 들어오는 MCP 메시지를 기다립니다. 웹 서버가 아닙니다.
Ctrl+C를 눌러 중지합니다. 호환되는 MCP 호스트가 서버를 하위 프로세스로 실행해야 합니다.

## 빌드 및 테스트

장시간 실행되는 서버를 시작하지 않고 빌드합니다:

```bash
npm run build
```

로컬 stdio 스모크 테스트를 실행합니다. 이 테스트는 예제를 빌드하고, 모든 계산기 도구를 나열하고 호출하며, 0으로 나누는 경우를 확인합니다:
테스트는 검색, 네 가지 산술 연산, 0으로 나누기 오류를 확인합니다.

```bash
npm test
```

종속성이 누락된 경우 이 디렉터리에서 설치 단계를 실행하세요.
빌드에 실패하는 경우 Node.js 26.14.0이 선택되어 있는지 확인하세요.
이해도 확인

## 왜

는 `npm start` 웹 페이지를 열지 않나요? 이 서버는 클라이언트로부터 stdio를 통해 MCP 메시지를 기다립니다.
클라이언트로부터 stdio를 통해 MCP 메시지를 기다립니다.

## 요약

이 선택 사항인 계산기는 로컬 stdio 클라이언트에 산술 도구를 제공합니다.

## 다음 단계

계속해서 [첫 번째 클라이언트](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->