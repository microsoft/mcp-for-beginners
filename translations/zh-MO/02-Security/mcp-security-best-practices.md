# MCP 安全最佳實務

本課程以 [MCP 規格 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**程度:** 中級至進階參考資料。 **預計時間:** 30 分鐘，
不包括設定時間。

**先修條件:** 請先完成 [安全課程](./README.md) 。
**JWT** 是一種承載聲明的權杖格式；其 audience 指明預期的
服務，而其 scope 則指明允許的操作。
[進階術語](./README.md#terms-for-the-advanced-references) 會說明 MRTR、
PKCE 及用戶端註冊。

## 學習目標

閱讀本參考資料後，您將能夠：

- 區分權杖驗證、狀態所有權和工具內容檢查。
- 選擇伺服器審查適用的安全檢查清單章節。

## 選擇審查路徑

從權杖安全、狀態控制代碼、AI 專屬威脅及權限
(章節 1–4)開始。章節 5–12 涵蓋可選的營運及企業
實務。針對每項控制，識別負責執行它的元件，以及您會檢視的
證據；單靠檢查清單並不能保障伺服器安全。

**檢查:** 如果呼叫方提供了適用於另一部伺服器的有效權杖，本
伺服器應否接受？不應。權杖必須由本伺服器簽發，並符合其
授權要求，包括任何必要的 scope。

> **重要:** 本文件反映
> [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> 及官方的
> [MCP 安全最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

請遵循 [授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
及 [現行請求模型檢查清單](./README.md#secure-the-current-request-model).
使用 [可執行的授權範例](./samples/cimd-dcr-auth/README.md) 來
練習逐個請求驗證 JWT 及按操作指定 scope。

## 現行協定界限

MCP `2026-07-28` 屬無狀態：沒有 `initialize`、協定工作階段標頭或
獨立的 GET 串流。使用 `server/discover` 探索功能，並在每個請求中傳送
保留的 `_meta` 欄位。使用 HTTP 時，請在
中對應版本、 `MCP-Protocol-Version`, `Mcp-Method`方法和具名操作，並在
`Mcp-Name`中對應。驗證 `Host` 以及任何已提供的 `Origin`.

結果會帶有 `resultType`；請將依賴呼叫方的快取提示設為私人，並
重新授權快取讀取。額外輸入使用 MRTR，而非由伺服器獨立
發起的請求。將受完整性保護的 `requestState` 綁定至
呼叫方、原始操作和到期時間；重新授權重試，並在需要時強制
只能使用一次。

## 🏔️ 實作安全培訓

為了獲得實際的實作經驗，我們建議參加 **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** ——一場全面的導覽式實地研習，帶您在 Azure 上保障 MCP 伺服器安全。工作坊透過「易受攻擊 → 利用漏洞 → 修正 → 驗證」的方法，涵蓋 OWASP MCP Top 10 的所有風險。

本文件中的所有實務均符合 **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** 所提供的 Azure 專屬實作指引。

## MCP 實作的基本安全實務

Model Context Protocol 帶來獨特的安全挑戰，範圍超越
傳統軟件安全。這些實務涵蓋基礎
要求及 MCP 專屬威脅，包括提示注入、工具
投毒、狀態控制代碼劫持、混淆代理問題及權杖
直通漏洞。

### <strong>強制安全要求</strong> 

**MCP 規格中的關鍵要求:**

> <strong>不得</strong>: MCP 伺服器 <strong>不得</strong> 接受任何未明確簽發予該 MCP 伺服器的權杖
> 
> <strong>必須</strong>: 實作授權的 MCP 伺服器 <strong>必須</strong> 驗證所有傳入請求
>  
> <strong>不得</strong>: MCP 伺服器 <strong>不得</strong> 將持有狀態控制代碼視為已通過驗證
>
> <strong>必須</strong>: 使用靜態第三方用戶端 ID 的 MCP 代理伺服器 <strong>必須</strong>
> 在轉送授權前，取得每個 MCP 用戶端的同意

---

## 1. <strong>權杖安全與驗證</strong>

**驗證與授權控制:**
   - <strong>嚴謹的授權審查</strong>: 全面審核 MCP 伺服器授權邏輯，確保只有預期的使用者和用戶端能夠存取資源
   - <strong>外部身分識別提供者整合</strong>: 使用 Microsoft Entra ID 等成熟的身分識別提供者，而非自行實作驗證
   - **權杖 audience 驗證**: 務必驗證權杖是否明確簽發予您的 MCP 伺服器——絕不接受上游權杖
   - <strong>妥善管理權杖生命週期</strong>: 實作安全的權杖輪換和到期政策，並防止權杖重播攻擊
   - <strong>資源探索</strong>: 發布 RFC 9728 中繼資料及 `resource_metadata`
     挑戰；在授權和權杖請求中納入 RFC 8707 `resource` 參數
   - <strong>簽發者綁定</strong>: 以簽發者為索引儲存註冊資料和權杖，並在
     選擇新的授權伺服器時重新註冊

**安全儲存受保護的權杖:**
   - 對所有密碼使用 Azure Key Vault 或類似的安全認證儲存服務
   - 對靜態及傳輸中的權杖實施加密
   - 定期輪換認證並監察未經授權的存取

## 2. <strong>狀態控制代碼與傳輸安全</strong>

**安全的應用程式狀態實務:**

- <strong>不透明狀態控制代碼</strong>: 為跨請求延續的
   應用程式狀態使用安全且非確定性的控制代碼
- <strong>綁定至特定使用者</strong>: 在伺服器端將控制代碼綁定至已驗證的
   主體，並拒絕跨使用者重用
- <strong>生命週期管理</strong>: 讓控制代碼到期並撤銷，以縮短漏洞的
   曝露時間
- <strong>逐個請求授權</strong>: 絕不將狀態控制代碼視為驗證；
   每個提交該控制代碼的請求都必須經過授權

**傳輸層安全:**

- 在正式環境中，遠端 HTTP 傳輸必須使用 HTTPS
- 本機 stdio 伺服器應使用程序隔離及環境認證
- 設定現代 TLS，並妥善輪換及驗證憑證

## 3. **AI 專屬威脅防護** 🤖

**提示注入防禦:**
   - **Microsoft Prompt Shields**: 部署 AI Prompt Shields，以進階方式偵測及篩選惡意指令
   - <strong>輸入驗證</strong>: 驗證引數並強制執行授權；單靠輸入驗證並不能防止所有提示注入或混淆代理攻擊
   - <strong>內容界限</strong>: 將工具輸出、資源文字及中繼資料視為
     不可信資料。分隔符和分類器並非授權控制

**防止工具投毒:**
   - <strong>工具中繼資料驗證</strong>: 對工具定義實施完整性檢查，並監察意料之外的變更
   - <strong>動態工具監察</strong>: 監察執行階段行為，並針對意料之外的執行模式設定警示
   - <strong>核准工作流程</strong>: 工具修改及功能變更必須取得使用者明確核准

## 4. <strong>存取控制與權限</strong>

**最低權限原則:**
   - 只向 MCP 伺服器授予預期功能所需的最低權限
   - 實作以角色為基礎的存取控制 (RBAC) 並設定細緻的權限
   - 定期審查權限，並持續監察權限提升情況

**執行階段權限控制:**
   - 套用資源限制，以防止資源耗盡攻擊
   - 對工具執行環境使用容器隔離  
   - 在標準化路徑並解析符號連結後，限制檔案系統存取；
     明確的路徑引數和資源 URI 不會授予權限
   - 為管理功能實作即時存取

## 5. <strong>內容安全與監察</strong>

**內容安全實作:**
   - **整合 Azure Content Safety**: 使用 Azure Content Safety 偵測有害內容、越獄嘗試及違反政策的情況
   - <strong>行為分析</strong>: 實作執行階段行為監察，以偵測 MCP 伺服器及工具執行中的異常
   - <strong>全面記錄</strong>: 記錄所有驗證嘗試、工具呼叫及安全事件，並使用安全且防篡改的儲存方式

**持續監察:**
   - 針對可疑模式及未經授權的存取嘗試即時發出警示  
   - 整合 SIEM 系統，以集中管理安全事件
   - 定期對 MCP 實作進行安全審核及滲透測試

## 6. <strong>供應鏈安全</strong>

**元件驗證:**
   - <strong>依賴項掃描</strong>: 對所有軟件依賴項及 AI 元件使用自動化漏洞掃描
   - <strong>來源驗證</strong>: 驗證模型、資料來源及外部服務的來源、授權和完整性
   - <strong>已簽署套件</strong>: 使用經密碼學簽署的套件，並在部署前驗證簽章

**安全開發管道:**
   - **GitHub Advanced Security**: 實作密碼掃描、依賴項分析及 CodeQL 靜態分析
   - **CI/CD 安全**: 在自動化部署管道中整合安全驗證
   - <strong>成品完整性</strong>: 對已部署的成品及設定實作密碼學驗證

## 7. **OAuth 安全與混淆代理防範**

**OAuth 2.1 實作:**

- **PKCE**: 使用授權碼流程，並採用 **S256**
- <strong>用戶端註冊</strong>: 優先使用 Client ID Metadata Documents 或
  預先註冊；僅在相容性需要時，才將已棄用的 Dynamic Client Registration 作為
  後備方案
- <strong>明確同意</strong>: 使用靜態第三方用戶端 ID 的 MCP 代理必須
  在轉送授權前，取得每個 MCP 用戶端的同意
- **重新導向 URI 驗證**: 要求重新導向 URI 和用戶端 ID 完全相符
- <strong>回應簽發者</strong>: 將已提供的 RFC 9207 `iss` 與
  重新導向前記錄並驗證的簽發者完全比對，即使未宣告支援亦然。
  如果已宣告支援，則在交換授權碼前拒絕缺少的 `iss` 欄位
- **CIMD 及探索 SSRF**: 驗證中繼資料身分及重新導向 URI。
  限制對外連線、已解析的 IP、重新導向、DNS 變更、回應大小及
  逾時；不要假設 HTTPS URL 一定可安全擷取

### 舊版備註

[Roots、Sampling、Logging 及 DCR 在此版本中已棄用，](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
但並未移除。優先使用受限制環境中的明確路徑引數、
直接呼叫提供者 API、stderr/OpenTelemetry，以及 CIMD 或預先註冊。
如果保留協定記錄，請在 `io.modelcontextprotocol/logLevel` 中設定
每個請求的 `_meta`；不要使用持續生效的記錄層級設定。

**代理安全:**

- 防止透過利用靜態用戶端 ID 繞過授權
- 為第三方 API 存取實作適當的同意工作流程
- 監察授權碼遭竊及未經授權的 API 存取

## 8. <strong>事故應變與復原</strong>

**快速應變能力:**
   - <strong>自動化應變</strong>: 實作自動化系統，以輪換認證並遏止威脅
   - <strong>復原程序</strong>: 能夠迅速還原至已知良好的設定和元件
   - <strong>鑑證能力</strong>: 為事故調查提供詳細的審核追蹤記錄及日誌

**溝通與協調:**
   - 清晰的安全事故升級處理程序
   - 與機構的事故應變團隊整合
   - 定期進行安全事故模擬及桌上演習

## 9. <strong>合規與管治</strong>

**法規遵循:**
   - 確保 MCP 實作符合行業特定要求 (GDPR、HIPAA、SOC 2)
   - 為 AI 資料處理實作資料分類及私隱控制
   - 維護完整文件，以供合規審核

**變更管理:**
   - 對所有 MCP 系統修改進行正式的安全審查
   - 為設定變更實施版本控制及核准工作流程
   - 定期進行合規評估及差距分析

## 10. <strong>進階安全控制</strong>

**零信任架構:**
   - **絕不信任，持續驗證**: 持續驗證使用者、裝置及連線
   - <strong>微分段</strong>: 隔離個別 MCP 元件的細緻網絡控制
   - <strong>條件式存取</strong>: 根據目前情境及行為調整的風險式存取控制

**執行階段應用程式防護:**
   - **執行階段應用程式自我防護 (RASP)**: 部署 RASP 技術，以即時偵測威脅
   - <strong>應用程式效能監察</strong>: 監察可能表示受到攻擊的效能異常
   - <strong>動態安全政策</strong>: 實作可根據目前威脅形勢調整的安全政策

## 11. **Microsoft 安全生態系統整合**

**全面的 Microsoft 安全:**
   - **Microsoft Defender for Cloud**: 為 MCP 工作負載管理雲端安全態勢
   - **Azure Sentinel**: 雲端原生 SIEM 和 SOAR 功能，用於進階威脅偵測
   - **Microsoft Purview**: 為 AI 工作流程及資料來源提供資料管治和合規功能

**身分識別與存取管理:**
   - **Microsoft Entra ID**: 具備條件式存取政策的企業身分識別管理
   - **特權身分管理 (PIM)**: 為管理功能提供即時存取及核准工作流程
   - <strong>身分識別保護</strong>: 風險式條件式存取及自動化威脅應變

## 12. <strong>持續演進安全</strong>

**掌握最新資訊:**
   - <strong>規格監察</strong>: 定期檢視 MCP 規格更新及安全指引變更
   - <strong>威脅情報</strong>: 整合 AI 專屬威脅情報來源及入侵指標
   - <strong>參與安全社群</strong>: 積極參與 MCP 安全社群及漏洞披露計劃

**適應性安全:**
   - <strong>機器學習安全</strong>: 使用以 ML 為基礎的異常偵測，以識別新型攻擊模式
   - <strong>預測性安全分析</strong>: 實作預測模型，以主動識別威脅
   - <strong>安全自動化</strong>: 根據威脅情報及規格變更自動更新安全政策

---

## <strong>關鍵安全資源</strong>

### **MCP 官方文件**
- [MCP 規格 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP 安全最佳實踐](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP 授權規範](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP 安全資源**
- [OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/) - 全面的 OWASP MCP Top 10，並提供 Azure 實作指引
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - OWASP 官方列出的 MCP 安全風險
- [MCP 安全峰會工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/) - MCP on Azure 的實作安全培訓

### **Microsoft 安全解決方案**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Microsoft Entra ID 安全性](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### <strong>安全標準</strong>
- [OAuth 2.0 安全最佳實踐 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP 大型語言模型 Top 10](https://genai.owasp.org/)
- [NIST AI 風險管理框架](https://www.nist.gov/itl/ai-risk-management-framework)

### <strong>實作指南</strong>
- [Azure API Management MCP 驗證閘道](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID 與 MCP 伺服器](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **安全提示:** MCP 安全實踐發展迅速。請務必核實
> 現行的 [MCP 規範](https://modelcontextprotocol.io/specification/2026-07-28/)
> 以及 [官方安全文件](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> 再進行實作。

## 重點

權杖驗證、存取決策、狀態擁有權檢查及內容
檢查各自保護不同的邊界，彼此不能取代。

## 下一步

- 上一頁： [安全快速參考](./mcp-best-practices.md)
- 可選的下一步： [MCP 安全控制](./mcp-security-controls.md)
- 返回： [安全模組概覽](./README.md)
- 繼續核心學習路線： [簡單驗證](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->