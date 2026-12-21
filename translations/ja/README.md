# Model Context Protocol (MCP) 入門

![MCP-for-beginners](../../translated_images/ja/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHubのコントリビューター](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHubのIssue](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHubのプルリクエスト](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![プルリクエスト歓迎](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP Toplist](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHubのウォッチャー](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHubのフォーク](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHubのスター](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

このオープンソースのカリキュラムでは、Model Context Protocolの基礎を (MCP) .NETでの実際の多言語の例を通じて (C#)、Java、TypeScript、JavaScript、Rust、Pythonで紹介します。開発者向けに設計されており、最初のリクエストベースのサーバーから、ディスカバリー、認可、テスト、デプロイ、ルーティング、スケーリングまで、モジュール式でスケーラブルかつ安全なAIワークフローを構築する実践的な手法に重点を置いています。

## 学習内容

- MCPホスト、クライアント、サーバーとその機能について説明する。
- MCPのステートレスなリクエストベースのモデルの仕組みを説明する。セッションを設定する必要はなく、サーバーは自身の情報を `server/discover`で記述し、各リクエストには独自のメタデータが含まれる。
- MCPサーバーを構築してテストし、クライアントを接続する。
- MCPアプリケーションにセキュリティ対策を適用する。
- 実践的なプロジェクトでMCPを使い、高度なパターンを探る。

## クイックスタート

基本的なプログラミング知識、 [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)、および [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/)（npmを含む）が必要です。

1. リポジトリをクローンし、VS Codeで開きます。

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   翻訳なしでダウンロードするには、 [多言語サポート](#multi-language-support).
2. を参照してスパースチェックアウトの手順に従ってください。 [TypeScriptのfirst-serverサンプル](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. をインストールしてビルドします。 `npm run inspector` サンプルの説明に従って `add` を実行します。パッチ適用済みのInspector 2.18.0リリースを使用し、最新のプロトコルを選択して接続し、 `1` を呼び出します。 `2`と `3`を指定すると、結果は [になります。](./03-GettingStarted/13-mcp-inspector/README.md) Inspectorガイド

   では、このツールと2.17.0のセキュリティ勧告について説明しています。 [Inspectorパッケージをレジストリから入手できない場合は、](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)ソースからビルドする手順 `<inspector-cli-path>` に従い、サンプルディレクトリから次のコマンドを実行してください。をビルド済みCLIのパスに置き換えます。

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. 続いて [first-serverのレッスン](./03-GettingStarted/01-first-server/README.md) と [学習の道のり](#your-learning-journey)に進みます。別の言語を使うには、 [電卓のサンプル](#basic-mcp-calculator-samples)（たとえば [Pythonの電卓](./03-GettingStarted/samples/python/README.md).

## ）を選んでください。

このカリキュラムの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)です。MCPでは日付ベースのプロトコルバージョンを使用します。詳しくは [仕様のバージョン管理](https://modelcontextprotocol.io/specification/versioning) と [MCPの変更点](./01-CoreConcepts/mcp-2026-07-28.md) を参照してください。

バージョン `2026-07-28` は `initialize` ハンドシェイクと `Mcp-Session-Id` プロトコルセッションを廃止しています。ツールを呼び出す前にセッションを開く必要はありません。各リクエストにプロトコルバージョンとクライアントの機能が含まれ、クライアントはサーバーが対応する機能を調べるために、まず `server/discover` を呼び出せます。アプリケーションは引き続き独自の状態を保持できます。MCPでは、プロトコルに状態を含める必要がないだけです。意図的に従来の動作を維持するレッスンには、レガシーと明記しています。

## 現在の状況

2026年12月4日時点で、モジュール00～12のレッスンと公式サンプルはMCP `2026-07-28`を対象としています。レッスンで取り上げる外部サーバー、ホスト、プロバイダーは、別のリビジョンに対応している場合があります。

- **自動チェック:** の [サンプル検証ワークフロー](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([定義](../../.github/workflows/samples-ci.yml)) は `main` のコミットで60件のジョブに合格しました。 `7977ad14`条件付きジョブが1件スキップされました。Rust、Java、JavaScriptとTypeScript、.NET、Pythonが含まれています。一部のジョブは複数のサンプルを対象とする共有テストスイートです。その後の変更は、それぞれのプルリクエストで検証されます。
- **チェックで確認できないこと:** オフラインでビルドとテストを実行します。レッスン内のすべてのコードスニペットを実行するわけではなく、実際のモデルやクラウドプロバイダー、サインインフロー、グラフィカルツールも検証しません。自分のアカウントやリソースが必要な手順については、各レッスンの前提条件を確認してください。
- **詳細と履歴:** の [変更履歴](./changelog.md) には、日付ごとのカリキュラムの変更が記載されています。 [修正レポート](./REMEDIATION_REPORT.md) には、検証範囲と残っている課題が記録されています。 [監査レポート](./AUDIT_REPORT.md) は2026年12月2日時点の履歴上のベースラインです。
- **翻訳:** 英語ファイルのみ手作業で更新しています。翻訳版は自動生成されるため、最近の英語版の変更が反映されていない場合があります。

## 学習の道のり

以下の段階を順番に進むか、カリキュラム表からトピックを選んでください。

1. **理解する:** まずは [導入](./00-Introduction/README.md) と [基本概念](./01-CoreConcepts/README.md).
2. **構築する:** まずは [最初のサーバー](./03-GettingStarted/01-first-server/README.md), [クライアント](./03-GettingStarted/02-client/README.md)、および [LLMクライアント](./03-GettingStarted/03-llm-client/README.md)を作成します。次に [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)、および [Inspector](./03-GettingStarted/13-mcp-inspector/README.md)を試します。任意で [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) やその他の [MCPホスト](./03-GettingStarted/12-mcp-hosts/README.md).
3. **を試してもよいでしょう。:** セキュリティを確保する [セキュリティ](./02-Security/README.md), [シンプルな認証](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)、および [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **を学びます。:** 実践する [テスト](./03-GettingStarted/08-testing/README.md), [デプロイ](./03-GettingStarted/09-deployment/README.md), [実践的な実装](./04-PracticalImplementation/README.md), [ベストプラクティス](./08-BestPractices/README.md)、および [ケーススタディ](./09-CaseStudy/README.md).
5. **さらに学ぶ:** 残りの項目から選びます。 [高度なトピック](./05-AdvancedTopics/README.md), [コミュニティへの貢献](./06-CommunityContributions/README.md), [早期導入者向けレッスン](./07-LessonsfromEarlyAdoption/README.md), [ワークショップ](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [データベース演習](./11-MCPServerHandsOnLabs/README.md)、および [ツール](./12-tooling/README.md)。任意で次の内容も学べます。 [高度なサーバーの使い方](./03-GettingStarted/10-advanced/README.md), [MRTRの引き出し](./05-AdvancedTopics/mcp-protocol-features/README.md)、および [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## カリキュラム全体

所要時間は計画用の概算であり、実測値ではありません。セットアップ、ダウンロード、クラウドのプロビジョニングにかかる時間は含まれません。番号はナビゲーション用で、所要時間に加算されるレッスンを示すものではありません。 <strong>初級者向け</strong> はMCPの経験がないことを想定しています。 <strong>中級者向け</strong> はローカルツールを構築できることを想定しています。 <strong>上級者向け</strong> はツールのセキュリティを確保し、テストできることを想定しています。リンク先の各レッスンには、それぞれの前提条件が記載されています。

| モジュール | トピック | 説明 | リンク | レベル | 所要時間の目安 |
|--------|-------|-------------|------|-------|----------------|
| 00 | MCP入門 | Model Context Protocolの概要とAIパイプラインにおける重要性 | [続きを読む](./00-Introduction/README.md) | 初級 | 20～40分 |
| 0.1 | MCP用語集 | ホスト、クライアント、サーバー、ディスカバリー、認可など、基本用語を平易な言葉で解説 | [用語集](./00-Introduction/glossary.md) | 初級 | リファレンス |
| 01 | 基本概念の解説 | MCPの基本概念を詳しく解説 | [続きを読む](./01-CoreConcepts/README.md) | 初級 | 20～40分 |
| 1.1 | MCPの変更点 (2026-07-28) | 現在の仕様におけるステートレスなプロトコル、Extensionsフレームワーク、機能の非推奨化 | [ガイド](./01-CoreConcepts/mcp-2026-07-28.md) | 初級 | 20～40分 |
| 02 | MCPのセキュリティ | セキュリティ上の脅威とベストプラクティス。エンタープライズ向けチェックリストは任意です。 | [続きを読む](./02-Security/README.md) | 初級 | 20～40分 |
| 2.1 | CIMDとDCRによる認可 | 保護されたMCPサーバーを使い、推奨されるCIMD登録と非推奨のDCRフォールバックを比較 | [サンプル](./02-Security/samples/cimd-dcr-auth/README.md) | 上級 | 60～120分 |
| 03 | MCPを始める | 環境のセットアップ、基本的なサーバー/クライアント、統合 | [続きを読む](./03-GettingStarted/README.md) | 初級 | ナビゲーション |
| 3.1 | 最初のサーバー | 初めてのMCPサーバーを作成する | [ガイド](./03-GettingStarted/01-first-server/README.md) | 初級 | 45～90分 |
| 3.2 | 最初のクライアント | 基本的なMCPクライアントを開発する | [ガイド](./03-GettingStarted/02-client/README.md) | 初級 | 45～90分 |
| 3.3 | LLMを使うクライアント | 大規模言語モデルを統合する | [ガイド](./03-GettingStarted/03-llm-client/README.md) | 初級 | 45～90分 |
| 3.4 | VS Codeとの統合 | VS CodeでMCPサーバーを利用する | [ガイド](./03-GettingStarted/04-vscode/README.md) | 初級 | 45～90分 |
| 3.5 | stdioサーバー | stdioトランスポートを使用してサーバーを作成する | [ガイド](./03-GettingStarted/05-stdio-server/README.md) | 初級 | 45～90分 |
| 3.6 | HTTPストリーミング | MCPでHTTPストリーミングを実装する | [ガイド](./03-GettingStarted/06-http-streaming/README.md) | 初級 | 45～90分 |
| 3.7 | Microsoft Foundry Toolkit | MCPでMicrosoft Foundry Toolkitを使用する | [ガイド](./03-GettingStarted/07-aitk/README.md) | 初級 | 45～90分 |
| 3.8 | テスト | MCPサーバーの実装をテストする | [ガイド](./03-GettingStarted/08-testing/README.md) | 中級 | 45～90分 |
| 3.9 | デプロイ | MCPサーバーを本番環境にデプロイする | [ガイド](./03-GettingStarted/09-deployment/README.md) | 中級 | 60～120分 |
| 3.10 | 高度なサーバーの使い方 | 高度な機能の利用とアーキテクチャの改善に向けて、高度なサーバーを使用する | [ガイド](./03-GettingStarted/10-advanced/README.md) | 上級 | 60～120分 |
| 3.11 | シンプルな認証 | 認証の基礎とRBACを解説する章 | [ガイド](./03-GettingStarted/11-simple-auth/README.md) | 中級 | 60～120分 |
| 3.12 | MCPホスト | Claude Desktop、Cursor、ClineなどのMCPホストを設定する | [ガイド](./03-GettingStarted/12-mcp-hosts/README.md) | 初級 | 45～90分 |
| 3.13 | MCP Inspector | InspectorツールでMCPサーバーをデバッグ、テストする | [ガイド](./03-GettingStarted/13-mcp-inspector/README.md) | 初級 | 30～45分 |
| 3.14 | ユーザーまたはモデルに尋ねる (移動済み) | 古いブックマーク向けに保持：ユーザーに尋ねる内容は3.18、モデルに尋ねる内容は5.6または3.3を参照 | [次に進むには](./03-GettingStarted/14-sampling/README.md) | リファレンス | 5分 |
| 3.15 | MCP Apps | MCP Appsを構築する | [ガイド](./03-GettingStarted/15-mcp-apps/README.md) | 上級 | 60～120分 |
| 3.16 | Foundry Toolboxとは？ | **任意 — クラウドが必要.** MCP InspectorとPythonを使ってMicrosoft Foundry toolboxのツールを一覧表示する。Azureが必要です。 (有料リソース) | [ガイド](./03-GettingStarted/16-foundry-toolbox/README.md) | 中級 | 30～45分 |
| 3.17 | ステートレスなリクエストと明示的なハンドル | ディスカバリー、メタデータ、呼び出し元に紐づくバスケット、ラウンドロビンルーティング配下の2つのレプリカ。Python、TypeScript、C#、およびコア交換機能のJava、Rust移植版 | [ガイド](./03-GettingStarted/17-stateless-core/README.md) | 中級 | 45～60分 |
| 3.18 | 複数回の往復を伴うユーザー入力 | Elicitation、明示的な同意、保護された継続状態、安全な再試行。URLモードではブラウザー上で認証情報を公開せずにリクエストする。Python、TypeScript、C#、およびJava URLモード互換クライアント | [ガイド](./03-GettingStarted/18-multi-round-trip/README.md) | 中級 | 45～60分 |
| 3.19 | サブスクリプションと変更イベント | 変更を監視し、確認応答を返し、フィルターを適用し、ストリーム切断後に再度リッスンし、操作キーで再試行を重複排除する。Python | [ガイド](./03-GettingStarted/19-subscriptions/README.md) | 中級 | 30～45分 |
| 3.20 | 11月のピアを移行する | 旧ピアと新しいピアを調査し、許可されている場合に限ってフォールバックし、認可エラー時は決してフォールバックせず、ワイヤートレースで実行されたリビジョンを証明する。Pythonラボと、Python、TypeScript、C向け移行カード#、Java、Rust | [ガイド](./03-GettingStarted/20-migrate-legacy-peer/README.md) | 上級 | 60～75分 |
| 04 | 実践的な実装 | SDK、デバッグ、テスト、再利用可能なプロンプトテンプレート | [詳細を見る](./04-PracticalImplementation/README.md) | 中級 | 60～120分 |
| 4.1 | ページネーション | カーソルベースのページネーションで大規模な結果セットを処理する | [ガイド](./04-PracticalImplementation/pagination/README.md) | 中級 | 45～90分 |
| 4.2 | キャッシュ | テナントのデータを共有せずにカタログをキャッシュする： `ttlMs`, `cacheScope`認可コンテキストごとのプライベートキャッシュと、変更時の無効化 | [ガイド](./04-PracticalImplementation/caching/README.md) | 中級 | 30～45分 |
| 05 | MCPの高度なトピック | マルチモーダルAI、スケーリング、エンタープライズ利用 | [詳細を見る](./05-AdvancedTopics/README.md) | 上級 | ナビゲーション |
| 5.1 | Azureとの統合 | AzureとのMCP統合 | [ガイド](./05-AdvancedTopics/mcp-integration/README.md) | 上級 | 60～120分 |
| 5.2 | マルチモダリティ | 複数のモダリティを扱う | [ガイド](./05-AdvancedTopics/mcp-multi-modality/README.md) | 上級 | 60～120分 |
| 5.3 | OAuth2デモ | OAuth2認証を実装する | [ガイド](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 中級 | 60～120分 |
| 5.4 | 明示的なコンテキスト | 引数、リソースURI、サーバーが発行するハンドルを使用する。従来のRootsはMCPで非推奨 `2026-07-28` | [ガイド](./05-AdvancedTopics/mcp-root-contexts/README.md) | 上級 | 60～120分 |
| 5.5 | ルーティング | MCPのルーティング戦略 | [ガイド](./05-AdvancedTopics/mcp-routing/README.md) | 上級 | 60～120分 |
| 5.6 | モデルを直接呼び出す | コスト上限と個別の同意を設けて、モデルプロバイダーから直接生成する。従来のSamplingはMCPで非推奨 `2026-07-28` | [ガイド](./05-AdvancedTopics/mcp-sampling/README.md) | 上級 | 60～120分 |
| 5.7 | スケーリング | MCP実装をスケールする | [ガイド](./05-AdvancedTopics/mcp-scaling/README.md) | 上級 | 60～120分 |
| 5.8 | セキュリティ | 高度なセキュリティに関する考慮事項 | [ガイド](./05-AdvancedTopics/mcp-security/README.md) | 上級 | 60～120分 |
| 5.9 | ウェブ検索 | ウェブ検索機能を実装する | [ガイド](./05-AdvancedTopics/web-search-mcp/README.md) | 上級 | 60～120分 |
| 5.10 | リアルタイムストリーミング | リアルタイムストリーミング機能を構築する | [ガイド](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | 上級 | 60～120分 |
| 5.11 | リアルタイム検索 | リアルタイム検索を実装する | [ガイド](./05-AdvancedTopics/mcp-realtimesearch/README.md) | 上級 | 60～120分 |
| 5.12 | Entra ID認証 | Microsoft Entra IDによる認証 | [ガイド](./05-AdvancedTopics/mcp-security-entra/README.md) | 中級 | 60～120分 |
| 5.13 | Foundryとの統合 | Microsoft Foundryと統合する | [ガイド](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | 上級 | 60～120分 |
| 5.14 | コンテキストエンジニアリング | 効果的なコンテキストエンジニアリングの手法 | [ガイド](./05-AdvancedTopics/mcp-contextengineering/README.md) | 上級 | 60～120分 |
| 5.15 | MCPカスタムトランスポート | カスタムトランスポートの実装 | [ガイド](./05-AdvancedTopics/mcp-transport/README.md) | 上級 | 60～120分 |
| 5.16 | プロトコル機能 | 進捗通知、キャンセル、リソーステンプレート | [ガイド](./05-AdvancedTopics/mcp-protocol-features/README.md) | 上級 | 60～120分 |
| 5.17 | 敵対的マルチエージェント推論 | 2つのエージェントが共有MCPツールを使って相反する立場を主張し、判定エージェントが評価する | [ガイド](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | 上級 | 60～120分 |
| 5.18 | Foundry Toolboxを使うホステッドエージェント | **任意 – クラウドが必要.** Foundry toolboxを使用するPythonまたは.NETのホステッドエージェント。呼び出し元側の承認チェック、バージョン固定、ツール検索を含む。Azureが必要 (有料リソース) | [ガイド](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | 上級 | 60～90分 |
| 5.19 | ベータ拡張機能 | **選択科目.** ライフサイクル段階ごとにSkills、Server Cards、Eventsを比較し、ローカルのポーリングモードEventsフィクスチャを実行する | [ガイド](./05-AdvancedTopics/mcp-beta-extensions/README.md) | 上級 | 45～60分 |
| 5.20 | Tasks拡張機能 | 約束ではなくタスクを返す：オプトイン、ポーリング、入力の提供、キャンセル、再起動後の再開 (ベータ拡張機能)。Python、C# | [ガイド](./05-AdvancedTopics/mcp-tasks/README.md) | 上級 | 60～75分 |
| 5.21 | ゲートウェイポリシー | ゲートウェイが実際に転送するリクエストを認可する：ルーティングと `Mcp-Param-*` ヘッダーを本文と照合し、トークンに基づいて認可し、スコープを段階的に追加し、W3Cトレースコンテキストを伝播し、失われた書き込みを安全に再試行する。Python、TypeScript、任意のAPIMポリシー | [ガイド](./05-AdvancedTopics/mcp-gateway-policy/README.md) | 上級 | 75～90分 |
| 5.22 | エンタープライズ認証 (選択科目) | このトークンの発行者は誰で、誰のためのものか？ユーザー委任、クライアント資格情報 (M2M) およびEnterprise-Managed Authorization ID-JAG交換を、発行者と対象者ごとに比較する。ローカル発行者のみを使用。Python、TypeScript | [ガイド](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | 上級 | 60～90分 |
| 06 | コミュニティへの貢献 | MCPエコシステムへの貢献方法 | [ガイド](./06-CommunityContributions/README.md) | 中級 | 20～40分 |
| 6.1 | ディスカバリーは信頼と同じではない | レジストリの掲載内容を検証し、ツール定義を固定して、ディスカバリーと権限を分離する | [ガイド](./06-CommunityContributions/discover-vs-trust/README.md) | 中級 | 45～60分 |
| 07 | 早期導入から得られた知見 | 実際の実装事例 | [ガイド](./07-LessonsfromEarlyAdoption/README.md) | 中級 | 20～40分 |
| 7.1 | Microsoft MCPサーバー | Microsoft MCPサーバーの例を確認する | [ガイド](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 中級 | 20～40分 |
| 08 | MCPのベストプラクティス | パフォーマンス、フォールトトレランス、レジリエンス | [ガイド](./08-BestPractices/README.md) | 中級 | 20～40分 |
| 8.1 | 信頼性サイドカー | 信頼性パターンを確認する | [ガイド](./08-BestPractices/reliability-sidecars/README.md) | 中級 | 60～120分 |
| 8.2 | ツール設計 | モデルが選択でき、クライアントが信頼できるツールを設計する：構造化された結果、スキーマ制限、定義の固定 | [ガイド](./08-BestPractices/tool-design/README.md) | 中級 | 60～90分 |
| 09 | MCPのケーススタディ | 実践的な実装例 | [ガイド](./09-CaseStudy/README.md) | 中級 | 20～40分 |
| 9.1 | ドキュメントMCPのケーススタディ | ドキュメントサーバーのシナリオを確認する | [ガイド](./09-CaseStudy/docs-mcp/README.md) | 中級 | 45～90分 |
| 10 | ハンズオンワークショップ | Microsoft Foundry ToolkitでMCPサーバーを構築する | [ワークショップ](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | 中級 | ナビゲーション |
| 10.1 | モデルとエージェント | モデルとエージェントを確認する | [ラボ1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 中級 | 45～90分 |
| 10.2 | ブラウザーエージェント | ブラウザーエージェントを接続する | [ラボ2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 中級 | 45～90分 |
| 10.3 | 天気サーバー | 天気サーバーを構築する | [ラボ3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 中級 | 45～90分 |
| 10.4 | 開発ワークフロー | Gitとエディターのワークフローを自動化する | [ラボ4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 中級 | 45～90分 |
| 11 | MCPサーバーとデータベースの統合 | PostgreSQL統合を学ぶ、全13ラボの包括的なハンズオン学習パス | [ラボ](./11-MCPServerHandsOnLabs/README.md) | 上級 | ナビゲーション |
| 11.1 | はじめに | データベース統合を伴うMCPの概要と、小売分析のユースケース | [ラボ00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 上級 | 各45～90分 |
| 11.2 | コアアーキテクチャ | MCPサーバーアーキテクチャ、データベース層、セキュリティパターンを理解する | [ラボ01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 上級 | 各45～90分 |
| 11.3 | セキュリティとマルチテナンシー | 行レベルセキュリティ、認証、マルチテナントのデータアクセス | [ラボ02](./11-MCPServerHandsOnLabs/02-Security/README.md) | 上級 | 各45～90分 |
| 11.4 | 環境のセットアップ | 開発環境、Docker、Azureリソースのセットアップ | [ラボ03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 上級 | 各45～90分 |
| 11.5 | データベース設計 | PostgreSQLのセットアップ、小売スキーマの設計、サンプルデータ | [ラボ04](./11-MCPServerHandsOnLabs/04-Database/README.md) | 上級 | 各45～90分 |
| 11.6 | MCPサーバーの実装 | データベース統合を備えたサーバーを構築する | [ラボ05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 上級 | 各45～90分 |
| 11.7 | ツール開発 | データベースクエリツールとスキーマイントロスペクションを作成する | [ラボ06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 上級 | 各45～90分 |
| 11.8 | セマンティック検索 | Azure OpenAIとpgvectorを使ってベクトル埋め込みを実装する | [ラボ07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 上級 | 各45～90分 |
| 11.9 | テストとデバッグ | テスト戦略、デバッグツール、検証方法 | [ラボ08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 上級 | 各45～90分 |
| 11.10 | VS Code統合 | VS Code MCP統合とAI Chatの利用を構成する | [ラボ09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 上級 | 各45～90分 |
| 11.11 | デプロイ戦略 | Dockerデプロイ、Azure Container Apps、スケーリングに関する考慮事項 | [ラボ10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 上級 | 各45～90分 |
| 11.11a | 2つの実レプリカ | **選択科目.** 共有ストアを使って2つのレプリカプロセスで同じ呼び出しを実行し、一方を再起動して安全に再試行し、トレースを関連付ける。予算上限付きAzureテンプレートは任意 | [ガイド](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 上級 | 45～60分 |
| 11.12 | モニタリング | Application Insights、ログ記録、パフォーマンス監視 | [ラボ11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 上級 | 各45～90分 |
| 11.13 | ベストプラクティス | パフォーマンス最適化、セキュリティ強化、本番環境向けのヒント | [ラボ12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 上級 | 各45～90分 |
| 12 | ツール | MCPサーバーをホストアプリケーションに接続する | [ガイド](./12-tooling/README.md) | 中級 | 20～40分 |
| 12.1 | Copilotアプリ | CopilotアプリでMCPサーバーを使用する | [ガイド](./12-tooling/01-copilot-app/README.md) | 中級 | 45～90分 |

## サンプルコードプロジェクト

まず電卓サンプルを選び、次に実践的な実装例を確認しましょう。

### 基本的なMCP電卓サンプル

| 言語 | 説明 | リンク |
|----------|-------------|------|
| C# | MCPサーバーの例 | [コードを表示](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP電卓 | [コードを表示](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCPデモ | [コードを表示](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCPサーバー | [コードを表示](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCPの例 | [コードを表示](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCPの例 | [コードを表示](./03-GettingStarted/samples/rust/README.md) |

### 高度なMCP実装

| 言語 | 説明 | リンク |
|----------|-------------|------|
| C# | 高度なサンプル | [コードを表示](./04-PracticalImplementation/samples/csharp/README.md) |
| Java with Spring | コンテナーアプリの例 | [コードを表示](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | 高度なサンプル | [コードを表示](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | 複雑な実装 | [コードを表示](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | コンテナーのサンプル | [コードを表示](./04-PracticalImplementation/samples/typescript/README.md) |

## 知っておきたい基礎知識

MCPはプロトコルです。つまり、情報を交換するための共通ルールの集合です。MCP <strong>ホスト</strong> は、モデルとのやり取りを管理し、接続先ごとにMCP <strong>クライアント</strong> を作成します。接続先の各MCP <strong>サーバー</strong> に接続します。各クライアントは1つのサーバーとのみ通信します。サーバーはツール、リソース、プロンプトなどの機能を公開します。モデル自体はMCPクライアントではありません。

## ヘルプとリソース

- 視覚的なマップとおすすめの学習パスは [学習ガイド](./study_guide.md) を、なじみのない用語は [用語集](./00-Introduction/glossary.md) を、カリキュラムの更新情報は [変更履歴](./changelog.md) をご覧ください。
- MCPについて話し合うには [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) に参加するか、製品へのフィードバックや問題の報告には [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum) をご利用ください。
- 以下をご覧ください： [MCPドキュメント](https://modelcontextprotocol.io/) と [MCPコミュニティ](https://modelcontextprotocol.io/community/communication).

### 多言語対応

#### 翻訳のメンテナンス： [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[アラビア語](../ar/README.md) | [ベンガル語](../bn/README.md) | [ブルガリア語](../bg/README.md) | [ビルマ語 (ミャンマー)](../my/README.md) | [中国語 (簡体字)](../zh-CN/README.md) | [中国語 (繁体字（香港）)](../zh-HK/README.md) | [中国語 (繁体字（マカオ）)](../zh-MO/README.md) | [中国語 (繁体字（台湾）)](../zh-TW/README.md) | [クロアチア語](../hr/README.md) | [チェコ語](../cs/README.md) | [デンマーク語](../da/README.md) | [オランダ語](../nl/README.md) | [エストニア語](../et/README.md) | [フィンランド語](../fi/README.md) | [フランス語](../fr/README.md) | [ドイツ語](../de/README.md) | [ギリシャ語](../el/README.md) | [ヘブライ語](../he/README.md) | [ヒンディー語](../hi/README.md) | [ハンガリー語](../hu/README.md) | [インドネシア語](../id/README.md) | [イタリア語](../it/README.md) | [日本語](./README.md) | [カンナダ語](../kn/README.md) | [クメール語](../km/README.md) | [韓国語](../ko/README.md) | [リトアニア語](../lt/README.md) | [マレー語](../ms/README.md) | [マラヤーラム語](../ml/README.md) | [マラーティー語](../mr/README.md) | [ネパール語](../ne/README.md) | [ナイジェリア・ピジン語](../pcm/README.md) | [ノルウェー語](../no/README.md) | [ペルシア語 (ファルシー語)](../fa/README.md) | [ポーランド語](../pl/README.md) | [ポルトガル語 (ブラジル)](../pt-BR/README.md) | [ポルトガル語 (ポルトガル)](../pt-PT/README.md) | [パンジャーブ語 (グルムキー文字)](../pa/README.md) | [ルーマニア語](../ro/README.md) | [ロシア語](../ru/README.md) | [セルビア語 (キリル文字)](../sr/README.md) | [スロバキア語](../sk/README.md) | [スロベニア語](../sl/README.md) | [スペイン語](../es/README.md) | [スワヒリ語](../sw/README.md) | [スウェーデン語](../sv/README.md) | [タガログ語 (フィリピン語)](../tl/README.md) | [タミル語](../ta/README.md) | [テルグ語](../te/README.md) | [タイ語](../th/README.md) | [トルコ語](../tr/README.md) | [ウクライナ語](../uk/README.md) | [ウルドゥー語](../ur/README.md) | [ベトナム語](../vi/README.md)

> **ローカルにクローンする場合?**
>
> このリポジトリには50以上の言語への翻訳が含まれているため、ダウンロードサイズが大幅に大きくなります。翻訳を含めずにクローンするには、sparse checkoutを使用してください：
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
> これを使えば、ダウンロードを大幅に高速化しながら、コースを完了するために必要なものをすべて取得できます。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 学習コミュニティへの貢献

このカリキュラムは、あなたのような学習者の貢献によってさらに充実します! 誤字の修正、より分かりやすい説明の提案、新しい例の追加など、あなたの貢献がほかの初心者の成功につながります。

Microsoft Valued Professionalの [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) によるコードサンプルの提供に感謝します。

貢献のプロセスは、誰もが参加しやすく、手厚いサポートを受けられるように設計されています。ほとんどの貢献にはContributor License Agreement（ (CLA)）への同意が必要ですが、自動化されたツールが手順をスムーズに案内します。

## 📜 オープンソースの学習

このカリキュラム全体はMITライセンスの下で公開されています。 [ライセンス](../../LICENSE)により、自由に使用、変更、共有できます。これは、世界中の開発者がMCPの知識を利用できるようにするという私たちの使命を支えます。
## 🤝 貢献ガイドライン

このプロジェクトでは、貢献や提案を歓迎しています。ほとんどの貢献には、以下への同意が必要です：
Contributor License Agreement (CLA) これは、あなたが貢献を許諾する権利を有し、実際にその権利を付与することを宣言するものです。
貢献の利用権についての詳細は、こちらをご覧ください： <https://cla.opensource.microsoft.com>.

プルリクエストを送信すると、CLAボットが自動的に
CLAの提出が必要かどうかを判定し、PRに適切な情報を追加します (（例：ステータスチェック、コメント）)。ボットから提示される手順に従ってください。
当社のCLAを使用するすべてのリポジトリで、この手続きが必要になるのは一度だけです。

このプロジェクトでは、次の規範を採用しています： [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/).
詳しくは、次をご覧ください： [行動規範に関するFAQ](https://opensource.microsoft.com/codeofconduct/faq/) または
お問い合わせ先： [opencode@microsoft.com](mailto:opencode@microsoft.com) ご質問やご意見がございましたら、お気軽にご連絡ください。

---

*MCPの学習を始める準備はできましたか？まずは [モジュール00 - MCP入門](./00-Introduction/README.md) から始めて、Model Context Protocol開発の世界への第一歩を踏み出しましょう!*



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
[![初心者向けEdge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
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