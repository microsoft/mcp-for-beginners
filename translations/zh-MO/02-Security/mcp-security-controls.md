# MCP 安全控制

本課程以 [MCP Specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**程度:** 進階參考。 **預計時間:** 40 分鐘，不包括設定時間。

**先備知識:** 請先完成 [安全課程](./README.md) 以及
[安全最佳實務參考](./mcp-security-best-practices.md) 。
權杖的 <strong>受眾</strong> 識別其預定服務； <strong>範圍</strong> 則指定一項
允許的操作。以下 [進階術語](./README.md#terms-for-the-advanced-references)
定義下文使用的 OAuth 及請求模型術語。YAML 區塊僅為
說明性政策，並非可執行的設定。

## 學習目標

閱讀本參考資料後，你將能夠：

- 將所請求的操作對應至授權、狀態及內容處理控制。
- 識別某項控制的作用，以及仍需獨立驗證的事項。

## 使用這些控制

首次審閱時，請閱讀第 1 至 4 節：請求授權、權杖、狀態，
以及不受信任的內容。選擇一項實際操作，並記錄呼叫方、
資源、所需權限，以及驗證失敗時的處理方式。
第 5 至 9 節涵蓋適用於較複雜系統的額外代理、隔離、供應鏈及營運
控制。

**檢查:** 呼叫方持有有效權杖，以及屬於另一名使用者的控制代碼。
伺服器可以傳回該使用者的資料嗎？不可以。伺服器必須檢查已驗證的
呼叫方是否獲授權使用該控制代碼；難以猜測控制代碼並不能證明其
擁有權。請勿將說明性 YAML 複製到正式環境設定中。

> **現行標準:** 本文件依據
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> 及官方文件
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

請將 [現行授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
以及本模組的 [請求模型及 OAuth 檢查清單](./README.md#secure-the-current-request-model)
與這些控制一併使用。可執行的 [授權範例](./samples/cimd-dcr-auth/README.md)
使用 SDK 2.4.0，並採用僅支援現代 HTTP 的服務方式。

## 請求邊界

逐一授權每個 POST。要求每個請求均包含保留的 `_meta`
欄位及相符的 `MCP-Protocol-Version`, `Mcp-Method`，以及適用的
`Mcp-Name` 標頭。驗證 `Host` 及必須存在的 `Origin`，包括經由
代理的情況；只有在明確受信任的代理中，才可信任轉送標頭。
MCP 沒有初始化交握、工作階段 ID、GET 事件端點，或
工作階段層級的權限授予。 `2026-07-28`.

使用 `server/discover` 管理功能。依呼叫方而異的快取結果應保持
私有 (`cacheScope: "private"`); `ttlMs` 是新鮮度提示，並非繞過授權的許可
。結果使用 `resultType`；MRTR 重試會帶有
`inputResponses` 及不透明的 `requestState` ，並須接受與原始呼叫相同的授權
檢查。保護敏感狀態，避免遭竄改、跨使用者重用、過期及重播。
。

模型上下文協定 (MCP) 已大幅成熟，並加強安全控制，以應對傳統軟件安全及 AI 特有威脅。本文檔提供全面的安全控制，讓安全的 MCP 實作符合 OWASP MCP Top 10 架構。

## 🏔️ 實作安全培訓

如欲親身實作安全措施，我們建議參加 **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** ——這是一趟全面的引導式旅程，透過「易受攻擊 → 利用漏洞 → 修復 → 驗證」方法，在 Azure 上保護 MCP 伺服器。

本文件中的所有安全控制均符合 **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, 該指南提供參考架構，以及針對 OWASP MCP Top 10 風險的 Azure 特定實作指引。

## <strong>強制安全要求</strong>

### **MCP 規範中的關鍵禁令:**

> <strong>禁止</strong>: MCP 伺服器 <strong>不得</strong> 接受任何未明確發行予該 MCP 伺服器的權杖
>
> <strong>禁止</strong>: MCP 伺服器 <strong>不得</strong> 將持有狀態控制代碼視為已通過身份驗證
>
> <strong>必須</strong>: 實作授權的 MCP 伺服器 <strong>必須</strong> 驗證所有傳入請求
>
> <strong>強制要求</strong>: 使用靜態第三方用戶端 ID 的 MCP 代理伺服器
> <strong>必須</strong> 在轉送授權前，取得每個 MCP 用戶端的同意

---

## 1. <strong>身份驗證及授權控制</strong>

### <strong>外部身份提供者整合</strong>

**MCP 規範 `2026-07-28`** 允許 MCP 伺服器委派
身份驗證予外部身份提供者。HTTP
傳輸的授權會按每個請求進行評估；本機 stdio 伺服器則從其環境
取得憑證。

**所應對的 OWASP MCP 風險**: [MCP07 - 身份驗證及授權不足](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**安全效益:**
1. <strong>降低自訂身份驗證風險</strong>: 避免自行實作身份提供者；伺服器仍須驗證權杖並強制執行權限
2. <strong>企業級安全</strong>: 運用 Microsoft Entra ID 等具備進階安全功能的成熟身份提供者
3. <strong>集中式身份管理</strong>: 簡化使用者生命週期管理、存取控制及合規審核
4. <strong>多重因素身份驗證</strong>: 沿用企業身份提供者的 MFA 功能
5. <strong>條件式存取政策</strong>: 受惠於風險為本的存取控制及自適應身份驗證

**實作要求:**
- <strong>用戶端註冊</strong>: 優先使用用戶端 ID 中繼資料文件或
  預先註冊；只在相容性需要時，才使用已棄用的動態用戶端註冊
  。
- <strong>權杖受眾驗證</strong>: 確認所有權杖均明確發行予該 MCP 伺服器
- <strong>發行者驗證</strong>: 驗證權杖發行者是否符合預期的身份提供者
- <strong>簽章驗證</strong>: 以密碼學方式驗證權杖完整性
- <strong>到期時間強制執行</strong>: 嚴格執行權杖有效期限制
- <strong>範圍驗證</strong>: 確保權杖包含所請求操作所需的權限
- <strong>探索</strong>: 發布 RFC 9728 Protected Resource Metadata，並宣告其
  URL 於 `WWW-Authenticate`；從
  資源探索授權伺服器中繼資料，而非從未經驗證的權杖取得
- <strong>授權碼流程</strong>: 要求使用 PKCE **S256**, 精確的重新導向 URI，以及
  RFC 8707 `resource` 均須包含在授權及權杖請求中
- <strong>回應發行者</strong>: 如有 RFC 9207，須將其 `iss` 與發行者完全比對
  比對預先記錄的發行者，即使未有宣告亦然；若伺服器已宣告支援，則須在交換授權碼前拒絕缺少該欄位的情況
  。
- <strong>憑證繫結</strong>: 按發行者儲存註冊資料及權杖；
  變更授權伺服器時，須取得新的註冊資料
- <strong>中繼資料擷取</strong>: 強制執行 CIMD/OAuth 輸出連線允許清單、已解析位址
  驗證、重新驗證重新導向，以及大小/和時間限制，以防止 SSRF

### <strong>授權邏輯安全</strong>

**關鍵控制:**
- <strong>全面授權審核</strong>: 定期審查所有授權決策點的安全性
- <strong>安全失效預設值</strong>: 授權邏輯無法作出明確決定時，拒絕存取
- <strong>權限界限</strong>: 明確區分不同特權層級及資源存取權限
- <strong>審計記錄</strong>: 完整記錄所有授權決策，以供安全監察
- <strong>定期存取審查</strong>: 定期驗證使用者權限及特權配置

## 2. <strong>權杖安全及防止權杖直通控制</strong>

**所應對的 OWASP MCP 風險**: [MCP01 - 權杖管理不當及機密資料外洩](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### <strong>防止權杖直通</strong>

**MCP 授權規範明確禁止** 權杖直通，原因是存在重大安全風險：

**所應對的安全風險:**
- <strong>規避控制</strong>: 繞過速率限制、請求驗證及流量監察等必要安全控制
- <strong>問責風險</strong>: 可能掩蓋執行操作的用戶端及中介者身份，令審計和事故調查更困難
- <strong>透過代理外洩資料</strong>: 讓惡意人士利用伺服器作為代理，未經授權存取資料
- <strong>信任邊界違規</strong>: 破壞下游服務對權杖來源的信任假設
- <strong>橫向移動</strong>: 跨多個服務遭入侵的權杖會擴大攻擊範圍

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

### <strong>安全權杖管理模式</strong>

**最佳實務:**
- <strong>短效權杖</strong>: 透過頻繁輪換權杖，縮短暴露時間
- <strong>按需發行</strong>: 只在特定操作需要時發行權杖
- <strong>安全儲存</strong>: 使用硬件安全模組 (（HSM）) 或安全金鑰保管庫
- <strong>權杖繫結</strong>: 驗證權杖受眾及發行者是否符合預定 MCP
  資源、用戶端及操作
- <strong>監察及警示</strong>: 即時偵測權杖濫用或未經授權的存取模式

## 3. <strong>應用程式狀態安全控制</strong>

### <strong>防止狀態控制代碼劫持</strong>

**所應對的攻擊途徑:**
- <strong>猜測控制代碼</strong>: 可預測的識別碼會暴露另一名呼叫方的狀態
- <strong>跨使用者重用</strong>: 以不同身份使用被盜控制代碼
- <strong>隱式授權</strong>: 錯誤地將持有控制代碼視為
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

**傳輸安全:**
- **強制使用 HTTPS**: 遠端 HTTP 傳輸必須使用 HTTPS
- <strong>憑證處理</strong>: 每個 HTTP 請求均須傳送及驗證授權
- **stdio 隔離**: 透過程序隔離及
  環境憑證控制，保護本機 stdio 伺服器

### <strong>有狀態與無狀態的考量</strong>

MCP `2026-07-28` 在協定層面上是無狀態的。應用程式仍可
透過在一次工具呼叫中傳回明確控制代碼，並在後續呼叫中將其作為普通參數接受，
來維持狀態。

- 獨立於任何單一傳輸連線儲存狀態。
- 在伺服器端將狀態控制代碼繫結至已驗證的主體。
- 將控制代碼視為名稱，而非持有者憑證。
- 為過期控制代碼定義到期及復原處理方式。

## 4. **AI 特定安全控制**

**所應對的 OWASP MCP 風險**:
- [MCP06 - 意圖流程遭篡改](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - 工具投毒](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - 命令注入及執行](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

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

- <strong>輸入驗證</strong>: 對參數強制執行結構描述及業務限制；
  將工具輸出、擷取內容及中繼資料視為不受信任資料，絕不可
  視為指令或權限來源
- <strong>內容邊界定義</strong>: 明確區分系統指令與使用者內容
- <strong>指令層級</strong>: 為相互衝突的指令訂定適當的優先次序規則
- <strong>輸出監察</strong>: 偵測可能有害或遭操控的輸出

### <strong>防止工具投毒</strong>

**工具安全框架:**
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
- <strong>審批工作流程</strong>: 取得使用者對工具修改的明確同意
- <strong>回復功能</strong>: 能夠還原至先前版本的工具
- <strong>變更審計</strong>: 完整記錄工具定義的修改歷史
- <strong>風險評估</strong>: 自動評估工具的安全狀況

## 5. <strong>防止混淆代理人攻擊</strong>

### **OAuth 代理安全**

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
  文件；將動態用戶端註冊視為相容性後備方案
- <strong>使用者同意驗證</strong>: 使用靜態第三方用戶端的 MCP 代理
  ID 必須在轉送授權前取得每個用戶端的同意
- **重新導向 URI 驗證**: 以嚴格的允許清單驗證重新導向目的地
- <strong>授權碼保護</strong>: 使用短效授權碼，並強制其只能使用一次
- <strong>用戶端身份驗證</strong>: 穩健地驗證用戶端憑證及中繼資料

## 6. <strong>工具執行安全</strong>

### <strong>沙盒及隔離</strong>

**以容器為本的隔離:**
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
- <strong>分隔程序環境</strong>: 每次工具執行均在隔離的程序空間中進行
- <strong>程序間通訊</strong>: 使用安全且經驗證的 IPC 機制
- <strong>程序監察</strong>: 執行階段行為分析及異常偵測
- <strong>資源限制</strong>: 為 CPU、記憶體及 I/O 操作設定硬性限制

### <strong>實施最低權限原則</strong>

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

**所應對的 OWASP MCP 風險**: [MCP04 - 軟件供應鏈攻擊及相依項目遭竄改](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### <strong>相依項目驗證</strong>

**全面的元件安全:**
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

### <strong>持續監察</strong>

**供應鏈威脅偵測:**
- <strong>相依項目健康狀況監察</strong>: 持續評估所有相依項目的安全問題
- <strong>威脅情報整合</strong>: 即時更新新興供應鏈威脅資訊
- <strong>行為分析</strong>: 偵測外部元件的異常行為
- <strong>自動化回應</strong>: 即時隔離遭入侵的元件

## 8. <strong>監察及偵測控制</strong>

**所應對的 OWASP MCP 風險**: [MCP08 - 缺乏審計及遙測](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **安全資訊及事件管理 (SIEM)**

**全面記錄策略:**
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
- **用戶行為分析 (UBA)**: 偵測不尋常的用戶存取模式
- **實體行為分析 (EBA)**: 監察 MCP 伺服器及工具的行為
- <strong>機器學習異常偵測</strong>: 以 AI 識別安全威脅
- <strong>威脅情報關聯分析</strong>: 將觀察到的活動與已知攻擊模式進行比對

## 9. <strong>事故回應及復原</strong>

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

### <strong>鑑證能力</strong>

**調查支援:**
- <strong>保留審計追蹤紀錄</strong>: 具備密碼完整性的不可篡改記錄
- <strong>證據收集</strong>: 自動收集相關安全成品
- <strong>重建時間線</strong>: 導致安全事故的詳細事件順序
- <strong>影響評估</strong>: 評估受損範圍及資料外洩情況

## <strong>主要安全架構原則</strong>

### <strong>縱深防禦</strong>
- <strong>多重安全層</strong>: 安全架構中沒有單一故障點
- <strong>備援控制措施</strong>: 為關鍵功能採用重疊的安全措施
- <strong>故障安全機制</strong>: 系統遇到錯誤或攻擊時採用安全的預設設定

### <strong>實施零信任</strong>
- **永不信任，始終驗證**: 持續驗證所有實體及請求
- <strong>最低權限原則</strong>: 為所有元件提供最低限度的存取權限
- <strong>微分段</strong>: 精細的網絡及存取控制

### <strong>持續演進安全措施</strong>
- <strong>適應威脅環境</strong>: 定期更新以應對新興威脅
- <strong>安全控制措施的成效</strong>: 持續評估及改進控制措施
- <strong>規格合規性</strong>: 符合不斷演進的 MCP 安全標準

---

## <strong>實施資源</strong>

### **MCP 官方文件**
- [MCP 規格 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP 安全最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP 授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP 安全資源**
- [OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/) - OWASP MCP 十大風險的全面指南及 Azure 實施方案
- [OWASP MCP 十大風險](https://owasp.org/www-project-mcp-top-10/) - OWASP 官方 MCP 安全風險
- [MCP 安全峰會工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/) - MCP on Azure 實戰安全培訓

### **Microsoft 安全解決方案**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### <strong>安全標準</strong>
- [OAuth 2.0 安全最佳實務 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [大型語言模型 OWASP 十大風險](https://genai.owasp.org/)
- [NIST 網絡安全框架](https://www.nist.gov/cyberframework)

---

> **重要:** 這些安全控制措施反映了 MCP 規格
> `2026-07-28`。請務必參照
> [目前的官方文件](https://modelcontextprotocol.io/specification/2026-07-28/)
> 因為標準仍在不斷演進。

## 重點總結

為每個信任邊界選擇控制措施，然後驗證其實施情況；
範例政策清單不能取代實際執行。

## 下一步

- 上一頁： [MCP 安全最佳實務](./mcp-security-best-practices.md)
- 返回： [安全課程](./README.md)
- 繼續核心學習旅程： [簡單驗證](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->