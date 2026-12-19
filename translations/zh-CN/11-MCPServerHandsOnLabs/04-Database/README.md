# 数据库设计与架构

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及可选的 Inspector **2.18.0**.
本课程中的 SQL 用于数据库设置，而不是独立的 MCP 服务器。
请完成
[设置](../03-Setup/README.md)；此外，现场练习还需要一个
可丢弃的 PostgreSQL 安装、pgvector， `psql`以及一个配置角色。

## 学习目标

- 设计多租户零售架构。
- 使用 PostgreSQL 和 pgvector。
- 配置 RLS 以实现数据隔离。
- 生成合成测试数据。
- 根据实测计划优化零售查询。
- 实施并验证备份/恢复流程。

## 创建连贯的零售数据模型

从头到尾阅读 [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) 再应用它。
它会创建六个带有租户键的表：

| 表 | 用途 | 重要关系 |
| --- | --- | --- |
| `stores` | 租户注册表 | `store_id` 主键 |
| `products` | 目录、价格和库存 | `(store_id, product_id)` |
| `customers` | 合成客户记录 | `(store_id, customer_id)` |
| `sales` | 带日期的客户购买记录 | 复合客户外键 |
| `sale_items` | 售出时的产品数量和价格 | 复合销售记录和产品外键 |
| `product_embeddings` | 搜索向量 | 复合产品外键 |

成交时的价格应存放在订单项中，这样之后目录价格变更就不会
改写历史收入。数值约束可防止价格和库存为负数，
以及销售数量为非正数。复合键可防止跨门店引用，
即使门店重复使用相同的数值型产品/客户 ID 也不例外。

所有六个表都启用并强制执行 RLS。SELECT 策略会将 `store_id`
与事务级本地设置进行比较；如果该设置
缺失/或为空，则不返回任何行。该 `mcp_reader` 角色仅获得 SELECT 权限。

## 配置一个可丢弃的实验数据库

使用一个已安装 pgvector 的隔离 PostgreSQL 环境，并配置
受密码保护的本地回环监听器或经批准的私有服务。不要启用
trust 身份验证、暴露共享主机或重复使用生产数据库。

作为操作员，创建一个 <strong>新的空专用数据库</strong> 并使用经批准的
数据库工具。例如，安装 PostgreSQL 的 `createdb` 和 `psql` 工具后，
先通过受保护的 libpq 配置选择目标主机和配置用户。配置身份需要具备
创建数据库、角色和扩展的权限。在共享集群上，先确认
角色名称
和 `mcp_reader` 尚未 `mcp_ingest` 被使用：角色是
集群级对象。

以下命令从 `solution`运行。请使用密码提示或受保护的
凭据文件，不要将密码嵌入命令中：

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` 通常在成功时不输出任何内容；每条 `psql` 命令都以
`COMMIT`结尾。任何命令失败时都应停止。这些文件会创建对象；它们不会删除
现有数据库，也不会悄悄覆盖之前的实验环境。由于强制 RLS 适用于普通所有者，种子数据需要由
配置超级用户导入。

在该专用集群中，创建一个非所有者登录角色，使其继承
`mcp_reader`。请使用交互式密码提示，不要提交 SQL 密码：

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

在 psql 中运行 `\password zava_app`，然后根据数据库访问策略，向其授予专用实验
数据库上的 CONNECT 权限。配置角色和数据导入角色应与
保持分离。请确认运行时登录角色无法 `zava_app`在
或 `public` 中创建对象；如果集群默认设置仍授予公共架构创建权限， `retail`请撤销该权限。
对于嵌入阶段，请创建一个

不同的 **登录角色，使其继承** ，并以交互方式设置其密码： `mcp_ingest`
该架构会向此组授予读取权限，并且仅允许对嵌入进行 INSERT

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

和 UPDATE，/同时使用限定到门店范围的写入策略。它不会向运行时登录角色授予对销售记录或
客户数据的写入权限，也不会授予其/成员资格。此登录角色仅用于
种子文件包含两家门店、三个产品、合成客户，以及总额已知的 `INGEST_DATABASE_URL`.

销售记录。它不包含
伪造的嵌入向量 <strong>请以</strong>. 专用配置超级用户的身份运行
；有意启用强制 RLS 并不意味着可以因此向运行时角色授予写入权限。
验证真实隔离

## 使用受限的运行时登录角色配置

，然后运行 `TEST_DATABASE_URL` 实时 RLS 测试
[。该测试会检查缺失的上下文、单连接池中的两家门店、并发](../solution/README.md#verify-real-postgresql-isolation).
请求、回滚清理以及被拒绝的写入操作。
离线事务模拟无法证明 RLS 正常工作。PostgreSQL 解析器也无法证明

pgvector 扩展确实存在，也无法证明角色授权和策略有效。请针对你自己的数据库运行
实时测试，以检查这些属性。
了解向量存储和索引

## 示例使用

、余弦距离和 HNSW 索引。这是 `vector(1536)`明确的架构选择，并不意味着所有模型的输出都如此。数据导入和
查询嵌入必须使用相同的部署
模型配置和维度。/生成向量前，请先查看
语义搜索 [。](../07-Semantic-Search/README.md) 余弦距离用于比较向量的方向。分层可导航小世界
（HNSW）
(是一种用于高效查找邻近向量的索引。) 有界销售查询使用了一个

索引。产品描述 `(store_id, sold_on)` 使用广义倒排索引
（GIN） (进行全文搜索。简单的) 混合排名组合查询可能不会
以最佳方式使用文本
或向量索引；小型实验中可保留精确排名，/之后再基于真实数据评估候选检索
融合和按租户选择的执行计划。/在测试数据库中，对具有代表性的只读查询使用

。在索引前后比较执行计划和结果。不要强制设置 `EXPLAIN (ANALYZE, BUFFERS)` ，不要在普通连接池
连接上设置特权服务器参数，也不要在未经测量的情况下宣称吞吐量数据。/备份与恢复练习
`enable_seqscan=off`使用经批准的
工具，仅以自定义格式备份你的专用实验数据库。使用

## 和

将其恢复到另一个空的可丢弃数据库中，并在出现错误时停止。角色属于集群级对象；应有意重新创建受限角色的 `pg_dump`成员关系，并在恢复后检查授权。
对照恢复后的数据库，验证行数、已知收入总额、向量维度、无上下文时的 RLS 拒绝行为，以及获授权门店的查询结果。仅仅在磁盘上存在文件 **并不代表恢复测试成功。请将备份文件视为敏感数据加以保护，并遵循组织的保留策略。** 检查理解情况：运行时登录角色不得拥有这些表，也不得绕过 `pg_restore`
RLS。种子数据中，西雅图两件雨衣的收入为
；

实时测试会针对真实数据库验证这一点。
所学内容
架构完整性、最小权限、RLS 和事务范围相互配合，
共同发挥作用。

上一课：设置
下一课：服务器实现 `"160.00"` 必填
已批准

## 不同的

角色
命令 [在](../03-Setup/README.md) |
[数据库](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->