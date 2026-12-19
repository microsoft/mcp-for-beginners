# 分页与大型结果集

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**级别:** 中级。 **预计时长:** 45–90 分钟，不包括环境设置
和下载。请使用 CPython `3.13.17` 和官方 `mcp` SDK `2.3.0`.

开始前，请完成 [实践实现](../README.md) 或
熟悉通过标准输入/输出
(`stdio`)运行 Python 客户端和服务器。游标是服务器提供的下一页书签；
不透明游标是指客户端将其视为不可解释的值。

学习如何返回有界分页、传递不透明游标、保持稳定排序，
并拒绝无效游标。可运行的
[服务器](../../../../04-PracticalImplementation/pagination/server.py) 和 [客户端](../../../../04-PracticalImplementation/pagination/client.py) 使用官方 SDK。

## 为什么要分页？

返回整个数据库或目录可能耗尽内存、延迟首个
有用响应的到达时间，并超出客户端的上下文或请求预算。分批获取并
处理有界页面。

MCP 支持对 `tools/list`, `resources/list`,
`prompts/list`进行游标分页，以及对 `resources/templates/list`进行游标分页。页面包含条目；如果
还有下一页， `nextCursor`则包含游标。客户端在下一次请求中将该值原样作为
`cursor` 发送。缺失或为 null 的 `nextCursor` 会结束遍历。

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## 运行完整示例

在此目录中，使用 Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

客户端会启动自己的子进程，并以 JSON 格式打印全部十二个项目名称。
测试套件涵盖此目录、空游标测试样例、缓存实验
以及实践 Python 示例。
查找 `"items": ["Item 001", ... "Item 012"]` 和
`"supported_versions"` 包含 `2026-07-28`的内容。完整 JSON 会打印在
一行中。如需提前停止，请按 Ctrl+C。

如果 PowerShell 阻止激活，请改为直接使用解释器：
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
然后 `.\.venv\Scripts\python.exe client.py` 再
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` 随后
进行安装。如果导入失败，请检查安装命令是否在
当前环境中成功执行。

**Windows 故障排除:** 即使使用
`PYTHONUNBUFFERED=1`，发现过程也可能超时。如果客户端或测试在等待
`server/discover`时超时，请检查 Python 和 `mcp` 的版本，记录错误，
不要想当然地认为目录已遍历完毕。

该目录公开、不可变且刻意保持小巧：共十二个资源，
每页提供四个。它并不展示数据库性能或
授权。两个端点都是本地 stdio 进程，而不是远程服务。

## 理解实现

### 服务器回调

[server.py](../../../../04-PracticalImplementation/pagination/server.py) 使用低级 SDK 的 `on_list_resources` 回调
，因为它需要显式控制分页。回调是 SDK 在收到请求时
调用的函数。此回调会接收分页
参数并返回一个 `ListResourcesResult`。SDK 会添加服务器的
详细信息和缓存提示：private 表示结果不供共享缓存使用，
零有效期表示不应将其作为新结果重复使用。

服务器只识别它能为目录
版本 `v1`签发的确切书签。它不会将任意输入转换为未经检查的列表偏移量。
空、格式错误、超出范围或过期的游标会返回 `-32602`
(`Invalid Params`)，而不是悄悄地从第一页重新开始。此
服务器不会签发 `""`，因此此处的空游标只是它未曾
签发的游标。其他服务器可能会将 `""` 作为真实游标签发；请参阅
[区分空游标与未提供游标](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` 只会解析同一目录中存在的 URI；未知
项目也会返回 `-32602`.

这些书签的字符串表示形式不是客户端 API。客户端不得
解析、递增这些值，也不得自行构造书签。

### 客户端遍历

[client.py](../../../../04-PracticalImplementation/pagination/client.py) 会选择当前协议，并发送
`server/discover` 以询问服务器支持什么。选择某个版本时，SDK 也会提供一个
预填充的发现结果。仅凭这个本地结果
无法证明服务器收到了请求，因此客户端会检查并
使用实际响应。

随后，遍历过程会：

1. 不带游标请求第一页。
2. 处理返回的条目并读取其资源。
3. 原样 `next_cursor` 传递该值。
4. 仅在不存在下一游标时停止。检查条件为 `cursor is None`，因此
   空字符串游标会继续遍历。
5. 拒绝重复游标，以免陷入无限循环。

位于 `iter_pages(client)` 中的 [client.py](../../../../04-PracticalImplementation/pagination/client.py) 辅助函数实现了步骤 1、
3、4 和 5，并一次生成一页。

这个小型演示会累积十二个项目名称，以便清晰地输出。
对于大型数据集，应在循环内处理或生成每一页，而不是
保留所有条目。还应根据应用的预算，限制总页数、经过时间以及下游
资源读取量。

## 区分空游标与未提供游标

不带 `cursor` 的请求会要求第一页。带有
`cursor: ""` 的请求会要求服务器用空字符串标记的页面。
这是不同的请求，因此应区别处理。

该 [分页规范](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
规定：

- 客户端 <strong>必须</strong> 将游标视为不透明令牌。
- 空字符串是有效游标，因此 <strong>不得</strong> 将其视为结果
  结束。
- 客户端 <strong>应</strong> 将缺失的 `nextCursor` 视为结果结束。
- 无效游标 <strong>应</strong> 导致代码为 `-32602`.
- 的错误 <strong>客户端不得</strong> 假定页面大小固定。

该 [缓存规范](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
还规定，服务器 <strong>必须</strong> 对同一列表请求的所有响应页面 `cacheScope` 应用相同的
。

练习：在 Python 中，将游标与 `None`. `if not cursor` 比较，并且
`if cursor:` 都会将 `""` 视为“没有更多页面”，导致遍历提前停止
并悄悄丢弃列表的其余部分。在 TypeScript 中，应与
`undefined` 比较，而不是测试其真值。

这些 [分页测试](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 使用一个小型
测试服务器，其第一页的 `nextCursor` 为 `""`。测试会分别
检查每种情况：

| 测试 | 请求 | 验证内容 |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | 未提供游标 | 服务器返回第一页，其 `nextCursor` 为 `""`，表示后面还有结果。 |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | 服务器返回第二页，而不是第一页。 |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | 遍历过程不发送游标，然后发送 `""`，再发送 `page-3`，返回全部五个项目，并且每一页都具有相同的 `ttlMs` 和 `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | 先缓存第一页，然后 `cursor: ""` | SDK 客户端只缓存了不带游标的页面。带有 `""` 的请求仍会到达服务器。 |

如要自行检查测试，请将 `if cursor is None` 在 `iter_pages` 中改为
`if not cursor` 并运行测试。由于只获取了第一页，遍历测试会失败。
之后请撤销更改。

## 选择游标策略

| 数据 | 适用方法 | 重要限制 |
| --- | --- | --- |
| 不可变目录 | 精确的版本化书签 | 拒绝过期版本 |
| 变化中的表 | 稳定键加次级排序键 | 定义插入和/删除行为 |
| 固定在某一时点的快照报告 | 快照 ID 和最后一个键 | 使保留的快照过期 |
| 私有查询 | 受保护并与调用方绑定的状态 | 每页都重新授权 |

当多行具有相同的排序值时，次级排序键是一个额外的唯一值，
例如项目 ID，用于确保排序一致。

不透明并不意味着加密或无法猜测。游标不是身份验证凭证，
也不代表读取某个项目的权限。Base64 会将数据表示为文本，且很容易
解码；它并非加密。仅使用 Base64 既不能保证完整性，也不能保证
机密性。对于敏感数据，应将任何游标状态绑定到经过验证的
调用方、查询、排序顺序、数据集版本和过期时间。拒绝被篡改或
已过期的状态，避免在游标中放入机密信息。

对于数据库，应在数据源处应用排序、筛选和分页限制。
加载所有行后再切片并不能缓解内存压力。
不要假定目录的迭代顺序在分页请求之间保持稳定。

## 验证行为

这些 [协议测试](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) 使用实际的 SDK
客户端和子进程。它们会验证：

- 三个页面都有界、排序正确、内容完整且互不重叠。
- 最后一页没有后续游标。
- 重复请求第一页时结果具有确定性。
- 无效和过期游标会报错，而不会返回看似成功的页面。
- 可以读取已列出的资源；读取未知资源会失败。
- 当前结果类型和缓存字段均存在。

这些 [分页测试](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 会分别检查
未提供游标和空字符串游标，如
[区分空游标与未提供游标](#tell-an-empty-cursor-from-an-omitted-one).
所述。从此目录运行这两个文件：

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

设置好 [Inspector CLI](../README.md#inspector-cli-setup)后，运行：

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Inspector 的列表命令可以自动跟随游标并显示全部
十二个条目。请使用 SDK 测试检查各个包含四个条目的页面。

## 继续学习

**想一想：:** 为什么客户端必须将 `nextCursor` 原样传回？书签的含义由服务器
掌控；自行构造或修改书签可能会选中错误的
页面，或导致无效游标错误。

你已经遍历了三个有界页面，并了解到游标并不是
授权凭证。返回 [实践实现](../README.md)，或
继续学习 [最佳实践](../../08-BestPractices/README.md) 和
[案例研究](../../09-CaseStudy/README.md)。如需深入了解上下文管理，
请参阅可选的 [上下文工程](../../05-AdvancedTopics/mcp-contextengineering/README.md) 课程。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->