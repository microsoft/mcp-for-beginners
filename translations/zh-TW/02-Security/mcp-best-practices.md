# MCP 安全快速參考

本課程以 [MCP 規格 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**程度:** 中級參考資料。 **預估時間:** 30 分鐘，不含
設定時間。

**先備知識:** 請先完成 [安全性課程](./README.md) 。
權杖的 <strong>受眾</strong> 會指出其預定服務；其 <strong>範圍</strong>
會列出允許的作業。請參閱 [進階術語](./README.md#terms-for-the-advanced-references)
以了解 OAuth 和要求相關術語。

## 學習目標

閱讀本參考資料後，您將能夠：

- 辨識工具的驗證、授權與輸入處理檢查項目。
- 說明為何狀態代碼或內容篩選器不會授予權限。

## 如何使用本參考資料

首次檢視時，請聚焦於必要控制措施、輸入驗證、
驗證及應用程式狀態。其餘章節是較複雜部署的選用
建議，而非必須安裝的產品清單。
例如，若工具會讀取檔案，請確認呼叫者有權讀取該檔案，
且解析後的路徑仍位於允許的目錄內。

**確認:** 不可預測的檔案代碼是否足以授權讀取？
否。每次要求都要驗證呼叫者及其對該特定檔案的存取權。
請參閱 [控制措施參考資料](./mcp-security-controls.md) 以進一步檢視。

本指南全面概述
實作 Model Context Protocol (（MCP）) 系統的重要安全最佳實務，依據
**MCP 規格 2026-07-28** 及現行業界標準。這些
實務涵蓋傳統安全問題，以及
MCP 部署特有的 AI 威脅。

請以 [MCP `2026-07-28` 規格](https://modelcontextprotocol.io/specification/2026-07-28/),
[授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
和 [官方安全指引](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
作為協定要求的依據。

## 目前的要求模型

每次要求都要傳送保留的協定版本、用戶端識別資訊及功能，
`_meta` 。HTTP 也要求傳送 `MCP-Protocol-Version`,
`Mcp-Method`，而 `Mcp-Name` 則用於指定的作業。請使用 `server/discover`;
，不需要交握或協定工作階段。派送前請驗證 Host 和 Origin。請使用
，並為依呼叫者而異的資料設定私有快取提示。 `resultType` 和私有快取提示。

使用 MRTR 處理其他輸入；每次重試都重新授權，並將受保護的
`requestState` 與其主體、作業及到期時間綁定。將工具輸出和
資源文字視為不受信任的資料。應使用明確引數及與主體綁定的
代碼，而非連線，來保存應用程式狀態。請參閱
[完整的要求模型檢查清單](./README.md#secure-the-current-request-model)
和 [授權範例](./samples/cimd-dcr-auth/README.md).

## 關鍵安全要求

### 必要安全控制措施 (MUST 要求)

1. <strong>權杖驗證</strong>: MCP 伺服器 **MUST NOT（不得）** 接受任何並非明確核發給 MCP 伺服器本身的權杖
2. <strong>授權驗證</strong>: 實作授權功能的 MCP 伺服器 **MUST（必須）** 驗證所有傳入要求
3. <strong>使用者同意</strong>: 使用靜態第三方用戶端 ID 的 MCP Proxy 伺服器 **MUST（必須）** 在轉送授權流程前，先取得每個 MCP 用戶端的明確同意
4. <strong>狀態代碼安全性</strong>: MCP 伺服器 **MUST NOT（不得）** 將持有
	應用程式狀態代碼視為驗證，且 **MUST（必須）** 授權每個
	使用該代碼的要求

## 核心安全實務

### 1. 輸入驗證與清理
- <strong>輸入驗證</strong>: 依據結構描述和業務規則驗證工具引數。將擷取的內容視為不受信任；單靠驗證無法防止所有提示注入。
- <strong>參數結構描述強制執行</strong>: 對所有工具參數和 API 輸入實作嚴格的 JSON 結構描述驗證
- <strong>內容篩選</strong>: 視情況使用 Microsoft Prompt Shields 和 Azure Content Safety 等偵測工具；通過檢查不代表內容一定安全
- <strong>輸出清理</strong>: 在向使用者或下游系統呈現所有模型輸出前，先進行驗證與清理

### 2. 優良的驗證與授權  
- <strong>外部身分識別提供者</strong>: 將驗證委派給成熟的身分識別提供者 (Microsoft Entra ID、OAuth 2.1 提供者) 而非自行實作驗證
- <strong>用戶端註冊</strong>: 優先採用用戶端 ID 中繼資料文件或預先註冊；僅為相容性使用已淘汰的動態用戶端註冊
- **OAuth 探索**: 發布 RFC 9728 資源中繼資料及
  `resource_metadata` 挑戰。將 RFC 8707 `resource` 同時納入
  授權與權杖要求
- **PKCE 與回應驗證**: 使用 S256。驗證存在的 RFC 9207 `iss`
  ；即使未公告支援，也須在權杖交換前進行完全比對；
  若缺少 `iss` 而系統已公告支援，則予以拒絕
- <strong>以簽發者為索引的憑證</strong>: 將註冊資料與權杖綁定至簽發者；
  變更授權伺服器時重新註冊
- <strong>擷取中繼資料</strong>: 套用 CIMD 身分/重新導向驗證與 SSRF
  控制措施，涵蓋解析後的位址、重新導向、DNS 變更、大小及逾時
- <strong>細緻權限</strong>: 依循最低權限原則，實作細緻且以工具為單位的權限
- <strong>權杖生命週期管理</strong>: 使用短效存取權杖，安全地輪替權杖，並適當驗證受眾
- <strong>多重要素驗證</strong>: 人員管理存取須使用 MFA；服務工作負載則使用適當的非互動式憑證

### 3. 安全通訊協定
- <strong>傳輸層安全性</strong>: 使用 HTTPS 並正確驗證憑證
	以進行遠端 HTTP MCP 通訊；本機 stdio 伺服器則使用程序隔離及環境
	憑證
- <strong>端對端加密</strong>: 為高度敏感的傳輸中及靜態資料實作額外的加密層
- <strong>憑證管理</strong>: 妥善管理憑證生命週期，並以自動化流程更新憑證
- <strong>強制執行協定版本</strong>: 使用 MCP `2026-07-28`，每次要求都納入必要的
	版本中繼資料，並拒絕不支援的版本

### 4. 進階速率限制與資源保護
- <strong>多層速率限制</strong>: 依使用者、憑證、
  作業、工具及資源實作速率限制，以防止濫用
- <strong>自適應速率限制</strong>: 使用機器學習型速率限制，依使用模式和威脅指標調整
- <strong>資源配額管理</strong>: 為運算資源、記憶體用量及執行時間設定適當上限
- **DDoS 防護**: 部署全面的 DDoS 防護和流量分析系統

### 5. 全面記錄與監控
- <strong>結構化稽核記錄</strong>: 為所有 MCP 作業、工具執行及安全事件實作詳細且可搜尋的記錄
- <strong>即時安全監控</strong>: 為 MCP 工作負載部署具備 AI 異常偵測功能的 SIEM 系統
- <strong>符合隱私規範的記錄</strong>: 記錄安全事件，同時遵守資料隱私要求和法規
- <strong>事件回應整合</strong>: 將記錄系統連接至自動化事件回應工作流程

### 6. 強化安全儲存實務
- <strong>硬體安全模組</strong>: 使用由 HSM 支援的金鑰儲存 (Azure Key Vault、AWS CloudHSM) 以處理關鍵的密碼編譯作業
- <strong>加密金鑰管理</strong>: 妥善輪替金鑰，並對加密金鑰進行區隔和存取控制
- <strong>機密管理</strong>: 將所有 API 金鑰、權杖及憑證存放於專用的機密管理系統
- <strong>資料分類</strong>: 依敏感程度分類資料，並採取適當的保護措施

### 7. 進階權杖管理
- <strong>防止權杖直通</strong>: 明確禁止繞過安全控制措施的權杖直通模式
- <strong>受眾驗證</strong>: 一律確認權杖的受眾宣告符合預定的 MCP 伺服器身分
- <strong>以宣告為基礎的授權</strong>: 依據權杖宣告和使用者屬性實作細緻授權
- <strong>權杖繫結</strong>: 驗證權杖的目標是預定的 MCP 資源，並在伺服器端
	將應用程式狀態代碼繫結至已驗證的主體

### 8. 安全的應用程式狀態

- <strong>密碼編譯狀態代碼</strong>: 產生不透明且非決定性的代碼
	以保存跨要求的狀態
- <strong>使用者專屬繫結</strong>: 在伺服器端將每個代碼繫結至已驗證的
	主體；不要信任用戶端提供的使用者 ID
- <strong>生命週期控制</strong>: 讓代碼逾期並可撤銷，並定義呼叫者如何
	從過期狀態復原
- <strong>每次要求都進行授權</strong>: 每當使用代碼時重新檢查授權
	；代碼是名稱，不是憑證

### 9. AI 專屬安全控制措施
- <strong>提示注入防禦</strong>: 運用醒目提示、分隔符號及資料標記技術部署 Microsoft Prompt Shields
- <strong>防止工具中毒</strong>: 驗證工具中繼資料、監控動態變更，並確認工具完整性
- <strong>模型輸出驗證</strong>: 掃描模型輸出，檢查是否可能洩漏資料、含有有害內容或違反安全原則
- <strong>內容脈絡視窗保護</strong>: 實作控制措施，以防止內容脈絡視窗遭到投毒或操縱

### 10. 工具執行安全性
- <strong>執行沙箱</strong>: 在具資源限制的隔離容器環境中執行工具
- <strong>檔案系統隔離區</strong>: 在強制執行
  允許的目錄之前，先將路徑標準化並解析符號連結；路徑參數或資源 URI 不代表已獲授權
- <strong>權限分離</strong>: 以最低必要權限及獨立服務帳戶執行工具
- <strong>網路隔離</strong>: 為工具執行環境實作網路區隔
- <strong>執行監控</strong>: 監控工具執行是否有異常行為、資源使用情形及安全違規

### 11. 持續安全驗證
- <strong>自動化安全測試</strong>: 將安全測試整合至 CI/和 CD 管線，並使用 GitHub Advanced Security 等工具
- <strong>弱點管理</strong>: 定期掃描所有相依項目，包括 AI 模型和外部服務
- <strong>滲透測試</strong>: 定期進行專門針對 MCP 實作的安全評估
- <strong>安全程式碼審查</strong>: 對所有 MCP 相關程式碼變更實施必要的安全審查

### 12. AI 供應鏈安全
- <strong>元件驗證</strong>: 驗證所有 AI 元件的來源、完整性及安全性 (模型、嵌入、API)
- <strong>相依性管理</strong>: 維護最新的所有軟體和 AI 相依項目清單，並追蹤弱點
- <strong>信任的存放庫</strong>: 所有 AI 模型、程式庫及工具均使用經驗證且可信任的來源
- <strong>供應鏈監控</strong>: 持續監控 AI 服務提供者和模型存放庫是否遭到入侵

## 進階安全模式

### 舊版備註

[Roots、Sampling、Logging 和 DCR 已淘汰，但並未移除](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
優先使用明確引數、直接呼叫 LLM 提供者 API、stderr/OpenTelemetry，
以及 CIMD 或預先註冊。保留的協定記錄採用每次要求的
`_meta["io.modelcontextprotocol/logLevel"]`，而非 `logging/setLevel`.

### 適用於 MCP 的零信任架構
- **永不信任，始終驗證**: 持續驗證所有 MCP 參與者
- <strong>微區隔</strong>: 透過細緻的網路和身分控制措施隔離 MCP 元件
- <strong>條件式存取</strong>: 實作依風險調整的存取控制，並隨情境和行為變化調整
- <strong>持續風險評估</strong>: 依據目前的威脅指標動態評估安全狀態

### 保護隱私的 AI 實作
- <strong>資料最小化</strong>: 每項 MCP 作業僅揭露必要的最少資料
- <strong>差異化隱私</strong>: 對敏感資料處理實作保護隱私的技術
- <strong>同態加密</strong>: 使用進階加密技術，對加密資料進行安全運算
- <strong>聯邦式學習</strong>: 實作可維護資料在地性和隱私的分散式學習方法

### AI 系統事件回應
- **AI 專屬事件處理程序**: 制定專為 AI 和 MCP 特定威脅設計的事件回應程序
- <strong>自動化回應</strong>: 針對常見的 AI 安全事件實作自動化圍堵與補救  
- <strong>鑑識能力</strong>: 為 AI 系統遭入侵及資料外洩做好鑑識準備
- <strong>復原程序</strong>: 制定從 AI 模型投毒、提示注入攻擊及服務遭入侵事件中復原的程序

## 實作資源與標準

### 🏔️ 實作安全訓練
- **[MCP Security Summit 工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/)** - 在 Azure 中保護 MCP 伺服器的完整實作工作坊
- **[OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/)** - 參考架構及 OWASP MCP Top 10 實作指引

### MCP 官方文件
- [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - 最新的 MCP 協定規格
- [MCP 安全最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - 官方安全指引
- [MCP 授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - HTTP 授權模式
- [MCP 傳輸](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - 傳輸要求

### Microsoft 安全性解決方案
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - 進階提示注入防護
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - 全面的 AI 內容篩選
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - 企業身分識別與存取管理
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - 安全的機密與憑證管理
- [GitHub Advanced Security](https://github.com/security/advanced-security) - 供應鏈與程式碼安全掃描

### 安全標準與架構
- [OAuth 2.1 安全最佳實務](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - 最新的 OAuth 安全指引
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Web 應用程式安全風險
- [OWASP Top 10 for LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) - AI 專屬安全風險
- [NIST AI 風險管理架構](https://www.nist.gov/itl/ai-risk-management-framework) - 全面的 AI 風險管理
- [ISO 27001:2022](https://www.iso.org/standard/27001) - 資訊安全管理系統

### 實作指南與教學
- [將 Azure API Management 做為 MCP 驗證閘道](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - 企業驗證模式
- [搭配 MCP 伺服器使用 Microsoft Entra ID](https://den.dev/blog/mcp-server-auth-entra-id-session/) - 身分識別提供者整合
- [安全權杖儲存實作](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - 權杖管理最佳實務
- [機密 AI](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - 使用機密運算，在資料與模型使用期間加以保護

### 進階安全資源
- [Microsoft 安全性開發生命週期](https://www.microsoft.com/sdl) - 安全開發實務
- [AI 紅隊指南](https://learn.microsoft.com/security/ai-red-team/) - AI 專屬安全測試
- [AI 系統威脅建模](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - AI 威脅建模方法
- [AI 隱私工程](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - 保護隱私的 AI 技術

### 法規遵循與治理
- [AI 的 GDPR 法規遵循](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - AI 系統的隱私法規遵循
- [AI 治理架構](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - 負責任 AI 實作
- [AI 服務的 SOC 2](https://learn.microsoft.com/compliance/regulatory/offering-soc) - AI 服務提供者的安全控制
- [AI 的 HIPAA 法規遵循](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - 醫療保健 AI 法規遵循要求

### DevSecOps 與自動化
- [AI 的 DevSecOps 管線](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - 安全的 AI 開發管線
- [自動化安全測試](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - 持續安全驗證
- [基礎架構即程式碼安全性](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - 安全的基礎架構部署
- [AI 的容器安全性](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - AI 工作負載容器化安全性

### 監控與事件回應  
- [適用於 AI 工作負載的 Azure Monitor](https://learn.microsoft.com/azure/azure-monitor/overview) - 全方位監控解決方案
- [AI 安全事件回應](https://learn.microsoft.com/security/compass/incident-response-playbooks) - AI 專屬事件處理程序
- [AI 系統的 SIEM](https://learn.microsoft.com/azure/sentinel/overview) - 安全性資訊與事件管理
- [Microsoft Sentinel 威脅情報](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - 將威脅情報摘要整合至安全性監控

## 🔄 持續改進

### 掌握不斷演進的標準
- **MCP 規格更新**: 監控官方 MCP 規格變更與安全性公告
- <strong>威脅情報</strong>: 訂閱 AI 安全威脅資訊摘要與弱點資料庫  
- <strong>社群參與</strong>: 參與 MCP 安全社群討論與工作小組
- <strong>定期評估</strong>: 每季進行安全狀態評估，並據此更新實務

### 為 MCP 安全性做出貢獻
- <strong>安全性研究</strong>: 為 MCP 安全性研究與弱點揭露計畫做出貢獻
- <strong>最佳實務分享</strong>: 與社群分享安全性實作與經驗教訓
- <strong>標準制定</strong>: 參與 MCP 規格開發與安全標準制定
- <strong>工具開發</strong>: 為 MCP 生態系統開發並分享安全工具與程式庫

---

*本文件反映截至 2026 年 9 月 9 日的 MCP 安全性最佳實務，
依據 MCP 規格 `2026-07-28`。安全性實務應定期
檢視，因應通訊協定與威脅態勢的演變.*

## 重點摘要

個別授權每項作業，將外部內容視為不受信任，
並在不仰賴持有控制代碼的情況下保護狀態。

## 接下來

- 上一頁： [安全性課程](./README.md)
- 選讀下一頁： [MCP 安全性最佳實務](./mcp-security-best-practices.md)
- 返回： [安全性模組總覽](./README.md)
- 繼續核心學習流程： [簡易驗證](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->