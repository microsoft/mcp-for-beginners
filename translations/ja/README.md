# モデルコンテキストプロトコル (MCP) 初心者向け

![MCP-for-beginners](../../translated_images/ja/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub のコントリビューター](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub のイシュー](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub のプルリクエスト](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![プルリクエスト歓迎](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP Toplist](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub のウォッチャー](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub のフォーク](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub のスター](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

このオープンソースのカリキュラムでは、実際の事例を用いた複数の言語でのサンプルを通じて、モデルコンテキストプロトコルの基礎を紹介します (MCP) .NET における (C#)、Java、TypeScript、JavaScript、Rust、Python を学びます。開発者向けに設計されており、最初のリクエストベースのサーバーから、検出、認可、テスト、デプロイ、ルーティング、スケーリングまで、モジュール式でスケーラブルかつ安全な AI ワークフローを構築するための実践的な手法に焦点を当てています。

## 学習内容

- MCP のホスト、クライアント、サーバーと、それらの機能について説明する。
- MCP のステートレスなリクエストベースのモデルの仕組みを説明する。セッションを設定する必要はなく、サーバーは `server/discover`を使って自らを説明し、各リクエストには独自のメタデータが含まれる。
- MCP サーバーを構築してテストし、クライアントを接続する。
- MCP アプリケーションにセキュリティ対策を適用する。
- 実践的なプロジェクトで MCP を使用し、高度なパターンを探る。

## クイックスタート

基本的なプログラミング知識に加え、 [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)と [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/)（npm を含む）が必要です。

1. リポジトリをクローンし、VS Code で開きます。

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   翻訳を含めずにダウンロードするには、 [多言語サポート](#multi-language-support).
2. を参照してスパースチェックアウトの手順に従ってください。 [TypeScript の最初のサーバーのサンプル](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. をインストールしてビルドします。 `npm run inspector` サンプルの説明に従って `add` を実行します。パッチ適用済みの Inspector 2.18.0 リリースを使い、最新のプロトコルを選択して接続し、 `1` を `2`で呼び出します。結果は `3`となるはずです。 [Inspector ガイド](./03-GettingStarted/13-mcp-inspector/README.md) では、このツールと 2.17.0 のセキュリティ勧告について説明しています。

   Inspector パッケージを使用しているレジストリから入手できない場合は、 [ソースからビルドする手順](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)に従い、サンプルのディレクトリから次のコマンドを実行します。 `<inspector-cli-path>` にはビルドした CLI のパスを指定してください。

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. 続いて [最初のサーバーのレッスン](./03-GettingStarted/01-first-server/README.md) と [学習の流れ](#your-learning-journey)に進みます。別の言語を使う場合は、 [電卓のサンプル](#basic-mcp-calculator-samples)（たとえば [Python の電卓](./03-GettingStarted/samples/python/README.md).

## ）を選んでください。

このカリキュラムの対象は [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)です。MCP は日付ベースのプロトコルバージョンを使用します。詳しくは、 [仕様のバージョン管理](https://modelcontextprotocol.io/specification/versioning) と [MCP の変更点](./01-CoreConcepts/mcp-2026-07-28.md) をご覧ください。

バージョン `2026-07-28` では `initialize` ハンドシェイクと `Mcp-Session-Id` プロトコルセッションが廃止されています。ツールを呼び出す前にセッションを開始する必要はありません。各リクエストにはプロトコルバージョンとクライアントの機能が含まれ、クライアントはまず `server/discover` を呼び出して、サーバーがサポートする機能を確認できます。アプリケーションが独自の状態を保持することは引き続き可能です。MCP では、プロトコルに状態を持たせる必要がなくなっただけです。意図的に古い動作を維持しているレッスンには、レガシーと表示されています。

## 現在の状況

2026 年 12 月 4 日時点で、モジュール 00～12 のレッスンと公式サンプルは MCP `2026-07-28`を対象としています。レッスンで紹介する外部サーバー、ホスト、プロバイダーは、別のリビジョンをサポートしている場合があります。

- **自動チェック:** 「 [サンプル検証ワークフロー](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([」の定義](../../.github/workflows/samples-ci.yml)) では、 `main` のコミットで 60 件のジョブが成功しました `7977ad14`。条件付きジョブが 1 件スキップされました。対象には Rust、Java、JavaScript と TypeScript、.NET、Python が含まれます。一部のジョブは、複数のサンプルを対象とする共有テストスイートです。その後の変更は、それぞれのプルリクエストで検証されます。
- **チェックで証明されないこと:** チェックではオフラインでのビルドとテストを実行します。レッスン内のすべてのコードスニペットを実行するわけではなく、実際のモデルやクラウドプロバイダー、サインインフロー、グラフィカルツールも検証しません。自分のアカウントやリソースが必要な手順については、各レッスンの前提条件を確認してください。
- **詳細と履歴:** 「 [変更履歴](./changelog.md) 」には、カリキュラムの変更が日付ごとに記載されています。「 [修正レポート](./REMEDIATION_REPORT.md) 」には検証範囲と残っている課題が記録され、「 [監査レポート](./AUDIT_REPORT.md) 」は 12 月 2 日時点の過去のベースラインです。
- **翻訳:** 英語ファイルのみ手動で更新されます。翻訳版は自動生成されるため、最近の英語版の変更が反映されていない場合があります。

## 学習の流れ

以下の段階を順番に進めるか、カリキュラム表からトピックを選んでください。

1. **理解する:** まずは [概要](./00-Introduction/README.md) と [コアコンセプト](./01-CoreConcepts/README.md).
2. **構築する:** 「 [最初のサーバー](./03-GettingStarted/01-first-server/README.md), [」と「クライアント](./03-GettingStarted/02-client/README.md)」、「 [LLM クライアント](./03-GettingStarted/03-llm-client/README.md)」を作成します。続いて、 [VS Code](./03-GettingStarted/04-vscode/README.md), [、](./03-GettingStarted/05-stdio-server/README.md), [stdio](./03-GettingStarted/06-http-streaming/README.md)、 [Streamable HTTP](./03-GettingStarted/13-mcp-inspector/README.md)、 [Inspector](./03-GettingStarted/07-aitk/README.md) を確認します。任意で [Foundry Toolkit](./03-GettingStarted/12-mcp-hosts/README.md).
3. **やその他の:** MCP ホスト [も試してみてください。](./02-Security/README.md), [セキュリティを確保する](./03-GettingStarted/11-simple-auth/README.md), [「](./05-AdvancedTopics/mcp-oauth2-demo/README.md)セキュリティ [」、「](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **シンプルな認証:** 」、「 [OAuth](./03-GettingStarted/08-testing/README.md), [」を学び、](./03-GettingStarted/09-deployment/README.md), [Microsoft Entra ID](./04-PracticalImplementation/README.md), [を確認します。](./08-BestPractices/README.md)適用する [「](./09-CaseStudy/README.md).
5. **テスト:** 」、「 [デプロイ](./05-AdvancedTopics/README.md), [」、「](./06-CommunityContributions/README.md), [実践的な実装](./07-LessonsfromEarlyAdoption/README.md), [」、「](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [ベストプラクティス](./11-MCPServerHandsOnLabs/README.md)」を確認し、 [ケーススタディ](./12-tooling/README.md)から学びます。 [さらに学ぶ](./03-GettingStarted/10-advanced/README.md), [残りの](./05-AdvancedTopics/mcp-protocol-features/README.md)高度なトピック [、コミュニティの貢献、早期導入者向けレッスン、ワークショップ、データベースの演習から選び、](./03-GettingStarted/15-mcp-apps/README.md).

## ツール

も確認します。任意で <strong>高度なサーバーの使い方</strong> 、 **MRTR のエリシテーション** 、 **MCP Apps** も学べます。

| カリキュラム全体 | 所要時間はおおよその計画用の見積もりであり、実測値ではありません。セットアップ、ダウンロード、クラウドのプロビジョニングにかかる時間は含まれません。番号はナビゲーション用で、別途時間が設定されたレッスンを示すものではありません。 | モジュール | トピック | 説明 | リンク |
|--------|-------|-------------|------|-------|----------------|
| 00 | レベル | 推定時間 | [MCP の概要](./00-Introduction/README.md) | モデルコンテキストプロトコルの概要と、AI パイプラインにおける重要性 | 詳しく読む |
| 0.1 | 初級 | 20～40 分 | [MCP 用語集](./00-Introduction/glossary.md) | ホスト、クライアント、サーバー、検出、認可、その他の主要用語を平易な言葉で解説 | 用語集 |
| 01 | 初級 | 参考資料 | [コアコンセプトの解説](./01-CoreConcepts/README.md) | MCP の主要コンセプトを詳しく解説 | 詳しく読む |
| 1.1 | 初級 (2026-07-28) | 20～40 分 | [MCP の変更点](./01-CoreConcepts/mcp-2026-07-28.md) | 現在の仕様におけるステートレスプロトコル、Extensions フレームワーク、機能の非推奨化 | ガイド |
| 02 | 初級 | 20～40 分 | [MCP のセキュリティ](./02-Security/README.md) | セキュリティ上の脅威とベストプラクティス。エンタープライズ向けチェックリストは任意です。 | 詳しく読む |
| 2.1 | 初級 | 20～40 分 | [CIMD と DCR による認可](./02-Security/samples/cimd-dcr-auth/README.md) | 保護された MCP サーバーを使い、推奨される CIMD 登録と、非推奨の DCR フォールバックを比較 | サンプル |
| 03 | 上級 | 60～120 分/MCP を始める | [環境のセットアップ、基本的なサーバー](./03-GettingStarted/README.md) | クライアント、統合 | 詳しく読む |
| 3.1 | 初級 | ナビゲーション | [最初のサーバー](./03-GettingStarted/01-first-server/README.md) | 最初の MCP サーバーを作成する | ガイド |
| 3.2 | 初級 | 45～90 分 | [最初のクライアント](./03-GettingStarted/02-client/README.md) | 基本的な MCP クライアントを開発する | ガイド |
| 3.3 | 初級 | 45～90 分 | [LLM 搭載クライアント](./03-GettingStarted/03-llm-client/README.md) | 大規模言語モデルを統合する | ガイド |
| 3.4 | 初級 | 45～90 分 | [VS Code との統合](./03-GettingStarted/04-vscode/README.md) | VS Code で MCP サーバーを利用する | ガイド |
| 3.5 | 初級 | 45～90 分 | [stdio サーバー](./03-GettingStarted/05-stdio-server/README.md) | stdio トランスポートを使ってサーバーを作成する | ガイド |
| 3.6 | 初級 | 45～90 分 | [HTTP ストリーミング](./03-GettingStarted/06-http-streaming/README.md) | MCP で HTTP ストリーミングを実装する | ガイド |
| 3.7 | 初級 | 45～90 分 | [Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | MCP で Microsoft Foundry Toolkit を使用する | ガイド |
| 3.8 | 初級 | 45～90 分 | [テスト](./03-GettingStarted/08-testing/README.md) | MCP サーバーの実装をテストする | ガイド |
| 3.9 | 中級 | 45～90 分 | [デプロイ](./03-GettingStarted/09-deployment/README.md) | MCP サーバーを本番環境にデプロイする | ガイド |
| 3.10 | 中級 | 60～120 分 | [高度なサーバーの使い方](./03-GettingStarted/10-advanced/README.md) | 高度な機能の利用とアーキテクチャの改善のために、高度なサーバーを使用する | ガイド |
| 3.11 | 上級 | 60～120 分 | [シンプルな認証](./03-GettingStarted/11-simple-auth/README.md) | 最初から認証と RBAC を解説する章 | ガイド |
| 3.12 | 中級 | 60～120 分 | [MCP ホスト](./03-GettingStarted/12-mcp-hosts/README.md) | Claude Desktop、Cursor、Cline などの MCP ホストを設定する | ガイド |
| 3.13 | 初級 | 45～90 分 | [MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | Inspector ツールで MCP サーバーをデバッグしてテストする | ガイド |
| 3.14 | 初級 (30～45 分) | ユーザーまたはモデルに質問する | [移動済み](./03-GettingStarted/14-sampling/README.md) | 古いブックマーク用に保持：ユーザーへの質問は 3.18、モデルへの質問は 5.6 または 3.3 | 次に進むには |
| 3.15 | 参考資料 | 5 分 | [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | MCP Apps を構築する | ガイド |
| 3.16 | 上級 | **60～120 分.** Foundry Toolbox とは？ (任意 – クラウドが必要) | [MCP Inspector と Python を使って Microsoft Foundry toolbox のツールを一覧表示する。Azure の](./03-GettingStarted/16-foundry-toolbox/README.md) | 有料リソースが必要 | ガイド |
| 3.17 | ステートレスなリクエストと明示的なハンドル | 検出、メタデータ、呼び出し元に紐づくバスケット、ラウンドロビンルーティングの背後にある2つのレプリカ；Python、TypeScript、C#、およびコア交換機能のJava、Rust移植版 | [ガイド](./03-GettingStarted/17-stateless-core/README.md) | 中級 | 45～60分 |
| 3.18 | 複数回の往復を伴うユーザー入力 | Elicitation、明示的な同意、保護された継続状態、安全な再試行；URLモードでは認証情報を公開せずにブラウザーで要求；Python、TypeScript、C#、およびJava URLモードの互換クライアント | [ガイド](./03-GettingStarted/18-multi-round-trip/README.md) | 中級 | 45～60分 |
| 3.19 | サブスクリプションと変更イベント | 変更を監視し、確認応答を返し、フィルター処理し、ストリーム切断後に再度リッスンし、操作キーで再試行の重複を排除；Python | [ガイド](./03-GettingStarted/19-subscriptions/README.md) | 中級 | 30～45分 |
| 3.20 | 11月版ピアからの移行 | 旧ピアと新ピアを調査し、許可される場合に限りフォールバックし、認可エラー時には決してフォールバックせず、ワイヤートレースで実行されたリビジョンを証明；Pythonラボと、Python、TypeScript、C#、Java、Rust向けの移行カード | [ガイド](./03-GettingStarted/20-migrate-legacy-peer/README.md) | 上級 | 60～75分 |
| 04 | 実践的な実装 | SDK、デバッグ、テスト、再利用可能なプロンプトテンプレート | [詳細を見る](./04-PracticalImplementation/README.md) | 中級 | 60～120分 |
| 4.1 | ページネーション | カーソルベースのページネーションで大規模な結果セットを処理する | [ガイド](./04-PracticalImplementation/pagination/README.md) | 中級 | 45～90分 |
| 4.2 | キャッシュ | テナントのデータを共有せずにカタログをキャッシュする： `ttlMs`, `cacheScope`、認可コンテキストごとのプライベートキャッシュ、および変更時の無効化 | [ガイド](./04-PracticalImplementation/caching/README.md) | 中級 | 30～45分 |
| 05 | MCPの高度なトピック | マルチモーダルAI、スケーリング、エンタープライズでの利用 | [詳細を見る](./05-AdvancedTopics/README.md) | 上級 | ナビゲーション |
| 5.1 | Azureとの統合 | AzureとのMCP統合 | [ガイド](./05-AdvancedTopics/mcp-integration/README.md) | 上級 | 60～120分 |
| 5.2 | マルチモダリティ | 複数のモダリティを扱う | [ガイド](./05-AdvancedTopics/mcp-multi-modality/README.md) | 上級 | 60～120分 |
| 5.3 | OAuth2のデモ | OAuth2認証を実装する | [ガイド](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 中級 | 60～120分 |
| 5.4 | 明示的なコンテキスト | 引数、リソースURI、サーバーが発行したハンドルを使用する；従来のRootsはMCPで非推奨 `2026-07-28` | [ガイド](./05-AdvancedTopics/mcp-root-contexts/README.md) | 上級 | 60～120分 |
| 5.5 | ルーティング | MCPルーティング戦略 | [ガイド](./05-AdvancedTopics/mcp-routing/README.md) | 上級 | 60～120分 |
| 5.6 | モデルを直接呼び出す | コスト上限と個別の同意を設け、モデルプロバイダーで直接生成する；従来のSamplingはMCPで非推奨 `2026-07-28` | [ガイド](./05-AdvancedTopics/mcp-sampling/README.md) | 上級 | 60～120分 |
| 5.7 | スケーリング | MCP実装をスケーリングする | [ガイド](./05-AdvancedTopics/mcp-scaling/README.md) | 上級 | 60～120分 |
| 5.8 | セキュリティ | 高度なセキュリティ上の考慮事項 | [ガイド](./05-AdvancedTopics/mcp-security/README.md) | 上級 | 60～120分 |
| 5.9 | ウェブ検索 | ウェブ検索機能を実装する | [ガイド](./05-AdvancedTopics/web-search-mcp/README.md) | 上級 | 60～120分 |
| 5.10 | リアルタイムストリーミング | リアルタイムストリーミング機能を構築する | [ガイド](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | 上級 | 60～120分 |
| 5.11 | リアルタイム検索 | リアルタイム検索を実装する | [ガイド](./05-AdvancedTopics/mcp-realtimesearch/README.md) | 上級 | 60～120分 |
| 5.12 | Entra ID認証 | Microsoft Entra IDによる認証 | [ガイド](./05-AdvancedTopics/mcp-security-entra/README.md) | 中級 | 60～120分 |
| 5.13 | Foundryとの統合 | Microsoft Foundryと統合する | [ガイド](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | 上級 | 60～120分 |
| 5.14 | コンテキストエンジニアリング | 効果的なコンテキストエンジニアリングの手法 | [ガイド](./05-AdvancedTopics/mcp-contextengineering/README.md) | 上級 | 60～120分 |
| 5.15 | MCPカスタムトランスポート | カスタムトランスポートの実装 | [ガイド](./05-AdvancedTopics/mcp-transport/README.md) | 上級 | 60～120分 |
| 5.16 | プロトコル機能 | 進捗通知、キャンセル、リソーステンプレート | [ガイド](./05-AdvancedTopics/mcp-protocol-features/README.md) | 上級 | 60～120分 |
| 5.17 | 敵対的なマルチエージェント推論 | 2つのエージェントが共有MCPツールを使って反対の立場を主張し、審判役のエージェントが評価する | [ガイド](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | 上級 | 60～120分 |
| 5.18 | Foundry Toolboxを使うホステッドエージェント | **任意 – クラウドが必要.** Foundry toolboxを使用するPythonまたは.NETのホステッドエージェント。呼び出し元側の承認チェック、バージョン固定、ツール検索を備える；Azureが必要 (有料リソース) | [ガイド](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | 上級 | 60～90分 |
| 5.19 | ベータ拡張機能 | **選択科目.** ライフサイクルの段階ごとにSkills、Server Cards、Eventsを比較し、ローカルのポーリングモードEventsフィクスチャを実行する | [ガイド](./05-AdvancedTopics/mcp-beta-extensions/README.md) | 上級 | 45～60分 |
| 5.20 | Tasks拡張機能 | 約束ではなくタスクを返す：オプトイン、ポーリング、入力の提供、キャンセル、再起動後の再開 (ベータ拡張機能)；Python、C# | [ガイド](./05-AdvancedTopics/mcp-tasks/README.md) | 上級 | 60～75分 |
| 5.21 | ゲートウェイポリシー | ゲートウェイが実際に転送するリクエストを認可する：ルーティングと `Mcp-Param-*` ヘッダーを本文と照合し、トークンに基づいて認可し、スコープを段階的に追加し、W3Cトレースコンテキストを伝搬し、失われた書き込みを安全に再試行する；Python、TypeScript；APIMポリシーは任意 | [ガイド](./05-AdvancedTopics/mcp-gateway-policy/README.md) | 上級 | 75～90分 |
| 5.22 | エンタープライズ認証 (選択科目) | このトークンの発行者は誰で、誰のためのものか？ユーザー委任、クライアント資格情報 (M2M) およびEnterprise-Managed AuthorizationのID-JAG交換を、発行者とオーディエンスごとに比較する（ローカル発行者のみ）；Python、TypeScript | [ガイド](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | 上級 | 60～90分 |
| 06 | コミュニティへの貢献 | MCPエコシステムへの貢献方法 | [ガイド](./06-CommunityContributions/README.md) | 中級 | 20～40分 |
| 6.1 | 検出と信頼は別物 | レジストリの掲載情報を検証し、ツール定義を固定し、検出と権限付与を分離する | [ガイド](./06-CommunityContributions/discover-vs-trust/README.md) | 中級 | 45～60分 |
| 07 | 早期導入から得られた知見 | 実際の実装事例 | [ガイド](./07-LessonsfromEarlyAdoption/README.md) | 中級 | 20～40分 |
| 7.1 | Microsoft MCPサーバー | Microsoft MCPサーバーの例を探る | [ガイド](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 中級 | 20～40分 |
| 08 | MCPのベストプラクティス | パフォーマンス、フォールトトレランス、レジリエンス | [ガイド](./08-BestPractices/README.md) | 中級 | 20～40分 |
| 8.1 | 信頼性サイドカー | 信頼性パターンを探る | [ガイド](./08-BestPractices/reliability-sidecars/README.md) | 中級 | 60～120分 |
| 8.2 | ツール設計 | モデルが選択でき、クライアントが信頼できるツールを設計する：構造化された結果、スキーマ制限、定義の固定 | [ガイド](./08-BestPractices/tool-design/README.md) | 中級 | 60～90分 |
| 09 | MCPの事例研究 | 実践的な実装例 | [ガイド](./09-CaseStudy/README.md) | 中級 | 20～40分 |
| 9.1 | ドキュメントMCPの事例研究 | ドキュメントサーバーのシナリオを探る | [ガイド](./09-CaseStudy/docs-mcp/README.md) | 中級 | 45～90分 |
| 10 | ハンズオンワークショップ | Microsoft Foundry ToolkitでMCPサーバーを構築する | [ワークショップ](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | 中級 | ナビゲーション |
| 10.1 | モデルとエージェント | モデルとエージェントを探る | [ラボ1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 中級 | 45～90分 |
| 10.2 | ブラウザーエージェント | ブラウザーエージェントを接続する | [ラボ2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 中級 | 45～90分 |
| 10.3 | 天気サーバー | 天気サーバーを構築する | [ラボ3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 中級 | 45～90分 |
| 10.4 | 開発ワークフロー | Gitとエディターのワークフローを自動化する | [ラボ4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 中級 | 45～90分 |
| 11 | MCPサーバーとデータベースの統合 | PostgreSQL統合のための、全13ラボからなる包括的なハンズオン学習パス | [ラボ](./11-MCPServerHandsOnLabs/README.md) | 上級 | ナビゲーション |
| 11.1 | はじめに | データベース統合を用いたMCPの概要と、小売分析のユースケース | [ラボ00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 上級 | 各45～90分 |
| 11.2 | コアアーキテクチャ | MCPサーバーアーキテクチャ、データベース層、セキュリティパターンを理解する | [ラボ01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 上級 | 各45～90分 |
| 11.3 | セキュリティとマルチテナンシー | 行レベルセキュリティ、認証、マルチテナントのデータアクセス | [ラボ02](./11-MCPServerHandsOnLabs/02-Security/README.md) | 上級 | 各45～90分 |
| 11.4 | 環境のセットアップ | 開発環境、Docker、Azureリソースをセットアップする | [ラボ03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 上級 | 各45～90分 |
| 11.5 | データベース設計 | PostgreSQLのセットアップ、小売スキーマの設計、サンプルデータ | [ラボ04](./11-MCPServerHandsOnLabs/04-Database/README.md) | 上級 | 各45～90分 |
| 11.6 | MCPサーバーの実装 | データベースと統合したサーバーを構築する | [ラボ05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 上級 | 各45～90分 |
| 11.7 | ツール開発 | データベースクエリツールとスキーマイントロスペクションの作成 | [ラボ06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 上級 | 各45～90分 |
| 11.8 | セマンティック検索 | Azure OpenAIとpgvectorを使ってベクトル埋め込みを実装する | [ラボ07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 上級 | 各45～90分 |
| 11.9 | テストとデバッグ | テスト戦略、デバッグツール、検証方法 | [ラボ08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 上級 | 各45～90分 |
| 11.10 | VS Codeとの統合 | VS CodeのMCP統合とAI Chatの使用を構成する | [ラボ09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 上級 | 各45～90分 |
| 11.11 | デプロイ戦略 | Dockerデプロイ、Azure Container Apps、スケーリングに関する考慮事項 | [ラボ10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 上級 | 各45～90分 |
| 11.11a | 2つの実レプリカ | **選択科目.** 共有ストアを使って2つのレプリカプロセスで同じ呼び出しを実行し、一方を再起動して安全に再試行し、トレースを相関付ける；予算上限付きAzureテンプレートは任意 | [ガイド](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 上級 | 45～60分 |
| 11.12 | 監視 | Application Insights、ログ記録、パフォーマンス監視 | [ラボ11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 上級 | 各45～90分 |
| 11.13 | ベストプラクティス | パフォーマンス最適化、セキュリティ強化、本番環境向けのヒント | [ラボ12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 上級 | 各45～90分 |
| 12 | ツール | MCPサーバーをホストアプリケーションに接続する | [ガイド](./12-tooling/README.md) | 中級 | 20～40分 |
| 12.1 | Copilotアプリ | CopilotアプリでMCPサーバーを使用する | [ガイド](./12-tooling/01-copilot-app/README.md) | 中級 | 45～90分 |

## サンプルコードプロジェクト

まず電卓サンプルを選んでから、実践的な実装例を見ていきましょう。

### 基本的なMCP電卓サンプル

| 言語 | 説明 | リンク |
|----------|-------------|------|
| C# | MCPサーバーの例 | [コードを見る](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP電卓 | [コードを見る](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCPデモ | [コードを表示](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCPサーバー | [コードを表示](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCPの例 | [コードを表示](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCPの例 | [コードを表示](./03-GettingStarted/samples/rust/README.md) |

### 高度なMCP実装

| 言語 | 説明 | リンク |
|----------|-------------|------|
| C# | 高度なサンプル | [コードを表示](./04-PracticalImplementation/samples/csharp/README.md) |
| Java（Spring） | コンテナーアプリの例 | [コードを表示](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | 高度なサンプル | [コードを表示](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | 複雑な実装 | [コードを表示](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | コンテナーのサンプル | [コードを表示](./04-PracticalImplementation/samples/typescript/README.md) |

## 知っておきたい基礎知識

MCPはプロトコルです。情報を交換するための共通ルールの集合です。MCP <strong>ホスト</strong> は、モデルとのやり取りを管理し、接続先の各MCP <strong>クライアント</strong> を作成するアプリケーションです。各クライアントは1つのMCP <strong>サーバー</strong> とだけ通信します。サーバーは、ツール、リソース、プロンプトなどの機能を公開します。モデル自体はMCPクライアントではありません。

## ヘルプとリソース

- 視覚的なマップとおすすめの学習パスについては、 [学習ガイド](./study_guide.md) を、なじみのない用語については [用語集](./00-Introduction/glossary.md) を、カリキュラムの更新については [変更履歴](./changelog.md) をご覧ください。
- MCPについて話し合うには、 [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) に参加するか、製品へのフィードバックや不具合の報告には [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum) をご利用ください。
- 次の情報をご覧ください： [MCPドキュメント](https://modelcontextprotocol.io/) および [MCPコミュニティ](https://modelcontextprotocol.io/community/communication).

### 多言語サポート

#### 翻訳は次の協力により保守されています： [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[アラビア語](../ar/README.md) | [ベンガル語](../bn/README.md) | [ブルガリア語](../bg/README.md) | [ビルマ語 (ミャンマー)](../my/README.md) | [中国語 (簡体字)](../zh-CN/README.md) | [中国語 (繁体字（香港）)](../zh-HK/README.md) | [中国語 (繁体字（マカオ）)](../zh-MO/README.md) | [中国語 (繁体字（台湾）)](../zh-TW/README.md) | [クロアチア語](../hr/README.md) | [チェコ語](../cs/README.md) | [デンマーク語](../da/README.md) | [オランダ語](../nl/README.md) | [エストニア語](../et/README.md) | [フィンランド語](../fi/README.md) | [フランス語](../fr/README.md) | [ドイツ語](../de/README.md) | [ギリシャ語](../el/README.md) | [ヘブライ語](../he/README.md) | [ヒンディー語](../hi/README.md) | [ハンガリー語](../hu/README.md) | [インドネシア語](../id/README.md) | [イタリア語](../it/README.md) | [日本語](./README.md) | [カンナダ語](../kn/README.md) | [クメール語](../km/README.md) | [韓国語](../ko/README.md) | [リトアニア語](../lt/README.md) | [マレー語](../ms/README.md) | [マラヤーラム語](../ml/README.md) | [マラーティー語](../mr/README.md) | [ネパール語](../ne/README.md) | [ナイジェリア・ピジン語](../pcm/README.md) | [ノルウェー語](../no/README.md) | [ペルシャ語 (ファルシー語)](../fa/README.md) | [ポーランド語](../pl/README.md) | [ポルトガル語 (ブラジル)](../pt-BR/README.md) | [ポルトガル語 (ポルトガル)](../pt-PT/README.md) | [パンジャーブ語 (グルムキー文字)](../pa/README.md) | [ルーマニア語](../ro/README.md) | [ロシア語](../ru/README.md) | [セルビア語 (キリル文字)](../sr/README.md) | [スロバキア語](../sk/README.md) | [スロベニア語](../sl/README.md) | [スペイン語](../es/README.md) | [スワヒリ語](../sw/README.md) | [スウェーデン語](../sv/README.md) | [タガログ語 (フィリピン語)](../tl/README.md) | [タミル語](../ta/README.md) | [テルグ語](../te/README.md) | [タイ語](../th/README.md) | [トルコ語](../tr/README.md) | [ウクライナ語](../uk/README.md) | [ウルドゥー語](../ur/README.md) | [ベトナム語](../vi/README.md)

> **ローカルにクローンする場合?**
>
> このリポジトリには50以上の言語への翻訳が含まれているため、ダウンロードサイズが大幅に大きくなります。翻訳を含めずにクローンするには、スパースチェックアウトを使用してください：
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> これにより、ダウンロード時間を大幅に短縮しながら、コースの完了に必要なすべてのファイルを取得できます。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 学習コミュニティへの貢献

あなたのような学習者の貢献によって、このカリキュラムはより充実したものになります! 誤字の修正、説明を分かりやすくする提案、新しい例の追加など、あなたの貢献はほかの初心者の学習に役立ちます。

貢献いただいたMicrosoft Valued Professionalの [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) さんに、コードサンプルの提供について感謝します。

貢献の手続きは、誰もが参加しやすく、支援を受けられるように設計されています。ほとんどの貢献にはContributor License Agreement（ (CLA)）が必要ですが、自動化されたツールが手続きをスムーズに案内します。

## 📜 オープンソースの学習教材

このカリキュラム全体はMITライセンス（ [LICENSE](../../LICENSE)）のもとで公開されているため、自由に使用、変更、共有できます。これは、あらゆる場所の開発者がMCPの知識を利用できるようにするという私たちの使命を支えています。
## 🤝 貢献ガイドライン

このプロジェクトでは、貢献や提案を歓迎しています。ほとんどの貢献には、以下への同意が必要です：
Contributor License Agreement (CLA) （Contributor License Agreement）これは、あなたが貢献内容を提供する権利を持ち、実際に私たちにその権利を許諾することを宣言するものです。
貢献内容を使用する権利。詳細については、こちらをご覧ください： <https://cla.opensource.microsoft.com>.

プルリクエストを送信すると、CLAボットがCLAの提出が必要かどうかを自動的に判断し、
必要な場合はPRに適切な表示を付けます (例：ステータスチェック、コメント)。ボットが
提示する手順に従ってください。CLAを利用するすべてのリポジトリで必要となる手続きは、1回だけです。

このプロジェクトでは、次の規範を採用しています： [Microsoftオープンソース行動規範](https://opensource.microsoft.com/codeofconduct/).
詳しくは、 [行動規範に関するFAQ](https://opensource.microsoft.com/codeofconduct/faq/) をご覧いただくか、
お問い合わせ [opencode@microsoft.com](mailto:opencode@microsoft.com) ください。ご質問やご意見をお寄せください。

---

*MCPの学習を始める準備はできましたか？まずは [モジュール00 - MCPの紹介](./00-Introduction/README.md) から始めて、Model Context Protocol開発の世界への第一歩を踏み出しましょう!*



## 🎒 その他のコース
私たちのチームでは、ほかにもさまざまなコースを制作しています! ぜひご覧ください：

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![初心者向けLangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![初心者向けLangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![初心者向けLangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / エージェント
[![初心者向けAZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けエッジAI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けMCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けAIエージェント](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### 生成AIシリーズ
[![初心者向け生成AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![生成AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![生成AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![生成AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### 基礎学習
[![初心者向け機械学習](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けデータサイエンス](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けAI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けサイバーセキュリティ](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![初心者向けWeb開発](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けIoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けXR開発](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilotシリーズ
[![AIペアプログラミングのためのCopilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot for C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilotアドベンチャー](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->