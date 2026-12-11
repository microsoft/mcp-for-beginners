# MCP 安全最佳實踐

本課程以 [MCP 規格 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**程度:** 中級至進階參考資料。 **預計時間:** 30 分鐘，
不包括設定時間。

**先備知識:** 請先完成 [安全課程](./README.md) 。
**JWT** 是一種承載聲明的權杖格式；其受眾欄位指明預定的
服務，而其範圍欄位列明允許的操作。
[進階術語](./README.md#terms-for-the-advanced-references) 會說明 MRTR、
PKCE 及用戶端註冊。

## 學習目標

閱讀本參考資料後，你將能夠：

- 區分權杖驗證、狀態擁有權及工具內容檢查。
- 選擇適用於伺服器審查的安全檢查清單部分。

## 選擇審查路徑

從權杖安全、狀態控制代碼、AI 專屬威脅及權限
(部分 1–4)開始。第 5–12 部分涵蓋可選的營運及企業
實踐。對於每項控制措施，請找出負責執行的元件，以及你會檢查的
證據；單靠檢查清單並不能保障伺服器安全。

**檢查:** 如果呼叫方提供了適用於另一部伺服器的有效權杖，這部伺服器
應否接受？不應。權杖必須為這部伺服器而簽發，並符合其
授權要求，包括任何必要範圍。

> **重要:** 本文反映
> [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> 及官方
> [MCP 安全最佳實踐](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

請遵循 [授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
及 [最新的請求模型檢查清單](./README.md#secure-the-current-request-model).
使用 [可執行的授權範例](./samples/cimd-dcr-auth/README.md) 來
練習逐個請求驗證 JWT 及設定各操作專屬的範圍。

## 現行通訊協定界線

MCP `2026-07-28` 是無狀態的：沒有 `initialize`、通訊協定工作階段標頭或
獨立 GET 串流。使用 `server/discover` 探索功能，並在每個請求中傳送
保留的 `_meta` 欄位。透過 HTTP 傳輸時，請在
中反映版本、 `MCP-Protocol-Version`, `Mcp-Method`方法及命名操作，並傳送
`Mcp-Name`。驗證 `Host` 以及存在的 `Origin`.

。結果帶有 `resultType`；請將依賴呼叫方的快取提示保密，並
重新授權快取讀取。額外輸入使用 MRTR，而非由伺服器獨立發起的
請求。將受完整性保護的 `requestState` 繫結至
呼叫方、原始操作及到期時間；重新授權重試，並在必要時強制
只能使用一次。

## 🏔️ 實作安全培訓

如要獲取實際實作經驗，我們建議參加 **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** ——這是一場全面的 Azure MCP 伺服器安全導覽工作坊。工作坊透過「易受攻擊 → 利用漏洞 → 修正 → 驗證」的方法，涵蓋所有 OWASP MCP Top 10 風險。

本文所有實踐均符合 **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** 所述的 Azure 專屬實作指引。

## MCP 實作的基本安全實踐

Model Context Protocol 帶來獨特的安全挑戰，範圍超越
傳統軟件安全。這些實踐涵蓋基本要求及 MCP 專屬威脅，包括提示
注入、工具
投毒、狀態控制代碼劫持、混淆代理問題及權杖
直通漏洞。

### <strong>強制安全要求</strong> 

**MCP 規格的關鍵要求:**

> <strong>不得</strong>: MCP 伺服器 <strong>不得</strong> 接受任何並非明確為該 MCP 伺服器簽發的權杖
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
   - <strong>嚴謹的授權審查</strong>: 全面審核 MCP 伺服器的授權邏輯，確保只有預期的使用者和用戶端能存取資源
   - <strong>外部身分識別提供者整合</strong>: 使用 Microsoft Entra ID 等成熟的身分識別提供者，而非自行實作驗證
   - <strong>權杖受眾驗證</strong>: 務必驗證權杖是否明確為你的 MCP 伺服器簽發——絕不接受上游權杖
   - <strong>妥善管理權杖生命週期</strong>: 實作安全的權杖輪替及到期政策，並防止權杖重播攻擊
   - <strong>資源探索</strong>: 發佈 RFC 9728 中繼資料及 `resource_metadata`
     質詢；在授權及權杖請求中加入 RFC 8707 `resource` 。
   - <strong>簽發者繫結</strong>: 以簽發者為索引儲存註冊資料及權杖，並
     使用新選取的授權伺服器重新註冊

**受保護的權杖儲存:**
   - 使用 Azure Key Vault 或同類安全憑證儲存服務存放所有密碼
   - 對靜態及傳輸中的權杖進行加密
   - 定期輪替憑證，並監察未經授權的存取

## 2. <strong>狀態控制代碼與傳輸安全</strong>

**安全的應用程式狀態實踐:**

- <strong>不透明狀態控制代碼</strong>: 使用安全、非確定性的控制代碼來管理跨請求的
   應用程式狀態
- <strong>繫結至個別使用者</strong>: 在伺服器端將控制代碼繫結至已驗證的
   主體，並拒絕跨使用者重用
- <strong>生命週期管理</strong>: 讓控制代碼到期及失效，以縮短漏洞的
   暴露時間
- <strong>逐個請求授權</strong>: 絕不可將狀態控制代碼視為驗證；
   每個提供狀態控制代碼的請求都必須獲得授權

**傳輸層安全:**

- 正式環境中的遠端 HTTP 傳輸必須使用 HTTPS
- 本機 stdio 伺服器應使用程序隔離及環境憑證
- 設定現代 TLS，並妥善輪替及驗證憑證

## 3. **AI 專屬威脅防護** 🤖

**提示注入防禦:**
   - **Microsoft Prompt Shields**: 部署 AI Prompt Shields，以進階偵測及篩除惡意指令
   - <strong>輸入驗證</strong>: 驗證引數並執行授權；單靠輸入驗證並不能防止所有提示注入或混淆代理攻擊
   - <strong>內容界線</strong>: 將工具輸出、資源文字及中繼資料視為
     不受信任的資料。分隔符及分類器並非授權控制措施

**防止工具投毒:**
   - <strong>工具中繼資料驗證</strong>: 對工具定義實作完整性檢查，並監察意料之外的變更
   - <strong>動態工具監察</strong>: 監察執行階段行為，並為意料之外的執行模式設定警示
   - <strong>核准工作流程</strong>: 工具修改及功能變更必須取得明確的使用者核准

## 4. <strong>存取控制與權限</strong>

**最低權限原則:**
   - 只授予 MCP 伺服器實現預期功能所需的最低權限
   - 實作角色型存取控制 (RBAC) 並採用細緻權限設定
   - 定期檢查權限，並持續監察權限提升情況

**執行階段權限控制:**
   - 套用資源限制，以防止資源耗盡攻擊
   - 使用容器隔離工具執行環境  
   - 在路徑標準化及符號連結解析後，限制檔案系統存取；
     明確的路徑引數及資源 URI 並不會授予權限
   - 為管理功能實作即時存取控制

## 5. <strong>內容安全與監察</strong>

**內容安全實作:**
   - **Azure Content Safety 整合**: 使用 Azure Content Safety 偵測有害內容、越獄嘗試及政策違規
   - <strong>行為分析</strong>: 實作執行階段行為監察，以偵測 MCP 伺服器及工具執行時的異常
   - <strong>全面記錄</strong>: 記錄所有驗證嘗試、工具調用及安全事件，並使用安全且防竄改的儲存方式

**持續監察:**
   - 即時就可疑模式及未經授權的存取嘗試發出警示  
   - 與 SIEM 系統整合，以集中管理安全事件
   - 定期對 MCP 實作進行安全審核及滲透測試

## 6. <strong>供應鏈安全</strong>

**元件驗證:**
   - <strong>依賴項掃描</strong>: 使用自動化漏洞掃描，檢查所有軟件依賴項及 AI 元件
   - <strong>來源驗證</strong>: 驗證模型、資料來源及外部服務的來源、授權條款及完整性
   - <strong>已簽署套件</strong>: 使用經密碼學簽署的套件，並在部署前驗證簽章

**安全開發管道:**
   - **GitHub Advanced Security**: 實作密碼掃描、依賴項分析及 CodeQL 靜態分析
   - **CI/CD 安全**: 在自動化部署管道中全面整合安全驗證
   - <strong>成品完整性</strong>: 對已部署的成品及設定實作密碼學驗證

## 7. **OAuth 安全與混淆代理防範**

**OAuth 2.1 實作:**

- **PKCE**: 使用帶有 **S256**
- <strong>的授權碼流程</strong>: 用戶端註冊
  優先使用 Client ID Metadata Documents 或預先註冊；僅在需要相容性時，才將已棄用的動態用戶端註冊
  作為後備方案
- <strong>明確同意</strong>: 使用靜態第三方用戶端 ID 的 MCP 代理必須
  在轉送授權前，取得每個 MCP 用戶端的同意
- **重新導向 URI 驗證**: 必須精確核對重新導向 URI 及用戶端 ID
- <strong>回應簽發者</strong>: 若存在 RFC 9207 `iss` ，請將其與
  重新導向前記錄的已驗證簽發者精確比對，即使未宣告支援亦然。
  若已宣告支援， `iss` 缺失時，必須在交換授權碼前拒絕請求
- **CIMD 與探索 SSRF**: 驗證中繼資料身分及重新導向 URI。
  限制對外連線、解析後的 IP、重新導向、DNS 變更、回應大小及
  逾時；不要假設 HTTPS URL 可安全擷取

### 舊版備註

[Roots、Sampling、Logging 及 DCR 在本版本中已棄用](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
但並未移除。建議使用受限環境中的明確路徑引數、
直接呼叫提供者 API、stderr/OpenTelemetry，以及 CIMD 或預先註冊。
如果保留通訊協定記錄，請在 `io.modelcontextprotocol/logLevel` 每個請求的
中設定 `_meta`；不要使用持續生效的記錄層級設定。

**代理安全:**

- 防止透過利用靜態用戶端 ID 繞過授權
- 為第三方 API 存取實作妥善的同意工作流程
- 監察授權碼遭竊及未經授權 API 存取的情況

## 8. <strong>事故回應與復原</strong>

**快速回應能力:**
   - <strong>自動化回應</strong>: 實作自動化系統，以輪替憑證及控制威脅
   - <strong>復原程序</strong>: 能夠迅速還原至已知安全的設定及元件
   - <strong>鑑證能力</strong>: 提供詳細的稽核追蹤及記錄，以調查事故

**通訊與協調:**
   - 制定清晰的安全事故升級程序
   - 與機構的事故回應團隊整合
   - 定期進行安全事故模擬及桌上演習

## 9. <strong>合規與管治</strong>

**法規合規:**
   - 確保 MCP 實作符合業界特定要求 (GDPR、HIPAA、SOC 2)
   - 為 AI 資料處理實作資料分類及私隱控制
   - 保留全面文件，以供合規審核

**變更管理:**
   - 對所有 MCP 系統修改進行正式安全審查
   - 對設定變更實施版本控制及核准工作流程
   - 定期進行合規評估及差距分析

## 10. <strong>進階安全控制</strong>

**零信任架構:**
   - **永不信任，時刻驗證**: 持續驗證使用者、裝置及連線
   - <strong>微分段</strong>: 以精細的網絡控制隔離個別 MCP 元件
   - <strong>條件式存取</strong>: 根據當前情境及行為調整的風險型存取控制

**執行階段應用程式防護:**
   - **執行階段應用程式自我保護 (RASP)**: 部署 RASP 技術，以即時偵測威脅
   - <strong>應用程式效能監察</strong>: 監察可能表示遭受攻擊的效能異常
   - <strong>動態安全政策</strong>: 實作可根據當前威脅環境調整的安全政策

## 11. **Microsoft 安全生態系統整合**

**全面的 Microsoft 安全方案:**
   - **Microsoft Defender for Cloud**: 為 MCP 工作負載管理雲端安全狀態
   - **Azure Sentinel**: 提供雲端原生 SIEM 及 SOAR 功能，以進階偵測威脅
   - **Microsoft Purview**: 為 AI 工作流程及資料來源提供資料管治與合規功能

**身分識別與存取管理:**
   - **Microsoft Entra ID**: 配備條件式存取政策的企業身分識別管理
   - **特權身分管理 (PIM)**: 為管理功能提供即時存取及核准工作流程
   - <strong>身分識別保護</strong>: 風險型條件式存取及自動化威脅回應

## 12. <strong>持續演進安全防護</strong>

**掌握最新資訊:**
   - <strong>規格監察</strong>: 定期檢視 MCP 規格更新及安全指引變更
   - <strong>威脅情報</strong>: 整合 AI 專屬威脅情報來源及入侵指標
   - <strong>參與安全社群</strong>: 積極參與 MCP 安全社群及漏洞披露計劃

**自適應安全:**
   - <strong>機器學習安全</strong>: 使用機器學習異常偵測識別新型攻擊模式
   - <strong>預測性安全分析</strong>: 實作預測模型，以主動識別威脅
   - <strong>安全自動化</strong>: 根據威脅情報及規格變更，自動更新安全政策

---

## <strong>重要安全資源</strong>

### **MCP 官方文件**
- [MCP 規格 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP 安全最佳實踐](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP 授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP 安全資源**
- [OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/) - 涵蓋全面的 OWASP MCP 十大風險及 Azure 實作
- [OWASP MCP 十大風險](https://owasp.org/www-project-mcp-top-10/) - OWASP 官方 MCP 安全風險
- [MCP 安全峰會工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/) - Azure 上 MCP 的實作安全培訓

### **Microsoft 安全解決方案**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Microsoft Entra ID 安全性](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### <strong>安全標準</strong>
- [OAuth 2.0 安全最佳實踐 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP 大型語言模型十大風險](https://genai.owasp.org/)
- [NIST AI 風險管理框架](https://www.nist.gov/itl/ai-risk-management-framework)

### <strong>實作指南</strong>
- [Azure API Management MCP 驗證閘道](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID 與 MCP 伺服器](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **安全提示:** MCP 安全實踐發展迅速。請務必核實
> 是否符合現行的 [MCP 規格](https://modelcontextprotocol.io/specification/2026-07-28/)
> 以及 [官方安全文件](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> 再進行實作。

## 重點摘要

Token 驗證、存取決策、狀態擁有權檢查及內容
檢查各自保護不同的界線，彼此不能取代。

## 下一步

- 上一頁： [安全速查參考](./mcp-best-practices.md)
- 可選的下一步： [MCP 安全控制措施](./mcp-security-controls.md)
- 返回： [安全模組概覽](./README.md)
- 繼續核心學習路徑： [簡單驗證](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->