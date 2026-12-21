# 進階 MCP 主題

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python 範例使用 **3.13.17** 以及官方 `mcp` SDK **2.3.0**.
OAuth 範例使用 Java **25.0.5.1+2**, Spring AI **2.1.0**, 以及 MCP Java
SDK **2.2.0**. 請參閱 [可執行範例](./samples/README.md) 以查看所有供應商版本固定設定
以及 [OAuth 設定](./mcp-oauth2-demo/README.md) Maven 及 Spring Boot 版本。

[![進階 MCP：安全、可擴展的多模態 AI 代理程式](../../../translated_images/zh-HK/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

選取圖片以觀看課程影片。

探索多模態整合、可擴展性、安全性及企業
整合 Model Context Protocol (MCP) 應用程式。

## 本模組在學習旅程中的位置

模組編號不代表每節課的閱讀次序。請在指引學習旅程中的兩個階段返回此
索引：

1. **第 3 階段：授權.** 完成 [第 02 模組的安全性](../02-Security/README.md)
   及 [簡單驗證](../03-GettingStarted/11-simple-auth/README.md).
   然後學習 [OAuth](./mcp-oauth2-demo/README.md) 及
   [Microsoft Entra ID](./mcp-security-entra/README.md)，並依此順序進行。然後返回
   進行 [測試](../03-GettingStarted/08-testing/README.md) 及部署。
2. **第 5 階段：進階主題.** 完成 [第 09 模組](../09-CaseStudy/README.md),
   後，返回此處並按你的目標選擇其他課程。從
   [整合](./mcp-integration/README.md)開始，或從表格中選擇主題。

OAuth 及 Entra 課程屬於中級程度；其他課程則屬於進階程度。
預留約 **每節課 60–120 分鐘**, （不包括設定、下載，
及雲端資源配置）。索引用於導覽，並非限時課程。

## 概覽

使用本機範例了解協定行為，然後在部署前分別評估身分識別、
服務可用性及容量。

可執行課程使用新式探索及每個請求的中繼資料，不設
初始化交握或協定工作階段。已棄用的 Roots 及 Sampling
範例已改為明確的上下文及直接呼叫供應商。
Tasks 是可選的擴充功能，並非實驗性核心功能。
多輪往返請求 (MRTR) 可讓伺服器要求額外輸入，並讓
用戶端使用回應重試操作。

## 學習目標

完成本課程後，你將能夠：

- 在 MCP 架構中實作多模態功能
- 為高需求情境設計可擴展的 MCP 架構
- 採用符合 MCP 安全原則的最佳安全實務
- 將 MCP 整合至企業 AI 系統及架構
- 提升正式環境中的效能及可靠性

## 課程及範例專案

| 連結 | 標題 | 說明 |
| ------ | ------- | ------------- |
| [5.1 與 Azure 整合](./mcp-integration/README.md) | 與 Azure 整合 | 了解如何在 Azure 上整合 MCP 伺服器 |
| [5.2 多模態範例](./mcp-multi-modality/README.md) | MCP 多模態範例 | 音訊、圖像及多模態回應範例 |
| [5.3 MCP OAuth2 範例](./mcp-oauth2-demo/README.md) | OAuth2 示範 | 本機資源綁定授權及實際 MCP 工具；部署至 Azure 需另行設定及驗證。 |
| [5.4 明確上下文](./mcp-root-contexts/README.md) | 明確上下文 | 透過引數、資源 URI 及由伺服器授權簽發的控制代碼傳遞上下文 |
| [5.5 路由](./mcp-routing/README.md) | 路由 | 了解不同類型的路由 |
| [5.6 直接呼叫模型](./mcp-sampling/README.md) | 直接呼叫模型 | 以有界且明確設定的供應商呼叫，取代已棄用的 Sampling |
| [5.7 擴展](./mcp-scaling/README.md) | 擴展 | 了解擴展 |
| [5.8 安全性](./mcp-security/README.md) | 安全性 | 保障 MCP 伺服器安全 |
| [5.9 網頁搜尋範例](./web-search-mcp/README.md) | Web Search MCP | 整合 SerpAPI 的 Python MCP 伺服器及用戶端，可即時搜尋網頁、新聞及產品，並進行問答。示範多工具協調、外部 API 整合及穩健的錯誤處理。 |
| [5.10 即時串流](./mcp-realtimestreaming/README.md) | 串流 | 在現今以數據為本的世界，即時數據串流已成為不可或缺的一環，企業及應用程式需要即時取得資訊，以便及時作出決策。 |
| [5.11 即時網頁搜尋](./mcp-realtimesearch/README.md) | 網頁搜尋 | 了解 MCP 如何透過提供標準化的上下文管理方式，改變 AI 模型、搜尋引擎及應用程式中的即時網頁搜尋。 |
| [5.12 Model Context Protocol 伺服器的 Entra ID 驗證](./mcp-security-entra/README.md) | Entra ID 驗證 | Microsoft Entra ID 提供穩健的雲端身分識別及存取管理方案，有助確保只有獲授權的使用者及應用程式可以與 MCP 伺服器互動。 |
| [5.13 Microsoft Foundry 代理程式整合](./mcp-foundry-agent-integration/README.md) | Microsoft Foundry 整合 | 了解如何將 Model Context Protocol 伺服器與 Microsoft Foundry 代理程式整合，透過標準化的外部資料來源連線，實現強大的工具協調及企業 AI 功能。 |
| [5.14 上下文工程](./mcp-contextengineering/README.md) | 上下文工程 | 了解 MCP 伺服器的上下文工程技術帶來的未來機遇，包括上下文最佳化、動態上下文管理，以及在 MCP 架構中有效設計提示的策略。 |
| [5.15 MCP 自訂傳輸](./mcp-transport/README.md) | 自訂傳輸 | 了解如何為特定的 MCP 通訊情境實作自訂傳輸機制。 |
| [5.16 深入了解協定功能](./mcp-protocol-features/README.md) | 協定功能 | 掌握進階協定功能，包括進度通知、取消請求、資源範本及錯誤處理模式。 |
| [5.17 對抗式多代理程式推理](./mcp-adversarial-agents/README.md) | 對抗式代理程式 | 讓兩個立場相反的代理程式共用同一組 MCP 工具，透過有架構的辯論找出幻覺、揭示邊緣情況，並產生校準更準確的輸出。 |
| [5.18 使用 Foundry Toolbox 的託管代理程式](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **可選 — 需要雲端資源.** 建立 Python 或 .NET 託管代理程式，從 Microsoft Foundry toolbox 取得工具；使用者核准前先徵求同意，固定 toolbox 版本，並使用工具搜尋。需要 Azure (付費資源). |
| [5.19 Beta 擴充功能](./mcp-beta-extensions/README.md) | 擴充功能 | **選修.** 按生命週期階段及日期比較 Skills、Server Cards 和 Events，然後執行本機輪詢模式的 Events 裝置。這些功能都不是必要的核心功能。 |
| [5.20 Tasks 擴充功能：傳回工作，而非承諾](./mcp-tasks/README.md) | 擴充功能 | 協商 Beta Tasks 擴充功能，為長時間工具呼叫傳回持久工作控制代碼，然後輪詢、提供輸入 `tasks/update`、取消，並在重新啟動後繼續執行。除非選擇啟用，否則不會使用 Tasks。 |
| [5.21 閘道政策：授權閘道實際轉送的請求](./mcp-gateway-policy/README.md) | 閘道 | 核對路由及 `Mcp-Param-*` 標頭與內文是否一致，根據權杖進行授權，提升所需範圍，傳遞 W3C 追蹤上下文，並安全地重試遺失的寫入。提供 Python 和 TypeScript 範例，另附可選的 APIM 政策。 |
| [5.22 企業驗證：誰簽發此權杖？此權杖又是為誰而設？](./mcp-enterprise-auth/README.md) | 企業授權 (選修) | 僅使用本機簽發者，按簽發者及受眾比較使用者委派、用戶端認證及 Enterprise-Managed Authorization ID-JAG 交換。提供 Python、TypeScript 範例。 |
## 執行及驗證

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

用戶端會列印所選的協定、工具、資源及有界觀察結果。測試指令會顯示通過
及失敗摘要。如果/PowerShell 執行政策阻止啟用，請在每個指令中使用
代替 `.\.venv\Scripts\python.exe`
。如果無法安裝相依套件， `python` 請在重新執行前檢查 Python 版本及套件錯誤。
。

在 Windows 上使用 Python 3.13.14 時，stdio 用戶端及離線筆記本在探索期間逾時，當時沒有
；按所示方式設定它後， `PYTHONUNBUFFERED=1`兩者都能執行。
根本原因尚未明確，而且此變通方法在 Python 3.13.17 上的表現可能
有所不同。如果探索仍然逾時，請使用
行程內佇列練習並回報失敗，不要將其視為
成功執行。

此 [範例索引](./samples/README.md) 將每節課連結至可執行的原始程式碼。
測試使用真正的官方 MCP 用戶端，並模擬雲端/供應商邊界。
此 [離線筆記本](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
毋須雲端認證。若要整合代理程式，請使用 Python 橋接程式
及離線協定練習。

**未經驗證:** 此處未有測試 Azure/Foundry、外部身分識別提供者、SerpAPI
及代理程式部署，因為當時無法取得所需資源
及認證。尚未量度負載特性；請根據你的部署進行
量度。
合成的本機資料均有明確標示，
絕不會用作正式環境的後備方案。本機 HTTP 算術範例並非安全的部署；
如需受保護的傳輸，請使用 OAuth 範例，並檢視目前的
[授權](./mcp-security/README.md) 要求。

## 其他參考資料

如要取得最新的 MCP 進階主題資訊，請參閱：

- [MCP 文件](https://modelcontextprotocol.io/)
- [MCP 規格 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [GitHub 儲存庫](https://github.com/modelcontextprotocol)
- [開放全球應用程式安全計劃 (OWASP) 風險][owasp] -
  安全風險及緩解措施
- [Sherpa 安全工作坊](https://azure-samples.github.io/sherpa/) -
  實作安全培訓

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## 重點摘要

- 多模態 MCP 實作可將 AI 功能擴展至文字處理以外
- 透過經量度的水平及垂直擴展，擴展企業部署
- 全面的安全措施可保護資料並確保適當的存取控制
- 透過明確的邊界整合 Azure OpenAI 及 Microsoft Foundry
- 最佳化架構並有計劃地管理資源

## 練習

針對特定用途設計企業級 MCP 實作：

1. 識別該用途的多模態需求
2. 概述保護敏感資料所需的安全控制
3. 設計可應付不同負載的可擴展架構
4. 規劃與企業 AI 系統的整合點
5. 記錄潛在的效能瓶頸及緩解策略

## 其他資源

- [Azure OpenAI 文件](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Microsoft Foundry 文件](https://learn.microsoft.com/azure/foundry/)

---

## 下一步

在第 3 階段，從 [OAuth](./mcp-oauth2-demo/README.md)開始。在第 5 階段，
從 [整合](./mcp-integration/README.md) 開始，或使用課程表
選擇進階主題。完成所選主題後，繼續閱讀
[社群貢獻](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->