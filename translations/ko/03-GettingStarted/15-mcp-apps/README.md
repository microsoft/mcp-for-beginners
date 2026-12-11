# MCP 앱

이 강의의 대상은 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 고급; 선택 사항. **예상 소요 시간:** 60~120분, 제외
설정 시간. **선수 조건:** 다음에서 서버를 빌드하고 테스트하기
[핵심 학습 경로](../README.md#your-learning-path).

**선택 경로:** 살펴보기
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) 또는
돌아가기 [학습 경로](../README.md#your-learning-path).

MCP 앱을 사용하면 서버가 도구
결과와 함께 대화형 인터페이스를 제공할 수 있습니다. 호환되는 호스트는 이 인터페이스를 표시하므로 학습자는 별도의 프런트엔드를 만들지 않고도
결과를 사용할 수 있습니다.

## 개요

이 강의에서는 MCP Apps 확장을 소개하고, 호환되는 호스트에서 간단한 앱을 빌드하고
사용해 보는 방법을 살펴봅니다.

## 학습 목표

전체 TypeScript 샘플은 `code/typescript/my-app`을 실행하세요.
`npm ci` 에 이어 `npm test` 를 해당 디렉터리에서 실행합니다. 테스트는 UI를 빌드하고
공식 SDK 클라이언트를 stdio로 사용해 모든 도구를 호출하고 모든 리소스를 읽습니다. 샘플은 모듈형 SDK 2.4.0, MCP Apps 확장 2.0.4,
및 프로토콜
을 사용합니다. `2026-07-28`.

이 강의를 마치면 다음을 할 수 있습니다:

- MCP 앱이 무엇인지 설명합니다.
- MCP 앱을 언제 사용해야 하는지 설명합니다.
- 자신만의 MCP 앱을 빌드하고 통합합니다.

## MCP 앱 - 작동 방식

MCP 앱의 기본 아이디어는 렌더링할 컴포넌트 형태의 응답을 제공하는 것입니다. 이러한 컴포넌트에는 시각적 요소와 버튼 클릭, 사용자 입력 등과 같은 상호작용 기능이 모두 포함될 수 있습니다. 먼저 서버 측과 MCP 서버를 살펴보겠습니다. MCP 앱 컴포넌트를 만들려면 도구와 애플리케이션 리소스를 모두 만들어야 합니다. 이 두 부분은 resourceUri로 연결됩니다. 
아래 조각은 각 부분을 보여줍니다. 모든 import, 리소스
[전체 샘플](./code/typescript/README.md) 등록 및 시작 지침은
을 참고하세요.

예를 살펴보겠습니다. 관련된 작업과 각 부분의 역할을 시각화해 보겠습니다:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

이 그림은 컴포넌트와 그 로직을 만드는 아키텍처를 설명합니다.

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP Server]
    T["Register tools: registerAppTool()"]
    C["Register component resource: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Parent Web Page]
    H[Host application]
    IFRAME[IFrame container]
    H -->|Inject MCP App UI| IFRAME
  end

  subgraph Frontend[Frontend: MCP App inside IFrame]
    UI["User interface: mcp-app.html"]
    EH["Event handlers: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Click triggers server tool call| T
  T -->|Tool result data| EH
  EH -->|Send message to parent page| H
```

다음으로 백엔드와 프런트엔드의 각각의 책임을 설명해 보겠습니다.

### 백엔드

여기서 해야 할 일은 두 가지입니다:

- 상호작용할 도구를 등록합니다.
- 컴포넌트를 정의합니다. 

**도구 등록**

```typescript
registerAppTool(
    server,
    "get-time",
    {
      title: "Get Time",
      description: "Returns the current server time.",
      inputSchema: zod.object({}),
      _meta: { ui: { resourceUri } }, // Links this tool to its UI resource
    },
    async () => {
      const time = new Date().toISOString();
      return { content: [{ type: "text", text: time }] };
    },
  );

```

앞의 코드는 동작을 정의하며, 여기서는 다음 이름의 도구를 노출합니다: `get-time`. 입력은 받지 않지만 현재 시간을 생성합니다. 사용자 입력을 받을 수 있어야 하는 도구에는 `inputSchema` 를 정의할 수도 있습니다. 

**컴포넌트 등록**

같은 파일에서 컴포넌트도 등록해야 합니다:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Register the resource, which returns the bundled HTML/JavaScript for the UI.
registerAppResource(
  server,
  resourceUri,
  resourceUri,
  { mimeType: RESOURCE_MIME_TYPE },
  async () => {
    const html = await fs.readFile(path.join(DIST_DIR, "mcp-app.html"), "utf-8");

    return {
    contents: [
        { uri: resourceUri, mimeType: RESOURCE_MIME_TYPE, text: html },
    ],
    };
  },
);
```

여기서 `resourceUri` 를 지정해 컴포넌트를 해당 도구와 연결하는 점에 주목하세요. UI 파일을 불러와 컴포넌트를 반환하는 콜백도 중요합니다.

### 컴포넌트 프런트엔드

백엔드와 마찬가지로 여기에도 두 부분이 있습니다:

- 순수 HTML로 작성된 프런트엔드.
- 이벤트와 도구 호출이나 부모 창에 메시지 보내기 등 이벤트에 대한 동작을 처리하는 코드.

**사용자 인터페이스**

사용자 인터페이스를 살펴보겠습니다.

```html
<!-- mcp-app.html -->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <title>Get Time App</title>
  </head>
  <body>
    <p>
      <strong>Server Time:</strong> <code id="server-time">Loading...</code>
    </p>
    <button id="get-time-btn">Get Server Time</button>
    <script type="module" src="/src/mcp-app.ts"></script>
  </body>
</html>
```

**이벤트 연결**

마지막 부분은 이벤트 연결입니다. 즉, UI의 어느 부분에 이벤트 핸들러가 필요한지, 이벤트가 발생하면 무엇을 할지 식별합니다:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Get element references
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Create app instance
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Handle tool results from the server. Set before `app.connect()` to avoid
// missing the initial tool result.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Wire up button click
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` lets the UI request fresh data from the server
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Connect to host
app.connect();
```

위에서 보듯이 DOM 요소를 이벤트에 연결하는 일반적인 코드입니다. 주목할 점은 다음 호출입니다: `callServerTool` 이 코드는 결국 백엔드의 도구를 호출합니다.

## MCP Apps를 지원하는 호스트와 지원하지 않는 호스트

MCP Apps는 선택적으로 사용할 수 있는 안정적인 확장이며, 이름은 `io.modelcontextprotocol/ui`.
입니다. 이를 지원하는 호스트는 각 요청의
`io.modelcontextprotocol/clientCapabilities` 에 해당 확장을 표시합니다.
[확장 개요](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
에서는 확장이 생략된 경우 지원되지 않는 것으로 간주해야 한다고 설명합니다. UI가 강화된 도구를 제공하는 서버는 UI 확장을
지원하지 않는 클라이언트를 위해서도 의미 있는 텍스트 콘텐츠를 계속 반환해야 합니다.
라고 설명합니다.

| 단계 | 확장을 알리는 호스트 `io.modelcontextprotocol/ui` | 확장이 없는 호스트 |
| --- | --- | --- |
| 도구 목록 조회 | 를 읽고 `_meta.ui.resourceUri` 리소스를 미리 불러올 수도 `ui://` 있습니다. | 일반 도구로 인식하며 UI 메타데이터는 사용하지 않습니다. |
| 도구 호출 | UI 리소스를 렌더링합니다. 일반적으로 `_meta.ui.csp`를 적용하는 샌드박스 iframe에서 렌더링하고 결과를 전달합니다. | 다음과 같은 도구의 `content`결과만 표시합니다. 예를 들어 `get-time`. |
| 후속 작업 | 앱이 호스트를 통해 `callServerTool()` 를 호출합니다. | 모델이나 사용자가 도구를 직접 호출합니다. |
| 서버에서 가정할 수 있는 사항 | 확장이 공지되었다는 점뿐입니다. 호스트는 그래도 렌더링하지 않기로 결정할 수 있습니다. | 렌더링에 관해서는 아무것도 없습니다. 텍스트 결과만으로도 충분해야 합니다. |

이 강의 샘플의 모든 도구는 텍스트 결과를 반환하므로 인터페이스를 렌더링할 수 없는 호스트에서도
계속 작동합니다. 샘플의
[서버 테스트](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) 는 일반 SDK 클라이언트를 사용합니다. 이 클라이언트는 UI 확장을 알리지 않고
모든 도구를 호출한 다음 각 결과의 텍스트를 확인합니다. 모범 사례로, 인터페이스에만 정보를 넣지 말고
프로토콜
지원이 MCP 앱 지원을 의미한다고 간주하지 마세요. 대신 `2026-07-28` 공지된 확장을
확인하세요.

## 사용자 입력 처리

지금까지는 버튼을 클릭하면 도구를 호출하는 컴포넌트를 살펴봤습니다. 입력 필드 같은 UI 요소를 추가하고 도구에 인수를 전달할 수 있는지 알아보겠습니다. FAQ 기능을 구현해 보겠습니다. 동작 방식은 다음과 같습니다:

- 사용자가 예를 들어 "배송"과 같은 키워드를 입력할 입력 요소와 버튼이 있어야 합니다. 이를 통해 백엔드의 FAQ 데이터를 검색하는 도구를 호출합니다.
- 앞서 설명한 FAQ 검색을 지원하는 도구입니다.

먼저 백엔드에 필요한 지원 기능을 추가해 보겠습니다:

```typescript
const faq: { [key: string]: string } = {
    "shipping": "Our standard shipping time is 3-5 business days.",
    "return policy": "You can return any item within 30 days of purchase.",
    "warranty": "All products come with a 1-year warranty covering manufacturing defects.",
  }

const faqResourceUri = "ui://get-faq/mcp-faq.html";

registerAppTool(
    server,
    "get-faq",
    {
      title: "Search FAQ",
      description: "Searches the FAQ for relevant answers.",
      inputSchema: zod.object({
        query: zod.string().default("shipping"),
      }),
      _meta: { ui: { resourceUri: faqResourceUri } }, // Links this tool to its UI resource
    },
    async ({ query }) => {
      const answer: string = faq[query.toLowerCase()] || "Sorry, I don't have an answer for that.";
      return { content: [{ type: "text", text: answer }] };
    },
  );
```

여기서는 다음을 채우고 `inputSchema` 에 `zod` 와 같은 스키마를 지정하는 방법을 보여줍니다:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

위 스키마에서는 이름이 `query` 인 입력 매개변수를 선언하고, 이 매개변수를 선택 사항으로 지정하며 기본값을 "shipping"으로 설정합니다. 

좋습니다. 이제 *mcp-app.html* 로 넘어가 필요한 UI를 살펴보겠습니다:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

화면에 표시되는 레이블은 입력 항목을 식별합니다. 다음으로
*mcp-app.ts*:

```typescript
const getFaqBtn = document.getElementById("get-faq-btn")!;
const faqQueryInput = document.getElementById("faq-query") as HTMLInputElement;
const faqResponseEl = document.getElementById("faq-response")!;

getFaqBtn.addEventListener("click", async () => {
  const query = faqQueryInput.value;
  const result = await app.callServerTool({ name: "get-faq", arguments: { query } });
  const faq = result.content?.find((c) => c.type === "text")?.text;
  faqResponseEl.textContent = faq ?? "[ERROR]";
});
```

의 이벤트를 연결합니다. 위 코드에서는 다음을 수행합니다:

- 대화형 UI 요소에 대한 참조를 만듭니다.
- 버튼 클릭을 처리해 입력 요소의 값을 가져오고, 다음도 호출합니다: `app.callServerTool()` 에 `name` 와 `arguments` 를 전달합니다. 여기서 마지막 인수는 `query` 를 값으로 전달합니다. 

을 호출하면 실제로 어떤 일이 일어날까요? 부모 창에 메시지가 전송되고, 그 창에서 MCP 서버를 호출합니다. `callServerTool` 입니다.

### 직접 사용해 보기

실행하면 다음과 같은 결과를 확인할 수 있습니다:
이 이미지는 예시를 보여줍니다. 호스트 인터페이스는 다를 수 있습니다.

![로딩 응답과 Get FAQ Response 버튼이 표시된 FAQ 검색어 입력란](../../../../translated_images/ko/faq.f78abe6b2cc68c83.webp)

다음은 "warranty" 같은 입력으로 시도한 결과입니다.

![1년 보증 응답과 서버 시간이 표시된 Warranty 검색 결과](../../../../translated_images/ko/faq-input.3e276f1c3d7e061e.webp)

이 코드를 실행하려면 다음으로 이동하세요: [코드 섹션](./code/README.md)

## Visual Studio Code에서 테스트

샘플 서버가 실행 중인 상태에서 **Copilot** 을 VS Code 세션
대상으로 선택합니다. 다음을 실행하세요: **MCP: Add Server**, 를 선택하고 **HTTP**, 를 선택한 다음
`http://127.0.0.1:3001/mcp`을 입력합니다. 서버 이름을 지정한 다음 **Global** >
**을 선택합니다.**. 신뢰 확인 메시지가 표시되면 내용을 검토한 후 승인하세요. 다른 구성 위치는
[구성 참조](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
를 확인하세요.

호스트에 다음을 사용하도록 요청하세요: `get-faq` 를 사용하고 도구 호출 세부 정보를 확인합니다. 모델의
선택과 호스트 인터페이스는 다를 수 있습니다:

![VS Code에서 Search FAQ 도구 실행 권한을 요청합니다.](../../../../translated_images/ko/vscode-run.16cbab9436499f32.webp)

예를 들어 호스트가 FAQ 인터페이스를 렌더링할 수 있습니다:

![보증 응답이 표시된 VS Code의 FAQ 인터페이스.](../../../../translated_images/ko/vscode-ui.f2771dcfce25ca0f.webp)

## 과제

가위바위보 게임을 만드세요. 다음 항목을 포함해야 합니다:

UI:

- 옵션이 있는 드롭다운 목록
- 선택을 제출하는 버튼
- 누가 무엇을 선택했고 누가 이겼는지 보여 주는 레이블

서버:

- 입력으로 "choice"를 받는 가위바위보 도구를 구현해야 합니다. 또한 컴퓨터의 선택을 생성하고 승자를 판정해야 합니다.

## 해답

[해답](./assignment/README.md)

## 요약

MCP 앱을 사용하면 서버가 데이터와 함께 인터페이스를 제공할 수 있습니다. 호스트는
iframe에 인터페이스를 표시하고 메시지를 서버로 전달할 수 있습니다.
JavaScript 및 React 라이브러리는 이러한 통신을 관리하는 데 도움이 됩니다.

## 핵심 요점

이번 강의에서 배운 내용은 다음과 같습니다:

- MCP 앱은 데이터와 UI 기능을 함께 제공하고 싶을 때 유용한 새로운 표준입니다.
- 호스트는 앱 인터페이스를 iframe으로 격리할 수 있습니다. 하지만 격리만으로 앱, 권한 및 호스트의 보안 제어를
  검토할 필요가 없어지는 것은 아닙니다.

## 이해도 확인

앱을 iframe에 넣는 것만으로 신뢰해도 안전해지나요? 그렇지 않습니다. 앱과 권한,
메시지 처리 및 호스트 보안 제어도 검토해야 합니다.

## 다음 단계

다음으로 돌아가기: [학습 경로](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->