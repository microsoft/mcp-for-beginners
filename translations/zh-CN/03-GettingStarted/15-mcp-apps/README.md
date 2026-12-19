# MCP Apps

本课程面向 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**级别:** 高级；可选。 **预计时间:** 60–120 分钟，不包括
环境设置。 **先决条件:** 在
[核心学习路径](../README.md#your-learning-path).

**可选路径:** 探索
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) 或
返回 [学习路径](../README.md#your-learning-path).

MCP Apps 允许服务器在工具
结果旁提供交互式界面。兼容的宿主可以显示该界面，让学习者
无需构建单独的前端，就能与结果进行交互。

## 概述

本课程将介绍 MCP Apps 扩展，并展示如何在兼容的宿主中构建和
试用一个简单的应用。

## 学习目标

要查看完整的 TypeScript 示例，请在 `code/typescript/my-app`中运行
`npm ci` 然后运行 `npm test` （在该目录中）。测试会构建 UI，
并通过 stdio 使用官方 SDK 客户端调用每个工具并读取每个
资源。示例使用模块化 SDK 2.4.0、MCP Apps 扩展 2.0.4，
以及协议 `2026-07-28`.

完成本课程后，你将能够：

- 说明 MCP Apps 是什么。
- 了解何时使用 MCP Apps。
- 构建并集成自己的 MCP Apps。

## MCP Apps——它是如何工作的

MCP Apps 的理念是提供一种响应，本质上是一个要渲染的组件。这种组件可以同时具有视觉效果和交互功能，例如点击按钮、用户输入等。我们先从服务器端和 MCP Server 开始。要创建 MCP App 组件，你需要创建一个工具，还需要创建应用资源。这两部分通过 resourceUri 关联起来。 
以下片段展示了各个组成部分；有关所有导入、资源
[完整示例](./code/typescript/README.md) 注册
和启动说明，请参阅

下面是一个示例。我们来看看其中涉及哪些内容，以及各部分的作用：

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

此示意图展示了创建组件及其逻辑的架构。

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

接下来分别说明后端和前端的职责。

### 后端

这里需要完成两件事：

- 注册我们要与之交互的工具。
- 定义组件。 

<strong>注册工具</strong>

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

前面的代码描述了其行为，其中暴露了一个名为 `get-time`的工具。它不接受任何输入，但会生成当前时间。我们也可以为需要接受用户输入的工具定义 `inputSchema` 。 

<strong>注册组件</strong>

在同一个文件中，我们还需要注册组件：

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

注意这里提到了 `resourceUri` ，用于将组件与其工具关联起来。另一个值得关注的部分是回调函数，它会加载 UI 文件并返回组件。

### 组件前端

与后端类似，这里也有两部分：

- 使用纯 HTML 编写的前端。
- 处理事件并决定后续操作的代码，例如调用工具或向父窗口发送消息。

<strong>用户界面</strong>

我们来看看用户界面。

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

<strong>事件绑定</strong>

最后一部分是事件绑定。这意味着我们要确定 UI 中哪些部分需要事件处理程序，以及触发事件时该执行什么操作：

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

如上所示，这是将 DOM 元素绑定到事件的常规代码。值得一提的是对 `callServerTool` 的调用，它最终会调用后端的工具。

## 支持和不支持 MCP Apps 的宿主

MCP Apps 是一项可选的稳定扩展，名为 `io.modelcontextprotocol/ui`.
支持该扩展的宿主会在每个请求的
`io.modelcontextprotocol/clientCapabilities` 中声明该扩展。
[扩展概述](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
说明，未提供的扩展应视为不受支持；提供 UI 增强型工具的
服务器仍应返回有意义的文本内容，以便不支持 UI 扩展的客户端
使用。

| 步骤 | 声明了扩展的宿主 `io.modelcontextprotocol/ui` | 不支持该扩展的宿主 |
| --- | --- | --- |
| 列出工具 | 读取 `_meta.ui.resourceUri` ，并可能预加载 `ui://` 资源。 | 看到的是普通工具，不会使用 UI 元数据。 |
| 调用工具 | 渲染 UI 资源，通常是在应用了 `_meta.ui.csp`的沙箱 iframe 中，并将结果传递给它。 | 仅显示工具的 `content`，例如从 `get-time`. |
| 得到的时间字符串 | 后续操作 `callServerTool()` 应用通过宿主调用 | 模型或用户直接调用工具。 |
| 服务器可以假设的内容 | 仅限于宿主声明了该扩展。宿主仍可决定不渲染界面。 | 无法假设会进行任何渲染。文本结果必须能够独立表达完整含义。 |

本课程示例中的每个工具都会返回文本结果，因此即使在
无法渲染界面的宿主中也能正常工作。示例中的
[服务器测试](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) 使用了一个普通 SDK 客户端，
它不会声明 UI 扩展，而是调用每个工具并检查每个结果中的文本。
作为一项实践，请勿只在界面中放置信息，也
不要将对协议 `2026-07-28` 的支持视为对 MCP Apps 的支持；应检查
所声明的扩展。

## 处理用户输入

到目前为止，我们看到的组件有一个按钮，点击后会调用工具。接下来看看能否添加更多 UI 元素，比如输入框，并向工具传递参数。我们来实现一个 FAQ 功能。它的工作方式如下：

- 界面上应有一个按钮和一个输入元素，用户可以在其中输入关键词进行搜索，例如“Shipping”。这会调用后端工具，在 FAQ 数据中进行搜索。
- 一个支持上述 FAQ 搜索的工具。

我们先为后端添加所需的支持：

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

这里展示的是如何填充 `inputSchema` 并为其提供一个 `zod` 模式：

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

在上述模式中，我们声明了一个名为 `query` 的输入参数，并将其设为可选，默认值为“shipping”。 

好了，接下来看看 *mcp-app.html* ，了解需要为此创建什么 UI：

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

可见标签用于标识输入框。接下来，在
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

中绑定事件。上面的代码中，我们：

- 创建对交互式 UI 元素的引用。
- 处理按钮点击事件，解析输入元素的值，并调用 `app.callServerTool()` ，传入 `name` 和 `arguments` ，其中后者将 `query` 作为值传递。 

调用 `callServerTool` 时，实际发生的是它会向父窗口发送消息，由该窗口最终调用 MCP Server。

### 试试看

现在试运行一下，应该会看到以下结果：
这些图片展示了示例；不同宿主的界面可能有所不同。

![FAQ 查询字段，显示加载状态，并带有“获取 FAQ 回复”按钮](../../../../translated_images/zh-CN/faq.f78abe6b2cc68c83.webp)

下面是使用“warranty”作为输入的尝试

![保修查询显示一年保修的回复和服务器时间](../../../../translated_images/zh-CN/faq-input.3e276f1c3d7e061e.webp)

要运行此代码，请前往 [代码部分](./code/README.md)

## 在 Visual Studio Code 中测试

示例服务器运行后，选择 **Copilot** 作为 VS Code 会话
目标。运行 **MCP: Add Server**, 选择 **HTTP**, 并输入
`http://127.0.0.1:3001/mcp`。为服务器命名，然后选择 **Global** >
**Copilot Global**. 接受任何信任提示前，请先仔细检查。其他配置目标请参阅
[配置参考](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
。

让宿主使用 `get-faq` ，并检查工具调用详情。模型的
选择和宿主界面可能有所不同：

![VS Code 请求授权运行 Search FAQ 工具。](../../../../translated_images/zh-CN/vscode-run.16cbab9436499f32.webp)

例如，宿主可能会渲染 FAQ 界面：

![VS Code 中的 FAQ 界面，显示保修回复。](../../../../translated_images/zh-CN/vscode-ui.f2771dcfce25ca0f.webp)

## 作业

创建一个石头、剪刀、布游戏。它应包含以下内容：

UI：

- 一个包含选项的下拉列表
- 一个用于提交选择的按钮
- 一个显示双方选择及获胜者的标签

服务器：

- 应提供一个名为 rock paper scissor tool 的工具，以“choice”作为输入。此外，还应生成电脑的选择并判定胜者

## 解决方案

[解决方案](./assignment/README.md)

## 总结

MCP Apps 允许服务器在提供数据的同时提供界面。宿主可以
在 iframe 中显示界面，并将其消息转发给服务器。
JavaScript 和 React 的库有助于管理这种通信。

## 要点回顾

你学到了以下内容：

- 当你希望同时提供数据和 UI 功能时，MCP Apps 这一新标准会很有用。
- 宿主可以在 iframe 中隔离应用界面。但仅靠隔离并不能
  取代对应用、其权限以及宿主安全控制措施的审查。

## 检查你的理解

仅仅将应用放入 iframe 中，就能让它值得信任吗？不能。还应审查
应用、权限、消息处理方式以及宿主的安全控制措施。

## 接下来

返回 [学习路径。](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->