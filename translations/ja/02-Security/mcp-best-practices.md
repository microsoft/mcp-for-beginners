# MCPセキュリティ早見リファレンス

このレッスンの対象は [MCP仕様 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**レベル:** 中級者向けリファレンス。 **所要時間:** 30分（
セットアップ時間を除く）。

**前提条件:** まず [セキュリティレッスン](./README.md) を完了してください。
トークンの **audience** は対象となるサービスを識別し、 **scope**
は許可される操作を示します。OAuthとリクエストに関する用語は [上級者向け用語](./README.md#terms-for-the-advanced-references)
を参照してください。

## 学習目標

このリファレンスを読んだ後、次のことができるようになります。

- ツールの認証、認可、入力処理に関するチェック項目を特定する。
- 状態ハンドルやコンテンツフィルターが権限を付与するものではない理由を説明する。

## このリファレンスの使い方

最初の確認では、必須の制御、入力検証、
認証、アプリケーション状態に注目してください。残りのセクションは、より複雑なデプロイ向けの
任意の考慮事項であり、必ずインストールしなければならない製品の一覧ではありません。
たとえば、ツールがファイルを読み取る場合、呼び出し元にそのファイルを読み取る権限があること、
および解決後のパスが許可されたディレクトリ内にとどまることを確認してください。

**確認事項:** 予測困難なファイルハンドルがあれば、読み取りの認可として十分ですか？
いいえ。リクエストごとに、呼び出し元とその特定ファイルへのアクセス権を検証してください。
詳しい確認には [制御リファレンス](./mcp-security-controls.md) を参照してください。

この包括的なガイドでは、
Model Context Protocolの実装に関する (（MCP）) システムを対象に、不可欠なセキュリティのベストプラクティスを
**MCP仕様 2026-07-28** および最新の業界標準に基づいて説明します。これらの
プラクティスは、従来のセキュリティ上の懸念と、
MCPのデプロイに固有のAI関連の脅威の両方に対処します。

プロトコル要件の情報源として、 [MCP `2026-07-28` 仕様](https://modelcontextprotocol.io/specification/2026-07-28/),
[認可要件](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
および [公式セキュリティガイダンス](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
を参照してください。

## 現在のリクエストモデル

予約済みのプロトコルバージョン、クライアントID、ケイパビリティを、
`_meta` すべてのリクエストに含めてください。HTTPではさらに `MCP-Protocol-Version`,
`Mcp-Method`が必須であり、名前付き操作には `Mcp-Name` を使用してください。 `server/discover`;
ハンドシェイクやプロトコルセッションはありません。ディスパッチ前にHostとOriginを検証してください。
を使用し、 `resultType` 呼び出し元に依存するデータにはプライベートキャッシュの指定を使用してください。

追加の入力検証にはMRTRを使用し、再試行のたびに再認可し、保護対象の状態を
`requestState` 主体、操作、有効期限に関連付けてください。ツールの出力と
リソースのテキストは信頼できないデータとして扱ってください。アプリケーション状態には、接続ではなく、明示的な引数と主体に紐づく
ハンドルを使用してください。
[リクエストモデルの完全なチェックリスト](./README.md#secure-the-current-request-model)
と [認可の例](./samples/cimd-dcr-auth/README.md).

## 重要なセキュリティ要件

### 必須のセキュリティ制御 (MUST要件)

1. <strong>トークンの検証</strong>: MCPサーバーは <strong>してはなりません</strong> MCPサーバー自体を対象として明示的に発行されていないトークンを受け入れることを
2. <strong>認可の検証</strong>: 認可を実装するMCPサーバーは <strong>しなければなりません</strong> すべての受信リクエストを検証する
3. <strong>ユーザーの同意</strong>: 静的なサードパーティ製クライアントIDを使用するMCPプロキシサーバーは <strong>しなければなりません</strong> 認可フローを転送する前に、各MCPクライアントから明示的な同意を得る
4. <strong>状態ハンドルのセキュリティ</strong>: MCPサーバーは <strong>してはなりません</strong> 次のものを所持していることをもって認証済みとみなすことを
	アプリケーション状態ハンドル。さらに <strong>しなければなりません</strong> それを使用するすべての
	リクエストを認可する

## 中核となるセキュリティプラクティス

### 1. 入力の検証とサニタイズ
- <strong>入力の検証</strong>: ツールの引数をスキーマとビジネスルールに照らして検証してください。取得したコンテンツは信頼できないものとして扱ってください。検証だけでは、あらゆるプロンプトインジェクションを防げるわけではありません。
- <strong>パラメータスキーマの適用</strong>: すべてのツールパラメータとAPI入力に、厳格なJSONスキーマ検証を実装する
- <strong>コンテンツフィルタリング</strong>: 適切な場合は、Microsoft Prompt ShieldsやAzure Content Safetyなどの検出ツールを使用してください。検査に合格しても、コンテンツの安全性が保証されるわけではありません。
- <strong>出力のサニタイズ</strong>: ユーザーや下流システムに提示する前に、すべてのモデル出力を検証してサニタイズする

### 2. 認証と認可の徹底  
- **外部IDプロバイダー**: 認証は、確立されたIDプロバイダーに委任する (Microsoft Entra ID、OAuth 2.1プロバイダー) カスタム認証を実装するのではなく、これらを使用する
- <strong>クライアント登録</strong>: Client ID Metadata Documentsまたは事前登録を優先する。非推奨のDynamic Client Registrationは互換性のためにのみ使用する
- **OAuthディスカバリー**: RFC 9728のリソースメタデータと
  `resource_metadata` チャレンジを公開する。RFC 8707を `resource` 認可リクエストと
  トークンリクエストの両方に含める
- **PKCEとレスポンスの検証**: S256を使用する。RFC 9207が存在する場合は、 `iss`
  広告されていない場合でも、トークン交換前に完全一致で検証する。
  がない場合は拒否する `iss` サポートが広告されていたとき
- <strong>発行者に紐づく認証情報</strong>: 登録とトークンを発行者に紐づける。
  認可サーバーを変更する場合は再登録する
- <strong>メタデータの取得</strong>: CIMDのID/リダイレクト検証とSSRF
  対策を、解決されたアドレス、リダイレクト、DNSの変更、サイズ、タイムアウトに適用する
- <strong>きめ細かな権限</strong>: 最小権限の原則に従い、ツールごとにきめ細かな権限を実装する
- <strong>トークンライフサイクルの管理</strong>: 有効期間の短いアクセストークンを使用し、安全にローテーションし、audienceを適切に検証する
- <strong>多要素認証</strong>: 人間による管理者アクセスにはMFAを必須とし、サービスワークロードには適切な非対話型認証情報を使用する

### 3. 安全な通信プロトコル
- <strong>トランスポート層セキュリティ</strong>: 適切な証明書検証を行うHTTPSを使用する
	リモートHTTPによるMCP通信ではHTTPSを使用し、ローカルのstdioサーバーではプロセス分離と環境
	認証情報を使用する
- <strong>エンドツーエンド暗号化</strong>: 転送中および保存中の機密性の高いデータには、追加の暗号化レイヤーを実装する
- <strong>証明書の管理</strong>: 自動更新プロセスにより、証明書のライフサイクルを適切に管理する
- <strong>プロトコルバージョンの適用</strong>: MCPの `2026-07-28`を使用し、必須の
	バージョンメタデータをすべてのリクエストに含め、サポートされていないバージョンは拒否する

### 4. 高度なレート制限とリソース保護
- <strong>多層レート制限</strong>: ユーザー、認証情報、
  操作、ツール、リソースごとにレート制限を実装し、不正使用を防止する
- <strong>適応型レート制限</strong>: 使用パターンや脅威の兆候に適応する、機械学習ベースのレート制限を使用する
- <strong>リソースクォータの管理</strong>: 計算リソース、メモリ使用量、実行時間に適切な上限を設定する
- **DDoS対策**: 包括的なDDoS対策とトラフィック分析システムを導入する

### 5. 包括的なログ記録と監視
- <strong>構造化された監査ログ</strong>: すべてのMCP操作、ツールの実行、セキュリティイベントについて、詳細で検索可能なログを実装する
- <strong>リアルタイムのセキュリティ監視</strong>: MCPワークロード向けに、AIを活用した異常検知機能を備えるSIEMシステムを導入する
- <strong>プライバシーに配慮したログ記録</strong>: データのプライバシー要件と規制を遵守しながら、セキュリティイベントを記録する
- <strong>インシデント対応との連携</strong>: ログシステムを自動化されたインシデント対応ワークフローに接続する

### 6. ストレージのセキュリティ強化
- <strong>ハードウェアセキュリティモジュール</strong>: HSMを利用したキー保管を使用する (Azure Key Vault、AWS CloudHSM) 重要な暗号化処理には、これらを使用する
- <strong>暗号化キーの管理</strong>: 暗号化キーの適切なローテーション、分離、アクセス制御を実装する
- <strong>シークレット管理</strong>: すべてのAPIキー、トークン、認証情報を専用のシークレット管理システムに保管する
- <strong>データの分類</strong>: 機密性に基づいてデータを分類し、適切な保護対策を適用する

### 7. 高度なトークン管理
- <strong>トークンのパススルー防止</strong>: セキュリティ制御を迂回するトークンのパススルーパターンを明示的に禁止する
- **audienceの検証**: トークンのaudienceクレームが対象のMCPサーバーIDと一致することを常に検証する
- <strong>クレームベースの認可</strong>: トークンのクレームとユーザー属性に基づく、きめ細かな認可を実装する
- <strong>トークンのバインディング</strong>: トークンが対象のMCPリソースを指定していることを検証し、
	アプリケーション状態ハンドルをサーバー側で認証済み主体に紐づける

### 8. アプリケーション状態の保護

- <strong>暗号学的に安全な状態ハンドル</strong>: 不透明で、予測不能なハンドルを生成する
	複数のリクエストにまたがる状態に使用する
- <strong>ユーザーごとのバインディング</strong>: 各ハンドルをサーバー側で認証済みの主体に紐づける。
	クライアントが指定するユーザーIDを信頼しない
- <strong>ライフサイクル制御</strong>: ハンドルの有効期限を設定して失効させ、呼び出し元が
	古い状態から復旧する方法を定める
- <strong>リクエストごとの認可</strong>: ハンドルが
	提示されるたびに認可を再確認する。ハンドルは名前であり、認証情報ではない

### 9. AI固有のセキュリティ制御
- <strong>プロンプトインジェクション対策</strong>: スポットライト、区切り記号、データマーキングの手法とともにMicrosoft Prompt Shieldsを導入する
- <strong>ツールポイズニングの防止</strong>: ツールのメタデータを検証し、動的な変更を監視して、ツールの完全性を確認する
- <strong>モデル出力の検証</strong>: データ漏えい、有害コンテンツ、セキュリティポリシー違反の可能性について、モデル出力をスキャンする
- <strong>コンテキストウィンドウの保護</strong>: コンテキストウィンドウの汚染や操作攻撃を防止する制御を実装する

### 10. ツール実行のセキュリティ
- <strong>実行のサンドボックス化</strong>: リソース制限を設けたコンテナ化された隔離環境でツールを実行する
- <strong>ファイルシステムの隔離</strong>: 適用前にパスを正規化し、シンボリックリンクを解決する
  許可されたディレクトリを確認する。パスパラメータやリソースURIは認可ではない
- <strong>権限の分離</strong>: 必要最小限の権限と個別のサービスアカウントでツールを実行する
- <strong>ネットワークの分離</strong>: ツール実行環境にネットワークセグメンテーションを実装する
- <strong>実行の監視</strong>: 異常な動作、リソース使用量、セキュリティ違反がないか、ツールの実行を監視する

### 11. 継続的なセキュリティ検証
- <strong>セキュリティテストの自動化</strong>: セキュリティテストをCI/CDパイプラインに統合し、GitHub Advanced Securityなどのツールを使用する
- <strong>脆弱性の管理</strong>: AIモデルや外部サービスを含むすべての依存関係を定期的にスキャンする
- <strong>ペネトレーションテスト</strong>: MCPの実装を対象とするセキュリティ評価を定期的に実施する
- <strong>セキュリティコードレビュー</strong>: MCP関連のコード変更すべてに、必須のセキュリティレビューを実施する

### 12. AIのサプライチェーンセキュリティ
- <strong>コンポーネントの検証</strong>: すべてのAIコンポーネントについて、来歴、完全性、セキュリティを検証する (モデル、埋め込み、API)
- <strong>依存関係の管理</strong>: 脆弱性を追跡しながら、すべてのソフトウェアおよびAI依存関係の最新のインベントリを維持する
- <strong>信頼できるリポジトリ</strong>: すべてのAIモデル、ライブラリ、ツールに、検証済みの信頼できるソースを使用する
- <strong>サプライチェーンの監視</strong>: AIサービスプロバイダーやモデルリポジトリの侵害を継続的に監視する

## 高度なセキュリティパターン

### 旧方式に関する注記

[Roots、Sampling、Logging、DCRは非推奨ですが、削除されたわけではありません](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
明示的な引数、LLMプロバイダーの直接API、stderr、/OpenTelemetry、
CIMDまたは事前登録を優先してください。プロトコルのログ記録を維持する場合は、リクエストごとの
`_meta["io.modelcontextprotocol/logLevel"]`を使用し、 `logging/setLevel`.

### MCPのゼロトラストアーキテクチャ
- **決して信頼せず、常に検証する**: すべてのMCP参加者を継続的に検証する
- <strong>マイクロセグメンテーション</strong>: きめ細かなネットワーク制御とID制御により、MCPコンポーネントを分離する
- <strong>条件付きアクセス</strong>: コンテキストや動作に適応する、リスクベースのアクセス制御を実装する
- <strong>継続的なリスク評価</strong>: 現在の脅威の兆候に基づき、セキュリティ態勢を動的に評価する

### プライバシーを保護するAIの実装
- <strong>データの最小化</strong>: 各MCP操作で必要最小限のデータのみを公開する
- <strong>差分プライバシー</strong>: 機密データの処理に、プライバシー保護技術を実装する
- <strong>準同型暗号</strong>: 暗号化されたデータを安全に計算するため、高度な暗号化技術を使用する
- <strong>連合学習</strong>: データの局所性とプライバシーを保護する分散学習方式を実装する

### AIシステムのインシデント対応
- **AI固有のインシデント対応手順**: AIおよびMCP固有の脅威に合わせたインシデント対応手順を策定する
- <strong>自動対応</strong>: 一般的なAIセキュリティインシデントに対する、自動化された封じ込めと修復を実装する  
- <strong>フォレンジック機能</strong>: AIシステムの侵害やデータ漏えいに備えて、フォレンジック対応態勢を整える
- <strong>復旧手順</strong>: AIモデルのポイズニング、プロンプトインジェクション攻撃、サービス侵害から復旧する手順を確立する

## 実装リソースと標準

### 🏔️ 実践的なセキュリティトレーニング
- **[MCP Security Summitワークショップ (Sherpa)](https://azure-samples.github.io/sherpa/)** - AzureでMCPサーバーを保護するための包括的な実践ワークショップ
- **[OWASP MCP Azureセキュリティガイド](https://microsoft.github.io/mcp-azure-security-guide/)** - リファレンスアーキテクチャとOWASP MCP Top 10の実装ガイダンス

### MCP公式ドキュメント
- [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - 最新のMCPプロトコル仕様
- [MCPセキュリティのベストプラクティス](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - 公式セキュリティガイダンス
- [MCP認可仕様](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - HTTP認可パターン
- [MCPトランスポート](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - トランスポート要件

### Microsoftのセキュリティソリューション
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - 高度なプロンプトインジェクション対策
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - 包括的なAIコンテンツフィルタリング
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - エンタープライズ向けIDおよびアクセス管理
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - シークレットと認証情報の安全な管理
- [GitHub Advanced Security](https://github.com/security/advanced-security) - サプライチェーンとコードのセキュリティスキャン

### セキュリティ標準とフレームワーク
- [OAuth 2.1セキュリティのベストプラクティス](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - 最新のOAuthセキュリティガイダンス
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Webアプリケーションのセキュリティリスク
- [OWASP Top 10 for LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) - AI固有のセキュリティリスク
- [NIST AIリスク管理フレームワーク](https://www.nist.gov/itl/ai-risk-management-framework) - 包括的なAIリスク管理
- [ISO 27001:2022](https://www.iso.org/standard/27001) - 情報セキュリティマネジメントシステム

### 導入ガイドとチュートリアル
- [MCP認証ゲートウェイとしてのAzure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - エンタープライズ認証パターン
- [MCPサーバーでのMicrosoft Entra ID](https://den.dev/blog/mcp-server-auth-entra-id-session/) - IDプロバイダーの統合
- [セキュアなトークンストレージの実装](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - トークン管理のベストプラクティス
- [機密AI](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Confidential Computingを使用して、使用中のデータとモデルを保護

### 高度なセキュリティリソース
- [Microsoft Security Development Lifecycle](https://www.microsoft.com/sdl) - セキュアな開発手法
- [AIレッドチームガイダンス](https://learn.microsoft.com/security/ai-red-team/) - AIに特化したセキュリティテスト
- [AIシステムの脅威モデリング](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - AI脅威モデリングの手法
- [AIのプライバシーエンジニアリング](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - プライバシーを保護するAI技術

### コンプライアンスとガバナンス
- [AIにおけるGDPRコンプライアンス](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - AIシステムにおけるプライバシーコンプライアンス
- [AIガバナンスフレームワーク](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - 責任あるAIの実装
- [AIサービス向けSOC 2](https://learn.microsoft.com/compliance/regulatory/offering-soc) - AIサービスプロバイダー向けセキュリティ管理策
- [AIにおけるHIPAAコンプライアンス](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - 医療AIのコンプライアンス要件

### DevSecOpsと自動化
- [AI向けDevSecOpsパイプライン](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - セキュアなAI開発パイプライン
- [セキュリティテストの自動化](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - 継続的なセキュリティ検証
- [Infrastructure as Codeのセキュリティ](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - セキュアなインフラストラクチャのデプロイ
- [AI向けコンテナセキュリティ](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - AIワークロードのコンテナ化におけるセキュリティ

### 監視とインシデント対応  
- [AIワークロード向けAzure Monitor](https://learn.microsoft.com/azure/azure-monitor/overview) - 包括的な監視ソリューション
- [AIセキュリティインシデント対応](https://learn.microsoft.com/security/compass/incident-response-playbooks) - AIに特化したインシデント対応手順
- [AIシステム向けSIEM](https://learn.microsoft.com/azure/sentinel/overview) - セキュリティ情報イベント管理
- [Microsoft Sentinelの脅威インテリジェンス](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - 脅威インテリジェンスフィードをセキュリティ監視に統合

## 🔄 継続的な改善

### 進化する標準に対応し続ける
- **MCP仕様の更新**: MCP仕様の公式な変更やセキュリティ勧告を確認する
- <strong>脅威インテリジェンス</strong>: AIセキュリティの脅威フィードや脆弱性データベースを購読する  
- <strong>コミュニティへの参加</strong>: MCPセキュリティコミュニティの議論やワーキンググループに参加する
- <strong>定期的な評価</strong>: 四半期ごとにセキュリティ態勢を評価し、それに応じて対策を更新する

### MCPセキュリティへの貢献
- <strong>セキュリティ研究</strong>: MCPセキュリティの研究や脆弱性開示プログラムに貢献する
- <strong>ベストプラクティスの共有</strong>: セキュリティの実装や得られた教訓をコミュニティと共有する
- <strong>標準の策定</strong>: MCP仕様の策定やセキュリティ標準の作成に参加する
- <strong>ツールの開発</strong>: MCPエコシステム向けのセキュリティツールやライブラリを開発して共有する

---

*このドキュメントは、2026年9月9日時点のMCPセキュリティのベストプラクティスをまとめたもので、
MCP仕様に基づいています `2026-07-28`。
プロトコルや脅威の状況の変化に応じて、定期的に見直す必要があります.*

## 要点

各操作を個別に認可し、外部コンテンツを信頼できないものとして扱い、
ハンドルを持っていることに依存せず状態を保護してください。

## 次の内容

- 前へ： [セキュリティレッスン](./README.md)
- 次の任意コンテンツ： [MCPセキュリティのベストプラクティス](./mcp-security-best-practices.md)
- 戻る： [セキュリティモジュールの概要](./README.md)
- 基本的な学習を続ける： [シンプルな認証](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->