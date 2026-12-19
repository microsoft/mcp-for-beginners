# 案例研究：在 API Management 中將 REST API 公開為 MCP 伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 20–40 分鐘，不含帳戶設定和
雲端佈建。請先完成 [文件中的案例](./docs-mcp/README.md)
並先檢視 [安全性](../02-Security/README.md) 。以下免費練習只需要範例情境；選擇性的入口網站操作指南
則需要 Azure 訂用帳戶、API Management 執行個體、匯入的 REST
API、VS Code 和 Copilot 存取權。Azure 資源可能會產生費用。
API 端點是某項作業的位址。閘道位於 API 前方，並會對要求套用已設定的規則。JSON Web Token

API 前方，並會對要求套用已設定的規則。JSON Web Token（
） (JWT) 可攜帶
用於授權的宣告；速率限制會限制特定時間範圍內的要求數量。

## 學習目標

- 說明 API 作業如何透過閘道轉換成 MCP 工具。
- 選取唯讀作業，並確認其存取需求和速率限制需求。

Azure API Management 會在 API 前方設置閘道。視您的
設定而定，它可以檢查認證、限制要求速率，並將要求路由至
後端端點。它也提供
[AI 閘道功能](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## 為什麼要使用 MCP + Azure API Management？

MCP 工具可以使用現有的 API 作業。API Management 會透過 MCP 伺服器公開選取的
作業，同時套用您設定的閘道原則。

## 概觀

本案例將探討如何將選取的 API 作業公開為 MCP 工具。

選擇性的入口網站操作流程依循
[API Management 指示](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
您必須另行測試部署是否支援目標修訂版本。
若要確認 Streamable HTTP 端點是否支援 MCP 2026-07-28，
請使用嚴格的新式 SDK 用戶端
來傳送 `server/discover`、檢視 `supportedVersions`，並測試
`tools/list` 以及唯讀 `tools/call`。
[文件用戶端](./docs-mcp/solution/python/README.md) 示範了
探索範圍；APIM 部署也需要自行設定驗證。

## 主要功能

- 選取要公開為工具的作業。
- 為這些作業設定原則，例如速率限制。

## 不進行部署的練習

假設有一個 API，其中包含 `GET /orders/{id}` 和 `DELETE /orders/{id}`。選擇
唯讀 `GET` 作業作為第一個工具。記下其所需的訂單 ID、
呼叫者所需的權限，以及訂單
不存在時應採取的處理方式。速率限制可以保護容量，但不會授權存取；除非有明確的業務需求並取得核准，否則不要
公開刪除作業。

## 選擇性：匯入 API

如果您的 API Management 執行個體中沒有 API，請依照
[匯入並發佈後端 API](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## 選擇性：將 API 公開為 MCP 伺服器

若要公開 API 端點，請依照下列步驟操作：

1. 前往 Azure 入口網站和下列位址 <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
前往您的 API Management 執行個體。

1. 在左側功能表中，選取 API > MCP 伺服器 > + 建立新的 MCP 伺服器。

1. 在「API」中，選取要公開為 MCP 伺服器的 REST API。

1. 選取一個或多個要公開為工具的 API 作業。您可以選取所有作業，也可以只選取特定作業。

    ![選取要公開的方法](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. 選取 <strong>建立</strong>.

1. 前往功能表選項 **API** 和 **MCP 伺服器**, 您應該會看到下列畫面：

    ![在主窗格中查看 MCP 伺服器](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    MCP 伺服器已建立，API 作業也已公開為工具。MCP 伺服器會列在「MCP 伺服器」窗格中。「URL」欄會顯示 MCP 伺服器的端點，您可以呼叫該端點進行測試，或在用戶端應用程式中使用。

## 選擇性：設定原則

原則是套用至要求的 XML 規則。以下範例會依用戶端 IP 位址限制呼叫。
速率限制不能取代驗證或授權。

以下說明如何設定原則來限制 MCP 伺服器的速率：

1. 在入口網站的「API」下，選取 **MCP 伺服器**.

1. 選取您建立的 MCP 伺服器。

1. 在左側功能表的「MCP」下，選取 <strong>原則</strong>.

1. 在原則編輯器中，新增或編輯要套用至 MCP 伺服器工具的原則。原則以 XML 格式定義。例如，您可以新增原則來限制對 MCP 伺服器工具的呼叫次數 (在此範例中，限制為每個用戶端 IP 位址每 30 秒呼叫 5 次)。以下是會套用速率限制的 XML：

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    以下是原則編輯器的畫面：

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## 試用看看

我們來確認 MCP 伺服器是否如預期運作。

> [!NOTE]
> Azure API Management 目前透過 Streamable
> HTTP `/mcp` 端點公開此伺服器。較舊的 HTTP+SSE `/sse` 傳輸方式已遭棄用，
> 僅應搭配舊版用戶端使用。

VS Code 搭配 GitHub Copilot 是主應用程式；它會為每部已設定的伺服器建立 MCP 用戶端。若要進行原生設定，請使用
並儲存 **MCP: Add Server** 伺服器至
Copilot 全域 **或在提供此選項時，儲存至工作區根目錄** 。這些原生目的地使用 `.mcp.json`.
結構描述： `mcpServers` 不要在新的 Copilot 設定中使用

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp"
    }
  }
}
```

。該由編輯器管理的檔案 `.vscode/mcp.json` 使用
結構描述，適用於已棄用的 Local harness。請參閱 `servers` VS Code 的 MCP 設定指南
[，了解目前可用的目的地和相容性詳細資訊。](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
如果您的 APIM 產品需要訂用帳戶金鑰，請設定

Ocp-Apim-Subscription-Key
**。這是 APIM 專用的存取機制，並非**. OAuth 持有人權杖。請提供金鑰，不要加上
前綴，也不要將 `Bearer` 金鑰存放在共用設定檔中。原生設定可以參照環境變數：
請在 Copilot 主機可存取的環境中設定
。若要部署受 OAuth 保護的 MCP，請依照

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp",
      "headers": {
        "Ocp-Apim-Subscription-Key": "${APIM_KEY}"
      }
    }
  }
}
```

APIM 的 MCP 安全性指引 `APIM_KEY` 和
目前的 MCP 授權規格
[操作；訂用帳戶金鑰不能取代使用者授權。](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
連結中的 APIM 螢幕擷取畫面展示的是較早期由編輯器管理的設定，可能與目前的 Copilot UI [不同。本課程尚未測試 VS Code UI 步驟和遠端端點。](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
使用代理程式模式

透過原生 Copilot 目的地新增伺服器後，開啟代理程式模式
並確認是否列出其工具。目前的 UI 可能與連結的螢幕擷取畫面不同；那些畫面展示的是較早期的設定流程。
您應該會看到如下所示的「工具」圖示，其中列出伺服器公開的工具：

### 伺服器提供的工具

按一下工具圖示，您應該會看到類似下方的工具清單：
工具
在聊天中輸入提示以呼叫工具。例如，如果您選取了用來取得訂單資訊的工具，就可以詢問代理程式有關某筆訂單的資訊。以下是提示範例：

接著會出現工具圖示，詢問您是否要繼續呼叫工具。選取以繼續執行工具，然後您應該會看到如下所示的輸出：

![檢查與疑難排解](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. 對於唯讀訂單工具，預期會收到呼叫者有權讀取之訂單的回應；若訂單不存在，則會收到明確的錯誤訊息。確切的回應取決於後端；範例訂單 ID 不保證存在。

    ![如果伺服器未列在 VS Code 中，請依照](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. VS Code 的 MCP 設定指南

    ```text
    get information from order 2
    ```

    檢查 URL 和設定。如果要求遭拒，請檢查 APIM 訂用帳戶和授權原則；切勿將金鑰貼到受原始檔控制的檔案中。如果探索失敗，請確認已部署閘道支援的通訊協定版本，而不要假設 HTTP 端點使用的是最新版。

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## 摘要

閘道會將選取的 API 作業公開為工具，並套用已設定的
原則。作業選取、授權和速率限制是彼此獨立的決策。
不再需要為此練習建立的資源時，請依照
貴組織的清理和保留原則將其移除。
[參考資料](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
以下資源可供深入了解：
Azure API Management 與 MCP 教學課程
Python 範例：使用 Azure API Management 保護遠端 MCP 伺服器
實驗性

## MCP 用戶端授權實驗室

使用 VS Code 的 Azure API Management 擴充功能匯入及管理 API
在 Azure API Center 註冊及探索遠端 MCP 伺服器
AI 閘道
這是展示 Azure API Management 多項 AI 功能的優質存放庫


## AI 閘道工作坊

包含使用 Azure 入口網站的工作坊，是開始評估 AI 功能的絕佳方式。

- [接下來](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [前一個選擇性案例： (Azure DevOps 與 YouTube)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [下一個選擇性案例：](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [社群媒體發佈](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [返回：](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [案例研究總覽](https://github.com/Azure-Samples/AI-Gateway) Copilot Global
- [工作區根目錄](https://azure-samples.github.io/AI-Gateway/)  環境變數

## 設定

- 環境變數： [MCP: Add Server](./UpdateADOItemsFromYT.md)
- Copilot 全域 [MCP 用戶端授權實驗室](./publora-social-publishing.md)
- AI 閘道工作坊 [案例研究總覽](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->