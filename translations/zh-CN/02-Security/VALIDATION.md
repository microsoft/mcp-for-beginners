# Module 02 迁移证据

观测日期： **2026 年 12 月 3 日 (UTC)**. 本报告涵盖英文版
Module 02 课程以及 `samples/cimd-dcr-auth`，而非整个课程体系。
此次迁移基于另一个单独的依赖项更新，该更新位于
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
它不会合并、修改或替换该拉取请求。

## 目标与来源

- 协议： [MCP `2026-07-28`][spec]，最新官方稳定版本
  （验证日期时观察到）。
- 运行时：Node.js **26.14.0**, npm **11.21.3**.
- 官方 TypeScript SDK：server/client/core **2.4.0**, Node 适配器
  **2.1.2**, Express 适配器 **2.0.2**.
- Inspector： **2.17.0**, 基于官方发布源代码的此提交构建
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  构建出的 CLI 的 `--version` 返回 `2.17.0`.

此示例遵循经过验证的 SDK 声明以及以下上游来源：

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([现代服务工厂][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([原语注册和作用域质询][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth 编排和发行者绑定][oauth]).

这些是源代码参考，并不表示课程示例是从上游示例复制
而来。课程测试是原创的集成代码。

## 原生命令结果

从 `02-Security/samples/cimd-dcr-auth` 运行，使用上述运行时：

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| 检查项 | 观测结果 |
| --- | --- |
| 干净的锁文件安装 | 通过 |
| TypeScript 严格模式构建 | 通过 |
| 原生测试 | 21 项通过，包括原有的 12 项测试 |
| 真实 Inspector CLI 集成 | 1 项通过：列出工具，调用两个工具 |
| 较早的原生 npm audit | 退出代码 0；未发现问题 |
| 最终审计刷新 | 未验证：HTTP 429；直接连接注册表时 TLS 失败 |

`test:inspector` 需要 `INSPECTOR_CLI` 用于指定已安装的或从源代码构建的 2.17.0 CLI 入口点。它使用与测试运行器相同的 Node
可执行文件运行该文件。它不会全局安装 Inspector，也不会
使用他人保存的 OAuth 凭据。
，且不使用个人保存的 OAuth 凭据。

未验证 Inspector 的 npm 构件：在准备审计期间，配置的注册表
未提供 2.17.0 构件。在此成功
执行所能证明的是官方 <strong>源代码构建</strong>, ，而不能证明
该构建 `npx` 能在每个注册表中解析到该版本。

针对配置的注册表进行的最终公告刷新返回了 HTTP
`429 Too Many Requests`。另一个针对 `registry.npmjs.org` 的请求
TLS 握手失败；未禁用 TLS 验证。较早的一次成功
审计未发现问题，但这两次刷新失败都不代表审计干净。

## 测试覆盖的内容

资源服务器在测试和正常启动时使用相同的应用工厂和 JWT 验证器。
生产环境中不存在绕过身份验证的机制。
隔离的发行者仅存在于 `test/` 之下，并会为每个测试夹具生成新的签名
密钥。

- 实际 HTTP `server/discover`, `tools/list`请求，以及这两种 `tools/call`
  操作；现代请求元数据和镜像标头。
- `resultType: "complete"`、私有发现/列表缓存提示、不支持的
  版本 `-32022`、拒绝旧版初始化，以及 `405` 用于
  会话式 GET/和 DELETE 操作。
- JWT 验证、缺失和格式错误的授权信息、过期、发行者、
  受众、客户端身份、作用域、Host 和 Origin 行为。
- `403 insufficient_scope` 在运行之前提供可发现的作用域质询；
  `greet` 运行； `registration-info` 已验证的调用者仍可使用。
- 使用官方 SDK 进行 S256 授权码交换，并包含资源指示符。
  测试发行者会将授权码绑定到其质询、客户端、重定向 URI
  和资源，然后签发资源服务器接受的真实 JWT。
- 交换前执行 RFC 9207 发行者检查、精确的发行者比较，以及
  在选择其他授权服务器时按发行者密钥进行注册。
- DCR 请求/响应兼容性、CIMD 标识符/文档结构，以及
  将服务故障保留为错误，而不是视作身份验证
  成功或回退为无效用户令牌。

此示例不会公布资源、提示、订阅、应用状态句柄或 MRTR
交互。课程中解释了这些功能的安全要求，但不会将其说成已实现的测试覆盖范围。
。

## 文档与覆盖范围限制

全部六篇英文安全课程和示例 README 都标明了目标
版本以及当前的授权/安全来源。提供的参考
链接修复也已包含在内。翻译文本和已翻译图片未作更改；
翻译工作流必须根据这些英文来源重新生成它们。

翻译来源，相对于 `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

标准范围内的 Markdown lint 仍然 <strong>未通过</strong> 原因是现有格式问题：
原有七份文档中有 659 条问题，而未更改的安全基线有 666 条；
另行进行的不计行长度的比较显示，问题数为 272 条，对比 278 条。
此次迁移并未声称 lint 结果干净，也没有抑制仓库范围的 lint
规则。

范围内的 Markdown 链接审计解析了全部 37 个本地文件链接，并检查了
新增的请求模型锚点。77 个不同的外部 URL 中，有 75 个响应
成功。ISO 27001 页面返回 HTTP 403，所链接的 Microsoft
Tech Community API Management 文章返回 HTTP 400；两者均为
<strong>未验证</strong>, 的链接，不能确认其已失效，也不能在不说明的情况下将其计为通过。
原始 HTML 链接、代码块中的 URL 以及无关锚点
不在本次检查范围内。

OAuth 测试使用环回发行者模拟授权同意和重定向。
这不是针对真实身份提供商的/浏览器测试。公开 HTTPS CIMD
托管与获取、真实用户授权同意、提供商控制面板设置、
刷新令牌策略、云部署以及生产环境中的 SSRF/出站流量
强制实施情况仍为 <strong>未验证</strong>. 请使用受到维护的授权提供商
并遵循 [当前授权][auth] 和 [安全指南][security]
再进行部署。

依赖项审计是某一时间点的软件包管理器结果，并不代表获得
安全认证、GitHub 警报已解决，也不代表已审计每个
工具的行为。本公开报告不包含原始警报记录和私有审计数据
。

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->