# 石头剪刀布应用作业

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

这是一个 stdio 入门项目，而不是一组可复制到其他项目中的文件。

## 你将学到什么

扩展 MCP App 中工具结果的呈现方式。

## 前置条件

查看 [MCP Apps 课程](../../README.md) 并使用 Node.js 26.14.0 LTS
并完整克隆代码仓库。

## 构建并运行

在此目录中：

```sh
cd my-app
npm ci
npm run build
```

从 `my-app`，配置一个支持现代 MCP Apps 的宿主以启动服务器
使用 `node --import tsx main.ts`，或者使用 Inspector 启动并调用它：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

结果会报告胜、负或平局；服务器的选择是随机的。
宿主或 Inspector 通过标准输入和输出启动服务器
(stdio)，因此不要为该连接单独运行 `npm start` 来处理该连接。

## 扩展应用

该 `play-rps` 工具链接到随附的 `ui://get-time/mcp-app.html` 资源。
在 `src/mcp-app.ts`中扩展结果的呈现方式，然后重新构建。使用
[完整 HTTP 示例](../../code/typescript/README.md) 来连接随附的
浏览器宿主，而不是配置桌面 stdio 宿主。

## 故障排除

如果 UI 资源无法加载，请从 `my-app` 重新构建以生成其 HTML。
如果 Inspector 无法从你的注册表安装，请参阅
[源码构建替代方案](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## 检查你的理解

这个 stdio 入门项目是否包含浏览器宿主？没有。请使用链接中的 HTTP
示例及其宿主进行浏览器测试。

## 总结

宿主会渲染链接到该 `play-rps` 工具的应用资源。

## 下一步

将你的更改与 [完整 HTTP 示例进行比较。](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->