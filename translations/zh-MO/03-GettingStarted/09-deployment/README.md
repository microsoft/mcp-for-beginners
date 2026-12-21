# 部署 MCP 伺服器

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計時間:** 60–120 分鐘，不包括設定
及佈建。 **先備條件:** [測試](../08-testing/README.md) 以及
學習路徑中所述的 [安全階段](../README.md#your-learning-path).

**學習流程:** [上一課：測試](../08-testing/README.md) |
[下一課：實務實作](../../04-PracticalImplementation/README.md).

先封裝目前版本的 MCP 伺服器，再選擇託管平台。僅
升級封裝並不足夠：已部署的用戶端必須採用現代探索機制，並在每次呼叫時
傳送請求中繼資料和 HTTP 路由標頭。

## 學習目標

- 在本機子程序和網絡服務之間作出選擇。
- 將已簽入的目前版本伺服器封裝在容器中。
- 識別雲端部署前所需的授權和網絡控制措施。

## 本機子程序

stdio 主機會自行啟動伺服器。請先建置
[TypeScript first server](../01-first-server/solution/typescript/README.md)
並使用 Node.js 26.14.0 LTS：
在 `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

設定主機以啟動 `node` 並指定 `build/index.js`.
絕對路徑。請使用支援 `2026-07-28`的主機；自訂用戶端必須鎖定該修訂版本。
請勿將啟動診斷訊息輸出至 stdout。

## 本機 HTTP 容器

使用已簽入的 [Java calculator](../samples/java/calculator/README.md),
，它實作的是現代 MCP，而非無關的舊版天氣伺服器。
其 Dockerfile 以 Java 25 和 Maven 3.9.16 建置。

在 `03-GettingStarted/samples/java/calculator`中執行：

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

地址覆寫可讓服務在 <strong>容器內</strong>.
接收流量。主機連接埠仍只會綁定至 loopback。請勿將主機連接埠繫結變更為
`0.0.0.0` ，亦請勿將其公開至互聯網：此本機計算器並非
經過驗證的遠端服務。

連接 Inspector 2.18.0：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

現代 Streamable HTTP 使用獨立的 POST 請求，而非 `/sse`,
`initialize`、工作階段 ID 或獨立的 GET 通知串流。SDK
會設定 `MCP-Protocol-Version`, `Mcp-Method`，並會在具名操作中一致地設定
`Mcp-Name`，以配合 JSON-RPC 主體。

## 雲端部署

容器服務、Kubernetes 及合適的無伺服器平台均可託管相同的通訊協定。
公開此本機範例之前，請先實作並驗證：

1. 符合
   [現行授權要求的 HTTPS 和授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. 為已部署端點設定準確的受信任 Host 和 Origin 政策。
1. 機密儲存、權杖受眾驗證，以及對每項操作進行授權。
1. 請求限制、取消、逾時、健康探測，以及 stderr 或遙測記錄。
1. 在需要時，為明確的應用程式控制代碼使用共用的持久儲存，並確保
   繫結至呼叫者、設定到期時間，並對每項操作進行授權。

請勿將通訊協定工作階段用作身分識別或授權。為
已部署的端點設定 `/mcp` 用戶端，並驗證探索機制、每個已公開的
工具、路由標頭拒絕，以及不支援版本錯誤 `-32022`.

**驗證限制:** 本機 Java 通訊協定測試無需雲端資源即可執行。
Docker 映像檔建置、平台佈建、公開入口，以及即時雲端
授權仍須在你的環境中檢查。
本練習不包括雲端部署或建立收費資源。

## 疑難排解

如果本機容器無法啟動，請檢查 Docker 的輸出，以及連接埠
8080 是否已被佔用。如果 Inspector 無法連線，請檢查容器是否正在執行，
以及主機連接埠是否已繫結至 loopback。

## 檢查你是否理解

1. 為甚麼容器範例會將主機連接埠繫結至 `127.0.0.1`?
2. MCP 通訊協定工作階段是驗證機制嗎？

loopback 繫結可限制其他主機的存取。通訊協定工作階段並非
驗證機制；應改為對每項操作套用授權。

## 總結

在本機執行伺服器時，限制其暴露範圍；部署伺服器以供遠端存取前，
請先驗證傳輸和授權控制措施。

## 其他資源

- [Azure Container Apps 概覽](https://learn.microsoft.com/azure/container-apps/overview)
- [MCP 傳輸要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCP 安全最佳做法](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## 下一步

繼續閱讀 [實務實作](../../04-PracticalImplementation/README.md).
如想進一步了解，可選擇探索 [進階伺服器主題](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->