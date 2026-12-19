# 可运行的高级 MCP 示例

这些示例面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, 和
`azure-ai-ml` **1.35.2**, 使用以下文件中完整锁定的版本
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt)。 `pytest` **9.2.0**.
多轮往返请求 (MRTR) 允许服务器在客户端
重试操作并收到响应之前请求输入。

按照 [模块设置说明](../README.md#run-and-validate) 创建并激活
一个虚拟环境。然后从 `05-AdvancedTopics`运行：

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| 来源 | 课程 | 外部服务 |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) 和 [客户端](../../../../05-AdvancedTopics/samples/advanced_client.py) | 上下文句柄、路由、媒体、进度、资源、提示、MRTR | 无；公开的合成数据 |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | 无状态 Streamable HTTP、Host/Origin 检查 | 无；仅进行算术运算、本地运行且未经身份验证 |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | 有界流适配器和清理 | 无；进程内 SDK 队列 |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | 直接替换 Sampling 的提供程序 | 已配置的 Foundry 模型部署 |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | 经过审核的 Azure ML 作业和注册模型工具 | 已配置的工作区、作业和模型 |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | 两个对立的代理和一名裁判，基于共享的 MCP 证据进行判断 | 注入的提供程序客户端 |
| [搜索服务器](../../../../05-AdvancedTopics/web-search-mcp/server.py) | 四个 SerpAPI 工具 | 用于实际运行的 SerpAPI 密钥 |
| [Foundry 桥接程序](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | 通过现代 MCP 执行经过批准的代理函数调用 | 已配置的 Foundry 项目 |

测试会模拟付费/云服务提供商在其边界处的行为，绝不会将其作为生产环境的
回退方案。本地测试不会测试实际运行的 Azure/Foundry、SerpAPI 或
分布式代理；它们需要预配资源和凭据。没有任何
本地测试通过就能证明云服务已获授权或具备足够容量。

上下文服务器通过启动它的操作系统用户绑定身份，因此只适合
本地 stdio。不要将其作为共享 HTTP 服务公开。请使用
[OAuth 示例](../mcp-oauth2-demo/README.md) 以及
[安全指南](../mcp-security/README.md) 来保护远程资源。

有关底层 SDK API，请参阅
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry 函数调用](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
和 [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

返回 [模块索引](../README.md) 以选择课程及其练习。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->