# MCP 安全速查指南

本課程以 [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**程度:** 中級參考資料。 **預計時間:** 30 分鐘，不包括
設定時間。

**先備知識:** 請先完成 [安全課程](./README.md) 。
令牌的 <strong>受眾</strong> 指出令牌所針對的服務；其 <strong>範圍</strong>
則列明允許的操作。請參閱 [進階術語](./README.md#terms-for-the-advanced-references)
以了解 OAuth 和請求相關術語。

## 學習目標

閱讀本參考資料後，你將能夠：

- 識別工具的身份驗證、授權及輸入處理檢查。
- 解釋為何狀態控制代碼或內容篩選器不會授予權限。

## 如何使用本參考資料

首次檢視時，請着重了解強制控制措施、輸入驗證、
身份驗證及應用程式狀態。其餘部分是較複雜部署的可選
構思，而非必須安裝的產品清單。
例如，若工具會讀取檔案，請檢查呼叫者是否有權讀取該檔案，
以及解析後的路徑是否仍在允許的目錄內。

**檢查:** 無法預測的檔案控制代碼，是否足以授權讀取？
不足。每次請求都要驗證呼叫者及其對該特定檔案的存取權限。
請使用 [控制措施參考資料](./mcp-security-controls.md) 深入檢視。

本綜合指南概述
實作 Model Context Protocol (（MCP）) 系統時必須遵守的基本安全最佳做法，依據
**MCP Specification 2026-07-28** 及現行業界標準。這些
做法涵蓋傳統安全問題，以及
MCP 部署特有的 AI 威脅。

請以 [MCP `2026-07-28` 規格](https://modelcontextprotocol.io/specification/2026-07-28/),
[授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
及 [官方安全指引](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
作為協定要求的依據。

## 目前的請求模型

每個請求都要傳送保留的協定版本、用戶端身分及功能。
`_meta` 適用於每個請求。HTTP 亦要求提供 `MCP-Protocol-Version`,
`Mcp-Method`，並且 `Mcp-Name` 適用於具名操作。請使用 `server/discover`;
此處沒有交握或協定工作階段。派送前請驗證 Host 和 Origin。使用
及私人快取提示處理依呼叫者而異的資料。 `resultType` 及私人快取提示

額外輸入請使用 MRTR；每次重試都要重新授權，並將受保護的
`requestState` 綁定至其主體、操作及到期時間。工具輸出和
資源文字均須視為不可信資料。應使用明確引數及綁定至主體的
控制代碼處理應用程式狀態，而非使用連線。請參閱
[完整的請求模型檢查清單](./README.md#secure-the-current-request-model)
及 [授權範例](./samples/cimd-dcr-auth/README.md).

## 關鍵安全要求

### 強制安全控制措施 (MUST 要求)

1. <strong>令牌驗證</strong>: MCP 伺服器 <strong>不得</strong> 接受任何並非明確簽發予 MCP 伺服器本身的令牌
2. <strong>授權驗證</strong>: 實作授權的 MCP 伺服器 <strong>必須</strong> 驗證所有傳入請求
3. <strong>用戶同意</strong>: 使用靜態第三方用戶端 ID 的 MCP 代理伺服器 <strong>必須</strong> 在轉送授權流程前，取得每個 MCP 用戶端的明確同意
4. <strong>狀態控制代碼安全</strong>: MCP 伺服器 <strong>不得</strong> 將持有
	應用程式狀態控制代碼視為身份驗證，並且 <strong>必須</strong> 授權每個
	使用該控制代碼的請求

## 核心安全做法

### 1. 輸入驗證及清理
- <strong>輸入驗證</strong>: 根據結構描述及業務規則驗證工具引數。檢索到的內容須視為不可信；單靠驗證無法防止所有提示注入。
- <strong>強制執行參數結構描述</strong>: 對所有工具參數及 API 輸入實施嚴格的 JSON 結構描述驗證
- <strong>內容篩選</strong>: 在適當情況下，使用 Microsoft Prompt Shields 和 Azure Content Safety 等偵測工具；檢查通過並不保證內容安全
- <strong>輸出清理</strong>: 在向用戶或下游系統呈現所有模型輸出前，先行驗證及清理

### 2. 卓越的身份驗證及授權  
- <strong>外部身份識別提供者</strong>: 將身份驗證委派予成熟的身份識別提供者 (Microsoft Entra ID、OAuth 2.1 提供者) 而非自行實作身份驗證
- <strong>用戶端註冊</strong>: 優先使用 Client ID Metadata Documents 或預先註冊；僅為相容性而使用已棄用的 Dynamic Client Registration
- **OAuth 探索**: 發布 RFC 9728 資源中繼資料，以及
  `resource_metadata` 挑戰。將 RFC 8707 納入 `resource` 授權及
  權杖請求
- **PKCE 及回應驗證**: 使用 S256。若存在 RFC 9207，須驗證其 `iss`
  是否完全相符，然後才交換令牌，即使未有公告亦然；
  如缺少 `iss` 而支援曾經公告，則須拒絕請求
- <strong>以發行者為鍵的憑證</strong>: 將註冊資料及令牌綁定至發行者；
  更換授權伺服器時須重新註冊
- <strong>中繼資料擷取</strong>: 套用 CIMD 身分/重新導向驗證及 SSRF
  控制措施，涵蓋解析後的位址、重新導向、DNS 變更、大小及逾時
- <strong>精細權限</strong>: 按照最低權限原則，實作精細且因工具而異的權限
- <strong>令牌生命週期管理</strong>: 使用短效存取令牌，並妥善輪換及驗證受眾
- <strong>多重因素身份驗證</strong>: 要求人工管理存取使用 MFA；服務工作負載則使用適當的非互動式憑證

### 3. 安全通訊協定
- <strong>傳輸層安全</strong>: 使用 HTTPS，並妥善驗證憑證
	適用於遠端 HTTP MCP 通訊；本機 stdio 伺服器則使用程序隔離及環境
	憑證
- <strong>端對端加密</strong>: 對傳輸中及靜態的高度敏感資料，實施額外的加密層
- <strong>憑證管理</strong>: 妥善管理憑證生命週期，並採用自動續期程序
- <strong>協定版本強制執行</strong>: 使用 MCP `2026-07-28`，並納入必要的
	版本中繼資料至每個請求，並拒絕不支援的版本

### 4. 進階速率限制及資源保護
- <strong>多層速率限制</strong>: 按用戶、憑證、
  操作、工具及資源實施速率限制，以防止濫用
- <strong>自適應速率限制</strong>: 使用機器學習式速率限制，因應使用模式及威脅指標作出調整
- <strong>資源配額管理</strong>: 為運算資源、記憶體用量及執行時間設定適當限制
- **DDoS 防護**: 部署全面的 DDoS 防護及流量分析系統

### 5. 全面記錄及監察
- <strong>結構化稽核記錄</strong>: 為所有 MCP 操作、工具執行及安全事件實作詳細且可搜尋的記錄
- <strong>即時安全監察</strong>: 為 MCP 工作負載部署具備 AI 異常偵測功能的 SIEM 系統
- <strong>符合私隱要求的記錄</strong>: 記錄安全事件，同時遵守資料私隱要求及法規
- <strong>事故回應整合</strong>: 將記錄系統連接至自動化事故回應工作流程

### 6. 強化安全儲存做法
- <strong>硬件安全模組</strong>: 使用由 HSM 支援的金鑰儲存 (Azure Key Vault、AWS CloudHSM) 以執行關鍵加密操作
- <strong>加密金鑰管理</strong>: 妥善輪換及分隔加密金鑰，並實施存取控制
- <strong>機密管理</strong>: 將所有 API 金鑰、令牌及憑證儲存在專用的機密管理系統
- <strong>資料分類</strong>: 按敏感程度分類資料，並採取適當的保護措施

### 7. 進階令牌管理
- <strong>防止令牌直通</strong>: 明確禁止繞過安全控制措施的令牌直通模式
- <strong>受眾驗證</strong>: 務必驗證令牌的受眾聲明與目標 MCP 伺服器身分相符
- <strong>基於聲明的授權</strong>: 根據令牌聲明及用戶屬性實作精細授權
- <strong>令牌綁定</strong>: 驗證令牌是否以目標 MCP 資源為對象，並在伺服器端
	將應用程式狀態控制代碼綁定至已驗證的主體

### 8. 安全應用程式狀態

- <strong>加密狀態控制代碼</strong>: 產生不透明且非確定性的控制代碼
	用於跨請求延續的狀態
- <strong>用戶專屬綁定</strong>: 在伺服器端將每個控制代碼綁定至已驗證的
	主體；不要信任用戶端提供的用戶 ID
- <strong>生命週期控制</strong>: 讓控制代碼到期及撤銷，並界定呼叫者如何
	從過期狀態中恢復
- <strong>每次請求均須授權</strong>: 每當提交控制代碼時，重新檢查授權；控制代碼只是名稱，並非憑證
	並非憑證

### 9. AI 專屬安全控制措施
- <strong>提示注入防禦</strong>: 運用 spotlighting、分隔符及資料標記技術部署 Microsoft Prompt Shields
- <strong>防止工具中毒</strong>: 驗證工具中繼資料、監察動態變更，並確認工具完整性
- <strong>模型輸出驗證</strong>: 掃描模型輸出，檢查是否可能洩漏資料、含有有害內容或違反安全政策
- <strong>上下文視窗保護</strong>: 實施控制措施，防止上下文視窗中毒及操縱攻擊

### 10. 工具執行安全
- <strong>執行沙盒</strong>: 在容器化的隔離環境中執行工具，並設定資源限制
- <strong>檔案系統監禁</strong>: 在執行限制前，先將路徑正規化並解析符號連結
  至允許的目錄；路徑參數或資源 URI 並非授權
- <strong>權限分離</strong>: 以所需的最低權限執行工具，並使用獨立的服務帳戶
- <strong>網絡隔離</strong>: 為工具執行環境實施網絡分段
- <strong>執行監察</strong>: 監察工具執行有否異常行為、資源用量及違反安全規定的情況

### 11. 持續安全驗證
- <strong>自動化安全測試</strong>: 將安全測試整合至 CI/及 CD 管道，並使用 GitHub Advanced Security 等工具
- <strong>漏洞管理</strong>: 定期掃描所有相依項目，包括 AI 模型及外部服務
- <strong>滲透測試</strong>: 定期進行專門針對 MCP 實作的安全評估
- <strong>安全程式碼審查</strong>: 對所有與 MCP 相關的程式碼變更，實施強制安全審查

### 12. AI 供應鏈安全
- <strong>元件驗證</strong>: 驗證所有 AI 元件的來源、完整性及安全性 (模型、嵌入向量、API)
- <strong>相依項目管理</strong>: 維護所有軟件及 AI 相依項目的最新清單，並追蹤漏洞
- <strong>可信任的存放庫</strong>: 所有 AI 模型、程式庫及工具均使用經驗證且可信任的來源
- <strong>供應鏈監察</strong>: 持續監察 AI 服務提供者及模型存放庫是否遭到入侵

## 進階安全模式

### 舊有備註

[Roots、Sampling、Logging 及 DCR 已棄用，但並未移除](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
優先使用明確引數、直接呼叫 LLM 提供者 API、stderr、/OpenTelemetry，
以及 CIMD 或預先註冊。保留的協定記錄會按每個請求記錄
`_meta["io.modelcontextprotocol/logLevel"]`，而非 `logging/setLevel`.

### MCP 的零信任架構
- **永不信任，務必驗證**: 對所有 MCP 參與者持續進行驗證
- <strong>微分段</strong>: 透過精細的網絡及身分控制措施隔離 MCP 元件
- <strong>條件式存取</strong>: 實作以風險為本的存取控制，並因應情境及行為調整
- <strong>持續風險評估</strong>: 根據目前的威脅指標動態評估安全狀態

### 保障私隱的 AI 實作
- <strong>資料最小化</strong>: 每項 MCP 操作只公開最低限度的必要資料
- <strong>差分私隱</strong>: 對敏感資料處理採用保障私隱的技術
- <strong>同態加密</strong>: 使用進階加密技術，安全地對加密資料進行運算
- <strong>聯邦學習</strong>: 實施可保留資料本地性及私隱的分散式學習方法

### AI 系統事故回應
- **AI 專屬事故程序**: 制定針對 AI 及 MCP 專屬威脅的事故回應程序
- <strong>自動化回應</strong>: 為常見的 AI 安全事故實施自動化遏制及補救措施  
- <strong>鑑證能力</strong>: 為 AI 系統遭入侵及資料外洩做好鑑證準備
- <strong>復原程序</strong>: 制定從 AI 模型中毒、提示注入攻擊及服務遭入侵中復原的程序

## 實作資源及標準

### 🏔️ 實作安全培訓
- **[MCP Security Summit 工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/)** - 為保護 Azure 中的 MCP 伺服器而設的全面實作工作坊
- **[OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/)** - 參考架構及 OWASP MCP Top 10 實作指引

### MCP 官方文件
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - 現行 MCP 協定規格
- [MCP 安全最佳做法](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - 官方安全指引
- [MCP 授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - HTTP 授權模式
- [MCP 傳輸方式](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - 傳輸要求

### Microsoft 安全方案
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - 進階提示注入防護
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - 全面的 AI 內容篩選
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - 企業身份識別及存取管理
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - 安全管理機密及憑證
- [GitHub Advanced Security](https://github.com/security/advanced-security) - 供應鏈及程式碼安全掃描

### 安全標準及框架
- [OAuth 2.1 安全最佳做法](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - 現行 OAuth 安全指引
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - 網絡應用程式安全風險
- [OWASP Top 10 for LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) - AI 專屬安全風險
- [NIST AI 風險管理框架](https://www.nist.gov/itl/ai-risk-management-framework) - 全面的 AI 風險管理
- [ISO 27001:2022](https://www.iso.org/standard/27001) - 資訊安全管理系統

### 實施指南及教學
- [以 Azure API Management 作為 MCP 身份驗證閘道](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - 企業身份驗證模式
- [Microsoft Entra ID 與 MCP 伺服器](https://den.dev/blog/mcp-server-auth-entra-id-session/) - 身份提供者整合
- [安全令牌儲存實施](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - 令牌管理最佳做法
- [保密 AI](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - 使用機密運算，在使用期間保護資料和模型

### 進階安全資源
- [Microsoft 安全開發生命週期](https://www.microsoft.com/sdl) - 安全開發實務
- [AI 紅隊指引](https://learn.microsoft.com/security/ai-red-team/) - AI 專屬安全測試
- [AI 系統威脅建模](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - AI 威脅建模方法
- [AI 私隱工程](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - 保護私隱的 AI 技術

### 合規及管治
- [AI 的 GDPR 合規](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - AI 系統的私隱合規
- [AI 管治框架](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - 負責任 AI 的實施
- [AI 服務的 SOC 2](https://learn.microsoft.com/compliance/regulatory/offering-soc) - AI 服務供應商的安全控制措施
- [AI 的 HIPAA 合規](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - 醫療保健 AI 合規要求

### DevSecOps 及自動化
- [AI 的 DevSecOps 管道](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - 安全的 AI 開發管道
- [自動化安全測試](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - 持續安全驗證
- [基礎架構即程式碼安全](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - 安全的基礎架構部署
- [AI 的容器安全](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - AI 工作負載容器化安全

### 監察及事件回應  
- [AI 工作負載的 Azure Monitor](https://learn.microsoft.com/azure/azure-monitor/overview) - 全面的監察方案
- [AI 安全事件回應](https://learn.microsoft.com/security/compass/incident-response-playbooks) - AI 專屬事件處理程序
- [AI 系統的 SIEM](https://learn.microsoft.com/azure/sentinel/overview) - 安全資訊及事件管理
- [Microsoft Sentinel 威脅情報](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - 將威脅情報來源整合至安全監察

## 🔄 持續改進

### 緊貼不斷演進的標準
- **MCP 規範更新**: 留意官方 MCP 規範變更及安全公告
- <strong>威脅情報</strong>: 訂閱 AI 安全威脅資訊來源及漏洞資料庫  
- <strong>社群參與</strong>: 參與 MCP 安全社群討論及工作小組
- <strong>定期評估</strong>: 每季進行安全狀況評估，並相應更新實務

### 為 MCP 安全作出貢獻
- <strong>安全研究</strong>: 為 MCP 安全研究及漏洞披露計劃作出貢獻
- <strong>最佳做法分享</strong>: 與社群分享安全實施方案及經驗教訓
- <strong>標準制定</strong>: 參與制定 MCP 規範及建立安全標準
- <strong>工具開發</strong>: 為 MCP 生態系統開發及分享安全工具和程式庫

---

*本文件反映截至 2026 年 9 月 9 日的 MCP 安全最佳做法，
以 MCP 規範為依據 `2026-07-28`。安全實務應定期
檢視，以配合協定及威脅環境的演變.*

## 重點摘要

個別授權每項操作，將外部內容視為不可信，
並在不依賴持有控制代碼的情況下保護狀態。

## 接下來

- 上一頁： [安全課程](./README.md)
- 可選的下一頁： [MCP 安全最佳做法](./mcp-security-best-practices.md)
- 返回： [安全模組概覽](./README.md)
- 繼續核心學習路徑： [簡單身份驗證](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->