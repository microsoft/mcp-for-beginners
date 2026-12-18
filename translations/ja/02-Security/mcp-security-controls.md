# MCP セキュリティ制御

このレッスンの対象は [MCP 仕様 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**レベル:** 上級者向けリファレンス。 **所要時間:** セットアップを除き40分。

**前提条件:** まず [セキュリティレッスン](./README.md) と
[セキュリティのベストプラクティスのリファレンス](./mcp-security-best-practices.md) を完了してください。
トークンの **audience（対象者）** は、トークンが使用される対象サービスを示します。 **scope（スコープ）** は、
許可された操作を示します。以下の [上級者向け用語](./README.md#terms-for-the-advanced-references)
では、以下で使用する OAuth とリクエストモデルの用語を定義します。YAML ブロックは
説明用のポリシーであり、実行可能な設定ではありません。

## 学習目標

このリファレンスを読めば、次のことができるようになります。

- 要求された操作を、認可、状態、コンテンツ処理の各制御に対応付ける。
- 各制御の役割と、独立して検証する必要がある事項を特定する。

## 制御の使用

最初のレビューでは、セクション1～4（リクエスト認可、トークン、状態、
信頼できないコンテンツ）を読みます。実際の操作を選び、呼び出し元、
リソース、必要な権限、検証に失敗した場合の動作を記録します。
セクション5～9では、より複雑なシステム向けの追加のプロキシ、分離、サプライチェーン、運用上の
制御を扱います。

**確認:** 呼び出し元が有効なトークンを持ち、別のユーザーに属するハンドルを指定しています。
サーバーはそのユーザーのデータを返せますか？いいえ。認証済みの
呼び出し元がそのハンドルを使用する権限を持つことを確認しなければなりません。推測困難なハンドルも、
所有権の証明にはなりません。説明用 YAML を本番環境の設定にコピーしないでください。

> **現行標準:** このドキュメントは、
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> および公式の
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

を反映しています。 [現行の認可要件](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
と、このモジュールの [リクエストモデルおよび OAuth チェックリスト](./README.md#secure-the-current-request-model)
も併せて参照してください。実行可能な [認可サンプル](./samples/cimd-dcr-auth/README.md)
では、最新方式のみの HTTP サーバー処理に SDK 2.4.0 を使用しています。

## リクエスト境界

各 POST を個別に認可します。予約済みのリクエストごとの `_meta`
フィールドと、一致する `MCP-Protocol-Version`, `Mcp-Method`を必須とし、該当する
`Mcp-Name` ヘッダーを検証します。 `Host` また、存在する `Origin`も検証します。
プロキシの背後でも同様です。転送ヘッダーを信頼するのは、明示的に信頼したプロキシからのものに限ります。
MCP には、初期化ハンドシェイク、セッション ID、GET イベントエンドポイント、
セッション全体に適用される権限付与はありません。 `2026-07-28`.

機能には `server/discover` を使用します。呼び出し元に依存するキャッシュ済みの結果は
非公開に保ちます。 (`cacheScope: "private"`); `ttlMs` は鮮度のヒントであり、認可を回避するための許可ではありません。結果には
が使用されます。 `resultType`MRTR の再試行には
`inputResponses` と不透明な `requestState` が含まれ、元の呼び出しと同じ認可
チェックが必要です。機密状態を改ざん、他ユーザーによる再利用、期限切れ、
リプレイから保護します。

Model Context Protocol (（MCP）) は大きく成熟し、従来型ソフトウェアのセキュリティと AI 固有の脅威の両方に対処する強化されたセキュリティ制御が導入されています。このドキュメントでは、OWASP MCP Top 10 フレームワークに準拠した、安全な MCP 実装のための包括的なセキュリティ制御を紹介します。

## 🏔️ 実践的なセキュリティトレーニング

実践的なセキュリティ実装の経験を積むには、次のワークショップをお勧めします。 **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** —「脆弱性のある状態 → 悪用 → 修正 → 検証」の手法で、Azure 上の MCP サーバーを安全にするための包括的なガイド付き演習です。

このドキュメントのすべてのセキュリティ制御は、次の資料に準拠しています。 **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, このガイドでは、OWASP MCP Top 10 のリスクに対処するためのリファレンスアーキテクチャと Azure 固有の実装ガイダンスを提供しています。

## <strong>必須のセキュリティ要件</strong>

### **MCP 仕様で禁止されている重要事項:**

> <strong>禁止</strong>: MCP サーバーは **明示的に MCP サーバー向けに発行されていないトークンを** 受け入れてはなりません。
>
> <strong>禁止</strong>: MCP サーバーは <strong>状態ハンドルを所持していることを</strong> 認証として扱ってはなりません。
>
> <strong>必須</strong>: 認可を実装する MCP サーバーは、 <strong>すべての受信リクエストを</strong> 検証しなければなりません。
>
> <strong>必須</strong>: 静的なサードパーティーのクライアント ID を使用する MCP プロキシサーバーは、
> **認可を転送する前に、各 MCP クライアントの同意を** 取得しなければなりません。

---

## 1. <strong>認証と認可の制御</strong>

### **外部 ID プロバイダーとの統合**

**MCP 仕様では、 `2026-07-28`** MCP サーバーが認証を
外部 ID プロバイダーに委任できます。HTTP
トランスポートの認可はリクエストごとに評価されます。ローカルの stdio サーバーは、
代わりに環境から認証情報を取得します。

**対処する OWASP MCP リスク**: [MCP07 - 不十分な認証と認可](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**セキュリティ上の利点:**
1. <strong>独自認証に伴うリスクを軽減</strong>: 独自の ID プロバイダーを実装する必要がありません。ただし、サーバーは引き続きトークンを検証し、権限を適用する必要があります。
2. <strong>エンタープライズ級のセキュリティ</strong>: 高度なセキュリティ機能を備えた Microsoft Entra ID などの確立された ID プロバイダーを活用します。
3. **ID 管理の一元化**: ユーザーのライフサイクル管理、アクセス制御、コンプライアンス監査を簡素化します。
4. <strong>多要素認証</strong>: エンタープライズ ID プロバイダーの MFA 機能を継承します。
5. <strong>条件付きアクセスポリシー</strong>: リスクベースのアクセス制御と適応型認証の利点を活用します。

**実装要件:**
- <strong>クライアント登録</strong>: Client ID Metadata Documents または
  事前登録を優先します。非推奨の Dynamic Client Registration は
  互換性のためにのみ使用してください。
- <strong>トークンの対象者検証</strong>: すべてのトークンが MCP サーバー向けに明示的に発行されたことを検証します。
- <strong>発行者の検証</strong>: トークンの発行者が想定する ID プロバイダーと一致することを検証します。
- <strong>署名の検証</strong>: トークンの完全性を暗号学的に検証します。
- <strong>有効期限の適用</strong>: トークンの有効期間制限を厳格に適用します。
- <strong>スコープの検証</strong>: トークンに要求された操作に適切な権限が含まれていることを確認します。
- <strong>ディスカバリー</strong>: RFC 9728 Protected Resource Metadata を公開し、その
  URL を `WWW-Authenticate`で通知します。認可サーバーのメタデータは、
  未検証のトークンではなく、リソースから検出します。
- <strong>認可コードフロー</strong>: PKCE の **S256**, および完全一致のリダイレクト URI を必須にし、
  RFC 8707 `resource` を認可リクエストとトークンリクエストの両方に含めます。
- <strong>レスポンス発行者</strong>: RFC 9207 の値が存在する場合は、事前に記録した発行者と `iss` 完全に一致することを確認します。
  リダイレクト前に記録し、通知がなくても確認します。サーバーが対応を通知していた場合、その値がないときは
  コードを交換する前に拒否します。
- <strong>認証情報のバインド</strong>: 発行者をキーとして登録情報とトークンを保存します。
  認可サーバーを変更する場合は、新たに登録を取得します。
- <strong>メタデータの取得</strong>: CIMD と/OAuth の送信先許可リスト、解決済みアドレスの
  検証、リダイレクト先の再検証、サイズと/時間の制限を適用し、SSRF を防止します。

### <strong>認可ロジックのセキュリティ</strong>

**重要な制御:**
- <strong>包括的な認可監査</strong>: すべての認可判断箇所を定期的にセキュリティレビューします。
- <strong>フェイルセーフの既定値</strong>: 認可ロジックが明確な判断を下せない場合は、アクセスを拒否します。
- <strong>権限の境界</strong>: 異なる権限レベルとリソースアクセスを明確に分離します。
- <strong>監査ログ</strong>: セキュリティ監視のため、すべての認可判断を完全に記録します。
- <strong>定期的なアクセスレビュー</strong>: ユーザーの権限と特権の割り当てを定期的に検証します。

## 2. <strong>トークンのセキュリティとパススルー対策</strong>

**対処する OWASP MCP リスク**: [MCP01 - トークンの誤管理とシークレットの露出](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### <strong>トークンのパススルー防止</strong>

**トークンのパススルーは、** 重大なセキュリティリスクがあるため、MCP Authorization Specification で明示的に禁止されています。

**対処するセキュリティリスク:**
- <strong>制御の回避</strong>: レート制限、リクエスト検証、トラフィック監視などの重要なセキュリティ制御を回避します。
- <strong>説明責任のリスク</strong>: どのクライアントや仲介者が操作を行ったかが不明瞭になり、監査やインシデント調査が困難になる可能性があります。
- <strong>プロキシ経由の流出</strong>: 悪意ある攻撃者がサーバーをプロキシとして利用し、不正にデータへアクセスできるようになります。
- <strong>信頼境界の違反</strong>: トークンの発行元に関する下流サービスの信頼前提が崩れます。
- <strong>ラテラルムーブメント</strong>: 複数のサービスにわたるトークンが侵害されると、攻撃範囲がさらに拡大します。

**実装上の制御:**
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
- <strong>短命トークン</strong>: トークンを頻繁にローテーションし、露出する時間を最小限にします。
- <strong>ジャストインタイム発行</strong>: 特定の操作で必要な場合にのみトークンを発行します。
- <strong>安全な保管</strong>: ハードウェアセキュリティモジュール (（HSM）) または安全なキー保管庫を使用します。
- <strong>トークンのバインド</strong>: トークンの対象者と発行者が、意図された MCP
  リソース、クライアント、操作に対応することを検証します。
- <strong>監視とアラート</strong>: トークンの不正利用や不正アクセスのパターンをリアルタイムで検出します。

## 3. <strong>アプリケーション状態のセキュリティ制御</strong>

### <strong>状態ハンドルの乗っ取り防止</strong>

**対処する攻撃手法:**
- <strong>ハンドルの推測</strong>: 予測可能な識別子により、別の呼び出し元の状態が露出します。
- <strong>他ユーザーによる再利用</strong>: 盗まれたハンドルが別の ID で使用されます。
- <strong>暗黙の認可</strong>: ハンドルの所持が誤ってアクセスの
  証明として扱われます。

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

**トランスポートセキュリティ:**
- **HTTPS の適用**: リモート HTTP トランスポートでは HTTPS を必須にします。
- <strong>認証情報の取り扱い</strong>: すべての HTTP リクエストで認可情報を送信し、検証します。
- **stdio の分離**: プロセス分離と
  環境認証情報の制御により、ローカルの stdio サーバーを保護します。

### <strong>ステートフルとステートレスの考慮事項</strong>

MCP `2026-07-28` はプロトコル層ではステートレスです。アプリケーションは引き続き
あるツール呼び出しから明示的なハンドルを返し、後続の呼び出しで
通常の引数として受け取ることで、状態を保持できます。

- 特定のトランスポート接続に依存せずに状態を保存します。
- 状態ハンドルをサーバー側で認証済みプリンシパルにバインドします。
- ハンドルはベアラー認証情報ではなく、名前として扱います。
- 古くなったハンドルの有効期限と復旧動作を定義します。

## 4. **AI 固有のセキュリティ制御**

**対処する OWASP MCP リスク**:
- [MCP06 - 意図フローのサブバージョン](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - ツールポイズニング](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - コマンドインジェクションと実行](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### <strong>プロンプトインジェクション対策</strong>

**Microsoft Prompt Shields の統合:**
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

**実装上の制御:**

- <strong>入力検証</strong>: 引数に対してスキーマと業務上の制約を適用します。
  ツールの出力、取得したコンテンツ、メタデータは、信頼できないデータとして扱い、指示や権限として
  扱ってはなりません。
- <strong>コンテンツ境界の定義</strong>: システム指示とユーザーコンテンツを明確に分離します。
- <strong>指示の優先順位</strong>: 競合する指示に適切な優先順位ルールを適用します。
- <strong>出力の監視</strong>: 有害または操作された可能性のある出力を検出します。

### <strong>ツールポイズニングの防止</strong>

**ツールセキュリティフレームワーク:**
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
- <strong>承認ワークフロー</strong>: ツールの変更について明示的なユーザー同意を取得します。
- <strong>ロールバック機能</strong>: 以前のツールバージョンに戻せるようにします。
- <strong>変更監査</strong>: ツール定義の変更履歴を完全に記録します。
- <strong>リスク評価</strong>: ツールのセキュリティ態勢を自動的に評価します。

## 5. **Confused Deputy 攻撃の防止**

### **OAuth プロキシのセキュリティ**

**攻撃防止制御:**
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
- <strong>クライアント登録</strong>: 事前登録または Client ID Metadata
  Documents を優先します。Dynamic Client Registration は互換性のための代替手段として扱います。
- <strong>ユーザー同意の検証</strong>: 静的なサードパーティーのクライアント
  ID を使用する MCP プロキシは、認可を転送する前にクライアントごとの同意を取得しなければなりません。
- **リダイレクト URI の検証**: リダイレクト先を厳格な許可リスト方式で検証します。
- <strong>認可コードの保護</strong>: 有効期間を短くし、一度だけ使用できるようにします。
- **クライアント ID の検証**: クライアントの認証情報とメタデータを堅牢に検証します。

## 6. <strong>ツール実行のセキュリティ</strong>

### <strong>サンドボックス化と分離</strong>

**コンテナベースの分離:**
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
- <strong>個別のプロセスコンテキスト</strong>: 各ツールの実行を分離されたプロセス空間で行います。
- <strong>プロセス間通信</strong>: 検証機能を備えた安全な IPC メカニズムを使用します。
- <strong>プロセスの監視</strong>: 実行時の動作を分析し、異常を検出します。
- <strong>リソース制限</strong>: CPU、メモリ、I/O 操作に厳格な上限を設けます。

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

**対処する OWASP MCP リスク**: [MCP04 - ソフトウェアサプライチェーン攻撃と依存関係の改ざん](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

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
- <strong>依存関係の健全性監視</strong>: すべての依存関係にセキュリティ上の問題がないか継続的に評価します。
- <strong>脅威インテリジェンスとの統合</strong>: 新たに出現するサプライチェーンの脅威に関するリアルタイム更新を取得します。
- <strong>振る舞い分析</strong>: 外部コンポーネントの異常な動作を検出します。
- <strong>自動対応</strong>: 侵害されたコンポーネントを直ちに封じ込めます。

## 8. <strong>監視と検出の制御</strong>

**対処する OWASP MCP リスク**: [MCP08 - 監査とテレメトリの欠如](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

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
- <strong>脅威インテリジェンスの相関分析</strong>: 観測されたアクティビティと既知の攻撃パターンの照合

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
- <strong>証拠収集</strong>: 関連するセキュリティアーティファクトの自動収集
- <strong>タイムラインの再構築</strong>: セキュリティインシデントにつながった一連の事象の詳細
- <strong>影響評価</strong>: 侵害の範囲とデータ漏えいの評価

## <strong>主要なセキュリティアーキテクチャの原則</strong>

### <strong>多層防御</strong>
- <strong>複数のセキュリティ層</strong>: セキュリティアーキテクチャに単一障害点を作らない
- <strong>冗長な制御</strong>: 重要な機能に対する重層的なセキュリティ対策
- <strong>フェイルセーフ機構</strong>: システムでエラーや攻撃が発生した際の安全な既定値

### <strong>ゼロトラストの導入</strong>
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
- [OWASP MCP Azureセキュリティガイド](https://microsoft.github.io/mcp-azure-security-guide/) - Azureでの実装を含む、包括的なOWASP MCP Top 10
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - OWASP公式のMCPセキュリティリスク
- [MCP Security Summitワークショップ (Sherpa)](https://azure-samples.github.io/sherpa/) - Azure上のMCPに関する実践的なセキュリティトレーニング

### **Microsoftセキュリティソリューション**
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
> `2026-07-28`。標準は進化し続けているため、必ず
> [最新の公式ドキュメント](https://modelcontextprotocol.io/specification/2026-07-28/)
> で確認してください。

## 要点

各信頼境界に適した制御を選び、実装を検証してください。
サンプルポリシーの一覧は、強制適用の代わりにはなりません。

## 次のステップ

- 前へ： [MCPセキュリティのベストプラクティス](./mcp-security-best-practices.md)
- 戻る： [セキュリティレッスン](./README.md)
- コアジャーニーを続ける： [シンプルな認証](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->