# MCP 安全快速參考

本課程依據 [MCP 規範 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**程度:** 中級參考資料。 **預估時間:** 30 分鐘，不含
設定時間。

**先備條件:** 請先完成 [安全課程](./README.md) 。
權杖的 <strong>受眾</strong> 會識別其預定服務；其 <strong>範圍</strong>
則會列出允許的操作。請參閱 [進階術語](./README.md#terms-for-the-advanced-references)
以了解 OAuth 和請求相關術語。

## 學習目標

閱讀本參考資料後，您將能夠：

- 辨識工具的驗證、授權和輸入處理檢查項目。
- 說明為何狀態代碼或內容篩選器不會授予權限。

## 如何使用本參考資料

初次檢視時，請著重於強制控制措施、輸入驗證、
驗證及應用程式狀態。其餘章節是較複雜部署的選用
建議，而非您必須安裝的產品清單。
例如，若工具會讀取檔案，請確認呼叫者有權讀取該檔案，
且解析後的路徑仍位於允許的目錄內。

**檢查:** 不可預測的檔案代碼是否足以授權讀取？
不夠。每次請求都要驗證呼叫者及其對該特定檔案的存取權。
請參閱 [控制措施參考資料](./mcp-security-controls.md) 以進一步檢視。

本指南全面概述了以下系統的重要安全最佳實務：
實作 Model Context Protocol (MCP) ，依據
**MCP 規範 2026-07-28** 和現行業界標準。這些
實務涵蓋傳統安全疑慮，以及
MCP 部署中特有的 AI 威脅。

請以 [MCP `2026-07-28` 規範](https://modelcontextprotocol.io/specification/2026-07-28/),
[授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
以及 [官方安全指引](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
作為協定要求的依據。

## 目前的請求模型

每次請求都要傳送保留的協定版本、用戶端識別和功能
`_meta` 。HTTP 也要求 `MCP-Protocol-Version`,
`Mcp-Method`，而具名操作則須使用 `Mcp-Name` ；此處 `server/discover`;
沒有交握或協定工作階段。派送前請驗證 Host 和 Origin。使用
以及私人快取提示來處理依呼叫者而異的資料。 `resultType` 。

使用 MRTR 處理額外輸入，對每次重試重新授權，並將受保護的
`requestState` 內容綁定至其主體、操作和到期時間。將工具輸出和
資源文字視為不受信任的資料。使用明確引數和綁定主體的
代碼來管理應用程式狀態，而非使用連線。請參閱
[完整的請求模型檢查清單](./README.md#secure-the-current-request-model)
和 [授權範例](./samples/cimd-dcr-auth/README.md).

## 關鍵安全要求

### 強制安全控制措施 (MUST 要求)

1. <strong>權杖驗證</strong>: MCP 伺服器 **MUST NOT** 接受任何非明確簽發給 MCP 伺服器本身的權杖
2. <strong>授權驗證</strong>: 實作授權的 MCP 伺服器 **MUST** 驗證所有傳入請求
3. <strong>使用者同意</strong>: 使用靜態第三方用戶端 ID 的 MCP Proxy 伺服器 **MUST** 在轉送授權流程前，取得每個 MCP 用戶端的明確同意
4. <strong>狀態代碼安全</strong>: MCP 伺服器 **MUST NOT** 將持有
	應用程式狀態代碼視為驗證，並且 **MUST** 授權每個
	使用該代碼的請求

## 核心安全實務

### 1. 輸入驗證與清理
- <strong>輸入驗證</strong>: 依據結構描述和業務規則驗證工具引數。將擷取的內容視為不受信任；單靠驗證無法防止所有提示注入。
- <strong>參數結構描述強制執行</strong>: 對所有工具參數和 API 輸入實作嚴格的 JSON 結構描述驗證
- <strong>內容篩選</strong>: 視情況使用 Microsoft Prompt Shields 和 Azure Content Safety 等偵測工具；通過檢查不代表內容一定安全
- <strong>輸出清理</strong>: 在將所有模型輸出呈現給使用者或下游系統之前，先進行驗證和清理

### 2. 精進驗證與授權  
- <strong>外部身分識別提供者</strong>: 將驗證委派給成熟的身分識別提供者 (Microsoft Entra ID、OAuth 2.1 提供者) 而非自行實作驗證
- <strong>用戶端註冊</strong>: 優先使用 Client ID Metadata Documents 或預先註冊；僅為相容性而使用已棄用的 Dynamic Client Registration
- **OAuth 探索**: 發布 RFC 9728 資源中繼資料和
  `resource_metadata` 挑戰。將 RFC 8707 `resource` 納入
  授權和權杖請求
- **PKCE 與回應驗證**: 使用 S256。若存在 RFC 9207，請驗證其值 `iss`
  ，即使未公告支援，也要在權杖交換前精確比對；
  若支援已公告，則拒絕缺少 `iss` 的情況
- <strong>以發行者為鍵的憑證</strong>: 將註冊資料和權杖綁定至發行者；
  變更授權伺服器時重新註冊
- <strong>中繼資料擷取</strong>: 套用 CIMD 身分/重新導向驗證和 SSRF
  控制措施，涵蓋解析後的位址、重新導向、DNS 變更、大小和逾時
- <strong>細緻權限</strong>: 依循最低權限原則，實作細緻且專屬於工具的權限
- <strong>權杖生命週期管理</strong>: 使用效期短的存取權杖，並安全輪替及正確驗證受眾
- <strong>多重要素驗證</strong>: 要求人類管理員使用 MFA；服務工作負載則使用適當的非互動式憑證

### 3. 安全通訊協定
- <strong>傳輸層安全性</strong>: 使用 HTTPS，並妥善驗證憑證
	以進行遠端 HTTP MCP 通訊；本機 stdio 伺服器則使用程序隔離和環境
	憑證
- <strong>端對端加密</strong>: 為傳輸中和靜態的高度敏感資料實作額外的加密層
- <strong>憑證管理</strong>: 妥善管理憑證生命週期，並採用自動續約流程
- <strong>協定版本強制執行</strong>: 使用 MCP `2026-07-28`，每個請求都納入必要的
	版本中繼資料，並拒絕不支援的版本

### 4. 進階速率限制與資源保護
- <strong>多層速率限制</strong>: 依使用者、憑證、
  操作、工具和資源實作速率限制，以防止濫用
- <strong>自適性速率限制</strong>: 使用會根據使用模式和威脅指標調整的機器學習式速率限制
- <strong>資源配額管理</strong>: 為運算資源、記憶體使用量和執行時間設定適當限制
- **DDoS 防護**: 部署完整的 DDoS 防護和流量分析系統

### 5. 全面的記錄與監控
- <strong>結構化稽核記錄</strong>: 為所有 MCP 操作、工具執行和安全事件建立詳細且可搜尋的記錄
- <strong>即時安全監控</strong>: 為 MCP 工作負載部署具備 AI 異常偵測功能的 SIEM 系統
- <strong>符合隱私規範的記錄</strong>: 記錄安全事件，同時遵守資料隱私要求和法規
- <strong>事件回應整合</strong>: 將記錄系統連接至自動化事件回應工作流程

### 6. 強化安全儲存實務
- <strong>硬體安全模組</strong>: 使用由 HSM 支援的金鑰儲存 (Azure Key Vault、AWS CloudHSM) 以執行關鍵密碼編譯操作
- <strong>加密金鑰管理</strong>: 妥善輪替、區隔加密金鑰，並管理其存取控制
- <strong>機密管理</strong>: 將所有 API 金鑰、權杖和憑證存放在專用的機密管理系統
- <strong>資料分類</strong>: 依敏感度分類資料，並套用適當的保護措施

### 7. 進階權杖管理
- <strong>防止權杖轉送</strong>: 明確禁止規避安全控制措施的權杖轉送模式
- <strong>受眾驗證</strong>: 一律確認權杖的受眾宣告符合預定的 MCP 伺服器身分
- <strong>以宣告為基礎的授權</strong>: 根據權杖宣告和使用者屬性實作細緻授權
- <strong>權杖綁定</strong>: 驗證權杖的目標是否為預定的 MCP 資源，並在伺服器端
	將應用程式狀態代碼綁定至已驗證的主體

### 8. 安全的應用程式狀態

- <strong>加密狀態代碼</strong>: 產生不透明且非決定性的代碼
	以供跨請求使用的狀態
- <strong>使用者專屬綁定</strong>: 在伺服器端將每個代碼綁定至已驗證的
	主體；不要信任用戶端提供的使用者 ID
- <strong>生命週期控制</strong>: 讓代碼到期並撤銷，並定義呼叫者如何
	從過期狀態復原
- <strong>每次請求都進行授權</strong>: 每當呈現代碼時，重新檢查授權；
	代碼只是名稱，不是憑證

### 9. AI 專屬安全控制措施
- <strong>提示注入防禦</strong>: 運用聚焦、分隔符和資料標記技術部署 Microsoft Prompt Shields
- <strong>防止工具投毒</strong>: 驗證工具中繼資料、監控動態變更，並確認工具完整性
- <strong>模型輸出驗證</strong>: 掃描模型輸出，找出可能的資料外洩、有害內容或違反安全原則的情況
- <strong>上下文視窗防護</strong>: 實作控制措施，以防止上下文視窗遭到投毒和操縱攻擊

### 10. 工具執行安全
- <strong>執行沙箱</strong>: 在容器化的隔離環境中執行工具，並設定資源限制
- <strong>檔案系統監牢</strong>: 在強制執行前，將路徑正規化並解析符號連結
  ；路徑參數或資源 URI 並不代表已獲授權
- <strong>權限分離</strong>: 以最低必要權限執行工具，並使用不同的服務帳戶
- <strong>網路隔離</strong>: 為工具執行環境實作網路區隔
- <strong>執行監控</strong>: 監控工具執行是否有異常行為、資源使用情形和安全違規

### 11. 持續安全驗證
- <strong>自動化安全測試</strong>: 將安全測試整合至 CI/CD 管線，並使用 GitHub Advanced Security 等工具
- <strong>弱點管理</strong>: 定期掃描所有相依項目，包括 AI 模型和外部服務
- <strong>滲透測試</strong>: 定期進行專門針對 MCP 實作的安全評估
- <strong>安全程式碼檢視</strong>: 對所有 MCP 相關程式碼變更實施強制安全檢視

### 12. AI 供應鏈安全
- <strong>元件驗證</strong>: 驗證所有 AI 元件的來源、完整性和安全性 (模型、嵌入、API)
- <strong>相依性管理</strong>: 維護所有軟體和 AI 相依項目的最新清單，並追蹤弱點
- <strong>受信任的儲存庫</strong>: 為所有 AI 模型、程式庫和工具使用經驗證且受信任的來源
- <strong>供應鏈監控</strong>: 持續監控 AI 服務提供者和模型儲存庫是否遭到入侵

## 進階安全模式

### 舊版備註

[Roots、Sampling、Logging 和 DCR 已棄用，但並未移除](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
優先使用明確引數、直接呼叫 LLM 提供者 API、stderr、/OpenTelemetry，
以及 CIMD 或預先註冊。保留的協定記錄使用每個請求的
`_meta["io.modelcontextprotocol/logLevel"]`，而非 `logging/setLevel`.

### 適用於 MCP 的零信任架構
- **永不信任，一律驗證**: 對所有 MCP 參與者實施持續驗證
- <strong>微區隔</strong>: 使用細緻的網路和身分控制措施隔離 MCP 元件
- <strong>條件式存取</strong>: 實作以風險為基礎的存取控制，並依情境和行為調整
- <strong>持續風險評估</strong>: 根據目前的威脅指標動態評估安全態勢

### 保護隱私的 AI 實作
- <strong>資料最小化</strong>: 每項 MCP 操作僅暴露最低限度的必要資料
- <strong>差分隱私</strong>: 為敏感資料處理實作保護隱私的技術
- <strong>同態加密</strong>: 使用進階加密技術，以安全地運算加密資料
- <strong>聯邦式學習</strong>: 實作能保留資料在地性和隱私的分散式學習方法

### AI 系統的事件回應
- **AI 專屬事件處理程序**: 制定專門因應 AI 和 MCP 特有威脅的事件回應程序
- <strong>自動化回應</strong>: 為常見的 AI 安全事件實作自動化圍堵和修復  
- <strong>鑑識能力</strong>: 做好準備，以便鑑識 AI 系統遭入侵和資料外洩事件
- <strong>復原程序</strong>: 制定復原程序，以因應 AI 模型投毒、提示注入攻擊和服務遭入侵事件

## 實作資源與標準

### 🏔️ 實作安全訓練
- **[MCP Security Summit 工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/)** - 全面的實作工作坊，教您保護 Azure 中的 MCP 伺服器
- **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** - 參考架構及 OWASP MCP Top 10 實作指引

### MCP 官方文件
- [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - 最新的 MCP 通訊協定規範
- [MCP 安全最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - 官方安全指引
- [MCP 授權規範](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - HTTP 授權模式
- [MCP 傳輸](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - 傳輸要求

### Microsoft 安全性解決方案
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - 進階提示注入防護
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - 全面的 AI 內容篩選
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - 企業身分識別和存取管理
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - 安全的機密和憑證管理
- [GitHub Advanced Security](https://github.com/security/advanced-security) - 供應鏈和程式碼安全性掃描

### 安全標準與架構
- [OAuth 2.1 安全最佳實務](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - 最新的 OAuth 安全指引
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Web 應用程式安全風險
- [OWASP Top 10 for LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) - AI 專屬安全風險
- [NIST AI 風險管理架構](https://www.nist.gov/itl/ai-risk-management-framework) - 全面的 AI 風險管理
- [ISO 27001:2022](https://www.iso.org/standard/27001) - 資訊安全管理系統

### 實作指南與教學
- [將 Azure API Management 作為 MCP 驗證閘道](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - 企業驗證模式
- [搭配 MCP 伺服器使用 Microsoft Entra ID](https://den.dev/blog/mcp-server-auth-entra-id-session/) - 身分識別提供者整合
- [安全權杖儲存實作](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - 權杖管理最佳實務
- [機密 AI](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - 使用機密運算，在使用期間保護資料和模型

### 進階安全性資源
- [Microsoft 安全性開發生命週期](https://www.microsoft.com/sdl) - 安全開發實務
- [AI 紅隊指引](https://learn.microsoft.com/security/ai-red-team/) - AI 專屬安全性測試
- [AI 系統威脅模型](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - AI 威脅建模方法
- [AI 隱私工程](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - 保護隱私的 AI 技術

### 法規遵循與治理
- [AI 的 GDPR 法規遵循](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - AI 系統的隱私法規遵循
- [AI 治理架構](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - 負責任 AI 的實作
- [AI 服務的 SOC 2](https://learn.microsoft.com/compliance/regulatory/offering-soc) - AI 服務提供者的安全性控制措施
- [AI 的 HIPAA 法規遵循](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - 醫療保健 AI 的法規遵循要求

### DevSecOps 與自動化
- [AI 的 DevSecOps 管線](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - 安全的 AI 開發管線
- [自動化安全性測試](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - 持續驗證安全性
- [基礎架構即程式碼安全性](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - 安全部署基礎架構
- [AI 的容器安全性](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - AI 工作負載容器化安全性

### 監控與事件回應  
- [AI 工作負載的 Azure Monitor](https://learn.microsoft.com/azure/azure-monitor/overview) - 全面的監控解決方案
- [AI 安全性事件回應](https://learn.microsoft.com/security/compass/incident-response-playbooks) - AI 專屬事件處理程序
- [AI 系統的 SIEM](https://learn.microsoft.com/azure/sentinel/overview) - 安全性資訊與事件管理
- [Microsoft Sentinel 威脅情報](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - 將威脅情報摘要整合至安全性監控

## 🔄 持續改進

### 掌握不斷演變的標準
- **MCP 規格更新**: 追蹤 MCP 官方規格變更和安全性公告
- <strong>威脅情報</strong>: 訂閱 AI 安全性威脅摘要和弱點資料庫  
- <strong>社群參與</strong>: 參與 MCP 安全性社群討論和工作小組
- <strong>定期評估</strong>: 每季評估安全性態勢，並據此更新實務做法

### 為 MCP 安全性做出貢獻
- <strong>安全性研究</strong>: 為 MCP 安全性研究和弱點揭露計畫做出貢獻
- <strong>最佳實務分享</strong>: 與社群分享安全性實作和經驗教訓
- <strong>標準制定</strong>: 參與 MCP 規格制定和安全性標準建立
- <strong>工具開發</strong>: 為 MCP 生態系統開發並分享安全性工具和程式庫

---

*本文件反映截至 2026 年 9 月 9 日的 MCP 安全性最佳實務，
依據 MCP 規格 `2026-07-28`。應定期
檢視安全性實務，因應通訊協定和威脅態勢的演變.*

## 重點整理

分別授權每項操作，將外部內容視為不受信任，
並在不依賴持有控制代碼的情況下保護狀態。

## 接下來

- 上一頁： [安全性課程](./README.md)
- 選讀下一頁： [MCP 安全性最佳實務](./mcp-security-best-practices.md)
- 返回： [安全性模組概覽](./README.md)
- 繼續核心學習路徑： [簡易驗證](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->