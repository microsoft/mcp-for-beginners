# 实验 4：自动化 GitHub 和 VS Code 工作流

构建 MCP 工具，用于克隆经过明确授权的 GitHub 仓库，并在 VS Code 中打开
使用 MCP SDK 将生成的文件夹打开 **2.3.0**.
本课面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**级别:** 中级。 **时长:** 45–90 分钟，不包括环境设置、下载，
和云资源配置。

## 学习目标

- 区分模型意图与操作者授权。
- 在向智能体添加工具之前，限制文件系统和进程访问。
- 返回类型化结果和明确的执行错误。
- 通过隔离的测试夹具，经由真实 MCP 路由测试有副作用的工具。
- 区分本地教学代码与经过身份验证的生产服务。

## 先决条件

完成 [实验 1-3](../README.md#learning-path)。安装 CPython **3.13.17**
和 Git。实际启动编辑器还需要 VS Code 或 VS Code
Insiders，并须获得操作者的明确批准。调试时可选用 debugpy
**1.8.22** 和 [Inspector **2.18.0**](../inspector/README.md).
测试无需订阅模型服务。

## 设计工具

阅读 [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py)。它提供
`git_clone_repo` 和 `open_in_vscode`；已移除复制过来的天气工具。
这些工具返回 Pydantic 模型，因此客户端可获得机器可读的输出。

操作者 (运行服务器的人) 配置一个专用的现有
`MCP_WORKSPACE`。允许列表是明确列出的许可值集合。
每个请求的文件夹都必须严格解析到该目录之内。此外，克隆
还要求在 `MCP_ALLOWED_REPOSITORIES`.
中提供精确匹配的 HTTPS GitHub URL。拒绝已存在的目标。Git 进程不会递归处理子模块
，并且有时间上限。不使用 shell。

打开项目是另一种独立的副作用。要求 `MCP_ALLOW_EDITOR=1`
以及位于 `MCP_VSCODE_EXE` 或
`MCP_VSCODE_INSIDERS_EXE`中的受信任原生可执行文件。这些工具不会将模型提供的路径转换为
shell 命令，也不依赖 Windows 文件关联。

例如 `destructiveHint: false` 这样的注释
只是描述性元数据，并非
授权许可。经过身份验证的部署仍需具备针对每位用户的权限，并在克隆或启动编辑器之前设置确认流程。

## 运行示例

请遵循 [示例中的准确设置步骤和命令](code/github_mcp_server/README.md).
默认情况下，可以发现工具，但两种工具都会拒绝产生副作用。探索 Inspector 中的架构和错误结果时，请保留此默认设置。
。
尝试 `git_clone_repo` ，使用 HTTPS GitHub URL 和新的相对文件夹
，但不要配置允许列表。预期会出现一条错误，指出该仓库不在
中 `MCP_ALLOWED_REPOSITORIES`；不应开始克隆。

对于桌面版 Agent Builder 或 Copilot 智能体模式，请手动添加本地
Streamable HTTP 端点，或配置 stdio 进程。仅使用支持目标协议的主机
版本，并且只批准预期使用的工具。
从你的帐户中选择一个可用模型；不要依赖
旧版研讨会中的模型名称。

操作者配置好工作区、仓库允许列表和编辑器后，
示例提示可以是：

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

工具提示不能替代由主机强制执行的确认流程。不要提供
凭据，也不要在自动化验证期间对真实仓库执行此提示。
。

## 在不造成外部更改的情况下测试

在 [模块根目录验证环境中](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Git 测试会创建并克隆一个临时本地仓库。它只替换远程 GitHub 源，因此实际的 Git 和文件系统行为都在
测试夹具中运行。编辑器测试会捕获确切的原生进程调用
，但不会打开应用程序。针对重复目标、无效 URL、路径逃逸、
权限和超时的情况，都会通过 MCP 返回明确的错误。
。

这些测试不能证明真实的 GitHub 克隆或桌面 GUI 能正常工作。只有在获得单独授权且使用专用目录时，才运行此类
检查。部署
[前请查看生产环境边界](../README.md#connect-and-deploy-safely) ，并且
不要部署任何会启动进程的服务。

## 检查与故障排除

为什么示例提示不足以构成授权？模型可以请求调用工具，
但服务器会强制执行工作区、URL 允许列表和编辑器
切换规则；生产环境的主机还需要针对用户的确认。如果调用
在获得批准后仍被拒绝，请检查确切的 URL、现有工作区以及
相对文件夹，并参照 [示例说明](code/github_mcp_server/README.md#troubleshooting).

## 研讨会学习成果

你已经练习了模型选择、现代工具发现、浏览器自动化、
类型化天气功能以及考虑授权的工作流工具。
上一项： [实验 3：构建并调试天气服务器](../lab3/README.md).
继续学习
[模块 11](../../11-MCPServerHandsOnLabs/README.md)，或返回查看
[模块 10 概览](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->