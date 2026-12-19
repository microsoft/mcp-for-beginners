# 返回多模态 MCP 内容

本课面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17** 并 `mcp` **2.3.0**, 固定在
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**第 5 阶段 · 高级 · 预计 60–120 分钟**, 不含环境设置、下载
和云资源配置。请完成 [模块 09](../../09-CaseStudy/README.md),
然后准备 [本地测试环境](../README.md#run-and-validate).
多模态内容结合了文本、图像和音频等格式。
MIME 类型用于标识内容格式，例如 `image/png`.
服务器端请求伪造 (SSRF) 会导致服务器获取非预期的
网络目标。
脉冲编码调制 (PCM) 将声音表示为一系列数字采样。

## 学习目标

- 区分图像/和音频传输与模型分析或生成。
- 通过一个工具返回多个带类型的内容块。
- 保留 MIME 类型，并验证载荷大小和来源。
- 为非文本输出设计易于访问的文本替代内容。

## 运行示例

该 `media_preview` 工具（位于 [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
）会返回实际的 `CallToolResult` ，其中包含文本、经过 base64 编码的 PNG，以及
一段简短的 PCM WAV。SDK 会序列化 `mimeType` 以及必需的
`resultType: "complete"` 字段。

这些媒体明确是 <strong>合成的</strong>: 一张单像素图像和 0.1 秒的
静音。这并不表示图像理解、语音识别或实时
提供商生成。随附文本准确描述了返回的内容。

在 `05-AdvancedTopics`中，运行：

```powershell
python -m pytest tests\test_advanced.py -q
```

官方 SDK 客户端会调用该工具；测试会解码返回的图像
和 WAV，检查 PNG 签名，并读取音频帧数。若要交互式探索
服务器，请配置 MCP 主机以启动
`samples\advanced_server.py` 并使用相同的 Python 环境。
预期会看到 pytest 的通过/或失败摘要；通过测试只确认此 fixture 的
载荷，而不能证明模型理解了这些内容。如果无法导入 `mcp` ，请
在模块设置中 [激活该环境](../README.md#run-and-validate).

## 分析与生成的边界

MCP 内容块负责传输带类型的数据。提供商仍须执行图像
分析、转录或合成。请使用支持相应模态且符合其文档化 API 的
已配置部署。不要假设任何聊天或
Responses 模型都支持音频或图像生成。

这篇 [直接使用提供商的课程](../mcp-sampling/README.md) 演示了凭据
隔离和通过经过测试的文本生成工具注入提供商。添加媒体提供商时，请遵守
这些边界：测试确切的请求格式、
模型/部署能力、响应转换和错误处理路径。本地
示例不会执行实时图像或音频分析与生成；这些操作
需要配置提供商。

## 安全性与易用性

将支持的 MIME 类型列入允许列表，并在处理前对/载荷进行解码和验证。
限制编码大小、解码后的尺寸、音频时长和提供商
费用。未经授权且未采取 SSRF 防护措施时，不要加载任意路径，也不要访问
模型提供的媒体 URL。根据部署要求，对不可信编解码器进行扫描
或隔离。

将嵌入文本和转录语音视为不可信输入。它们可能包含
指令，但这些指令不能覆盖应用程序策略。
避免在日志中记录敏感媒体；将媒体发送给外部提供商前应征得同意。返回有意义的文本替代内容，并在适用时保留来源
归属信息和时间戳。
（适用时）

## 练习

将合成图像替换为列入允许列表的本地 fixture。添加大小
限制，并针对无效载荷和 MIME 类型编写测试。然后设计一个
由提供商支持的转录工具，并明确数据保留和审批
要求；在实际调用实时 API 进行验证之前，不要将其标记为已验证。

## 检查与回顾

收到 PNG 内容块是否意味着模型已解读图像？不是。
MCP 负责传输带类型的内容；由单独的模型或提供商执行
分析。该 fixture 包含一个合成像素、静音，以及一段描述它们的文本
替代内容。

## 接下来

**上一项:** [集成](../mcp-integration/README.md) ·
**下一项:** [显式上下文](../mcp-root-contexts/README.md).
如需复习授权内容，请重温 [第 3 阶段 OAuth 课程](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->