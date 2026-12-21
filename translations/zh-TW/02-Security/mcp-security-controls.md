# MCP 安全控制

本課程以 [MCP 規範 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**程度:** 進階參考資料。 **預估時間:** 40 分鐘，不含設定時間。

**先備知識:** 請先完成 [安全性課程](./README.md) 以及
[安全最佳實務參考資料](./mcp-security-best-practices.md) 。
權杖的 <strong>受眾</strong> 會指出其預期服務； <strong>範圍</strong> 則會列出一項
允許的操作。下方使用的 OAuth 和請求模型術語定義於 [進階術語](./README.md#terms-for-the-advanced-references)
。YAML 區塊是
示意政策，而非可執行的設定。

## 學習目標

閱讀本參考資料後，您將能夠：

- 將請求的操作對應至授權、狀態和內容處理控制。
- 辨識控制的作用，以及仍需獨立驗證的事項。

## 使用這些控制

初次檢視時，請閱讀第 1–4 節：請求授權、權杖、狀態
和不受信任的內容。選擇一項實際操作，並記錄呼叫者、
資源、所需權限，以及驗證失敗時的處理方式。
第 5–9 節涵蓋較複雜系統所需的其他 Proxy、隔離、供應鏈及作業
控制。

**檢查:** 呼叫者持有有效權杖，以及屬於另一位使用者的控制代碼。
伺服器可以傳回該使用者的資料嗎？不可以。伺服器必須確認經驗證的
呼叫者獲准使用該控制代碼；無法猜中的控制代碼並不能證明
所有權。請勿將示意用 YAML 複製到正式環境設定中。

> **目前標準:** 本文件參照
> [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> 以及官方
> [MCP 安全最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

請搭配使用 [目前的授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
以及本單元的 [請求模型與 OAuth 檢查清單](./README.md#secure-the-current-request-model)
。可執行的 [授權範例](./samples/cimd-dcr-auth/README.md)
使用 SDK 2.4.0，並僅提供現代 HTTP 服務。

## 請求邊界

分別授權每個 POST。要求每個請求都包含保留的 `_meta`
欄位，且相符的 `MCP-Protocol-Version`, `Mcp-Method`以及適用的
`Mcp-Name` 標頭。驗證 `Host` 以及必須存在的 `Origin`，包括透過
Proxy 時；只有在明確信任的 Proxy 傳送轉送標頭時，才信任這些標頭。
MCP 中沒有初始化交握、工作階段 ID、GET 事件端點，或
整個工作階段通用的權限授予 `2026-07-28`.

使用 `server/discover` 處理功能。將依呼叫者而異的快取結果維持為
私有 (`cacheScope: "private"`); `ttlMs` 是新鮮度提示，而非可
略過授權的依據。結果會使用 `resultType`；MRTR 重試會帶有
`inputResponses` 和不透明的 `requestState` ，且需要與原始呼叫相同的授權
檢查。保護敏感狀態，避免遭竄改、跨使用者重用、過期及重播。
。

模型上下文協定 (MCP) 已大幅成熟，並新增安全控制，以因應傳統軟體安全及 AI 特有威脅。本文件依據 OWASP MCP Top 10 架構，提供完整的安全控制，協助安全實作 MCP。

## 🏔️ 實作型安全訓練

若要透過實作累積安全實作經驗，我們建議參加 **[MCP 安全高峰會工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/)** ——這是一場完整的導引式探索，採用「脆弱 → 利用 → 修復 → 驗證」方法，協助您在 Azure 中保護 MCP 伺服器。

本文件中的所有安全控制皆符合 **[OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/)**, ；該指南提供參考架構，以及針對 OWASP MCP Top 10 風險的 Azure 特定實作指引。

## <strong>強制性安全要求</strong>

### **MCP 規範中的重要禁令:**

> <strong>禁止</strong>: MCP 伺服器 <strong>不得</strong> 接受任何未明確簽發給該 MCP 伺服器的權杖
>
> <strong>禁止</strong>: MCP 伺服器 <strong>不得</strong> 將持有狀態控制代碼視為已完成身分驗證
>
> <strong>必須</strong>: 實作授權的 MCP 伺服器 <strong>必須</strong> 驗證所有傳入請求
>
> <strong>強制要求</strong>: 使用靜態第三方用戶端 ID 的 MCP Proxy 伺服器
> <strong>必須</strong> 在轉送授權前，取得每個 MCP 用戶端的同意

---

## 1. <strong>驗證與授權控制</strong>

### <strong>外部身分識別提供者整合</strong>

**MCP 規範 `2026-07-28`** 允許 MCP 伺服器委派
身分驗證給外部身分識別提供者。HTTP
傳輸的授權會逐一依請求評估；本機 stdio 伺服器則從其環境
取得認證。

**因應的 OWASP MCP 風險**: [MCP07 - 身分驗證與授權不足](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**安全效益:**
1. <strong>降低自訂身分驗證的風險</strong>: 避免自行實作身分識別提供者；伺服器仍必須驗證權杖並強制執行權限
2. <strong>企業級安全性</strong>: 運用 Microsoft Entra ID 等成熟的身分識別提供者及其進階安全功能
3. <strong>集中式身分識別管理</strong>: 簡化使用者生命週期管理、存取控制和合規性稽核
4. <strong>多重要素驗證</strong>: 承襲企業身分識別提供者的 MFA 功能
5. <strong>條件式存取原則</strong>: 運用以風險為基礎的存取控制和自適應驗證

**實作要求:**
- <strong>用戶端註冊</strong>: 優先使用用戶端 ID 中繼資料文件或
  預先註冊；僅為相容性目的使用已棄用的動態用戶端註冊
  。
- <strong>權杖受眾驗證</strong>: 確認所有權杖都是明確簽發給 MCP 伺服器
- <strong>簽發者驗證</strong>: 驗證權杖簽發者是否符合預期的身分識別提供者
- <strong>簽章驗證</strong>: 以密碼學方式驗證權杖完整性
- <strong>到期時間強制執行</strong>: 嚴格強制執行權杖存留時間限制
- <strong>範圍驗證</strong>: 確保權杖包含所請求操作所需的適當權限
- <strong>探索</strong>: 發布 RFC 9728 受保護資源中繼資料，並公告其
  URL 至 `WWW-Authenticate`；從
  資源探索授權伺服器中繼資料，而非從未經驗證的權杖探索
- <strong>授權碼流程</strong>: 要求 PKCE **S256**, 精確的重新導向 URI，以及
  RFC 8707 `resource` 並同時用於授權和權杖請求
- <strong>回應簽發者</strong>: 若有 RFC 9207，請比對其值是否 `iss` 與重新導向前記錄的簽發者完全相符
  即使未公告也要進行比對；若伺服器曾公告支援此功能，則在交換授權碼前
  拒絕缺少此值的請求
- <strong>認證綁定</strong>: 依簽發者儲存註冊資料和權杖；
  變更授權伺服器時，取得新的註冊資料
- <strong>中繼資料擷取</strong>: 強制執行 CIMD/OAuth 對外連線允許清單、解析後位址
  驗證、重新驗證重新導向，以及大小/與時間限制，以防止 SSRF

### <strong>授權邏輯安全性</strong>

**重要控制:**
- <strong>全面的授權稽核</strong>: 定期檢視所有授權決策點的安全性
- <strong>安全失敗預設值</strong>: 授權邏輯無法做出明確決定時，拒絕存取
- <strong>權限界線</strong>: 明確區隔不同權限層級和資源存取
- <strong>稽核記錄</strong>: 完整記錄所有授權決策，以利安全性監控
- <strong>定期存取檢視</strong>: 定期驗證使用者權限和權限指派

## 2. <strong>權杖安全與防止權杖直通控制</strong>

**因應的 OWASP MCP 風險**: [MCP01 - 權杖管理不當與機密資料暴露](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### <strong>防止權杖直通</strong>

**MCP 授權規範明確禁止** 權杖直通，因為它會造成嚴重的安全風險：

**因應的安全風險:**
- <strong>繞過控制</strong>: 繞過速率限制、請求驗證和流量監控等必要安全控制
- <strong>責任歸屬風險</strong>: 可能無法辨識執行動作的用戶端及中介者，導致稽核和事件調查更加困難
- **透過 Proxy 外洩資料**: 讓惡意人士能利用伺服器作為 Proxy，未經授權存取資料
- <strong>違反信任邊界</strong>: 破壞下游服務對權杖來源的信任假設
- <strong>橫向移動</strong>: 跨多個服務遭盜用的權杖會擴大攻擊範圍

**實作控制:**
```yaml
Token Validation Requirements:
  audience_validation: MANDATORY
  issuer_verification: MANDATORY  
  signature_check: MANDATORY
  expiration_enforcement: MANDATORY
  scope_validation: MANDATORY
  
Token Lifecycle Management:
  rotation_frequency: "Short-lived tokens preferred"
  secure_storage: "Azure Key Vault or equivalent"
  transmission_security: "TLS 1.3 minimum"
  replay_protection: "Implemented via nonce/timestamp"
```

### <strong>安全的權杖管理模式</strong>

**最佳實務:**
- <strong>短效權杖</strong>: 頻繁輪替權杖，縮短暴露時間
- <strong>即時簽發</strong>: 僅在特定操作需要時簽發權杖
- <strong>安全儲存</strong>: 使用硬體安全模組 (HSM) 或安全金鑰保存庫
- <strong>權杖綁定</strong>: 驗證權杖的受眾和簽發者是否符合預期的 MCP
  資源、用戶端和操作
- <strong>監控與警示</strong>: 即時偵測權杖濫用或未經授權的存取模式

## 3. <strong>應用程式狀態安全控制</strong>

### <strong>防止狀態控制代碼遭劫持</strong>

**因應的攻擊途徑:**
- <strong>猜測控制代碼</strong>: 可預測的識別碼會暴露其他呼叫者的狀態
- <strong>跨使用者重用</strong>: 遭竊的控制代碼被不同身分使用
- <strong>隱含授權</strong>: 錯誤地將持有控制代碼視為
  存取權的證明

**狀態控制代碼控制:**

```yaml
State Handle Generation:
  randomness_source: "Cryptographically secure RNG"
  entropy_bits: 128 # Minimum recommended
  format: "Base64url encoded"
  predictability: "MUST be non-deterministic"

State Binding:
  user_binding: "Bind server-side to the authenticated principal"
  authorization: "Recheck on every request"
  client_input: "Never trust a client-supplied user ID"
  
State Lifecycle:
  expiration: "Configurable timeout policies"
  rotation: "After privilege escalation events"
  invalidation: "Immediate on security events"
  cleanup: "Automated expired state removal"
```

**傳輸安全性:**
- **強制使用 HTTPS**: 遠端 HTTP 傳輸必須使用 HTTPS
- <strong>認證處理</strong>: 在每個 HTTP 請求中傳送並驗證授權
- **stdio 隔離**: 透過程序隔離及
  環境認證控制來保護本機 stdio 伺服器

### <strong>具狀態與無狀態的考量</strong>

MCP `2026-07-28` 在協定層為無狀態。應用程式仍可
維持狀態，例如在一次工具呼叫中傳回明確的控制代碼，並在之後的呼叫中
將其作為一般引數接受。

- 將狀態獨立儲存，不要繫結至單一傳輸連線。
- 在伺服器端將狀態控制代碼綁定至已驗證的主體。
- 將控制代碼視為名稱，而非持有者認證。
- 為過期控制代碼定義到期和復原行為。

## 4. **AI 專屬安全控制**

**因應的 OWASP MCP 風險**:
- [MCP06 - 意圖流程顛覆](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - 工具污染](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - 命令注入與執行](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### <strong>提示注入防禦</strong>

**整合 Microsoft Prompt Shields:**
```yaml
Detection Mechanisms:
  - "Advanced ML-based instruction detection"
  - "Contextual analysis of external content"
  - "Real-time threat pattern recognition"
  
Protection Techniques:
  - "Spotlighting trusted vs untrusted content"
  - "Delimiter systems for content boundaries"  
  - "Data marking for content source identification"
  
Integration Points:
  - "Azure Content Safety service"
  - "Real-time content filtering"
  - "Threat intelligence updates"
```

**實作控制:**

- <strong>輸入驗證</strong>: 強制執行引數的結構描述和業務限制；
  將工具輸出、擷取的內容和中繼資料視為不受信任的資料，絕不可
  視為指令或權限
- <strong>內容邊界定義</strong>: 明確區隔系統指令和使用者內容
- <strong>指令階層</strong>: 為衝突的指令設定適當的優先順序規則
- <strong>輸出監控</strong>: 偵測可能有害或遭操縱的輸出

### <strong>防止工具遭污染</strong>

**工具安全架構:**
```yaml
Tool Definition Protection:
  validation:
    - "Schema validation against expected formats"
    - "Content analysis for malicious instructions" 
    - "Parameter injection detection"
    - "Hidden instruction identification"
  
  integrity_verification:
    - "Cryptographic hashing of tool definitions"
    - "Digital signatures for tool packages"
    - "Version control with change auditing"
    - "Tamper detection mechanisms"
  
  monitoring:
    - "Real-time change detection"
    - "Behavioral analysis of tool usage"
    - "Anomaly detection for execution patterns"
    - "Automated alerting for suspicious modifications"
```

**動態工具管理:**
- <strong>核准工作流程</strong>: 取得使用者明確同意後才能修改工具
- <strong>復原功能</strong>: 能夠還原至先前的工具版本
- <strong>變更稽核</strong>: 完整記錄工具定義的修改歷程
- <strong>風險評估</strong>: 自動評估工具安全性狀態

## 5. <strong>防止混淆代理人攻擊</strong>

### **OAuth Proxy 安全性**

**攻擊防護控制:**
```yaml
Client Registration:
  preferred_methods:
    - "Pre-registration when client and server have an existing relationship"
    - "Client ID Metadata Documents for clients without prior registration"
  compatibility_fallback:
    - "Dynamic Client Registration only when CIMD is unavailable"
    - "Consent bypass prevention mechanisms"  
    - "Cookie-based consent validation"
    - "Redirect URI strict validation"
    
  authorization_flow:
    - "PKCE implementation (OAuth 2.1)"
    - "State parameter validation"
    - "Authorization code binding"
    - "Nonce verification for ID tokens"
```

**實作要求:**
- <strong>用戶端註冊</strong>: 優先使用預先註冊或用戶端 ID 中繼資料
  文件；將動態用戶端註冊視為相容性備援方案
- <strong>使用者同意驗證</strong>: 使用靜態第三方用戶端的 MCP Proxy
  ID 必須在轉送授權前，取得每個用戶端的同意
- **重新導向 URI 驗證**: 以嚴格的允許清單驗證重新導向目的地
- <strong>授權碼保護</strong>: 使用短效授權碼，並強制只能使用一次
- <strong>用戶端身分驗證</strong>: 穩健地驗證用戶端認證和中繼資料

## 6. <strong>工具執行安全性</strong>

### <strong>沙箱與隔離</strong>

**容器式隔離:**
```yaml
Execution Environment:
  containerization: "Docker/Podman with security profiles"
  resource_limits:
    cpu: "Configurable CPU quotas"
    memory: "Memory usage restrictions"
    disk: "Storage access limitations"
    network: "Network policy enforcement"
  
  privilege_restrictions:
    user_context: "Non-root execution mandatory"
    capability_dropping: "Remove unnecessary Linux capabilities"
    syscall_filtering: "Seccomp profiles for syscall restriction"
    filesystem: "Read-only root with minimal writable areas"
```

**程序隔離:**
- <strong>分隔程序環境</strong>: 每次工具執行皆在隔離的程序空間中進行
- <strong>程序間通訊</strong>: 使用安全且經過驗證的 IPC 機制
- <strong>程序監控</strong>: 執行階段行為分析與異常偵測
- <strong>資源限制</strong>: 對 CPU、記憶體和 I/O 操作設定硬性限制

### <strong>最小權限實作</strong>

**權限管理:**
```yaml
Access Control:
  file_system:
    - "Minimal required directory access"
    - "Canonicalize paths and enforce a filesystem jail, including symlinks"
    - "Read-only access where possible"
    - "Temporary file cleanup automation"
    
  network_access:
    - "Explicit allowlist for external connections"
    - "DNS resolution restrictions" 
    - "Port access limitations"
    - "SSL/TLS certificate validation"
  
  system_resources:
    - "No administrative privilege elevation"
    - "Limited system call access"
    - "No hardware device access"
    - "Restricted environment variable access"
```

## 7. <strong>供應鏈安全控制</strong>

**因應的 OWASP MCP 風險**: [MCP04 - 軟體供應鏈攻擊與相依性竄改](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### <strong>相依性驗證</strong>

**全面的元件安全性:**
```yaml
Software Dependencies:
  scanning: 
    - "Automated vulnerability scanning (GitHub Advanced Security)"
    - "License compliance verification"
    - "Known vulnerability database checks"
    - "Malware detection and analysis"
  
  verification:
    - "Package signature verification"
    - "Checksum validation"
    - "Provenance attestation"
    - "Software Bill of Materials (SBOM)"

AI Components:
  model_verification:
    - "Model provenance validation"
    - "Training data source verification" 
    - "Model behavior testing"
    - "Adversarial robustness assessment"
  
  service_validation:
    - "Third-party API security assessment"
    - "Service level agreement review"
    - "Data handling compliance verification"
    - "Incident response capability evaluation"
```

### <strong>持續監控</strong>

**供應鏈威脅偵測:**
- <strong>相依性健康狀態監控</strong>: 持續評估所有相依性是否存在安全問題
- <strong>威脅情報整合</strong>: 即時取得新興供應鏈威脅的最新資訊
- <strong>行為分析</strong>: 偵測外部元件的異常行為
- <strong>自動化回應</strong>: 立即隔離遭入侵的元件

## 8. <strong>監控與偵測控制</strong>

**因應的 OWASP MCP 風險**: [MCP08 - 缺乏稽核與遙測](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **資安資訊與事件管理 (SIEM)**

**全面性記錄策略:**
```yaml
Authentication Events:
  - "All authentication attempts (success/failure)"
  - "Token issuance and validation events"
  - "Application state handle creation, expiry, and revocation"
  - "Authorization decisions and policy evaluations"

Tool Execution:
  - "Tool name and authorization outcome, with sensitive parameters redacted"
  - "Execution duration and resource usage"
  - "Content analysis outcome without raw sensitive output"
  - "Error conditions and exception handling"

Security Events:
  - "Potential prompt injection attempts"
  - "Tool poisoning detection events"
  - "Cross-principal state handle use"
  - "Unusual access patterns and anomalies"
```

### <strong>即時威脅偵測</strong>

**行為分析:**
- **使用者行為分析 (UBA)**: 偵測異常的使用者存取模式
- **實體行為分析 (EBA)**: 監控 MCP 伺服器與工具的行為
- <strong>機器學習異常偵測</strong>: 由 AI 驅動的安全威脅識別
- <strong>威脅情報關聯分析</strong>: 將觀察到的活動與已知攻擊模式進行比對

## 9. <strong>事件回應與復原</strong>

### <strong>自動化回應功能</strong>

**即時回應措施:**
```yaml
Threat Containment:
  access_containment:
    - "Revoke affected credentials and application state handles"
    - "Account lockout procedures"
    - "Access privilege revocation"
  
  system_isolation:
    - "Network segmentation activation"
    - "Service isolation protocols"
    - "Communication channel restriction"

Recovery Procedures:
  credential_rotation:
    - "Automated token refresh"
    - "API key regeneration"
    - "Certificate renewal"
  
  system_restoration:
    - "Clean state restoration"
    - "Configuration rollback"
    - "Service restart procedures"
```

### <strong>鑑識功能</strong>

**調查支援:**
- <strong>稽核軌跡保存</strong>: 具密碼學完整性的不可竄改記錄
- <strong>證據蒐集</strong>: 自動蒐集相關安全性成品
- <strong>時間軸重建</strong>: 導致安全事件的詳細事件順序
- <strong>影響評估</strong>: 評估遭入侵範圍與資料暴露情形

## <strong>關鍵安全架構原則</strong>

### <strong>縱深防禦</strong>
- <strong>多重安全防護層</strong>: 安全架構中不存在單一故障點
- <strong>備援控制措施</strong>: 關鍵功能採用重疊的安全措施
- <strong>故障安全機制</strong>: 系統遇到錯誤或攻擊時採用安全預設值

### <strong>零信任實作</strong>
- **永不信任，始終驗證**: 持續驗證所有實體與要求
- <strong>最小權限原則</strong>: 所有元件皆僅具備最低限度的存取權限
- <strong>微分段</strong>: 細緻的網路與存取控制

### <strong>持續演進安全性</strong>
- <strong>因應威脅態勢變化</strong>: 定期更新以因應新興威脅
- <strong>安全控制措施的有效性</strong>: 持續評估並改善控制措施
- <strong>規格遵循</strong>: 與持續演進的 MCP 安全標準保持一致

---

## <strong>實作資源</strong>

### **MCP 官方文件**
- [MCP 規格 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP 安全性最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP 授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP 安全資源**
- [OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/) - 涵蓋完整的 OWASP MCP Top 10 與 Azure 實作
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - OWASP 官方 MCP 安全風險
- [MCP Security Summit 工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/) - MCP on Azure 的實作安全訓練

### **Microsoft 安全性解決方案**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### <strong>安全標準</strong>
- [OAuth 2.0 安全性最佳實務 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP 大型語言模型十大風險](https://genai.owasp.org/)
- [NIST 網路安全框架](https://www.nist.gov/cyberframework)

---

> **重要:** 這些安全控制措施反映了 MCP 規格
> `2026-07-28`。請務必對照
> [目前的官方文件](https://modelcontextprotocol.io/specification/2026-07-28/)
> 因為標準持續演進。

## 重點摘要

為每個信任邊界選擇控制措施，然後驗證實作；
範例政策清單不能取代實際強制執行。

## 接下來

- 上一頁： [MCP 安全性最佳實務](./mcp-security-best-practices.md)
- 返回： [安全性課程](./README.md)
- 繼續核心學習路徑： [簡易驗證](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->