# 部署 MCP 伺服器

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計時間:** 60–120 分鐘，不包括設定
及佈建。 **先修課程:** [測試](../08-testing/README.md) 及
學習路徑中所述的 [安全階段](../README.md#your-learning-path).

**學習路徑:** [上一課：測試](../08-testing/README.md) |
[下一課：實作](../../04-PracticalImplementation/README.md).

選擇代管平台之前，先封裝一個現行 MCP 伺服器。單靠升級
套件並不足夠：已部署的用戶端必須使用現代探索機制，並在每次呼叫時
傳送請求中繼資料及 HTTP 路由標頭。

## 學習目標

- 在本機子程序與網絡服務之間作出選擇。
- 將已簽入的現行伺服器封裝成容器。
- 識別部署至雲端之前所需的授權及網絡控制。

## 本機子程序

stdio 主機會自行啟動伺服器。先建置
[TypeScript 第一個伺服器](../01-first-server/solution/typescript/README.md)
，使用 Node.js 26.14.0 LTS：
請從 `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

設定主機以啟動 `node` ，並使用 `build/index.js`.
使用支援 `2026-07-28`的主機；自訂用戶端必須固定使用該修訂版本。
不要將啟動診斷訊息寫到 stdout。

## 本機 HTTP 容器

使用已簽入的 [Java 計算器](../samples/java/calculator/README.md),
，它採用現代 MCP，而非無關的舊版天氣伺服器。
其 Dockerfile 以 Java 25 和 Maven 3.9.16 建置。

在 `03-GettingStarted/samples/java/calculator`中執行：

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

地址覆寫可讓服務接收 <strong>容器內</strong>.
的流量。主機連接埠仍只綁定至 loopback。不要將主機連接埠綁定變更為
`0.0.0.0` ，或將其公開至互聯網：這個本機計算器並不是經過
驗證的遠端服務。

連接 Inspector 2.18.0：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

現代 Streamable HTTP 使用自包含的 POST 請求，而非 `/sse`,
`initialize`、工作階段 ID 或獨立的 GET 通知串流。SDK
會一致地設定 `MCP-Protocol-Version`, `Mcp-Method`，並在具名操作時設定
`Mcp-Name`，與 JSON-RPC 本文保持一致。

## 雲端部署

容器服務、Kubernetes 及合適的無伺服器平台都可以代管
相同的協定。公開這個本機範例之前，請先實作並驗證：

1. 遵循
   [現行授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. 的 HTTPS 及授權。
1. 已部署端點的精確受信任 Host 和 Origin 政策。
1. 秘密資料儲存、權杖對象驗證，以及每項操作的授權。
1. 請求限制、取消、逾時、健康探測，以及 stderr 或遙測記錄。
   如有需要，請使用共用的持久儲存來保存明確的應用程式控制代碼，並設定

呼叫者綁定、到期時間及每項操作的授權。
不要將協定工作階段用作身分識別或授權。請為 `/mcp` 已部署的端點設定用戶端，並驗證探索功能、每個已公開的
工具、路由標頭拒絕機制，以及不支援版本的錯誤 `-32022`.

**驗證範圍:** 本機 Java 協定測試無需雲端資源即可執行。
Docker 映像檔建置、平台佈建、公用入口及即時雲端
授權仍須在你的環境中檢查。
本練習不包括雲端部署或建立需付費的資源。

## 疑難排解

如果本機容器無法啟動，請檢查 Docker 的輸出，以及連接埠
8080 是否已被使用。如果 Inspector 無法連線，請檢查容器是否正在執行，
以及主機連接埠是否綁定至 loopback。

## 檢查你是否理解

1. 為甚麼容器範例會將主機連接埠綁定至 `127.0.0.1`?
2. MCP 協定工作階段是驗證機制嗎？

loopback 綁定會限制其他主機的存取。協定工作階段並非
驗證機制；應改為對每項操作套用授權。

## 摘要

在本機執行伺服器時限制其暴露範圍；部署伺服器以供遠端存取之前，請驗證傳輸及授權
控制。

## 其他資源

- [Azure Container Apps 概覽](https://learn.microsoft.com/azure/container-apps/overview)
- [MCP 傳輸要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCP 安全最佳做法](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## 下一步

繼續學習 [實作](../../04-PracticalImplementation/README.md).
如想選讀更深入的內容，請探索 [進階伺服器主題](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->