# 設定常用 MCP 主機用戶端

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 初級；選修。 **預計時間:** 45–90 分鐘，不包括
設定時間。 **先備條件:** [你的第一個伺服器](../01-first-server/README.md).

**選修路徑:** 從 [你的第一個伺服器](../01-first-server/README.md);
然後返回 [學習路徑](../README.md#your-learning-path).

> [!NOTE]
> 本指南中的 HTTP 範例使用 **Streamable HTTP** 傳輸方式，服務位於
> 伺服器的 `/mcp` 端點 (例如 `http://localhost:8080/mcp`)。
> 較舊的 HTTP&#43;SSE 傳輸方式 (`/sse` 端點) 已在 MCP 規格中棄用
> `2025-03-26`；只適用於尚未遷移的舊版伺服器。
> 這些 `localhost` 範例僅供本機使用。遠端伺服器需要 HTTPS 及
> 適當的驗證和授權。

本指南涵蓋如何在常用的 AI 主機
應用程式中設定和使用 MCP 伺服器。各主機的設定方式都不同。請查閱其
文件，以確認是否支援伺服器所用的協定修訂版本和功能。

## 你將學到的內容

識別主機及其 MCP 用戶端、選擇本機或 HTTP 連線，並
在連線前檢視伺服器所需的權限。

## 甚麼是 MCP 主機？

一個 **MCP 主機** 是會為每個連線的伺服器建立 MCP 用戶端的 AI 應用程式。主機是你使用的介面；用戶端會
與伺服器交換訊息，而伺服器則提供工具和資料。
先備條件

```mermaid
flowchart LR
    User[👤 User] --> Host[🖥️ MCP Host]
    Host --> C1[MCP Client A] --> S1[MCP Server A]
    Host --> C2[MCP Client B] --> S2[MCP Server B]
    Host --> C3[MCP Client C] --> S3[MCP Server C]
    
    subgraph "Popular Hosts"
        H1[Claude Desktop]
        H2[VS Code]
        H3[Cursor]
        H4[Cline]
        H5[Windsurf]
    end
```

## 需要連線的 MCP 伺服器

- 請參閱 (模組 3&#46;1 &#45; 第一個伺服器 [已在系統安裝主機應用程式](../01-first-server/README.md))
- 基本認識 JSON 設定檔
- 1&#46; Claude Desktop

---

## Claude Desktop

**是 Anthropic 的官方桌面應用程式，原生支援 MCP。** 安裝 Claude Desktop

### 從以下網址下載 Claude Desktop：

1. claude&#46;ai [download/使用你的 Anthropic 帳戶安裝並登入](https://claude.ai/download)
2. 設定 Claude Desktop

### Claude Desktop 使用 JSON 設定檔來定義 MCP 伺服器。

以下路徑和伺服器名稱範例僅供示意；請替換為
你已安裝伺服器的指令。執行前請檢視每個指令。
設定檔位置

**macOS:**
- **Windows**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Linux**: `%APPDATA%\Claude\claude_desktop_config.json`
- <strong>設定範例</strong>: `~/.config/Claude/claude_desktop_config.json`

**設定選項:**

```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": ["-m", "mcp_calculator_server"],
      "env": {
        "PYTHONPATH": "/path/to/your/server"
      }
    },
    "weather": {
      "command": "node",
      "args": ["/path/to/weather-server/build/index.js"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

### 欄位

| 說明 | 範例 | 要執行的可執行檔 |
|-------|-------------|---------|
| `command` | 命令列引數 | `"python"`, `"node"`, `"npx"` |
| `args` | 環境變數 | `["-m", "my_server"]` |
| `env` | 工作目錄 | `{"API_KEY": "xxx"}` |
| `cwd` | 遠端伺服器 | `"/path/to/server"` |

> **會啟動本機:** `claude_desktop_config.json` stdio (伺服器。若要將 Claude Desktop 連線至遠端 Streamable HTTP 伺服器，請開啟)
> 設定 → 連接器 → 新增自訂連接器
> <strong>並輸入伺服器的</strong> URL。請參閱
> `https://.../mcp` 連線至遠端 MCP 伺服器 [測試設定](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### 儲存設定檔

1. 完全重新啟動 Claude Desktop
2. 結束並重新開啟 (開啟新的對話)
3. 查看是否有 🔌 圖示，表示伺服器已連線
4. 試着要求 Claude 使用其中一項工具
5. Claude Desktop 疑難排解

### 伺服器未顯示

**使用 JSON 驗證器檢查設定檔語法:**
- 確保指令路徑正確
- 查看 Claude Desktop 記錄：說明 → 顯示記錄
- 伺服器啟動時崩潰

**先在終端機手動測試伺服器:**
- 檢查環境變數是否已正確設定
- 確保已安裝所有相依項目
- 2&#46; VS Code 與 GitHub Copilot

---

## VS Code 透過 GitHub Copilot Chat 擴充功能支援 MCP。

VS Code 先備條件

### 已安裝 VS Code 1&#46;99 或更新版本

1. 已安裝 GitHub Copilot 擴充功能
2. 已安裝 GitHub Copilot Chat 擴充功能
3. 設定 VS Code

### 如要開始新的 Copilot 工作階段，請參閱

VS Code 課程 [並使用原生 Copilot 設定。以下範例採用較舊的](../04-vscode/README.md)
由編輯器管理的格式，適用於已棄用的 Local harness；符合資格的現有
項目可以轉交給 Copilot。不同格式和限制請參閱
設定參考 [。](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
舊版工作區設定

<strong>使用</strong> (`.vscode/mcp.json`):

```json
{
  "servers": {
    "my-calculator": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_calculator_server"]
    },
    "my-remote-server": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

於採用 Streamable HTTP 傳輸方式的伺服器，並且 `"type": "http"` 只用於仍採用舊版 HTTP&#43;SSE 傳輸方式的伺服器。 `"type": "sse"` 舊版使用者設定

**由編輯器管理的使用者項目使用相同的:** 格式，例如：
`servers` 如需所有選項，請參閱

```json
{
  "servers": {
    "memory": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

在 VS Code 中使用 MCP 伺服器 [。](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) 在 VS Code 中使用 MCP

### 開啟聊天工作階段並選擇

1. Copilot **作為工作階段目標。** 在聊天輸入框中選擇
2. 設定工具 **以查看 MCP 工具並啟用或停用它們** 使用自然語言呼叫工具：「用計算機計算 25
3. 48」 * VS Code 疑難排解

### MCP 伺服器未載入

**查看輸出面板 →「MCP」中的錯誤記錄:**
- 重新載入視窗：Ctrl&#43;Shift&#43;P →「Developer&#58; Reload Window」
- 先確認伺服器能獨立執行
- 3&#46; Cursor

---

## Cursor

**是一款以 AI 為核心並內置 MCP 支援的程式碼編輯器。** 安裝 Cursor

### 從以下網址下載 Cursor：

1. cursor&#46;com [安裝並登入](https://cursor.com)
2. 設定 Cursor

### Cursor 使用與 Claude Desktop 類似的設定格式。

設定檔位置

**macOS:**
- **Windows**: `~/.cursor/mcp.json`
- **Linux**: `%USERPROFILE%\.cursor\mcp.json`
- <strong>設定範例</strong>: `~/.cursor/mcp.json`

**此:**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${env:GITHUB_PAT}"
      }
    }
  }
}
```

項目使用 GitHub 官方的遠端 MCP 伺服器 `github` github ([github&#45;mcp&#45;server/；較舊的](https://github.com/github/github-mcp-server))npm 套件已封存且不再維護。 `@modelcontextprotocol/server-github` 會從你的環境讀取 GitHub 個人存取權杖，因此權杖不會儲存在檔案中。 `${env:GITHUB_PAT}` 在 Cursor 中使用 MCP

### 開啟 Cursor 的 AI 聊天

1. Ctrl&#43;L (Cmd&#43;L / MCP 工具會自動顯示在建議中)
2. 要求 AI 使用已連線的伺服器執行工作
3. 4&#46; Cline

---

## Cline

**是一款開源編碼代理，可作為 VS Code 擴充功能、JetBrains 外掛程式及命令列工具執行。這些版本共用相同的 MCP 支援。以下部分使用 CLI。** 安裝 Cline

### 設定 Cline

```bash
npm install -g cline
```

### 請先登入或設定模型供應商：

使用互動式精靈新增 MCP 伺服器。對於 stdio 伺服器，後面的所有內容

```bash
cline auth
```

都是指令及其引數；遠端伺服器則需要傳輸方式和 URL： `--` 精靈需要互動式終端機

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

TTY (使用 Cline).

### 如需所有選項，請參閱

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

及 `cline --help` cline&#46;bot [。](https://cline.bot) 5&#46; Windsurf

---

## Windsurf

**是另一款支援 MCP 的 AI 程式碼編輯器。** 設定 Windsurf

### Windsurf 現已成為 Devin Desktop 的一部分，其 MCP 設定方式亦已變更。MCP 伺服器是在

檔案中設定，適用於專案 `mcp_config.json` （已提交至存放庫） (或你的使用者設定。檔案位置和格式載於) MCP 文件 [。它支援 stdio、Streamable HTTP 和 SSE 傳輸方式。](https://docs.windsurf.com/windsurf/cascade/mcp)傳輸類型比較

---

## 請查閱主機目前的文件，確認支援的傳輸方式和協定

版本。MCP 定義了兩種標準傳輸方式：
stdio

- <strong>標準輸入</strong> (輸出/將主機連線至由主機啟動的本機程序。) Streamable HTTP
- <strong>可連線至本機或遠端伺服器</strong> 端點通常 (舊版 HTTP&#43;SSE
  `/mcp`).

已棄用。部分主機仍接受此方式連線至舊版 (`/sse`) 伺服器，但新伺服器應使用 Streamable HTTP。
常見疑難排解

---

## 伺服器無法啟動

### 先手動測試伺服器

1. **檢查指令路徑:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **盡可能使用絕對路徑:**
   - 確保可執行檔位於 PATH 中
   - 確認相依項目

3. **伺服器已連線，但工具無法使用:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### 查看伺服器記錄

1. **&#45; 大部分主機都有記錄選項** 確認工具已註冊
2. **&#45; 使用 MCP Inspector 進行測試** 檢查權限
3. **&#45; 有些工具需要檔案** 和網絡存取權限/未傳遞環境變數

### 有些主機會清理環境變數

- 明確使用
- 設定欄位 `env` 避免在設定檔中放入敏感資料
- 使用密碼管理 (安全最佳做法)

---

## 切勿將 API 金鑰提交至

1. <strong>設定檔</strong> 使用環境變數
2. <strong>存放敏感資料</strong> 限制伺服器權限
3. <strong>只授予所需權限</strong> 檢視伺服器程式碼
4. <strong>然後才授予其存取系統的權限</strong> 使用允許清單
5. <strong>管理檔案系統和網絡存取</strong> 檢查你是否理解

## 為甚麼在將伺服器新增至主機前要先檢視它？伺服器的工具可能會存取

你電腦上獲授權存取的檔案或網絡。
摘要

## MCP 主機會透過用戶端連線至各個伺服器。選擇雙方都支援的傳輸方式，並在連線前檢視伺服器的權限。

下一步
返回

---

## 學習路徑

。相關 [資料請參閱](../README.md#your-learning-path)MCP Inspector
你的第一個伺服器 [，或](../13-mcp-inspector/README.md),
[進階主題](../01-first-server/README.md)。
[其他資源](../../05-AdvancedTopics/README.md).

---

## Claude Desktop MCP 文件

- [在 VS Code 中使用 MCP 伺服器](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [MCP 規格 &#45; 傳輸方式](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [Cursor MCP 文件](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [官方 MCP 伺服器登記庫](https://cursor.com/docs/context/mcp)
- [追加資源](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->