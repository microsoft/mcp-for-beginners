# MCPセキュリティ制御

このレッスンは [MCP仕様 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**レベル:** 上級リファレンス。 **所要時間:** セットアップを除き40分。

**前提条件:** まず [セキュリティレッスン](./README.md) と
[セキュリティのベストプラクティスに関するリファレンス](./mcp-security-best-practices.md) を完了してください。
トークンの **audience** は対象サービスを識別し、 **scope** は
許可された操作を指定します。以下の [上級用語](./README.md#terms-for-the-advanced-references)
では、以下で使用するOAuthとリクエストモデルの用語を定義します。YAMLブロックは
説明用ポリシーであり、実行可能な構成ではありません。

## 学習目標

このリファレンスを読むと、次のことができるようになります。

- 要求された操作を、認可、状態、コンテンツ処理の各制御に対応付ける。
- 制御の役割と、別途検証が必要な事項を特定する。

## 制御の使用

最初のレビューでは、セクション1～4（リクエストの認可、トークン、状態、
信頼できないコンテンツ）を読んでください。実際の操作を1つ選び、呼び出し元、
リソース、必要な権限、検証に失敗した場合の動作を記録します。
セクション5～9では、より複雑なシステム向けの追加のプロキシ、分離、サプライチェーン、運用
制御について説明します。

**確認:** 呼び出し元は有効なトークンと、別のユーザーに属するハンドルを持っています。
サーバーはそのユーザーのデータを返せますか？いいえ。認証済みの
呼び出し元がそのハンドルを使用する権限を持つことを確認する必要があります。推測困難なハンドルは
所有権の証明にはなりません。説明用YAMLを本番構成にコピーしないでください。

> **現行標準:** このドキュメントは、
> [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> および公式の
> [MCPセキュリティのベストプラクティス](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

を参照し、 [現行の認可要件](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
とモジュールの [リクエストモデルおよびOAuthチェックリスト](./README.md#secure-the-current-request-model)
と併せてこれらの制御を使用してください。実行可能な [認可サンプル](./samples/cimd-dcr-auth/README.md)
では、最新方式のみのHTTPサーバー処理にSDK 2.4.0を使用しています。

## リクエストの境界

各POSTを個別に認可します。予約済みのリクエスト単位の `_meta`
フィールドと、一致する `MCP-Protocol-Version`, `Mcp-Method`、および該当する
`Mcp-Name` ヘッダーを必須とします。検証する対象は `Host` と、存在する `Origin`であり、
プロキシの背後でも同様です。転送ヘッダーは、明示的に信頼されたプロキシからのものだけを信頼します。
MCPには初期化ハンドシェイク、セッションID、GETイベントエンドポイント、
セッション全体への権限付与はありません。 `2026-07-28`.

機能には `server/discover` を使用します。呼び出し元に依存するキャッシュ結果は
非公開にします。 (`cacheScope: "private"`); `ttlMs` は鮮度を示すものであり、認可を回避する
許可ではありません。結果には `resultType`を使用します。MRTRの再試行には
`inputResponses` および不透明な `requestState` が引き継がれ、元の呼び出しと同じ認可
チェックが必要です。機密状態を改ざん、ユーザー間での再利用、期限切れ、
リプレイから保護します。

Model Context Protocol (MCP) は、従来型のソフトウェアセキュリティとAI固有の脅威の両方に対処するセキュリティ制御を強化し、大きく成熟してきました。このドキュメントでは、OWASP MCP Top 10の枠組みに沿った、安全なMCP実装のための包括的なセキュリティ制御を説明します。

## 🏔️ 実践型セキュリティトレーニング

実践的なセキュリティ実装の経験を得るには、 **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** をお勧めします。これは、「脆弱な状態 → 攻撃 → 修正 → 検証」の手法で、Azure上のMCPサーバーを安全にする包括的なガイド付き演習です。

このドキュメントのすべてのセキュリティ制御は、 **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, に準拠しています。同ガイドでは、OWASP MCP Top 10のリスクに対応するリファレンスアーキテクチャとAzure固有の実装ガイダンスを提供しています。

## <strong>必須のセキュリティ要件</strong>

### **MCP仕様における重大な禁止事項:**

> <strong>禁止</strong>: MCPサーバーは <strong>絶対に</strong> MCPサーバー向けに明示的に発行されていないトークンを受け入れてはなりません
>
> <strong>禁止</strong>: MCPサーバーは <strong>絶対に</strong> 状態ハンドルを所持していることを認証として扱ってはなりません
>
> <strong>必須</strong>: 認可を実装するMCPサーバーは <strong>必ず</strong> すべての受信リクエストを検証しなければなりません
>
> <strong>必須</strong>: 静的なサードパーティーのクライアントIDを使用するMCPプロキシサーバーは
> <strong>必ず</strong> 認可を転送する前に、各MCPクライアントから同意を得なければなりません

---

## 1. <strong>認証と認可の制御</strong>

### **外部IDプロバイダーとの統合**

**MCP仕様では `2026-07-28`** MCPサーバーが認証を
外部IDプロバイダーに委任できます。HTTP
トランスポートの認可はリクエストごとに評価されます。ローカルのstdioサーバーは、
代わりに環境から資格情報を取得します。

**対処するOWASP MCPリスク**: [MCP07 - 不十分な認証と認可](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**セキュリティ上の利点:**
1. <strong>独自認証に伴うリスクの低減</strong>: 独自にIDプロバイダーを実装せずに済みます。ただし、サーバーは引き続きトークンを検証し、権限を適用する必要があります
2. <strong>エンタープライズ級のセキュリティ</strong>: 高度なセキュリティ機能を備えたMicrosoft Entra IDなどの確立されたIDプロバイダーを活用
3. **ID管理の一元化**: ユーザーのライフサイクル管理、アクセス制御、コンプライアンス監査を簡素化
4. <strong>多要素認証</strong>: エンタープライズIDプロバイダーのMFA機能を継承
5. **条件付きアクセス ポリシー**: リスクベースのアクセス制御と適応型認証を活用

**実装要件:**
- <strong>クライアント登録</strong>: Client ID Metadata Documentsまたは
  事前登録を優先します。非推奨のDynamic Client Registrationは、
  互換性のためだけに使用します
- <strong>トークンのオーディエンス検証</strong>: すべてのトークンがMCPサーバー向けに明示的に発行されたことを確認
- <strong>発行者の検証</strong>: トークンの発行者が想定されるIDプロバイダーと一致することを検証
- <strong>署名の検証</strong>: トークンの完全性を暗号学的に検証
- <strong>有効期限の適用</strong>: トークンの有効期間制限を厳格に適用
- <strong>スコープの検証</strong>: トークンに要求された操作に適切な権限が含まれていることを確認
- <strong>ディスカバリー</strong>: RFC 9728 Protected Resource Metadataを公開し、その
  URLを `WWW-Authenticate`で通知します。認可サーバーのメタデータは、未検証のトークンではなく、
  リソースから検出します
- <strong>認可コードフロー</strong>: PKCE **S256**, の使用と、完全一致するリダイレクトURI、および
  RFC 8707 `resource` の認可リクエストとトークンリクエストの両方での使用を必須とする
- <strong>レスポンスの発行者</strong>: RFC 9207の値が存在する場合は、 `iss` 発行者と完全一致することを確認します
  リダイレクト前に記録した発行者と照合します。通知の有無にかかわらず確認し、
  サーバーがサポートを通知していた場合、コード交換前に値がないことを拒否します
- <strong>資格情報のバインド</strong>: 発行者をキーとして登録情報とトークンを保存し、
  認可サーバーを変更する際は新しい登録情報を取得します
- <strong>メタデータの取得</strong>: CIMDと/OAuthの送信先許可リスト、解決済みアドレスの
  検証、リダイレクト時の再検証、サイズと/時間の制限を適用し、SSRFを防止します

### <strong>認可ロジックのセキュリティ</strong>

**重要な制御:**
- <strong>包括的な認可監査</strong>: すべての認可判断箇所を定期的にセキュリティレビューする
- <strong>フェイルセーフな既定値</strong>: 認可ロジックで明確な判断ができない場合はアクセスを拒否する
- <strong>権限の境界</strong>: 異なる権限レベルとリソースアクセスを明確に分離する
- <strong>監査ログ</strong>: セキュリティ監視のために、すべての認可判断を完全に記録する
- <strong>定期的なアクセスレビュー</strong>: ユーザー権限と特権の割り当てを定期的に検証する

## 2. <strong>トークンのセキュリティとパススルー対策</strong>

**対処するOWASP MCPリスク**: [MCP01 - トークンの管理不備と秘密情報の漏えい](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### <strong>トークンのパススルー防止</strong>

**トークンのパススルーは、** 重大なセキュリティリスクがあるため、MCP認可仕様で明示的に禁止されています。

**対処するセキュリティリスク:**
- <strong>制御の回避</strong>: レート制限、リクエスト検証、トラフィック監視などの重要なセキュリティ制御を迂回する
- <strong>説明責任のリスク</strong>: どのクライアントや仲介者が操作を実行したかが不明瞭になり、監査やインシデント調査が困難になる
- <strong>プロキシを介した流出</strong>: 悪意のある攻撃者がサーバーをプロキシとして利用し、不正にデータへアクセスできる
- <strong>信頼境界の違反</strong>: トークンの発行元に関する下流サービスの信頼前提を損なう
- <strong>ラテラルムーブメント</strong>: 複数サービスにまたがる侵害済みトークンにより、攻撃範囲がさらに拡大する

**実装制御:**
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

### <strong>安全なトークン管理パターン</strong>

**ベストプラクティス:**
- <strong>短命トークン</strong>: トークンを頻繁にローテーションして、露出期間を最小限にする
- <strong>ジャストインタイム発行</strong>: 特定の操作に必要な場合にのみトークンを発行する
- <strong>安全な保管</strong>: ハードウェアセキュリティモジュール (HSM) または安全なキーボールトを使用する
- <strong>トークンのバインド</strong>: 対象のMCPに対するトークンのオーディエンスと発行者を検証する
  リソース、クライアント、操作
- <strong>監視とアラート</strong>: トークンの不正使用や不正アクセスのパターンをリアルタイムで検出する

## 3. <strong>アプリケーション状態のセキュリティ制御</strong>

### <strong>状態ハンドルの乗っ取り防止</strong>

**対処する攻撃ベクトル:**
- <strong>ハンドルの推測</strong>: 予測可能な識別子により、別の呼び出し元の状態が漏えいする
- <strong>ユーザー間での再利用</strong>: 盗まれたハンドルが別のIDとともに使用される
- <strong>暗黙的な認可</strong>: ハンドルの所持が誤って
  アクセスの証明として扱われる

**状態ハンドルの制御:**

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

**トランスポートのセキュリティ:**
- **HTTPSの強制**: リモートHTTPトランスポートではHTTPSを必須とする
- <strong>資格情報の処理</strong>: すべてのHTTPリクエストで認可情報を送信して検証する
- **stdioの分離**: ローカルのstdioサーバーを、プロセス分離と
  環境資格情報の制御によって保護する

### <strong>ステートフルとステートレスに関する考慮事項</strong>

MCP `2026-07-28` はプロトコル層ではステートレスです。アプリケーションは、
あるツール呼び出しで明示的なハンドルを返し、後続の呼び出しで通常の引数として
受け取ることで、引き続き状態を保持できます。

- 特定のトランスポート接続に依存せずに状態を保存する。
- 状態ハンドルをサーバー側で認証済みプリンシパルに結び付ける。
- ハンドルは名前として扱い、ベアラー資格情報として扱わない。
- 期限切れのハンドルに対する有効期限と復旧の動作を定義する。

## 4. **AI固有のセキュリティ制御**

**対処するOWASP MCPリスク**:
- [MCP06 - 意図フローのサブバージョン](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - ツールポイズニング](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - コマンドインジェクションと実行](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### <strong>プロンプトインジェクション対策</strong>

**Microsoft Prompt Shieldsの統合:**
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

**実装制御:**

- <strong>入力検証</strong>: 引数に対してスキーマとビジネス上の制約を適用します。
  ツール出力、取得したコンテンツ、メタデータは信頼できないデータとして扱い、指示や権限としては
  決して扱いません
- <strong>コンテンツ境界の定義</strong>: システム指示とユーザーコンテンツを明確に分離する
- <strong>指示の優先順位</strong>: 競合する指示に対する適切な優先順位ルール
- <strong>出力の監視</strong>: 有害または操作された可能性がある出力を検出する

### <strong>ツールポイズニングの防止</strong>

**ツールセキュリティの枠組み:**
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

**動的なツール管理:**
- <strong>承認ワークフロー</strong>: ツールの変更に対するユーザーの明示的な同意
- <strong>ロールバック機能</strong>: 以前のツールバージョンに戻す機能
- <strong>変更の監査</strong>: ツール定義の変更履歴を完全に記録する
- <strong>リスク評価</strong>: ツールのセキュリティ態勢を自動評価する

## 5. **Confused Deputy攻撃の防止**

### **OAuthプロキシのセキュリティ**

**攻撃防止の制御:**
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

**実装要件:**
- <strong>クライアント登録</strong>: 事前登録またはClient ID Metadata
  Documentsを優先します。Dynamic Client Registrationは互換性のための代替手段として扱います
- <strong>ユーザー同意の検証</strong>: 静的なサードパーティークライアントを使用するMCPプロキシは、
  認可を転送する前にクライアントごとの同意を取得する必要があります
- **リダイレクトURIの検証**: リダイレクト先を厳格な許可リスト方式で検証する
- <strong>認可コードの保護</strong>: 短命コードを使い、1回限りの使用を徹底する
- **クライアントIDの検証**: クライアント資格情報とメタデータを堅牢に検証する

## 6. <strong>ツール実行のセキュリティ</strong>

### <strong>サンドボックス化と分離</strong>

**コンテナーによる分離:**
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

**プロセス分離:**
- <strong>プロセスコンテキストの分離</strong>: 各ツール実行を分離されたプロセス空間で行う
- <strong>プロセス間通信</strong>: 検証機能を備えた安全なIPCメカニズム
- <strong>プロセスの監視</strong>: 実行時の動作分析と異常検出
- <strong>リソース制限</strong>: CPU、メモリ、I/O操作に厳格な上限を設定

### <strong>最小権限の実装</strong>

**権限管理:**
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

## 7. <strong>サプライチェーンのセキュリティ制御</strong>

**対処するOWASP MCPリスク**: [MCP04 - ソフトウェアサプライチェーン攻撃と依存関係の改ざん](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### <strong>依存関係の検証</strong>

**包括的なコンポーネントセキュリティ:**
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

### <strong>継続的な監視</strong>

**サプライチェーンの脅威検出:**
- <strong>依存関係の健全性監視</strong>: すべての依存関係について、セキュリティ上の問題を継続的に評価する
- <strong>脅威インテリジェンスの統合</strong>: 新たなサプライチェーンの脅威に関する最新情報をリアルタイムで取得する
- <strong>振る舞い分析</strong>: 外部コンポーネントの異常な振る舞いを検出する
- <strong>自動対応</strong>: 侵害されたコンポーネントを直ちに封じ込める

## 8. <strong>監視と検出の制御</strong>

**対処するOWASP MCPリスク**: [MCP08 - 監査とテレメトリの不足](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **セキュリティ情報イベント管理 (SIEM)**

**包括的なログ記録戦略:**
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

### <strong>リアルタイムの脅威検出</strong>

**行動分析:**
- **ユーザー行動分析 (UBA)**: 通常とは異なるユーザーアクセスパターンの検出
- **エンティティ行動分析 (EBA)**: MCPサーバーとツールの動作の監視
- <strong>機械学習による異常検出</strong>: AIを活用したセキュリティ脅威の特定
- <strong>脅威インテリジェンスとの相関分析</strong>: 観測されたアクティビティと既知の攻撃パターンの照合

## 9. <strong>インシデント対応と復旧</strong>

### <strong>自動対応機能</strong>

**即時対応アクション:**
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

### <strong>フォレンジック機能</strong>

**調査支援:**
- <strong>監査証跡の保全</strong>: 暗号学的完全性を備えた改ざん不可能なログ記録
- <strong>証拠の収集</strong>: 関連するセキュリティ成果物の自動収集
- <strong>タイムラインの再構築</strong>: セキュリティインシデントに至る詳細なイベントの順序
- <strong>影響評価</strong>: 侵害範囲とデータ漏えいの評価

## <strong>セキュリティアーキテクチャの主要原則</strong>

### <strong>多層防御</strong>
- <strong>複数のセキュリティレイヤー</strong>: セキュリティアーキテクチャに単一障害点を設けない
- <strong>冗長な制御</strong>: 重要な機能を保護する重層的なセキュリティ対策
- <strong>フェイルセーフ機構</strong>: システムがエラーや攻撃に遭遇した際の安全な既定値

### <strong>ゼロトラストの実装</strong>
- **決して信頼せず、常に検証する**: すべてのエンティティとリクエストを継続的に検証
- <strong>最小権限の原則</strong>: すべてのコンポーネントに最小限のアクセス権を付与
- <strong>マイクロセグメンテーション</strong>: きめ細かなネットワーク制御とアクセス制御

### <strong>継続的なセキュリティの進化</strong>
- <strong>脅威環境への適応</strong>: 新たな脅威に対処するための定期的な更新
- <strong>セキュリティ制御の有効性</strong>: 制御の継続的な評価と改善
- <strong>仕様への準拠</strong>: 進化するMCPセキュリティ標準との整合

---

## <strong>実装リソース</strong>

### **MCP公式ドキュメント**
- [MCP仕様 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCPセキュリティのベストプラクティス](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP認可仕様](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCPセキュリティリソース**
- [OWASP MCP Azureセキュリティガイド](https://microsoft.github.io/mcp-azure-security-guide/) - Azureでの実装を含むOWASP MCP Top 10の包括的な解説
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - OWASP公式のMCPセキュリティリスク
- [MCPセキュリティサミットワークショップ (Sherpa)](https://azure-samples.github.io/sherpa/) - Azure上のMCPを対象とした実践的なセキュリティトレーニング

### **Microsoftのセキュリティソリューション**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### <strong>セキュリティ標準</strong>
- [OAuth 2.0セキュリティのベストプラクティス (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [大規模言語モデル向けOWASP Top 10](https://genai.owasp.org/)
- [NISTサイバーセキュリティフレームワーク](https://www.nist.gov/cyberframework)

---

> **重要:** これらのセキュリティ制御はMCP仕様を反映しています
> `2026-07-28`。標準は進化し続けるため、必ず次のものを確認してください：
> [最新の公式ドキュメント](https://modelcontextprotocol.io/specification/2026-07-28/)
> 。

## 要点

各信頼境界に適した制御を選び、その実装を検証してください。
サンプルのポリシー一覧は、強制適用の代わりにはなりません。

## 次のステップ

- 前へ： [MCPセキュリティのベストプラクティス](./mcp-security-best-practices.md)
- 戻る： [セキュリティレッスン](./README.md)
- コア学習を続ける： [シンプルな認証](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->