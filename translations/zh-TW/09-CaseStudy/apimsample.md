# 案例研究：在 API Management 中將 REST API 公開為 MCP 伺服器

本課程依據 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 20–40 分鐘，不包括帳戶設定和
雲端佈建。請先完成 [文件案例](./docs-mcp/README.md)
並先檢視 [安全性](../02-Security/README.md) 。以下免費練習
只需要範例情境；選擇性的入口網站操作指南
則需要 Azure 訂用帳戶、API Management 執行個體、已匯入的 REST
API、VS Code 和 Copilot 存取權。Azure 資源可能會產生費用。

API 端點是某項作業的位址。閘道位於
API 前方，並將設定的規則套用至要求。JSON Web Token (JWT) 可以承載
用於授權的宣告；速率限制會限制特定時間範圍內的要求數量。

## 學習目標

- 說明 API 作業如何透過閘道成為 MCP 工具。
- 選取唯讀作業，並確認其存取需求與速率限制需求。

Azure API Management 會在 API 前方放置閘道。視您的
設定而定，它可以檢查認證、限制要求速率，並將
要求路由至後端端點。它也提供
[AI 閘道功能](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## 為什麼選擇 MCP + Azure API Management？

MCP 工具可以使用現有的 API 作業。API Management 會透過 MCP 伺服器公開所選的
作業，同時套用您設定的閘道原則。

## 概觀

本案例將探討如何將所選的 API 作業公開為 MCP 工具。

選擇性的入口網站工作流程請依照
[API Management 指示](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
您必須另外測試部署是否支援目標版本。
若要確認 Streamable HTTP 端點是否支援 MCP 2026-07-28，
請使用嚴格遵循新規範的 SDK 用戶端
傳送 `server/discover`、檢查 `supportedVersions`並測試
`tools/list` 以及唯讀 `tools/call`。
[文件用戶端](./docs-mcp/solution/python/README.md) 示範了
探索範圍；APIM 部署也需要自行設定驗證。

## 主要功能

- 選擇要公開為工具的作業。
- 為這些作業設定原則，例如速率限制。

## 不部署也能練習

想像有一個 API，包含 `GET /orders/{id}` 和 `DELETE /orders/{id}`。選擇
唯讀 `GET` 作業作為第一個工具。記下其所需的訂單 ID、
呼叫者必須具備的權限，以及找不到訂單時應有的處理方式。
速率限制可保護容量，但不會授予存取權；除非有明確的業務需求並取得核准，否則不要
公開刪除作業。

## 選擇性：匯入 API

如果您的 API Management 執行個體中沒有 API，請依照
[匯入並發佈後端 API](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## 選擇性：將 API 公開為 MCP 伺服器

若要公開 API 端點，請依照以下步驟操作：

1. 前往 Azure 入口網站中的下列位址 <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
前往您的 API Management 執行個體。

1. 在左側功能表中，選取 API > MCP 伺服器 > + 建立新的 MCP 伺服器。

1. 在 API 中，選取要公開為 MCP 伺服器的 REST API。

1. 選取一或多個要公開為工具的 API 作業。您可以選取所有作業，也可以只選取特定作業。

    ![選取要公開的方法](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. 選取 <strong>建立</strong>.

1. 前往功能表選項 **API** 和 **MCP 伺服器**, 您應該會看到以下畫面：

    ![在主窗格中查看 MCP 伺服器](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    MCP 伺服器已建立，API 作業也已公開為工具。MCP 伺服器會列在 MCP 伺服器窗格中。URL 欄會顯示 MCP 伺服器的端點，您可以呼叫此端點進行測試，或在用戶端應用程式中使用。

## 選擇性：設定原則

原則是套用至要求的 XML 規則。以下範例會依用戶端 IP 位址限制呼叫。
速率限制不能取代驗證或授權。

以下說明如何設定原則，為 MCP 伺服器限制速率：

1. 在入口網站的 API 底下，選取 **MCP 伺服器**.

1. 選取您建立的 MCP 伺服器。

1. 在左側功能表的 MCP 底下，選取 <strong>原則</strong>.

1. 在原則編輯器中，新增或編輯要套用至 MCP 伺服器工具的原則。原則以 XML 格式定義。例如，您可以新增原則來限制對 MCP 伺服器工具的呼叫次數 (此範例中，每個用戶端 IP 位址每 30 秒可呼叫 5 次)。以下 XML 會設定速率限制：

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

讓我們確認 MCP 伺服器是否如預期運作。

> [!NOTE]
> Azure API Management 目前透過 Streamable HTTP
> HTTP `/mcp` 端點公開此伺服器。較舊的 HTTP+SSE `/sse` 傳輸方式已淘汰，
> 僅應搭配舊版用戶端使用。

VS Code 搭配 GitHub Copilot 是主應用程式；它會為每個已設定的伺服器建立 MCP 用戶端。
若要使用原生方式設定，請使用 **MCP: 新增伺服器** 並將
伺服器儲存至 **Copilot 全域設定** 或（若有提供）工作區根目錄 `.mcp.json`.
這些原生目的地使用 `mcpServers` 結構描述：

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

請勿使用 `.vscode/mcp.json` 進行新的 Copilot 設定。該編輯器管理的檔案
使用 `servers` 已淘汰的 Local harness 所用的結構描述。請參閱
[VS Code 的 MCP 設定指南](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
以取得目前可用的目的地與相容性詳細資訊。

如果您的 APIM 產品需要訂用帳戶金鑰，請設定
**Ocp-Apim-Subscription-Key**. 此 APIM 專用的存取機制並非
OAuth 持有人權杖。請提供不含 `Bearer` 前置詞的金鑰，且不要將
它儲存在共用設定檔中。原生設定可以參照環境變數：
環境變數：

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

在 Copilot 主應用程式可存取的環境中設定 `APIM_KEY` 。若要部署受 OAuth 保護的
MCP，請參閱
[APIM 的 MCP 安全性指引](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
以及 [目前的 MCP 授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
；訂用帳戶金鑰不能取代使用者授權。

連結的 APIM 螢幕擷取畫面顯示的是較舊的編輯器管理設定，可能與目前的
Copilot 使用者介面不符。本課程尚未測試 VS Code 使用者介面步驟及遠端端點。
本課程尚未測試 VS Code 使用者介面步驟及遠端端點。

### 使用代理程式模式

透過 Copilot 原生目的地新增伺服器後，開啟代理程式模式
並檢查是否列出其工具。目前的使用者介面可能與
連結的螢幕擷取畫面不同，後者顯示的是較舊的設定流程。

您應該會看到類似下方的工具圖示，其中會列出伺服器公開的工具：

![伺服器中的工具](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. 按一下工具圖示，您應該會看到類似下方的工具清單：

    ![工具](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. 在聊天中輸入提示以呼叫工具。例如，如果您選取了可取得訂單資訊的工具，可以詢問代理程式某筆訂單的資訊。以下是提示範例：

    ```text
    get information from order 2
    ```

    接著會顯示工具圖示，詢問您是否要繼續呼叫工具。選取以繼續執行工具，接著您應該會看到類似下方的輸出：

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## 檢查與疑難排解

對於唯讀訂單工具，如果呼叫者有權讀取該訂單，預期會收到訂單的回應；
若訂單不存在，則會收到明確的錯誤訊息。確切的回應內容
取決於後端；範例中的訂單 ID 不保證一定存在。
如果伺服器未列在 VS Code 中，請依照
[VS Code 的 MCP 設定指南](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
檢查 URL 和設定。若要求遭拒，請檢查 APIM 訂用帳戶與授權原則；
絕不要將金鑰貼入受原始碼控制的檔案。如果探索失敗，請確認
已部署閘道支援的通訊協定版本，不要假設 HTTP
端點使用的是目前版本。

## 摘要

閘道會將所選的 API 作業公開為工具，並套用已設定的
原則。作業選擇、授權和速率限制是不同的決策。
不再需要本練習建立的資源時，請依照
組織的清除與保留原則將其移除。


## 參考資料

以下資源可協助您深入瞭解：

- [Azure API Management 和 MCP 教學課程](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Python 範例：使用 Azure API Management 保護遠端 MCP 伺服器 (實驗性)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [MCP 用戶端授權實驗室](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [使用 VS Code 的 Azure API Management 擴充功能匯入及管理 API](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [在 Azure API Center 中註冊及探索遠端 MCP 伺服器](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI 閘道](https://github.com/Azure-Samples/AI-Gateway) 很棒的存放庫，展示 Azure API Management 的多種 AI 功能
- [AI 閘道工作坊](https://azure-samples.github.io/AI-Gateway/)  包含使用 Azure 入口網站的工作坊，是開始評估 AI 功能的絕佳方式。

## 接下來

- 上一個選擇性案例： [Azure DevOps 和 YouTube](./UpdateADOItemsFromYT.md)
- 下一個選擇性案例： [社群媒體發佈](./publora-social-publishing.md)
- 返回： [案例研究總覽](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->