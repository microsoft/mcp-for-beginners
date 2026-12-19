# 语义搜索集成

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及可选的 Inspector **2.18.0**.
这套 [提供程序和存储库适配器](../../../../11-MCPServerHandsOnLabs/solution/retail.py) 以及
[数据摄取命令](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) 是本阶段可运行的源码。
预留 45–90 分钟，不包括环境设置和云资源配置。完成
[工具开发](../06-Tools/README.md)。实时数据摄取和搜索需要
实验 04 中的数据库，以及实验 03 中可选的提供程序配置；
适配器测试不需要这两项服务。

## 学习目标

- 在 Microsoft Foundry 中集成 Azure OpenAI 嵌入。
- 使用 pgvector 余弦相似度。
- 构建自然语言产品搜索。
- 结合全文和向量信号。
- 测量并优化向量查询。
- 根据产品相似度生成推荐。

## 确保数据摄取与检索兼容

嵌入是数值表示，而不是文档标识符或
权限。只有在向量由兼容的
模型/部署设置和维度生成时，才能比较这些向量。此示例请求 1536 个维度
并存储 `vector(1536)`。请选择支持该请求的部署；
不要根据用户自行设置的部署名称推断兼容性。

应用的提供程序适配器使用资源终结点以及
`/openai/v1/embeddings`。请求中的 `model` 是实际的部署名称。
它会为提供程序单独获取 Entra 访问令牌，不会转发
MCP 令牌。请参阅 [官方嵌入指南](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

不会回退到随机向量或虚构排名。HTTP 故障会作为错误显示；格式错误、非有限、零值或长度不正确的向量都会被拒绝。
注入式提供程序测试会验证发出的请求和响应格式，
但要检查实际部署和身份，必须使用
适当的凭据进行实时调用。
。

## 生成产品向量

完成 [数据库设置](../04-Database/README.md) 和
[提供程序配置](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
将描述发送给任何外部提供程序之前，请先检查其内容。所
含记录均为合成数据；真实目录/和客户数据可能还受其他
数据驻留和保密要求约束。

将 `INGEST_DATABASE_URL` 仅提供给操作员的数据摄取进程，并使用
继承自实验 04 的独立受限登录。它可以读取 `mcp_ingest` 产品描述，并在按商店范围设置的策略下写入嵌入，不能
修改销售或客户数据。这与运行时登录不同。数据摄取
不会接收 MCP 调用方提供的任意文本，也不会作为工具公开。
。

在 `solution`中运行：

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

还要提供 `DATABASE_URL` 和 `ALLOWED_STORES` ，如
[解决方案设置](../solution/README.md#run-against-real-dependencies)中所述，并提供实验 03 中的提供程序设置。数据摄取程序不会显示成功横幅：
正常退出表示已完成；如果失败，则会打印错误。完成后，从终端中清除
数据摄取 DSN。
。 `Remove-Item Env:INGEST_DATABASE_URL`.

数据摄取会将每笔事务限定在特定商店范围内，在事务外调用实际提供程序，
然后将返回的向量作为 SQL 值绑定。它不会在等待外部嵌入请求时
让数据库事务一直保持打开状态。
重新运行会更新现有的 `(store_id, product_id)` 嵌入。

这个小型实验室使用一个已配置的部署，且不使用嵌入缓存。迁移
模型时，应在带版本号的表和/索引中重建向量语料库，并
原子性地切换查询；不要混用旧/向量和新向量。生产环境中的缓存键
必须包含租户/数据分类、模型版本、维度以及
规范化文本，并设置大小上限、过期时间和失效机制。

## 比较语义检索和混合检索

通过兼容的主机调用 `search_products` ，例如可选的
[VS Code 设置](../09-VS-Code/README.md)，并使用：

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

这是工具的参数对象。工具会在调用提供程序 <strong>之前</strong>
检查授权，因此被拒绝的商店不会消耗提供程序资源，也不会
读取数据库。所提供的 `client.py` 仅演示 `sales_summary` ；
它不会执行此搜索。如果没有兼容的主机，请改用离线
提供程序和协议测试；这些测试不会运行实时搜索。

语义模式按 `1 - cosine_distance`排序。混合模式会将该得分
与 PostgreSQL 全文排名相结合，使用明确设定的示例权重 0.7 和 0.3。
这些得分不是经过校准的相关性概率，权重也不是
有证据支持的最优值。确定性的产品 ID 次级排序可稳定
同分结果的排名。

固定的混合查询更清晰，也便于在小型数据集上精确评估。
它并不声称能高效地使用 HNSW 检索候选项。对于更大的数据集，在
更改检索行为之前，应比较经过租户筛选的候选集、倒数排名融合和精确基准
结果。倒数排名融合根据每个项目在列表中的位置
合并排名；召回率衡量搜索找到多少相关
项目。应在 RLS 筛选后评估召回率。

## 推荐相关产品

`recommend_products(store_id, product_id, limit)` 会读取种子产品的向量
，在相同的商店上下文中查询相似产品，并排除种子产品。
来自其他商店的产品 ID 无法绕过 RLS 或应用程序的商店
检查。缺少嵌入时会明确报错。

搜索会返回源产品 ID、名称、描述和相似度。主机
可以将这些事实作为检索增强生成的上下文，并附上引用
，同时分隔指令和/数据。此示例不会虚构聊天模型
部署，也不会悄悄将搜索结果发送给第二个提供程序。

## 练习

准备一小组相关性数据：查询文本、已授权的商店、预期产品，
以及有意加入的不相关项目。在固定限制下比较语义和混合检索的召回率、
延迟和提供程序成本。还要包含空结果，以及没有
向量的商店。切勿根据模拟的提供程序响应声称获得了这些测量结果。

先运行 `solution` 中的提供程序适配器测试：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

测试应无故障地完成；它们使用注入的提供程序。
实时数据摄取后，验证每个商店的向量数量/和维度，并使用运行时角色运行搜索
。将实际模型/部署/版本和日期一并记录
在测量结果中。

检查你的理解：如果提供程序嵌入失败，搜索会返回
错误，而不是伪造结果。要进行实时相关性比较，必须使用兼容的模型和维度设置生成的
真实向量。

## 你学到了什么

有效的检索需要兼容的向量、租户隔离，以及经过测量的
相关性。 [上一节：工具开发](../06-Tools/README.md) |
[下一节：测试和调试](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->