# 运行 MCP App 示例

本课程面向 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

运行一个本地 MCP 服务器，它为兼容的
宿主提供交互式应用界面。

## 你将学到什么

启动服务器、连接宿主，并检查工具结果及其界面。

## 先决条件

完成 [MCP Apps 课程](../../README.md)，使用 Node.js 26.14.0 LTS，并
从完整的仓库克隆开始。你需要安装了 Copilot 的 VS Code，或
随附的基本宿主和一个浏览器。

## 安装

1. 导航到 *my-app* 文件夹
1. 运行 `npm ci` 以安装锁定的前端和后端依赖项。

启动服务器前，先构建后端声明和前端 UI：

```sh
npm run build
```

此构建会对后端进行类型检查，并将 UI 包写入 `dist/mcp-app.html`.
生成的输出不会提交到仓库。运行 `npm test` 以重新构建并运行
不带 UI 宿主的服务器。

## 运行后端

`npm start` 会运行两个进程：Vite 会在应用 UI 更改时重新构建 (`mcp-app.html`)
，而 `tsx` 则会运行服务器 (`main.ts`)。该脚本也适用于
Windows。

此应用由两部分组成：后端部分和宿主部分。

通过调用以下命令启动后端：

```sh
npm start
```

这会在 `http://127.0.0.1:3001/mcp`启动后端。它会公开 `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`，以及应用程序
工具，名为 `ping` (而不是已移除的协议 ping 方法)。除 `ping`
以外的所有工具都会链接到一个 UI 资源 (`ui://...`) ，由宿主渲染。

此示例仅监听环回地址，并允许浏览器来源 `http://127.0.0.1:8080`
和 `http://localhost:8080`。不要将转发端口公开到互联网。远程
部署需要明确设置信任的 Host/和 Origin、HTTPS 以及
身份验证；部署不属于本地练习的内容。

## 选项 1：在 Visual Studio Code 中测试应用

后端运行后，选择 **Copilot** 作为 VS Code 会话目标。
运行 **MCP: Add Server**, 选择 **HTTP**, 并输入
`http://127.0.0.1:3001/mcp`。为服务器命名，选择 **Global** >
**Copilot Global**, 并查看任何信任提示。

让 Copilot 使用服务器的 `get-faq` 工具并检查工具结果。
支持 MCP Apps 的宿主可以渲染关联的界面，如
之前的 VS Code 示例所示：

![FAQ 界面显示保修答复和查询字段。](../../../../../../translated_images/zh-CN/vscode-ui.f2771dcfce25ca0f.webp)

## 选项 2：使用宿主测试应用

本课程附带一份基本宿主的副本，来自
<https://github.com/modelcontextprotocol/ext-apps> 中的
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
它会独立安装并构建，因此你无需克隆上游
仓库。该仓库还包含其他宿主，你可以尝试使用。

让后端继续运行，然后在另一个终端中：

1. 导航到 *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. 安装依赖项：

    ```sh
    npm ci
    ```

1. 构建并启动宿主：

    ```sh
    npm start
    ```

    这会在 `http://localhost:8080` (上提供宿主，并在端口
    8081)上提供其沙箱。在浏览器中打开它；它会连接到位于
    `http://127.0.0.1:3001/mcp`的后端。宿主会显示服务器和工具选择器：

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/zh-CN/mcp-app.50dd20a779bea32f.webp)

随附的宿主固定使用 `2026-07-28` ，不会重试使用旧版 SSE
传输方式。请使用 Node.js 26.14.0 LTS 和支持此协议修订版的 MCP Apps 宿主。
。

## 试用应用

按以下方式试用应用：

- 选择 **Call Tool** 按钮，并选中 `get-time` 。返回的
  时间戳会有所不同：

    ![工具结果显示时间戳，以及界面的加载指示器。](../../../../../../translated_images/zh-CN/tool-result.cfec4814ce8e0146.webp)

继续之前，请检查工具结果和渲染出的界面。

## 故障排除

如果宿主无法连接，请检查后端是否仍在
`http://127.0.0.1:3001/mcp`运行。如果界面没有出现，请确认
你的宿主支持 MCP Apps，并检查工具结果。

## 检查你是否理解

本地应用示例是否提供生产环境身份验证？不提供。它绑定到
环回地址，远程部署前需要增加其他控制措施。

## 总结

MCP Apps 宿主可以渲染与工具关联的 UI 资源。

## 下一步

查看 [basic host](../../ext-apps/examples/basic-host/README.md) 以了解
它如何渲染应用界面。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->