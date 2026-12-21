# AGENTS.md

## 專案概覽

**MCP for Beginners** 是一套開源教育課程，旨在教授模型上下文協定 (MCP) ——一套用於 AI 模型與用戶端應用程式互動的標準化框架。本儲存庫提供全面的學習材料，並附有多種程式語言的實作程式碼範例。

### 主要技術

- <strong>程式語言</strong>: C#、Java、JavaScript、TypeScript、Python、Rust
- **框架與 SDK**: 
  - Modular MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`，前稱 FastMCP) ，適用於 Python
  - LangChain4j (Java)
- <strong>資料庫</strong>: 搭配 pgvector 擴充功能的 PostgreSQL
- <strong>雲端平台</strong>: Azure (Container Apps、OpenAI、Content Safety、Application Insights)
- <strong>建置工具</strong>: npm、Maven、pip、Cargo
- <strong>文件</strong>: 採用 Markdown，並透過自動化方式支援多語言翻譯 (48 種以上語言)

### 架構

- **13 個課程模組 (00-12)**: 由基礎至進階主題的循序學習路徑
- <strong>實作實驗</strong>: 提供多種語言完整解答程式碼的實用練習
- <strong>範例專案</strong>: 可運作的 MCP 伺服器及用戶端實作
- <strong>翻譯系統</strong>: 支援多語言的自動化 GitHub Actions 工作流程
- <strong>圖片資源</strong>: 集中管理的 images 目錄，內含翻譯版本

## 目前的 MCP 版本

查核日期 **2026-12-04 (UTC)** 並參照以下官方來源。這些是
遷移目標，並不表示所有範例都已完成遷移。
規格首頁和完整的已發布版本歷史
均指出 **2026-07-28** 是最新的穩定修訂版。請勿以
草稿或候選版本為目標。

| 元件 | 目標版本 | 協定支援或執行階段政策 | 官方來源 |
|---|---|---|---|
| MCP 規格 | `2026-07-28` | 目前的穩定修訂版 | [規格](https://modelcontextprotocol.io/specification/2026-07-28), [版本](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | 使用目前的 `MCPServer` API，並核實目標協定 | [版本](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | 使用模組化的用戶端、伺服器及核心套件；新範例請勿使用舊版轉接器 | [版本](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/JavaScript Node 轉接器 | `2.1.2` | 轉接器有其獨立的版本序列 | [SDK 套件版本](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | 請核實新版探索及逐個請求的協商功能，而不只是套件版本；2.4.1 (2026-12-04) 修正註解內容序列化、寫入 null 使用者定義屬性，並修正 sampling 中重複 base64 編碼的問題；Tasks 擴充功能是獨立的 `ModelContextProtocol.Extensions.Tasks` 2.4.1 套件 (精確版本相依項目) | [版本](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | 使用 `io.modelcontextprotocol.modern`；舊版 API 並非目標 | [版本](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | 明確選取 `MODERN` ；舊版預設值並不能證明符合規範 | [版本](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | 遷移 API 後，請核實目標協定的行為 | [版本](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK（如替代方案需要 Go） | `1.9.0` | 支援目標修訂版；除非課程有特定理由，否則不要增加其他語言 | [版本](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | 使用此穩定版本，而非較舊的套件鏡像預設版本 | [版本](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| 上游符合性測試套件 | `0.2.0-alpha.12` (提交 `c37eec888e1c6ff140af79987a40008548b7cc5f`) | 固定於 [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml)；預期失敗已列入基準。預發布版本固定項目：npm [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml)標籤 `latest` 早於 (`0.1.16`) ，且沒有為其設定需求集。當有穩定版本涵蓋 `2026-07-28` 時，請重新固定版本 `2026-07-28` | [符合性儲存庫](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | 已查核最新 LTS 版本；範例指示及 CI 請使用相同目標版本 | [版本索引](https://nodejs.org/dist/index.json) |
| .NET SDK / 執行階段 | `10.0.404` / `10.0.15` | 目前有效的 LTS 通道；目標版本 `net10.0` | [版本中繼資料](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | 最新的 LTS Java 系列為 25 | [LTS 系列](https://api.adoptium.net/v3/info/available_releases), [版本](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | 為可重現的範例驗證而選用的受支援 CPython 版本；這並不表示 3.13 是最新的小版本 | [Windows 版本](https://www.python.org/downloads/windows/), [版本](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | 已查核目前的穩定編譯器 | [穩定通道資訊清單](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

每個目前的課程及範例 README 均須註明：

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

為目標。請使用 [修訂版變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
作為遷移清單。單純升級 SDK 並不足夠：請測試
`server/discover`、請求中繼資料、 `resultType`、版本錯誤，以及範例提供的每項
功能。請升級或替換範例，而非將
舊版協定行為當作現行行為。務必明確指出無法避免的阻礙，並將未執行的檢查
標記為 <strong>未驗證</strong> 並說明原因。

在 MCP Inspector 中呼叫成功、成功還原套件，以及上游符合性情境測試通過，分別回答三個不同問題：「對等端是否回應此呼叫？」、「這些套件是否可成功解析？」以及「此實作是否符合此情境的檢查要求？」請勿將其中一項當作另一項的證據。
在 MCP Inspector 中呼叫成功、成功還原套件，以及上游符合性情境測試通過，分別回答三個不同問題：「對等端是否回應此呼叫？」、「這些套件是否可成功解析？」以及「此實作是否符合此情境的檢查要求？」請勿將其中一項當作另一項的證據。
在 MCP Inspector 中呼叫成功、成功還原套件，以及上游符合性情境測試通過，分別回答三個不同問題：「對等端是否回應此呼叫？」、「這些套件是否可成功解析？」以及「此實作是否符合此情境的檢查要求？」請勿將其中一項當作另一項的證據。
在 MCP Inspector 中呼叫成功、成功還原套件，以及上游符合性情境測試通過，分別回答三個不同問題：「對等端是否回應此呼叫？」、「這些套件是否可成功解析？」以及「此實作是否符合此情境的檢查要求？」請勿將其中一項當作另一項的證據。
在 MCP Inspector 中呼叫成功、成功還原套件，以及上游符合性情境測試通過，分別回答三個不同問題：「對等端是否回應此呼叫？」、「這些套件是否可成功解析？」以及「此實作是否符合此情境的檢查要求？」請勿將其中一項當作另一項的證據。

**審核歷史:** 較早日期的審核及差距分析仍保留在歷史記錄中
以便追溯。若較新的審核或本表與較早的記錄不一致，應以日期較新的來源為準。更新引用較早審核的頁面時，請明確說明此點，切勿刪除較早的記錄。
以便追溯。若較新的審核或本表與較早的記錄不一致，應以日期較新的來源為準。更新引用較早審核的頁面時，請明確說明此點，切勿刪除較早的記錄。
以便追溯。若較新的審核或本表與較早的記錄不一致，應以日期較新的來源為準。更新引用較早審核的頁面時，請明確說明此點，切勿刪除較早的記錄。

## 設定指令

這是一個以文件為主的儲存庫。大部分設定工作都在個別範例專案及實驗中進行。

### 儲存庫設定

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### 使用範例專案

範例專案位於：
- `03-GettingStarted/samples/` 特定語言的範例
- `03-GettingStarted/01-first-server/solution/` 首個伺服器實作
- `03-GettingStarted/02-client/solution/` 用戶端實作
- `11-MCPServerHandsOnLabs/` 完整的資料庫整合實驗

每個範例專案均附有自己的設定指示：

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

### MCP 7-28 就緒狀態

#### 儲存庫就緒檢查清單

- [x] <strong>新貢獻者易於理解</strong>: 本檔案說明儲存庫目的、
  結構、貢獻規則及範例設定路徑。
- [x] **建置/測試/lint 指令及精確旗標**:
  - 儲存庫文件 lint：
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - 儲存庫文件連結模式審核：
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - TypeScript 範例驗證：
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Python 範例驗證：
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Java 範例驗證：
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **可轉化為 MCP 工具的實際工作流程**:
  `validate_curriculum_change`
- [x] **輸入/及輸出均明確列出** (請參閱下方規格).
- [x] <strong>已記錄權限及失敗模式</strong> (請參閱下方規格).
- [x] **CI 可測試性明確** (確定性指令、明確的
  結束代碼及機器可讀輸出).

#### MCP 工具候選工作流程： `validate_curriculum_change`

##### 目標

在合併前驗證課程文件變更及具代表性的範例程式碼
狀態。

##### 輸入

- `changed_paths: string[]` (必需) — PR 中變更的相對路徑。
- `run_docs_lint: boolean` (預設 `true`)
- `run_links_audit: boolean` (預設 `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (預設為全部 `false`)

##### 輸出

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### 權限

- 讀取工作區檔案，並寫入工具產生的產物 (例如 lint
  報告、測試記錄) 僅限；不得寫入 `translations/` 或
  `translated_images/`.
- 執行本機 shell 指令。
- 僅在還原套件時可選擇存取網絡 (`npm ci`,
  `python -m pip install`, `mvn` 相依性解析).
- 不得推送、合併或修改 `translations/` 或
  `translated_images/`.

##### 失敗模式

- `E_NO_INPUT_PATHS`: `changed_paths` 空白。
- `E_INVALID_PATH`：輸入路徑超出儲存庫根目錄。
- `E_LINT_FAILED`：Markdown lint 以非零狀態碼結束。
- `E_LINK_AUDIT_FAILED`：連結審核指令以非零狀態碼結束。
- `E_SAMPLE_TEST_FAILED`：範例測試/或建置以非零狀態碼結束。
- `E_TIMEOUT`：指令超出設定的逾時時間。

##### 建議的 CI 合約

如要自動化驗證，請設定 CI 工作：

- 在涉及 `*.md`、範例程式碼或本檔案的提取要求中觸發。
- 執行上方列出的精確指令。
- 將記錄保存為產物。
- 任何非零結束代碼均令工作失敗。

#### 若要從此儲存庫發佈 MCP 伺服器

- [ ] 請閱讀最終的 MCP `2026-07-28` 變更記錄：
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] 核實所選 SDK 版本支援 MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] 移除工作階段及交握假設；將每個請求視為
  獨立的請求：
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] 對原始 HTTP 請求傳送 `Mcp-Method` 及 `Mcp-Name` 標頭：
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] 資源不存在時，回傳 Invalid Params (`-32602`) 。
- [ ] 遷移已棄用的 Roots、Sampling、Logging 及 Dynamic Client Registration：
  遷移已棄用的 Roots、Sampling、Logging 及 Dynamic Client Registration：
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] 請使用 Tasks 擴充功能，而非先前的實驗性核心 API：
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] 檢視 OAuth 及 OpenID Connect 強化的授權設定：
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### 文件結構

- **模組 00-12**: 依序排列的核心課程內容 (第 12 個模組是 `12-tooling`)
- **翻譯/**: 特定語言版本 (自動產生，請勿直接編輯)
- **translated_images/**: 本地化圖片版本 (自動產生)
- **images/**: 原始圖片及圖表

### 修改文件

1. 只編輯根目錄模組資料夾中的英文 Markdown 檔案 (00-12)
2. 如有需要，請更新 `images/` 目錄中的圖片
3. co-op-translator GitHub Action 會自動產生翻譯
4. 推送至 main 分支時會重新產生翻譯

### 使用翻譯

- <strong>自動翻譯</strong>: GitHub Actions 工作流程會處理所有翻譯
- <strong>請勿手動編輯</strong> 目錄中的檔案 `translations/` 目錄
- 翻譯中繼資料已嵌入各翻譯檔案
- 支援的語言：48 種以上，包括阿拉伯文、中文、法文、德文、印地文、日文、韓文、葡萄牙文、俄文、西班牙文等

## 測試指示

### 文件驗證

由於這主要是一個文件儲存庫，測試重點包括：

1. <strong>連結模式審核</strong>: 列出 Markdown 連結以供審核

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

3. **Markdown Lint**: 檢查格式是否一致

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### 範例專案測試

每種語言的範例均包含自己的測試方式：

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

- 使用清晰、適合初學者的語言
- 在適用情況下，加入多種語言的程式碼範例
- 遵循 Markdown 最佳做法：
  - 使用 ATX 風格標題 (`#` 語法)
  - 使用附有語言識別碼的圍欄程式碼區塊
  - 為圖片加入描述性替代文字
  - 保持合理的行長 (沒有硬性限制，但請自行斟酌)

### 程式碼範例風格

#### TypeScript/JavaScript
- 使用 ES 模組 (`import`/`export`)
- 遵循 TypeScript 嚴格模式慣例
- 加入類型註釋
- 以 ES2022 為目標

#### Python
- 遵循 PEP 8 風格指南
- 適當時使用類型提示
- 為函式和類別加入文件字串
- 使用現代 Python 功能 (3.10+，這是 `mcp` SDK 支援的最低版本)

#### Java
- 遵循 Spring Boot 慣例
- 使用 Java 21 功能
- 遵循標準 Maven 專案結構
- 加入 Javadoc 註釋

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

此儲存庫使用 GitHub Pages 或類似服務託管文件 (如適用)。對主分支的變更會觸發：

1. 翻譯工作流程 (`.github/workflows/co-op-translator.yml`)
2. 自動翻譯所有英文 Markdown 檔案
3. 按需要將圖片本地化

### 無需建置程序

此儲存庫主要包含 Markdown 文件。核心課程內容無需編譯或建置。

### 範例專案部署

個別範例專案可能附有部署指引：
- 請參閱 `03-GettingStarted/09-deployment/` 以了解 MCP 伺服器部署指引
- Azure Container Apps 部署範例位於 `11-MCPServerHandsOnLabs/`

## 貢獻指南

### 提取要求流程

1. <strong>複製及複製儲存庫</strong>: 複製儲存庫，並在本機複製你的分支
2. <strong>建立分支</strong>: 使用具描述性的分支名稱 (例如， `fix/typo-module-3`, `add/python-example`)
3. <strong>作出變更</strong>: 只編輯英文 Markdown 檔案 (而非翻譯檔案)
4. <strong>在本機測試</strong>: 確認 Markdown 顯示正確
5. **提交 PR**: 使用清晰的 PR 標題和描述
6. **CLA**: 收到提示時，請簽署 Microsoft 貢獻者授權協議

### PR 標題格式

使用清晰、具描述性的標題：
- `[Module XX] Brief description` 適用於模組特定的變更
- `[Samples] Description` 適用於範例程式碼的變更
- `[Docs] Description` 適用於一般文件更新

### 可貢獻的內容

- 修正文檔或程式碼範例中的錯誤
- 以其他語言編寫新的程式碼範例
- 釐清及改進現有內容
- 新增案例研究或實用範例
- 回報含糊或錯誤內容的問題

### 不應採取的做法

- 請勿直接編輯 `translations/` 目錄中的檔案
- 請勿編輯 `translated_images/` 目錄
- 未經討論，請勿加入大型二進位檔案
- 未經協調，請勿更改翻譯工作流程檔案

## 其他備註

### 儲存庫維護

- <strong>變更記錄</strong>: 所有重大變更均記錄於 `changelog.md`
- <strong>學習指南</strong>: 使用 `study_guide.md` 了解課程導覽概覽
- <strong>問題範本</strong>: 使用 GitHub 問題範本回報錯誤及提出功能要求
- <strong>行為守則</strong>: 所有貢獻者均須遵守 Microsoft 開源行為守則

### 學習路徑

按順序學習各模組 (00-12) 以達致最佳學習效果：
1. **00-02**: 基礎知識 (簡介、核心概念、安全性)
2. **03**: 透過實作開始入門
3. **04-05**: 實際應用及進階主題
4. **06-10**: 社群、最佳做法及真實應用
5. **11**: 全面的資料庫整合實驗 (13 個循序漸進的實驗)
6. **12**: MCP 開發工具

### 支援資源

- <strong>文件</strong>: https://modelcontextprotocol.io/
- <strong>規格</strong>: https://modelcontextprotocol.io/specification/2026-07-28/
- <strong>社群及討論</strong>: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- <strong>相關課程</strong>: 請參閱 README.md，了解其他 Microsoft 學習路徑

### 常見疑難排解

**問：我的 PR 未能通過翻譯檢查**
答：請確保你只編輯了根模組目錄中的英文 Markdown 檔案，而非翻譯版本。

**問：如何新增語言?**
答：語言支援透過 co-op-translator 工作流程管理。請開啟問題，討論新增語言事宜。

**問：程式碼範例無法運作**
答：請確保你已遵循相關範例 README 中的設定指引。檢查是否已安裝正確版本的相依項目。

**問：圖片無法顯示**
答：請確認圖片路徑為相對路徑，並使用正斜線。圖片應放在 `images/` 目錄內，或 `translated_images/` 以供本地化版本使用。

### 效能注意事項

- 翻譯工作流程可能需要數分鐘才能完成
- 提交前應先最佳化大型圖片
- 保持個別 Markdown 檔案主題明確且大小合理
- 使用相對連結，以提高可移植性

### 專案管治

本專案遵循 Microsoft 開源實踐：
- 程式碼和文件採用 MIT 授權條款
- Microsoft 開源行為守則
- 貢獻者必須簽署 CLA
- 安全問題：請遵循 SECURITY.md 指引
- 支援：請參閱 SUPPORT.md，了解支援資源

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->