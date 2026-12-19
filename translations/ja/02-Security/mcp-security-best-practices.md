# MCPセキュリティのベストプラクティス

このレッスンの対象は [MCP仕様 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**レベル:** 中級〜上級者向けリファレンス。 **所要時間:** 30分、
セットアップ時間を除く。

**前提条件:** まず [セキュリティレッスン](./README.md) を完了してください。
**JWT** はクレームを含むトークン形式です。オーディエンスは想定される
サービスを示し、スコープは許可された操作を示します。
[上級用語](./README.md#terms-for-the-advanced-references) ではMRTR、
PKCE、クライアント登録について説明します。

## 学習目標

このリファレンスを読むと、次のことができるようになります。

- トークン検証、状態の所有権、ツールコンテンツのチェックを区別する。
- サーバーのレビューに適用するセキュリティチェックリストのセクションを選ぶ。

## レビューの進め方を選ぶ

まずトークンセキュリティ、状態ハンドル、AI固有の脅威、権限の
(セクション1〜4)から始めます。セクション5〜12では、任意の運用およびエンタープライズ向けの
プラクティスを扱います。各コントロールについて、それを適用するコンポーネントと
確認する証跡を特定してください。チェックリストだけではサーバーを保護できません。

**確認:** 呼び出し元が別のサーバー向けの有効なトークンを提示した場合、
このサーバーは受け入れるべきでしょうか？いいえ。トークンはこのサーバー向けに発行され、
必要なスコープを含む認可要件を満たしている必要があります。

> **重要:** このドキュメントは
> [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> および公式の
> [MCPセキュリティのベストプラクティス](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

に従い、 [認可仕様](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
と [最新のリクエストモデルのチェックリスト](./README.md#secure-the-current-request-model).
を使用し、 [実行可能な認可サンプル](./samples/cimd-dcr-auth/README.md) で
リクエストごとのJWT検証と操作固有のスコープを練習してください。

## 現在のプロトコル境界

MCP `2026-07-28` はステートレスです。 `initialize`もプロトコルセッションヘッダーも、
単独のGETストリームもありません。機能は `server/discover` で検出し、
予約済みの `_meta` フィールドをすべてのリクエストで送信します。HTTPでは、バージョン、
メソッド、名前付き操作を `MCP-Protocol-Version`, `Mcp-Method`に反映し、
`Mcp-Name`を検証します。 `Host` および存在する `Origin`.

結果には `resultType`が含まれます。呼び出し元に依存するキャッシュヒントは非公開に保ち、
キャッシュされた読み取りも再認可します。追加の入力にはMRTRを使用し、サーバー起点の
独立したリクエストは使用しません。完全性が保護された `requestState` を、
呼び出し元、元の操作、有効期限に紐付けます。再試行時にも再認可し、必要な場合は
単回使用を強制します。

## 🏔️ 実践的なセキュリティトレーニング

実装を実践的に学ぶには、 **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** をお勧めします。AzureでMCPサーバーを保護するための、包括的なガイド付き演習です。このワークショップでは、「脆弱な状態→悪用→修正→検証」の手法を通じてOWASP MCP Top 10のすべてのリスクを扱います。

このドキュメントのすべてのプラクティスは、 **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** に準拠しており、Azure固有の実装ガイダンスを提供します。

## MCP実装における必須のセキュリティプラクティス

Model Context Protocolには、従来のソフトウェアセキュリティの範囲を
超える固有のセキュリティ課題があります。これらのプラクティスでは、基礎的な
要件に加え、プロンプトインジェクション、ツール
ポイズニング、状態ハンドルの乗っ取り、混乱した代理人の問題、トークン
パススルーの脆弱性など、MCP固有の脅威に対処します。

### <strong>必須のセキュリティ要件</strong> 

**MCP仕様の重要要件:**

> <strong>してはなりません</strong>: MCPサーバーは <strong>してはなりません</strong> MCPサーバー向けに明示的に発行されていないトークンを受け入れることを
> 
> <strong>しなければなりません</strong>: 認可を実装するMCPサーバーは <strong>しなければなりません</strong> すべての受信リクエストを検証することを
>  
> <strong>してはなりません</strong>: MCPサーバーは <strong>してはなりません</strong> 状態ハンドルを所持していることを認証として扱うことを
>
> <strong>しなければなりません</strong>: サードパーティの静的クライアントIDを使用するMCPプロキシサーバーは <strong>しなければなりません</strong>
> 認可を転送する前に、各MCPクライアントから同意を得ることを

---

## 1. <strong>トークンセキュリティと認証</strong>

**認証および認可のコントロール:**
   - <strong>厳格な認可レビュー</strong>: 意図したユーザーとクライアントだけがリソースにアクセスできるよう、MCPサーバーの認可ロジックを包括的に監査する
   - **外部IDプロバイダーとの統合**: 独自の認証を実装するのではなく、Microsoft Entra IDなどの確立されたIDプロバイダーを使用する
   - <strong>トークンのオーディエンス検証</strong>: トークンがMCPサーバー向けに明示的に発行されたことを必ず検証する。上流のトークンは決して受け入れない
   - <strong>適切なトークンライフサイクル</strong>: 安全なトークンローテーションと有効期限ポリシーを実装し、トークンのリプレイ攻撃を防ぐ
   - <strong>リソースの検出</strong>: RFC 9728メタデータと `resource_metadata`
     チャレンジを公開し、RFC 8707を `resource` 認可リクエストとトークンリクエストに含める
   - <strong>発行者の紐付け</strong>: 登録情報とトークンを発行者ごとに保存し、
     新たに選択された認可サーバーで再登録する

**保護されたトークン保存:**
   - すべてのシークレットにAzure Key Vaultなどの安全な認証情報ストアを使用する
   - 保存時および転送時のトークン暗号化を実装する
   - 認証情報を定期的にローテーションし、不正アクセスを監視する

## 2. <strong>状態ハンドルとトランスポートのセキュリティ</strong>

**アプリケーション状態の安全な運用:**

- <strong>不透明な状態ハンドル</strong>: リクエストをまたいで保持されるアプリケーション状態には、安全で非決定論的なハンドルを
   使用する
- <strong>ユーザー固有の紐付け</strong>: ハンドルをサーバー側で認証済みの
   主体に紐付け、ユーザーをまたいだ再利用を拒否する
- <strong>ライフサイクル管理</strong>: 脆弱な
   期間を短縮するためにハンドルを期限切れにし、失効させる
- <strong>リクエストごとの認可</strong>: 状態ハンドルを認証として決して扱わず、
   状態ハンドルを提示するすべてのリクエストを認可する

**トランスポート層セキュリティ:**

- 本番環境のリモートHTTPトランスポートではHTTPSを必須にする
- ローカルのstdioサーバーにはプロセス分離と環境認証情報を使用する
- 適切な証明書ローテーションと検証を伴う最新のTLSを構成する

## 3. **AI固有の脅威対策** 🤖

**プロンプトインジェクション対策:**
   - **Microsoft Prompt Shields**: 悪意のある指示を高度に検出・フィルタリングするため、AI Prompt Shieldsを導入する
   - <strong>入力の検証</strong>: 引数を検証し、認可を強制する。入力検証だけでは、すべてのプロンプトインジェクションや混乱した代理人攻撃を防げない
   - <strong>コンテンツの境界</strong>: ツールの出力、リソースのテキスト、メタデータは
     信頼できないデータとして扱う。区切り文字や分類器は認可コントロールではない

**ツールポイズニング対策:**
   - <strong>ツールメタデータの検証</strong>: ツール定義の完全性チェックを実装し、予期しない変更を監視する
   - <strong>動的なツール監視</strong>: 実行時の動作を監視し、予期しない実行パターンに対するアラートを設定する
   - <strong>承認ワークフロー</strong>: ツールの変更や機能の変更には、ユーザーの明示的な承認を必須にする

## 4. <strong>アクセス制御と権限</strong>

**最小権限の原則:**
   - MCPサーバーには、意図した機能に必要な最小限の権限のみを付与する
   - ロールベースのアクセス制御を実装する (RBAC) と、きめ細かな権限設定を使用する
   - 権限を定期的にレビューし、権限昇格を継続的に監視する

**実行時の権限制御:**
   - リソース枯渇攻撃を防ぐためにリソース制限を適用する
   - ツール実行環境にはコンテナー分離を使用する  
   - 正規化とシンボリックリンクの解決後に、ファイルシステムへのアクセスをサンドボックス化する。
     明示的なパス引数やリソースURIが権限を付与するわけではない
   - 管理機能にはジャストインタイムアクセスを実装する

## 5. <strong>コンテンツの安全性と監視</strong>

**コンテンツ安全性の実装:**
   - **Azure Content Safetyとの統合**: 有害なコンテンツ、ジェイルブレイクの試み、ポリシー違反を検出するためにAzure Content Safetyを使用する
   - <strong>動作分析</strong>: MCPサーバーとツールの実行における異常を検出するため、実行時の動作監視を実装する
   - <strong>包括的なログ記録</strong>: すべての認証試行、ツール呼び出し、セキュリティイベントを、安全で改ざん防止されたストレージに記録する

**継続的な監視:**
   - 不審なパターンや不正アクセスの試みに対するリアルタイムアラート  
   - セキュリティイベントを一元管理するSIEMシステムとの統合
   - MCP実装の定期的なセキュリティ監査とペネトレーションテスト

## 6. <strong>サプライチェーンセキュリティ</strong>

**コンポーネントの検証:**
   - <strong>依存関係のスキャン</strong>: すべてのソフトウェア依存関係とAIコンポーネントに自動脆弱性スキャンを使用する
   - <strong>来歴の検証</strong>: モデル、データソース、外部サービスの出所、ライセンス、完全性を検証する
   - <strong>署名付きパッケージ</strong>: 暗号署名されたパッケージを使用し、デプロイ前に署名を検証する

**安全な開発パイプライン:**
   - **GitHub Advanced Security**: シークレットスキャン、依存関係分析、CodeQL静的解析を実装する
   - **CI/CDセキュリティ**: 自動デプロイパイプライン全体にセキュリティ検証を組み込む
   - <strong>アーティファクトの完全性</strong>: デプロイされたアーティファクトと構成に暗号学的検証を実装する

## 7. **OAuthセキュリティと混乱した代理人の防止**

**OAuth 2.1の実装:**

- **PKCE**: 認可コードフローでは **S256**
- <strong>クライアント登録</strong>: Client ID Metadata Documentsまたは
  事前登録を優先する。非推奨のDynamic Client Registrationは、
  互換性を確保するための代替手段としてのみ使用する
- <strong>明示的な同意</strong>: サードパーティの静的クライアントIDを使用するMCPプロキシは、認可を転送する前に
  各MCPクライアントから同意を得る必要がある
- **リダイレクトURIの検証**: リダイレクトURIとクライアントIDを厳密に照合する
- <strong>レスポンスの発行者</strong>: RFC 9207の値が存在する場合は、 `iss` 検証済みの発行者と
  リダイレクト前に記録した値が完全一致することを確認する。広告されていない場合でも同様とする。
  欠落している `iss` サポートを告知していた場合は、コード交換の前に拒否する
- **CIMDとディスカバリー時のSSRF**: メタデータの識別情報とリダイレクトURIを検証する。
  送信先、解決されたIPアドレス、リダイレクト、DNSの変更、応答サイズ、
  タイムアウトを制限する。HTTPSのURLだからといって安全に取得できるとは限らない

### 旧機能に関する注記

[Roots、Sampling、Logging、DCRは非推奨です](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
が、この改訂版から削除されたわけではありません。サンドボックスを伴う明示的なパス引数、
プロバイダーの直接API、stderr、/OpenTelemetry、CIMDまたは事前登録を優先してください。
プロトコルのLoggingを継続する場合は、 `io.modelcontextprotocol/logLevel` を
各リクエストの `_meta`に設定してください。永続的なログレベル設定は使用しないでください。

**プロキシのセキュリティ:**

- 静的クライアントIDの悪用による認可バイパスを防止する
- サードパーティAPIへのアクセスには適切な同意ワークフローを実装する
- 認可コードの窃取や不正なAPIアクセスを監視する

## 8. <strong>インシデント対応と復旧</strong>

**迅速な対応能力:**
   - <strong>自動対応</strong>: 認証情報のローテーションと脅威の封じ込めを行う自動システムを実装する
   - <strong>ロールバック手順</strong>: 正常性が確認された構成やコンポーネントに迅速に戻せるようにする
   - <strong>フォレンジック機能</strong>: インシデント調査のために詳細な監査証跡とログを用意する

**コミュニケーションと連携:**
   - セキュリティインシデントの明確なエスカレーション手順
   - 組織のインシデント対応チームとの連携
   - セキュリティインシデントの定期的なシミュレーションと机上演習

## 9. <strong>コンプライアンスとガバナンス</strong>

**規制への準拠:**
   - MCP実装が業界固有の要件を満たすことを確認する (GDPR、HIPAA、SOC 2)
   - AIデータ処理におけるデータ分類とプライバシー管理を実装する
   - コンプライアンス監査に必要な包括的な文書を維持する

**変更管理:**
   - MCPシステムのすべての変更に対する正式なセキュリティレビュープロセス
   - 構成変更のバージョン管理と承認ワークフロー
   - 定期的なコンプライアンス評価とギャップ分析

## 10. <strong>高度なセキュリティコントロール</strong>

**ゼロトラストアーキテクチャ:**
   - **決して信頼せず、常に検証する**: ユーザー、デバイス、接続を継続的に検証する
   - <strong>マイクロセグメンテーション</strong>: 個々のMCPコンポーネントを分離するきめ細かなネットワーク制御
   - <strong>条件付きアクセス</strong>: 現在のコンテキストと振る舞いに応じて適応するリスクベースのアクセス制御

**実行時アプリケーション保護:**
   - **実行時アプリケーション自己保護 (RASP)**: リアルタイムの脅威検出にRASP技術を導入する
   - <strong>アプリケーションパフォーマンス監視</strong>: 攻撃を示す可能性のあるパフォーマンス異常を監視する
   - <strong>動的セキュリティポリシー</strong>: 現在の脅威状況に応じて適応するセキュリティポリシーを実装する

## 11. **Microsoftセキュリティエコシステムとの統合**

**Microsoftセキュリティの包括的な活用:**
   - **Microsoft Defender for Cloud**: MCPワークロードのクラウドセキュリティ態勢管理
   - **Azure Sentinel**: 高度な脅威検出のためのクラウドネイティブなSIEMおよびSOAR機能
   - **Microsoft Purview**: AIワークフローとデータソースのデータガバナンスおよびコンプライアンス

**IDとアクセス管理:**
   - **Microsoft Entra ID**: 条件付きアクセスポリシーを備えたエンタープライズID管理
   - **Privileged Identity Management (PIM)**: 管理機能に対するジャストインタイムアクセスと承認ワークフロー
   - **Identity Protection**: リスクベースの条件付きアクセスと自動脅威対応

## 12. <strong>継続的なセキュリティの進化</strong>

**最新状態の維持:**
   - <strong>仕様の監視</strong>: MCP仕様の更新とセキュリティガイダンスの変更を定期的に確認する
   - <strong>脅威インテリジェンス</strong>: AI固有の脅威フィードと侵害指標を統合する
   - <strong>セキュリティコミュニティへの参加</strong>: MCPセキュリティコミュニティや脆弱性開示プログラムに積極的に参加する

**適応型セキュリティ:**
   - <strong>機械学習セキュリティ</strong>: 機械学習ベースの異常検出を使用して、新たな攻撃パターンを特定する
   - <strong>予測型セキュリティ分析</strong>: 脅威を事前に特定する予測モデルを実装する
   - <strong>セキュリティの自動化</strong>: 脅威インテリジェンスと仕様変更に基づいてセキュリティポリシーを自動更新する

---

## <strong>重要なセキュリティリソース</strong>

### **公式MCPドキュメント**
- [MCP仕様 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCPセキュリティのベストプラクティス](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP認可仕様](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCPセキュリティリソース**
- [OWASP MCP Azureセキュリティガイド](https://microsoft.github.io/mcp-azure-security-guide/) - Azureでの実装を含む、包括的なOWASP MCPトップ10
- [OWASP MCPトップ10](https://owasp.org/www-project-mcp-top-10/) - OWASP公式のMCPセキュリティリスク
- [MCPセキュリティサミットワークショップ (Sherpa)](https://azure-samples.github.io/sherpa/) - Azure上のMCPに関する実践的なセキュリティトレーニング

### **Microsoftセキュリティソリューション**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Microsoft Entra IDのセキュリティ](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### <strong>セキュリティ標準</strong>
- [OAuth 2.0セキュリティのベストプラクティス (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [大規模言語モデル向けOWASPトップ10](https://genai.owasp.org/)
- [NIST AIリスク管理フレームワーク](https://www.nist.gov/itl/ai-risk-management-framework)

### <strong>実装ガイド</strong>
- [Azure API Management MCP認証ゲートウェイ](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [MCPサーバーでのMicrosoft Entra ID](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **セキュリティに関する注意:** MCPのセキュリティ対策は急速に進化しています。必ず確認してください：
> 最新の [MCP仕様](https://modelcontextprotocol.io/specification/2026-07-28/)
> および [公式セキュリティドキュメント](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> 実装前に。

## 要点

トークンの検証、アクセスの判断、状態の所有権チェック、コンテンツの検査は、それぞれ異なる境界を保護します。
どれもほかの対策の代わりにはなりません。

## 次のステップ

- 前へ： [セキュリティのクイックリファレンス](./mcp-best-practices.md)
- 任意の次の項目： [MCPセキュリティ制御](./mcp-security-controls.md)
- 戻る： [セキュリティモジュールの概要](./README.md)
- 基本の流れを続ける： [シンプルな認証](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->