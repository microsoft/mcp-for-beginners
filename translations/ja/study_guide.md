# MCP for Beginners 学習ガイド

MCPの理解から構築、セキュリティ保護、活用まで、5つの段階を進みます。
独自の統合を始めるには、 [メインREADME](./README.md)を参照し、
以下のレッスンマップで学習計画を立て、
[用語集](./00-Introduction/glossary.md) を手元に置いて、わからない用語を確認してください。

このレッスンが対象とするのは、 [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
仕様およびリンク先のカリキュラム項目は、
2026年12月3日に確認しました。レッスンの対象リビジョンは、すべての
外部ホストやサービスが対応していることを保証するものではありません。そのレッスンの互換性に関する注意事項に従ってください。

## 自分に合った学習ルートを選ぶ

- **MCPを初めて学ぶ方:** 「理解する」から始めてください。 [理解する](#stage-1-understand)を終えたら、
  [構築する](#stage-2-build), [セキュリティを確保する](#stage-3-secure)、
  [活用する](#stage-4-apply) を完了してから、 [さらに学ぶ](#stage-5-go-further) トピックを選んでください。
- **任意の短縮ルート:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **所要時間の目安は180～345分 (約3～6時間)。セットアップ時間を除く.** このルート
  では「構築する」のレッスンを省略します。後から [ステージ2](#stage-2-build) で再確認してから、
  LLMクライアント、ホスト統合、またはリモートトランスポートを利用してください。
- **すでにローカルサーバーを構築した方:** 「理解する」と「構築する」のマイルストーンを確認し、
  その後「セキュリティを確保する」から始めてください。すべての実装ではなく、1つの言語を選びましょう。
- **クラウドにアクセスせずに学ぶ方:** 「理解する」と、「構築する」のローカル
  サーバー/およびクライアントの演習に取り組んでください。モデルプロバイダー、IDプロバイダー、および
  デプロイの演習にはそれぞれ別の前提条件があります。カリキュラムを読むだけのためにサービスを
  プロビジョニングする必要はありません。

## 始める前に

「理解する」にMCPの経験やクラウドアカウントは必要ありません。「構築する」では、サポート対象の言語を1つ使って、
ファイルを編集し、ターミナルコマンドを実行できることが必要です。
準備には [はじめに](./03-GettingStarted/README.md) を使って、その言語の
ランタイム、パッケージマネージャー、エディターを用意してください。各サンプルのREADMEに、個別の
依存関係とコマンドが記載されています。

「 [ホスト](./00-Introduction/glossary.md#host) はモデルへのアクセスと権限を管理し、
その [クライアント](./00-Introduction/glossary.md#client) は
[サーバー](./00-Introduction/glossary.md#server)と通信します。モデルは
[ツール](./00-Introduction/glossary.md#tool) の呼び出しを提案できますが、MCPクライアントではありません。
実データや書き込み可能なツールに接続する前に、ローカルの計算機から始めてください。

**レベルは受講開始時に必要なスキルを示します:** 初級はMCPの経験が不要、中級はローカルツールを構築して調べられること、上級はさらに
テストを行い、認可の境界を説明できることを意味します。
。

**所要時間はすべて計画用の目安であり、実測した完了時間ではありません.** 概念や事例の読解には
20～40分、通常のハンズオンレッスンには45～90分、上級の統合には
60～120分を見込んでください。例外は以下に示します。時間にはランタイムのインストール、ダウンロード、クラウドのプロビジョニング、
トラブルシューティングは含まれません。ナビゲーション用インデックスや別言語のソリューションは、
追加の所要時間付きレッスンではありません。
。

## 5段階の学習パス

| ステージ | 目標 | 次に進む前にできるようになること |
| --- | --- | --- |
| [1. 理解する](#stage-1-understand) | プロトコルとその境界を説明する | ホスト、クライアント、サーバー、ツール、リソース、プロンプトを区別する。 |
| [2. 構築する](#stage-2-build) | ローカルサーバーとクライアントを実行して調べる | ツールを呼び出し、その引数と結果を確認し、トランスポートを説明する。 |
| [3. セキュリティを確保する](#stage-3-secure) | 統合を共有する前にアクセスを保護する | 認証と認可を区別し、認可されていない操作を拒否する。 |
| [4. 活用する](#stage-4-apply) | 実際のシナリオで統合をテストして使う | テストの成功を示し、失敗を説明し、デプロイ時の制御を正当化する。 |
| [5. さらに学ぶ](#stage-5-go-further) | 専門分野を選ぶ、または貢献する | 選んだ分野を完了し、その前提と制約を文書化する。 |

各レッスンには、以下のいずれか1つの <strong>所属ステージ</strong> があります。フォルダー番号は固定です。
学習順は単純なディレクトリ順とは異なります。補助的なサンプルやソリューションの
READMEは、親レッスンと同じステージに属します。参考資料と
用語集は、どのステージでも必要に応じて参照できます。

## ステージ1：理解する

**受講開始条件:** MCPの経験は不要。 **レベル:** 初級。
以下の順に読み進めてください。用語集は暗記用ではなく、参考資料として利用します。

| 順序 | レッスン | 所要時間の目安 |
| --- | --- | --- |
| 1 | [00 はじめに](./00-Introduction/README.md) | 20～40分 |
| 2 | [01 基本概念](./01-CoreConcepts/README.md) | 20～40分 |
| 3 | [2026-07-28仕様](./01-CoreConcepts/mcp-2026-07-28.md) | 20～40分 |

**チェックポイント:** ホストがクライアントを使ってサーバーを呼び出す仕組みを説明し、
それぞれ1つずつ例を挙げてください。 [リソース](./00-Introduction/glossary.md#resource),
[プロンプト](./00-Introduction/glossary.md#prompt)、ツールの例です。ツールの
説明があっても、それを実行する権限が付与されるわけではない理由を説明してください。「構築する」に進みます。

## ステージ2：構築する

**受講開始条件:** 「理解する」のチェックポイントを達成し、プログラミング環境を1つ設定済みであること。
**レベル:** 初級。「
[環境のセットアップ](./03-GettingStarted/README.md)」を済ませてから、基本の順序に従ってください。
LLMクライアントには、そのレッスンに記載されたプロバイダー設定が必要です。
ソースファイルに認証情報を記載しないでください。

| 順序 | レッスン | 所要時間の目安 |
| --- | --- | --- |
| 1 | [03.01 最初のサーバー](./03-GettingStarted/01-first-server/README.md) | 45～90分 |
| 2 | [03.02 クライアント](./03-GettingStarted/02-client/README.md) | 45～90分 |
| 3 | [03.03 LLMを使ったクライアント](./03-GettingStarted/03-llm-client/README.md) | 45～90分 |
| 4 | [03.04 VS Codeとの統合](./03-GettingStarted/04-vscode/README.md) | 45～90分 |
| 5 | [03.05 stdioトランスポート](./03-GettingStarted/05-stdio-server/README.md) | 45～90分 |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45～90分 |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30～45分 |
| 任意 | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45～90分 |
| 任意 | [03.12 MCPホストの設定](./03-GettingStarted/12-mcp-hosts/README.md) | 45～90分 |
| 任意 — クラウドが必要 | [03.16 Foundry Toolboxとは？](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure、有料リソース) | 30～45分 |

03.02では、 [クライアントの完全なサンプル](./03-GettingStarted/02-client/complete_examples.md)
は任意の補助資料であり、時間を見積もる基本ステップが追加されるわけではありません。

任意のレッスンは、別のホスト/ツールの実践であり、
以降のすべてのレッスンの前提条件ではありません。記載されたエディターとアカウントの要件を確認してください。
モデルプロバイダーのアカウントがない場合は、まずローカルのサーバー、/クライアント
、トランスポートの演習を完了し、後でLLMの演習に戻ってください。

Inspectorでは、パッチ適用済みの2.18.0リリースを使用し、最新のプロトコルを選択してください。
レジストリにそのバージョンがない場合は、
[Inspectorガイド](./03-GettingStarted/13-mcp-inspector/README.md) に、
ソースからビルドするCLIの代替手段がリンクされています。問題のある2.17.0リリースで代用しないでください。

**チェックポイント:** クライアント経由で計算機を呼び出し、結果を確認し、
さらに、 [stdio](./00-Introduction/glossary.md#stdio) と
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
の違いを説明してください。必要であれば、今のうちに [03.08 テスト](./03-GettingStarted/08-testing/README.md)
にあるローカルでの確認方法を実践してください。このレッスンの所属ステージは「活用する」です。認証されていない例はローカルでのみ使用し、
機密データを使う場合やサーバーを共有する前に、「セキュリティを確保する」に進んでください。

## ステージ3：セキュリティを確保する

**受講開始条件:** 「構築する」のチェックポイント。 **レベル:** ハンズオン作業は中級ですが、
セキュリティの概要は初級者にも取り組みやすい内容です。補助的な読解資料のレベルは、
以下にそれぞれ記載されています。
アプリケーションに認証情報を追加する前に、概要を読んでください。

| 順序 | レッスン | 所要時間の目安 |
| --- | --- | --- |
| 1 | [02 セキュリティの概要](./02-Security/README.md) | 20～40分 |
| 2 | [03.11 シンプル認証](./03-GettingStarted/11-simple-auth/README.md) | 60～120分 |
| 3 | [05 OAuth認可](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60～120分 |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60～120分 |

Entraの演習には、そのテナントの/アプリケーション設定が必要です。詳細は
READMEに記載されています。アクセス権がない場合は、プロビジョニングせずに設計を読んでください。
基本認証や単独の
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) デモは、MCPのHTTP認可フローの
代わりにはなりません。

必要に応じて以下の補助的な資料を利用してください。すべて「セキュリティを確保する」に属します。エンタープライズ向けの
チェックリストは任意の参考資料であり、最初のローカルサーバーを構築する前提条件ではありません。

| 読解資料または演習 | レベル | 所要時間の目安 |
| --- | --- | --- |
| [セキュリティのベストプラクティス](./02-Security/mcp-security-best-practices.md) | 中級～上級 | 30分 |
| [セキュリティ制御](./02-Security/mcp-security-controls.md) | 上級 | 40分 |
| [ベストプラクティスのクイックリファレンス](./02-Security/mcp-best-practices.md) | 中級 | 30分 |
| [Azure Content Safetyの概念](./02-Security/azure-content-safety.md) | 初級～中級 | 20分 |
| [Azure Content Safetyの実装](./02-Security/azure-content-safety-implementation.md) (設計リファレンス) | 中級 | 20分 |
| [CIMDと旧式DCRの比較](./02-Security/samples/cimd-dcr-auth/README.md) | 上級 | 60～120分 |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) は
クライアントメタデータを記述します。 [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
は非推奨の登録方法です。

**チェックポイント:** 次の違いを説明してください。 [認証](./00-Introduction/glossary.md#authentication)
と [認可](./00-Introduction/glossary.md#authorization)。また、
アクセストークンがどのサービス向けであるかを特定し、ローカル演習で認可されていない要求が拒否されることを
実演してください。OAuthとEntraのレッスンはモジュール05に格納されていますが、所属先は
ここです。デプロイのレッスンや、IDに依存する「さらに学ぶ」の統合に進む前に、
再確認してください。

## ステージ4：活用する

**受講開始条件:** 「セキュリティを確保する」のチェックポイント。 **レベル:** 中級。
モジュール03に戻ってテストとデプロイに取り組み、その後、
モジュール04でスキルを活用し、08で信頼性を確認してから、09の事例を選んでください。
デプロイには、そのレッスンに記載されたプラットフォーム固有の前提条件が必要です。また、
費用が発生する場合があります。デプロイ設計があっても、環境の準備が整っていることの証明にはなりません。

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
| 6 | [09 事例の概要](./09-CaseStudy/README.md) | 20～40分 |

基本的な演習の後に事例を選んでください。以下は選択肢であり、参照されているすべてのサービスをデプロイする
必要はありません。

| 事例 | 所要時間の目安 |
| --- | --- |
| [旅行代理店](./09-CaseStudy/travelagentsample.md) | 20～40分 |
| [Azure DevOpsとYouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20～40分 |
| [ドキュメント検索、学習計画、エディター統合](./09-CaseStudy/docs-mcp/README.md) | 45～90分 |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20～40分 |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20～40分 |
| [ソーシャルメディアへの投稿](./09-CaseStudy/publora-social-publishing.md) | 20～40分 |

**チェックポイント:** 選択したサンプルのチェックを実行し、想定される失敗を1つ説明して、
その外部サービスと必要な権限を特定します。
共有する前に「Secure」に戻り、構成を変更した後に「Testing」をもう一度行います。
「Go further」の分岐に進みます。すべての分岐を完了する必要はありません。

## ステージ5：さらに学ぶ

**開始条件:** チェックポイントに加え、以下の各分岐の前提条件を満たしてください。
上級レッスンをディレクトリ順にすべて読むのではなく、目標に合ったトピックを選びましょう。
上級トピックの [インデックス](./05-AdvancedTopics/README.md)
と [サンプルの](./05-AdvancedTopics/samples/README.md) インデックスでは、各レッスンと
その実装を関連付けています。OAuthとEntraは引き続き「Secure」の課題です。

### 実装を拡張する

**レベル:** 上級。テスト済みのローカルサーバーを出発点として使います。
プロバイダーを利用するトピックでは、各レッスンに記載されている認証情報とリソースが必要です。
プロバイダーによる直接生成は、非推奨のMCP Sampling機能ではありません。
直接生成の演習では、Responses APIとreasoning-effort設定に対応するサポート対象のデプロイを選びます。
レッスンの前提条件と費用を確認してください。ローカルテストにクラウドアカウントは不要です。
ローカルテストにクラウドアカウントは不要です。

| レッスン | 追加の前提条件または重点項目 | 所要時間の目安 |
| --- | --- | --- |
| [03.10 サーバーの高度な使い方](./03-GettingStarted/10-advanced/README.md) | ツール、リソース、プロンプト | 60～120分 |
| [03.14 ユーザーまたはモデルに尋ねる (移動済み)](./03-GettingStarted/14-sampling/README.md) | 古いブックマーク用に残されています。リンク先は3.18です。 (ユーザーに尋ねる) および5.6または3.3の (モデルに尋ねる) | 5分 |
| [03.15 MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | Appsをサポートする互換ホスト | 60～120分 |
| [03.16 Foundry Toolboxとは？](./03-GettingStarted/16-foundry-toolbox/README.md) (任意 – クラウドが必要) | Azureサブスクリプションと、Toolboxを備えたFoundryプロジェクト (有料リソース) | 30～45分 |
| [03.17 ステートレスなリクエストと明示的なハンドル](./03-GettingStarted/17-stateless-core/README.md) | 最初のサーバーと/クライアントの各レッスン。Python、TypeScript、またはC# (JavaとRustの移植版では、基本的なやり取りのみを扱います)。クラウド依存なし | 45～60分 |
| [03.18 複数回の往復によるユーザー入力](./03-GettingStarted/18-multi-round-trip/README.md) | ステートレスなリクエスト。Python、TypeScript、またはC#。機密性のないローカル入力。PythonではURLモード、JavaではURLモードに対応するクライアント | 45～60分 |
| [03.19 サブスクリプションと変更イベント](./03-GettingStarted/19-subscriptions/README.md) | ステートレスなリクエストとキャッシュの演習。Pythonのみ。クラウド依存なし | 30～45分 |
| [03.20 11月版のピアを移行し、実行されたプロトコルを証明する](./03-GettingStarted/20-migrate-legacy-peer/README.md) | ステートレスなリクエスト。Pythonの演習に加え、Python、TypeScript、C、#Java、Rust向けの移行カード。クラウド依存なし | 60～75分 |
| [05 Azureとの統合](./05-AdvancedTopics/mcp-integration/README.md) | 実際の作業に向けたAzureの構成 | 60～120分 |
| [05 マルチモダリティ](./05-AdvancedTopics/mcp-multi-modality/README.md) | 選択したメディアに対する/モデルプロバイダーのサポート | 60～120分 |
| [05 OAuthデプロイ設計の付録](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (任意) | [ローカルOAuthレッスン](./05-AdvancedTopics/mcp-oauth2-demo/README.md) と [ケーススタディ](./09-CaseStudy/README.md) | 60～120分 |
| [05 明示的なコンテキスト](./05-AdvancedTopics/mcp-root-contexts/README.md) | リソースURIと認可 | 60～120分 |
| [05 ルーティング](./05-AdvancedTopics/mcp-routing/README.md) | リクエスト処理とツールスキーマ | 60～120分 |
| [05 モデルを直接呼び出す](./05-AdvancedTopics/mcp-sampling/README.md) | 明示的なモデルプロバイダー構成、コスト上限、同意 | 60～120分 |
| [05 スケーリング](./05-AdvancedTopics/mcp-scaling/README.md) | 信頼性とデプロイに関するレッスンを適用する | 60～120分 |
| [05 セキュリティの強化](./05-AdvancedTopics/mcp-security/README.md) | まず「Secure」をもう一度確認する | 60～120分 |
| [05 Web検索ツールのサンプル](./05-AdvancedTopics/web-search-mcp/README.md) | 実際に検索するにはSerpAPIの認証情報が必要 | 60～120分 |
| [05 リアルタイムストリーミング](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Streamable HTTPとキャンセル | 60～120分 |
| [05 リアルタイム検索](./05-AdvancedTopics/mcp-realtimesearch/README.md) | 検索ワークフローと結果の処理 | 60～120分 |
| [05 Foundryエージェントとの統合](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | 実際の統合に向けたFoundryの構成 | 60～120分 |
| [05 コンテキストエンジニアリング](./05-AdvancedTopics/mcp-contextengineering/README.md) | 明示的なコンテキストとツールの結果 | 60～120分 |
| [05 カスタムトランスポート](./05-AdvancedTopics/mcp-transport/README.md) | 標準トランスポートとJSON-RPC | 60～120分 |
| [05 プロトコル機能](./05-AdvancedTopics/mcp-protocol-features/README.md) | 検出、メタデータ、エラー | 60～120分 |
| [05 敵対的なマルチエージェント推論](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | エージェントのオーケストレーションと制限付きツールアクセス | 60～120分 |
| [05.18 Foundry Toolboxを使ったホスト型エージェント](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (任意 – クラウドが必要) | レッスン03.16。Azureサブスクリプション、Toolboxを備えたFoundryプロジェクト、デプロイ済みモデル (有料リソース)。Pythonまたは.NETのみ | 60～90分 |
| [05.19 ベータ拡張機能：Skills、Server Cards、Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (選択科目) | プロトコル機能。Pythonのみ。ローカルのポーリングモードEventsフィクスチャ | 45～60分 |
| [05.20 Tasks拡張機能：promiseではなくtaskを返す](./05-AdvancedTopics/mcp-tasks/README.md) | プロトコル機能。PythonまたはC#。ローカルのtaskストア | 60～75分 |
| [05.21 ゲートウェイポリシー：ゲートウェイが実際に転送するリクエストを認可する](./05-AdvancedTopics/mcp-gateway-policy/README.md) | ステートレスなリクエストとOAuthの基礎。PythonまたはTypeScript。ローカル発行者。任意のAPIMポリシーは適用されません | 75～90分 |
| [05.22 エンタープライズ認証：このトークンの発行者と対象者は？](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | OAuthの基礎と [セキュリティのレッスン](./02-Security/README.md)。PythonまたはTypeScript。ローカル発行者のみ。EntraまたはOktaのテナントは不要 | 60～90分 |

### コミュニティから学ぶ

**レベル:** 中級。具体的な質問や、小規模な変更について話し合う準備をしてください。
まず06を読み、次に07を読みます。サーバーガイドは、掲載されたすべての統合を推奨するものではなく、
参考資料として利用してください。

| レッスン | 所要時間の目安 |
| --- | --- |
| [06 コミュニティへの貢献](./06-CommunityContributions/README.md) | 20～40分 |
| [06 見つけることと信頼することは同じではない](./06-CommunityContributions/discover-vs-trust/README.md) | 45～60分 |
| [07 初期導入から得られた教訓](./07-LessonsfromEarlyAdoption/README.md) | 20～40分 |
| [07 Microsoft MCPサーバーガイド](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20～40分 |

### ワークフローを完成させる

**レベル:** 中級。「
[モジュール10の前提条件](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
」で、Python、Git、エディター、および選択したブラウザーの/モデル演習を確認してください。
以下の演習を順番に完了してください：

| 演習 | 所要時間の目安 |
| --- | --- |
| [10.1 モデルとエージェントを試す](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45～90分 |
| [10.2 ブラウザーエージェントを接続する](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45～90分 |
| [10.3 天気サーバーを作成する](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45～90分 |
| [10.4 開発ワークフローを自動化する](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45～90分 |

### データベース検索を追加する

**レベル:** 上級。「
[データベースとRAGの演習の概要](./11-MCPServerHandsOnLabs/README.md)
」を参照して、オフライン演習か、構成済みのPostgreSQLを使う/Azureでの作業を選んでください。
学ぶ内容： [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
と [埋め込み](./00-Introduction/glossary.md#embedding) をアプリケーションの概念として理解します。
MCPの新たなプリミティブとして捉えないでください。演習は順番に進めます。1つのアプリケーションを段階的に構築します。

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
| [11.10 選択科目：実際のレプリカを2つ使用する](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45～60分 |
| [11.11 監視](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45～90分 |
| [11.12 ベストプラクティス](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45～90分 |

### 別のホストを試す

**レベル:** 中級。「
[ツールの概要](./12-tooling/README.md) 」を参照し、サーバーを接続する前に、ホストがサポートする
プロトコルのリビジョンと権限モデルを確認してください。

| レッスン | 所要時間の目安 |
| --- | --- |
| [12.01 GitHub CopilotアプリのMCP](./12-tooling/01-copilot-app/README.md) | 45～90分 |

**チェックポイント:** 選択した分岐で追加される内容を説明し、可能であればそのローカル
演習を再現し、ローカルのフィクスチャと実際のプロバイダーの
動作を区別します。トランスポート、認証情報、データアクセス、
または副作用を変更したときは、「Testing」と「Secure」に戻ってください。

## 学習を続ける

定義は [用語集](./00-Introduction/glossary.md) を、
[公式MCPドキュメント](https://modelcontextprotocol.io/) はプロトコルに関する
ガイダンスとして、 [MCP GitHub組織](https://github.com/modelcontextprotocol)
はSDKと仕様の開発状況を確認するために利用してください。

小規模な改善に貢献するには、
[コミュニティへの貢献](./06-CommunityContributions/README.md).
カリキュラムには、言語別のサンプル、ソースの図解、自動生成された翻訳が含まれています。
ソースを変更する際は、英語のレッスンとサンプルの
READMEを出発点として利用してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->