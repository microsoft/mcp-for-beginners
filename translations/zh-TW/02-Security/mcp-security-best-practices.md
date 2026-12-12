# MCP 安全性最佳實務

本課程以 [MCP 規格 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**程度:** 中高階參考資料。 **預估時間:** 30 分鐘，
不含設定時間。

**先備知識:** 請先完成 [安全性課程](./README.md) 。
**JWT** 是一種承載宣告的權杖格式；其 audience（受眾）會指出預期的
服務，而其 scope（範圍）會指出允許的操作。
[進階術語](./README.md#terms-for-the-advanced-references) 說明 MRTR、
PKCE 和用戶端註冊。

## 學習目標

閱讀本參考資料後，您將能夠：

- 區分權杖驗證、狀態所有權與工具內容檢查。
- 選擇伺服器檢視適用的安全性檢查清單章節。

## 選擇檢視路徑

從權杖安全性、狀態代碼、AI 專屬威脅與權限
(章節)開始。第 5–12 節涵蓋選用的營運與企業級
實務。對於每項控制措施，請確認負責執行的元件，以及您要檢查的
證據；單靠檢查清單無法確保伺服器安全。

**檢查:** 如果呼叫端提供了適用於其他伺服器的有效權杖，這部伺服器應該
接受它嗎？不應該。權杖必須是為這部伺服器核發，並符合其
授權要求，包括任何必要的範圍。

> **重要:** 本文件依據
> [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> 以及官方的
> [MCP 安全性最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

請遵循 [授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
和 [目前的請求模型檢查清單](./README.md#secure-the-current-request-model).
使用 [可執行的授權範例](./samples/cimd-dcr-auth/README.md) 來
練習逐一驗證每個請求的 JWT，以及依操作設定範圍。

## 目前的通訊協定界線

MCP `2026-07-28` 是無狀態的：沒有 `initialize`、通訊協定工作階段標頭，也沒有
獨立的 GET 串流。使用 `server/discover` 探索功能，並在每個請求中傳送
保留的 `_meta` 欄位。透過 HTTP 時，請在
中同步版本、方法與具名操作，並使用 `MCP-Protocol-Version`, `Mcp-Method`，以及
`Mcp-Name`。驗證 `Host` 和存在的 `Origin`.

結果會帶有 `resultType`；請將依呼叫端而異的快取提示保密，並
重新授權快取讀取。額外輸入使用 MRTR，而不是由伺服器獨立發起
的請求。將受完整性保護的 `requestState` 綁定至
呼叫端、原始操作及到期時間；重新授權重試，並在必要時強制
只能使用一次。

## 🏔️ 實作安全性訓練

若要取得實作經驗，我們建議參加 **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** ——這是一場引導式完整旅程，協助您在 Azure 中保護 MCP 伺服器安全。工作坊採用「易受攻擊 → 利用弱點 → 修正 → 驗證」的方法，涵蓋 OWASP MCP 十大風險。

本文件中的所有實務均符合 **[OWASP MCP Azure 安全性指南](https://microsoft.github.io/mcp-azure-security-guide/)** 所述的 Azure 專屬實作指引。

## MCP 實作的必要安全性實務

Model Context Protocol 帶來了獨特的安全性挑戰，範圍
超出傳統軟體安全性。這些實務涵蓋基礎
要求與 MCP 專屬威脅，包括提示注入、工具
投毒、狀態代碼劫持、困惑代理問題，以及權杖
直通漏洞。

### <strong>必要安全性要求</strong> 

**MCP 規格中的關鍵要求:**

> <strong>不得</strong>: MCP 伺服器 <strong>不得</strong> 接受任何並非明確為該 MCP 伺服器核發的權杖
> 
> <strong>必須</strong>: 實作授權的 MCP 伺服器 <strong>必須</strong> 驗證所有傳入請求
>  
> <strong>不得</strong>: MCP 伺服器 <strong>不得</strong> 將持有狀態代碼視為已通過驗證
>
> <strong>必須</strong>: 使用靜態第三方用戶端 ID 的 MCP Proxy 伺服器 <strong>必須</strong>
> 在轉送授權前，取得每個 MCP 用戶端的同意

---

## 1. <strong>權杖安全性與驗證</strong>

**驗證與授權控制措施:**
   - <strong>嚴謹的授權檢視</strong>: 全面稽核 MCP 伺服器授權邏輯，確保只有預期的使用者與用戶端能存取資源
   - <strong>外部身分識別提供者整合</strong>: 使用 Microsoft Entra ID 等成熟的身分識別提供者，而非自行實作驗證
   - <strong>權杖受眾驗證</strong>: 務必驗證權杖是否明確為您的 MCP 伺服器核發——絕不接受上游權杖
   - <strong>妥善管理權杖生命週期</strong>: 實作安全的權杖輪替與到期政策，並防止權杖重放攻擊
   - <strong>資源探索</strong>: 發布 RFC 9728 中繼資料與 `resource_metadata`
     挑戰；在授權與權杖請求中納入 RFC 8707 `resource` 參數
   - <strong>核發者繫結</strong>: 依核發者儲存註冊資料與權杖，並
     在選擇新的授權伺服器時重新註冊

**權杖安全儲存:**
   - 所有密碼與祕密資訊都使用 Azure Key Vault 或類似的安全憑證儲存區
   - 對靜態儲存與傳輸中的權杖進行加密
   - 定期輪替憑證並監控未經授權的存取

## 2. <strong>狀態代碼與傳輸安全性</strong>

**安全的應用程式狀態實務:**

- <strong>不透明狀態代碼</strong>: 對於跨請求的
   應用程式狀態，使用安全且不可預測的代碼
- <strong>繫結至特定使用者</strong>: 在伺服器端將代碼繫結至已驗證的
   主體，並拒絕跨使用者重複使用
- <strong>生命週期管理</strong>: 讓代碼到期並撤銷，以縮短弱點的
   暴露時間
- <strong>逐一授權每個請求</strong>: 絕不可將狀態代碼視為驗證；
   凡是帶有狀態代碼的請求，都必須授權

**傳輸層安全性:**

- 在正式環境中，遠端 HTTP 傳輸必須使用 HTTPS
- 本機 stdio 伺服器應使用程序隔離與環境憑證
- 設定新式 TLS，並妥善輪替及驗證憑證

## 3. **AI 專屬威脅防護** 🤖

**提示注入防禦:**
   - **Microsoft Prompt Shields**: 部署 AI Prompt Shields，以進階偵測及篩除惡意指令
   - <strong>輸入驗證</strong>: 驗證引數並強制執行授權；僅靠輸入驗證無法防止所有提示注入或困惑代理攻擊
   - <strong>內容界線</strong>: 將工具輸出、資源文字與中繼資料視為
     不受信任的資料。分隔符號與分類器不是授權控制措施

**防止工具投毒:**
   - <strong>工具中繼資料驗證</strong>: 對工具定義實作完整性檢查，並監控非預期的變更
   - <strong>動態工具監控</strong>: 監控執行階段行為，並針對非預期的執行模式設定警示
   - <strong>核准工作流程</strong>: 工具修改與功能變更必須取得使用者明確核准

## 4. <strong>存取控制與權限</strong>

**最低權限原則:**
   - 僅授予 MCP 伺服器預期功能所需的最低權限
   - 實作角色型存取控制 (（RBAC）) 並設定細緻權限
   - 定期檢視權限，並持續監控權限提升

**執行階段權限控制:**
   - 套用資源限制，以防止資源耗盡攻擊
   - 對工具執行環境使用容器隔離  
   - 在路徑正規化並解析符號連結後，限制檔案系統存取；
     明確的路徑引數與資源 URI 不會授予權限
   - 對管理功能實作即時授權

## 5. <strong>內容安全與監控</strong>

**內容安全實作:**
   - **整合 Azure Content Safety**: 使用 Azure Content Safety 偵測有害內容、越獄嘗試與政策違規
   - <strong>行為分析</strong>: 實作執行階段行為監控，以偵測 MCP 伺服器與工具執行中的異常
   - <strong>完整記錄</strong>: 記錄所有驗證嘗試、工具呼叫與安全性事件，並使用安全且防竄改的儲存方式

**持續監控:**
   - 針對可疑模式與未經授權的存取嘗試發出即時警示  
   - 整合 SIEM 系統，以集中管理安全性事件
   - 定期對 MCP 實作進行安全性稽核與滲透測試

## 6. <strong>供應鏈安全性</strong>

**元件驗證:**
   - <strong>相依性掃描</strong>: 對所有軟體相依性與 AI 元件使用自動化弱點掃描
   - <strong>來源驗證</strong>: 驗證模型、資料來源與外部服務的來源、授權及完整性
   - <strong>簽署套件</strong>: 使用經過密碼編譯簽署的套件，並在部署前驗證簽章

**安全開發管線:**
   - **GitHub Advanced Security**: 實作祕密掃描、相依性分析與 CodeQL 靜態分析
   - **CI/／CD 安全性**: 在自動化部署管線中整合安全性驗證
   - <strong>成品完整性</strong>: 對已部署的成品與設定實作密碼編譯驗證

## 7. **OAuth 安全性與困惑代理防範**

**OAuth 2.1 實作:**

- **PKCE**: 使用授權碼流程，並採用 **S256**
- <strong>用戶端註冊</strong>: 優先採用 Client ID Metadata Documents 或
  預先註冊；僅在需要相容性時，才使用已淘汰的動態用戶端註冊
  作為替代方案
- <strong>明確同意</strong>: 使用靜態第三方用戶端 ID 的 MCP Proxy 必須
  在轉送授權前，取得每個 MCP 用戶端的同意
- **重新導向 URI 驗證**: 要求重新導向 URI 與用戶端 ID 必須完全相符
- <strong>回應核發者</strong>: 若有 RFC 9207 `iss` 值，請將其與
  重新導向前記錄的已驗證核發者完全比對，即使未宣告該值也一樣。
  如果已宣告支援， `iss` 缺少時，必須在交換授權碼前拒絕
- **CIMD 與探索 SSRF**: 驗證中繼資料身分與重新導向 URI。
  限制對外連線、解析後的 IP、重新導向、DNS 變更、回應大小與
  逾時；不要假設 HTTPS URL 一定可安全擷取

### 舊版備註

[Roots、Sampling、Logging 與 DCR 已淘汰，](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
但並未從此版本移除。請優先使用搭配隔離限制的明確路徑引數、
直接呼叫提供者 API、stderr/OpenTelemetry，以及 CIMD 或預先註冊。
若保留通訊協定記錄，請在 `io.modelcontextprotocol/logLevel` 每個請求的
中設定 `_meta`；不要使用持續生效的記錄層級設定。

**Proxy 安全性:**

- 防止透過濫用靜態用戶端 ID 繞過授權
- 為第三方 API 存取實作適當的同意工作流程
- 監控授權碼竊取與未經授權的 API 存取

## 8. <strong>事件回應與復原</strong>

**快速回應能力:**
   - <strong>自動化回應</strong>: 實作自動化系統，以輪替憑證並遏止威脅
   - <strong>復原程序</strong>: 能夠快速還原至已知安全的設定與元件
   - <strong>鑑識能力</strong>: 提供詳細的稽核軌跡與記錄，以利調查事件

**通訊與協調:**
   - 明確的安全性事件升級處理程序
   - 與組織的事件回應團隊整合
   - 定期進行安全性事件模擬與桌上演練

## 9. <strong>法規遵循與治理</strong>

**法規遵循:**
   - 確保 MCP 實作符合產業專屬要求 (GDPR、HIPAA、SOC 2)
   - 針對 AI 資料處理實作資料分類與隱私控制
   - 維護完整文件，以供法規遵循稽核

**變更管理:**
   - 對所有 MCP 系統修改執行正式安全性檢視流程
   - 對設定變更採用版本控制與核准工作流程
   - 定期進行法規遵循評估與差距分析

## 10. <strong>進階安全性控制措施</strong>

**零信任架構:**
   - **永不信任，一律驗證**: 持續驗證使用者、裝置與連線
   - <strong>微分段</strong>: 透過細緻的網路控制隔離個別 MCP 元件
   - <strong>條件式存取</strong>: 依據目前情境與行為調整的風險型存取控制

**執行階段應用程式防護:**
   - **執行階段應用程式自我防護 (（RASP）)**: 部署 RASP 技術，以即時偵測威脅
   - <strong>應用程式效能監控</strong>: 監控可能表示遭受攻擊的效能異常
   - <strong>動態安全性政策</strong>: 實作可依目前威脅態勢調整的安全性政策

## 11. **Microsoft 安全性生態系統整合**

**完整的 Microsoft 安全性:**
   - **Microsoft Defender for Cloud**: 針對 MCP 工作負載進行雲端安全性態勢管理
   - **Azure Sentinel**: 雲端原生 SIEM 與 SOAR 功能，可進階偵測威脅
   - **Microsoft Purview**: 治理 AI 工作流程與資料來源，並確保其符合法規

**身分識別與存取管理:**
   - **Microsoft Entra ID**: 搭配條件式存取政策的企業身分識別管理
   - **特權身分識別管理 (（PIM）)**: 管理功能的即時存取與核准工作流程
   - <strong>身分識別保護</strong>: 依風險調整的條件式存取與自動化威脅回應

## 12. <strong>持續演進安全性</strong>

**掌握最新資訊:**
   - <strong>規格監控</strong>: 定期檢視 MCP 規格更新與安全性指引變更
   - <strong>威脅情報</strong>: 整合 AI 專屬威脅資訊來源與入侵指標
   - <strong>參與安全性社群</strong>: 積極參與 MCP 安全性社群與弱點揭露計畫

**自適應安全性:**
   - <strong>機器學習安全性</strong>: 使用機器學習異常偵測來識別新型攻擊模式
   - <strong>預測式安全性分析</strong>: 實作預測模型，主動識別威脅
   - <strong>安全性自動化</strong>: 根據威脅情報與規格變更，自動更新安全性政策

---

## <strong>重要安全性資源</strong>

### **MCP 官方文件**
- [MCP 規格 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP 安全最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP 授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP 安全資源**
- [OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/) - 涵蓋完整的 OWASP MCP Top 10 與 Azure 實作
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - OWASP 官方 MCP 安全風險
- [MCP 安全高峰會工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/) - Azure 上 MCP 的實作安全訓練

### **Microsoft 安全性解決方案**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Microsoft Entra ID 安全性](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### <strong>安全性標準</strong>
- [OAuth 2.0 安全最佳實務 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP 大型語言模型 Top 10](https://genai.owasp.org/)
- [NIST AI 風險管理架構](https://www.nist.gov/itl/ai-risk-management-framework)

### <strong>實作指南</strong>
- [Azure API Management MCP 驗證閘道](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID 與 MCP 伺服器](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **安全性公告:** MCP 安全實務快速演進。請務必確認
> 是否符合目前的 [MCP 規格](https://modelcontextprotocol.io/specification/2026-07-28/)
> 以及 [官方安全文件](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> 再進行實作。

## 重點摘要

權杖驗證、存取決策、狀態擁有權檢查及內容
檢查可保護不同的邊界。這些機制彼此不可取代。

## 下一步

- 上一頁： [安全性快速參考](./mcp-best-practices.md)
- 可選的下一步： [MCP 安全性控制項](./mcp-security-controls.md)
- 返回： [安全性模組總覽](./README.md)
- 繼續核心學習流程： [簡易驗證](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->