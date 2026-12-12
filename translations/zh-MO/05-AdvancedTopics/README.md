# MCP 進階主題

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python 範例使用 **3.13.17** 及官方 `mcp` SDK **2.3.0**.
OAuth 範例使用 Java **25.0.5.1+2**, Spring AI **2.1.0**, 及 MCP Java
SDK **2.2.0**. 請參閱 [可執行範例](./samples/README.md) 以了解所有套件版本
及 [OAuth 設定](./mcp-oauth2-demo/README.md) 以及 Maven 和 Spring Boot 版本。

[![MCP 進階主題：安全、可擴展的多模態 AI 代理程式](../../../translated_images/zh-MO/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

選取圖片以觀看課程影片。

探索多模態整合、可擴展性、安全性及企業
整合 Model Context Protocol (MCP) 應用程式。

## 本模組在整體課程中的位置

模組編號並不代表每一課的閱讀次序。請在學習旅程的以下兩個階段返回此
索引：

1. **階段 3：授權.** 完成 [模組 02 安全性](../02-Security/README.md)
   及 [簡易驗證](../03-GettingStarted/11-simple-auth/README.md).
   然後學習 [OAuth](./mcp-oauth2-demo/README.md) 及
   [Microsoft Entra ID](./mcp-security-entra/README.md)，並依照此順序進行。然後返回
   至 [測試](../03-GettingStarted/08-testing/README.md) 及部署。
2. **階段 5：進階主題.** 完成 [模組 09](../09-CaseStudy/README.md),
   後，返回此處，並按你的目標選擇其他課程。建議從
   [整合](./mcp-integration/README.md)開始，或從表格選擇一個主題。

OAuth 和 Entra 課程屬於中級；其他課程則屬於進階。
預計每課需時 **60–120 分鐘**, ，不包括設定、下載
及雲端資源配置。此索引用於導覽，並非計時課程。

## 概覽

使用本機範例學習協定行為，然後在部署前分別評估身分識別、
服務可用性及容量。

可執行課程使用現代探索機制和每個請求的中繼資料，毋須
初始化握手或協定工作階段。已棄用的 Roots 和 Sampling
範例已改為明確的上下文及直接呼叫供應者。
Tasks 是可選擴充功能，並非實驗性核心功能。
多次往返請求 (MRTR) 可讓伺服器要求額外輸入，並讓
用戶端以回應重試操作。

## 學習目標

完成本課程後，你將能夠：

- 在 MCP 架構中實作多模態功能
- 為高需求情境設計可擴展的 MCP 架構
- 遵循 MCP 安全原則採用最佳安全實務
- 將 MCP 整合至企業 AI 系統和架構
- 在正式環境中提升效能和可靠性

## 課程及範例專案

| 連結 | 標題 | 說明 |
| ------ | ------- | ------------- |
| [5.1 與 Azure 整合](./mcp-integration/README.md) | 與 Azure 整合 | 了解如何在 Azure 上整合 MCP 伺服器 |
| [5.2 多模態範例](./mcp-multi-modality/README.md) | MCP 多模態範例 | 音訊、圖像及多模態回應範例 |
| [5.3 MCP OAuth2 範例](./mcp-oauth2-demo/README.md) | OAuth2 示範 | 本機資源限定授權及實際 MCP 工具；部署至 Azure 需要另行設定和驗證。 |
| [5.4 明確上下文](./mcp-root-contexts/README.md) | 明確上下文 | 透過引數、資源 URI 及由伺服器簽發的授權控制代碼傳遞上下文 |
| [5.5 路由](./mcp-routing/README.md) | 路由 | 了解不同類型的路由 |
| [5.6 直接呼叫模型](./mcp-sampling/README.md) | 直接呼叫模型 | 以有界且明確設定的供應者呼叫，取代已棄用的 Sampling |
| [5.7 擴展](./mcp-scaling/README.md) | 擴展 | 了解擴展 |
| [5.8 安全性](./mcp-security/README.md) | 安全性 | 保護你的 MCP 伺服器 |
| [5.9 網絡搜尋範例](./web-search-mcp/README.md) | 網絡搜尋 MCP | 使用 SerpAPI 的 Python MCP 伺服器和用戶端，整合即時網絡、新聞、產品搜尋及問答功能。示範多工具協調、外部 API 整合及穩健的錯誤處理。 |
| [5.10 即時串流](./mcp-realtimestreaming/README.md) | 串流 | 在當今以數據為本的世界，即時數據串流已變得不可或缺，因為企業和應用程式需要即時存取資訊，以便及時作出決策。 |
| [5.11 即時網絡搜尋](./mcp-realtimesearch/README.md) | 網絡搜尋 | 了解 MCP 如何透過標準化方式，在 AI 模型、搜尋引擎及應用程式之間管理上下文，改變即時網絡搜尋。 |
| [5.12 Model Context Protocol 伺服器的 Entra ID 驗證](./mcp-security-entra/README.md) | Entra ID 驗證 | Microsoft Entra ID 提供穩健的雲端身分識別和存取管理方案，有助確保只有獲授權的使用者和應用程式能與 MCP 伺服器互動。 |
| [5.13 Microsoft Foundry 代理程式整合](./mcp-foundry-agent-integration/README.md) | Microsoft Foundry 整合 | 了解如何將 Model Context Protocol 伺服器與 Microsoft Foundry 代理程式整合，透過標準化的外部數據來源連線，實現強大的工具協調和企業 AI 功能。 |
| [5.14 上下文工程](./mcp-contextengineering/README.md) | 上下文工程 | 探索 MCP 伺服器上下文工程技術的未來發展機會，包括上下文最佳化、動態上下文管理，以及在 MCP 架構中有效進行提示工程的策略。 |
| [5.15 MCP 自訂傳輸](./mcp-transport/README.md) | 自訂傳輸 | 了解如何為特定 MCP 通訊情境實作自訂傳輸機制。 |
| [5.16 深入探討協定功能](./mcp-protocol-features/README.md) | 協定功能 | 掌握進階協定功能，包括進度通知、請求取消、資源範本及錯誤處理模式。 |
| [5.17 對抗式多代理程式推理](./mcp-adversarial-agents/README.md) | 對抗式代理程式 | 使用兩個立場相反、共用同一組 MCP 工具的代理程式，透過有結構的辯論找出幻覺、揭示邊界情況，並產生校準度更高的輸出。 |
| [5.18 使用 Foundry Toolbox 的託管代理程式](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **可選 — 需要雲端資源.** 建置 Python 或 .NET 託管代理程式，從 Microsoft Foundry toolbox 取得工具；使用需獲批准的工具前先詢問使用者、固定 toolbox 版本，並使用工具搜尋。需要 Azure (付費資源). |
| [5.19 Beta 擴充功能](./mcp-beta-extensions/README.md) | 擴充功能 | **選修.** 按生命週期階段和日期比較 Skills、Server Cards 及 Events，然後執行本機輪詢模式的 Events 裝置。這些功能都不是核心功能的必要部分。 |
| [5.20 Tasks 擴充功能：傳回工作，而非承諾](./mcp-tasks/README.md) | 擴充功能 | 協商 Beta Tasks 擴充功能，為長時間執行的工具呼叫傳回持久工作控制代碼，然後輪詢、提供輸入 `tasks/update`、取消工作，並在重新啟動後恢復。除非選擇啟用，否則不會使用 Tasks。 |
| [5.21 閘道政策：授權閘道實際轉送的請求](./mcp-gateway-policy/README.md) | 閘道 | 檢查路由及 `Mcp-Param-*` 標頭是否與本文相符，根據權杖授權、提升所需範圍、傳遞 W3C 追蹤上下文，並安全地重試遺失的寫入。提供 Python 和 TypeScript 範例，另有可選的 APIM 政策。 |
| [5.22 企業驗證：誰簽發了此權杖？權杖是發給誰的？](./mcp-enterprise-auth/README.md) | 企業授權 (選修) | 按簽發者和受眾比較使用者委派、用戶端認證及 Enterprise-Managed Authorization ID-JAG 交換，並只使用本機簽發者。提供 Python、TypeScript 範例。 |
## 執行及驗證

如要執行本機 Python 範例，請在 `05-AdvancedTopics` 中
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

用戶端會列印所選的協定、工具、資源及有界的
觀察結果。測試命令會顯示通過/失敗摘要。如
PowerShell 政策阻止啟用，請使用 `.\.venv\Scripts\python.exe`
代替 `python` 各命令中的相應指令。如無法安裝相依項目，
請先檢查 Python 版本及套件錯誤，再重新執行。

在 Windows 上使用 Python 3.13.14 時，stdio 用戶端和離線筆記本在探索階段
逾時，未有使用 `PYTHONUNBUFFERED=1`；如上所示設定該項目後，
兩者均可執行。原因尚未確定，而此解決方法在 Python 3.13.17 上的表現可能
不同。如探索仍然逾時，請使用
進程內佇列練習，並回報故障，而不要將其視為
成功執行。

此 [範例索引](./samples/README.md) 列出各課程對應的可執行來源。
測試使用實際的官方 MCP 用戶端，並模擬雲端/供應者的界線。
此 [離線筆記本](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
毋須雲端認證。進行代理程式整合時，請使用 Python 橋接程式
及離線協定練習。

**未經驗證:** 此處未有測試即時 Azure/Foundry、外部身分識別供應者、SerpAPI
及訊息代理程式部署，因為沒有相關資源和認證。尚未測量負載
特性；請按你的部署環境進行測量。
合成的本機數據會明確標示，
絕不會作為正式環境的後備方案。本機 HTTP 算術範例並非安全部署；
如要使用受保護的傳輸，請採用 OAuth 範例，並查閱目前的
授權
[要求。](./mcp-security/README.md) 。

## 其他參考資料

如要取得有關 MCP 進階主題的最新資訊，請參閱：

- [MCP 文件](https://modelcontextprotocol.io/)
- [MCP 規格 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [GitHub 儲存庫](https://github.com/modelcontextprotocol)
- [開放全球應用程式安全計劃 (OWASP) 風險][owasp] -
  安全風險及緩解措施
- [Sherpa 安全工作坊](https://azure-samples.github.io/sherpa/) -
  實踐安全培訓

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## 重點摘要

- 多模態 MCP 實作可將 AI 功能擴展至文字處理以外
- 透過經測量的水平及垂直擴展，擴展企業部署
- 全面的安全措施可保護數據並確保妥善的存取控制
- 透過明確的界線整合 Azure OpenAI 和 Microsoft Foundry
- 最佳化架構並謹慎管理資源

## 練習

為特定使用情境設計企業級 MCP 實作：

1. 確定使用情境的多模態需求
2. 概述保護敏感數據所需的安全控制措施
3. 設計可應付不同負載的可擴展架構
4. 規劃與企業 AI 系統的整合點
5. 記錄可能的效能瓶頸及緩解策略

## 其他資源

- [Azure OpenAI 文件](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Microsoft Foundry 文件](https://learn.microsoft.com/azure/foundry/)

---

## 下一步

在階段 3，從 [OAuth](./mcp-oauth2-demo/README.md)開始。在階段 5，
從 [整合](./mcp-integration/README.md) 開始，或使用課程表
選擇進階主題。完成所選主題後，請繼續參與
[社群貢獻。](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->