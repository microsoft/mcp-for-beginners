# MCP 安全最佳實踐

本課程適用於 [MCP 規範 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**程度:** 中高級參考資料。 **預計時間:** 30 分鐘，
不包括設定時間。

**先備知識:** 請先完成 [安全課程](./README.md) 。
**JWT** 是一種承載聲明的權杖格式；其受眾欄位指出預期的
服務，而其範圍欄位則列明允許的操作。
[進階術語](./README.md#terms-for-the-advanced-references) 會解釋 MRTR、
PKCE 及用戶端註冊。

## 學習目標

閱讀本參考資料後，你將能夠：

- 區分權杖驗證、狀態擁有權及工具內容檢查。
- 選擇適用於伺服器審查的安全檢查清單章節。

## 選擇審查路徑

先從權杖安全、狀態控制代碼、AI 專屬威脅及權限
(第 1–4 節)開始。第 5–12 節涵蓋可選的營運及企業
實踐。針對每項控制措施，找出負責執行的元件及你會檢視的
證據；僅有檢查清單並不能保障伺服器安全。

**檢查:** 如果呼叫端出示一個有效權杖，但該權杖是為另一伺服器簽發的，這台伺服器應否
接受？不應接受。權杖必須是為這台伺服器簽發，並符合其
授權要求，包括任何必要的範圍。

> **重要:** 本文件反映
> [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> 及官方
> [MCP 安全最佳實踐](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

請遵循 [授權規範](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
及 [現行請求模型檢查清單](./README.md#secure-the-current-request-model).
使用 [可執行的授權範例](./samples/cimd-dcr-auth/README.md) 來
練習逐個請求驗證 JWT 及設定特定操作的範圍。

## 現行協定界線

MCP `2026-07-28` 採用無狀態設計：不使用 `initialize`、協定工作階段標頭或
獨立 GET 串流。使用 `server/discover` 探索功能，並在每個請求中傳送
保留的 `_meta` 欄位。在 HTTP 上，將版本、
方法及具名操作同步寫入 `MCP-Protocol-Version`, `Mcp-Method`，以及
`Mcp-Name`。驗證 `Host` 及任何已提供的 `Origin`.

結果會附帶 `resultType`；請將依呼叫端而定的快取提示保密，並
重新授權快取讀取。額外輸入使用 MRTR，而非獨立的伺服器發起
請求。將受完整性保護的 `requestState` 繫結至
呼叫端、原始操作及到期時間；重新授權重試，並在有要求時強制
只能使用一次。

## 🏔️ 實戰安全培訓

為了獲得實際的實作經驗，我們建議參加 **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** — 這是一項全面的導引式課程，帶你逐步學習如何保障 Azure 上的 MCP 伺服器安全。工作坊透過「易受攻擊 → 利用漏洞 → 修正 → 驗證」的方法，涵蓋 OWASP MCP Top 10 的所有風險。

本文件中的所有實踐均符合 **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** 所述的 Azure 專屬實作指引。

## MCP 實作的基本安全實踐

Model Context Protocol 帶來獨特的安全挑戰，範圍超越
傳統軟件安全。這些實踐涵蓋基本
要求及 MCP 專屬威脅，包括提示注入、工具
投毒、狀態控制代碼劫持、混淆代理問題及權杖
直通漏洞。

### <strong>強制性安全要求</strong> 

**MCP 規範中的關鍵要求:**

> <strong>不得</strong>: MCP 伺服器 <strong>不得</strong> 接受任何並非明確為該 MCP 伺服器簽發的權杖
> 
> <strong>必須</strong>: 實作授權的 MCP 伺服器 <strong>必須</strong> 驗證所有傳入請求
>  
> <strong>不得</strong>: MCP 伺服器 <strong>不得</strong> 將持有狀態控制代碼視為已完成身份驗證
>
> <strong>必須</strong>: 使用靜態第三方用戶端 ID 的 MCP 代理伺服器 <strong>必須</strong>
> 在轉送授權之前，取得每個 MCP 用戶端的同意

---

## 1. <strong>權杖安全與身份驗證</strong>

**身份驗證與授權控制:**
   - <strong>嚴格審查授權</strong>: 全面審核 MCP 伺服器授權邏輯，確保只有預期的使用者和用戶端能存取資源
   - <strong>整合外部身份提供者</strong>: 使用 Microsoft Entra ID 等成熟的身份提供者，而非自行實作身份驗證
   - <strong>權杖受眾驗證</strong>: 務必驗證權杖是否明確為你的 MCP 伺服器簽發 — 絕不可接受上游權杖
   - <strong>妥善管理權杖生命週期</strong>: 實施安全的權杖輪換和到期政策，並防止權杖重播攻擊
   - <strong>資源探索</strong>: 發布 RFC 9728 中繼資料及 `resource_metadata`
     挑戰；在授權和權杖請求中加入 RFC 8707 `resource` 。
   - <strong>簽發者繫結</strong>: 以簽發者為索引儲存註冊資料及權杖，並在
     選用新的授權伺服器時重新註冊

**受保護的權杖儲存:**
   - 所有秘密資料均使用 Azure Key Vault 或同類的安全憑證儲存服務
   - 為靜態及傳輸中的權杖實施加密
   - 定期輪換憑證並監察未經授權的存取

## 2. <strong>狀態控制代碼與傳輸安全</strong>

**安全的應用程式狀態實踐:**

- <strong>不透明狀態控制代碼</strong>: 為跨請求的應用程式狀態使用安全且非確定性的控制代碼
   。
- <strong>使用者專屬繫結</strong>: 在伺服器端將控制代碼繫結至已驗證的
   主體，並拒絕跨使用者重用
- <strong>生命週期管理</strong>: 讓控制代碼到期及撤銷，以縮短漏洞的
   暴露時段
- <strong>逐個請求授權</strong>: 絕不可將狀態控制代碼視為身份驗證；
   每次有請求提供狀態控制代碼時，都要進行授權

**傳輸層安全:**

- 在正式環境中，遠端 HTTP 傳輸必須使用 HTTPS
- 本機 stdio 伺服器須使用程序隔離及環境憑證
- 設定現代 TLS，並妥善輪換及驗證憑證

## 3. **AI 專屬威脅防護** 🤖

**提示注入防禦:**
   - **Microsoft Prompt Shields**: 部署 AI Prompt Shields，以進階方式偵測及過濾惡意指示
   - <strong>輸入驗證</strong>: 驗證引數並強制執行授權；單靠輸入驗證無法防止所有提示注入或混淆代理攻擊
   - <strong>內容界線</strong>: 將工具輸出、資源文字及中繼資料視為
     不可信資料。分隔符及分類器並非授權控制措施

**防止工具投毒:**
   - <strong>工具中繼資料驗證</strong>: 為工具定義實施完整性檢查，並監察意料之外的變更
   - <strong>動態工具監察</strong>: 監察執行階段行為，並針對意外的執行模式設定警示
   - <strong>審批工作流程</strong>: 工具修改及功能變更均須取得明確的使用者批准

## 4. <strong>存取控制與權限</strong>

**最低權限原則:**
   - 只授予 MCP 伺服器實現預期功能所需的最低權限
   - 實施角色型存取控制 (RBAC) 並設定精細的權限
   - 定期審查權限，並持續監察權限提升情況

**執行階段權限控制:**
   - 套用資源限制，以防止資源耗盡攻擊
   - 使用容器隔離工具執行環境  
   - 在路徑正規化及符號連結解析後，以沙箱限制檔案系統存取；
     明確的路徑引數及資源 URI 並不代表獲得存取權限
   - 為管理功能實施即時存取

## 5. <strong>內容安全與監察</strong>

**內容安全實作:**
   - **整合 Azure Content Safety**: 使用 Azure Content Safety 偵測有害內容、越獄嘗試及違反政策的情況
   - <strong>行為分析</strong>: 實施執行階段行為監察，以偵測 MCP 伺服器及工具執行中的異常
   - <strong>全面記錄</strong>: 記錄所有身份驗證嘗試、工具呼叫及安全事件，並以安全、防竄改的方式儲存

**持續監察:**
   - 針對可疑模式及未經授權的存取嘗試發出即時警示  
   - 整合 SIEM 系統，以集中管理安全事件
   - 定期對 MCP 實作進行安全審核及滲透測試

## 6. <strong>供應鏈安全</strong>

**元件驗證:**
   - <strong>相依項目掃描</strong>: 對所有軟件相依項目及 AI 元件使用自動化漏洞掃描
   - <strong>來源驗證</strong>: 驗證模型、資料來源及外部服務的來源、授權條款及完整性
   - <strong>已簽署套件</strong>: 使用經密碼學簽署的套件，並在部署前驗證簽章

**安全開發流程:**
   - **GitHub Advanced Security**: 實施秘密掃描、相依項目分析及 CodeQL 靜態分析
   - **CI/CD 安全**: 在自動化部署流程中整合安全驗證
   - <strong>成品完整性</strong>: 對已部署成品及設定實施密碼學驗證

## 7. **OAuth 安全與混淆代理防護**

**OAuth 2.1 實作:**

- **PKCE**: 使用授權碼流程，並採用 **S256**
- <strong>用戶端註冊</strong>: 優先使用 Client ID Metadata Documents 或
  預先註冊；僅在需要相容性時，才使用已棄用的動態用戶端註冊作為
  後備方案
- <strong>明確同意</strong>: 使用靜態第三方用戶端 ID 的 MCP 代理必須
  在轉送授權之前，取得每個 MCP 用戶端的同意
- **重新導向 URI 驗證**: 要求重新導向 URI 及用戶端 ID 完全相符
- <strong>回應簽發者</strong>: 將任何已提供的 RFC 9207 `iss` 與
  重新導向前記錄的已驗證簽發者完全比對，即使未宣告支援亦然。
  如果已宣告支援，卻沒有提供 `iss` ，則須在交換授權碼前拒絕請求
- **CIMD 及探索 SSRF**: 驗證中繼資料身份及重新導向 URI。
  限制輸出連線、解析所得的 IP、重新導向、DNS 變更、回應大小及
  逾時；不要假設 HTTPS URL 一定可以安全擷取

### 舊版備註

[Roots、Sampling、Logging 及 DCR 在本修訂版中已棄用](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
但尚未移除。優先使用設有沙箱的明確路徑引數、
直接呼叫提供者 API、stderr、/OpenTelemetry，以及 CIMD 或預先註冊。
如保留協定記錄，請在 `io.modelcontextprotocol/logLevel` 每個請求的
中設定 `_meta`；不要使用持續生效的記錄層級設定。

**代理安全:**

- 防止透過濫用靜態用戶端 ID 繞過授權
- 為第三方 API 存取實施妥善的同意工作流程
- 監察授權碼被盜及未經授權的 API 存取

## 8. <strong>事件回應與復原</strong>

**快速應變能力:**
   - <strong>自動化應變</strong>: 實施自動化系統，以輪換憑證及遏止威脅
   - <strong>回復程序</strong>: 能夠迅速還原至已知安全的設定及元件
   - <strong>鑑證能力</strong>: 為事件調查提供詳細的稽核軌跡及記錄

**通訊與協調:**
   - 制定清晰的安全事件升級處理程序
   - 與機構的事件回應團隊整合
   - 定期進行安全事件模擬及桌上演練

## 9. <strong>合規與管治</strong>

**法規合規:**
   - 確保 MCP 實作符合業界特定要求 (GDPR、HIPAA、SOC 2)
   - 為 AI 資料處理實施資料分類及私隱控制
   - 備妥全面文件，以供合規審核

**變更管理:**
   - 對所有 MCP 系統修改實施正式的安全審查流程
   - 對設定變更實施版本控制及審批工作流程
   - 定期進行合規評估及差距分析

## 10. <strong>進階安全控制</strong>

**零信任架構:**
   - **永不信任，時刻驗證**: 持續驗證使用者、裝置及連線
   - <strong>微分段</strong>: 以精細的網絡控制隔離各個 MCP 元件
   - <strong>條件式存取</strong>: 根據目前情境及行為調整的風險型存取控制

**執行階段應用程式防護:**
   - **執行階段應用程式自我保護 (RASP)**: 部署 RASP 技術，以即時偵測威脅
   - <strong>應用程式效能監察</strong>: 監察可能顯示攻擊的效能異常
   - <strong>動態安全政策</strong>: 實施可根據目前威脅情勢調整的安全政策

## 11. **Microsoft 安全生態系統整合**

**全面的 Microsoft 安全方案:**
   - **Microsoft Defender for Cloud**: 為 MCP 工作負載管理雲端安全狀態
   - **Azure Sentinel**: 具備進階威脅偵測能力的雲原生 SIEM 及 SOAR 功能
   - **Microsoft Purview**: 為 AI 工作流程及資料來源提供資料管治與合規功能

**身份與存取管理:**
   - **Microsoft Entra ID**: 具備條件式存取政策的企業身份管理
   - **特權身份管理 (PIM)**: 為管理功能提供即時存取及審批工作流程
   - <strong>身份保護</strong>: 風險型條件式存取及自動化威脅回應

## 12. <strong>持續演進安全措施</strong>

**與時並進:**
   - <strong>規範監察</strong>: 定期檢視 MCP 規範更新及安全指引變更
   - <strong>威脅情報</strong>: 整合 AI 專屬威脅資訊來源及入侵指標
   - <strong>參與安全社群</strong>: 積極參與 MCP 安全社群及漏洞披露計劃

**自適應安全:**
   - <strong>機器學習安全</strong>: 使用以 ML 為基礎的異常偵測，識別新型攻擊模式
   - <strong>預測性安全分析</strong>: 實施預測模型，主動識別威脅
   - <strong>安全自動化</strong>: 根據威脅情報及規範變更自動更新安全政策

---

## <strong>重要安全資源</strong>

### **官方 MCP 文件**
- [MCP 規範 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP 安全最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP 授權規範](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP 安全資源**
- [OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/) - 涵蓋全面的 OWASP MCP 十大安全風險及 Azure 實作
- [OWASP MCP 十大安全風險](https://owasp.org/www-project-mcp-top-10/) - OWASP 官方 MCP 安全風險
- [MCP 安全峰會工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/) - MCP on Azure 的實作安全培訓

### **Microsoft 安全解決方案**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Microsoft Entra ID 安全性](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### <strong>安全標準</strong>
- [OAuth 2.0 安全最佳實務 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP 大型語言模型十大安全風險](https://genai.owasp.org/)
- [NIST AI 風險管理框架](https://www.nist.gov/itl/ai-risk-management-framework)

### <strong>實作指南</strong>
- [Azure API Management MCP 驗證閘道](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID 搭配 MCP 伺服器](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **安全提示:** MCP 安全實務不斷演進。請務必查核
> 現行的 [MCP 規範](https://modelcontextprotocol.io/specification/2026-07-28/)
> 以及 [官方安全文件](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> 再進行實作。

## 重點摘要

權杖驗證、存取決策、狀態擁有權檢查及內容
檢查可保護不同的邊界，彼此不能取代。

## 下一步

- 上一頁： [安全速查指南](./mcp-best-practices.md)
- 可選的下一步： [MCP 安全控制措施](./mcp-security-controls.md)
- 返回： [安全模組概覽](./README.md)
- 繼續核心學習旅程： [簡易驗證](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->