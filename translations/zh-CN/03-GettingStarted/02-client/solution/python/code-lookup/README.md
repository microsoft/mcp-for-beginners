# 可选练习：通过 stdio 在本地查找代码

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17** 和 **mcp==2.3.0**, 与
[Python 客户端设置](../README.md)中的配置相同。你还需要 Git。

创建一个临时 Git 仓库，明确选择该仓库，并使用 MCP
客户端发现并调用本地查找工具。无需云账户。
安装指定版本的依赖项后，此练习无需网络连接。

## 准备一个临时仓库

在此目录中，选择一个 <strong>全新且空的</strong> 文件夹。以下示例会创建一个名为
的文件夹 `lookup-fixture` 并放入你的系统临时目录中，同时将
仅复制其中捆绑的示例。如果该路径已存在，请另选一个路径。

PowerShell：

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS 或 Linux：

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

客户端会启动 `server.py` 并使用所选目录，发送一个真实的
`server/discover`、列出 `find_symbol`，并针对 `parse_config`调用它。
结果会指出其定义位于第 1 行，并指出其中第 6 行有一次调用，这些内容都位于
`load_config`。试着编辑这个临时 `example.py` ，然后重新运行客户端。
完成后，只删除你创建的临时文件夹。

## 了解边界

- 选择文件夹并不等于沙箱隔离。服务器进程拥有启动它的用户所具有的
  操作系统权限。请使用临时文件夹，
  运行任何服务器前先检查它，并在需要时采用操作系统级隔离。
- 此示例仅读取 `example.py` ，不会创建索引或缓存。
  其他本地代码查找服务器可能会写入索引或缓存。 `git init`
  本身会写入一个 `.git` 目录。
- 此客户端不会连接模型。连接了模型的客户端可能会将
  返回的源代码行发送给其服务提供商。启用此类集成前，请检查数据和权限；
  不要发送机密信息。
- 此工具会解析 Python 语法，但不会执行文件。它报告直接的
  名称调用，而不是完整或经过验证的调用图：别名、方法、
  动态调用、导入和运行时行为都需要单独分析。
  函数装饰器和默认值中的调用会归属于外层函数；如果没有外层函数，
  则归属于模块作用域。它最多读取 64 KiB，
  并拒绝符号链接形式的 `example.py`.

运行 [共享的 Module 03 Python 测试](../../../../tests/python/README.md)
以测试工具发现、调用和错误处理。作为社区示例，
[Sem](https://github.com/Ataraxy-Labs/sem) 是一个开源代码查找
服务器，可将相关思路应用于真实仓库。本练习不要求使用该服务器，也不
为其背书。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->