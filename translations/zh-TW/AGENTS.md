# AGENTS.md

## 專案概觀

**MCP for Beginners** 是用於學習 Model Context Protocol 的開放原始碼教育課程 (MCP) ——這是一套用於 AI 模型與用戶端應用程式互動的標準化架構。此儲存庫提供完整的學習教材，並包含多種程式語言的實作範例。

### 主要技術

- <strong>程式語言</strong>: C#、Java、JavaScript、TypeScript、Python、Rust
- **架構與 SDK**: 
  - Modular MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`，先前稱為 FastMCP) （Python）
  - LangChain4j (Java)
- <strong>資料庫</strong>: PostgreSQL 搭配 pgvector 擴充功能
- <strong>雲端平台</strong>: Azure (Container Apps、OpenAI、Content Safety、Application Insights)
- <strong>建置工具</strong>: npm、Maven、pip、Cargo
- <strong>文件</strong>: 使用 Markdown，並透過自動化流程支援多語言翻譯 (超過 48 種語言)

### 架構

- **13 個課程模組 (00-12)**: 從基礎到進階主題的循序學習路徑
- <strong>實作實驗</strong>: 提供多種語言的實作練習及完整解答程式碼
- <strong>範例專案</strong>: 可運作的 MCP 伺服器與用戶端實作
- <strong>翻譯系統</strong>: 支援多語言的自動化 GitHub Actions 工作流程
- <strong>圖片素材</strong>: 集中管理圖片的目錄，並提供翻譯版本

## 目前的 MCP 版本

查核日期： **2026-12-04 (UTC)** 並與下列官方來源交叉查核。這些是
遷移目標，並不表示所有範例都已完成遷移。
規格首頁與完整的已發布版本記錄
皆指出 **2026-07-28** 是最新的穩定修訂版。請勿以
草稿或候選版本為目標。

| 元件 | 目標版本 | 通訊協定支援或執行階段政策 | 官方來源 |
|---|---|---|---|
| MCP 規格 | `2026-07-28` | 目前的穩定修訂版 | [規格](https://modelcontextprotocol.io/specification/2026-07-28), [版本](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | 使用目前的 `MCPServer` API，並確認目標通訊協定 | [版本](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | 使用模組化的用戶端、伺服器和核心套件；新範例請勿使用舊版介接器 | [版本](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/JavaScript Node 介接器 | `2.1.2` | 介接器有各自的版本序列 | [SDK 套件版本](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | 請確認支援現代化探索與逐個請求協商，而不只是確認套件版本；2.4.1 (2026-12-04) 修正註記內容序列化、寫入 null 使用者定義屬性，並修正 sampling 中重複進行 base64 編碼的問題；Tasks 擴充功能是獨立的 `ModelContextProtocol.Extensions.Tasks` 2.4.1 套件 (精確版本相依性) | [版本](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | 使用 `io.modelcontextprotocol.modern`；舊版 API 並非目標 | [版本](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | 請明確選取 `MODERN` ；舊版預設值並不能證明符合規範 | [版本](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | 遷移 API 後，請確認其符合目標通訊協定的行為 | [版本](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK（若替代方案需要 Go） | `1.9.0` | 支援目標修訂版；除非課程有特定需求，否則不要加入其他語言 | [版本](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | 請使用此穩定版本，而不要使用舊版套件鏡像預設版本 | [版本](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| 上游符合性測試套件 | `0.2.0-alpha.12` (提交 `c37eec888e1c6ff140af79987a40008548b7cc5f`) | 固定在 [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml)；預期失敗已建立基準記錄於 [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml)。這是預發布版固定版本：npm 的 `latest` 標籤 (`0.1.16`) 早於 `2026-07-28` ，且沒有針對該版本的需求集合。當穩定版本涵蓋 `2026-07-28` | [符合性儲存庫](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | 已查核最新 LTS 版本；範例說明與 CI 請使用相同目標版本 | [版本索引](https://nodejs.org/dist/index.json) |
| .NET SDK / 執行階段 | `10.0.404` / `10.0.15` | 目前有效的 LTS 通道；目標為 `net10.0` | [版本中繼資料](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | 最新的 LTS Java 系列為 25 | [LTS 系列](https://api.adoptium.net/v3/info/available_releases), [版本](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | 選用支援中的 CPython 版本，以便重現範例驗證；這並不代表 3.13 是最新的次要版本 | [Windows 版本](https://www.python.org/downloads/windows/), [版本](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | 已查核目前的穩定版編譯器 | [穩定通道資訊清單](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

每個目前的課程與範例 README 都必須註明：

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

為目標。請使用 [修訂版變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
作為遷移檢查清單。僅升級 SDK 並不足夠：請測試
`server/discover`、請求中繼資料、 `resultType`、版本錯誤，以及範例所公開的每項
功能。請升級或替換範例，不要將
舊版通訊協定行為呈現為目前行為。請明確標示無法避免的阻礙，並將尚未執行的檢查
標記為 <strong>未驗證</strong> 並說明原因。

在 MCP Inspector 中成功呼叫、成功還原套件，以及通過
上游符合性情境，分別回答三個不同問題：「這個
對等端是否回應此呼叫？」「這些套件是否可解析？」「此
實作是否符合此情境的檢查項目？」請勿將其中一項當成另一項的證據。
。

**稽核歷程:** 較早日期的稽核與差距分析仍保留在歷程中
以供追溯。若較新的稽核或本表與舊版內容有所出入，則以日期較新的來源為準。更新引用舊版稽核的
頁面時，請明確說明此事，而非刪除先前的記錄。
。

## 設定命令

此儲存庫以文件為主。大部分設定作業都在個別範例專案與實驗中進行。

### 儲存庫設定

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### 使用範例專案

範例專案位於：
- `03-GettingStarted/samples/` - 各語言專屬範例
- `03-GettingStarted/01-first-server/solution/` - 第一個伺服器實作
- `03-GettingStarted/02-client/solution/` - 用戶端實作
- `11-MCPServerHandsOnLabs/` - 完整的資料庫整合實驗

每個範例專案都包含自己的設定說明：

#### TypeScript/JavaScript 專案
```bash
cd <project-directory>
npm install
npm start
```

#### Python 專案
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Java 專案
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## 開發工作流程

### MCP 7-28 就緒度

#### 儲存庫就緒度檢查清單

- [x] <strong>新貢獻者易於理解</strong>: 本檔案說明儲存庫用途、
  結構、貢獻規範與範例設定路徑。
- [x] **建置/測試/lint 命令與確切旗標**:
  - 儲存庫文件 lint：
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - 儲存庫文件連結模式稽核：
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - TypeScript 範例驗證：
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Python 範例驗證：
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Java 範例驗證：
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **可發展為 MCP 工具的一個實際工作流程**:
  `validate_curriculum_change`
- [x] **輸入/與輸出明確** (請參閱下方規格).
- [x] <strong>權限與失敗模式皆有說明</strong> (請參閱下方規格).
- [x] **CI 可測試性明確** (包含確定性命令、明確的
  結束代碼及機器可讀的輸出).

#### 候選 MCP 工具工作流程： `validate_curriculum_change`

##### 目標

驗證課程文件變更與具代表性的範例程式碼
在合併前的狀態。

##### 輸入

- `changed_paths: string[]` (必要) - PR 中變更檔案的相對路徑。
- `run_docs_lint: boolean` (預設 `true`)
- `run_links_audit: boolean` (預設 `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (全部預設 `false`)

##### 輸出

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### 權限

- 讀取工作區檔案並寫入工具產生的產物 (例如 lint
  報告、測試記錄) 僅限；不得寫入 `translations/` 或
  `translated_images/`.
- 執行本機 shell 命令。
- 僅在還原套件時提供選用的網路存取權限 (`npm ci`,
  `python -m pip install`, `mvn` 相依性解析).
- 無權推送、合併或修改 `translations/` 或
  `translated_images/`.

##### 失敗模式

- `E_NO_INPUT_PATHS`: `changed_paths` 空。
- `E_INVALID_PATH`：輸入路徑超出儲存庫根目錄。
- `E_LINT_FAILED`：Markdown lint 傳回非零結束碼。
- `E_LINK_AUDIT_FAILED`：連結稽核命令傳回非零結束碼。
- `E_SAMPLE_TEST_FAILED`：範例測試/建置傳回非零結束碼。
- `E_TIMEOUT`：命令超過設定的逾時時間。

##### 建議的 CI 合約

若要自動化驗證，請設定一項 CI 工作，以便：

- 當 PR 變更 `*.md`、範例程式碼或此檔案時觸發。
- 執行上方列出的確切命令。
- 將記錄保存為產物。
- 任何命令傳回非零結束碼時，讓工作失敗。

#### 若要從此儲存庫發布 MCP 伺服器

- [ ] 請閱讀最新的 MCP `2026-07-28` 變更記錄：
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] 確認選用的 SDK 版本支援 MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] 移除工作階段與交握假設；將每個請求視為
  獨立請求：
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] 傳送 `Mcp-Method` 與 `Mcp-Name` 標頭，供原始 HTTP 請求使用：
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] 若資源不存在，請傳回 Invalid Params (`-32602`) 錯誤。
- [ ] 遷移已棄用的 Roots、Sampling、Logging 和 Dynamic Client
  Registration：
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] 使用 Tasks 擴充功能，而不要使用先前的實驗性核心 API：
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] 檢視 OAuth 與 OpenID Connect 強化措施的授權設定：
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### 文件結構

- **模組 00-12**: 依序排列的核心課程內容 (第 12 模組為 `12-tooling`)
- **翻譯/**: 各語言版本 (自動產生，請勿直接編輯)
- **translated_images/**: 本地化圖片版本 (自動產生)
- **圖片/**: 原始圖片與圖表

### 修改文件

1. 僅編輯根目錄模組目錄中的英文 Markdown 檔案 (00-12)
2. 如有需要，請更新 `images/` 目錄中的圖片
3. co-op-translator GitHub Action 會自動產生翻譯
4. 推送至 main 分支時會重新產生翻譯

### 使用翻譯

- <strong>自動翻譯</strong>: GitHub Actions 工作流程會處理所有翻譯
- <strong>請勿手動編輯</strong> 目錄中的 `translations/` 檔案
- 翻譯中繼資料會嵌入每個翻譯檔案
- 支援超過 48 種語言，包括阿拉伯文、中文、法文、德文、印地文、日文、韓文、葡萄牙文、俄文、西班牙文等

## 測試說明

### 文件驗證

由於此儲存庫主要以文件為主，測試重點如下：

1. <strong>連結模式稽核</strong>: 列出 Markdown 連結以供檢查

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. <strong>程式碼範例驗證</strong>: 測試程式碼範例能否編譯/執行

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Markdown Lint**: 檢查格式一致性

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### 範例專案測試

每種語言的範例都包含自己的測試方式：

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

## 程式碼風格指南

### 文件風格

- 使用清楚且適合初學者的語言
- 適用時，加入多種語言的程式碼範例
- 遵循 Markdown 最佳實務：
  - 使用 ATX 樣式標題 (`#` 語法)
  - 使用包含語言識別符的圍欄程式碼區塊
  - 為圖片加入描述性替代文字
  - 保持行長適中 (沒有硬性限制，但請拿捏適當)

### 程式碼範例風格

#### TypeScript/JavaScript
- 使用 ES modules (`import`/`export`)
- 遵循 TypeScript 嚴格模式慣例
- 加入型別註解
- 以 ES2022 為目標

#### Python
- 遵循 PEP 8 風格指南
- 適當使用型別提示
- 為函式和類別加入文件字串
- 使用新式 Python 功能 (3.10+，SDK 支援的最低版本 `mcp` SDK)

#### Java
- 遵循 Spring Boot 慣例
- 使用 Java 21 功能
- 遵循標準 Maven 專案結構
- 加入 Javadoc 註解

### 檔案組織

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

## 建置與部署

### 文件部署

此存放庫使用 GitHub Pages 或類似服務託管文件 (如適用)。主分支的變更會觸發：

1. 翻譯工作流程 (`.github/workflows/co-op-translator.yml`)
2. 自動翻譯所有英文 Markdown 檔案
3. 視需要將圖片在地化

### 不需要建置程序

此存放庫主要包含 Markdown 文件。核心課程內容不需要編譯或建置步驟。

### 範例專案部署

個別範例專案可能有部署說明：
- 請參閱 `03-GettingStarted/09-deployment/` 以取得 MCP 伺服器部署指南
- Azure Container Apps 部署範例位於 `11-MCPServerHandsOnLabs/`

## 貢獻指南

### 提取要求流程

1. **Fork 並複製存放庫**: Fork 存放庫，並在本機複製你的分支
2. <strong>建立分支</strong>: 使用描述性分支名稱 (例如， `fix/typo-module-3`, `add/python-example`)
3. <strong>進行變更</strong>: 僅編輯英文 Markdown 檔案 (而非翻譯檔案)
4. <strong>在本機測試</strong>: 確認 Markdown 正確呈現
5. **提交 PR**: 使用清楚的 PR 標題和說明
6. **CLA**: 收到提示時，請簽署 Microsoft 貢獻者授權合約

### PR 標題格式

使用清楚且具描述性的標題：
- `[Module XX] Brief description` 適用於特定模組的變更
- `[Samples] Description` 適用於範例程式碼的變更
- `[Docs] Description` 適用於一般文件更新

### 可貢獻的內容

- 修正文件或程式碼範例中的錯誤
- 新增其他語言的程式碼範例
- 釐清並改善現有內容
- 新增案例研究或實用範例
- 回報內容不清楚或有誤的問題

### 請勿進行的事項

- 請勿直接編輯以下目錄中的檔案 `translations/` 目錄
- 請勿編輯 `translated_images/` 目錄
- 未經討論，請勿新增大型二進位檔案
- 未經協調，請勿變更翻譯工作流程檔案

## 其他注意事項

### 存放庫維護

- <strong>變更記錄</strong>: 所有重大變更都記錄在 `changelog.md`
- <strong>學習指南</strong>: 使用 `study_guide.md` 取得課程導覽概覽
- <strong>問題範本</strong>: 使用 GitHub 問題範本回報錯誤和提出功能要求
- <strong>行為準則</strong>: 所有貢獻者都必須遵守 Microsoft 開放原始碼行為準則

### 學習路徑

依序學習各模組 (00-12) 以達到最佳學習效果：
1. **00-02**: 基礎知識 (簡介、核心概念、安全性)
2. **03**: 透過實作開始入門
3. **04-05**: 實際實作與進階主題
4. **06-10**: 社群、最佳實務與真實世界應用
5. **11**: 完整的資料庫整合實驗室 (13 個依序進行的實驗室)
6. **12**: MCP 開發工具

### 支援資源

- <strong>文件</strong>: https://modelcontextprotocol.io/
- <strong>規格</strong>: https://modelcontextprotocol.io/specification/2026-07-28/
- <strong>社群與討論</strong>: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- <strong>相關課程</strong>: 請參閱 README.md，了解其他 Microsoft 學習路徑

### 常見疑難排解

**問：我的 PR 未通過翻譯檢查**
答：請確認你只編輯了根模組目錄中的英文 Markdown 檔案，而非翻譯版本。

**問：如何新增語言?**
答：語言支援透過 co-op-translator 工作流程管理。請開啟問題討論新增語言。

**問：程式碼範例無法運作**
答：請確認你已遵循特定範例 README 中的設定指示。檢查是否已安裝正確版本的相依項目。

**問：圖片沒有顯示**
答：請確認圖片路徑為相對路徑，並使用正斜線。圖片應位於 `images/` 目錄中，或 `translated_images/` 供在地化版本使用。

### 效能注意事項

- 翻譯工作流程可能需要數分鐘才能完成
- 提交前應先最佳化大型圖片
- 讓個別 Markdown 檔案內容精簡且大小適中
- 使用相對連結，以提高可攜性

### 專案治理

此專案遵循 Microsoft 開放原始碼實務：
- 程式碼和文件採用 MIT 授權
- Microsoft 開放原始碼行為準則
- 貢獻時必須簽署 CLA
- 安全性問題：請遵循 SECURITY.md 指南
- 支援：請參閱 SUPPORT.md 取得協助資源

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->