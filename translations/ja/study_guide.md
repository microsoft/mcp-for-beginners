# MCP初心者向け学習ガイド

MCPの理解から、構築、セキュリティ保護、活用までの5つのステージを進みます
独自の統合を作成しましょう。 [メインのREADME](./README.md)から始め、以下のレッスン
マップを使って学習計画を立て、不慣れな用語を調べるときは
[用語集](./00-Introduction/glossary.md) を参照してください。

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
仕様とリンク先のカリキュラム項目は、
2026年12月3日に確認しました。レッスンの対象リビジョンは、すべての外部
ホストやサービスがそれをサポートすることを保証するものではありません。各レッスンの互換性に関する注意事項に従ってください。

## 学習経路を選ぶ

- **MCPが初めての方:** 「 [理解する](#stage-1-understand)」から始めて、
  [構築](#stage-2-build), [セキュリティ保護](#stage-3-secure)、
  [活用](#stage-4-apply) を終えてから、 [さらに学ぶ](#stage-5-go-further) トピックを選びましょう。
- **任意の短縮コース:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **所要時間の目安：180～345分 (約3～6時間)（セットアップ時間を除く）。.** この経路では
  「構築」のレッスンを省略します。LLMクライアント、ホスト統合、またはリモートトランスポートに [ステージ2](#stage-2-build) を参照してください。
  依存する前に、必要に応じて後から戻って学習してください。
- **ローカルサーバーをすでに構築した方:** 「理解する」と「構築」の到達目標を確認し、
  その後、「セキュリティ保護」から始めましょう。すべての実装ではなく、1つの言語を選んでください。
- **クラウドアクセスなしで学習する方:** 「理解する」と、「構築」にあるローカル
  サーバー/およびクライアントの演習に取り組んでください。モデルプロバイダー、IDプロバイダー、
  デプロイの演習には、それぞれ別の前提条件があります。カリキュラムを読むだけのために
  サービスをプロビジョニングする必要はありません。

## 始める前に

「理解する」にはMCPの経験もクラウドアカウントも必要ありません。「構築」では、サポート対象の言語を1つ使って
ファイルを編集し、ターミナルコマンドを実行できることが望まれます。
「 [はじめに](./03-GettingStarted/README.md) 」を使って、その言語の
ランタイム、パッケージマネージャー、エディターを準備してください。各サンプルのREADMEには、固有の
依存関係とコマンドが記載されています。

「 [ホスト](./00-Introduction/glossary.md#host) 」はモデルへのアクセスと権限を管理し、
その [クライアント](./00-Introduction/glossary.md#client) は
[サーバー](./00-Introduction/glossary.md#server)と通信します。モデルは
[ツール](./00-Introduction/glossary.md#tool) 呼び出しを提案できますが、MCPクライアントではありません。
実際のデータや書き込み可能なツールに接続する前に、まずローカルの計算機から始めましょう。

**レベルは、開始時に必要なスキルを示します:** 初級はMCPの経験がないこと、中級はローカルツールを構築・確認できること、上級はさらにテストを行い、その認可境界を説明できることを意味します。
中級はローカルツールを構築・確認できること、上級はさらにテストを行い、その認可境界を説明できることを意味します。
—

**すべての所要時間は計画用の目安であり、実測した完了時間ではありません。.** 概念や事例研究の読解には
20～40分、通常の実習レッスンには45～90分、上級の統合には60～120分を見込んでください。通常と異なるものは、
以下に示します。時間には、ランタイムのインストール、ダウンロード、クラウドのプロビジョニング、
トラブルシューティングは含まれません。ナビゲーション用の索引や、別の言語による解決方法は、
追加の時間計測対象レッスンではありません。
—

## 5段階の学習パス

| ステージ | 目標 | 次に進む準備ができた状態 |
| --- | --- | --- |
| [1. 理解する](#stage-1-understand) | プロトコルとその境界を説明する | ホスト、クライアント、サーバー、ツール、リソース、プロンプトを区別できる。 |
| [2. 構築](#stage-2-build) | ローカルサーバーとクライアントを実行して確認する | ツールを呼び出し、その引数と結果を確認し、トランスポートを説明できる。 |
| [3. セキュリティ保護](#stage-3-secure) | 統合を共有する前にアクセスを保護する | 認証と認可を区別し、権限のない操作を拒否できる。 |
| [4. 活用](#stage-4-apply) | 実際のシナリオで統合をテストして使用する | テストの成功を示し、失敗を説明し、デプロイ時の制御を正当化できる。 |
| [5. さらに学ぶ](#stage-5-go-further) | 専門分野を選ぶ、または貢献する | 選択した分野を修了し、その前提と制限事項を文書化できる。 |

各レッスンには、以下の <strong>主な所属ステージ</strong> が1つあります。フォルダー番号は変わりません。
学習順序は単純なディレクトリ順ではありません。補足サンプルや解答の
READMEは、親レッスンと同じステージに属します。参考資料と
用語集は、どのステージでも必要に応じて参照できます。

## ステージ1：理解する

**開始条件:** MCPの経験は不要です。 **レベル:** 初級。
以下の順に読みましょう。用語集は暗記するのではなく、参考資料として使ってください。

| 順序 | レッスン | 所要時間の目安 |
| --- | --- | --- |
| 1 | [00 はじめに](./00-Introduction/README.md) | 20～40分 |
| 2 | [01 基本概念](./01-CoreConcepts/README.md) | 20～40分 |
| 3 | [2026-07-28仕様](./01-CoreConcepts/mcp-2026-07-28.md) | 20～40分 |

**チェックポイント:** ホストがクライアントを使ってサーバーを呼び出す仕組みを説明し、
それぞれ1つずつ例を挙げてください。 [リソース](./00-Introduction/glossary.md#resource),
[プロンプト](./00-Introduction/glossary.md#prompt)、ツールの例を挙げ、ツールの
説明があっても、その実行権限が付与されるわけではない理由を説明してください。その後、「構築」に進みましょう。

## ステージ2：構築

**開始条件:** 「理解する」のチェックポイントを達成し、プログラミング環境を1つ設定していること。
**レベル:** 初級。「
[環境のセットアップ](./03-GettingStarted/README.md)」から始め、その後は基本の順序に従ってください。
LLMクライアントには、該当レッスンに記載されたプロバイダー設定が必要です。
認証情報をソースファイルに記載しないでください。

| 順序 | レッスン | 所要時間の目安 |
| --- | --- | --- |
| 1 | [03.01 初めてのサーバー](./03-GettingStarted/01-first-server/README.md) | 45～90分 |
| 2 | [03.02 クライアント](./03-GettingStarted/02-client/README.md) | 45～90分 |
| 3 | [03.03 LLMを使ったクライアント](./03-GettingStarted/03-llm-client/README.md) | 45～90分 |
| 4 | [03.04 VS Code統合](./03-GettingStarted/04-vscode/README.md) | 45～90分 |
| 5 | [03.05 stdioトランスポート](./03-GettingStarted/05-stdio-server/README.md) | 45～90分 |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45～90分 |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30～45分 |
| 任意 | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45～90分 |
| 任意 | [03.12 MCPホストの設定](./03-GettingStarted/12-mcp-hosts/README.md) | 45～90分 |
| 任意 — クラウドが必要 | [03.16 Foundry Toolboxとは？](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure、有料リソース) | 30～45分 |

03.02では、 [完全なクライアント例](./03-GettingStarted/02-client/complete_examples.md)
は任意の補足資料であり、時間計測対象となる追加の基本ステップではありません。

任意のレッスンは、別のホスト/ツールの練習であり、
後続のすべてのレッスンの前提条件ではありません。記載されているエディターとアカウントの要件を確認してください。
モデルプロバイダーのアカウントがない場合は、まずローカルサーバーと/クライアント
およびトランスポートの演習を完了し、後でLLM演習に戻ってください。

Inspectorでは、パッチ適用済みの2.18.0リリースを使い、最新のプロトコルを選択してください。
レジストリにそのバージョンがない場合は、
[Inspectorガイド](./03-GettingStarted/13-mcp-inspector/README.md) に
ソースからビルドするCLIの代替手段へのリンクがあります。該当する2.17.0リリースで代用しないでください。

**チェックポイント:** クライアントを通じて計算機を呼び出し、結果を確認し、
次の違いを説明してください。 [stdio](./00-Introduction/glossary.md#stdio) と
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
必要であれば、 [03.08 テスト](./03-GettingStarted/08-testing/README.md)
にあるローカル検証を今のうちに練習してください。このレッスンの主な所属ステージは「活用」です。認証されていない例はローカルにとどめ、機密データを使ったりサーバーを共有したりする前に、
「セキュリティ保護」に進んでください。

## ステージ3：セキュリティ保護

**開始条件:** 「構築」のチェックポイント。 **レベル:** 実習は中級ですが、
セキュリティの概要は初級者でも取り組めます。補足資料には、
それぞれのレベルが記載されています。
アプリケーションに認証情報を追加する前に、概要を読んでください。

| 順序 | レッスン | 所要時間の目安 |
| --- | --- | --- |
| 1 | [02 セキュリティの概要](./02-Security/README.md) | 20～40分 |
| 2 | [03.11 シンプルな認証](./03-GettingStarted/11-simple-auth/README.md) | 60～120分 |
| 3 | [05 OAuth認可](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60～120分 |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60～120分 |

Entraの演習には、テナントと/アプリケーションの設定が必要です。詳細は
READMEに記載されています。必要なアクセス権がない場合は、プロビジョニングせずに設計を読んでください。
基本認証や単独の
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) のデモは、MCPのHTTP認可フローの代わりには
なりません。

必要に応じて、以下の補足資料を利用してください。すべて「セキュリティ保護」に属します。エンタープライズ向け
チェックリストは任意の参考資料であり、最初のローカルサーバーを構築するための前提条件ではありません。

| 資料または演習 | レベル | 所要時間の目安 |
| --- | --- | --- |
| [セキュリティのベストプラクティス](./02-Security/mcp-security-best-practices.md) | 中級～上級 | 30分 |
| [セキュリティ制御](./02-Security/mcp-security-controls.md) | 上級 | 40分 |
| [ベストプラクティスのクイックリファレンス](./02-Security/mcp-best-practices.md) | 中級 | 30分 |
| [Azure Content Safetyの概念](./02-Security/azure-content-safety.md) | 初級～中級 | 20分 |
| [Azure Content Safetyの実装](./02-Security/azure-content-safety-implementation.md) (設計リファレンス) | 中級 | 20分 |
| [CIMDと従来のDCRの比較](./02-Security/samples/cimd-dcr-auth/README.md) | 上級 | 60～120分 |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) は
クライアントメタデータを記述します。 [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
は非推奨となった登録方式です。

**チェックポイント:** 次の違いを説明してください。 [認証](./00-Introduction/glossary.md#authentication)
と [認可](./00-Introduction/glossary.md#authorization)の違いを説明し、
アクセストークンがどのサービス向けのものかを特定し、ローカル演習で
権限のないリクエストが拒否されることを実演してください。OAuthとEntraのレッスンは
モジュール05に格納されていますが、ここに属します。デプロイのレッスンや
IDに依存する「さらに学ぶ」の統合に進む前に、これらを復習してください。

## ステージ4：活用

**開始条件:** 「セキュリティ保護」のチェックポイント。 **レベル:** 中級。
モジュール03に戻ってテストとデプロイに取り組み、その後、
モジュール04でスキルを活用し、08で信頼性を確認してから、09の事例研究を選びましょう。
デプロイには、レッスンに記載されたプラットフォーム固有の前提条件が必要であり、
費用が発生する場合があります。デプロイ設計があっても、環境の準備が整っている証明にはなりません。

| 順序 | レッスン | 所要時間の目安 |
| --- | --- | --- |
| 1 | [03.08 テスト](./03-GettingStarted/08-testing/README.md) | 45～90分 |
| 2 | [03.09 デプロイ](./03-GettingStarted/09-deployment/README.md) | 60～120分 |
| 3 | [04 実践的な実装](./04-PracticalImplementation/README.md) | 60～120分 |
| 4 | [04 ページネーション](./04-PracticalImplementation/pagination/README.md) | 45～90分 |
| 任意の演習 | [04 キャッシュ](./04-PracticalImplementation/caching/README.md) | 30～45分 |
| 5 | [08 ベストプラクティス](./08-BestPractices/README.md) | 20～40分 |
| 任意の演習 | [08 信頼性サイドカー](./08-BestPractices/reliability-sidecars/README.md) | 60～120分 |
| 任意の演習 | [08 ツール設計](./08-BestPractices/tool-design/README.md) | 60～90分 |
| 6 | [09 事例研究の概要](./09-CaseStudy/README.md) | 20～40分 |

基本の演習を終えてから、事例研究を選んでください。以下は選択肢であり、参照されているサービスをすべてデプロイする
必要はありません。

| 事例研究 | 所要時間の目安 |
| --- | --- |
| [旅行代理店](./09-CaseStudy/travelagentsample.md) | 20～40分 |
| [Azure DevOpsとYouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20～40分 |
| [ドキュメント検索、学習計画、エディター統合](./09-CaseStudy/docs-mcp/README.md) | 45～90分 |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20～40分 |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20～40分 |
| [ソーシャルへの投稿](./09-CaseStudy/publora-social-publishing.md) | 20～40分 |

**チェックポイント:** 選んだサンプルのチェックを実行し、想定される失敗を1つ説明して、
外部サービスと必要な権限を特定します。
共有する前に、Secureに戻り、構成を変更した後にTestingを再度実施します。
「さらに学ぶ」分岐に進みます。すべての分岐を完了する必要はありません。

## ステージ5：さらに学ぶ

**開始条件:** チェックポイントを適用し、以下の分岐ごとの前提条件も満たしてください。
上級レッスンをディレクトリ順にすべて読むのではなく、目標に役立つトピックを選んでください。
上級トピックの [索引](./05-AdvancedTopics/README.md)
と [サンプルの索引](./05-AdvancedTopics/samples/README.md) から、各実装に関連する
教材を見つけられます。OAuthとEntraは引き続きSecureで扱います。

### 実装を拡張する

**レベル:** 上級。テスト済みのローカルサーバーを出発点として使用します。
プロバイダーを利用するトピックでは、各レッスンに記載された認証情報とリソースが必要です。
直接プロバイダーを使って生成する方法は、非推奨となったMCP Sampling機能ではありません。
直接生成の演習では、Responses APIとreasoning-effort設定に対応した、サポート対象のデプロイを選びます。
レッスンの前提条件と費用を確認してください。ローカルテストにはクラウドアカウントは不要です。
ローカルテストにはクラウドアカウントは不要です。

| レッスン | 追加の前提条件または重点項目 | 所要時間の目安 |
| --- | --- | --- |
| [03.10 サーバーの高度な利用](./03-GettingStarted/10-advanced/README.md) | ツール、リソース、プロンプト | 60～120分 |
| [03.14 ユーザーまたはモデルに尋ねる (移動済み)](./03-GettingStarted/14-sampling/README.md) | 古いブックマーク向けに残されています。3.18を参照します (ユーザーに尋ねる) および5.6または3.3の (モデルに尋ねる) | 5分 |
| [03.15 MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | Appsをサポートする互換ホスト | 60～120分 |
| [03.16 Foundry Toolboxとは？](./03-GettingStarted/16-foundry-toolbox/README.md) (任意 — クラウドが必要) | AzureサブスクリプションとToolboxを備えたFoundryプロジェクト (有料リソース) | 30～45分 |
| [03.17 ステートレス要求と明示的ハンドル](./03-GettingStarted/17-stateless-core/README.md) | 最初のサーバー/クライアントのレッスン。Python、TypeScript、またはC# (JavaとRustの移植版ではコアのやり取りのみを扱います)。クラウド依存なし | 45～60分 |
| [03.18 複数回のやり取りによるユーザー入力](./03-GettingStarted/18-multi-round-trip/README.md) | ステートレス要求。Python、TypeScript、またはC#。機密でないローカル入力。PythonのURLモードと、JavaのURLモード互換クライアント | 45～60分 |
| [03.19 サブスクリプションと変更イベント](./03-GettingStarted/19-subscriptions/README.md) | ステートレス要求とキャッシュの演習。Pythonのみ。クラウド依存なし | 30～45分 |
| [03.20 11月版のピアを移行し、実行されたプロトコルを検証する](./03-GettingStarted/20-migrate-legacy-peer/README.md) | ステートレス要求。Pythonの演習と、Python、TypeScript、C#、Java、Rust向けの移行カード。クラウド依存なし | 60～75分 |
| [05 Azure統合](./05-AdvancedTopics/mcp-integration/README.md) | 実環境での作業に向けたAzure構成 | 60～120分 |
| [05 マルチモダリティ](./05-AdvancedTopics/mcp-multi-modality/README.md) | 選択したメディアに対するモデル/プロバイダーのサポート | 60～120分 |
| [05 OAuthデプロイ設計の付録](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (任意) | [ローカルOAuthレッスン](./05-AdvancedTopics/mcp-oauth2-demo/README.md) と [ケーススタディ](./09-CaseStudy/README.md) | 60～120分 |
| [05 明示的なコンテキスト](./05-AdvancedTopics/mcp-root-contexts/README.md) | リソースURIと認可 | 60～120分 |
| [05 ルーティング](./05-AdvancedTopics/mcp-routing/README.md) | 要求処理とツールスキーマ | 60～120分 |
| [05 モデルを直接呼び出す](./05-AdvancedTopics/mcp-sampling/README.md) | 明示的なモデルプロバイダー構成、コスト上限、同意 | 60～120分 |
| [05 スケーリング](./05-AdvancedTopics/mcp-scaling/README.md) | 信頼性とデプロイに関するレッスンを適用する | 60～120分 |
| [05 セキュリティ強化](./05-AdvancedTopics/mcp-security/README.md) | まずSecureを再確認する | 60～120分 |
| [05 Web検索ツールのサンプル](./05-AdvancedTopics/web-search-mcp/README.md) | 実際の検索に必要なSerpAPI認証情報 | 60～120分 |
| [05 リアルタイムストリーミング](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | ストリーミング可能なHTTPとキャンセル | 60～120分 |
| [05 リアルタイム検索](./05-AdvancedTopics/mcp-realtimesearch/README.md) | 検索ワークフローと結果処理 | 60～120分 |
| [05 Foundryエージェント統合](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | 実環境での統合に向けたFoundry構成 | 60～120分 |
| [05 コンテキストエンジニアリング](./05-AdvancedTopics/mcp-contextengineering/README.md) | 明示的なコンテキストとツールの結果 | 60～120分 |
| [05 カスタムトランスポート](./05-AdvancedTopics/mcp-transport/README.md) | 標準トランスポートとJSON-RPC | 60～120分 |
| [05 プロトコル機能](./05-AdvancedTopics/mcp-protocol-features/README.md) | 検出、メタデータ、エラー | 60～120分 |
| [05 敵対的マルチエージェント推論](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | エージェントのオーケストレーションと制限付きツールアクセス | 60～120分 |
| [05.18 Foundry Toolboxを使用したホスト型エージェント](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (任意 — クラウドが必要) | レッスン03.16。Azureサブスクリプション、Toolboxを備えたFoundryプロジェクト、デプロイ済みモデル (有料リソース)。Pythonまたは.NETのみ | 60～90分 |
| [05.19 ベータ拡張機能：Skills、Server Cards、Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (選択科目) | プロトコル機能。Pythonのみ。ローカルのポーリングモードEventsフィクスチャ | 45～60分 |
| [05.20 Tasks拡張機能：promiseではなくタスクを返す](./05-AdvancedTopics/mcp-tasks/README.md) | プロトコル機能。PythonまたはC#。ローカルのタスクストア | 60～75分 |
| [05.21 ゲートウェイポリシー：ゲートウェイが実際に転送する要求を認可する](./05-AdvancedTopics/mcp-gateway-policy/README.md) | ステートレス要求とOAuthの基礎。PythonまたはTypeScript。ローカル発行者。任意のAPIMポリシーは適用されません | 75～90分 |
| [05.22 エンタープライズ認証：このトークンの発行者と対象者は？](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | OAuthの基礎と [セキュリティのレッスン](./02-Security/README.md)。PythonまたはTypeScript。ローカル発行者のみ。EntraまたはOktaのテナントは不要 | 60～90分 |

### コミュニティから学ぶ

**レベル:** 中級。具体的な質問、または話し合いたい小さな変更を用意してください。
06を読んでから07を読みます。サーバーガイドは、掲載された統合すべての推奨を意味するものではなく、参考資料として使用してください。
。

| レッスン | 所要時間の目安 |
| --- | --- |
| [06 コミュニティへの貢献](./06-CommunityContributions/README.md) | 20～40分 |
| [06 発見することと信頼することは同じではない](./06-CommunityContributions/discover-vs-trust/README.md) | 45～60分 |
| [07 初期導入から得た教訓](./07-LessonsfromEarlyAdoption/README.md) | 20～40分 |
| [07 Microsoft MCPサーバーガイド](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20～40分 |

### ワークフローを完成させる

**レベル:** 中級。
[モジュール10の前提条件](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
に従って、Python、Git、エディター、選択したブラウザーの/モデル演習を準備します。
以下の演習を順番に完了してください。

| 演習 | 所要時間の目安 |
| --- | --- |
| [10.1 モデルとエージェントを探る](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45～90分 |
| [10.2 ブラウザーエージェントを接続する](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45～90分 |
| [10.3 天気サーバーを構築する](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45～90分 |
| [10.4 開発ワークフローを自動化する](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45～90分 |

### データベース検索を追加する

**レベル:** 上級。
[データベースとRAGの演習概要](./11-MCPServerHandsOnLabs/README.md)
を参照し、オフライン演習か、構成済みPostgreSQLを使った/Azureでの作業かを選択してください。
学ぶ [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
と [埋め込みを](./00-Introduction/glossary.md#embedding) アプリケーションの概念として学びます。
追加のMCPプリミティブとしてではありません。演習は1つのアプリケーションを構築するため、順番に進めてください。

| 演習 | 所要時間の目安 |
| --- | --- |
| [11.00 はじめに](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45～90分 |
| [11.01 アーキテクチャ](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45～90分 |
| [11.02 セキュリティ](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45～90分 |
| [11.03 セットアップ](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45～90分 |
| [11.04 データベース](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45～90分 |
| [11.05 MCPサーバー](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45～90分 |
| [11.06 ツール](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45～90分 |
| [11.07 セマンティック検索](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45～90分 |
| [11.08 テスト](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45～90分 |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45～90分 |
| [11.10 デプロイ](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45～90分 |
| [11.10 選択科目：実際に動作する2つのレプリカ](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45～60分 |
| [11.11 監視](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45～90分 |
| [11.12 ベストプラクティス](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45～90分 |

### 別のホストを試す

**レベル:** 中級。
[ツール概要](./12-tooling/README.md) を参照し、サーバーを接続する前にホストでサポートされている
プロトコルのリビジョンと権限モデルを確認してください。

| レッスン | 所要時間の目安 |
| --- | --- |
| [12.01 GitHub CopilotアプリでのMCP](./12-tooling/01-copilot-app/README.md) | 45～90分 |

**チェックポイント:** 選択した分岐で追加される内容を説明し、利用可能な場合はローカルの
演習を再現して、ローカルのフィクスチャとプロバイダーの実際の
動作を区別します。トランスポート、認証情報、データアクセス、
副作用を変更した場合は、TestingとSecureに戻ってください。

## 学習を続ける

定義については [用語集](./00-Introduction/glossary.md) を、プロトコルの
[公式MCPドキュメント](https://modelcontextprotocol.io/) については仕様の
ガイダンスを、SDKと仕様の開発については [MCP GitHub組織](https://github.com/modelcontextprotocol)
を参照してください。

小さな改善に貢献するには、
[コミュニティへの貢献](./06-CommunityContributions/README.md).
カリキュラムには、言語別のサンプル、ソースの図解、自動生成された翻訳が含まれています。ソースを変更する際は、
英語のレッスンとそのサンプルREADMEを出発点として
ください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->