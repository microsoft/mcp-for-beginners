# MCP Apps

이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 고급(선택 사항). **예상 소요 시간:** 60~120분(다음 시간 제외:
설정 시간). **선행 학습:** 핵심 학습 경로에서 서버를 빌드하고 테스트하기
[핵심 학습 경로](../README.md#your-learning-path).

**선택 경로:** 살펴보기
[MRTR 엘리시테이션](../../05-AdvancedTopics/mcp-protocol-features/README.md) 또는
다음으로 돌아가기: [학습 경로](../README.md#your-learning-path).

MCP Apps를 사용하면 서버가 도구 결과와 함께 대화형 인터페이스를 제공할 수 있습니다.
호환되는 호스트는 해당 인터페이스를 표시하므로 학습자는 별도의 프런트엔드를 만들지 않고도
결과를 활용할 수 있습니다.

## 개요

이 강의에서는 MCP Apps 확장 기능을 소개하고 호환되는 호스트에서 간단한 앱을
만들고 사용해 보는 방법을 설명합니다.

## 학습 목표

전체 TypeScript 샘플은 `code/typescript/my-app`에서 다음 명령을 실행하고
`npm ci` 이어서 `npm test` 해당 디렉터리에서 실행하세요. 테스트는 UI를 빌드하고 공식 SDK 클라이언트를 stdio로 사용해 모든 도구를 호출하고 모든 리소스를 읽습니다. 샘플은 모듈형 SDK 2.4.0, MCP Apps 확장 기능 2.0.4,
를 사용해 UI를 빌드하고 공식 SDK 클라이언트를 stdio로 사용해 모든 도구를 호출하고 모든 리소스를 읽습니다.
샘플은 모듈형 SDK 2.4.0, MCP Apps 확장 기능 2.0.4,
및 프로토콜 `2026-07-28`.

이 강의를 마치면 다음을 할 수 있습니다:

- MCP Apps가 무엇인지 설명합니다.
- MCP Apps를 언제 사용하는지 설명합니다.
- 자신만의 MCP Apps를 만들고 통합합니다.

## MCP Apps - 어떻게 작동하나요

MCP Apps의 핵심 아이디어는 렌더링할 컴포넌트 형태의 응답을 제공하는 것입니다. 이러한 컴포넌트에는 시각적 요소와 버튼 클릭, 사용자 입력 등과 같은 상호작용 기능이 모두 포함될 수 있습니다. 먼저 서버 측과 MCP 서버부터 살펴보겠습니다. MCP App 컴포넌트를 만들려면 도구뿐 아니라 애플리케이션 리소스도 만들어야 합니다. 이 두 부분은 resourceUri로 연결됩니다. 
아래 조각들은 각 구성 요소를 보여 줍니다. 모든 가져오기, 리소스
[전체 샘플](./code/typescript/README.md) 등록 및 시작 안내는
을 참고하세요.

예를 들어 보겠습니다. 어떤 구성 요소가 필요한지, 각 부분이 무슨 역할을 하는지 시각화해 봅시다:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

이 그림은 컴포넌트와 그 로직을 만드는 아키텍처를 보여 줍니다.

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

이제 백엔드와 프런트엔드의 각 책임을 설명해 보겠습니다.

### 백엔드

여기서 해야 할 일은 두 가지입니다:

- 상호작용할 도구 등록하기.
- 컴포넌트 정의하기. 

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

앞의 코드는 동작을 설명하며, 여기서는 `get-time`이라는 도구를 노출합니다. 입력은 받지 않지만 현재 시간을 반환합니다. 사용자 입력을 받을 수 있어야 하는 도구에는 `inputSchema` 를 정의할 수 있습니다. 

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

여기서 `resourceUri` 를 사용해 컴포넌트를 도구와 연결한다는 점에 주목하세요. UI 파일을 불러와 컴포넌트를 반환하는 콜백도 중요합니다.

### 컴포넌트 프런트엔드

백엔드와 마찬가지로 여기에도 두 가지 요소가 있습니다:

- 순수 HTML로 작성한 프런트엔드.
- 이벤트를 처리하고 도구 호출이나 부모 창과의 메시지 전달 등 수행할 작업을 정의하는 코드.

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

마지막은 이벤트 연결입니다. 즉, UI에서 이벤트 핸들러가 필요한 부분과 이벤트가 발생했을 때 수행할 작업을 지정합니다:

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

위에서 볼 수 있듯이 DOM 요소를 이벤트에 연결하는 일반적인 코드입니다. 특히 `callServerTool` 를 호출해 백엔드의 도구를 호출하는 부분에 주목하세요.

## MCP Apps를 지원하는 호스트와 지원하지 않는 호스트

MCP Apps는 안정화된 선택적 확장 기능으로, 이름은 `io.modelcontextprotocol/ui`.
이를 지원하는 호스트는 각 요청에
`io.modelcontextprotocol/clientCapabilities` 을 포함해 확장 기능을 알립니다.
[확장 기능 개요](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
에 따르면 확장 기능이 생략된 경우 지원되지 않는 것으로 간주해야 합니다. 또한 UI가 강화된 도구를 제공하는 서버도
UI 확장 기능을 지원하지 않는 클라이언트를 위해 의미 있는 텍스트 콘텐츠를 계속 반환해야 합니다.
UI 확장 기능을 지원하지 않는 클라이언트를 위해 의미 있는 텍스트 콘텐츠를 계속 반환해야 합니다.

| 단계 | 확장 기능을 알리는 호스트 `io.modelcontextprotocol/ui` | 확장 기능이 없는 호스트 |
| --- | --- | --- |
| 도구 목록 조회 | 를 읽고 `_meta.ui.resourceUri` 를 미리 불러올 수도 있습니다. `ui://` 리소스. | 일반 도구로 표시되며 UI 메타데이터를 활용하지 않습니다. |
| 도구 호출 | UI 리소스를 렌더링합니다. 일반적으로 샌드박스 처리된 iframe에서 `_meta.ui.csp`을 적용하고 결과를 UI에 전달합니다. | 도구의 `content`만 표시합니다. 예를 들어 `get-time`. |
| 의 시간 문자열과 같습니다. | 후속 작업 `callServerTool()` 앱이 호스트를 통해 | 를 호출합니다. |
| 모델이나 사용자가 직접 도구를 호출합니다. | 서버가 가정할 수 있는 것 | 확장 기능이 알림되었다는 사실뿐입니다. 호스트는 여전히 렌더링하지 않기로 결정할 수 있습니다. |

렌더링에 관해서는 아무것도 가정할 수 없습니다. 텍스트 결과만으로도 의미가 있어야 합니다.
이 강의의 샘플에 있는 모든 도구는 텍스트 결과를 반환하므로 인터페이스를 렌더링할 수 없는 호스트에서도 계속 작동합니다. 샘플의
[서버 테스트](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) 는 UI 확장 기능을 알리지 않는 일반 SDK 클라이언트를 사용해
모든 도구를 호출하고 각 결과의 텍스트를 확인합니다. 실무에서는 인터페이스에만 정보를 넣지 말고,
프로토콜
지원 여부를 MCP Apps 지원 여부로 간주하지 마세요. 대신 `2026-07-28` 알림된 확장 기능을 확인하세요.
알림된 확장 기능을 확인하세요.

## 사용자 입력 처리

지금까지는 버튼을 클릭하면 도구를 호출하는 컴포넌트를 살펴봤습니다. 입력 필드 같은 UI 요소를 추가하고 도구에 인수를 전달할 수 있는지 알아보겠습니다. FAQ 기능을 구현해 봅시다. 동작 방식은 다음과 같습니다:

- 사용자가 예를 들어 "배송" 같은 검색어를 입력할 입력 요소와 버튼이 있어야 합니다. 이 버튼은 백엔드에서 FAQ 데이터를 검색하는 도구를 호출해야 합니다.
- 앞서 설명한 FAQ 검색을 지원하는 도구.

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

여기서는 `inputSchema` 를 채우고 `zod` 와 같은 스키마를 지정합니다:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

위 스키마에서는 `query` 라는 입력 매개변수를 선언하고, 선택 사항으로 지정하며 기본값을 "shipping"으로 설정합니다. 

좋습니다. 이제 *mcp-app.html* 로 넘어가 어떤 UI를 만들어야 하는지 살펴보겠습니다:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

화면에 표시되는 레이블은 입력란을 설명합니다. 다음으로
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

의 이벤트를 연결해 보겠습니다. 위 코드에서는 다음 작업을 합니다:

- 대화형 UI 요소에 대한 참조를 만듭니다.
- 버튼 클릭을 처리해 입력 요소의 값을 가져온 다음 `app.callServerTool()` 를 `name` 및 `arguments` 로 호출합니다. 여기서 마지막 인수는 `query` 를 값으로 전달합니다. 

를 호출하면 실제로 `callServerTool` 부모 창에 메시지를 보내고, 해당 창이 MCP 서버를 호출합니다.

### 직접 해 보기

실행하면 다음과 같은 결과를 볼 수 있습니다:
이 이미지는 예시를 보여 줍니다. 호스트 인터페이스는 다를 수 있습니다.

![FAQ 검색어 입력란, 로딩 응답 및 FAQ 응답 가져오기 버튼](../../../../translated_images/ko/faq.f78abe6b2cc68c83.webp)

다음은 "보증" 같은 입력으로 시도한 결과입니다.

![보증 기간 1년 응답과 서버 시간을 표시하는 보증 검색 결과](../../../../translated_images/ko/faq-input.3e276f1c3d7e061e.webp)

이 코드를 실행하려면 [코드 섹션](./code/README.md)

## Visual Studio Code에서 테스트하기

샘플 서버가 실행 중인 상태에서 **Copilot** 을 VS Code 세션
대상으로 선택합니다. 다음을 실행하세요: **MCP: Add Server**, 를 실행하고 **HTTP**, 를 선택한 다음
`http://127.0.0.1:3001/mcp`을 입력합니다. 서버 이름을 지정하고 **Global** >
**을 선택합니다.**. 신뢰 관련 메시지를 확인한 후 수락하세요. 다른 구성 대상은
[구성 참조](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
를 확인하세요.

호스트에 `get-faq` 을 사용하도록 요청하고 도구 호출 세부 정보를 확인합니다. 모델의
선택과 호스트 인터페이스는 달라질 수 있습니다:

![VS Code에서 FAQ 검색 도구를 실행할 권한을 요청합니다.](../../../../translated_images/ko/vscode-run.16cbab9436499f32.webp)

예를 들어 호스트가 FAQ 인터페이스를 렌더링할 수 있습니다:

![보증 응답을 표시하는 VS Code의 FAQ 인터페이스.](../../../../translated_images/ko/vscode-ui.f2771dcfce25ca0f.webp)

## 과제

가위바위보 게임을 만드세요. 다음 요소를 포함해야 합니다:

UI:

- 선택 항목이 있는 드롭다운 목록
- 선택을 제출하는 버튼
- 누가 무엇을 선택했고 누가 이겼는지 표시하는 레이블

서버:

- "choice"를 입력으로 받는 가위바위보 도구를 제공해야 합니다. 또한 컴퓨터의 선택을 표시하고 승자를 결정해야 합니다.

## 정답 예시

[정답 예시](./assignment/README.md)

## 요약

MCP Apps를 사용하면 서버가 데이터와 함께 인터페이스를 제공할 수 있습니다. 호스트는
iframe에 인터페이스를 표시하고 메시지를 서버로 전달할 수 있습니다.
JavaScript 및 React용 라이브러리는 이러한 통신을 관리하는 데 도움이 됩니다.

## 핵심 요점

이 강의에서 배운 내용은 다음과 같습니다:

- MCP Apps는 데이터와 UI 기능을 함께 제공하려 할 때 유용한 새로운 표준입니다.
- 호스트는 앱 인터페이스를 iframe에 격리할 수 있습니다. 격리만으로는 앱, 권한 및 호스트의 보안 제어를 검토하는 일을
  대신할 수 없습니다.

## 이해도 확인

앱을 iframe에 넣기만 하면 신뢰할 수 있게 되나요? 그렇지 않습니다. 앱과 권한,
메시지 처리 방식, 호스트의 보안 제어도 검토해야 합니다.

## 다음 단계

다음으로 돌아가기: [학습 경로](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->