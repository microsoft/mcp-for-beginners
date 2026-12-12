# MCP 安全速查參考

本課程以 [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**程度:** 中級參考資料。 **預計時間:** 30 分鐘，不包括
設定時間。

**先決條件:** 請先完成 [安全課程](./README.md) 。
權杖的 <strong>受眾</strong> 識別其預定服務；其 <strong>範圍</strong>
則列明獲准執行的操作。請參閱 [進階術語](./README.md#terms-for-the-advanced-references)
了解 OAuth 和請求相關術語。

## 學習目標

閱讀本參考資料後，你將能夠：

- 識別工具的身份驗證、授權及輸入處理檢查項目。
- 解釋為何狀態控制代碼或內容篩選器不會授予權限。

## 如何使用本參考資料

首次檢視時，請先專注於強制控制措施、輸入驗證、
身份驗證及應用程式狀態。其餘部分是較複雜部署的選用
建議，並非必須安裝的產品清單。
例如，若工具會讀取檔案，請檢查呼叫者是否有權讀取該檔案，
以及解析後的路徑是否仍位於允許的目錄內。

**檢查:** 不可預測的檔案控制代碼是否足以授權讀取？
不可以。每次請求都要驗證呼叫者及其對該特定檔案的存取權限。
如需深入檢視，請使用 [控制措施參考資料](./mcp-security-controls.md) 。

本綜合指南概述
實作 Model Context Protocol (MCP) 系統時必須遵循的基本安全最佳實務，並以
**MCP Specification 2026-07-28** 及現行業界標準為依據。這些
實務涵蓋傳統安全問題，以及
MCP 部署特有的 AI 威脅。

請以 [MCP `2026-07-28` 規範](https://modelcontextprotocol.io/specification/2026-07-28/),
[授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
及 [官方安全指引](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
作為協定要求的依據。

## 現行請求模式

每個請求都要傳送保留的協定版本、用戶端身份及功能；
`_meta` 每個請求都要傳送。HTTP 亦要求提供 `MCP-Protocol-Version`,
`Mcp-Method`，而具名操作則要求提供 `Mcp-Name` 。請使用 `server/discover`;
此處沒有交握或協定工作階段。派送前請驗證 Host 和 Origin。請使用
及私有快取提示處理依賴呼叫者的資料。 `resultType` 使用 MRTR 處理額外輸入，對每次重試重新授權，並將受保護的

內容繫結至其主體、操作及到期時間。將工具輸出及
`requestState` 資源文字視為不受信任的資料。請使用明確引數及繫結至主體的
控制代碼管理應用程式狀態，而非使用連線。請參閱
完整的請求模式檢查清單
[完整的請求模式檢查清單](./README.md#secure-the-current-request-model)
及 [授權範例](./samples/cimd-dcr-auth/README.md).

## 關鍵安全要求

### 強制安全控制措施 (MUST 要求)

1. <strong>權杖驗證</strong>: MCP 伺服器 **MUST NOT** 接受任何並非明確發行予 MCP 伺服器本身的權杖
2. <strong>授權驗證</strong>: 實作授權的 MCP 伺服器 **MUST** 驗證所有傳入請求
3. <strong>使用者同意</strong>: 使用第三方用戶端 ID 靜態值的 MCP 代理伺服器 **MUST** 在轉送授權流程前，取得每個 MCP 用戶端的明確同意
4. <strong>狀態控制代碼安全</strong>: MCP 伺服器 **MUST NOT** 將持有
	應用程式狀態控制代碼視為身份驗證，並且 **MUST** 授權每個
	使用該控制代碼的請求

## 核心安全實務

### 1. 輸入驗證及清理
- <strong>輸入驗證</strong>: 根據結構描述及業務規則驗證工具引數。將擷取的內容視為不受信任；單靠驗證並不能防止所有提示注入。
- <strong>參數結構描述強制執行</strong>: 對所有工具參數及 API 輸入實施嚴格的 JSON 結構描述驗證
- <strong>內容篩選</strong>: 在適當情況下使用 Microsoft Prompt Shields 和 Azure Content Safety 等偵測工具；通過檢查並不代表內容一定安全
- <strong>輸出清理</strong>: 在向使用者或下游系統呈現所有模型輸出前，先進行驗證及清理

### 2. 卓越的身份驗證及授權  
- <strong>外部身份識別提供者</strong>: 將身份驗證委派予成熟的身份識別提供者 (Microsoft Entra ID、OAuth 2.1 提供者) 而非自行實作身份驗證
- <strong>用戶端註冊</strong>: 優先使用 Client ID Metadata Documents 或預先註冊；僅為相容性而使用已棄用的 Dynamic Client Registration
- **OAuth 探索**: 發佈 RFC 9728 資源中繼資料，以及
  `resource_metadata` 挑戰。將 RFC 8707 納入 `resource` 授權請求及
  權杖請求
- **PKCE 及回應驗證**: 使用 S256。若有 RFC 9207 `iss`
  ，即使未有宣告支援，也要在交換權杖前進行完全比對；
  若缺少 `iss` 而且曾宣告支援，則拒絕請求
- <strong>以發行者為索引的憑證</strong>: 將註冊資料及權杖繫結至發行者；更改授權伺服器時
  重新註冊
- <strong>擷取中繼資料</strong>: 套用 CIMD 身份/重新導向驗證及 SSRF
  控制措施，涵蓋解析後的位址、重新導向、DNS 變更、大小及逾時
- <strong>精細權限</strong>: 按照最小權限原則，實作細緻的特定工具權限
- <strong>權杖生命週期管理</strong>: 使用短效存取權杖，並採用安全輪替及適當的受眾驗證
- <strong>多重因素身份驗證</strong>: 要求人員管理存取使用 MFA；服務工作負載則使用適當的非互動式憑證

### 3. 安全通訊協定
- <strong>傳輸層安全性</strong>: 使用 HTTPS，並正確驗證憑證
	以進行遠端 HTTP MCP 通訊；本機 stdio 伺服器則使用程序隔離及
	環境憑證
- <strong>端對端加密</strong>: 為傳輸中及靜態的高度敏感資料實作額外的加密層
- <strong>憑證管理</strong>: 妥善管理憑證生命週期，並採用自動續期程序
- <strong>協定版本強制執行</strong>: 使用 MCP `2026-07-28`，在每個請求中納入必要的
	版本中繼資料，並拒絕不支援的版本

### 4. 進階速率限制及資源保護
- <strong>多層速率限制</strong>: 按使用者、憑證、
  操作、工具及資源實施速率限制，以防止濫用
- <strong>自適應速率限制</strong>: 使用可根據使用模式及威脅指標調整的機器學習式速率限制
- <strong>資源配額管理</strong>: 為運算資源、記憶體用量及執行時間設定適當限制
- **DDoS 防護**: 部署全面的 DDoS 防護及流量分析系統

### 5. 全面記錄及監察
- <strong>結構化稽核記錄</strong>: 為所有 MCP 操作、工具執行及安全事件建立詳細且可搜尋的記錄
- <strong>即時安全監察</strong>: 為 MCP 工作負載部署具備 AI 異常偵測功能的 SIEM 系統
- <strong>符合私隱規定的記錄</strong>: 記錄安全事件時，遵守資料私隱要求及法規
- <strong>事故回應整合</strong>: 將記錄系統連接至自動化事故回應工作流程

### 6. 強化安全儲存實務
- <strong>硬件安全模組</strong>: 使用由 HSM 支援的金鑰儲存 (Azure Key Vault、AWS CloudHSM) 以進行關鍵密碼編譯操作
- <strong>加密金鑰管理</strong>: 妥善輪替及區隔加密金鑰，並實施存取控制
- <strong>秘密管理</strong>: 將所有 API 金鑰、權杖及憑證儲存在專用的秘密管理系統中
- <strong>資料分類</strong>: 按敏感程度分類資料，並採取適當的保護措施

### 7. 進階權杖管理
- <strong>防止權杖直通</strong>: 明確禁止繞過安全控制措施的權杖直通模式
- <strong>受眾驗證</strong>: 務必驗證權杖的受眾聲明是否符合預定的 MCP 伺服器身份
- <strong>以聲明為基礎的授權</strong>: 根據權杖聲明及使用者屬性實作細緻的授權
- <strong>權杖繫結</strong>: 驗證權杖是否以預定的 MCP 資源為目標，並在伺服器端
	將應用程式狀態控制代碼繫結至已驗證的主體

### 8. 安全應用程式狀態

- <strong>密碼編譯狀態控制代碼</strong>: 產生不透明且非確定性的控制代碼
	以供跨請求使用的狀態
- <strong>使用者專屬繫結</strong>: 在伺服器端將每個控制代碼繫結至已驗證的
	主體；不要信任用戶端提供的使用者 ID
- <strong>生命週期控制</strong>: 讓控制代碼到期及撤銷，並定義呼叫者如何
	從過期狀態中恢復
- <strong>逐請求授權</strong>: 每當控制代碼被
	提供時重新檢查授權；控制代碼只是名稱，並非憑證

### 9. AI 專屬安全控制措施
- <strong>提示注入防禦</strong>: 運用聚焦、分隔符及資料標記技術部署 Microsoft Prompt Shields
- <strong>防止工具遭投毒</strong>: 驗證工具中繼資料、監察動態變更，並驗證工具完整性
- <strong>模型輸出驗證</strong>: 掃描模型輸出，檢查是否有潛在資料外洩、有害內容或違反安全政策的情況
- <strong>上下文視窗防護</strong>: 實施控制措施，以防止上下文視窗遭投毒及操縱攻擊

### 10. 工具執行安全
- <strong>執行沙盒</strong>: 在具備資源限制的容器化隔離環境中執行工具
- <strong>檔案系統監牢</strong>: 在執行限制之前，先將路徑標準化並解析符號連結
  ；路徑參數或資源 URI 並不代表已獲授權
- <strong>權限分離</strong>: 以所需的最低權限執行工具，並使用獨立服務帳戶
- <strong>網絡隔離</strong>: 為工具執行環境實施網絡分段
- <strong>執行監察</strong>: 監察工具執行是否出現異常行為、資源用量及違反安全規定的情況

### 11. 持續安全驗證
- <strong>自動化安全測試</strong>: 將安全測試整合至 CI/CD 管線，並使用 GitHub Advanced Security 等工具
- <strong>弱點管理</strong>: 定期掃描所有相依項目，包括 AI 模型及外部服務
- <strong>滲透測試</strong>: 定期進行專門針對 MCP 實作的安全評估
- <strong>安全程式碼審查</strong>: 對所有 MCP 相關程式碼變更實施強制安全審查

### 12. AI 供應鏈安全
- <strong>元件驗證</strong>: 驗證所有 AI 元件的來源、完整性及安全性 (模型、嵌入、API)
- <strong>相依項目管理</strong>: 維護所有軟件及 AI 相依項目的最新清單，並追蹤弱點
- <strong>可信任的存放庫</strong>: 為所有 AI 模型、程式庫及工具使用經驗證的可信來源
- <strong>供應鏈監察</strong>: 持續監察 AI 服務供應商及模型存放庫是否遭受入侵

## 進階安全模式

### 舊版備註

[Roots、Sampling、Logging 及 DCR 已棄用，但並未移除](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
優先使用明確引數、直接呼叫 LLM 供應商 API、stderr、/OpenTelemetry、
以及 CIMD 或預先註冊。保留的協定記錄使用逐請求
`_meta["io.modelcontextprotocol/logLevel"]`，而非 `logging/setLevel`.

### 適用於 MCP 的零信任架構
- **絕不信任，始終驗證**: 持續驗證所有 MCP 參與者
- <strong>微分段</strong>: 以細緻的網絡及身份控制措施隔離 MCP 元件
- <strong>條件式存取</strong>: 實作以風險為本的存取控制，並根據情境及行為調整
- <strong>持續風險評估</strong>: 根據目前的威脅指標動態評估安全狀況

### 保障私隱的 AI 實作
- <strong>資料最小化</strong>: 每項 MCP 操作只公開最低限度的必要資料
- <strong>差分私隱</strong>: 為敏感資料處理實作保障私隱的技術
- <strong>同態加密</strong>: 使用進階加密技術，在加密資料上進行安全運算
- <strong>聯邦學習</strong>: 實作可保留資料所在地及私隱的分散式學習方法

### AI 系統的事故回應
- **AI 專屬事故程序**: 制定針對 AI 及 MCP 專屬威脅的事故回應程序
- <strong>自動化回應</strong>: 針對常見 AI 安全事故實施自動化圍堵及補救措施  
- <strong>鑑證能力</strong>: 為 AI 系統遭入侵及資料外洩做好鑑證準備
- <strong>復原程序</strong>: 制定從 AI 模型投毒、提示注入攻擊及服務遭入侵事件中復原的程序

## 實作資源及標準

### 🏔️ 實作安全培訓
- **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** - 全面的實作工作坊，教授如何保護 Azure 上的 MCP 伺服器
- **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** - 參考架構及 OWASP MCP Top 10 實作指引

### MCP 官方文件
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - 現行 MCP 協定規範
- [MCP 安全最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - 官方安全指引
- [MCP Authorization Specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - HTTP 授權模式
- [MCP Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - 傳輸要求

### Microsoft 安全解決方案
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - 進階提示注入防護
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - 全面的 AI 內容篩選
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - 企業身份識別及存取管理
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - 安全管理秘密及憑證
- [GitHub Advanced Security](https://github.com/security/advanced-security) - 供應鏈及程式碼安全掃描

### 安全標準及架構
- [OAuth 2.1 Security Best Practices](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - 現行 OAuth 安全指引
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - 網絡應用程式安全風險
- [OWASP Top 10 for LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) - AI 專屬安全風險
- [NIST AI 風險管理框架](https://www.nist.gov/itl/ai-risk-management-framework) - 全面的 AI 風險管理
- [ISO 27001:2022](https://www.iso.org/standard/27001) - 資訊安全管理系統

### 實施指南及教學
- [將 Azure API Management 用作 MCP 身分驗證閘道](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - 企業身分驗證模式
- [Microsoft Entra ID 與 MCP 伺服器](https://den.dev/blog/mcp-server-auth-entra-id-session/) - 身分識別提供者整合
- [安全權杖儲存實作](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - 權杖管理最佳實務
- [機密 AI](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - 使用機密運算，在使用期間保護資料和模型

### 進階安全資源
- [Microsoft 安全開發生命週期](https://www.microsoft.com/sdl) - 安全開發實務
- [AI 紅隊指引](https://learn.microsoft.com/security/ai-red-team/) - AI 專用安全測試
- [AI 系統威脅建模](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - AI 威脅建模方法
- [AI 私隱工程](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - 保護私隱的 AI 技術

### 合規與管治
- [AI 的 GDPR 合規](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - AI 系統的私隱合規
- [AI 管治框架](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - 負責任 AI 的實施
- [AI 服務的 SOC 2](https://learn.microsoft.com/compliance/regulatory/offering-soc) - AI 服務供應商的安全控制措施
- [AI 的 HIPAA 合規](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - 醫療保健 AI 的合規要求

### DevSecOps 與自動化
- [AI 的 DevSecOps 管道](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - 安全的 AI 開發管道
- [自動化安全測試](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - 持續安全驗證
- [基礎架構即程式碼安全](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - 安全的基礎架構部署
- [AI 的容器安全](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - AI 工作負載容器化安全

### 監察與事件回應  
- [適用於 AI 工作負載的 Azure Monitor](https://learn.microsoft.com/azure/azure-monitor/overview) - 全面的監察方案
- [AI 安全事件回應](https://learn.microsoft.com/security/compass/incident-response-playbooks) - AI 專用事件處理程序
- [AI 系統的 SIEM](https://learn.microsoft.com/azure/sentinel/overview) - 安全資訊和事件管理
- [Microsoft Sentinel 威脅情報](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - 將威脅情報來源整合至安全監察中

## 🔄 持續改進

### 緊貼不斷演變的標準
- **MCP 規範更新**: 留意 MCP 官方規範的變更及安全公告
- <strong>威脅情報</strong>: 訂閱 AI 安全威脅資訊來源及漏洞資料庫  
- <strong>社群參與</strong>: 參與 MCP 安全社群的討論及工作小組
- <strong>定期評估</strong>: 每季進行安全狀況評估，並相應更新實務做法

### 為 MCP 安全作出貢獻
- <strong>安全研究</strong>: 為 MCP 安全研究及漏洞披露計劃作出貢獻
- <strong>最佳實務分享</strong>: 與社群分享安全實作及經驗教訓
- <strong>標準制定</strong>: 參與制定 MCP 規範及建立安全標準
- <strong>工具開發</strong>: 為 MCP 生態系統開發及分享安全工具和程式庫

---

*本文反映截至 2026 年 9 月 9 日的 MCP 安全最佳實務，
根據 MCP 規範 `2026-07-28`。安全實務應定期
檢視，以配合協定及威脅形勢的演變.*

## 重點

每項操作均須獨立授權，將外部內容視為不可信，
並在不依賴持有控制代碼的情況下保護狀態。

## 下一步

- 上一頁： [安全課程](./README.md)
- 可選的下一步： [MCP 安全最佳實務](./mcp-security-best-practices.md)
- 返回： [安全模組概覽](./README.md)
- 繼續核心學習路徑： [簡單身分驗證](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->