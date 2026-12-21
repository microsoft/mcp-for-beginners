# AGENTS.md

## 项目概览

**MCP 入门** 是一个用于学习模型上下文协议的开源教育课程 (MCP) ——一种用于 AI 模型与客户端应用程序交互的标准化框架。此代码库提供全面的学习材料，并包含多种编程语言的动手代码示例。

### 关键技术

- <strong>编程语言</strong>: C#、Java、JavaScript、TypeScript、Python、Rust
- **框架与 SDK**: 
  - 模块化 MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`，前身为 FastMCP) （适用于 Python）
  - LangChain4j (Java)
- <strong>数据库</strong>: 带有 pgvector 扩展的 PostgreSQL
- <strong>云平台</strong>: Azure (Container Apps、OpenAI、Content Safety、Application Insights)
- <strong>构建工具</strong>: npm、Maven、pip、Cargo
- <strong>文档</strong>: 使用自动化多语言翻译的 Markdown (48 种以上语言)

### 架构

- **13 个课程模块 (00-12)**: 从基础到高级主题的循序渐进学习路径
- <strong>动手实验</strong>: 包含多种语言完整解决方案代码的实践练习
- <strong>示例项目</strong>: 可运行的 MCP 服务器和客户端实现
- <strong>翻译系统</strong>: 用于多语言支持的自动化 GitHub Actions 工作流
- <strong>图像资源</strong>: 包含翻译版本的集中式图像目录

## 当前 MCP 版本

核查日期 **2026-12-04 (UTC)** ，依据下方官方来源。这些是
迁移目标，并不表示所有示例都已完成迁移。
规范主页和完整的已发布版本历史
均标明 **2026-07-28** 为最新稳定修订版。不要以
草案或候选发布版为目标。

| 组件 | 目标版本 | 协议支持或运行时策略 | 官方来源 |
|---|---|---|---|
| MCP 规范 | `2026-07-28` | 当前稳定修订版 | [规范](https://modelcontextprotocol.io/specification/2026-07-28), [版本发布](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [变更日志](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | 使用当前的 `MCPServer` API 并验证目标协议 | [版本发布](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | 使用模块化客户端、服务器和核心软件包；新示例不要使用旧版适配器 | [版本发布](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/JavaScript Node 适配器 | `2.1.2` | 适配器有各自的版本序列 | [SDK 软件包版本](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | 验证现代发现机制和逐请求协商，而不只是核对软件包版本；2.4.1 (2026-12-04) 修复了带注释内容的序列化、写入用户定义属性的 null 值，以及采样中的重复 base64 问题；Tasks 扩展是单独的 `ModelContextProtocol.Extensions.Tasks` 2.4.1 软件包 (精确版本依赖项) | [版本发布](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | 使用 `io.modelcontextprotocol.modern`；旧版 API 不是目标 | [版本发布](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | 明确选择 `MODERN` ；旧版默认值不能证明符合规范 | [版本发布](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | 迁移 API 后验证目标协议行为 | [版本发布](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK（仅当替代方案需要 Go 时） | `1.9.0` | 支持目标修订版；没有特定课程理由时，不要增加另一种语言 | [版本发布](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | 使用此稳定版本，而不是较旧的软件包镜像默认版本 | [版本发布](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| 上游符合性测试套件 | `0.2.0-alpha.12` (提交 `c37eec888e1c6ff140af79987a40008548b7cc5f`) | 固定在 [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml)中；预期失败已建立基线。预发布版本固定项：npm [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml)标记 `latest` 早于 (`0.1.16`) ，且没有针对它的要求集。若有稳定版本涵盖 `2026-07-28` ，则应重新固定到该稳定版本 `2026-07-28` | [符合性代码库](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | 已核查最新 LTS 版本；示例说明和 CI 中使用同一目标版本 | [版本索引](https://nodejs.org/dist/index.json) |
| .NET SDK / 运行时 | `10.0.404` / `10.0.15` | 当前有效的 LTS 通道；目标版本 `net10.0` | [版本元数据](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | 最新的 LTS Java 系列为 25 | [LTS 系列](https://api.adoptium.net/v3/info/available_releases), [版本发布](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | 为可复现的示例验证而选定的受支持 CPython 版本；并非声称 3.13 是最新的小版本 | [Windows 版本](https://www.python.org/downloads/windows/), [版本发布](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | 已核查当前稳定版编译器 | [稳定通道清单](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

每个当前课程和示例 README 都必须注明：

> 本课程以 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 [修订版变更日志](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
作为迁移检查清单。仅升级 SDK 并不足够：应测试
`server/discover`、请求元数据、 `resultType`、版本错误，以及示例公开的每项
功能。升级或替换示例，不要将
旧版协议行为作为当前行为呈现。应明确列出无法避免的阻碍，并将
未执行的检查标记为 <strong>未验证</strong> 并说明原因。

在 MCP Inspector 中调用成功、软件包还原成功，以及上游符合性场景通过，
分别回答三个不同的问题：“此对等方是否响应了此调用？”“这些软件包是否
能解析？”以及“此实现是否通过了此场景的检查？”不要把其中一项当作
另一项的证据。
。

**审计历史:** 较早的、带日期的审计和差距分析仍保留在历史记录中
以便追溯。如果较新的审计或此表与较早的内容不一致，则以较新的
带日期来源为准。更新引用了较早审计的页面时，应明确说明这一点，
而不是删除早期记录。

## 设置命令

这是一个以文档为主的代码库。大多数设置工作都在各个示例项目和实验中进行。

### 代码库设置

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### 使用示例项目

示例项目位于：
- `03-GettingStarted/samples/` 特定语言的示例
- `03-GettingStarted/01-first-server/solution/` 首个服务器实现
- `03-GettingStarted/02-client/solution/` 客户端实现
- `11-MCPServerHandsOnLabs/` 综合数据库集成实验

每个示例项目都有自己的设置说明：

#### TypeScript/JavaScript 项目
```bash
cd <project-directory>
npm install
npm start
```

#### Python 项目
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Java 项目
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## 开发工作流

### MCP 7-28 就绪情况

#### 代码库就绪情况检查清单

- [x] <strong>新贡献者须知</strong>: 此文件定义了代码库的用途、
  结构、贡献规则和示例设置路径。
- [x] **构建/测试/使用确切标志的 lint 命令**:
  - 代码库文档 lint：
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - 代码库文档链接模式审计：
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - TypeScript 示例验证：
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Python 示例验证：
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Java 示例验证：
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **一个可成为 MCP 工具的实际工作流**:
  `validate_curriculum_change`
- [x] **输入/输出明确** (参见下方规范).
- [x] <strong>已记录权限和失败模式</strong> (参见下方规范).
- [x] **明确说明 CI 可测试性** (确定性命令、明确的
  退出代码和机器可读输出).

#### 候选 MCP 工具工作流： `validate_curriculum_change`

##### 目标

验证课程文档变更以及有代表性的示例代码
的健康状况，以便合并。

##### 输入

- `changed_paths: string[]` (必填) - PR 中变更的相对路径。
- `run_docs_lint: boolean` (默认值 `true`)
- `run_links_audit: boolean` (默认值 `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (默认全部 `false`)

##### 输出

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### 权限

- 读取工作区文件并写入工具生成的构件 (例如 lint
  报告、测试日志) 仅限；不得写入 `translations/` 或
  `translated_images/`.
- 执行本地 shell 命令。
- 仅在还原软件包时可选择启用网络访问 (`npm ci`,
  `python -m pip install`, `mvn` 依赖项解析).
- 无权推送、合并或修改 `translations/` 或
  `translated_images/`.

##### 失败模式

- `E_NO_INPUT_PATHS`: `changed_paths` 为空。
- `E_INVALID_PATH`：输入路径越出代码库根目录。
- `E_LINT_FAILED`：Markdown lint 返回非零退出码。
- `E_LINK_AUDIT_FAILED`：链接审计命令返回非零退出码。
- `E_SAMPLE_TEST_FAILED`：示例测试/构建返回非零退出码。
- `E_TIMEOUT`：命令超出配置的超时时间。

##### 推荐的 CI 契约

要自动执行验证，请配置一个 CI 作业，使其：

- 在涉及以下内容的拉取请求上触发： `*.md`、示例代码或此文件。
- 运行上面列出的确切命令。
- 将日志保存为构件。
- 任何命令返回非零退出码时均使作业失败。

#### 如果你要从此代码库发布 MCP 服务器

- [ ] 请阅读最终的 MCP `2026-07-28` 变更日志：
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] 验证所选 SDK 版本是否支持 MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] 移除关于会话和握手的假设；将每个请求视为
  独立的：
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] 为原始 HTTP 请求发送 `Mcp-Method` 和 `Mcp-Name` 标头：
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] 缺少资源时返回 Invalid Params (`-32602`) 。
- [ ] 迁移已弃用的 Roots、Sampling、Logging 和 Dynamic Client
  Registration：
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] 使用 Tasks 扩展，而不是以前的实验性核心 API：
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] 检查 OAuth 和 OpenID Connect 强化措施的授权配置：
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### 文档结构

- **模块 00-12**: 按顺序排列的核心课程内容 (第 12 模块为 `12-tooling`)
- **翻译/**: 特定语言版本 (自动生成，请勿直接编辑)
- **translated_images/**: 本地化图像版本 (自动生成)
- **图像/**: 源图像和示意图

### 修改文档

1. 仅编辑根模块目录中的英文 Markdown 文件 (00-12)
2. 如有需要，请更新 `images/` 目录中的图像
3. co-op-translator GitHub Action 将自动生成翻译
4. 翻译会在推送到 main 分支时重新生成

### 使用翻译

- <strong>自动翻译</strong>: GitHub Actions 工作流负责处理所有翻译
- <strong>请勿手动编辑</strong> 目录中的文件 `translations/` 。
- 翻译元数据嵌入在每个已翻译文件中
- 支持 48 种以上语言，包括阿拉伯语、中文、法语、德语、印地语、日语、韩语、葡萄牙语、俄语、西班牙语等

## 测试说明

### 文档验证

由于这是一个以文档为主的代码库，测试重点包括：

1. <strong>链接模式审计</strong>: 列出 Markdown 链接以供审查

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. <strong>代码示例验证</strong>: 测试代码示例是否能够编译/运行

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Markdown Lint**: 检查格式一致性

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### 示例项目测试

每个特定语言的示例都有自己的测试方法：

#### TypeScript/JavaScript
```bash
npm test
npm run build
```

#### Python
```bash
pytest
python -m pytest tests/
```

#### Java
```bash
mvn test
mvn verify
```

## 代码风格指南

### 文档风格

- 使用清晰、易于初学者理解的语言
- 在适用情况下，使用多种语言提供代码示例
- 遵循 Markdown 最佳实践：
  - 使用 ATX 风格的标题 (`#` 语法)
  - 使用带语言标识符的围栏代码块
  - 为图像添加描述性替代文本
  - 保持行长适中 (没有硬性限制，但要合理)

### 代码示例风格

#### TypeScript/JavaScript
- 使用 ES 模块 (`import`/`export`)
- 遵循 TypeScript 严格模式约定
- 添加类型注解
- 以 ES2022 为目标

#### Python
- 遵循 PEP 8 风格指南
- 适当使用类型提示
- 为函数和类添加文档字符串
- 使用现代 Python 特性 (3.10+，这是 `mcp` SDK)

#### Java
- 遵循 Spring Boot 约定
- 使用 Java 21 特性
- 遵循标准 Maven 项目结构
- 添加 Javadoc 注释

### 文件组织

```
<module-number>-<ModuleName>/
├── README.md              # Main module content
├── samples/               # Code examples (if applicable)
│   ├── typescript/
│   ├── python/
│   ├── java/
│   └── ...
└── solution/              # Complete working solutions
    └── <language>/
```

## 构建和部署

### 文档部署

此仓库使用 GitHub Pages 或类似服务托管文档 (如果适用)。对主分支的更改会触发：

1. 翻译工作流 (`.github/workflows/co-op-translator.yml`)
2. 自动翻译所有英文 Markdown 文件
3. 按需本地化图像

### 无需构建流程

此仓库主要包含 Markdown 文档。核心课程内容无需编译或构建。

### 示例项目部署

各个示例项目可能包含部署说明：
- 请参阅 `03-GettingStarted/09-deployment/` 了解 MCP 服务器部署指南
- Azure Container Apps 部署示例位于 `11-MCPServerHandsOnLabs/`

## 贡献指南

### 拉取请求流程

1. <strong>复刻并克隆</strong>: 复刻仓库，并在本地克隆你的复刻版本
2. <strong>创建分支</strong>: 使用描述性分支名称 (例如， `fix/typo-module-3`, `add/python-example`)
3. <strong>进行更改</strong>: 仅编辑英文 Markdown 文件 (而非翻译文件)
4. <strong>在本地测试</strong>: 确认 Markdown 能正确呈现
5. **提交 PR**: 使用清晰的 PR 标题和描述
6. **CLA**: 收到提示时，签署 Microsoft 贡献者许可协议

### PR 标题格式

使用清晰、描述性强的标题：
- `[Module XX] Brief description` 用于特定模块的更改
- `[Samples] Description` 用于示例代码的更改
- `[Docs] Description` 用于常规文档更新

### 可以贡献的内容

- 修复文档或代码示例中的错误
- 添加其他语言的代码示例
- 澄清并改进现有内容
- 新增案例研究或实践示例
- 报告内容不清楚或有误的问题

### 请勿进行的操作

- 请勿直接编辑 `translations/` 目录中的文件
- 请勿编辑 `translated_images/` 目录
- 未经讨论，请勿添加大型二进制文件
- 未经协调，请勿更改翻译工作流文件

## 补充说明

### 仓库维护

- <strong>变更日志</strong>: 所有重要更改都会记录在 `changelog.md`
- <strong>学习指南</strong>: 使用 `study_guide.md` 查看课程导航概览
- <strong>问题模板</strong>: 使用 GitHub 问题模板提交错误报告和功能请求
- <strong>行为准则</strong>: 所有贡献者都必须遵守 Microsoft 开源行为准则

### 学习路径

按顺序学习各个模块 (00-12) 以获得最佳学习效果：
1. **00-02**: 基础知识 (简介、核心概念、安全性)
2. **03**: 通过动手实践开始
3. **04-05**: 实践实施和高级主题
4. **06-10**: 社区、最佳实践和实际应用
5. **11**: 全面的数据库集成实验 (13 个循序渐进的实验)
6. **12**: MCP 开发工具

### 支持资源

- <strong>文档</strong>: https://modelcontextprotocol.io/
- <strong>规范</strong>: https://modelcontextprotocol.io/specification/2026-07-28/
- <strong>社区与讨论</strong>: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- <strong>相关课程</strong>: 有关其他 Microsoft 学习路径，请参阅 README.md

### 常见问题排查

**问：我的 PR 未通过翻译检查**
答：请确保你只编辑了根模块目录中的英文 Markdown 文件，而非翻译版本。

**问：如何添加一种新语言?**
答：语言支持通过 co-op-translator 工作流进行管理。请提交问题，讨论添加新语言事宜。

**问：代码示例无法运行**
答：请确保你已按照相应示例 README 中的设置说明操作。检查是否安装了正确版本的依赖项。

**问：图像无法显示**
答：请确认图像路径为相对路径，并使用正斜杠。图像应位于 `images/` 目录中，或位于 `translated_images/` 以用于本地化版本。

### 性能注意事项

- 翻译工作流可能需要几分钟才能完成
- 提交前应优化大型图像
- 单个 Markdown 文件应主题明确且大小适中
- 使用相对链接以提高可移植性

### 项目治理

本项目遵循 Microsoft 开源实践：
- 代码和文档采用 MIT 许可证
- Microsoft 开源行为准则
- 贡献需要签署 CLA
- 安全问题：遵循 SECURITY.md 中的指南
- 支持：请参阅 SUPPORT.md 获取帮助资源

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->