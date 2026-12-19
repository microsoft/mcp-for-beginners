# JavaScript 和 TypeScript 协议检查

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 你将学到什么

将此可选的进阶参考与
[测试与调试](../../08-testing/README.md).
它包含在该课程估计的 45–90 分钟内，不包括环境设置时间。
你将运行示例测试，然后检查服务器是否能正确响应
真实的 MCP 客户端。

## 先决条件

完成 [TypeScript 第一个服务器](../../01-first-server/solution/typescript/README.md).
如需回顾工具、资源和提示词，请参阅
[核心概念](../../../01-CoreConcepts/README.md).
使用 Node.js 26.14.0 LTS 和 npm。以下命令使用 Bash (Git Bash（在
Windows) 中），并从仓库根目录运行。阅读 [模块 02](../../../02-Security/README.md)
然后再使用身份验证示例。测试不需要真实凭据。

## 检查的工作原理

每个示例都有自己的依赖项。共享运行器从 first-server 示例导入 SDK 2.4.0
，而不是再安装一个副本。Node
适配器版本为 2.1.2；使用 MCP Apps 扩展的示例固定使用 2.0.4。

## 第 1 步：安装并构建

构建前，请安装每个锁文件中指定的确切软件包。父级
[MCP Apps](../../15-mcp-apps/README.md) 启动器也会构建 `my-app` ，因此这两个项目
都需要先安装各自的软件包。在 Bash 中运行此代码块：

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## 第 2 步：测试各个示例

从仓库根目录运行各示例自带的测试：

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## 第 3 步：一起测试服务器

从仓库根目录运行一次共享协议测试套件：

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

检查 Node 最终测试摘要中是否显示零个失败。如果运行器报告
缺少 SDK 软件包或 `build/index.js`，请检查错误中
提到的是哪个示例。重新运行第 3 步之前，请先完成第 1 步中的两个循环。

运行器会启动九个使用标准输入和输出的服务器 (stdio),
个 HTTP 目标，以及一个 MCP Apps 测试主机。其客户端使用
`2026-07-28` 此修订版，且不会回退到较旧版本。它们会发现
功能，列出并调用工具，并在可用时读取资源、模板和提示词
。其他检查会直接检查消息：例如，
不支持的版本会返回 `-32022` 而缺失的资源会返回 `-32602`.

同一套测试还会转译并执行实际的独立
`02-client/client_example_typescript.ts`，并运行已构建的基础版
客户端。

HTTP 检查涵盖路由标头、本地 Host 和 Origin 检查、
身份验证失败，以及来自
[简单身份验证](../../11-simple-auth/README.md):
的令牌检查，包括范围、用户、颁发者、受众和过期时间。它们还会检查
是否没有协议会话标头，并验证不存在独立的
GET 流。
JWT 练习使用明确提供的文件名，而不是连接状态。
独立 JWT 实验是令牌签名练习，不是 MCP 服务器。

模型客户端测试会模拟服务提供方，同时运行真实的 MCP
服务器。无需云凭据、部署或付费服务。
浏览器渲染、实时服务提供方调用、外部编辑器集成以及
容器/云部署需要单独验证。

## Inspector

使用 Inspector 2.18.0，并搭配 `--protocol-era modern`。如果注册表对该版本返回 404
，请构建
[官方发行版](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
，不要换用较旧的软件包。SDK 测试并非 Inspector 运行。

Inspector 会简化它所显示的输出。共享测试还会检查
原始协议消息中的字段。

## 检查你是否理解

模型客户端测试通过，是否意味着你的实时服务提供方已配置完成？
不。模型响应是模拟的；客户端仍会调用真实的本地
MCP 服务器。

## 总结与下一步

针对性测试会检查各个示例。共享测试套件会检查客户端和服务器交换的
消息。返回到
[测试与调试](../../08-testing/README.md) ，规划你自己的测试。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->