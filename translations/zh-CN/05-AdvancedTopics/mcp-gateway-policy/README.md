# 网关策略：根据网关实际转发的请求进行授权

> 本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

许多 MCP 部署会在服务器前面放置一个网关。网关负责路由、
限制速率并授权流量，通常不会解析 JSON。自
2026-07-28 起，HTTP 客户端会将 JSON-RPC 方法、工具或资源名称，
以及选定的工具参数复制到 HTTP 标头中，以便网关
以较低成本完成这些工作。这些标头是客户端提出的声明，而非事实。在本实验中，
你将构建一个网关，用于证明标头与正文相符、验证
令牌，然后根据令牌和它要转发的正文进行授权，而不是
仅依据标头。

把它想象成办公楼的前台。访客贴纸上写着“3 楼，
与 Sam 会面。”保安会检查贴纸是否与访客登记簿中的预约相符，
检查你的身份证，然后根据预约和身份证作出决定。贴纸与预约不符，
就得回到前台重新办理；单靠贴纸
永远打不开任何门。

## 学习目标

- 检查 `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`，以及 `Mcp-Param-*`
  是否与 JSON-RPC 正文相符；如果不匹配，则返回 HTTP 400 和 `-32020`.
- 为非机密工具参数添加 `x-mcp-header`，并识别规范禁止的
  注解。
- 将身份验证 (签名、颁发者、受众、有效期) 与
  授权 (范围)分开处理，并证明投影后的标头永远不会授予访问权限。
- 返回一个 `403 insufficient_scope` 质询，然后执行有界的逐步授权流程，
  请求所需范围的并集，并处理用户拒绝的情况。
- 传递 W3C `traceparent`, `tracestate`以及 `baggage` ，穿过 MCP 跳转传递给
  下游提供商，并在途中丢弃敏感信息。
- 使用新的请求 ID 和相同的
  操作键，重试响应丢失的写入，以确保只执行一次写入。

## 先决条件

完成 [OAuth 保护的 MCP 问候示例](../mcp-oauth2-demo/README.md),
[路由 MCP 工具请求](../mcp-routing/README.md)和
[无状态请求与显式句柄](../../03-GettingStarted/17-stateless-core/README.md).
此 [CIMD 授权示例](../../02-Security/samples/cimd-dcr-auth/README.md)
介绍了本实验所依据的标头检查和 RFC 9207 检查。

| 语言 | 运行时 | 固定版本的 SDK | 说明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解决方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` 和 `@modelcontextprotocol/client` 2.4.0 | [TypeScript 解决方案](solution/typescript/README.md) |

你不需要云订阅、真实身份提供商或生产环境凭据。所有内容都在
本地运行， `127.0.0.1` 并使用本地颁发者，其签名
密钥特意公开，因此切勿重复使用。本课程最后的 Azure API Management 策略
是可选且未经测试的扩展练习。

## 请求流转过程

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

每种解决方案都包含相同的四个部分：

| 部分 | Python | TypeScript | 作用 |
| --- | --- | --- | --- |
| 网关 | `gateway.py` | `src/gateway.ts` | 验证、进行身份验证和授权、记录一个 span，并转发它检查过的原始字节。 |
| MCP 服务器 | `server.py` | `src/server.ts` | 公开 `get_forecast(region)` 和 `book_slot(operation_key, region, slot)`，重新检查范围，并调用提供商。 |
| 宿主客户端 | `client.py` | `src/client.ts` | 镜像标头、逐步申请范围、传播跟踪上下文，并安全地重试响应丢失的请求。 |
| 实验颁发者 | `tokens.py` | `src/tokens.ts` | 签发并验证 HS256 令牌，并模拟同意流程和代码交换。 |

## 运行实验

在 [`solution/python`](solution/python/README.md)目录中安装固定版本的 SDK，然后
运行宿主客户端。它会在空闲的 loopback 端口上启动提供商、MCP 服务器和网关。
预期输出：

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

预期输出：

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| 输出 | 说明 |
| --- | --- |
| `tools/list` | 两个工具都没有被排除，因此它们的 `x-mcp-header` 注解均有效。 |
| `same_trace` | 服务器的 span 与宿主的跟踪 ID 相同。 |
| `provider hop` | 宿主发送了 `tenant=contoso,user.email=alice@example.com`。只有获准列表中的 `tenant` 成员到达了提供商。 |
| `step-up consent` | 令牌包含 `forecast:read`。 `book_slot` 质询请求了 `slots:book`，客户端则请求了两者的并集。 |
| `book_slot` | 网关在预约提交后丢弃了第一个响应。重试使用了新的请求 ID 和相同的操作键，因此存储层重新返回了该预约，而没有再次创建预约。 |

TypeScript 解决方案仅包含测试。在
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## 目录中

检查路由标头是否与正文相符
Streamable HTTP 客户端会在每个 POST 请求中发送这些标头。网关可以

| 不解析 JSON 就读取它们，因此必须先验证它们是否属实。 | 标头 | 正文来源 |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | 必需项 |
| `Mcp-Method` | `method` | 每个请求 |
| `Mcp-Name` | `params.name` | `tools/call` 每个请求 `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

以及 `tools/list` 像 `server/discover`或
`Mcp-Name`这样不指向任何内容的方法没有

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

，网关会接受该请求：
从一个有效请求开始，只修改一处，网关就会在
[转发任何内容之前拒绝它。这些与](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
安全示例中的相同负面测试用例

| 发给其服务器： | 对有效请求所做的修改 | 结果 |
| --- | --- | --- |
| Python 测试 `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| 删除 `Mcp-Method: tools/list` 发送 `tools/call` 并附带一个 | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| 正文 `tools/call` 发送 `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| 时不带 `resources/read` 发送 `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| 并附带 `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| 删除 `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` 发送 `data.supported` | `test_older_protocol_version_rejected_400_32022` |

并附带 `tools/list` 上面的有效 `Mcp-Name`请求，没有
`test_tools_list_without_mcp_name_passes`.

，是 `resources/read`, `Mcp-Name` 对于
`Mcp-Name: forecast://regions`会携带 URI，例如
。无法以纯 ASCII 形式传输的值使用 `=?base64?...?=` 占位符，网关会在比较前对其解码。

网关按固定顺序执行检查，每次检查失败都会终止
请求，不会转发任何内容：

1. 拒绝浏览器 `Origin` (403)、非 JSON 正文 (415)或超过
   64 KB 的正文 (413).
2. 验证 bearer 令牌 (401).
3. 解析一个 JSON-RPC 请求 (`-32700` 或 `-32600`).
4. 拒绝重复的路由标头、缺失的 `MCP-Protocol-Version`
   (`-32020`)，或网关不支持的版本 (`-32022`).
5. 检查 `Mcp-Method` 和 `Mcp-Name` 是否与正文相符 (`-32020`).
6. 在网关策略中查找工具或方法。未列出的任何内容都会被拒绝。
   403 `access_denied`.
7. 检查每个 `Mcp-Param-*` 标头是否与工具参数相符 (`-32020`).
8. 检查范围 (403 `insufficient_scope`).
9. 记录网关 span，并转发已验证的字节。

与正文不符的标头会导致返回 HTTP 400 和 JSON-RPC 错误，
例如：

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## 使用 `Mcp-Param-Region`

镜像非机密参数 `Mcp-Param-{Name}`
服务器可以要求客户端将工具参数复制到一个

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` 标头中。天气预报区域并非机密，因此 Python 服务器会为其添加注解：
`Mcp-Param-Region: north` 然后返回此属性架构，客户端会在每次调用时发送

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

。
如果注解值为空、不是 RFC 9110 令牌，或与另一个注解（不区分大小写）重复，则规范会将该注解视为无效。
在 `number`, `object`或 `array` 参数上，或者在通过
访问的属性上，这种注解也无效。 `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
和 `$ref`。客户端必须从工具列表中移除带有无效注解的工具。
Python SDK 更进一步，会拒绝注册该工具。

> [!IMPORTANT]
> 代理、负载均衡器和日志都可能看到标头值。切勿为
> 密码、API 密钥、令牌或个人数据添加注解。规范指出，服务器
> <strong>不应</strong> 这样做。

网关还会转发它无法识别的 `Mcp-Param-*` 标头，这是
规范要求的；但该标头永远不会影响策略决策。

## 先进行身份验证，再根据正文授权

网关执行两项独立检查，并且测试分别覆盖每项检查的失败情况。
。

<strong>身份验证</strong> 回答“谁在调用？”网关会验证
签名、 `iss`, `aud`，以及 `exp`。即使来自其他颁发者的令牌包含所有范围，也会验证失败；
为其他资源签发的令牌也会验证失败，
因为受众必须是此网关的 URL。两种情况都会返回 401 `invalid_token`.
没有令牌的请求会返回 401，且不带错误代码，另外还会提供 `scope` 和
`resource_metadata` ，让客户端知道从何处开始：

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

<strong>授权</strong> 回答“此调用者可以执行正文要求的操作吗？”网关会
从正文中读取工具名称， (并在确认标头与其相符后，) 再
查找所需的范围。 `slots:admin` 意味着 `slots:book`，因为
服务器必须考虑范围层级。缺少范围时，网关会返回一个质询，其中列出操作所需的所有范围：
。

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

投影后的标头永远不会授予访问权限。如果请求的标头指定
`get_forecast` ，而正文调用的是 `book_slot` ，请求会在运行任何范围逻辑之前
因标头检查失败。调用者的身份仅来自令牌中的 `sub`
声明。网关会忽略 `clientInfo` ，并且只转发获准列表中的
标头，因此诸如 `X-User: admin` 这样的标头永远不会到达服务器。

MCP 服务器会重新验证同一个令牌并再次检查范围，因此即使请求绕过网关，也无法执行超出令牌许可范围的操作。
当服务器调用提供商时，它使用自己的凭据，而不是用户的令牌。
。

## 缺少范围时逐步提升权限

当宿主收到 `403 insufficient_scope`时，它会：

1. 读取 `scope` 质询中的范围。
2. 请求此前申请的范围与质询中要求的范围的并集。
   在 Python 中， `union_scopes()` 来自 `mcp.client.auth.utils` 会完成此操作。
3. 运行同意流程。实验颁发者会调用一个同意回调，测试可以将其设置为
   批准、拒绝或仅授予部分范围。
4. 验证 `iss` 授权响应中的签发者是否与记录的签发者一致
   然后才兑换授权码 (RFC 9207).
5. 使用新令牌和新的请求 ID，将原始请求重试一次。

客户端对每个服务器和每项操作最多允许一次逐步授权。如果用户
拒绝，客户端会引发 `StepUpDeclined`，保留现有令牌，并且
不会再次提示该操作。旧令牌已经允许的调用
仍会继续工作。如果签发者只授予了部分作用域，重试
会再次失败，客户端会停止，而不是陷入循环。

> [!NOTE]
> 实验室签发者不支持浏览器重定向、PKCE、发现或客户端
> 注册。它仅演示同意、并集、 `iss`和重试逻辑。完整的授权码流程请使用
> 该 [CIMD 授权示例](../../02-Security/samples/cimd-dcr-auth/README.md)
> 或真实的身份提供方。

## 跨越 MCP 跳转传递跟踪信息

主机在请求的 `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

中放入 W3C 跟踪上下文。每次跳转都会启动一个子 span，使用相同的跟踪 ID 和新的 span ID：

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

网关和服务器的 span 是同级的，因为网关会原样转发
请求体，因此 `_meta.traceparent` 仍然指向主机 span。若要让
网关成为服务器的父 span，就必须重写刚刚
验证过的请求体。

在到提供方的跳转中，服务器通过标准 HTTP 标头发送跟踪信息。它仅在
转发 `tracestate` 已解析时 `traceparent` ，并且只保留
允许列表中的 baggage 键。它会剥离以分号分隔的成员属性，
因为键的允许列表并未授权这些属性。这会同时丢弃
`user.email` 作为独立成员以及作为 `tenant`上的属性的内容。格式错误的
`traceparent` 不会导致调用失败。服务器会启动新的跟踪，并丢弃
`tracestate`，这符合 W3C Trace Context 的要求。

## 响应丢失时重试，避免产生第二次副作用

2026-07-28，损坏的响应流导致正在处理的请求丢失。没有
重放。 `Last-Event-ID` 客户端必须使用新的
请求 ID 再次发送请求，因此应用必须确保重试安全。

测试网关转发一个 `book_slot` 调用，让预订提交，然后
返回空事件流。客户端没有收到响应，于是引发
`ResponseLost`。随后它使用新的 JSON-RPC ID 发送相同参数，包括相同的
`operation_key`。预订存储以调用方和操作键作为键，因此会返回第一次的预订，
而不是再次预订。匹配的测试表明，使用新键会预订两次；另一个测试则表明，使用不同参数重用同一键会失败。 `replayed: true`
为每个用户意图在第一次
尝试之前生成一次操作键，并在该意图的每次重试中重用它。

> [!TIP]
> 在每次用户意图的第一次
> 尝试之前生成操作键，并在该意图的所有重试中重用它。

## 规范性要求和实验室实践

| 规则 | 级别 | 来源 | 实验室证据 |
| --- | --- | --- | --- |
| 每个请求都发送 `Mcp-Method` ，并在 `Mcp-Name` 上发送 `tools/call`, `resources/read`，以及 `prompts/get` | 必须 | [标准请求标头](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | 路由测试 |
| 如果路由标头缺失或不匹配，则返回 400 并 `-32020` | 必须 | [服务器验证](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | 路由测试 |
| 依赖镜像标头的中间件在版本缺失或较旧时应拒绝请求 | 应该 | [服务器验证](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | 版本测试 |
| 服务器可以注释参数；客户端镜像这些注释，并丢弃带有无效注释的工具 | 可以 / 必须 | [来自工具参数的自定义标头](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` 测试 |
| 不要注释敏感参数 | 不应该 | [工具： `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` 是唯一带注释的值 |
| 根据请求体验证标头值；转发无法识别的 `Mcp-Param-*` 标头 | 必须 | [服务器对自定义标头的行为](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` 测试 |
| 验证 `Origin` 标头，无效时返回 403 | 必须 | [安全与端点](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin 测试 |
| 验证令牌受众；令牌无效或过期时返回 401 | 必须 | [令牌处理](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | 身份验证测试 |
| 不要将客户端令牌传递给上游 API | 不得 | [安全注意事项](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | 提供方凭据测试 |
| 返回 403，并带有 `insufficient_scope`, `scope`，以及 `resource_metadata`，在同一质询中列出所有必需的作用域 | 应该 | [运行时作用域不足错误](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | 作用域测试 |
| 考虑作用域层级 | 必须 | [逐步授权流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` 测试 |
| 请求作用域并集，最多重试少数几次，并跟踪尝试次数 | 应该 | [逐步授权流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | 逐步授权测试 |
| 在兑换授权码之前验证存在的 `iss` 标头 | 必须 | [授权响应验证](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 测试 |
| 如果存在， `traceparent`, `tracestate`，并且 `baggage` 遵循 W3C 格式 | 必须 | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | 跟踪测试 |
| 使用新的请求 ID，从损坏的流中重新发出请求 | 必须 | [变更日志条目 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | 响应丢失测试 |
| 拒绝未知工具，将转发标头列入允许列表，过滤 baggage，使用操作键 | 实践 | 此实验 | 所有测试组 |

## 将检查映射到 Azure API Management (可选)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) 将相同的检查示例写成 Azure API
Management 策略，遵循
[配置 APIM 边界](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
它使用 `validate-jwt` 进行身份验证，使用
`preserveContent: true`解析请求体，比较 `Mcp-Method`, `Mcp-Name`和
`Mcp-Param-Region` 与请求体，检查已验证令牌中的作用域，并
使用 `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` 这是一个未经测试的选做示例。它没有部署或运行。请先在非生产环境的 API Management 实例中
> 测试它，再决定是否依赖它。
> Python 和 TypeScript 测试是行为参考。

## 你会注意到的 SDK 差异

- **无效注释:** Python 会在注册工具时引发 `InvalidSignature` 。
  TypeScript 2.4.0 会记录警告，但仍然注册该工具，因此
  TypeScript 测试会检查网关自身的注释扫描器。
- **路由检查:** Python 的 `classify_inbound_request()` 会检查 `Mcp-Name`.
  TypeScript SDK 将存在性和名称检查保留在内部，因此
  `src/gateway.ts` 会自行执行这些检查。
- **缺少令牌时的质询:** 两个实验室网关在
  令牌缺失时都不发送错误代码，这符合 RFC 6750 第 3.1 节的建议。TypeScript SDK 自身的
  实现 `requireBearerAuth` 会添加 `invalid_token`.
- **拓扑结构:** Python 使用三个环回监听器运行网关、服务器和提供方。TypeScript 仅在环回地址运行网关，并在进程内调用
  服务器和提供方。
  （此项在进程内调用。）

## 验证行为

Python 在 `test_gateway.py`中有 44 个测试，TypeScript 在
`test/gateway.test.ts`中有 27 个测试。它们均可离线运行，并使用临时环回端口。

| 判定标准 | Python 测试 | TypeScript 测试 |
| --- | --- | --- |
| 有效请求未带 `Mcp-Name` 时通过 | `test_tools_list_without_mcp_name_passes` | “tools/列表未带 Mcp-Name 时通过” |
| `Mcp-Name` 是 `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | 上的 URI |
| 未移植 `Mcp-Method` 缺失或不匹配的 `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | 会返回 400，且 |
| “缺少 Mcp-Method 时会以 400 和 -32020 拒绝；与请求体不一致的 Mcp-Method 也会被拒绝” `Mcp-Name` 缺失或不匹配的 | `test_missing_mcp_name_on_tools_call_rejected` | 会被拒绝且不会转发/“与请求体不一致的 Mcp-Name 会被拒绝且不会转发”，“不带 Mcp-Name 的 tools 调用会被拒绝且不会转发” |
| 会检查协议版本 | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | “缺少协议版本时返回 -32020，较旧版本返回 -32022” |
| 重复标头、 `Origin`和 GET 请求会被拒绝 | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | “重复的路由标头会被拒绝” |
| 有效的 `Mcp-Param-Region` 注释会被镜像并验证 | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | “列出的架构带有 x-mcp-header，SDK 客户端会将其镜像” |
| 无效注释会被拒绝 | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | “有效和无效的 x-mcp-header 注释” |
| 标头与/请求体不匹配或缺少 `Mcp-Param` 标头时会被拒绝 | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | “与请求体不一致的 Region 标头会被拒绝且不会转发”，“缺少 Region 标头时会被拒绝” |
| 无法识别的 `Mcp-Param` 标头会被转发，但不会授予任何权限 | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | 未移植 |
| 身份验证：令牌缺失、签发者、受众、过期时间、签名 | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | “令牌缺失时返回 401，包含资源元数据但不带错误代码”，“即使具有所有作用域，错误签发者签发的令牌也会返回 401”，“面向其他资源的令牌会返回 401”，“过期令牌会返回 401” |
| 授权：作用域，与签发者分开处理 | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | “缺少作用域时返回 403 insufficient_scope 并指出要请求的作用域” |
| 投影的标头和 `clientInfo` 不会授予授权 | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | “投影的标头不会授予授权：标头指定一个允许的工具，而请求体指定另一个工具”，“身份来自令牌，而不是 clientInfo 或标头” |
| 服务器会重新检查作用域 | `test_server_rechecks_scope_when_gateway_bypassed` | “绕过网关时，服务器会重新检查作用域” |
| 逐步授权：质询、同意、并集、重试一次 | `test_step_up_challenge_consent_union_and_single_retry` | “质询、同意、作用域并集，以及重试一次” |
| 拒绝逐步授权会保留现有访问权限，且不会循环 | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | “拒绝后会保留现有访问权限，且不会循环” |
| 逐步授权重试次数有上限 | `test_step_up_bounded_when_issuer_grants_subset` | “签发者仅授予部分作用域时，重试次数有上限” |
| RFC 9207 `iss` 会在兑换授权码之前检查 | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | “RFC 9207：iss 错误或缺失时，会在令牌交换前终止” |
| 到提供方的跟踪 ID 相同且父级链接正确 | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | “跟踪 ID 相同、span ID 不同、保留 tracestate、丢弃敏感 baggage” |
| `tracestate` 会保留，敏感 baggage 会被丢弃，且不会转发用户令牌 | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | “跟踪 ID 相同、span ID 不同、保留 tracestate、丢弃敏感 baggage” |
| 格式错误的 `traceparent` 会启动新的跟踪 | `test_malformed_traceparent_starts_new_trace_not_rejected` | “格式错误的 traceparent 会启动新的跟踪，而不会导致调用失败” |
| 响应丢失：新 ID、相同键、一次副作用、没有 `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | “新的请求 ID、相同的操作键、一次预订” |
| 在没有剩余重试次数时，响应丢失会引发 `ResponseLost` | `test_fresh_key_retry_would_double_book` | “重试次数耗尽时，响应丢失会显示为 ResponseLost” |
| 新密钥会创建两次预订，而使用新参数重用密钥则会失败 | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | 未移植 |
| 文档中的演示输出一致 | `test_documented_demo_output` | 不适用 |

## 本实验未涵盖的内容

- 真实的身份提供方、浏览器重定向、PKCE、授权服务器
  发现、客户端注册和刷新令牌。
- OpenTelemetry SDK 和导出器。该实验会将 span 记录在内存中，以便测试
  可以对其进行断言。
- 网关处的响应缓存。请检查每个结果的 `cacheScope` ，在
  共享中间层缓存它之前。
- Tasks 扩展、速率限制和生产环境密钥管理。

## 来源溯源

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`，以及
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (（拒绝无效的 `x-mcp-header` 在注册时) ，以及
  `src/mcp/client/auth/utils.py` (`union_scopes` 以及
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) 以及
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- 该实验的模式遵循 `02-Security/samples/cimd-dcr-auth` 在此
  仓库中，且不对其进行更改。
- [可流式传输的 HTTP 传输](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [授权](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  以及 [2026-07-28 变更日志](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/)，以及
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

返回到 [高级主题课程](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->