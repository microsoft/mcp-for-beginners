# Java 中的 URL 模式 elicitation 客户端

> 本课面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

这是 `url_client.py`的 Java 移植版，也就是本课
[URL 模式实验](../../README.md#run-the-url-mode-lab)中的客户端。它仅使用官方
API (`io.modelcontextprotocol.modern`) ，并且
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
与 Python `url_server.py`通信。本实验没有 Java 服务器。

客户端会显示服务器名称、完整 URL 和目标主机，然后
在打开任何内容之前征求同意。它绝不会向该 URL 本身发送请求，而且
只有重试原始 `tools/call`.

## 先决条件

- Temurin JDK 25 (已使用 25.0.5.1+2 检查) 以及 Maven 3.9.x。
- 该 [Python 解决方案](../python/README.md) 环境会运行
  `url_server.py` 以及一致性检查。

## 构建和测试

在 `solution/java`:

```powershell
mvn -B -ntp verify
```

预期 `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` 和
`BUILD SUCCESS`。构建会写入 `target/url-client.jar`.

## 运行

通过 STDIO，客户端会启动 `../python/url_server.py` 并使用 `python` 来自
你的 `PATH`。激活 Python 环境，然后在 `solution/java`:

```powershell
java -jar target/url-client.jar
```

添加 `--python <path>` 以使用其他解释器， `--no-browser` 以打印
URL 而不是打开浏览器，或 `--city` 以更改城市。

输入 `open`。默认浏览器会打开页面。以 `local-process`,
身份登录，输入一个虚构的密钥，例如 `demo-key-12345`，然后选择 <strong>连接</strong>. 返回
终端并按 Enter。

对于 HTTP，在 `solution/python` 中激活环境后启动服务器：

```powershell
python -W error url_server.py --http
```

然后，在 `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

的另一个终端中，客户端会发送 `Bearer local-alice`，因此请以 `local-alice`.
身份登录页面。这次运行使用了 `--no-browser`，并在浏览器
步骤完成前按了一次 Enter。每次运行的端口和链接 ID 都不同：

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

重启服务器，再次运行客户端，然后输入 `decline` 以查看明确的
非成功结果：

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## 与 Python 客户端核对一致性

激活 Python 环境后，在 `solution/java`中构建完成后：

```powershell
python -W error parity_check.py
```

预期 `Ran 6 tests` 和 `OK`。每个场景都会启动一个全新的 `url_server.py`,
，因为服务器会记住已连接的密钥。脚本会输入用户的
答案并充当浏览器：它加载页面，然后提交表单，并使用
页面自身的 `Origin`。不会打开真实浏览器。测试证明：

- `test_http_open_connect_and_retry`：屏蔽端口和链接 ID 后，
  Java 和 Python 的对话记录完全相同。两者都会显示征求同意、提前
  重试、浏览器步骤，然后 `complete:`.
- `test_http_decline`：对话记录完全相同，并以 `error: decline:`.
- `test_http_unrecognized_answer_cancels`结束：对话记录完全相同；
  无法识别的答案会取消操作，且绝不会打开浏览器。
- `test_stdio_open_connect_and_retry`：STDIO 下的对话记录完全相同，包含
  这次 `local-process` 登录。
- `test_unknown_result_type_is_invalid_not_complete`：代理会将
  最终结果 `resultType` 更改为 `mystery`，而 Java 客户端会报错，而不是
  打印结果。
- `test_known_gap_absent_result_type_is_accepted_as_complete`：代理会移除
  最终结果 `resultType`，而 Java 客户端会将结果视为已完成并接受。
  请参阅 [Java SDK 在此处的功能与限制](#what-the-java-sdk-does-and-doesnt-do-here).

中的 JUnit 测试 `UrlClientTest` 涵盖 URL 检查、控制字符
和相似字符的转义、征求同意，以及不会重复打开链接。

## 练习步骤与证据

以下是本课 Java 一致性练习的六个步骤。

1. **在每次请求中 `elicitation.url` 声明.** 客户端只注册
   使用 `ToolSpec.urlElicitation`的 URL 处理程序，SDK 会根据已注册的处理程序构建每个
   请求的客户端功能。 `url_server.py`
   会拒绝缺少 `elicitation.url` 的请求，并在创建 `-32021` 之前要求
   链接，因此首次调用和提前重试都能验证这一点。
2. **显示服务器、完整 URL 和主机，然后征求同意.** 请参阅
   `UrlModeUser.consent`；对话记录与 Python 客户端的相符。
3. **仅在 `open`.** 之后才打开 `open` 会调用 `java.awt.Desktop.browse` (，否则
   会使用 `--no-browser`)打印 URL。客户端没有任何会向该 URL 发送
   请求的代码路径。 `onlyOpenStartsTheBrowser` 负责检查同意规则。
4. **重试原始调用.** 每次 `callOnce()` 都会发送一个新的 JSON-RPC 请求
   并使用新的 ID。重试会保留相同的参数、完全相同的 `requestState`,
   和 `inputResponses.connect`。服务器接受密封状态，该状态会
   绑定到调用者和参数，并完成请求。
5. **拒绝未知的 `resultType`.** SDK 会执行此操作，正如
   `test_unknown_result_type_is_invalid_not_complete` 所示。缺少
   `resultType` 的情况是已知缺陷，接下来会说明。
6. **打印与 Python 客户端相同的行.** 四项对话记录测试
   会比较完整输出，包括 `complete:` 和 `error: decline:` 行。

## Java SDK 在此处的功能与限制

- **是否会:** `ToolSpec.callOnce()` 返回一个 `CallToolResult` 或一个
  `InputRequiredResult`，因此客户端会自行运行各轮交互，并像 Python 客户端一样打印每一
  `input_required` 行。 `call()` 本可以通过已注册的处理程序
  替你运行这些交互轮次；请参阅
  [自行运行交互轮次](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **是否会:** 每个请求只声明具有对应处理程序的 elicitation 模式。此客户端只声明 URL 模式。Python 客户端同时声明表单模式
  和 URL 模式，因为它的 SDK 会为一个回调同时声明这两种模式。
  是否会
- **缺少:** 时拒绝请求 `resultType`。从 2026-07-28 起，结果
  会包含 `resultType`，客户端会将缺少该值视为 `complete` ，仅
  对于使用较早版本的服务器如此。Java SDK 2.2.0 会将缺少的值解码为
  `complete` ，无论服务器版本如何；解码后的记录不会说明该值是否
  缺失，因此此客户端无法添加这项检查。 `url_client.py` 会拒绝该结果。
- **有意采用不同设计:** 终端输入结束会被视为 `cancel`.
  。Python 客户端会以 `EOFError`.
- **结束，设计有所不同:** 客户端使用 `java.net.URI`解析 URL，这比 Python 的
  更严格。它会取消 `urlsplit`无法解析的 URL。 `URI` 它会从原始 authority 中读取主机，因此非 ASCII 主机仍会触发
  Punycode 警告。
  未验证
- **使用:** 打开真实浏览器。自动化 `Desktop.browse`检查使用
  ，因此不会启动浏览器。 `--no-browser`未涵盖
- **未涵盖:** Java URL 模式服务器、表单模式、Tasks 及其他
  扩展。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->