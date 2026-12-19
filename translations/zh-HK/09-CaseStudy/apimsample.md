# 案例研究：在 API Management 中將 REST API 公開為 MCP 伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 20–40 分鐘，不包括帳戶設定及
雲端佈建。請先完成 [文件案例](./docs-mcp/README.md)
並先閱讀 [安全性](../02-Security/README.md) 。以下免費練習
只需使用範例情境；選修的入口網站導覽
則需要 Azure 訂用帳戶、API Management 執行個體、已匯入的 REST
API、VS Code 及 Copilot 存取權。Azure 資源可能會產生費用。

API 端點是執行某項操作的位址。閘道位於
API 前方，並對要求套用已設定的規則。JSON Web Token (JWT) 可以攜帶
用於授權的宣告；速率限制會限制指定時間內的要求數量。

## 學習目標

- 解釋 API 操作如何透過閘道轉化為 MCP 工具。
- 選取唯讀操作，並識別其存取及速率限制需求。

Azure API Management 會在 API 前方設置閘道。視乎你的
設定而定，它可以檢查認證、限制要求速率，以及將
要求路由至後端端點。它亦提供
[AI 閘道功能](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## 為何使用 MCP + Azure API Management？

MCP 工具可以使用現有的 API 操作。API Management 會透過 MCP 伺服器公開所選
操作，同時套用你設定的閘道原則。

## 概覽

本案例會探討如何將所選 API 操作公開為 MCP 工具。

選修的入口網站工作流程會依照
[API Management 指示](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
你需要另外測試部署對目標修訂版本的支援情況。
如要確認 Streamable HTTP 端點是否支援 MCP 2026-07-28，
請使用嚴格遵循新版規格的 SDK 用戶端
傳送 `server/discover`、檢查 `supportedVersions`及測試
`tools/list` 以及唯讀 `tools/call`。
[文件用戶端](./docs-mcp/solution/python/README.md) 示範了
探索邊界；APIM 部署亦需要自行設定驗證。

## 主要功能

- 選擇要公開為工具的操作。
- 為這些操作設定原則，例如速率限制。

## 無需部署即可練習

設想有一個 API，包含 `GET /orders/{id}` 及 `DELETE /orders/{id}`。選擇
唯讀 `GET` 操作作為第一個工具。記下所需的訂單 ID、
呼叫者所需的權限，以及找不到訂單時應如何處理。
速率限制可以保障容量，但不能授權存取；未經明確業務需要及批准，請勿
公開刪除操作。

## 選修：匯入 API

如果你的 API Management 執行個體內沒有 API，請按照
[匯入並發佈後端 API](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## 選修：將 API 公開為 MCP 伺服器

如要公開 API 端點，請按照以下步驟操作：

1. 前往 Azure 入口網站及以下位址 <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
前往你的 API Management 執行個體。

1. 在左側功能表中，選取 APIs > MCP Servers > + Create new MCP Server。

1. 在 API 中，選取要公開為 MCP 伺服器的 REST API。

1. 選取一個或多個要公開為工具的 API 操作。你可以選取所有操作，或只選取特定操作。

    ![選取要公開的方法](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. 選取 **Create**.

1. 前往功能表選項 **APIs** 及 **MCP Servers**, 你應該會看到以下內容：

    ![在主窗格中查看 MCP Server](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    MCP 伺服器已建立，API 操作亦已公開為工具。MCP 伺服器會列於 MCP Servers 窗格中。URL 欄會顯示 MCP 伺服器的端點，你可以呼叫此端點進行測試，或在用戶端應用程式中使用。

## 選修：設定原則

原則是套用至要求的 XML 規則。以下範例會按用戶端 IP 位址限制呼叫。
速率限制不能取代驗證或授權。

以下說明如何設定原則，為 MCP Server 限制速率：

1. 在入口網站的 APIs 下，選取 **MCP Servers**.

1. 選取你建立的 MCP 伺服器。

1. 在左側功能表的 MCP 下，選取 **Policies**.

1. 在原則編輯器中，新增或編輯要套用至 MCP 伺服器工具的原則。原則以 XML 格式定義。例如，你可以新增原則，限制對 MCP 伺服器工具的呼叫 (在此範例中，每個用戶端 IP 位址每 30 秒呼叫 5 次)。以下是會限制速率的 XML：

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    以下是原則編輯器的圖片：

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## 試用

讓我們確認 MCP Server 是否如預期般運作。

> [!NOTE]
> Azure API Management 目前透過 Streamable
> HTTP `/mcp` 端點公開此伺服器。舊版 HTTP+SSE `/sse` 傳輸方式已棄用，
> 只應供舊版用戶端使用。

VS Code 搭配 GitHub Copilot 是主機應用程式；它會為每部已設定的伺服器建立一個 MCP 用戶端。
如要使用原生設定，請使用 **MCP: Add Server** 並將
伺服器儲存至 **Copilot Global** 或在有提供時，儲存至工作區根目錄。 `.mcp.json`.
這些原生位置使用 `mcpServers` 結構描述：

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

請勿在新的 Copilot 設定中使用 `.vscode/mcp.json` 。該編輯器管理的檔案
使用 `servers` 結構描述，適用於已棄用的 Local harness。請參閱
[VS Code 的 MCP 設定指南](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
以了解目前可用的位置及相容性詳情。

如果你的 APIM 產品需要訂用帳戶金鑰，請設定
**Ocp-Apim-Subscription-Key**. 這種 APIM 專用的存取機制並非
OAuth bearer token。請提供不帶 `Bearer` 前綴的金鑰，亦不要將
它儲存在共用設定檔中。原生設定可以參照環境變數：
：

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

在 Copilot 主機可使用的環境中設定 `APIM_KEY` 。如要使用
受 OAuth 保護的 MCP 部署，請遵循
[APIM 的 MCP 安全性指引](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
及 [目前的 MCP 授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
；訂用帳戶金鑰不能取代使用者授權。

連結中的 APIM 螢幕截圖展示較早期由編輯器管理的設定，可能與目前的
Copilot 介面不同。本課程尚未測試 VS Code 介面步驟及遠端端點。
。

### 使用 Agent 模式

透過原生 Copilot 位置新增伺服器後，開啟 Agent 模式，
並檢查是否列出其工具。目前的介面可能與連結中的螢幕截圖不同，
因為截圖展示的是較早期的設定流程。

你應該會看到類似以下的工具圖示，當中會列出伺服器公開的工具：

![伺服器中的工具](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. 按一下工具圖示，你應該會看到類似以下的工具清單：

    ![工具](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. 在聊天中輸入提示以呼叫工具。例如，如果你選取了取得訂單資訊的工具，可以向代理程式查詢某張訂單。以下是提示範例：

    ```text
    get information from order 2
    ```

    接下來會出現工具圖示，詢問你是否要繼續呼叫工具。選取以繼續執行工具，然後你應該會看到類似以下的輸出：

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## 檢查及疑難排解

對於唯讀訂單工具，預期會收到呼叫者獲授權讀取的訂單回應，
或在訂單不存在時收到明確錯誤。確切回應
視乎後端而定；不保證範例中的訂單 ID 確實存在。
如果 VS Code 中沒有列出伺服器，請檢查 URL 及設定是否符合
[VS Code 的 MCP 設定指南](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
如要求被拒絕，請檢查 APIM 訂用帳戶及授權原則；
切勿將金鑰貼到受原始碼控制的檔案中。如果探索失敗，請確認
已部署閘道支援的通訊協定版本，不要假設 HTTP
端點使用的是目前版本。

## 摘要

閘道會將所選 API 操作公開為工具，並套用已設定的
原則。選取、授權及速率限制是彼此獨立的決策。
不再需要時，請按照
所屬機構的清理及保留原則，移除為本練習建立的資源。


## 參考資料

你可以透過以下資料了解更多：

- [Azure API Management 和 MCP 教學課程](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Python 範例：使用 Azure API Management 保護遠端 MCP 伺服器 (實驗性)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [MCP 用戶端授權實驗室](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [使用適用於 VS Code 的 Azure API Management 擴充功能匯入及管理 API](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [在 Azure API Center 註冊及探索遠端 MCP 伺服器](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI Gateway](https://github.com/Azure-Samples/AI-Gateway) 很棒的程式碼儲存庫，展示 Azure API Management 的多種 AI 功能
- [AI Gateway 工作坊](https://azure-samples.github.io/AI-Gateway/)  包含使用 Azure 入口網站的工作坊，是開始評估 AI 功能的好方法。

## 下一步

- 上一個選修案例： [Azure DevOps 和 YouTube](./UpdateADOItemsFromYT.md)
- 下一個選修案例： [社交平台發佈](./publora-social-publishing.md)
- 返回： [案例研究概覽](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->