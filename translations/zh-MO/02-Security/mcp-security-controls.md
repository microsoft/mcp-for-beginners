# MCP 安全控制

本課程以 [MCP Specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**程度:** 進階參考。 **預計時間:** 40 分鐘，不包括設定時間。

**先決條件:** 請先完成 [安全課程](./README.md) 以及
[安全最佳實務參考](./mcp-security-best-practices.md) 。
權杖的 <strong>受眾</strong> 指出其預定服務；而 <strong>範圍</strong> 則指定
允許的操作。以下的 [進階術語](./README.md#terms-for-the-advanced-references)
定義下文使用的 OAuth 及請求模型術語。YAML 區塊僅為
示例政策，並非可執行設定。

## 學習目標

閱讀本參考資料後，你將能夠：

- 將要求的操作對應至授權、狀態及內容處理控制。
- 識別控制的作用，以及仍須獨立驗證的事項。

## 使用控制

初次檢視時，請閱讀第 1–4 節：請求授權、權杖、狀態，
以及不受信任的內容。選擇一項實際操作，並記錄呼叫者、
資源、所需權限，以及驗證失敗時的處理方式。
第 5–9 節涵蓋更複雜系統所需的其他代理、隔離、供應鏈及營運
控制。

**檢查:** 呼叫者持有有效權杖，以及屬於另一名使用者的控制代碼。
伺服器可以傳回該使用者的資料嗎？不可以。伺服器必須檢查已驗證的
呼叫者是否獲授權使用該控制代碼；無法猜中的控制代碼並不能證明
擁有權。請勿將示例 YAML 複製到正式環境設定中。

> **現行標準:** 本文件依據
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> 及官方
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

請同時參照 [現行授權要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
以及本課程的 [請求模型及 OAuth 檢查清單](./README.md#secure-the-current-request-model)
。可執行的 [授權範例](./samples/cimd-dcr-auth/README.md)
使用 SDK 2.4.0，並只採用現代 HTTP 服務方式。

## 請求邊界

逐一授權每個 POST 請求。要求每個請求都包含保留的 `_meta`
欄位及相符的 `MCP-Protocol-Version`, `Mcp-Method`，以及適用的
`Mcp-Name` 標頭。驗證 `Host` 及存在的 `Origin`，包括在
代理後方時；只信任明確指定為受信任代理的轉送標頭。
MCP 不設初始化交握、工作階段 ID、GET 事件端點，亦不設
整個工作階段通用的權限授予。 `2026-07-28`.

使用 `server/discover` 表示功能。將依賴呼叫者的快取結果保持
私密 (`cacheScope: "private"`); `ttlMs` 只是新鮮度提示，並非授權
以繞過授權。結果使用 `resultType`；MRTR 重試會攜帶
`inputResponses` 及不透明的 `requestState` ，並須接受與原始呼叫相同的授權
檢查。保護敏感狀態，避免遭到竄改、
跨使用者重用、逾期及重播。

模型上下文協定 (MCP) 已大幅成熟，並增強了安全控制，以應對傳統軟件安全及 AI 特定威脅。本文為安全的 MCP 實作提供全面的安全控制，並與 OWASP MCP Top 10 框架保持一致。

## 🏔️ 實作安全培訓

如欲獲得實用、親身參與的安全實作經驗，我們建議參加 **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** ——透過「易受攻擊 → 利用漏洞 → 修正 → 驗證」方法，引導你全面學習如何在 Azure 中保護 MCP 伺服器。

本文件中的所有安全控制均符合 **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, ，該指南提供參考架構及針對 OWASP MCP Top 10 風險的 Azure 特定實作指引。

## <strong>強制性安全要求</strong>

### **MCP 規格中的關鍵禁止事項:**

> <strong>禁止</strong>: MCP 伺服器 <strong>不得</strong> 接受任何並非明確為該 MCP 伺服器發出的權杖
>
> <strong>禁止</strong>: MCP 伺服器 <strong>不得</strong> 將持有狀態控制代碼視為已完成驗證
>
> <strong>必須</strong>: 實作授權的 MCP 伺服器 <strong>必須</strong> 驗證所有傳入請求
>
> <strong>強制要求</strong>: 使用靜態第三方用戶端 ID 的 MCP 代理伺服器
> <strong>必須</strong> 在轉送授權之前，取得每個 MCP 用戶端的同意

---

## 1. <strong>驗證與授權控制</strong>

### <strong>外部身分提供者整合</strong>

**MCP 規格 `2026-07-28`** 容許 MCP 伺服器委派
驗證予外部身分提供者。HTTP
傳輸的授權會按每個請求進行評估；本機 stdio 伺服器則從其環境
取得憑證。

**應對的 OWASP MCP 風險**: [MCP07 - 驗證與授權不足](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**安全效益:**
1. <strong>降低自訂驗證風險</strong>: 避免自行實作身分提供者；伺服器仍須驗證權杖並強制執行權限
2. <strong>企業級安全</strong>: 運用 Microsoft Entra ID 等具備進階安全功能的成熟身分提供者
3. <strong>集中式身分管理</strong>: 簡化使用者生命週期管理、存取控制及合規審計
4. <strong>多重因素驗證</strong>: 沿用企業身分提供者的 MFA 功能
5. <strong>條件式存取政策</strong>: 受惠於以風險為本的存取控制及自適應驗證

**實作要求:**
- <strong>用戶端註冊</strong>: 優先使用用戶端 ID 中繼資料文件或
  預先註冊；只在兼容性所需時使用已棄用的動態用戶端註冊
  方式
- <strong>權杖受眾驗證</strong>: 確認所有權杖均明確為 MCP 伺服器發出
- <strong>發行者驗證</strong>: 驗證權杖發行者是否符合預期的身分提供者
- <strong>簽章驗證</strong>: 以密碼學方式驗證權杖完整性
- <strong>到期時間強制執行</strong>: 嚴格強制執行權杖有效期限制
- <strong>範圍驗證</strong>: 確保權杖包含執行所要求操作所需的適當權限
- <strong>探索</strong>: 發佈 RFC 9728 Protected Resource Metadata，並宣告其
  URL 於 `WWW-Authenticate`；從
  資源探索授權伺服器中繼資料，而非從未經驗證的權杖探索
- <strong>授權碼流程</strong>: 要求使用 PKCE **S256**, 精確的重新導向 URI，以及
  RFC 8707 `resource` ，並同時用於授權請求及權杖請求
- <strong>回應發行者</strong>: 如有 RFC 9207 `iss` ，請精確比對其值與發行者
  在重新導向前記錄的值，即使未有宣告亦然；若伺服器已宣告支援，則在交換授權碼前拒絕缺少該值的情況
  當伺服器已宣告支援時，在交換授權碼前拒絕缺少該值的情況
- <strong>憑證綁定</strong>: 按發行者儲存註冊資料及權杖；
  更換授權伺服器時，取得新的註冊資料
- <strong>中繼資料擷取</strong>: 強制執行 CIMD/OAuth 對外連線允許清單，以及已解析地址的
  驗證、重新驗證重新導向，以及大小和/時間限制，以防止 SSRF

### <strong>授權邏輯安全</strong>

**關鍵控制:**
- <strong>全面授權審計</strong>: 定期檢視所有授權決策點的安全性
- <strong>安全失效預設值</strong>: 授權邏輯無法作出明確判斷時，拒絕存取
- <strong>權限邊界</strong>: 清楚區分不同權限級別及資源存取
- <strong>審計記錄</strong>: 完整記錄所有授權決策，以供安全監察
- <strong>定期存取檢視</strong>: 定期驗證使用者權限及特權指派

## 2. <strong>權杖安全與防止權杖直通控制</strong>

**應對的 OWASP MCP 風險**: [MCP01 - 權杖管理不當與機密資料暴露](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### <strong>防止權杖直通</strong>

**MCP 授權規格明確禁止權杖直通** ，原因是此舉會帶來重大安全風險：

**應對的安全風險:**
- <strong>規避控制</strong>: 繞過速率限制、請求驗證及流量監察等必要安全控制
- <strong>問責風險</strong>: 可能模糊執行操作的用戶端及中介者身分，令審計及事件調查更困難
- <strong>基於代理的資料外洩</strong>: 讓惡意行為者利用伺服器作為代理，未經授權存取資料
- <strong>信任邊界違規</strong>: 破壞下游服務對權杖來源的信任假設
- <strong>橫向移動</strong>: 在多個服務中遭入侵的權杖會令攻擊範圍擴大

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
- <strong>短效權杖</strong>: 頻密輪換權杖，以縮短暴露時間
- <strong>按需發行</strong>: 只在特定操作需要時發行權杖
- <strong>安全儲存</strong>: 使用硬件安全模組 (HSM) 或安全金鑰保存庫
- <strong>權杖綁定</strong>: 驗證權杖受眾及發行者是否適用於預定的 MCP
  資源、用戶端及操作
- <strong>監察與警示</strong>: 即時偵測權杖濫用或未經授權的存取模式

## 3. <strong>應用程式狀態安全控制</strong>

### <strong>防止狀態控制代碼遭劫持</strong>

**應對的攻擊途徑:**
- <strong>猜測控制代碼</strong>: 可預測的識別碼會暴露其他呼叫者的狀態
- <strong>跨使用者重用</strong>: 遭竊的控制代碼被用於另一個身分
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
- **強制使用 HTTPS**: 要求遠端 HTTP 傳輸使用 HTTPS
- <strong>憑證處理</strong>: 在每個 HTTP 請求中傳送並驗證授權
- **stdio 隔離**: 透過程序隔離及環境憑證控制
  保護本機 stdio 伺服器

### <strong>有狀態與無狀態的考量</strong>

MCP `2026-07-28` 在協定層面屬於無狀態。應用程式仍可
透過在一次工具呼叫中傳回明確控制代碼，並在之後的呼叫中接收
該控制代碼作為普通引數，來維持狀態。

- 將狀態儲存於獨立於任何單一傳輸連線的位置。
- 在伺服器端將狀態控制代碼綁定至已驗證的主體。
- 將控制代碼視為名稱，而非持有人憑證。
- 為過期控制代碼訂定失效及復原處理方式。

## 4. **AI 特定安全控制**

**應對的 OWASP MCP 風險**:
- [MCP06 - 意圖流程遭操控](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - 工具投毒](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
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

- <strong>輸入驗證</strong>: 強制執行引數結構描述及業務限制；
  將工具輸出、檢索內容及中繼資料視為不受信任的資料，絕不可視為
  指示或權限依據
- <strong>內容邊界定義</strong>: 清楚區分系統指示與使用者內容
- <strong>指示層級</strong>: 訂定妥善的優先次序規則，以處理互相衝突的指示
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
- <strong>審批流程</strong>: 取得使用者明確同意後才修改工具
- <strong>回復功能</strong>: 能夠回復至先前的工具版本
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
- <strong>用戶端註冊</strong>: 優先採用預先註冊或用戶端 ID 中繼資料
  文件；將動態用戶端註冊視為兼容性後備方案
- <strong>使用者同意驗證</strong>: 使用靜態第三方用戶端的 MCP 代理
  ID 必須在轉送授權前取得每個用戶端的同意
- **重新導向 URI 驗證**: 嚴格使用允許清單驗證重新導向目的地
- <strong>授權碼保護</strong>: 使用短效授權碼，並強制每個授權碼只可使用一次
- <strong>用戶端身分驗證</strong>: 穩健地驗證用戶端憑證及中繼資料

## 6. <strong>工具執行安全</strong>

### <strong>沙盒與隔離</strong>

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
- <strong>獨立的程序環境</strong>: 每次工具執行均在隔離的程序空間中進行
- <strong>程序間通訊</strong>: 使用安全的 IPC 機制並進行驗證
- <strong>程序監察</strong>: 執行階段行為分析及異常偵測
- <strong>資源限制</strong>: 對 CPU、記憶體及 I/O 操作設置硬性限制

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

**應對的 OWASP MCP 風險**: [MCP04 - 軟件供應鏈攻擊與依賴項竄改](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### <strong>依賴項驗證</strong>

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
- <strong>依賴項健康狀況監察</strong>: 持續評估所有依賴項是否存在安全問題
- <strong>威脅情報整合</strong>: 即時更新新出現的供應鏈威脅資訊
- <strong>行為分析</strong>: 偵測外部元件的異常行為
- <strong>自動回應</strong>: 立即隔離遭入侵的元件

## 8. <strong>監察與偵測控制</strong>

**應對的 OWASP MCP 風險**: [MCP08 - 缺乏審計與遙測](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **安全資訊與事件管理 (SIEM)**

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
- **使用者行為分析 (UBA)**: 偵測使用者異常的存取模式
- **實體行為分析 (EBA)**: 監察 MCP 伺服器及工具的行為
- <strong>機器學習異常偵測</strong>: 以 AI 識別安全威脅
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

### <strong>鑑證功能</strong>

**調查支援:**
- <strong>保留稽核記錄</strong>: 具備密碼完整性的不可變記錄
- <strong>證據收集</strong>: 自動收集相關安全資料
- <strong>重建時間線</strong>: 詳列導致安全事件的一連串事件
- <strong>影響評估</strong>: 評估受危害範圍及資料外洩情況

## <strong>關鍵安全架構原則</strong>

### <strong>深度防禦</strong>
- <strong>多層安全防護</strong>: 安全架構中不存在單一故障點
- <strong>冗餘控制措施</strong>: 針對關鍵功能採取重疊的安全措施
- <strong>故障安全機制</strong>: 系統遇上錯誤或攻擊時採用安全預設設定

### <strong>實施零信任</strong>
- **永不信任，始終驗證**: 持續驗證所有實體及請求
- <strong>最小權限原則</strong>: 所有元件均只具備最低限度的存取權限
- <strong>微分段</strong>: 精細的網絡及存取控制

### <strong>持續演進安全措施</strong>
- <strong>適應威脅環境變化</strong>: 定期更新以應對新興威脅
- <strong>安全控制措施的成效</strong>: 持續評估並改善控制措施
- <strong>規格遵循</strong>: 符合不斷演進的 MCP 安全標準

---

## <strong>實施資源</strong>

### **MCP 官方文件**
- [MCP 規格 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP 安全最佳實務](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP 授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP 安全資源**
- [OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/) - 全面介紹 OWASP MCP Top 10，並說明 Azure 實施方法
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - OWASP 官方 MCP 安全風險
- [MCP 安全峰會工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/) - MCP on Azure 的實務安全培訓

### **Microsoft 安全解決方案**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### <strong>安全標準</strong>
- [OAuth 2.0 安全最佳實務 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [大型語言模型 OWASP Top 10](https://genai.owasp.org/)
- [NIST 網絡安全框架](https://www.nist.gov/cyberframework)

---

> **重要:** 這些安全控制措施以 MCP 規格為依據
> `2026-07-28`。請務必查閱
> [最新的官方文件](https://modelcontextprotocol.io/specification/2026-07-28/)
> 因為標準仍在不斷演進。

## 重點摘要

為每個信任邊界選擇控制措施，然後驗證其實施情況；
範例政策清單不能取代實際執行。

## 接下來

- 上一頁： [MCP 安全最佳實務](./mcp-security-best-practices.md)
- 返回： [安全課程](./README.md)
- 繼續核心學習路徑： [簡單驗證](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->