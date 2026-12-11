# 案例研究：在 API Management 中將 REST API 公開為 MCP 伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 20–40 分鐘，不包括帳戶設定和
雲端資源佈建。請先完成 [文件中的案例](./docs-mcp/README.md)
並先查看 [安全性](../02-Security/README.md) 。以下免費練習只需使用範例情境；可選的入口網站操作示範
則需要 Azure 訂用帳戶、API Management 執行個體、已匯入的 REST
API、VS Code 和 Copilot 存取權。Azure 資源可能會產生費用。
API 端點是某項作業的位址。閘道位於

API 前方，並對要求套用已設定的規則。JSON Web Token
JWT (可以包含) 用於授權的宣告；速率限制會限制指定時間內的要求數量。
學習目標

## 說明 API 作業如何透過閘道成為 MCP 工具。

- 選擇唯讀作業，並識別其存取和速率限制需求。
- Azure API Management 會在 API 前方放置閘道。視乎你的

設定而定，它可以檢查認證、限制要求速率，以及將要求路由至
後端端點。它亦提供
AI 閘道功能
[為甚麼選用 MCP + Azure API Management？](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## MCP 工具可以使用現有的 API 作業。API Management 會透過 MCP 伺服器公開選定的

作業，同時套用你所設定的閘道原則。
概覽

## 本案例會探討如何將選定的 API 作業公開為 MCP 工具。

可選的入口網站工作流程會依照

API Management 指示
[你必須另外測試部署是否支援目標修訂版本。](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
若要確認 Streamable HTTP 端點是否支援 MCP 2026-07-28，
請使用嚴格遵循新版規格的 SDK 用戶端
來傳送
、檢查 `server/discover`，以及測試 `supportedVersions`和唯讀
`tools/list` 。 `tools/call`文件用戶端
[會示範](./docs-mcp/solution/python/README.md) 探索邊界；APIM 部署亦需要自行設定驗證。
主要功能

## 選擇要公開為工具的作業。

- 為這些作業設定原則，例如速率限制。
- 無需部署即可練習

## 假設有一個 API，當中包含

和 `GET /orders/{id}` 。選擇 `DELETE /orders/{id}`唯讀
作業作為第一個工具。記下所需的訂單 ID、 `GET` 呼叫者所需的權限，以及訂單
不存在時應如何處理。速率限制可保護容量，但不會授權存取；除非有明確的業務需要並獲得批准，否則不要
公開刪除作業。
可選：匯入 API

## 如果你的 API Management 執行個體沒有 API，請按照

匯入並發佈後端 API
[可選：將 API 公開為 MCP 伺服器](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## 若要公開 API 端點，請按照以下步驟操作：

前往 Azure 入口網站及以下網址

1. 前往你的 API Management 執行個體。 <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
在左側功能表中，選取 APIs

1. MCP Servers > + Create new MCP Server。 > 在 API 中，選取要公開為 MCP 伺服器的 REST API。

1. 選取一個或多個要公開為工具的 API 作業。你可以選取所有作業，或只選取特定作業。

1. 選取要公開的方法

    ![選取](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Create <strong>前往功能表選項</strong>.

1. APIs <strong>和</strong> MCP Servers **你應該會看到以下內容：**, 在主窗格中查看 MCP 伺服器

    ![MCP 伺服器已建立，API 作業亦已公開為工具。MCP 伺服器會列於 MCP Servers 窗格中。URL 欄會顯示 MCP 伺服器的端點，你可以呼叫該端點進行測試，或在用戶端應用程式中使用。](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    可選：設定原則

## 原則是套用於要求的 XML 規則。以下範例會按用戶端 IP 位址限制呼叫次數。速率限制不能取代驗證或授權。

以下說明如何設定原則，為 MCP 伺服器限制速率：
在入口網站的 APIs 下，選取

MCP Servers

1. 選取你建立的 MCP 伺服器。 **在左側功能表的 MCP 下，選取**.

1. Policies

1. 在原則編輯器中，新增或編輯要套用至 MCP 伺服器工具的原則。原則以 XML 格式定義。例如，你可以新增原則，限制對 MCP 伺服器工具的呼叫次數 **在此範例中，每個用戶端 IP 位址每 30 秒可呼叫 5 次**.

1. 。以下 XML 會限制呼叫速率： (以下是原則編輯器的圖片：)試用

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    確保 MCP 伺服器正常運作。

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Azure API Management 目前透過 Streamable

HTTP

> [!NOTE]
> 端點公開此伺服器。較舊的 HTTP+SSE
> 傳輸方式已被取代， `/mcp` 只應用於舊版用戶端。 `/sse` VS Code 搭配 GitHub Copilot 是主機應用程式；它會為每個已設定的伺服器建立一個 MCP 用戶端。若要使用原生設定，請使用
> MCP: Add Server

並將
伺服器儲存至 **Copilot Global** 或在提供此選項時，儲存至工作區根目錄
這些原生儲存位置使用 **結構描述：** 建立新的 Copilot 設定時，請勿使用 `.mcp.json`.
。該由編輯器管理的檔案使用 `mcpServers` 已棄用的 Local harness 所用的結構描述。請參閱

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

VS Code 的 MCP 設定指南 `.vscode/mcp.json` 以了解目前的儲存位置和相容性詳情。
如果你的 APIM 產品需要訂用帳戶金鑰，請設定 `servers` Ocp-Apim-Subscription-Key
[這種 APIM 專用的存取機制並非](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
OAuth bearer token。請提供不帶

前綴的金鑰，亦不要將其儲存在共用的
**設定檔中。原生設定可以參照環境變數：**. 在 Copilot 主機可用的環境中設定
。若 MCP 部署受 OAuth 保護，請參閱 `Bearer` APIM 的 MCP 安全性指引
及
現行 MCP 授權規格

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

訂用帳戶金鑰不能取代使用者授權。 `APIM_KEY` 連結中的 APIM 螢幕截圖顯示的是較早期由編輯器管理的設定，可能與目前的 Copilot 介面
不符。本課程尚未測試 VS Code 介面步驟和遠端端點。
[使用 Agent 模式](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
透過 Copilot 原生儲存位置新增伺服器後，開啟 Agent 模式 [並檢查是否列出其工具。目前的介面可能與連結中的](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
螢幕截圖不同；那些截圖展示的是較早期的設定流程。

你應該會看到類似以下的工具圖示，其中會列出伺服器公開的工具：
伺服器中的工具
按一下工具圖示，你應該會看到類似以下的工具清單：

### 工具

在聊天中輸入提示以呼叫工具。例如，如果你選取了用來取得訂單資訊的工具，可以向代理程式詢問訂單。以下是提示範例：
現在會顯示工具圖示，並詢問你是否要繼續呼叫工具。選取以繼續執行工具，然後你應該會看到類似以下的輸出：
檢查及疑難排解

對於唯讀訂單工具，預期會收到呼叫者有權讀取的訂單資料，

![或者在訂單不存在時收到明確錯誤。實際回應](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. 視乎後端而定；範例中的訂單 ID 不一定存在。

    ![如果 VS Code 中沒有列出伺服器，請根據](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. VS Code 的 MCP 設定指南

    ```text
    get information from order 2
    ```

    檢查 URL 和設定。若要求遭拒，請檢查 APIM 訂用帳戶和授權原則；

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## 切勿將金鑰貼到受原始碼控制的檔案中。如果探索失敗，請確認

已部署閘道支援的通訊協定版本，不要假設 HTTP
端點使用的是目前版本。
摘要
閘道會將選定的 API 作業公開為工具，並套用已設定的
[原則。選擇、授權和速率限制是彼此獨立的決定。](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
不再需要時，請按照組織的清理和保留政策，移除為此練習建立的
任何資源。
參考資料
以下資料可供進一步了解：

## Azure API Management 和 MCP 教學課程

Python 範例：使用 Azure API Management 保護遠端 MCP 伺服器
實驗性
MCP 用戶端授權實驗室
使用 VS Code 的 Azure API Management 擴充功能匯入和管理 API


## 在 Azure API Center 註冊和探索遠端 MCP 伺服器

AI 閘道

- [出色的儲存庫，展示 Azure API Management 的多項 AI 功能](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [AI 閘道工作坊 (包含使用 Azure 入口網站的工作坊，是開始評估 AI 功能的好方法。)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [下一步](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [上一個可選案例：](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Azure DevOps 和 YouTube](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [下一個可選案例：](https://github.com/Azure-Samples/AI-Gateway) 社交媒體發佈
- [返回：](https://azure-samples.github.io/AI-Gateway/)  案例研究概覽

## 案例研究：在 API Management 中將 REST API 公開為 MCP 伺服器

- 本課程以 [MCP 規格 2026-07-28](./UpdateADOItemsFromYT.md)
- 程度 [中級。](./publora-social-publishing.md)
- 時間 [20–40 分鐘，不包括帳戶設定和](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->