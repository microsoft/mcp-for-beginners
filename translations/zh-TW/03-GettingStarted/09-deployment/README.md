# 部署 MCP 伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預估時間:** 60–120 分鐘，不含設定
與佈建。 **先修條件:** [測試](../08-testing/README.md) 以及
安全性階段，詳情請參閱 [學習路徑](../README.md#your-learning-path).

**學習旅程:** [上一步：測試](../08-testing/README.md) |
[下一步：實作練習](../../04-PracticalImplementation/README.md).

選擇託管平台之前，請先封裝最新的 MCP 伺服器。單靠套件
升級並不足夠：已部署的用戶端必須使用現代探索機制，並在每次呼叫時
傳送要求中繼資料和 HTTP 路由標頭。

## 學習目標

- 選擇本機子處理程序或網路服務。
- 將已簽入的最新伺服器封裝成容器。
- 找出雲端部署前所需的授權與網路控制措施。

## 本機子處理程序

stdio 主機會自行啟動伺服器。請先建置
[TypeScript 第一個伺服器](../01-first-server/solution/typescript/README.md)
並使用 Node.js 26.14.0 LTS：
請從 `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

將主機設定為啟動 `node` ，並使用 `build/index.js`.
使用支援 `2026-07-28`的主機；自訂用戶端必須固定使用該修訂版本。
請勿將啟動診斷訊息輸出至 stdout。

## 本機 HTTP 容器

使用已簽入的 [Java 計算機](../samples/java/calculator/README.md),
，它實作的是現代 MCP，而非無關的舊版天氣伺服器。
其 Dockerfile 使用 Java 25 和 Maven 3.9.16 進行建置。

在 `03-GettingStarted/samples/java/calculator`中執行：

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

位址覆寫可讓服務接收 <strong>容器內的流量</strong>.
主機連接埠仍僅綁定至 loopback。請勿將主機連接埠綁定變更為
`0.0.0.0` ，也不要將其公開至網際網路：這個本機計算機並非
經過驗證的遠端服務。

連線至 Inspector 2.18.0：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

現代 Streamable HTTP 使用獨立完整的 POST 要求，而非 `/sse`,
`initialize`、工作階段 ID 或獨立的 GET 通知串流。SDK
會一致地設定 `MCP-Protocol-Version`, `Mcp-Method`，並在具名操作中設定
`Mcp-Name`，使其與 JSON-RPC 本文一致。

## 雲端部署

容器服務、Kubernetes 和適用的無伺服器平台都能託管
相同的通訊協定。在公開這個本機範例之前，請先實作並驗證：

1. 遵循
   [現行授權需求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. 針對已部署端點設定精確的受信任 Host 和 Origin 政策。
1. 祕密資料儲存、權杖目標對象驗證，以及每項操作的授權。
1. 要求限制、取消、逾時、健康狀態探測，以及 stderr 或遙測記錄。
1. 必要時，為明確的應用程式控制代碼使用共用的持久儲存空間，並設定
   呼叫者繫結、到期時間和每項操作的授權。

請勿將通訊協定工作階段用作身分識別或授權。請為
用戶端設定已部署的 `/mcp` 端點，並驗證探索機制、每個公開的
工具、路由標頭拒絕，以及不支援版本的錯誤 `-32022`.

**驗證範圍:** 本機 Java 通訊協定測試無須雲端資源即可執行。
Docker 映像建置、平台佈建、公用輸入流量，以及即時雲端
授權仍須在你的環境中檢查。
本練習不包含雲端部署或建立需付費的資源。

## 疑難排解

如果本機容器無法啟動，請檢查 Docker 的輸出，以及連接埠
8080 是否已被使用。如果 Inspector 無法連線，請確認容器
正在執行，且主機連接埠已綁定至 loopback。

## 檢查你是否理解

1. 為什麼容器範例會將主機連接埠綁定至 `127.0.0.1`?
2. MCP 通訊協定工作階段是驗證機制嗎？

loopback 綁定會限制其他主機的存取。通訊協定工作階段不是
驗證機制；應改為對每項操作套用授權。

## 摘要

限制本機伺服器的暴露範圍，並在部署供遠端存取的伺服器之前，驗證傳輸與授權
控制措施。

## 其他資源

- [Azure Container Apps 概觀](https://learn.microsoft.com/azure/container-apps/overview)
- [MCP 傳輸需求](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCP 安全性最佳做法](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## 接下來

繼續進入 [實作練習](../../04-PracticalImplementation/README.md).
如想選擇性地深入了解，請探索 [進階伺服器主題](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->