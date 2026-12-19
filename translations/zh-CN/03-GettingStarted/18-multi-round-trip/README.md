# 多轮往返用户输入

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

请求用户选择笔记样式，但不保留原始工具请求
已打开。服务器返回 `input_required`；客户端获取用户决定后，
使用新的请求 ID 重试。该工具仅预览文本：它不会调用
模型、保存文件或执行现实世界中的操作。

## 学习目标

- 在每个请求的客户端功能中声明表单引出功能。
- 识别 `input_required`, `inputRequests`以及受保护的 `requestState`.
- 使用 `inputResponses` 和新的 JSON-RPC ID 原样回显状态。
- 处理接受、拒绝、取消、格式错误的回答以及过期状态。
- 将后续操作绑定到调用方及其参数，但不要声称这能防止重放，
  也不要将用户输入视为授权。
- 拒绝 `resultType` 客户端无法识别的
  值，而不是将其视为已完成。
- 使用 URL 模式引出功能收集机密：显示确切的目标地址、征求同意、绝不预先获取，并重试原始请求以获取结果。
  并重试原始请求以获取结果。

## 先决条件

完成 [客户端课程](../02-client/README.md) 和
[无状态请求](../17-stateless-core/README.md)。选择一种实现：

| 语言 | 运行时 | 固定版本的 SDK | 说明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解决方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | 模块化包 2.4.0；Node 适配器 2.1.2 | [TypeScript 解决方案](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404， `net10.0` | `ModelContextProtocol` 以及 ASP.NET Core 集成 2.4.1 | [C# 解决方案](solution/dotnet/README.md) |

无需云资源或模型凭据。这些是仓库
锁定的目标版本，并非最早支持的版本；请参阅
[最低支持版本表](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java 只有 URL 模式客户端；请参阅
[对等练习 (Java)](#parity-exercise-java)。此处未实现 Rust；
缺少 Rust 实现并不意味着 SDK 存在功能限制。

## 运行并观察交互

按照对应语言的 README 操作。默认情况下，客户端会启动一个真实的 STDIO 服务器。
使用 HTTP 时，启动服务器并传入 `--http`，然后传给客户端。
`--url http://127.0.0.1:8018/mcp` 传给客户端。

| 阶段 | 实际行为 |
| --- | --- |
| 输入前 | 客户端调用 `preview_note` 时附带 `topic: "MCP"` 以及表单引出功能元数据。 |
| 需要输入 | 服务器使用 `resultType: "input_required"`完成该请求，返回一个 `style` 输入请求，其方法为 `elicitation/create`，并附带受保护的后续操作状态。 |
| 用户决定 | 客户端会询问用户是否 `brief`, `detailed`, `decline`，或 `cancel`。无法识别的输入不代表批准。服务器不会主动推送请求。 |
| 重试 | 客户端使用相同参数、新的 JSON-RPC ID、确切的 `requestState`，以及 `inputResponses.style`再次调用同一工具。所有必需的元数据都会再次发送。 |
| 完成 | 服务器验证状态和回答，然后返回 `resultType: "complete"`。接受 `brief` 会生成 `brief note about MCP`；拒绝或/取消会返回错误结果，不包含笔记。 |

Python 和 TypeScript 明确展示了两次调用。C# 使用其 SDK 的
引出功能处理程序和自动重试；线路测试会验证新的 ID、
未变更的状态、参数和输入响应，而非对此想当然。

未提供该功能时请求表单输入会返回 `-32021`。Python 和 C#
会在每次工具调用时明确检查。TypeScript 的引出功能辅助函数会在返回输入请求时进行检查，
包括因缺少回答而重新提示的情况。它不会要求已完成的预览必须使用引出功能。所有三个
SDK 客户端都会在重试时继续声明表单功能。
SDK 客户端都会在重试时继续声明表单功能。

### 检查 `resultType` 再采取行动

《 [基本协议](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
》对结果规定了三条规则：

- 结果 <strong>必须</strong> 包含 `resultType`。在修订版 2026-07-28 中，服务器
  如果省略该字段，就会发送无效结果。
- 客户端无法识别的 `resultType` 值 <strong>必须</strong> 被视为
  无效。支持的集合包括核心值、 `complete` 以及
  `input_required`通过
  功能声明的扩展值。本客户端未声明任何扩展。
- 客户端 <strong>必须</strong> 将缺少 `resultType` 仅视为 `complete` 的情况
  ，以向后兼容较早协议修订版中的服务器；这些服务器
  不会发送此字段。

在 2026-07-28 `resultType` 连接上，Python SDK 会拒绝缺少
的工具结果，但会接受诸如 `"mystery"`这样的未知字符串。Python
客户端通过一项小型 `known()` 检查弥补了这一缺口；检查失败时会抛出错误，
而不是打印结果。 `test_result_type.py` 会针对
真实服务器验证这两种情况。

## 保护后续操作状态

> [!WARNING]
> HTTP 模式使用公开的教学身份 `Bearer local-alice` 和
> `Bearer local-bob`。它们不构成生产环境身份验证：其他本地
> 用户可以冒充任一身份。监听器绑定到 loopback、限制 Host，
> 并拒绝浏览器 Origin 标头。不要将其公开或通过隧道暴露。

服务器在此本地边界处推导身份，绝不从 `clientInfo`
或工具参数中获取。STDIO 使用进程边界， `local-process`.
生产部署需要经过独立验证的凭据以及逐次调用的
授权。

| 实现 | 状态保护 |
| --- | --- |
| Python | `RequestStateSecurity` 使用随机的进程本地密钥、过期时间、SDK 请求绑定和调用方绑定回调。 |
| TypeScript | `createRequestStateCodec` 使用随机密钥和过期时间；签名的 method/调用方绑定以及受保护的工具/topic 值会在重试时进行检查。令牌经过签名， <strong>而非加密</strong>. |
| C# | 使用 ASP.NET Core 临时性、限时数据保护；在重试时检查受保护的调用方、方法、工具和 topic。密钥不会写入用户配置文件。 |

状态会在十分钟后过期。测试将 `SAMPLE_STATE_TTL_SECONDS=1` 设为
以便无需长时间等待即可测试过期。所有实现都会在重启时丢失密钥。
真正的多实例部署需要安全共享的密钥以及
一致的身份边界。

令牌应对客户端保持不透明，不要在其中放入机密。完整性保护和
过期机制并不会使令牌只能使用一次。测试会故意重放有效的
后续操作，并收到相同的无害预览。可变更状态的工具则
需要持久化的、绑定调用方的幂等机制，或以事务方式消费随机数。
输入验证和用户同意不能替代授权。

## 验证行为

每种语言都会使用其真实 SDK 服务器运行相同的五项测试。这些测试涵盖
两种传输方式、实际 SDK 客户端、已声明的功能、接受/拒绝/
取消、无效样式、缺少回答、篡改、调用方/topic 更改、
过期和安全重放。一个转发 HTTP 记录器会检查 SDK 客户端是否使用
新的重试 ID 并原样回显状态。测试只向测试启动的客户端提供确定性回答；
普通客户端会等待用户选择。

使用 Inspector 2.18.0 的现代模式发现每台服务器并列出 `preview_note`.
记录在案的 Inspector 2.17.0 检查涵盖了 **工具发现，**, 而非交互式 MRTR
完成流程；完整输入交互请使用 SDK 客户端或测试。

HTTP 测试只有在服务器对真实的 `server/discover`
请求作出响应后才会启动。共享的 `readiness.py` 辅助函数会采用退避重试，最多等待 20
秒，然后以最后一次错误失败，因此机器速度较慢不会导致
误报失败。服务器也会在打印 URL 之前开始监听。

## 在浏览器中询问，且不暴露凭据

表单就像当面回答接待员的问题：接待员
会听到你的回答并转达。URL 模式则像接待员指引你
进入银行的私人隔间。你在隔间中输入 PIN，
接待员听不到。你回来后，接待员会再次询问银行，银行会告知你是否已完成。
你回来后，接待员会再次询问银行，银行会告知你是否已完成。

在本实验中，接待员是 MCP 客户端，隔间是服务器托管的一个小页面，
位于 `127.0.0.1`上；再次询问则是重试原始工具
调用。该 `demo_forecast` 工具需要一个虚构的 API 密钥，才能返回
虚构的天气预报。密钥不会传给客户端、写入其日志或交给模型。
本部分仅使用 Python 实现。

### 选择表单模式或 URL 模式

| | 表单模式 (`preview_note`) | URL 模式 (`demo_forecast`) |
| --- | --- | --- |
| 服务器发送 | `mode: "form"`, `message`以及 `requestedSchema` | `mode: "url"`, `message`以及 `url`；不包含字段 |
| 用户回答 | 在客户端自己的界面中 | 在服务器页面上的浏览器中 |
| 客户端返回 | `accept` 并附带 `content`, `decline`，或 `cancel` | `accept` (仅表示同意), `decline`，或 `cancel`；不包含内容 |
| 谁能看到回答 | 客户端，然后是服务器 | 仅服务器 |
| 适用于 | 非敏感选择，例如笔记样式 | 密码、API 密钥、访问令牌、支付凭据 |
| 客户端选择启用 | `elicitation.form` (一个空的 `elicitation` 对象也表示表单模式) | `elicitation.url` |

> [!IMPORTANT]
> 服务器 <strong>不得</strong> 使用表单模式请求密码、API 密钥、访问
> 令牌或支付凭据，并且 <strong>必须</strong> 对这些信息使用 URL 模式
> ([引出功能：用户交互模型](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> 即使是演示，也绝不要在表单中添加密码字段。

### 跟踪交互过程

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **选择启用.** 客户端在每个请求中声明
   `{"elicitation": {"form": {}, "url": {}}}` ，位于
   `_meta["io.modelcontextprotocol/clientCapabilities"]`中。服务器 <strong>不得</strong>
   发送客户端不支持的模式
   ([功能](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   如果没有 `url`，服务器会返回错误 `-32021` ，并且
   `data.requiredCapabilities` 不会创建链接。不会回退到表单模式，
   因为机密不能使用表单模式。只要传入任何
   ，Python SDK 就会同时声明两种模式 `elicitation_callback`，因此 `url_client.py` 会取消
   它无法呈现的表单请求。
2. **以不透明方式关联.** 链接以一个随机的 32 字符 ID 结尾。它不包含
   用户名、城市或密钥。服务器会在自身内存中保存所有者和过期时间，并将同一 ID 放入
   ，其中 `requestState`会进行密封，因此 `MCPServer` 客户端无法读取或更改它。
   客户端无法读取或更改它。
3. **征求同意.** 客户端会显示发起请求的服务器、请求原因、
   完整 URL 和突出显示的主机名，还会针对 Punycode、文本
   先于 `@`以及非 HTTPS 页面显示警告。只有 `open` 才会打开浏览器；任何其他
   回答都会取消操作。客户端绝不会获取 URL 或其元数据。
4. **在带外完成.** 该页面只接受发起请求的同一用户提供的密钥，
   只接受来自页面自身源的请求，并且仅接受一次。
5. **通过重试获取结果.** `accept` 表示“我已同意”，而不是“我已完成”。
   客户端会重试原始 `tools/call` 请求，并使用新的 JSON-RPC ID、
   相同的参数、确切的 `requestState`以及 `inputResponses.connect`.
   服务器会检查自身存储。如果页面尚未完成，服务器
   会返回另一个 `input_required` 并附带相同链接，客户端不会
   再次征求同意
   ([URL 模式请求](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

修订版 2026-07-28 移除了 `notifications/elicitation/complete` 以及
`elicitationId` 字段。客户端通过重试原始请求来获知结果；需要关联重试的服务器会将自己的标识符放入
中。
`requestState` ([变更日志第 11 项](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
不要等待完成通知。

### 运行 URL 模式实验

在 `solution/python`中，使用来自
[Python 解决方案](solution/python/README.md) 的环境：

```powershell
python -W error url_client.py
```

输入 `open`。默认浏览器会打开该页面。以 `local-process`,
输入一个虚构密钥，例如 `demo-key-12345` (8-64 个字母、数字、连字符或
下划线)，然后选择 <strong>连接</strong>. 返回终端并按 Enter。
每次运行时，端口和链接 ID 都不同：

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

如果在完成之前按下 Enter，会看到第二个
`input_required` 行，并且 `The server says the browser step isn't finished yet.`
再次运行并输入 `decline` 即可看到明确的非成功结果：

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

使用 `--no-browser` 打印 URL，而不是打开浏览器。对于 HTTP，
在一个终端中运行 `python -W error url_server.py --http` ，并在
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` 另一个终端中运行
客户端会发送 `Bearer local-alice`，因此请以 `local-alice`.
这些教学用登录是公开的；实际页面会使用自己的登录方式，例如
OpenID Connect 会话。

### 实验如何满足安全规则

除非另有说明，所有规则均来自
[征询页面](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
。

| 规则 | 强度 | 在本实验中的实现 |
| --- | --- | --- |
| 显示哪个服务器正在请求信息 | 客户端 <strong>必须</strong> | 提示会注明服务器及其传输方式。 |
| 提供明确的拒绝和取消选项 | 客户端 <strong>必须</strong> | `decline` 和 `cancel` 都会显示在提示中； `cancel` 等待期间也是如此。 |
| 不要预取 URL 或其元数据 | 客户端 <strong>不得</strong> | 客户端从不连接该页面；测试会统计每个页面请求。 |
| 未经明确同意，不要打开 URL | 客户端 <strong>不得</strong> | 只有 `open` 才会启动浏览器。 |
| 在征得同意前显示完整 URL | 客户端 <strong>必须</strong> | `Full URL:` 行，并对非 ASCII 字符进行转义。 |
| 突出显示域名；对 Punycode 发出警告 | 客户端 <strong>应</strong> | `Destination: >>> host <<<` 以及警告。 |
| 打开 URL，使客户端和模型无法看到内容或输入 | 客户端 <strong>必须</strong> | 由系统浏览器打开；客户端从不读取该页面。 |
| URL 中不得包含终端用户数据或预先验证的访问凭据 | 服务器 <strong>不得</strong> | 链接中只包含随机 ID；页面仍要求登录。 |
| 完成步骤的用户必须是发起步骤的用户 | 服务器 <strong>必须</strong> | 页面登录的用户必须与创建链接的调用方匹配。 |
| 将征询绑定到客户端和用户身份 | 服务器 <strong>必须</strong> | 链接和密封的 `requestState` 都绑定到调用方。 |
| 凭据不会经过客户端传输；服务器不会将凭据发送给客户端 | <strong>必须</strong> ([OAuth 流程部分](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | 工具结果只说明密钥仍保留在服务器上。 |
| 处理拒绝和取消 | 服务器 <strong>必须</strong> | 服务器会丢弃链接并返回错误结果。 |
| 开发环境之外使用 HTTPS | 服务器 <strong>应</strong> | 回环 HTTP 仅用于本实验。 |

这些选择是练习内容，而非协议规则：每个链接只能使用一次，并且
在十分钟后随请求状态一起过期；页面会检查 `Host`
和 `Origin` 并发送 `no-store` 以及限制性内容安全策略。
URL 模式会连接第三方服务；它不是登录 MCP 服务器。
服务器 <strong>不得</strong> 依赖 URL 模式来授权用户访问自身。

### 验证 URL 模式

在 `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

预期 `Ran 27 tests` 和 `OK`。测试通过注入的回调为用户作答，
并使用本地 HTTP 客户端模拟浏览器，因此不会有真正的浏览器
打开。

| 已验证的内容 | 测试位于 `test_url_mode.py` ，除非另有说明 |
| --- | --- |
| 本地选择加入 | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| 确切的目标地址和同意 | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| 不预取 | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| 不透明的关联信息 | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| 密钥不会传到客户端 | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| 重试以获取结果；不 `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| 表单与 URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| 拒绝会产生明确的非成功结果 | `test_decline_discards_the_link_and_a_replay_starts_over` |
| 同一用户发起并完成 | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| 未知项 `resultType` 无效 | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### 一致性练习 (Java)

将 URL 模式客户端移植到 Java SDK 的现代 API
(`io.modelcontextprotocol.modern`)。示例答案位于
[Java URL 模式客户端](solution/java/README.md)。它仅是客户端；会与 Python
通信 `url_server.py`.

1. 在每个请求的客户端能力中声明 `elicitation.url` 。
2. 当工具返回 `input_required` 并附带 URL 模式请求时，打印
   服务器名称、完整 URL 和主机，然后读取 `open`, `decline`，或
   `cancel`.
3. 仅在 `open`之后打开 URL，并通过 `java.awt.Desktop.browse` 或
   打印出来。不要从客户端向其发送任何 HTTP 请求。
4. 重试原始 `tools/call` ，使用新的请求 ID、相同的
   参数、确切的 `requestState`以及 `inputResponses.connect`.
5. 拒绝任何 `resultType` 不属于 `complete` 或 `input_required`.
6. 将其指向 `url_server.py --http` 并检查打印出的
   `complete:` 和 `error: decline:` 行是否与 Python 客户端相同。

示例答案包含 4 个 JUnit 测试，并且 `parity_check.py` 运行 6 个场景
，逐行比较 Java 和 Python 的输出记录。仍有一个差异：
Java SDK 2.2.0 接受不包含 `resultType` 的结果，并将其视为 `complete`，即使结果来自
2026-07-28 服务器也是如此；一致性测试记录了这一点。打开真实浏览器的行为
<strong>尚未验证</strong>; 自动化检查使用 `--no-browser`.

## 此方案取代的内容

征询使用当前的
[MRTR 模式](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
它不会将已弃用的 Sampling 或 Roots 负载变成推荐使用的 API。
对于模型生成，请使用现有的
[直接提供商客户端](../03-llm-client/README.md) ，或
[直接调用模型 (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
对于上下文，请使用 [列入允许列表的文档参数](../17-stateless-core/README.md).
参见 [其中说明第 3.14 课迁移了](../14-sampling/README.md) 和
[已弃用的注册表](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## 来源溯源

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  和 `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR 指南](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  和 `packages/server/src/server/requestStateCodec.ts`
  ([源代码](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  和 `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([源代码](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URL 模式使用已安装的 `mcp==2.3.0` 类型 `ElicitRequestURLParams` 以及
  `InputRequiredResult` (`mcp_types/_types.py`)。客户端能力来自
  ， `ClientSession` (`mcp/client/session.py`)它声明表单和 URL
  模式，并且只要设置了 `elicitation_callback` ，就会同时声明这两种模式。
- 规范： [征询](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [多轮往返请求 (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` 规则](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  和 [更新日志](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

记录的运行和局限性见 [迁移报告](../../working/mcp-2026-07-28-migration.md).
返回 [模块学习路径](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->