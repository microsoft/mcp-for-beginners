# 進階 MCP 主題

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python 範例使用 **3.13.17** 以及官方 `mcp` SDK **2.3.0**.
OAuth 範例使用 Java **25.0.5.1+2**, Spring AI **2.1.0**, 以及 MCP Java
SDK **2.2.0**. 請參閱 [可執行範例](./samples/README.md) 以查看所有相依套件版本
以及 [OAuth 設定](./mcp-oauth2-demo/README.md) 適用於 Maven 和 Spring Boot 版本。

[![進階 MCP：安全、可擴充且多模態的 AI 代理](../../../translated_images/zh-TW/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

選取圖片即可觀看課程影片。

探索多模態整合、擴充性、安全性與企業
模型脈絡協定中的整合 (MCP) 應用程式。

## 本模組在學習路徑中的位置

模組編號不代表每堂課的閱讀順序。請在引導式學習歷程的兩個階段回到此
索引：

1. **階段 3：授權.** 完成 [模組 02 的安全性](../02-Security/README.md)
   與 [簡易驗證](../03-GettingStarted/11-simple-auth/README.md).
   接著學習 [OAuth](./mcp-oauth2-demo/README.md) 和
   [Microsoft Entra ID](./mcp-security-entra/README.md)，並依照此順序進行。然後回到
   測試 [與](../03-GettingStarted/08-testing/README.md) 部署。
2. **階段 5：進階主題.** 完成 [模組 09](../09-CaseStudy/README.md),
   後，請回到此處並依照你的目標選擇其他課程。請從
   [整合](./mcp-integration/README.md)開始，或從表格中選擇主題。

OAuth 和 Entra 課程屬於中階；其他課程則屬於進階。
每堂課的預估時間為 **60–120 分鐘**, 不含環境設定、下載
與雲端資源佈建時間。此索引供導覽使用，並非限時課程。

## 概觀

使用本機範例了解通訊協定的行為，然後在部署前分別評估身分識別、
服務可用性與容量。

可執行課程使用新式探索與每個要求的中繼資料，不需要
初始化交握或通訊協定工作階段。已淘汰的 Roots 和 Sampling
範例已改為使用明確的脈絡與直接的提供者呼叫。
Tasks 是選用擴充功能，並非實驗性的核心功能。
多次往返要求 (MRTR) 可讓伺服器要求額外輸入，並讓
用戶端以回應內容重試操作。

## 學習目標

完成本課程後，你將能夠：

- 在 MCP 架構中實作多模態功能
- 為高需求情境設計可擴充的 MCP 架構
- 採用符合 MCP 安全原則的安全性最佳做法
- 將 MCP 與企業 AI 系統和架構整合
- 最佳化正式環境中的效能與可靠性

## 課程與範例專案

| 連結 | 標題 | 說明 |
| ------ | ------- | ------------- |
| [5.1 與 Azure 整合](./mcp-integration/README.md) | 與 Azure 整合 | 了解如何在 Azure 上整合 MCP 伺服器 |
| [5.2 多模態範例](./mcp-multi-modality/README.md) | MCP 多模態範例 | 音訊、影像與多模態回應範例 |
| [5.3 MCP OAuth2 範例](./mcp-oauth2-demo/README.md) | OAuth2 示範 | 本機資源限定授權與實際 MCP 工具；部署至 Azure 需要另外設定與驗證。 |
| [5.4 明確脈絡](./mcp-root-contexts/README.md) | 明確脈絡 | 透過引數、資源 URI 及經授權的伺服器簽發控制代碼傳遞脈絡 |
| [5.5 路由](./mcp-routing/README.md) | 路由 | 了解不同類型的路由 |
| [5.6 直接呼叫模型](./mcp-sampling/README.md) | 直接呼叫模型 | 以範圍受限且明確設定的提供者呼叫，取代已淘汰的 Sampling |
| [5.7 擴充](./mcp-scaling/README.md) | 擴充 | 了解擴充 |
| [5.8 安全性](./mcp-security/README.md) | 安全性 | 保護你的 MCP 伺服器 |
| [5.9 網頁搜尋範例](./web-search-mcp/README.md) | Web Search MCP | 整合 SerpAPI 的 Python MCP 伺服器與用戶端，可進行即時網頁、新聞、產品搜尋與問答。示範多工具協調、外部 API 整合及穩健的錯誤處理。 |
| [5.10 即時串流](./mcp-realtimestreaming/README.md) | 串流 | 在當今以資料為導向的世界中，即時資料串流已成為不可或缺的功能，企業和應用程式需要立即存取資訊，才能及時做出決策。 |
| [5.11 即時網頁搜尋](./mcp-realtimesearch/README.md) | 網頁搜尋 | 了解 MCP 如何透過提供跨 AI 模型、搜尋引擎與應用程式的標準化脈絡管理方式，改變即時網頁搜尋。 |
| [5.12 Model Context Protocol 伺服器的 Entra ID 驗證](./mcp-security-entra/README.md) | Entra ID 驗證 | Microsoft Entra ID 提供穩健的雲端身分識別與存取管理解決方案，有助於確保只有經授權的使用者和應用程式能與 MCP 伺服器互動。 |
| [5.13 Microsoft Foundry 代理整合](./mcp-foundry-agent-integration/README.md) | Microsoft Foundry 整合 | 了解如何將 Model Context Protocol 伺服器與 Microsoft Foundry 代理整合，透過標準化的外部資料來源連線，實現強大的工具協調與企業 AI 功能。 |
| [5.14 脈絡工程](./mcp-contextengineering/README.md) | 脈絡工程 | 探索 MCP 伺服器脈絡工程技術的未來潛力，包括脈絡最佳化、動態脈絡管理，以及在 MCP 架構中有效進行提示工程的策略。 |
| [5.15 MCP 自訂傳輸](./mcp-transport/README.md) | 自訂傳輸 | 了解如何為特殊的 MCP 通訊情境實作自訂傳輸機制。 |
| [5.16 深入探討通訊協定功能](./mcp-protocol-features/README.md) | 通訊協定功能 | 掌握進階通訊協定功能，包括進度通知、要求取消、資源範本及錯誤處理模式。 |
| [5.17 對抗式多代理推理](./mcp-adversarial-agents/README.md) | 對抗式代理 | 讓兩個立場相反的代理共用一組 MCP 工具，透過結構化辯論找出幻覺、揭露邊界案例，並產生校準更完善的輸出。 |
| [5.18 使用 Foundry Toolbox 的代管代理](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **選修——需要雲端資源.** 建置 Python 或 .NET 代管代理，從 Microsoft Foundry toolbox 取得工具；使用需要核准的工具前先詢問使用者、固定 toolbox 版本，並使用工具搜尋。需要 Azure (付費資源). |
| [5.19 Beta 擴充功能](./mcp-beta-extensions/README.md) | 擴充功能 | **選修.** 依生命週期階段和日期比較 Skills、Server Cards 與 Events，然後執行本機輪詢模式的 Events 範例。這些功能都不是必要的核心功能。 |
| [5.20 Tasks 擴充功能：回傳工作，而非承諾](./mcp-tasks/README.md) | 擴充功能 | 協商 Beta Tasks 擴充功能，為長時間執行的工具呼叫回傳持久的工作控制代碼，接著進行輪詢、提供輸入 `tasks/update`、取消工作，並在重新啟動後恢復工作。若未選擇啟用，Tasks 就不會使用。 |
| [5.21 閘道政策：授權閘道實際轉送的要求](./mcp-gateway-policy/README.md) | 閘道 | 檢查路由與 `Mcp-Param-*` 標頭是否與本文相符，依據權杖進行授權、提升範圍、傳遞 W3C 追蹤脈絡，並安全地重試遺失的寫入。使用 Python 和 TypeScript，另提供選用的 APIM 原則。 |
| [5.22 企業驗證：此權杖由誰簽發，又是發給誰的？](./mcp-enterprise-auth/README.md) | 企業授權 (選修) | 僅使用本機簽發者，依據簽發者與對象，比較使用者委派、用戶端認證和 Enterprise-Managed Authorization ID-JAG 交換。使用 Python、TypeScript。 |
## 執行與驗證

對於本機 Python 範例，請在 `05-AdvancedTopics` 中
開啟 PowerShell，並建立及啟用虛擬環境：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

用戶端會列印所選的通訊協定、工具、資源及範圍受限的
觀察結果。測試命令會顯示通過/／失敗摘要。如果
PowerShell 原則禁止啟用，請改用 `.\.venv\Scripts\python.exe`
取代 `python` 每個命令中的內容。如果無法安裝相依套件，
請先檢查 Python 版本和套件錯誤，再重新執行。

在使用 Python 3.13.14 的 Windows 上，stdio 用戶端和離線筆記本在探索期間逾時；
未設定 `PYTHONUNBUFFERED=1`；依照範例設定後，
兩者都能執行。根本原因尚不明，且此因應方式在 Python 3.13.17 上的行為可能
不同。如果探索仍然逾時，請使用
程序內佇列練習並回報失敗，而不要將其視為
成功執行。

此 [範例索引](./samples/README.md) 會將每堂課對應至可執行的原始程式碼。
測試使用實際的官方 MCP 用戶端，並模擬雲端/提供者邊界。
此 [離線筆記本](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
不需要雲端認證。若要進行代理整合，請使用 Python 橋接程式
和離線通訊協定練習。

**未經驗證:** 即時 Azure/Foundry、外部身分識別提供者、SerpAPI
及訊息代理部署尚未在此測試，因為無法取得所需資源
和認證。尚未測量負載特性；請依照你的部署情況進行
測量。
合成的本機資料都會明確標示，
絕不會作為正式環境的備援。本機算術 HTTP 範例並非安全的部署；
受保護的傳輸請使用 OAuth 範例，並檢視目前的
[授權](./mcp-security/README.md) 要求。

## 其他參考資料

如需有關 MCP 進階主題的最新資訊，請參閱：

- [MCP 文件](https://modelcontextprotocol.io/)
- [MCP 規格 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [GitHub 儲存庫](https://github.com/modelcontextprotocol)
- [全球開放應用程式安全性計畫 (OWASP) 風險][owasp] -
  安全性風險與緩解措施
- [Sherpa 安全性工作坊](https://azure-samples.github.io/sherpa/) -
  實作安全性訓練

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## 重點摘要

- 多模態 MCP 實作可將 AI 功能擴展至文字處理以外
- 透過經測量的水平與垂直擴充，擴展企業部署
- 全面的安全措施可保護資料並確保適當的存取控制
- 透過明確的界線整合 Azure OpenAI 與 Microsoft Foundry
- 最佳化架構並審慎管理資源

## 練習

針對特定使用案例設計企業級 MCP 實作：

1. 找出使用案例的多模態需求
2. 概述保護敏感資料所需的安全控制措施
3. 設計可因應負載變化的可擴充架構
4. 規劃與企業 AI 系統的整合點
5. 記錄可能的效能瓶頸及緩解策略

## 其他資源

- [Azure OpenAI 文件](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Microsoft Foundry 文件](https://learn.microsoft.com/azure/foundry/)

---

## 接下來

在階段 3，請從 [OAuth](./mcp-oauth2-demo/README.md)開始。在階段 5，
請從 [整合](./mcp-integration/README.md) 開始，或使用課程表
選擇進階主題。完成所選主題後，請繼續進行
[社群貢獻](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->