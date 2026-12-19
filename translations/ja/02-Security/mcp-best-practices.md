# MCPセキュリティ クイックリファレンス

このレッスンは、次を対象とします [MCP仕様 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**レベル:** 中級者向けリファレンス。 **所要時間:** 30分（
セットアップ時間を除く）。

**前提条件:** まず [セキュリティレッスン](./README.md) を完了してください。
トークンの **audience（対象者）** は、そのトークンが使用されるサービスを識別します。 **scope（スコープ）**
は許可された操作を指定します。OAuthとリクエストに関する用語については、 [上級者向け用語](./README.md#terms-for-the-advanced-references)
を参照してください。

## 学習目標

このリファレンスを読むと、次のことができるようになります。

- ツールに対する認証、認可、入力処理のチェック項目を特定する。
- 状態ハンドルやコンテンツフィルターが権限を与えるものではない理由を説明する。

## このリファレンスの使い方

最初に確認する際は、必須の制御、入力検証、
認証、アプリケーション状態に注目してください。残りのセクションは、
より複雑なデプロイ向けの任意のアイデアであり、インストール必須の製品一覧ではありません。
たとえば、ツールがファイルを読み取る場合は、呼び出し元がそのファイルを読み取る権限を持つこと、
および解決されたパスが許可されたディレクトリ内にとどまることを確認します。

**確認:** 予測困難なファイルハンドルがあれば、読み取りを認可するのに十分ですか？
いいえ。リクエストごとに、呼び出し元とその特定のファイルへのアクセス権を確認してください。
詳しい確認には [制御リファレンス](./mcp-security-controls.md) を参照してください。

この包括的なガイドでは、
Model Context Protocol (（MCP）) システムの実装における
**MCP仕様 2026-07-28** および現行の業界標準に基づく、不可欠なセキュリティのベストプラクティスを説明します。これらの
プラクティスは、従来のセキュリティ上の懸念と、MCPのデプロイに特有の
AI固有の脅威の両方に対処します。

プロトコル要件の根拠として、 [MCP `2026-07-28` 仕様、](https://modelcontextprotocol.io/specification/2026-07-28/),
[認可要件、](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
および [公式のセキュリティガイダンス](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
を参照してください。

## 現在のリクエストモデル

予約済みのプロトコルバージョン、クライアントID、ケイパビリティを、すべてのリクエストで
`_meta` に含めて送信します。HTTPではさらに `MCP-Protocol-Version`,
`Mcp-Method`が必要であり、 `Mcp-Name` 名前付き操作にはを使用します。 `server/discover`;
ハンドシェイクやプロトコルセッションはありません。ディスパッチ前にHostとOriginを検証します。
を使用し、 `resultType` 呼び出し元に依存するデータにはプライベートキャッシュの指定を使用します。

追加の入力にはMRTRを使用し、再試行ごとに再認可し、保護対象のものを
`requestState` プリンシパル、操作、有効期限に関連付けます。ツールの出力や
リソースのテキストは信頼できないデータとして扱います。アプリケーション状態には、接続ではなく、明示的な引数とプリンシパルに紐づく
ハンドルを使用します。
[完全版のリクエストモデルチェックリスト](./README.md#secure-the-current-request-model)
および [認可のサンプル](./samples/cimd-dcr-auth/README.md).

## 重大なセキュリティ要件

### 必須のセキュリティ制御 (MUST要件)

1. <strong>トークンの検証</strong>: MCPサーバーは、 **MUST NOT（してはならない）** MCPサーバー自体に対して明示的に発行されていないトークンを受け入れる
2. <strong>認可の検証</strong>: 認可を実装するMCPサーバーは、 **MUST（しなければならない）** すべての受信リクエストを検証する
3. <strong>ユーザーの同意</strong>: 静的なサードパーティークライアントIDを使用するMCPプロキシサーバーは、 **MUST（しなければならない）** 認可フローを転送する前に、各MCPクライアントから明示的な同意を得る
4. <strong>状態ハンドルのセキュリティ</strong>: MCPサーバーは、 **MUST NOT（してはならない）** 次のものの所持を認証として扱う
	アプリケーション状態ハンドル。また、 **MUST（しなければならない）** これを使用するすべての
	リクエストを認可する

## セキュリティの基本対策

### 1. 入力の検証とサニタイズ
- <strong>入力の検証</strong>: ツール引数をスキーマおよびビジネスルールに照らして検証します。取得したコンテンツは信頼できないものとして扱います。検証だけでは、すべてのプロンプトインジェクションを防げるわけではありません。
- <strong>パラメータスキーマの適用</strong>: すべてのツールパラメータとAPI入力に対して、厳格なJSON Schema検証を実装します
- <strong>コンテンツフィルタリング</strong>: 適切な場合は、Microsoft Prompt ShieldsやAzure Content Safetyなどの検出ツールを使用します。検査を通過しても、コンテンツの安全性が保証されるわけではありません
- <strong>出力のサニタイズ</strong>: ユーザーや下流システムに提示する前に、すべてのモデル出力を検証し、サニタイズします

### 2. 認証と認可の徹底  
- **外部IDプロバイダー**: 独自の認証を実装するのではなく、確立されたIDプロバイダーに認証を委任します (Microsoft Entra ID、OAuth 2.1プロバイダー) を利用します
- <strong>クライアント登録</strong>: Client ID Metadata Documentsまたは事前登録を優先します。非推奨のDynamic Client Registrationは互換性のためにのみ使用します
- **OAuthディスカバリー**: RFC 9728のリソースメタデータと
  `resource_metadata` チャレンジを公開します。RFC 8707を `resource` 認可リクエストと
  トークンリクエストの両方に含めます
- **PKCEとレスポンス検証**: S256を使用します。RFC 9207が存在する場合は、 `iss`
  広告の有無にかかわらず、トークン交換前に完全一致で検証します。
  サポートが広告されている場合に `iss` が欠落していれば拒否します
- **Issuerに紐づく資格情報**: 登録とトークンをIssuerに紐づけます。
  認可サーバーを変更する場合は再登録します
- <strong>メタデータの取得</strong>: CIMDの識別情報/リダイレクト検証とSSRF
  について、解決されたアドレス、リダイレクト、DNSの変更、サイズ、タイムアウトを制御します
- <strong>きめ細かな権限</strong>: 最小権限の原則に従い、ツールごとにきめ細かな権限を実装します
- <strong>トークンライフサイクルの管理</strong>: 適切なオーディエンス検証と安全なローテーションを伴う、短命のアクセストークンを使用します
- <strong>多要素認証</strong>: 人間による管理アクセスにはMFAを必須とし、サービスワークロードには適切な非対話型資格情報を使用します

### 3. 安全な通信プロトコル
- <strong>トランスポート層セキュリティ</strong>: 適切な証明書検証を伴うHTTPSを使用します
	リモートHTTPによるMCP通信にはこれを使用し、ローカルstdioサーバーにはプロセス分離と環境
	資格情報を使用します
- <strong>エンドツーエンド暗号化</strong>: 転送中および保存時の機密性の高いデータには、追加の暗号化レイヤーを実装します
- <strong>証明書管理</strong>: 自動更新プロセスを導入し、証明書のライフサイクルを適切に管理します
- <strong>プロトコルバージョンの適用</strong>: MCPを使用し、 `2026-07-28`、必須の
	バージョンメタデータをすべてのリクエストに含め、サポート対象外のバージョンを拒否します

### 4. 高度なレート制限とリソース保護
- <strong>多層レート制限</strong>: ユーザー、資格情報、
  操作、ツール、リソースごとにレート制限を実装し、悪用を防止します
- <strong>適応型レート制限</strong>: 利用パターンや脅威の兆候に応じて調整する、機械学習ベースのレート制限を使用します
- <strong>リソースクォータの管理</strong>: コンピューティングリソース、メモリ使用量、実行時間に適切な上限を設定します
- **DDoS対策**: 包括的なDDoS対策とトラフィック分析システムを導入します

### 5. 包括的なログ記録と監視
- <strong>構造化監査ログ</strong>: すべてのMCP操作、ツール実行、セキュリティイベントについて、詳細で検索可能なログを実装します
- <strong>リアルタイムのセキュリティ監視</strong>: MCPワークロード向けに、AIを活用した異常検出機能を備えるSIEMシステムを導入します
- <strong>プライバシーに配慮したログ記録</strong>: データプライバシー要件や規制を尊重しながら、セキュリティイベントを記録します
- <strong>インシデント対応との統合</strong>: ログ記録システムを自動化されたインシデント対応ワークフローに接続します

### 6. 強化された安全なストレージ対策
- <strong>ハードウェアセキュリティモジュール</strong>: HSMを利用した鍵ストレージを使用します (Azure Key Vault、AWS CloudHSM) を重要な暗号処理に使用します
- <strong>暗号鍵の管理</strong>: 暗号鍵の適切なローテーション、分離、アクセス制御を実装します
- <strong>シークレットの管理</strong>: すべてのAPIキー、トークン、資格情報を専用のシークレット管理システムに保存します
- <strong>データ分類</strong>: 機密性レベルに基づいてデータを分類し、適切な保護対策を適用します

### 7. 高度なトークン管理
- <strong>トークンパススルーの防止</strong>: セキュリティ制御を迂回するトークンパススルーパターンを明示的に禁止します
- <strong>オーディエンスの検証</strong>: トークンのオーディエンスクレームが、意図されたMCPサーバーの識別情報と一致することを常に検証します
- <strong>クレームベースの認可</strong>: トークンのクレームとユーザー属性に基づく、きめ細かな認可を実装します
- <strong>トークンのバインド</strong>: トークンが意図されたMCPリソースを対象としていることを検証し、
	アプリケーション状態ハンドルをサーバー側で認証済みプリンシパルに紐づけます

### 8. 安全なアプリケーション状態

- <strong>暗号学的に安全な状態ハンドル</strong>: 不透明で、予測不可能なハンドルを生成します
	リクエストをまたいで保持される状態用に
- <strong>ユーザー固有の紐づけ</strong>: 各ハンドルをサーバー側で認証済みの
	プリンシパルに紐づけます。クライアントが提供するユーザーIDを信頼してはいけません
- <strong>ライフサイクル制御</strong>: ハンドルを失効させ、呼び出し元が古くなった状態から
	復旧する方法を定めます
- <strong>リクエストごとの認可</strong>: ハンドルが
	提示されるたびに認可を再確認します。ハンドルは名前であり、資格情報ではありません

### 9. AI固有のセキュリティ制御
- <strong>プロンプトインジェクション対策</strong>: スポットライティング、区切り文字、データマーキングの手法とともに、Microsoft Prompt Shieldsを導入します
- <strong>ツールポイズニングの防止</strong>: ツールのメタデータを検証し、動的な変更を監視して、ツールの整合性を確認します
- <strong>モデル出力の検証</strong>: モデル出力をスキャンし、データ漏えい、有害なコンテンツ、セキュリティポリシー違反の可能性を検出します
- <strong>コンテキストウィンドウの保護</strong>: コンテキストウィンドウの汚染や操作攻撃を防止する制御を実装します

### 10. ツール実行のセキュリティ
- <strong>実行環境のサンドボックス化</strong>: リソース制限を設けたコンテナ化された隔離環境で、ツールを実行します
- <strong>ファイルシステムの隔離</strong>: 許可された範囲を適用する前にパスを正規化し、シンボリックリンクを解決します
  パスパラメーターやリソースURIは認可ではありません
- <strong>権限の分離</strong>: 必要最小限の権限と個別のサービスアカウントでツールを実行します
- <strong>ネットワークの分離</strong>: ツール実行環境にネットワークセグメンテーションを実装します
- <strong>実行の監視</strong>: ツールの実行を監視し、異常な動作、リソース使用量、セキュリティ違反を検出します

### 11. 継続的なセキュリティ検証
- <strong>自動セキュリティテスト</strong>: GitHub Advanced Securityなどのツールを使ったセキュリティテストをCI/CDパイプラインに組み込みます
- <strong>脆弱性管理</strong>: AIモデルや外部サービスを含むすべての依存関係を定期的にスキャンします
- <strong>侵入テスト</strong>: MCP実装を特に対象としたセキュリティ評価を定期的に実施します
- <strong>セキュリティコードレビュー</strong>: MCP関連のすべてのコード変更に対し、必須のセキュリティレビューを実施します

### 12. AIのサプライチェーンセキュリティ
- <strong>コンポーネントの検証</strong>: すべてのAIコンポーネントの来歴、整合性、セキュリティを検証します (モデル、埋め込み、API)
- <strong>依存関係の管理</strong>: 脆弱性を追跡しながら、すべてのソフトウェアおよびAI依存関係の最新の一覧を維持します
- <strong>信頼できるリポジトリ</strong>: すべてのAIモデル、ライブラリ、ツールには検証済みの信頼できるソースを使用します
- <strong>サプライチェーンの監視</strong>: AIサービスプロバイダーやモデルリポジトリの侵害を継続的に監視します

## 高度なセキュリティパターン

### 旧方式に関する注記

[Roots、Sampling、Logging、DCRは非推奨ですが、削除されたわけではありません](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
明示的な引数、LLMプロバイダーの直接API、stderr、/OpenTelemetry、
CIMDまたは事前登録を優先します。プロトコルのログ記録を保持する場合は、リクエストごとの
`_meta["io.modelcontextprotocol/logLevel"]`を使用し、 `logging/setLevel`.

### MCPのゼロトラストアーキテクチャ
- **決して信頼せず、常に検証する**: すべてのMCP参加者を継続的に検証します
- <strong>マイクロセグメンテーション</strong>: きめ細かなネットワーク制御とID制御を用いてMCPコンポーネントを隔離します
- <strong>条件付きアクセス</strong>: 状況や行動に応じて適応するリスクベースのアクセス制御を実装します
- <strong>継続的なリスク評価</strong>: 現在の脅威の兆候に基づいて、セキュリティ態勢を動的に評価します

### プライバシーを保護するAIの実装
- <strong>データの最小化</strong>: 各MCP操作で必要最小限のデータのみを公開します
- <strong>差分プライバシー</strong>: 機密データの処理に、プライバシー保護技術を実装します
- <strong>準同型暗号</strong>: 暗号化されたデータを安全に計算するための高度な暗号化技術を使用します
- <strong>連合学習</strong>: データの局所性とプライバシーを保護する分散学習方式を実装します

### AIシステムのインシデント対応
- **AI固有のインシデント対応手順**: AIおよびMCP固有の脅威に合わせたインシデント対応手順を策定します
- <strong>自動対応</strong>: 一般的なAIセキュリティインシデントに対する自動封じ込めと修復を実装します  
- <strong>フォレンジック機能</strong>: AIシステムの侵害やデータ漏えいに備え、フォレンジック対応の準備を整えます
- <strong>復旧手順</strong>: AIモデルのポイズニング、プロンプトインジェクション攻撃、サービス侵害から復旧する手順を確立します

## 実装リソースと標準

### 🏔️ 実践的なセキュリティトレーニング
- **[MCP Security Summitワークショップ (Sherpa)](https://azure-samples.github.io/sherpa/)** - AzureでMCPサーバーを保護するための包括的な実践ワークショップ
- **[OWASP MCP Azureセキュリティガイド](https://microsoft.github.io/mcp-azure-security-guide/)** - リファレンスアーキテクチャとOWASP MCP Top 10の実装ガイダンス

### 公式MCPドキュメント
- [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - 現行のMCPプロトコル仕様
- [MCPセキュリティのベストプラクティス](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - 公式のセキュリティガイダンス
- [MCP認可仕様](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - HTTP認可パターン
- [MCPトランスポート](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - トランスポート要件

### Microsoftのセキュリティソリューション
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - 高度なプロンプトインジェクション対策
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - 包括的なAIコンテンツフィルタリング
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - エンタープライズ向けID・アクセス管理
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - シークレットと資格情報の安全な管理
- [GitHub Advanced Security](https://github.com/security/advanced-security) - サプライチェーンとコードのセキュリティスキャン

### セキュリティ標準とフレームワーク
- [OAuth 2.1セキュリティのベストプラクティス](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - 現行のOAuthセキュリティガイダンス
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Webアプリケーションのセキュリティリスク
- [LLM向けOWASP Top 10](https://genai.owasp.org/download/43299/?tmstv=1731900559) - AI固有のセキュリティリスク
- [NIST AIリスク管理フレームワーク](https://www.nist.gov/itl/ai-risk-management-framework) - 包括的なAIリスク管理
- [ISO 27001:2022](https://www.iso.org/standard/27001) - 情報セキュリティマネジメントシステム

### 実装ガイドとチュートリアル
- [MCP認証ゲートウェイとしてのAzure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - エンタープライズ認証パターン
- [MCPサーバーでのMicrosoft Entra ID](https://den.dev/blog/mcp-server-auth-entra-id-session/) - IDプロバイダーとの統合
- [セキュアなトークンストレージの実装](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - トークン管理のベストプラクティス
- [Confidential AI](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - コンフィデンシャルコンピューティングで、使用中のデータとモデルを保護

### 高度なセキュリティリソース
- [Microsoftセキュリティ開発ライフサイクル](https://www.microsoft.com/sdl) - セキュアな開発手法
- [AIレッドチームガイダンス](https://learn.microsoft.com/security/ai-red-team/) - AIに特化したセキュリティテスト
- [AIシステムの脅威モデリング](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - AIの脅威モデリング手法
- [AIのプライバシーエンジニアリング](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - プライバシーを保護するAI技術

### コンプライアンスとガバナンス
- [AIにおけるGDPRコンプライアンス](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - AIシステムにおけるプライバシーコンプライアンス
- [AIガバナンスフレームワーク](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - 責任あるAIの実装
- [AIサービスのSOC 2](https://learn.microsoft.com/compliance/regulatory/offering-soc) - AIサービスプロバイダー向けセキュリティ管理策
- [AIにおけるHIPAAコンプライアンス](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - 医療AIのコンプライアンス要件

### DevSecOpsと自動化
- [AI向けDevSecOpsパイプライン](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - セキュアなAI開発パイプライン
- [自動セキュリティテスト](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - 継続的なセキュリティ検証
- [Infrastructure as Codeのセキュリティ](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - セキュアなインフラストラクチャのデプロイ
- [AI向けコンテナセキュリティ](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - AIワークロードのコンテナ化におけるセキュリティ

### 監視とインシデント対応  
- [AIワークロード向けAzure Monitor](https://learn.microsoft.com/azure/azure-monitor/overview) - 包括的な監視ソリューション
- [AIセキュリティインシデント対応](https://learn.microsoft.com/security/compass/incident-response-playbooks) - AIに特化したインシデント対応手順
- [AIシステム向けSIEM](https://learn.microsoft.com/azure/sentinel/overview) - セキュリティ情報およびイベント管理
- [Microsoft Sentinelの脅威インテリジェンス](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - 脅威インテリジェンスフィードをセキュリティ監視に統合

## 🔄 継続的な改善

### 進化する標準に対応し続ける
- **MCP仕様の更新**: MCP仕様の公式な変更とセキュリティ勧告を監視する
- <strong>脅威インテリジェンス</strong>: AIセキュリティの脅威フィードと脆弱性データベースを購読する  
- <strong>コミュニティへの参加</strong>: MCPセキュリティコミュニティの議論やワーキンググループに参加する
- <strong>定期的な評価</strong>: 四半期ごとにセキュリティ態勢を評価し、それに応じて対策を更新する

### MCPセキュリティへの貢献
- <strong>セキュリティ研究</strong>: MCPセキュリティの研究や脆弱性開示プログラムに貢献する
- <strong>ベストプラクティスの共有</strong>: セキュリティの実装や得られた教訓をコミュニティと共有する
- <strong>標準の策定</strong>: MCP仕様の策定とセキュリティ標準の作成に参加する
- <strong>ツールの開発</strong>: MCPエコシステム向けのセキュリティツールやライブラリを開発し、共有する

---

*このドキュメントは、2026年9月9日時点のMCPセキュリティのベストプラクティスをまとめたもので、
MCP仕様に基づいて `2026-07-28`。セキュリティ対策は定期的に
プロトコルと脅威の状況の変化に応じて見直す必要があります.*

## 要点

各操作を個別に承認し、外部コンテンツを信頼できないものとして扱い、
ハンドルを持っていることに依存せずに状態を保護してください。

## 次のステップ

- 前へ： [セキュリティレッスン](./README.md)
- 次へ（任意）： [MCPセキュリティのベストプラクティス](./mcp-security-best-practices.md)
- 戻る： [セキュリティモジュールの概要](./README.md)
- コア学習を続ける： [シンプルな認証](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->