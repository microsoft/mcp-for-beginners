# 使用 MCP Inspector 偵錯

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 初學者。 **預估時間:** 30–45 分鐘，不含設定時間。
**先修課程:** [你的第一個伺服器](../01-first-server/README.md) 以及
[Streamable HTTP](../06-http-streaming/README.md).

**學習路徑:** [上一課：Streamable HTTP](../06-http-streaming/README.md) |
[下一課：MCP 安全性](../../02-Security/README.md).

> [!NOTE]
> 本指南中的網路範例使用 **Streamable HTTP** 傳輸方式
> (`--transport http`) 以及伺服器的 `/mcp` 端點。較舊的 HTTP+SSE
> 傳輸方式 (`/sse` 端點) 已在 MCP 規格中棄用 `2025-03-26`；請
> `--transport sse` 僅用於測試尚未遷移的舊版伺服器。

MCP **Inspector** 是不可或缺的偵錯工具，可讓你以互動方式測試及疑難排解 MCP 伺服器，無須完整的 AI 主機應用程式。你可以把它想成「MCP 版的 Postman」——它提供視覺化介面，讓你傳送要求、檢視回應，並瞭解伺服器的行為。

## 你將學到什麼

將 Inspector 連線至伺服器、檢查伺服器的工具與回應，並運用錯誤
詳細資料來疑難排解要求。

## 為什麼要使用 MCP Inspector？

建置 MCP 伺服器時，你經常會遇到以下問題：

- **"我的伺服器到底有沒有在執行?"** - Inspector 會顯示連線狀態
- **"我的工具是否正確註冊?"** - Inspector 會列出所有可用工具
- **"回應格式是什麼?"** - Inspector 會顯示完整的 JSON 回應
- **"為什麼這個工具無法運作?"** - Inspector 會顯示詳細的錯誤訊息

## 先決條件

- Node.js 26.14.0 LTS (用於命令列檢查)
- npm (隨 Node.js 一併安裝)
- 要測試的 MCP 伺服器 (請參閱 [模組 3.1 - 第一個伺服器](../01-first-server/README.md))

## 安裝

Inspector 2.17.0 受到一則 [上游安全公告](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
影響。請改用已修補的 2.18.0 版本。

這些命令需要能從你的 npm 登錄檔取得 Inspector 2.18.0。
如果登錄檔找不到該版本，請使用
[從原始碼建置的說明](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
改用僅限 CLI 的替代方案，而不要改用較舊版本。

### 選項 1：使用 npx 執行 (建議用於快速測試)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### 選項 2：全域安裝

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### 選項 3：加入專案

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

加入 `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## 連線至伺服器

在 UI 中選取通訊協定世代 <strong>現代</strong> 。CLI 命令必須包含
`--protocol-era modern`；臨時指定目標時，預設值可能是舊版。
上方的原始碼建置替代方案適用於 CLI，不適用於 Web UI。

若要查看完整的本機範例，請依照
[TypeScript 第一個伺服器指南](../01-first-server/solution/typescript/README.md):
安裝並建置伺服器，然後使用其 Inspector CLI 命令列出 `add`
工具。以下命令使用佔位伺服器路徑；請將其替換為你自己的伺服器
路徑。

### stdio 伺服器 (本機程序)

適用於透過標準輸入/輸出進行通訊的伺服器：

Inspector 會以最精簡的環境啟動伺服器，因此不會自動傳遞 Shell 變數。
僅用於非敏感值。 `-e` 請使用
若伺服器需要認證資料，請使用適合你環境的安全認證機制，
而不要將機密放入引數中。

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

命令引數可能會出現在程序清單和 Shell 記錄中。請勿
在命令列中輸入真實的認證資料。

### Streamable HTTP 伺服器 (網路)

適用於以 HTTP 服務執行的伺服器：

1. 先啟動伺服器：
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. 啟動 Inspector 並連線：
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Inspector 介面概覽

以下概念圖說明 Inspector 工作階段；它並非
目前 UI 的精確畫面截圖：

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 測試工具

### 列出可用工具

輸入結構描述會描述工具接受的參數。

1. 按一下 <strong>工具</strong> 索引標籤
2. Inspector 會自動呼叫 `tools/list`
3. 你會看到所有已註冊的工具及其：
   - 工具名稱
   - 描述
   - 輸入結構描述 (參數)

### 呼叫工具

1. 從清單中選取工具
2. 在表單中填入必要參數
3. 按一下 <strong>執行工具</strong>
4. 在結果面板中檢視回應

**範例：測試計算機工具**

這是示意結果；實際文字會依伺服器而異。

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### 疑難排解工具錯誤

工具失敗時，Inspector 會顯示：

以下是示意的通訊協定錯誤。有些工具失敗時則會
傳回包含 `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

的工具結果。常見錯誤碼：
| 代碼 | 意義 |
|------|---------|
| -32700 | 剖析錯誤 (無效的 JSON) |
| -32600 | 無效的要求 |
| -32601 | 找不到方法 |
| -32602 | 無效的參數 |
| -32603 | 內部錯誤 |

---

## 測試資源

### 列出資源

URI 可識別資源；MIME 類型會描述其內容種類，
例如 `application/json`.

1. 按一下 <strong>資源</strong> 索引標籤
2. Inspector 會呼叫 `resources/list`
3. 你會看到：
   - 資源 URI
   - 名稱和描述
   - MIME 類型

### 讀取資源

1. 選取資源
2. 按一下 <strong>讀取資源</strong>
3. 檢視傳回的內容

**示意輸出:** 你伺服器的資源和內容會有所不同。

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## 測試提示

### 列出提示

1. 按一下 <strong>提示</strong> 索引標籤
2. Inspector 會呼叫 `prompts/list`
3. 檢視可用的提示範本

### 取得提示

1. 選取提示
2. 填入任何必要引數
3. 按一下 <strong>取得提示</strong>
4. 查看轉譯後的提示訊息

---

## 訊息記錄分析

訊息記錄會顯示 MCP 通訊協定訊息。 `2026-07-28` 不會進行
`initialize` 交握，且不必先傳送要求。每個伺服器都必須
實作 `server/discover`；用戶端可以呼叫它，也可以先傳送一般的
要求，因為每個要求都會攜帶自己的版本和能力資訊
於 `_meta`.

以下兩份逐字稿是 <strong>兩種有效順序的範例</strong>, 而非規則
Inspector 或其他任何用戶端都會遵循。內容經過簡化：為了方便閱讀，省略了
必要的要求中繼資料和內容。若要查看完整內容，請使用
[手動 HTTP 範例](../08-testing/README.md#manual-testing) 來傳送原始要求。

**範例 A：此用戶端會先探索.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**範例 B：此用戶端略過探索.** `tools/list` 是第一個現代版
要求，而且成功了：

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

共用 `first-request-without-discovery` 步驟位於
[3.17 線路逐字稿](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 會檢查
範例 B 是否能與真實伺服器正常運作。使用以下方式執行：
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### 注意事項

- **要求/回應配對**: 每個 `→` 都應該有相符的 `←`
- <strong>錯誤訊息</strong>: 請留意回應中的 `"error"` 內容
- <strong>時序</strong>: 時間間隔過長可能表示效能問題
- <strong>通訊協定版本</strong>: 每個要求的 `_meta` 都會宣告伺服器的版本 `supportedVersions`；不支援的版本會傳回錯誤 `-32022`

---

## VS Code 整合

你可以直接從 VS Code 執行 Inspector：

### 使用 launch.json

開啟已建置的 [TypeScript 第一個伺服器範例](../01-first-server/solution/typescript/README.md)
作為 VS Code 工作區。以下設定會使用範例的
`build/index.js`；請先建置範例。

首先，在用來啟動 VS Code 的環境中產生一個新的隨機 `MCP_INSPECTOR_API_TOKEN` 。例如，在可使用 Node.js 的 Shell 中：
從該環境啟動 VS Code，讓它的工作和啟動設定

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

繼承相同的值。請勿分享權杖。
將 VS Code 從該環境啟動，讓其工作和啟動設定

加入 `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### 使用 Tasks

加入 `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

工作和瀏覽器會使用相同的環境權杖。該工作會關閉
Inspector 自己的瀏覽器視窗；其 `endsPattern` 會等待 Web
服務的就緒訊息。請勿公開權杖和本機 URL。

---

## 常見的偵錯情境

### 情境 1：伺服器無法連線

**症狀:** Inspector 顯示「已中斷連線」或停留在「正在連線…」

**檢查清單:**
1. ✅ 伺服器命令是否正確？
2. ✅ 是否已安裝所有相依項目？
3. ✅ 伺服器路徑是絕對路徑，或是相對於目前目錄的路徑？
4. ✅ 是否已設定必要的環境變數？

**偵錯步驟:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### 情境 2：工具未顯示

**症狀:** 「工具」索引標籤顯示空清單

**可能原因:**
1. 伺服器初始化期間未註冊工具
2. 伺服器啟動後當機
3. `tools/list` 處理常式傳回空陣列

**偵錯步驟:**
1. 檢查訊息記錄中的 `tools/list` 回應
2. 在工具註冊程式碼中加入記錄
3. 確認 `@mcp.tool()` 裝飾器是否存在 (Python)

### 情境 3：工具傳回錯誤

**症狀:** 工具呼叫傳回錯誤回應

**偵錯方法:**
1. 仔細閱讀錯誤訊息
2. 檢查參數類型是否符合結構描述
3. 加入 try/catch，並提供詳細的錯誤訊息
4. 檢查伺服器記錄中的堆疊追蹤

**改良錯誤處理的範例:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### 情境 4：資源內容為空

**症狀:** 資源有傳回，但內容為空或 null

**檢查清單:**
1. ✅ 檔案路徑或 URI 正確
2. ✅ 伺服器有權限讀取資源
3. ✅ 資源內容已正確傳回

---

## Inspector 進階功能

### 自訂標頭 (HTTP 和 SSE)

這些命令使用佔位權杖。請避免在命令列中傳遞真實認證資料，
因為其他程序或 Shell 記錄可能會暴露這些資料。

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Inspector 錯誤的堆疊追蹤

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (或 `DEBUG`) 會在 Inspector 失敗時列印完整堆疊追蹤。若要瞭解伺服器正在執行什麼，請查看其 stderr 輸出；Inspector 會在 Web UI 中顯示該輸出，以及歷程記錄面板中的訊息。

### 記錄工作階段

Inspector 可以匯出訊息記錄，以供日後分析：
1. 按一下 <strong>匯出記錄</strong> （位於訊息面板中）
2. 儲存 JSON 檔案
3. 分享之前，請移除記錄中的認證資料、權杖、個人資料及其他
   敏感資訊。

---

## 最佳做法

1. <strong>及早並經常測試</strong> - 在開發期間使用 Inspector，而不是等到出問題才使用
2. <strong>從簡單的項目開始</strong> - 先測試基本連線，再進行複雜的工具呼叫
3. <strong>檢查結構描述</strong> - 許多錯誤都是參數類型不符所致
4. <strong>閱讀錯誤訊息</strong> - MCP 錯誤通常會提供明確說明
5. **讓 Inspector 保持開啟** - 它有助於你在開發期間及早發現問題

---

## 摘要

Inspector 可協助你探索並呼叫伺服器功能，以及調查
回應。本課程中的範例請使用現代通訊協定模式。

## 檢查你是否理解

1. 列出工具時，Inspector 會顯示什麼？
2. 本機工具呼叫成功，是否能證明遠端部署安全？

工具清單會描述伺服器提供的工具。成功呼叫有助於
檢查行為，但無法證明遠端部署安全。

## 下一步

繼續閱讀 [MCP 安全性](../../02-Security/README.md)。接著完成
[簡易驗證](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md)以及
[Microsoft Entra 安全性](../../05-AdvancedTopics/mcp-security-entra/README.md).
之後，請返回 [測試](../08-testing/README.md) 和
[部署](../09-deployment/README.md).

---

## 其他資源

- [MCP Inspector GitHub 存放庫](https://github.com/modelcontextprotocol/inspector)
- [MCP 規格 - 通訊協定訊息](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC 2.0 規格](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->