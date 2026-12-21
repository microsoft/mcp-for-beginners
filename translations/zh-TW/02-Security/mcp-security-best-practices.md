# MCP 安全性最佳實務

本課程適用於 [MCP 規格 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**程度:** 中高階參考資料。 **預估時間:** 30 分鐘，
不含設定時間。

**先備條件:** 請先完成 [安全性課程](./README.md) 。
**JWT** 是一種承載聲明的權杖格式；其 audience（受眾）會指出預定的
服務，而其 scope（範圍）會指出允許的操作。
[進階術語](./README.md#terms-for-the-advanced-references) 說明 MRTR、
PKCE 和用戶端註冊。

## 學習目標

閱讀本參考資料後，您將能夠：

- 區分權杖驗證、狀態所有權和工具內容檢查。
- 判斷伺服器審查適用哪些安全檢查清單章節。

## 選擇審查路徑

從權杖安全性、狀態控制代碼、AI 專屬威脅和權限
(第 1–4 節)。第 5–12 節涵蓋選用的營運和企業
實務。針對每項控制措施，找出負責執行的元件，以及您要檢視的
證據；光有檢查清單並不能保障伺服器安全。

**檢查:** 如果呼叫端提供的權杖有效，但其對象是另一台伺服器，這台伺服器應該
接受它嗎？不應該。權杖必須是為這台伺服器核發，且符合其
授權要求，包括任何必要的範圍。

> **重要:** 本文件內容依據
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> 以及官方
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

請遵循 [授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
和 [最新的請求模型檢查清單](./README.md#secure-the-current-request-model).
請使用 [可執行的授權範例](./samples/cimd-dcr-auth/README.md) 來
練習逐一請求驗證 JWT，以及設定依操作區分的範圍。

## 目前的通訊協定界線

MCP `2026-07-28` 是無狀態的：沒有 `initialize`、通訊協定工作階段標頭或
獨立的 GET 串流。使用 `server/discover` 探索功能，並在每個請求中傳送
保留的 `_meta` 欄位。在 HTTP 上，請將版本、
方法和具名操作同步反映在 `MCP-Protocol-Version`, `Mcp-Method`中，並在
`Mcp-Name`中同步反映。驗證 `Host` 以及存在時的 `Origin`.

結果會附帶 `resultType`；請將依呼叫端而異的快取提示保密，並
重新授權快取讀取。其他輸入使用 MRTR，而非由伺服器獨立發起的
請求。將受完整性保護的 `requestState` 繫結至
呼叫端、原始操作和到期時間；重試時重新授權，並在必要時強制
只能使用一次。

## 🏔️ 實作型安全訓練

若要獲得實務上的實作經驗，我們建議參加 **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** ——這是一趟由專家引導、全面探索如何在 Azure 保護 MCP 伺服器安全的旅程。工作坊透過「弱點 → 利用 → 修復 → 驗證」的方法，涵蓋 OWASP MCP Top 10 的所有風險。

本文件中的所有實務均符合 **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** 以取得 Azure 專屬的實作指引。

## MCP 實作的基本安全實務

Model Context Protocol 帶來獨特的安全挑戰，其範圍
超越傳統軟體安全。這些實務涵蓋基本
要求及 MCP 專屬威脅，包括提示注入、工具
投毒、狀態控制代碼劫持、混淆代理問題，以及權杖
直通漏洞。

### <strong>強制性安全要求</strong> 

**MCP 規格中的關鍵要求:**

> <strong>不得</strong>: MCP 伺服器 <strong>不得</strong> 接受任何未明確核發給該 MCP 伺服器的權杖
> 
> <strong>必須</strong>: 實作授權的 MCP 伺服器 <strong>必須</strong> 驗證所有傳入請求
>  
> <strong>不得</strong>: MCP 伺服器 <strong>不得</strong> 將持有狀態控制代碼視為已通過驗證
>
> <strong>必須</strong>: 使用靜態第三方用戶端 ID 的 MCP Proxy 伺服器 <strong>必須</strong>
> 在轉送授權之前，取得每個 MCP 用戶端的同意

---

## 1. <strong>權杖安全性與驗證</strong>

**驗證與授權控制措施:**
   - <strong>嚴謹的授權審查</strong>: 全面稽核 MCP 伺服器授權邏輯，確保只有預期的使用者和用戶端能存取資源
   - <strong>外部身分識別提供者整合</strong>: 使用 Microsoft Entra ID 等成熟的身分識別提供者，而非自行實作自訂驗證
   - <strong>權杖受眾驗證</strong>: 務必驗證權杖是否明確核發給您的 MCP 伺服器——絕不接受上游權杖
   - <strong>妥善管理權杖生命週期</strong>: 實作安全的權杖輪替和到期政策，並防止權杖重播攻擊
   - <strong>資源探索</strong>: 發布 RFC 9728 中繼資料和 `resource_metadata`
     挑戰；在授權和權杖請求中納入 RFC 8707 `resource` 資訊
   - <strong>發行者繫結</strong>: 依發行者儲存註冊資料和權杖，並
     在選取新的授權伺服器時重新註冊

**受保護的權杖儲存:**
   - 所有密碼資料都使用 Azure Key Vault 或類似的安全憑證存放區
   - 對靜態和傳輸中的權杖進行加密
   - 定期輪替憑證，並監控未經授權的存取

## 2. <strong>狀態控制代碼與傳輸安全性</strong>

**安全的應用程式狀態實務:**

- <strong>不透明狀態控制代碼</strong>: 使用安全且非決定性的控制代碼來管理跨請求的
   應用程式狀態
- <strong>繫結至特定使用者</strong>: 在伺服器端將控制代碼繫結至已驗證的
   主體，並拒絕跨使用者重複使用
- <strong>生命週期管理</strong>: 讓控制代碼到期並撤銷，以縮短弱點暴露
   期間
- <strong>逐一請求授權</strong>: 絕不將狀態控制代碼視為驗證；
   每個帶有此控制代碼的請求都必須授權

**傳輸層安全性:**

- 在正式環境的遠端 HTTP 傳輸中，要求使用 HTTPS
- 本機 stdio 伺服器應使用處理程序隔離和環境憑證
- 設定現代 TLS，並妥善輪替及驗證憑證

## 3. **AI 專屬威脅防護** 🤖

**提示注入防禦:**
   - **Microsoft Prompt Shields**: 部署 AI Prompt Shields，以進階偵測並過濾惡意指令
   - <strong>輸入驗證</strong>: 驗證引數並強制執行授權；單靠輸入驗證無法防止所有提示注入或混淆代理攻擊
   - <strong>內容界線</strong>: 將工具輸出、資源文字和中繼資料視為
     不受信任的資料。分隔符和分類器不是授權控制措施

**防止工具投毒:**
   - <strong>工具中繼資料驗證</strong>: 對工具定義實作完整性檢查，並監控非預期變更
   - <strong>動態工具監控</strong>: 監控執行階段行為，並針對非預期的執行模式設定警示
   - <strong>核准工作流程</strong>: 工具修改和功能變更都必須取得使用者明確核准

## 4. <strong>存取控制與權限</strong>

**最低權限原則:**
   - 僅授予 MCP 伺服器實現預期功能所需的最低權限
   - 實作角色型存取控制 (RBAC) 並設定細緻的權限
   - 定期檢視權限，並持續監控權限提升

**執行階段權限控制:**
   - 套用資源限制，以防止資源耗盡攻擊
   - 對工具執行環境使用容器隔離  
   - 在路徑正規化並解析符號連結後，限制檔案系統存取；
     明確指定路徑引數和資源 URI 並不會授予權限
   - 對管理功能實作即時存取

## 5. <strong>內容安全與監控</strong>

**內容安全實作:**
   - **整合 Azure Content Safety**: 使用 Azure Content Safety 偵測有害內容、越獄嘗試和政策違規
   - <strong>行為分析</strong>: 實作執行階段行為監控，以偵測 MCP 伺服器和工具執行的異常
   - <strong>完整記錄</strong>: 記錄所有驗證嘗試、工具呼叫和安全事件，並使用安全且防竄改的儲存方式

**持續監控:**
   - 針對可疑模式和未經授權的存取嘗試發出即時警示  
   - 整合 SIEM 系統，以集中管理安全事件
   - 定期對 MCP 實作進行安全稽核和滲透測試

## 6. <strong>供應鏈安全</strong>

**元件驗證:**
   - <strong>相依性掃描</strong>: 使用自動化漏洞掃描，檢查所有軟體相依性和 AI 元件
   - <strong>來源驗證</strong>: 驗證模型、資料來源和外部服務的來源、授權和完整性
   - <strong>已簽署套件</strong>: 使用經過密碼學簽署的套件，並在部署前驗證簽章

**安全開發管線:**
   - **GitHub Advanced Security**: 實作機密掃描、相依性分析和 CodeQL 靜態分析
   - **CI/CD 安全性**: 在自動化部署管線中整合安全驗證
   - <strong>成品完整性</strong>: 對已部署的成品和設定實作密碼學驗證

## 7. **OAuth 安全性與混淆代理防範**

**OAuth 2.1 實作:**

- **PKCE**: 使用授權碼流程，並採用 **S256**
- <strong>用戶端註冊</strong>: 優先使用 Client ID Metadata Documents（用戶端 ID 中繼資料文件）或
  預先註冊；已棄用的 Dynamic Client Registration（動態用戶端註冊）僅作為
  相容性備援方案
- <strong>明確同意</strong>: 使用靜態第三方用戶端 ID 的 MCP Proxy 必須
  在轉送授權之前，取得每個 MCP 用戶端的同意
- **重新導向 URI 驗證**: 要求重新導向 URI 和用戶端 ID 完全相符
- <strong>回應發行者</strong>: 若存在 RFC 9207 `iss` ，請將其與
  重新導向前記錄並驗證過的發行者完全比對，即使未宣告支援亦同。
  若原先宣告支援，則在交換授權碼之前， `iss` 若缺少則拒絕
- **CIMD 與探索 SSRF**: 驗證中繼資料身分和重新導向 URI。
  限制對外連線、解析後的 IP、重新導向、DNS 變更、回應大小和
  逾時；不要假設 HTTPS URL 一定可以安全擷取

### 舊版備註

[Roots、Sampling、Logging 和 DCR 已棄用](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
但未從此版本移除。優先使用搭配隔離限制的明確路徑引數、
提供者直接 API、stderr/OpenTelemetry，以及 CIMD 或預先註冊。
若仍保留通訊協定記錄，請在 `io.modelcontextprotocol/logLevel` 每個請求的
中設定 `_meta`；不要使用持續生效的記錄層級設定。

**Proxy 安全性:**

- 防止透過利用靜態用戶端 ID 繞過授權
- 為第三方 API 存取實作適當的同意流程
- 監控授權碼遭竊和未經授權的 API 存取

## 8. <strong>事件回應與復原</strong>

**快速回應能力:**
   - <strong>自動化回應</strong>: 實作自動化系統，以輪替憑證並遏止威脅
   - <strong>復原程序</strong>: 能夠快速還原至已知良好的設定和元件
   - <strong>鑑識能力</strong>: 提供詳細的稽核軌跡和記錄，以調查事件

**溝通與協調:**
   - 制定清楚的安全事件升級處理程序
   - 與組織的事件回應團隊整合
   - 定期進行安全事件模擬和桌上演練

## 9. <strong>法規遵循與治理</strong>

**法規遵循:**
   - 確保 MCP 實作符合產業特定要求 (GDPR、HIPAA、SOC 2)
   - 為 AI 資料處理實作資料分類和隱私控制
   - 維護完整文件，以供法規遵循稽核

**變更管理:**
   - 對所有 MCP 系統修改採用正式的安全審查流程
   - 對設定變更採用版本控制和核准工作流程
   - 定期進行法規遵循評估和差距分析

## 10. <strong>進階安全控制措施</strong>

**零信任架構:**
   - **永不信任，始終驗證**: 持續驗證使用者、裝置和連線
   - <strong>微分段</strong>: 以細緻的網路控制隔離個別 MCP 元件
   - <strong>條件式存取</strong>: 依據目前情境和行為調整的風險型存取控制

**執行階段應用程式防護:**
   - **執行階段應用程式自我防護 (RASP)**: 部署 RASP 技術，以即時偵測威脅
   - <strong>應用程式效能監控</strong>: 監控可能表示遭受攻擊的效能異常
   - <strong>動態安全性政策</strong>: 實作可依據目前威脅情勢調整的安全性政策

## 11. **Microsoft 安全性生態系統整合**

**Microsoft 全面安全性:**
   - **Microsoft Defender for Cloud**: 管理 MCP 工作負載的雲端安全態勢
   - **Azure Sentinel**: 雲端原生 SIEM 和 SOAR 功能，以進階偵測威脅
   - **Microsoft Purview**: 治理 AI 工作流程和資料來源，並確保法規遵循

**身分識別與存取管理:**
   - **Microsoft Entra ID**: 搭配條件式存取政策的企業身分識別管理
   - **特殊權限身分管理 (PIM)**: 管理功能的即時存取和核准工作流程
   - <strong>身分識別保護</strong>: 以風險為依據的條件式存取和自動化威脅回應

## 12. <strong>持續演進安全性</strong>

**掌握最新資訊:**
   - <strong>規格監控</strong>: 定期檢視 MCP 規格更新和安全指引變更
   - <strong>威脅情報</strong>: 整合 AI 專屬威脅情報來源和入侵指標
   - <strong>參與安全社群</strong>: 積極參與 MCP 安全社群和弱點揭露計畫

**自適應安全性:**
   - <strong>機器學習安全性</strong>: 使用以機器學習為基礎的異常偵測，識別新型攻擊模式
   - <strong>預測性安全分析</strong>: 實作預測模型，主動識別威脅
   - <strong>安全性自動化</strong>: 依據威脅情報和規格變更，自動更新安全性政策

---

## <strong>重要安全資源</strong>

### **官方 MCP 文件**
- [MCP 規格 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP 安全最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP 授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP 安全資源**
- [OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/) - 涵蓋完整的 OWASP MCP 十大風險及 Azure 實作方式
- [OWASP MCP 十大風險](https://owasp.org/www-project-mcp-top-10/) - OWASP 官方 MCP 安全風險
- [MCP Security Summit 工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/) - MCP on Azure 的實作安全訓練

### **Microsoft 安全性解決方案**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure 內容安全](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Microsoft Entra ID 安全性](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### <strong>安全標準</strong>
- [OAuth 2.0 安全最佳實務 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP 大型語言模型十大風險](https://genai.owasp.org/)
- [NIST AI 風險管理架構](https://www.nist.gov/itl/ai-risk-management-framework)

### <strong>實作指南</strong>
- [Azure API Management MCP 驗證閘道](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID 搭配 MCP 伺服器](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **安全性注意事項:** MCP 安全實務快速演進。實作前，請務必查證
> 是否符合目前的 [MCP 規格](https://modelcontextprotocol.io/specification/2026-07-28/)
> 以及 [官方安全文件](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> 。

## 重點摘要

權杖驗證、存取決策、狀態擁有權檢查及內容
檢查各自保護不同的邊界，彼此無法取代。

## 接下來

- 上一頁： [安全性快速參考](./mcp-best-practices.md)
- 選讀下一頁： [MCP 安全控制項](./mcp-security-controls.md)
- 返回： [安全性模組總覽](./README.md)
- 繼續核心學習路徑： [簡易驗證](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->