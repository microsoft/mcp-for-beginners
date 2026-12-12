# 設定常見的 MCP 主機用戶端

本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 初學者；選修。 **預估時間:** 45–90 分鐘，不含
設定時間。 **先修條件:** [你的第一個伺服器](../01-first-server/README.md).

**選修路徑:** 從 [你的第一個伺服器](../01-first-server/README.md);
接著返回 [學習路徑](../README.md#your-learning-path).

> [!NOTE]
> 本指南中的 HTTP 範例使用 **Streamable HTTP** 傳輸方式，伺服器位於
> 伺服器的 `/mcp` 端點 (例如 `http://localhost:8080/mcp`)。
> 較舊的 HTTP+SSE 傳輸方式 (`/sse` 端點) 已在 MCP 規格中棄用
> `2025-03-26`；僅用於尚未遷移的舊版伺服器。
> 這些 `localhost` 範例僅供本機使用。遠端伺服器需要 HTTPS，以及
> 適當的驗證與授權。

本指南說明如何在常見的 AI 主機
應用程式中設定及使用 MCP 伺服器。每個主機的設定方式各不相同。請查看其
文件，確認是否支援伺服器的協定版本與功能。

## 你將學到什麼

辨識主機及其 MCP 用戶端、選擇本機或 HTTP 連線方式，並
在連線前檢視伺服器所需的權限。

## 什麼是 MCP 主機？

一個 **MCP 主機** 是會為每個連線的伺服器建立 MCP 用戶端的 AI 應用程式。
主機是你使用的介面；用戶端會與伺服器交換訊息，而伺服器則提供工具與資料。
主機是你使用的介面；用戶端會與伺服器交換訊息，而伺服器則提供工具與資料。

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

## 先決條件

- 要連線的 MCP 伺服器 (請參閱 [模組 3.1 - 第一個伺服器](../01-first-server/README.md))
- 已安裝在系統上的主機應用程式
- 熟悉 JSON 設定檔的基本用法

---

## 1. Claude Desktop

**Claude Desktop** 是 Anthropic 推出的官方桌面應用程式，原生支援 MCP。

### 安裝 Claude Desktop

1. 從以下位置下載 Claude Desktop： [claude.ai/下載](https://claude.ai/download)
2. 安裝並使用你的 Anthropic 帳戶登入

### 設定 Claude Desktop

Claude Desktop 使用 JSON 設定檔來定義 MCP 伺服器。
以下路徑和範例伺服器名稱僅為佔位內容；請替換為
你已安裝伺服器的命令。執行每個命令前請先檢查。

**設定檔位置:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**設定範例:**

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

### 設定選項

| 欄位 | 說明 | 範例 |
|-------|-------------|---------|
| `command` | 要執行的可執行檔 | `"python"`, `"node"`, `"npx"` |
| `args` | 命令列引數 | `["-m", "my_server"]` |
| `env` | 環境變數 | `{"API_KEY": "xxx"}` |
| `cwd` | 工作目錄 | `"/path/to/server"` |

> **遠端伺服器:** `claude_desktop_config.json` 會啟動本機 (stdio)
> 伺服器。若要將 Claude Desktop 連線至遠端 Streamable HTTP 伺服器，請開啟
> **設定 → 連接器 → 新增自訂連接器** 並輸入伺服器的
> `https://.../mcp` URL。請參閱 [連線至遠端 MCP 伺服器](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### 測試設定

1. 儲存設定檔
2. 完全重新啟動 Claude Desktop (結束並重新開啟)
3. 開啟新的對話
4. 查看是否出現 🔌 圖示，表示伺服器已連線
5. 試著要求 Claude 使用其中一個工具

### Claude Desktop 疑難排解

**伺服器未顯示:**
- 使用 JSON 驗證工具檢查設定檔語法
- 確認命令路徑正確
- 查看 Claude Desktop 記錄：說明 → 顯示記錄

**伺服器啟動時當機:**
- 先在終端機手動測試伺服器
- 檢查環境變數是否正確設定
- 確認已安裝所有相依項目

---

## 2. 搭配 GitHub Copilot 的 VS Code

VS Code 可透過 GitHub Copilot Chat 擴充功能支援 MCP。

### VS Code 先決條件

1. 已安裝 VS Code 1.99+
2. 已安裝 GitHub Copilot 擴充功能
3. 已安裝 GitHub Copilot Chat 擴充功能

### 設定 VS Code

若要開始新的 Copilot 工作階段，請依照 [VS Code 課程](../04-vscode/README.md)
操作並使用原生 Copilot 設定。以下範例採用舊版
由編輯器管理的格式，適用於已棄用的 Local harness；符合資格的現有
項目可轉送至 Copilot。請參閱 [設定參考資料](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
了解不同格式及其限制。

<strong>舊版工作區設定</strong> (`.vscode/mcp.json`):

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

使用 `"type": "http"` 處理採用 Streamable HTTP 傳輸方式的伺服器，並 `"type": "sse"` 僅用於仍採用舊版 HTTP+SSE 傳輸方式的伺服器。

**舊版使用者設定:** 由編輯器管理的使用者項目使用相同的
`servers` 格式，例如：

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

請參閱 [在 VS Code 中使用 MCP 伺服器](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) 了解所有選項。

### 在 VS Code 中使用 MCP

1. 開啟聊天工作階段並選取 **Copilot** 作為工作階段目標。
2. 在聊天輸入框中選取 <strong>設定工具</strong> 即可檢視 MCP 工具並啟用或停用它們
3. 使用自然語言呼叫工具：「用計算機計算 25 * 48」

### VS Code 疑難排解

**MCP 伺服器未載入:**
- 檢查輸出面板 →「MCP」中的錯誤記錄
- 重新載入視窗：Ctrl+Shift+P →「Developer: Reload Window」
- 先確認伺服器可獨立執行

---

## 3. Cursor

**Cursor** 是內建 MCP 支援、以 AI 為核心的程式碼編輯器。

### 安裝 Cursor

1. 從以下位置下載 Cursor： [cursor.com](https://cursor.com)
2. 安裝並登入

### 設定 Cursor

Cursor 使用與 Claude Desktop 類似的設定格式。

**設定檔位置:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**設定範例:**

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

此 `github` 項目使用 GitHub 官方的遠端 MCP 伺服器 ([github/github-mcp-server](https://github.com/github/github-mcp-server))；較舊的 `@modelcontextprotocol/server-github` npm 套件已封存且不再維護。 `${env:GITHUB_PAT}` 會從你的環境讀取 GitHub 個人存取權杖，因此權杖不會儲存在檔案中。

### 在 Cursor 中使用 MCP

1. 開啟 Cursor 的 AI 聊天 (Ctrl+L / Cmd+L)
2. MCP 工具會自動顯示在建議中
3. 要求 AI 使用已連線的伺服器執行工作

---

## 4. Cline

**Cline** 是開放原始碼的程式碼代理工具，可作為 VS Code 擴充功能、JetBrains 外掛程式及命令列工具執行。三者共用相同的 MCP 支援。以下章節使用 CLI。

### 安裝 Cline

```bash
npm install -g cline
```

### 設定 Cline

請先登入或設定模型提供者：

```bash
cline auth
```

使用互動式精靈新增 MCP 伺服器。若為 stdio 伺服器，後續所有內容 `--` 都是命令及其引數；遠端伺服器則需指定傳輸方式與 URL：

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

精靈需要互動式終端機 (TTY).

### 使用 Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

請參閱 `cline --help` 以及 [cline.bot](https://cline.bot) 了解所有選項。

---

## 5. Windsurf

**Windsurf** 是另一款支援 MCP 的 AI 程式碼編輯器。

### 設定 Windsurf

Windsurf 現已成為 Devin Desktop 的一部分，MCP 設定方式也有所變更。MCP 伺服器會設定在 `mcp_config.json` 檔案中，可供專案使用 (並提交至存放庫) 或供你的使用者使用。檔案位置與格式請參閱 [MCP 文件](https://docs.windsurf.com/windsurf/cascade/mcp)。它支援 stdio、Streamable HTTP 和 SSE 傳輸方式。

---

## 傳輸類型比較

請查看主機目前的文件，確認支援的傳輸方式與協定
版本。MCP 定義了兩種標準傳輸方式：

- **stdio** (標準輸入/輸出) 會將主機連線至其啟動的本機程序。
- **Streamable HTTP** 可連線至本機或遠端伺服器 (端點通常
  `/mcp`).

舊版 HTTP+SSE (`/sse`) 已棄用。有些主機仍接受此方式來支援舊版
伺服器，但新伺服器應使用 Streamable HTTP。

---

## 常見疑難排解

### 伺服器無法啟動

1. **先手動測試伺服器:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **檢查命令路徑:**
   - 盡可能使用絕對路徑
   - 確認可執行檔位於 PATH 中

3. **確認相依項目:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### 伺服器已連線，但工具無法運作

1. <strong>檢查伺服器記錄</strong> - 大多數主機都提供記錄選項
2. <strong>確認工具已註冊</strong> - 使用 MCP Inspector 進行測試
3. <strong>檢查權限</strong> - 某些工具需要檔案/與網路存取權限

### 未傳遞環境變數

- 有些主機會清理環境變數
- 請明確使用 `env` 設定欄位
- 避免在設定檔中放入敏感資料 (使用密鑰管理)

---

## 安全性最佳實務

1. **絕不要提交 API 金鑰** 至設定檔
2. <strong>使用環境變數</strong> 存放敏感資料
3. <strong>限制伺服器權限</strong> 僅授予必要權限
4. <strong>檢查伺服器程式碼</strong> 再授予其存取系統的權限
5. <strong>使用允許清單</strong> 管理檔案系統與網路存取

## 檢查你是否理解

為什麼將伺服器加入主機前要先檢查？伺服器的工具可能會存取
檔案或網路，並使用你在電腦上授予的權限。

## 摘要

MCP 主機會透過用戶端連線至各個伺服器。請選擇雙方都支援的傳輸方式，
並在連線前檢查伺服器的權限。

---

## 接下來

返回 [學習路徑](../README.md#your-learning-path)。相關
資料請參閱 [MCP Inspector](../13-mcp-inspector/README.md),
[你的第一個伺服器](../01-first-server/README.md)，或
[進階主題](../../05-AdvancedTopics/README.md).

---

## 其他資源

- [Claude Desktop MCP 文件](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [在 VS Code 中使用 MCP 伺服器](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP 規格 - 傳輸方式](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Cursor MCP 文件](https://cursor.com/docs/context/mcp)
- [官方 MCP 伺服器登錄表](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->