# MCP 安全最佳實務

本課程以 [MCP 規格 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**程度:** 中級至進階參考資料。 **預計時間:** 30 分鐘，
不包括設定時間。

**先決條件:** 請先完成 [安全課程](./README.md) 。
**JWT** 是一種承載聲明的權杖格式；其受眾欄位會指明預期的
服務，而其範圍則會列明允許的操作。
[進階詞彙](./README.md#terms-for-the-advanced-references) 會解釋 MRTR、
PKCE 及用戶端註冊。

## 學習目標

閱讀本參考資料後，你將能夠：

- 區分權杖驗證、狀態擁有權及工具內容檢查。
- 選擇適用於伺服器審查的安全檢查清單章節。

## 選擇審查路徑

從權杖安全、狀態控制代碼、AI 專屬威脅及權限
(章節 1–4)開始。章節 5–12 涵蓋可選的營運及企業
實務。對於每項控制措施，請找出負責執行的元件，以及你會檢查的
證據；單靠檢查清單並不能保障伺服器安全。

**檢查:** 如果呼叫端出示了適用於另一部伺服器的有效權杖，這部伺服器應否
接受？不應。權杖必須為這部伺服器簽發，並符合其
授權要求，包括任何必要的範圍。

> **重要:** 本文件反映
> [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> 及官方的
> [MCP 安全最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

請遵循 [授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
及 [現行要求模型檢查清單](./README.md#secure-the-current-request-model).
使用 [可執行的授權範例](./samples/cimd-dcr-auth/README.md) 來
練習逐個請求驗證 JWT 及設定操作專屬範圍。

## 現行協定界線

MCP `2026-07-28` 是無狀態的：沒有 `initialize`、協定工作階段標頭或
獨立 GET 串流。使用 `server/discover` 探索功能，並在每個請求中傳送
保留的 `_meta` 欄位。使用 HTTP 時，請在
中重現版本、 `MCP-Protocol-Version`, `Mcp-Method`方法及具名操作，並使用
`Mcp-Name`。驗證 `Host` 及任何已提供的 `Origin`.

結果會附帶 `resultType`；請將依賴呼叫端的快取提示保密，並
重新授權快取讀取。其他輸入使用 MRTR，而非伺服器獨立發起的請求。將具備完整性保護的
與 `requestState` 呼叫端、原始操作及到期時間綁定；重新授權重試，並在有需要時執行
單次使用限制。
。

## 🏔️ 實戰安全培訓

如要累積實際實作經驗，我們建議參加 **[MCP 安全峰會工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/)** ——在 Azure 上保障 MCP 伺服器安全的全面導引課程。工作坊會透過「有漏洞 → 利用漏洞 → 修正 → 驗證」方法，涵蓋 OWASP MCP Top 10 的所有風險。

本文件中的所有實務均符合 **[OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/)** ，當中提供 Azure 專屬的實作指引。

## MCP 實作的基本安全實務

Model Context Protocol 帶來獨特的安全挑戰，範圍
超越傳統軟件安全。這些實務涵蓋基礎
要求及 MCP 專屬威脅，包括提示注入、工具
投毒、狀態控制代碼劫持、混淆代理問題，以及權杖
直通漏洞。

### <strong>強制安全要求</strong> 

**MCP 規格中的關鍵要求:**

> <strong>不得</strong>: MCP 伺服器 <strong>不得</strong> 接受任何並非明確為該 MCP 伺服器簽發的權杖
> 
> <strong>必須</strong>: 實作授權功能的 MCP 伺服器 <strong>必須</strong> 驗證所有傳入請求
>  
> <strong>不得</strong>: MCP 伺服器 <strong>不得</strong> 將持有狀態控制代碼視為已通過驗證
>
> <strong>必須</strong>: 使用靜態第三方用戶端 ID 的 MCP 代理伺服器 <strong>必須</strong>
> 在轉送授權之前取得每個 MCP 用戶端的同意

---

## 1. <strong>權杖安全與驗證</strong>

**驗證與授權控制:**
   - <strong>嚴謹的授權審查</strong>: 全面審查 MCP 伺服器的授權邏輯，確保只有預期的使用者及用戶端能存取資源
   - <strong>外部身分識別提供者整合</strong>: 使用 Microsoft Entra ID 等成熟的身分識別提供者，而非自行實作自訂驗證
   - <strong>權杖受眾驗證</strong>: 務必驗證權杖是否明確為你的 MCP 伺服器簽發——絕不接受上游權杖
   - <strong>妥善管理權杖生命週期</strong>: 實作安全的權杖輪替及到期政策，並防止權杖重播攻擊
   - <strong>資源探索</strong>: 發布 RFC 9728 中繼資料及 `resource_metadata`
     挑戰；在授權及權杖請求中加入 RFC 8707 `resource` 。
   - <strong>簽發者綁定</strong>: 按簽發者儲存註冊資料及權杖，並
     使用新選取的授權伺服器重新註冊

**受保護的權杖儲存:**
   - 所有密碼資料均使用 Azure Key Vault 或類似的安全憑證儲存服務
   - 對靜態及傳輸中的權杖進行加密
   - 定期輪替憑證，並監察未經授權的存取

## 2. <strong>狀態控制代碼與傳輸安全</strong>

**安全的應用程式狀態實務:**

- <strong>不透明狀態控制代碼</strong>: 為跨請求的應用程式狀態使用安全、非確定性的控制代碼
   。
- <strong>綁定至特定使用者</strong>: 在伺服器端將控制代碼綁定至已驗證的
   主體，並拒絕跨使用者重用
- <strong>生命週期管理</strong>: 讓控制代碼到期及失效，以縮短漏洞可被利用的
   時間範圍
- <strong>逐個請求授權</strong>: 切勿將狀態控制代碼視為驗證；
   每次有請求出示控制代碼時，都要進行授權

**傳輸層安全:**

- 在正式環境中，遠端 HTTP 傳輸必須使用 HTTPS
- 本機 stdio 伺服器應使用程序隔離及環境憑證
- 設定現代 TLS，並妥善輪替及驗證憑證

## 3. **AI 專屬威脅防護** 🤖

**提示注入防禦:**
   - **Microsoft Prompt Shields**: 部署 AI Prompt Shields，以進階方式偵測及過濾惡意指令
   - <strong>輸入驗證</strong>: 驗證引數並執行授權；單靠輸入驗證無法防止所有提示注入或混淆代理攻擊
   - <strong>內容界線</strong>: 將工具輸出、資源文字及中繼資料視為
     不可信資料。分隔符及分類器並非授權控制措施

**防止工具投毒:**
   - <strong>工具中繼資料驗證</strong>: 為工具定義實作完整性檢查，並監察意外變更
   - <strong>動態工具監察</strong>: 監察執行階段行為，並為意外的執行模式設定警示
   - <strong>核准工作流程</strong>: 工具修改及功能變更必須取得使用者明確核准

## 4. <strong>存取控制與權限</strong>

**最小權限原則:**
   - 只向 MCP 伺服器授予實現預期功能所需的最低權限
   - 實作以角色為基礎的存取控制 (RBAC) 並設定細緻權限
   - 定期審查權限，並持續監察權限提升

**執行階段權限控制:**
   - 設定資源限制，防止資源耗盡攻擊
   - 使用容器隔離工具執行環境  
   - 在路徑標準化及解析符號連結後，限制檔案系統存取；
     明確的路徑引數及資源 URI 並不會授予權限
   - 為管理功能實作即時存取

## 5. <strong>內容安全與監察</strong>

**內容安全實作:**
   - **Azure Content Safety 整合**: 使用 Azure Content Safety 偵測有害內容、越獄嘗試及違反政策的情況
   - <strong>行為分析</strong>: 實作執行階段行為監察，以偵測 MCP 伺服器及工具執行中的異常
   - <strong>全面記錄</strong>: 記錄所有驗證嘗試、工具呼叫及安全事件，並使用安全、防竄改的儲存方式

**持續監察:**
   - 即時警示可疑模式及未經授權的存取嘗試  
   - 整合 SIEM 系統，以集中管理安全事件
   - 定期對 MCP 實作進行安全審計及滲透測試

## 6. <strong>供應鏈安全</strong>

**元件驗證:**
   - <strong>相依項目掃描</strong>: 對所有軟件相依項目及 AI 元件使用自動化漏洞掃描
   - <strong>來源驗證</strong>: 驗證模型、資料來源及外部服務的來源、授權及完整性
   - <strong>已簽署套件</strong>: 使用經密碼學簽署的套件，並在部署前驗證簽署

**安全開發管道:**
   - **GitHub Advanced Security**: 實作密碼掃描、相依項目分析及 CodeQL 靜態分析
   - **CI/CD 安全**: 在自動化部署管道中整合安全驗證
   - <strong>成品完整性</strong>: 對已部署的成品及設定實作密碼學驗證

## 7. **OAuth 安全與混淆代理防範**

**OAuth 2.1 實作:**

- **PKCE**: 使用授權碼流程，並採用 **S256**
- <strong>用戶端註冊</strong>: 優先使用 Client ID Metadata Documents 或
  預先註冊；只在相容性需要時，才使用已棄用的動態用戶端註冊作為
  後備方案
- <strong>明確同意</strong>: 使用靜態第三方用戶端 ID 的 MCP 代理必須
  在轉送授權之前取得每個 MCP 用戶端的同意
- **重新導向 URI 驗證**: 必須精確核對重新導向 URI 及用戶端 ID
- <strong>回應簽發者</strong>: 如有提供 RFC 9207 `iss` ，請將其與
  重新導向前記錄並驗證的簽發者精確比較，即使未有宣告亦然。
  如果已宣告支援，就必須在交換授權碼前拒絕缺少的 `iss` 。
- **CIMD 及探索 SSRF**: 驗證中繼資料身分及重新導向 URI。
  限制對外連線、解析後的 IP、重新導向、DNS 變更、回應大小及
  逾時；不要假設 HTTPS URL 一定可安全擷取

### 舊版備註

[Roots、Sampling、Logging 及 DCR 已棄用](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
但未從此修訂版本移除。優先使用受限制環境中的明確路徑引數、
直接提供者 API、stderr/OpenTelemetry，以及 CIMD 或預先註冊。
如果保留協定記錄，請在每個請求的 `io.modelcontextprotocol/logLevel` 中設定
；不要使用持續生效的記錄層級設定。 `_meta`。

**代理安全:**

- 防止透過濫用靜態用戶端 ID 繞過授權
- 為第三方 API 存取實作適當的同意工作流程
- 監察授權碼被盜及未經授權 API 存取的情況

## 8. <strong>事件回應與復原</strong>

**快速回應能力:**
   - <strong>自動化回應</strong>: 實作自動化系統，以輪替憑證及遏止威脅
   - <strong>回復程序</strong>: 能夠迅速還原至已知安全的設定及元件
   - <strong>鑑證能力</strong>: 提供詳細的審計追蹤及記錄，以調查事件

**通訊與協調:**
   - 制定清晰的安全事件升級程序
   - 與機構的事件回應團隊整合
   - 定期進行安全事件模擬及桌上演習

## 9. <strong>合規與管治</strong>

**法規合規:**
   - 確保 MCP 實作符合行業專屬要求 (GDPR、HIPAA、SOC 2)
   - 為 AI 資料處理實作資料分類及私隱控制
   - 保存全面文件，以供合規審計

**變更管理:**
   - 對所有 MCP 系統修改進行正式安全審查
   - 對設定變更採用版本控制及核准工作流程
   - 定期進行合規評估及差距分析

## 10. <strong>進階安全控制</strong>

**零信任架構:**
   - **永不信任，始終驗證**: 持續驗證使用者、裝置及連線
   - <strong>微分段</strong>: 使用細緻的網絡控制隔離個別 MCP 元件
   - <strong>條件式存取</strong>: 根據目前情境及行為調整的風險式存取控制

**執行階段應用程式防護:**
   - **執行階段應用程式自我保護 (RASP)**: 部署 RASP 技術，以即時偵測威脅
   - <strong>應用程式效能監察</strong>: 監察可能代表攻擊的效能異常
   - <strong>動態安全政策</strong>: 實作會根據目前威脅形勢調整的安全政策

## 11. **Microsoft 安全生態系統整合**

**全面的 Microsoft 安全方案:**
   - **Microsoft Defender for Cloud**: 為 MCP 工作負載提供雲端安全狀態管理
   - **Azure Sentinel**: 提供雲端原生 SIEM 及 SOAR 功能，以進階偵測威脅
   - **Microsoft Purview**: 為 AI 工作流程及資料來源提供資料管治與合規功能

**身分識別與存取管理:**
   - **Microsoft Entra ID**: 提供具條件式存取政策的企業身分識別管理
   - **特權身分管理 (PIM)**: 為管理功能提供即時存取及核准工作流程
   - <strong>身分識別保護</strong>: 風險式條件式存取及自動化威脅回應

## 12. <strong>持續演進安全措施</strong>

**掌握最新資訊:**
   - <strong>規格監察</strong>: 定期檢視 MCP 規格更新及安全指引變更
   - <strong>威脅情報</strong>: 整合 AI 專屬威脅資訊來源及入侵指標
   - <strong>參與安全社群</strong>: 積極參與 MCP 安全社群及漏洞披露計劃

**適應式安全:**
   - <strong>機器學習安全</strong>: 使用以 ML 為基礎的異常偵測，識別新型攻擊模式
   - <strong>預測式安全分析</strong>: 實作預測模型，以主動識別威脅
   - <strong>安全自動化</strong>: 根據威脅情報及規格變更，自動更新安全政策

---

## <strong>關鍵安全資源</strong>

### **MCP 官方文件**
- [MCP 規格 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP 安全最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP 授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP 安全資源**
- [OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/) - 全面的 OWASP MCP 十大風險及 Azure 實作指引
- [OWASP MCP 十大風險](https://owasp.org/www-project-mcp-top-10/) - OWASP 官方 MCP 安全風險
- [MCP 安全峰會工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/) - Azure 上 MCP 的實作安全培訓

### **Microsoft 安全方案**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure 內容安全](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Microsoft Entra ID 安全性](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub 進階安全性](https://github.com/security/advanced-security)

### <strong>安全標準</strong>
- [OAuth 2.0 安全最佳實務 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP 大型語言模型十大風險](https://genai.owasp.org/)
- [NIST AI 風險管理框架](https://www.nist.gov/itl/ai-risk-management-framework)

### <strong>實作指南</strong>
- [Azure API Management MCP 驗證閘道](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [搭配 MCP 伺服器使用 Microsoft Entra ID](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **安全提示:** MCP 安全實務變化迅速。請務必核實
> 是否符合現行 [MCP 規格](https://modelcontextprotocol.io/specification/2026-07-28/)
> 及 [官方安全文件](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> 再進行實作。

## 重點摘要

權杖驗證、存取決策、狀態擁有權檢查及內容
檢查可保護不同的界限，彼此不能取代。

## 下一步

- 上一頁： [安全快速參考](./mcp-best-practices.md)
- 可選的下一步： [MCP 安全控制措施](./mcp-security-controls.md)
- 返回： [安全模組概覽](./README.md)
- 繼續核心學習旅程： [簡單驗證](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->