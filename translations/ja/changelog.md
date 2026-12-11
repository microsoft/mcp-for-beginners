# 変更履歴：初心者向けMCPカリキュラム

このドキュメントは、Model Context Protocolに加えられた重要な変更をすべて記録したものです (MCP) 初心者向けカリキュラムの変更を、新しいものから順に記録しています (新しい変更が先です).

## 2026年12月10日

### ツール、モデルの例、依存関係を更新

- 任意の [ローカルコード検索演習を追加](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  使い捨てリポジトリとPythonのstdioクライアント／サーバーを使用します。この演習では、
  プロセス権限、ローカルキャッシュ、モデルデータの露出について説明します。
- 現在のInspectorに関する案内と実行可能なコマンドを、パッチ適用済みの
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  以前の2.17.0リリースは、
  [上流の勧告](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  過去の検証記録には、検証に使用したバージョンがそのまま保持されています。
- Foundry Toolboxの設定で、非推奨モデルの例を置き換え
  および [直接生成のレッスン](./05-AdvancedTopics/mcp-sampling/README.md)
  を `gpt-5.6-sol`に置き換えました。生成サンプルでは、temperatureの代わりにResponses APIのreasoning
  effortを使用し、出力トークンの上限について説明しています。
- 該当するサンプルのOpenAI、httpx2、Azure Identityの依存関係を更新しました。
  モジュール10でロックファイルの整合性を確認し、CIで固定された `uv` インストールと
  ハッシュ検証済みの `pip` インストールを検証するようになりました。
- モジュール11の `httpx2` を `2.17.1`に固定しました。これは、ドキュメントに記載された
  Python 3.13ランタイムと互換性があり、 `aiohttp`非同期のAzure Identityに必要な依存関係も追加しました。
- 修正したのは [C# クライアントレッスンの](./03-GettingStarted/02-client/README.md)
  公式のプロンプトとリソースの例へのリンクです。

## 2026年12月5日

### 一般公開に向けた指摘事項に対応

- 不変の `cross-spawn` オーバーライドを、上流の7.1.1リリースに更新
  コミットし、影響を受けるnpmロックファイルを更新して、
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  今回公開された勧告に対する以前の7.1.0の緩和策を置き換えるものです。
  日付付きの移行記録は変更していません。
- プロバイダーへのリクエストを転送する前に、未承認のbaggageプロパティを除去し、
  ローカルトークンの両エンドポイントで、複数のクライアント認証方式を拒否するようにしました。
  PythonとTypeScriptの回帰テストで修正を検証しています。
- Microsoftのセキュリティ報告テンプレートを更新し、ローカルの
  環境バリアント、ネストされたビルド出力、pytestキャッシュを無視しつつ、
  環境テンプレートは保持するようにしました。
- 生成されたMCP Appsファイル3点をソース管理から削除しました。サンプルの
  手順では、起動前にUIバンドルをビルドするようになりました。クリーンビルドと
  SDKを使用したリソーステストで、必要な出力を再生成します。
- 最新の適合性サマリーを修正し、READMEのサンプルCI
  の証拠を最新の37/37のメインブランチ実行結果に更新し、壊れていたWatchとStarの
  バッジリンク2件を差し替えました。過去の日付付き監査結果は変更していません。

### クライアント／/サーバー適合性ゲートを完了

- 必須の上流クライアントシナリオ32件すべてを実行する、ループバック限定のPython SDKドライバーを追加しました。失敗の基準値は設けず、シナリオごとのワイヤ記録を保持します。
  失敗の基準値を設けず、シナリオごとのワイヤ記録を保持します。
- メタデータ欠落の厳密なチェックに失敗する必要がある、ネガティブクライアントを追加しました。
  ランナーテストでは、証拠の欠落、予期しない成功、無関係な失敗を拒否します。
- 正規のPythonゲートウェイでサブスクリプションの応答がバッファリングされる問題を修正し、
  レプリカの識別メタデータを追加しました。4項目のチェックに合格し、基準値は
  34から30に減りました。残るギャップは明示されており、適合性が完全だとは主張していません。
- 続くループバックOriginの修正により、基準値は29項目になりました。
  各項目には `not implemented in lesson scope`のラベルが付いています。別個の参照
  フィクスチャは、必須のサーバーシナリオ37/37件に基準値なしで合格しています。その
  結果はbasketレッスンのサンプルが適合していることを証明するものではありません。
- 更新したのは [ゲートのドキュメント](./.github/conformance/README.md)、テスト
  レッスン、機能マトリックス、実装レポートです。これにより、
  以前のサーバーのみを対象としたゲートの主張は置き換えられます。過去の結果はGitの履歴に残っています。

### 日付付きのリモート相互運用性の証拠を保持

- 追加したのは [Microsoft Learnでのワイヤ観測記録](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  7月に拒否された検出プローブと、それとは別の明示的なレガシー接続です。後者では
  2025-06-18でネゴシエートし、ツール一覧を取得しました。ツール呼び出しも認証情報もありません。
- オプトイン方式のオブザーバーと、サイレントダウングレードの拒否、
  認可エラーの区別、レガシーカタログを
  7月の証拠として記述しないことを確認するオフラインテスト5件を追加しました。サンプルCIではキャプチャ変更時にも再実行します。
- 機能マトリックスと実装レポートを更新しつつ、
  Foundryのホステッドエンドポイントに関する注意事項と12月3日の観測記録を保持しました。

## 2026年12月4日

### 意思決定資料における本番運用上のギャップを解消

- ローカルフィクスチャとネガティブテストをそれぞれ備えた、実習形式のラボを追加しました。
  - [Durable Tasks](./05-AdvancedTopics/mcp-tasks/README.md)：オプトイン、
    永続化されたハンドル、 `tasks/update` 入力、キャンセルの意図、および
    別の呼び出し元は拒否されること。
  - [ゲートウェイポリシー](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    ルーティングと `Mcp-Param-*` 本文と照合するヘッダー、スコープのステップアップ、
    W3Cトレースコンテキスト。
  - [エンタープライズ認証の選択科目](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    ユーザー委任、クライアント認証情報、EMA ID-JAG交換を扱い、
    3つの異なる対象者を設定します。
  - [検出は信頼を意味しない](./06-CommunityContributions/discover-vs-trust/README.md):
    ローカルでの `server.json` 検証、段階を明記したBeta拡張機能、および
    信頼できるスキルと変更されたスキルを比較するSkills選択科目。
  - [11月のピアを移行](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    移行前後のトレース、サイレントダウングレード時の失敗、および言語ごとの移行カード
    を用意しました。Python、TypeScript、C#、Rust、Javaのソリューションは、それぞれのSDKを使って
    同じ固定済みピアを動かし、権限エラーによって古いリビジョンが選択されないことをそれぞれ実証します。
    権限エラーによって古いリビジョンが選択されないことをそれぞれ実証します。
  - [実際のレプリカ2つ](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    と [ツール設計](./08-BestPractices/tool-design/README.md).
- 既存のレッスンを拡張しました。
  - 3.18にURLモードの同意フローを追加。
  - 3.19にアプリケーションレベルの重複排除とワイヤレコーダーを追加。
  - 5.4では、明示的な引数、リソースURI、認可を中心に扱うようにしました。
  - 5.6のタイトルを「モデルを直接呼び出す」に変更。
  - 3.2と3.13のライフサイクルに関する記述から、最初のリクエストについての普遍的な断定を削除しました。
    最初のリクエストについての普遍的な断定を削除しました。
- ステートレスなコアレッスンをJavaとRustに、複数回のラウンドトリップを扱うレッスンをJavaに移植しました。
  5つの言語すべてで、サンプルCI内の共通ワイヤトランスクリプトを再生するようになりました。
  5つの言語すべてで、サンプルCI内の共通ワイヤトランスクリプトを再生するようになりました。
- TypeScript SDK 2.4.0では `serveStdio` 最初の最新リクエストの後、プロトコルバージョンのチェックが停止することが判明しました。
  TypeScriptのステートレスなコアサンプルでは、ラベル付きのリクエストごとのチェックを追加し、
  を返すようにしました。さらに、 `-32022`を返し、
  [TypeScriptの移行カード](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  でその理由を説明しています。
- Cの# サンプルとテストを `ModelContextProtocol` 2.4.0から2.4.1に更新しました。
- 上流の適合性ワークフローを追加し、
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`に固定しました。レッスン3.17の
  サーバーを既知の失敗の記録済み基準値と照合し、フィクスチャ
  サーバーには必須シナリオすべてへの合格を、意図的に壊した
  サーバーにはバージョンチェックでの失敗を要求します。
- 更新したのは `AGENTS.md`：00～12の対象範囲、日付付きSDKマトリックス、ならびに
  Inspector、パッケージの復元、適合性結果の区別です。
- TypeScript版として追加したのは、
  [キャッシュラボ、](./04-PracticalImplementation/caching/typescript/README.md),
  、 [ゲートウェイポリシーラボ、](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  そして
  [エンタープライズ認証の選択科目の中核部分です。](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  いずれもサンプルCIで実行します。
- キャプチャしたトレースを追加したのは [リアルタイムストリーミング](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  と [信頼性サイドカー](./08-BestPractices/reliability-sidecars/README.md):
  「もう一度尋ねる」「カタログが変わったら知らせる」「この
  リクエストの進行状況を知らせる」を並べ、それぞれに失敗トレースを1つ付けました。
- 追加したのは [機能マトリックス](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  です。各言語の項目について、証拠、または未検証の理由を明記しています。

### サブスクリプションとキャッシュのラボを追加

- 追加したのは [レッスン3.19](./03-GettingStarted/19-subscriptions/README.md) の
  Python版です。次の内容を扱います。 `subscriptions/listen` リソースフィルター付きストリーム、
  確認応答済みのフィルターとサブスクリプションID、 `ResourceUpdated`,
  正常なサーバー終了時のキャッシュ退避、ならびに取りこぼした
  イベントは再生されないため、再取得を伴う再リッスンです。CIではSDKテスト8件を実行し、突然のトランスポートEOF、再接続、古いキャッシュの整合、復旧後の更新も検証します。
  イベントは再生されないため、再取得を伴う再リッスンです。CIではSDKテスト8件を実行し、突然のトランスポートEOF、再接続、古いキャッシュの整合、復旧後の更新も検証します。
- 追加したのは [キャッシュラボ](./04-PracticalImplementation/caching/README.md) を
  モジュール4に追加しました。次を扱います。 `ttlMs` および `cacheScope` ヒント、 `use`/`refresh`/`bypass` キャッシュ
  モード、古いカーソルの退避、パーティション分割された共有ストアです。プライベートキャッシュ
  のパーティションには、ユーザーIDだけでなく、検証済みの認証情報と有効な認可
  コンテキストも含めます。回帰テストでは、同一ユーザーに対するスコープの縮小、トークンのローテーション、
  ポリシーの変更、テナントの変更を検証します。
- Inspectorのメッセージログを修正しました。 (これは検出を先に行う例であり、
  必須のハンドシェイクではありません。)、クライアントレッスンの `ping` と検出に関する注記、
  セキュリティレッスンの `_meta` 要件とOAuth強化項目、さらに
  2026-07-28ガイドのサブスクリプション復旧に関する記述と拡張機能の段階を修正しました。
  ベストプラクティスに、Tasks拡張機能の `task` 結果型を記載しました。

### 新しいゲートウェイを通じてチャンク化リクエストを転送

- レッスン3.17のTypeScriptゲートウェイが、有効なチャンク化リクエストにHTTP 500を返す問題を修正しました。
  受信したtransfer-encodingヘッダーを削除してから、バッファリング済みの本文を転送します。
  レプリカ間テストでは、テストレコーダーを介さず、各言語のゲートウェイを通じてチャンク化リクエストを直接送信します。
  レプリカ間テストでは、テストレコーダーを介さず、各言語のゲートウェイを通じてチャンク化リクエストを直接送信します。

### 新しいサンプルでプロセス起動依存関係にパッチを適用

- 新しいTypeScriptサンプル2つの推移的な `cross-spawn` 依存関係を、
  既存のサンプルと同じ、検証済みの上流7.1.0リリースコミットに固定しました。
  これにより、 [Windowsバッチファイルのコマンドインジェクション](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  と [Windowsの引数インジェクション](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  を修正しつつ、MCP SDKの固定バージョンは変更しません。

### 複数回のラウンドトリップを行うelicitationサンプルを追加

- 追加したのは [レッスン3.18](./03-GettingStarted/18-multi-round-trip/README.md) の
  Python、TypeScript、C版です。#機密情報を扱わないスタイル選択で、ユーザーの明示的な
  決定、保護された状態、新しいリトライID、状態の厳密なエコーを扱います。
- 機能、受諾、/拒否、/キャンセル、不正な入力、改ざん、有効期限切れ、
  呼び出し元の/引数バインディング、リプレイを、実際のSDKサーバーと
  クライアントで検証します。プレビューは読み取り専用です。状態の保護は単回使用の強制ではありません。
- 新しいelicitationレッスンと明示的コンテキストのレッスンへのリンクを、
  [Sampling置き換えに関する注記に追加しました。](./03-GettingStarted/14-sampling/README.md).
  生成の置き換えには、引き続きプロバイダーを直接利用する例を推奨します。

### 最新のステートレスサンプルを追加

- 追加したのは [レッスン3.17](./03-GettingStarted/17-stateless-core/README.md) のPython版、
  TypeScript版、C版です。#実際の検出、独立したリクエストメタデータ、呼び出し元に明示的に紐づくbasketハンドル、許可リストに登録されたドキュメント、
  およびラウンドロビンゲートウェイの背後にある2つのSDKリスナーを使用します。
  およびラウンドロビンゲートウェイの背後にある2つのSDKリスナーを使用します。
- レプリカ間の継続、所有権、
  ヘッダーの一貫性、バージョンエラー、プライベートキャッシュヒントについて、ワイヤとSDKクライアントのテストを追加しました。この例では、
  ループバック用の学習用IDとプロセス内の共有ストレージを使用し、本番の
  認証や分散永続化は使用しません。

### 脆弱なdotenv依存関係にパッチを適用

- Pythonのモデルクライアントとスコープ認証のソリューションを、
  `python-dotenv==1.2.1` から `1.2.2`に更新しました。これは
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  に対する最初の修正版リリースです。この勧告は、 `.env` 書き換え時のシンボリックリンク追跡に関するものです。これらの
  サンプルは、影響を受ける書き込みAPIを呼び出すのではなく、環境ファイルを読み込みます。
- 他の2件のdotenvアラートは、削除レイヤーで削除されたレッスン3.14のマニフェストを参照していました。
  GitHubでは、削除後にアラート1602と/1603が修正済みと報告されるようになりました。削除は
  デフォルトブランチに反映済みです。手動で却下したわけではありません。

### 無効な単独MCPサンプルを削除

- 孤立していたRustクライアントの一覧を削除しました。古いライフサイクルと存在しない
  兄弟パスを、実行可能な
  [最新のRustクライアントに置き換えました。](./03-GettingStarted/02-client/solution/rust/README.md).
- レッスン3.14の単独Samplingコード、製品課題、および
  重複していたプロバイダー直接利用との比較を削除しました。MRTR内でもSamplingは
  引き続き非推奨です。 [置き換え先はこちら](./03-GettingStarted/14-sampling/README.md)
  プロバイダー直接利用のクライアント、直接生成、最新のelicitationへのリンクです。
- ナビゲーションとサンプルスイートの構成を更新しました。継続性の整合性、
  有効期限、リクエスト/呼び出し元とのバインド、およびリプレイのチェックは、引き続き
  elicitation専用のテストフィクスチャ内にあります。非推奨のSamplingペイロードは不要です。
- 維持されているのは [変更点の説明](./01-CoreConcepts/mcp-2026-07-28.md),
  Module 05の明示的コンテキストと直接生成に関する説明、および以下の履歴
  項目です。SDKバージョンに変更はなく、新しいカリキュラムサンプルも追加されていません。
- 翻訳ファイルは編集していません。削除箇所、置換リンク、
  検証の制限、および再生成元は
  [移行台帳](./working/mcp-2026-07-28-migration.md#removal-ledger).

### MCP 2026-07-28 サンプル移行監査

すべてのサンプルを [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
と照合した監査では、リポジトリがすでに対象SDKを使用していることが確認され、移行は小規模です。
全インベントリと結果は
[作業用の/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **データベースラボサーバー (`11-MCPServerHandsOnLabs/solution`)** SDKの非推奨プロトコルログヘルパーを
  使用しなくなりました。レポートツールは、Pythonの
  モジュールを通じて、サニタイズ済みの行数をstderrに記録します。Logging `logging` 機能は2026-07-28で非推奨となるためです。ワイヤーテストと英語のラボ
  テキストもそれに合わせて更新され、現在は非推奨
  警告をエラーとして扱っても、スイートが通過します。
  警告をエラーとして扱っても、スイートが通過します。
- **TypeScriptのstdioサーバー (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  パッケージの説明で、2025-11-25ではなく仕様2026-07-28を明記しました。
  コードはすでに最新の `serveStdio` エントリーポイントを使用していました。
- SDKバージョンに変更はありません。既存の固定バージョンはすでに現在の対象に合致しています。

## 2026年12月3日

この日付の項目は新しいものから順に記載しています。

### Microsoft Foundry Toolboxの対応範囲 (フェーズ1～3)

2026年12月3日に、3件のPRを積み重ねてマージしました。
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (フェーズ1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (フェーズ2) と
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (フェーズ3),
はいずれも、ひとつ前のフェーズを基盤としています。

- **Foundry Toolkit、Toolbox、MCPブリッジの違いを説明** しました（lesson 3.7および
  lesson 5.13）。Foundry Toolkit、Foundry Toolbox、MCPブリッジの相互リンク付き用語集項目を追加し、
  用語集の項目数は
  [用語集](./00-Introduction/glossary.md) 45語になりました (#1335).
- **任意のlesson 3.16「
  [Foundry Toolboxとは？](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  を追加し、 *任意—クラウドが必要*. と明記しました。MCP InspectorとPythonクライアントを使ってToolboxのツールを一覧表示し、MCP
  の説明に加え、 `require_approval=always`
  エンドポイントで呼び出しがブロックされないことを説明し、クリーンアップ手順も含めています。オフライン
  テストは `03-GettingStarted/tests/python/test_toolbox.py`にあります。実際のToolboxに対するライブ実行は
  実施していません。 (#1336).
- **任意のlesson 5.18「
  [Foundry Toolboxを使ったホスト型エージェント](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  を追加し、 *任意—クラウドが必要*, と明記しました。サンプルはPythonと.NETのみです。
  承認が必要なツールを使う前に呼び出し元がユーザーに確認し、
  回答できる人がいない場合は拒否します。このレッスンではバージョンの固定、ツール検索、ユーザーに代わるサインインも扱い、
  プレビュー機能のラベルを付け、クリーンアップ手順を含めています。オフラインの承認テストはCIで実行し、
  Pythonのpytestと (で
  .NETのスモークテストランナーを使います)。実際のToolboxに対するライブ実行は実施していません。
  (#1337).
- **両方のレッスンを *任意—クラウドが必要*** としてルートREADME、
  学習ガイド、およびModule 03とModule 05のレッスン一覧に記載しました。各項目には、レッスンでAzureの
  有料 (リソースが必要であることを明記しています。サンプル検証レジストリには)lesson 3.16のPythonサンプルと
  (`.github/samples.json`) lesson 5.18の.NETプロジェクトが追加され、Dependabotは
  メインブランチの検証
  `05-AdvancedTopics`.
- **でNuGetパッケージをチェックします。:** コミット `main` 時点で、 `8c13e61`サンプル検証の実行は
  [31件すべてのジョブに合格しました](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  （選択ジョブ1件とサンプルプロジェクトのジョブ30件）。 (これにはlesson 3.16を対象とするModule 03のPythonテストと、lesson 5.18の)Pythonおよび.NETのジョブが含まれます。
  CodeQLの実行は
  6言語すべての解析に合格しました。2件の先行マージコミットに対するサンプル検証の実行は、新しいプッシュがあると進行中の実行をキャンセルするワークフローの仕様により中止されました。サンプルテストはオフラインで実行されており、ライブの
  [Toolbox、Azureリソース、またはデプロイ済みモデルは使用していません。](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  このコースではToolboxとの互換性を
  テストしていません。追跡課題
  は、Toolboxチームと検証を継続する旨を記して
  クローズされました。互換性テストの結果はここに記録されていません。
- 英語ソースの変更には、新しい `2026-07-28` レッスンとサンプルのREADMEを含め、自動再翻訳が必要です。生成された翻訳と翻訳済み画像は
  編集していません。
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)入門者向け学習ジャーニーと現在の状況
  PRでマージしました
  。各領域につき1件のPRです。これは主にドキュメントの変更ですが、4件のPRではコード、ノートブック、またはテストも
- 変更しました
  以下に記載します。
  ルートREADMEを再構成し、クイックスタート、学習目標、5段階の学習ジャーニー、レベルと所要時間の目安、および必須の事前知識に焦点を当てました。

### メンテナー向けの情報は学習者向けの本文から移し、この変更履歴と

修正レポート [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
に記載しました。 [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)コア用語42語の用語集を
追加し、
学習ガイド (を学習経路付きで更新しました。これには、).

- <strong>短縮コース</strong> （00、01、03.01、03.02、03.13、続いて02）も含まれます
  。所要時間の目安も記載しました。
  13の全モジュールを初心者向けに改訂し、目標、前提条件、次のステップを明確にしました。各モジュールのPRには、変更した英語の
  ソースが記載されています。 [レッスンに合わせてコードとテストを変更](./REMEDIATION_REPORT.md).
- **しました。LLMクライアントのソリューションでは、5言語すべてでモデルが提案するツール呼び出しに承認が必要になり、MCP Appsのレッスンではコントロールにラベルを付けています。** シンプル認証のTypeScriptソリューションでは、トークンファイルを専用
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) モジュールで処理し、トークンテストを追加しました。
  Pythonの計算機テストと [データベースラボのドキュメントテストを追加しました。](./study_guide.md) Module 05のノートブックを2つ改訂し、サンプル検証
  レジストリ (とそのテストを更新しました。) メインブランチの検証
- **コミット (00-12)** 時点で、
  サンプル検証の実行は
  29件すべてのジョブに合格しました
- **（選択ジョブ1件とサンプルプロジェクトのジョブ28件）。さらに、:**
  - CodeQLの実行は
    6言語すべての解析に合格しました。この件数はこれらのワークフローのみを対象としています。
    (#1332).
  - すべてのレッスンのスニペットが実行できることの証明ではなく、ライブプロバイダー、グラフィカルツール、支援技術、Windowsのトークンファイルのプライバシー、またはセキュリティアラートのクローズ状況も対象外です。
    英語ソースの変更には自動再翻訳が必要です。12月2日以降、翻訳の変更はマージされていないため、翻訳版はこれらの更新に追いついていない可能性があります。生成された翻訳と翻訳済み画像は編集していません。 (#1332).
  - MCP 2026-07-28への移行、CIカバレッジ、依存関係の更新
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) 2026年12月3日にPRでマージしました
    。
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - モジュール00～12のファーストパーティ製レッスンとサンプルをMCPに移行 (#1323) しました
    ：ステートレスリクエスト、 (`.github/samples.json`) リクエストメタデータ、 (#1332).
- **改訂された認可およびセキュリティのガイダンスに対応しました。モジュール:** のPR： `main` および `5fea3b7`旧式または未サポートの例
  [架空のAPI、レガシー](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  バックチャネル、未サポートの統計やコンプライアンスに関する主張を、 (実行可能な最新の例に置き換えました。)モジュールごとの依存関係更新をマージ
  [しました。対象はモジュール02、03、04、および](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  です。モジュール04の
  完全な移行（
  1301）は最小限の
  1282の更新に取って代わります。
- サンプル検証と更新範囲のカバレッジを追加
  しました
  。サンプルレジストリ、パスでフィルターするネイティブ検証、マニフェスト検出、Dependabotのカバレッジを追加しました。さらに、

### 修正レポート

も追加しました。
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) コマンドの欠落、ゼロ以外の終了コード、空のテスト検出はスキップではなく失敗として扱われます。
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- <strong>過去の文書の更新をマージ</strong> しました
  `2026-07-28`。 `server/discover`定期的な依存関係更新をマージ
  `resultType`しました。CIMDの
  DCR認証サンプルの [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
  [#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302) (01),
  [#1284](https://github.com/microsoft/mcp-for-beginners/pull/1284) (02),
  [#1289](https://github.com/microsoft/mcp-for-beginners/pull/1289) (03),
  [#1301](https://github.com/microsoft/mcp-for-beginners/pull/1301) (04),
  [#1285](https://github.com/microsoft/mcp-for-beginners/pull/1285) (05),
  [#1296](https://github.com/microsoft/mcp-for-beginners/pull/1296) (06),
  [#1298](https://github.com/microsoft/mcp-for-beginners/pull/1298) (07),
  [#1297](https://github.com/microsoft/mcp-for-beginners/pull/1297) (08),
  [#1286](https://github.com/microsoft/mcp-for-beginners/pull/1286) (09),
  [#1290](https://github.com/microsoft/mcp-for-beginners/pull/1290) (10),
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)2.1.0
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **、Spring Boot starter parent 4.2.0、pydantic、httpx、python-dotenvです。** (マージ済みのパッチは、GitHubのセキュリティアラートがクローズされたことを示すものではありません。
  メンテナーは、権限のあるSecurityタブへのアクセスを使って、アラートの状態、シークレットスキャン、および有効なCodeQL設定を確認してください。詳細はこの公開ファイルには記載しません。) 履歴ベースラインと修正内容への案内
  監査レポートを
- **元の件数やサンプル結果を書き換えず、2026年12月2日時点の履歴ベースラインとして位置付けました。** その後の変更、現在の検証カバレッジ、残るブロッカーについては、
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)修正レポート
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))を案内しています。この
  補足資料は #PR #でマージしました。
- **ルートREADMEと学習ガイドで、ホスト、クライアント、サーバー、モデルの役割を明確にしました。SDKのバージョンだけでは準拠を証明できません。** 12月3日初旬に取得したページ分割形式のDependabotアラートのスナップショットを記録しました。
  [その結果には、すでに修正済みのものを含むレコードが返されました。 #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)これは過去の記録であり、現在の
  アラート状態を示すものではありません。オープン中のパッチは実際にクローズされた状態ではなく、アクセスできないシークレットスキャンとセキュリティ設定は未検証のままです。
  2026年12月2日 [検証監査とプロトコルの明確化](./REMEDIATION_REPORT.md).
  日付入りの
  監査レポート
- **を追加しました。公式ソースに基づく** ベースライン、サンプルインベントリ、確認されたコマンド結果、カバレッジの不足、および優先順位を付けたフォローアップ作業を記載しています。これは部分的な監査であり、セキュリティ上の問題がないことを示すものでも、すべてのサンプルが動作するという主張でもありません。
  [MRTRの例、必須のresultおよびcacheフィールド、 #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **トランスポートの削除、検出要件、認可レスポンスの発行者チェックを修正しました。エコーバックされた状態の完全性保護と呼び出し元とのバインドを明確にしました。:** `@modelcontextprotocol/node` 意図的に残したレガシーSDKの例と、現在のSDKで利用可能な機能を区別し、学習ガイドのTasksおよびSSEのラベルを修正しました。
  履歴文書の更新/に関するPR (#1304)定期的な依存関係更新をマージ (#1313),
  しました。CIMD DCR認証サンプルの2.1.0、Spring Boot starter parent 4.2.0、pydantic、httpx、python-dotenvです。 (#1314から #1317).
- まで
  マージ済みのパッチだけでは、GitHubのセキュリティアラートがクローズされたとは言えません。
  メンテナーは、権限のあるSecurityタブへのアクセスを使って、アラートの状態、シークレットスキャン、有効なCodeQL設定を確認してください。詳細はこの公開ファイルには記載しません。
  履歴ベースラインと修正内容への案内

### 日付入りの

- 監査レポート [を追加し、公式ソースに基づく](./AUDIT_REPORT.md) ベースライン、サンプルインベントリ、確認されたコマンド結果、カバレッジの不足、および優先順位を付けたフォローアップ作業を記載しました。これは部分的な監査であり、セキュリティ上の問題がないことを示すものでも、すべてのサンプルが動作するという主張でもありません。
  修正レポートへのリンクを追加し、
- その後の [変更、現在の検証カバレッジ、残るブロッカーを記載しました。この](./REMEDIATION_REPORT.md) 補足資料は
  PRでマージしました。
  ルートREADMEと学習ガイドで、ホスト、クライアント、サーバー、モデルの役割を明確にしました。SDKのバージョンだけでは準拠を証明できません。
  [12月3日初旬に取得したページ分割形式のDependabotアラートのスナップショットを記録しました。 #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- その結果には、すでに修正済みのものを含むレコードが返されました。
  これは過去の記録であり、現在のアラート状態を示すものではありません。オープン中のパッチは実際にクローズされた状態ではなく、アクセスできないシークレットスキャンとセキュリティ設定は未検証のままです。
- 2026年12月2日 (185
  検証監査とプロトコルの明確化) 日付入りの監査レポートを追加し、公式ソースに基づく
  ベースライン、サンプルインベントリ、確認されたコマンド結果、カバレッジの不足、および優先順位を付けたフォローアップ作業を記載しました。これは部分的な監査であり、セキュリティ上の問題がないことを示すものでも、すべてのサンプルが動作するという主張でもありません。
  MRTRの例、必須のresultおよびcacheフィールド、トランスポートの削除、検出要件、認可レスポンスの発行者チェックを修正しました。エコーバックされた状態の完全性保護と呼び出し元とのバインドを明確にしました。

## 2026年12月2日

### 検証監査とプロトコルの明確化

- 日付入りの [監査レポート](./AUDIT_REPORT.md) を追加し、公式ソースに基づく
  ベースライン、サンプルインベントリ、確認されたコマンド結果、カバレッジの不足、および優先順位を付けたフォローアップ作業を記載しました。これは部分的な監査であり、セキュリティ上の問題がないことを示すものでも、すべてのサンプルが動作するという主張でもありません。
  MRTRの例、必須のresultおよびcacheフィールド、
  トランスポートの削除、検出要件、認可レスポンスの発行者チェックを修正しました。エコーバックされた状態の完全性保護と呼び出し元とのバインドを明確にしました。
- 意図的に残したレガシーSDKの例と、現在のSDKで利用可能な機能を区別し、学習ガイドのTasksおよびSSEのラベルを修正しました。 `2026-07-28` MRTRの例、必須のresultおよびcacheフィールド、
  トランスポートの削除、検出要件、認可レスポンスの発行者チェックを修正しました。エコーバックされた状態の完全性保護と呼び出し元とのバインドを明確にしました。
  意図的に残したレガシーSDKの例と、現在のSDKで利用可能な機能を区別し、学習ガイドのTasksおよびSSEのラベルを修正しました。
- 意図的に残したレガシーSDKの例と、現在のSDKで利用可能な機能を区別し、学習ガイドのTasksおよびSSEのラベルを修正しました。
  意図的に残したレガシーSDKの例と、現在のSDKで利用可能な機能を区別し、学習ガイドのTasksおよびSSEのラベルを修正しました。
- 個別のモジュールにスコープを限定した依存関係と計算機の修正を準備しました。これらの
  検証状況とマージ状況は監査レポートに記録されており、後の移行については
  移行レポートにも記録されています。 [修正レポート](./REMEDIATION_REPORT.md).
- 12月2日には、Pythonクライアントがツールカタログの
  ページネーションに対応したほか、 ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  Advanced Securityの壊れたリソースリンクを修正し、
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271))Python
  サンプルをサポート対象のMCP SDKバージョンに合わせ、
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272))定例の
  依存関係の更新をマージしました (#1257から #1269、および #1273から
  #1276).
- 英語のソース変更には自動再翻訳が必要です。生成された翻訳
  と翻訳画像は編集していません。

## 2026年9月9日

### MCP 2026-07-28最終仕様への準拠

英語カリキュラムをリリース候補版および `2025-11-25`
ベースラインのガイダンスから、MCPの最終 `2026-07-28` 仕様に合わせて更新しました。

- <strong>更新内容</strong>: 現行バージョンへの参照、仕様リンク、ステートレス
  リクエストのガイダンス、 `server/discover`Streamable HTTPヘッダー、およびTasks
  拡張機能のライフサイクルを、英語ドキュメント38ファイルに反映しました。
- <strong>修正</strong>: Elicitationでは `elicitation/create`が使われるようになりました。Samplingでは
  `sampling/createMessage`が使われ、 `InputRequiredResult.resultType` では
  `"input_required"`.
- <strong>置き換え</strong>: 不正確なRoot Contextの会話状態に関するレッスンを、
  情報提供用のファイルシステムヒント、現行の複数ラウンドトリップのフロー、
  セキュリティ境界、移行オプションを扱う、プロトコルに準拠したRootsのレッスンに置き換えました。
- <strong>明確化</strong>: Roots、Sampling、Logging、Dynamic Client Registrationは
  非推奨であることを `2026-07-28`明記し、推奨される置き換えと最も早い
  削除予定日を記載しました。
- <strong>明示</strong>: MCPに依存するサンプル、 `2025-11-25`HTTP+SSE、
  初期化ハンドシェイク、またはプロトコルセッションを必要とするものには、現行の実装ではなく、
  レガシー互換性のための例として残していることを明示しました。
- <strong>セキュリティガイダンス</strong>: 独立したセキュリティガイドを更新し、
  削除済みのプロトコルセッションIDの代わりに、リクエストごとの認可と
  明示的なアプリケーション状態ハンドルを使用するようにしました。Client ID Metadata Documentsを
  推奨される登録方法とし、DCRは互換性確保のみを目的とするものとして説明しています。
- <strong>補足資料</strong>: 学習ガイド、コントリビューター向けチェックリスト、
  Publoraの事例研究、APIMの事例研究を更新しました。APIMのチュートリアルでは、現行の
  Streamable HTTPエンドポイントを推奨するようになりました。これは非推奨の `/mcp` エンドポイントに代わるものです。 `/sse`.
- <strong>正規リンク</strong>: 英語のソースMarkdownにある、廃止済みおよびドラフト段階の仕様URLを、バージョン付きの
  リンクに置き換えました。一方、サンプルが旧ツールに固定されている場合は、旧バージョンへの明示的な `2026-07-28` リンクを維持しています。
  安定したリンク先
- <strong>安定したファイル名</strong>: 最終仕様ガイドと2つのセキュリティガイドのファイル名から、リリース候補版と年の接尾辞を削除し、
  英語の
  ハイパーリンクをすべて安定したパスに更新しました。
- <strong>新しい認可サンプル</strong>: テスト済みの
  [TypeScript製MCP `2026-07-28` リソースサーバーを追加しました。](./02-Security/samples/cimd-dcr-auth/README.md)
  このサンプルは、推奨されるClient ID Metadata Documentsと、非推奨のDynamic
  Client Registrationへのフォールバックを比較します。RFC 9728のディスカバリー、JWKS
  検証、ツールごとのスコープ、12件のテスト、Auth0のセットアップ手順が含まれています。
- <strong>翻訳の対象範囲</strong>: 編集したのは英語のソースファイルのみです。生成された
  翻訳と翻訳画像は、自動翻訳されるため変更していません。

## 2026年7月29日

### 新しいModule 08補足レッスン：信頼性サイドカーと安全な再試行

現実世界に影響を及ぼすMCPツールを対象とする、ベンダー中立の補足レッスンを追加しました。内容は最終
仕様に準拠しています。 `2026-07-28` 。

- <strong>新規</strong>: この [信頼性サイドカーの補足レッスン][reliability-sidecar]
  では、サポートチケットの事例1件、Mermaid図2点、再試行の判断
  フローを使い、安定した操作キー、重複リクエストのアトミックな受け入れ、
  照合、証跡、およびTasks拡張機能の境界を説明します。
- <strong>新規</strong>: 標準ライブラリのみを使うPythonとSQLiteの障害注入演習を
  用意しました。操作ストアとチケットストアを分け、外部の処理が確定した後にレスポンスが失われる状況を示します。6つの決定的なテストで、単純な
  重複、ガード付き再起動時の復旧、ペイロードの競合、キャッシュ済みの結果、
  アクティブな要求、および同時に届く重複要求の受け入れを検証します。
  。
- <strong>更新</strong>: Module 08から補足レッスンにリンクし、
  最終版の `2026-07-28` ステートレスなリクエストモデルを明確にし、OpenTelemetryによる
  可観測性と非推奨のMCP logging機能を区別するとともに、
  汎用的な再試行の例を読み取り専用の操作に限定しました。
- <strong>任意</strong>: このレッスンでは、移植可能な概念を、タグ付けされたコミュニティ実装1つに対応付けています。
  ホスト型サービスやネットワーク呼び出しを演習の一部とはしていません。
  。

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2026年7月2日

### 新しいレッスン：2026-07-28 MCP仕様リリース候補版

近日公開予定の `2026-07-28` MCP仕様リリース候補版についての内容を追加しました。 (2026年5月21日に発表され、最終リリースは2026年7月28日の予定です。)。内容は [公式発表ブログ記事](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)を要約したものです。カリキュラムのベースラインは、新バージョンがリリースされるまで **MCP Specification 2025-11-25** のままです。そのため、既存レッスンの書き換えではなく、将来を見据えたガイダンスとして紹介しています。

- <strong>新規</strong>: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — ステートレスなプロトコルの中核を詳しく扱うレッスンです。 (の削除、 `initialize` ハンドシェイク、 `Mcp-Session-Id`)新しい `Mcp-Method`/`Mcp-Name` ルーティングヘッダー、 `ttlMs`/`cacheScope` キャッシュメタデータ、におけるW3C Trace Context、 `_meta`正式なExtensionsフレームワーク、 (MCP Appsと新しいTasks拡張機能、)認可強化のための6つのSEP、Rootsの非推奨化、/Sampling、/Logging、およびツールスキーマでのJSON Schema 2020-12完全対応への移行を扱います。
- <strong>更新</strong> 新しいレッスンへのリンクを含む、将来を見据えた注記を追加しました。対象は次のとおりです。
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md)：プロトコルバージョンに関する注記、Sampling、/Roots、/Logging、/Tasksの各セクション、および「次のステップ」
  - [02-Security/README.md](./02-Security/README.md)：認可強化に関する注記
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md)：ステートレスなトランスポートに関する注記
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md)：Samplingの非推奨化に関する注記
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md)：Loggingの非推奨化とTasks拡張機能に関する注記
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md)：ステートレスな/セッションルーティングに関する注記
  - [README.md](./README.md)：仕様のセクションに「今後の展望」の注記を追加し、カリキュラムモジュールの表に新しい `1.1` 項目を追加
  - [study_guide.md](./study_guide.md)：Core Conceptsの概要に将来を見据えた箇条書きを追加し、日付付きの補足注記を追加
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md)： `mcp-session-id` ステートレスなリクエストモデルに先立つトランスポートマップの注記
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md)：Root Contextの/非推奨化、Samplingの非推奨化、およびTasks拡張機能に関するモジュール概要の注記
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md)：認可強化に関する注記

## 2026年6月24日

### 新しいレッスン：CopilotアプリでMCPを使う

- [ツールのセクション](./12-tooling/README.md) ツールのセクションを追加しました。
- [CopilotアプリでMCPを使う](./12-tooling/01-copilot-app/README.md)

## 2026年6月16日

### MCP仕様への準拠とサンプルの検証

カリキュラムを現行の **MCP Specification 2025-11-25** および最新の公式SDKに照らして検証しました。そのうえで、残っていた古い仕様への参照を修正し、主要なサンプルが引き続きビルドおよび実行できることを確認しました。

#### 仕様バージョンの修正 (2025-06-18 / 2025-03-26 → 2025-11-25)

古い仕様改訂版が *現行の/最新の* 標準だと記載されていた英語コンテンツを更新し、リンク先を正規の `modelcontextprotocol.io` 仕様パスに変更しました。
- **05-AdvancedTopics/mcp-security/README.md**: 「現行標準」のバナー、導入、主要なセキュリティ原則の見出し、必須要件の見出し、Microsoft Entra IDのセクション、「参考資料」リンク、および最後のセキュリティに関する注意書きを更新しました。 (8か所の参照を) 2025-11-25に更新
- **05-AdvancedTopics/mcp-transport/README.md**: 「追加リソース」の仕様リンクと「現行標準」のバナーを2025-11-25に更新
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: 古くなった `2025-03-26` security-and-trustのリンクを、現行の2025-11-25セキュリティのベストプラクティスページに置き換え
- **03-GettingStarted/14-sampling/README.md**: 公式のSamplingドキュメントへのリンクを2025-11-25に更新
- **03-GettingStarted/05-stdio-server/README.md**: 現在形で書かれていた「現行のMCP仕様」への参照と、「追加リソース」の仕様リンクを2025-11-25に更新 (過去のSSE非推奨化に関する注記は、正確さを保つためそのまま残しました。)

#### 現行SDKに対するサンプルの検証

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` 依存関係を解決し、 `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` 型エラーなしで合格しました。既存の `McpServer`/`StdioServerTransport` APIは引き続き有効です。
- **Python (03-GettingStarted/01-first-server/solution/python)**: 隔離された環境で検証し、 `.venv` を使って `mcp[cli]` (1.27.2); `py_compile` 合格し、 `FastMCP.list_tools()` を正しく返し、 `add` および `subtract` ツールも正しく返すことを確認しました。
- すべてのサンプルの `@modelcontextprotocol/sdk` バージョン範囲が、 (`>=1.26.0` / `^1.26.0` / `^1.27.0`) 現行のものに問題なく解決され、 `1.29.0` APIに破壊的変更がないことを確認しました。

#### 依存関係のバージョン固定の整合 (バージョンの差異を解消)

古くなったSDKのバージョン固定を更新し、リポジトリ全体の規則に合わせて、すべてのサンプルが現行のMCPリリースを使用するようにしました。
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: を更新し、 `@modelcontextprotocol/sdk` から `^1.8.0` → `>=1.26.0` 古くなっていた `"updated for MCP 2025-06-18"` パッケージの説明を更新して `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** および **lab4/code/github_mcp_server/pyproject.toml**: 正確なバージョン固定を更新しました。 `mcp==1.23.0` → `mcp>=1.26.0`。両方の `uv.lock` ファイルを再生成し、 (`uv lock`) ロックファイルが現行のバージョンに解決され、 `mcp 1.27.2` マニフェストと同期した状態を保つようにしました。

#### カリキュラムのギャップ分析 — 最新仕様の機能カバレッジ

MCP 2025-11-25で導入された、または/拡張されたすべてのプリミティブがカリキュラムですでに扱われており、内容の不足がないことを確認しました。
- **Sampling**: レッスン03-GettingStarted/14-sampling、および05-AdvancedTopics/mcp-sampling
- **Elicitation (URLモードを含む)**: 01-CoreConceptsおよび05-AdvancedTopicsに記載/mcp-protocol-features
- **Roots**: 00-Introduction、01-CoreConcepts、および05-AdvancedTopicsに記載/mcp-root-contexts
- **Tasks (実験的な長時間実行操作)**: 01-CoreConceptsおよび05-AdvancedTopicsに記載/mcp-protocol-features
- **Tool Annotations** (`readOnlyHint` / `destructiveHint`)：01-CoreConceptsおよび05-AdvancedTopicsに記載/mcp-protocol-features

### セキュリティ強化と依存関係の脆弱性修正

すべての依存関係マニフェストとサンプルのソースコードを対象に、セキュリティの全面的な確認を実施し、報告されたnpmアドバイザリをすべてと、コードレベルの指摘1件を修正しました。修正後、監査したすべてのディレクトリで `npm audit` レポートされた **脆弱性は0件** でした。

#### npm依存関係の脆弱性 (推移的依存関係) — 修正済み

コミット済みの `package-lock.json` ファイル15個をすべて監査しました。脆弱性は、MCP Inspectorの開発ツール、OpenAIクライアント、MCP SDKが取り込む推移的依存関係に限られており、サンプルに破壊的変更を加えることなくすべて解消しました。
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** および **lab3/code/weather_mcp/inspector**: 更新しました `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`)を解消しました。これにより、同梱されていた `ajv`, `brace-expansion`, `diff`, `path-to-regexp` と `ws` アドバイザリが解消されました。パッチ適用済みの `overrides` を強制するnpm `shell-quote@1.8.4` のエントリを追加し、 `concurrently`に残っていた重大なアドバイザリを解消しました。両方のロックファイルを再生成しました (脆弱性は0件になりました)
- **03-GettingStarted/samples/typescript**: `npm audit fix` 推移的依存関係を更新し `qs` (中程度の脆弱性) パッチ適用済みリリースに変更しました
- **03-GettingStarted/samples/javascript**: `npm audit fix` 推移的依存関係を更新し `hono` (中程度の脆弱性) パッチ適用済みリリースに変更しました
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` 推移的依存関係を更新し `form-data` (重大な脆弱性) パッチ適用済みリリースに変更しました
- **03-GettingStarted/11-simple-auth/solution/typescript**: 不足していた `package-lock.json` を生成し、プロジェクトを再現可能かつ監査可能にしました (脆弱性は0件です)

#### コードレベルのセキュリティ修正 (OWASP A03: インジェクション)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: 削除しました `shell=True` から `open_in_vscode` ツールを削除しました。以前の `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` では、フォルダーパス内のシェルメタ文字が `cmd.exe` (コマンドインジェクションの経路)として解釈される可能性がありました。現在は解決済みの `Code.exe` をフォルダーを引数として直接起動します。シェルを介さないため、機能的に同等で安全です

#### Python依存関係の監査

- すべてのPython requirementsセットを監査しました。使用したのは `pip-audit`. `05-AdvancedTopics` と `03-GettingStarted/samples/python` 報告された結果は <strong>既知の脆弱性なし</strong> (それらの `mcp` / `httpx` / `pydantic` / `python-dotenv` 範囲は、現在のパッチ適用済みリリースに解決されます)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` 推移的依存関係として検出された **`werkzeug` 3.1.1** に関する3件の `safe_join` Windowsデバイス名によるDoSアドバイザリ。 `CVE-2025-66221`, `CVE-2026-21860`、および `CVE-2026-27199` (すべて3.1.6で修正済みです)。明示的なセキュリティピンを追加し `werkzeug>=3.1.6` パッチ適用済みリリースが解決されるようにしました。制約が正しく解決されることを、 `chainlit` / `mcp` / `semantic-kernel` スタックで確認しました

### 製品名のリブランド

Microsoftの製品名リブランドを反映するため、カリキュラム全体の内容を更新しました：

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Discordコミュニティのリンクを更新
- **AGENTS.md**: Discordサーバーへの参照を更新
- **README.md**: テクノロジーエコシステムへの参照を更新
- **study_guide.md**: ケーススタディへの参照を更新
- **05-AdvancedTopics/README.md**: モジュール5.13のタイトルと説明を更新
- **05-AdvancedTopics/mcp-integration/README.md**: セクションの見出しと説明を更新
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: モジュールのタイトルと内容を全面更新
- **05-AdvancedTopics/mcp-security-entra/README.md**: 相互参照リンクを更新
- **07-LessonsfromEarlyAdoption/README.md**: ケーススタディへの参照を更新
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: セクション9の見出し、バッジ、機能を更新
- **08-BestPractices/README.md**: Discordコミュニティのリンクを更新
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Discordチャンネルへの参照を更新
- **09-CaseStudy/docs-mcp/solution/python/README.md**: モデルのデプロイに関する参照を更新
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: AI Servicesの表を更新
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: リソースへの参照を更新

#### AI Toolkit / AITK → Microsoft Foundry Toolkit Extension for VS Code
- **README.md**: カリキュラムの主要箇所にある参照を更新
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: モジュールのタイトル、概要、およびすべてのモジュール見出しを更新
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: タイトル、学習目標、セットアップ手順、リソースを更新
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: タイトル、学習目標、MCPホストの表、相互参照を更新
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: タイトル、バッジ、前提条件、リソースを更新
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Agent Builderへの参照とフィードバックリンクを更新
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: 前提条件と拡張機能への参照を更新

---

## 2026年4月11日

### 新しいレッスン、ドキュメントの修正、依存関係の更新

#### 新しいカリキュラムコンテンツの追加

**モジュール05 - 応用トピック**
- **レッスン5.17：MCPを用いた敵対的マルチエージェント推論** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`)：マルチエージェントシステム向けの敵対的討論パターンを網羅した包括的なガイドを追加
  - Mermaidによるアーキテクチャ図：2つのエージェント → 共有MCPサーバー → 討論記録 → 判定者 → 判定結果
  - 共有MCPツールサーバーを (`web_search` + `run_python`) PythonとTypeScriptで実装
  - 対立するシステムプロンプト (賛成 / 反対 / 判定者) 明示的なツール使用要件を設定
  - Python、TypeScript、Cによる討論オーケストレーター# ラウンドの管理と議論の振り分けを担当
  - MCP `ClientSession` オーケストレーターから実際のツール呼び出しへの接続設定
  - ユースケースの表 (幻覚の検出、脅威モデリング、API設計レビュー、事実確認、技術選定)
  - セキュリティ上の考慮事項：サンドボックスでの実行、ツール呼び出しの検証、レート制限、監査ログ
  - 実践的な3つのシナリオを含む構成演習 (コードレビュー、アーキテクチャの意思決定、コンテンツモデレーション)

#### ドキュメントの修正

**モジュール03 - はじめに**
- **05-stdio-server/README.md**: 不完全だったTypeScriptのstdioサーバー例を修正し、不足していたトランスポートのインスタンス化を追加 (`new StdioServerTransport()`) および `server.connect(transport)` 同じセクションにあるPythonおよび.NETの例に合わせて呼び出しを追加
- **14-sampling/README.md**: 誤記を修正し、 `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### カリキュラムの更新

**メインのREADME.md**
- 項目5.17「 (MCPを用いた敵対的マルチエージェント推論) 」を、新しいレッスンへの直接リンク付きでカリキュラム表に追加

**05-AdvancedTopics/README.md**
- レッスン一覧にレッスン5.17の行を追加

**study_guide.md**
- マインドマップと応用トピックの文章説明に「敵対的マルチエージェント推論」のトピックを追加

#### コードとセキュリティの修正

**モジュール05 - 敵対的エージェント (`mcp-adversarial-agents`)**
- **セキュリティ修正 — コマンドインジェクション**: 置き換えました `execSync` シェル補間を `execFile` + `promisify` TypeScriptの `run_python` に使用し、コマンドインジェクションの攻撃対象領域を排除しました (LLMが制御するコードは、シェルを介さずリテラルのargv要素として渡されるようになりました)
- **MCPツールループの接続**: Pythonの討論オーケストレーターを更新し、次を使用するようにしました： `AsyncAnthropic` クライアント (ブロッキング同期処理を置き換え `Anthropic`)、稼働中の `ClientSession` を各エージェントのターンに直接渡し、ツール定義を取得するために `session.list_tools()` 各ターンで、さらに `tool_use` ブロックを `session.call_tool()` ループ内でディスパッチし、モデルが最終的なテキスト応答を出すまで処理を続けます

#### 依存関係の更新

- 更新しました `hono` 複数のパッケージで4.12.12に (03-GettingStarted、04-PracticalImplementation、10-StreamliningAIWorkflows)
- 更新しました `@hono/node-server` TypeScriptパッケージのバージョンを1.19.11から1.19.13に
- 更新しました `cryptography` Pythonパッケージのバージョンを46.0.5から46.0.7に (10-StreamliningAIWorkflowsのlab3およびlab4)
- 更新しました `lodash` 10-StreamliningAIWorkflowsのinspectorで、4.17.23から4.18.1に

#### 翻訳

- 最新のソース変更に合わせ、48以上の言語の翻訳を同期 (i18nの更新)

---

## 2026年2月5日

### リポジトリ全体の検証とナビゲーションの改善

#### 新しいカリキュラムコンテンツの追加

**モジュール03 - はじめに**
- **12-mcp-hosts/README.md**: MCPホストのセットアップに関する包括的な新しいガイド
  - Claude Desktop、VS Code、Cursor、Cline、Windsurfの設定例
  - 主要なすべてのホスト向けJSON設定テンプレート
  - トランスポートの種類の比較表 (stdio、SSE/HTTP、WebSocket)
  - よくある接続問題のトラブルシューティング
  - ホスト設定のセキュリティに関するベストプラクティス

- **13-mcp-inspector/README.md**: MCP Inspectorの新しいデバッグガイド
  - インストール方法 (npx、npmグローバル、ソースからのインストール)
  - stdioおよびHTTP経由でサーバーに接続/SSE
  - ツール、リソース、プロンプトのワークフローをテスト
  - MCP InspectorとVS Codeの統合
  - 一般的なデバッグシナリオと解決策

**モジュール04 - 実践的な実装**
- **pagination/README.md**: 新しいページネーション実装ガイド
  - Python、TypeScript、Javaでのカーソルベースのページネーションパターン
  - クライアント側でのページネーション処理
  - カーソル設計の戦略 (不透明形式と構造化形式)
  - パフォーマンス最適化の推奨事項

**モジュール05 - 応用トピック**
- **mcp-protocol-features/README.md**: プロトコル機能を掘り下げる新しいガイド
  - 進行状況通知の実装
  - リクエストキャンセルのパターン
  - URIパターンを使用したリソーステンプレート
  - サーバーのライフサイクル管理
  - ログレベルの制御
  - JSON-RPCコードを用いたエラー処理のパターン

#### ナビゲーションの修正 (24以上のファイルを更新)

**モジュールのメインREADME**
 各モジュールから、最初のレッスンと次のモジュールの両方にリンクするように変更

**02-Securityのサブファイル**
- セキュリティ関連の補足ドキュメント5件すべてに「次のステップ」ナビゲーションを追加：

**09-CaseStudyのファイル**
- すべてのケーススタディファイルに順次ナビゲーションを追加：

**10-StreamliningAIのラボ**
モジュール10の概要とモジュール11に「次のステップ」セクションを追加

#### コードとコンテンツの修正

**SDKと依存関係の更新**
空だったopenaiのバージョンを修正し、 `^4.95.0`
SDKを更新しました `^1.8.0` から `>=1.26.0`
mcpのバージョンピンを更新し、 `>=1.26.0`

<strong>コードの修正</strong>
無効なモデルを修正し、 `gpt-4o-mini` から `gpt-4.1-mini`

<strong>コンテンツの修正</strong>
壊れていたリンクを修正 `READMEmd` → `README.md`、カリキュラムの見出しを修正 `Module 1-3` → `Module 0-3`、大文字と小文字を区別するパスを修正
破損して重複していたケーススタディ5の内容を削除

<strong>初心者向けガイダンスの改善</strong>
初心者向けに、適切な導入、学習目標、前提条件を追加

#### カリキュラムの更新

**メインのREADME.md**
- 項目3.12「 (MCPホスト), 3.13 (MCP Inspector), 4.1 (ページネーション), 5.16 (プロトコル機能) 」をカリキュラム表に追加

**モジュールのREADME**
レッスン一覧にレッスン12と13を追加
ページネーションへのリンクを含む「実践ガイド」セクションを追加
レッスン5.15「 (カスタムトランスポート) 」および5.16「 (プロトコル機能)

**study_guide.md**
- MCPホストのセットアップ、MCP Inspector、ページネーション戦略、プロトコル機能の詳細など、すべての新しいトピックをマインドマップに追加

## 2026年1月28日

### MCP仕様2025-11-25準拠状況のレビュー

#### コア概念の拡充 (01-CoreConcepts/)
- **新しいクライアントプリミティブ — Roots**: サーバーがファイルシステムの境界とアクセス許可を理解できるようにする、Rootsクライアントプリミティブの包括的なドキュメントを追加
- <strong>ツールのアノテーション</strong>: ツールの動作に関するアノテーションのドキュメントを追加 (`readOnlyHint`, `destructiveHint`) ツール実行時の判断を改善するため
- **Samplingでのツール呼び出し**: Samplingのドキュメントを更新し、Samplingリクエスト中のモデル主導によるツール呼び出しのための `tools` および `toolChoice` パラメーターを追加
- **URLモードのElicitation**: サーバーから開始する外部Webインタラクション向けに、URLベースのElicitationのドキュメントを追加
- **タスク (実験的)**: 永続的な実行ラッパーと結果の遅延取得を実現する実験的なTasks機能を説明する新しいセクションを追加
- <strong>アイコンのサポート</strong>: ツール、リソース、リソーステンプレート、プロンプトに追加メタデータとしてアイコンを含められるようになったことを記載

#### ドキュメントの更新
- **README.md**: MCP Specification 2025-11-25のバージョン参照と日付ベースのバージョン管理の説明を追加
- **study_guide.md**: Core ConceptsセクションにTasksとTool Annotationsを含めるようカリキュラムマップを更新し、ドキュメントのタイムスタンプを更新

#### 仕様への準拠確認
- <strong>プロトコルのバージョン</strong>: すべてのドキュメントが現行のMCP Specification 2025-11-25を参照していることを確認
- <strong>アーキテクチャとの整合性</strong>: 2層アーキテクチャを確認 (データ層 + トランスポート層) ドキュメントの正確性
- <strong>プリミティブのドキュメント</strong>: サーバープリミティブを検証 (Resources、Prompts、Tools) およびクライアントプリミティブ (Sampling、Elicitation、Logging、Roots)
- <strong>トランスポートメカニズム</strong>: STDIOとStreamable HTTPのトランスポートに関するドキュメントの正確性を確認
- <strong>セキュリティガイダンス</strong>: 現行のMCP Security Best Practicesドキュメントとの整合性を確認

#### ドキュメントに記載されたMCP 2025-11-25の主な機能
- **OpenID Connect Discovery**: OIDCによる認可サーバーの検出
- **OAuth Client ID Metadata Documents**: 推奨されるクライアント登録メカニズム
- **JSON Schema 2020-12**: MCPスキーマ定義のデフォルトの方言
- **SDKの階層化システム**: SDKの機能サポートと保守に関する要件を正式化
- <strong>ガバナンス構造</strong>: MCPガバナンスにおけるWorking GroupsとInterest Groupsを正式化

### セキュリティドキュメントの大幅な更新 (02-Security/)

#### MCP Security Summit Workshop (Sherpa) との統合
- <strong>新しい実践型トレーニングリソース</strong>: 包括的な統合を追加 [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) すべてのセキュリティドキュメントにわたって
- <strong>エクスペディションルートの網羅</strong>: ベースキャンプからサミットまでの、キャンプ間の全行程を記載
- **OWASPとの整合性**: すべてのセキュリティガイダンスをOWASP MCP Azure Security Guideのリスクに対応付け

#### OWASP MCP Top 10との統合
- <strong>新しいセクション</strong>: メインのSecurity READMEに、Azureによる緩和策を含むOWASP MCP Top 10セキュリティリスクの表を追加
- <strong>リスクベースのドキュメント</strong>: mcp-security-controls-2025.mdを更新し、各セキュリティ領域にOWASP MCPのリスク参照を追加
- <strong>リファレンスアーキテクチャ</strong>: OWASP MCP Azure Security Guideのリファレンスアーキテクチャと実装パターンへのリンクを追加

#### 更新したセキュリティファイル
- **README.md**: Sherpa Workshopの概要、エクスペディションルート表、OWASP MCP Top 10のリスク概要、実践型トレーニングのセクションを追加
- **mcp-security-controls-2025.md**: ヘッダーを2026年2月に更新し、OWASPのリスク参照を追加 (MCP01-MCP08)、仕様バージョンの不整合を修正
- **mcp-security-best-practices-2025.md**: SherpaとOWASPのリソースセクションを追加し、タイムスタンプを更新
- **mcp-best-practices.md**: SherpaとOWASPへのリンクを含む実践型トレーニングのセクションを追加
- **azure-content-safety-implementation.md**: OWASP MCP06の参照、Sherpa Camp 3との整合性、追加リソースのセクションを追加

#### 追加した新しいリソースリンク
- [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- OWASP MCPの個別リスクページ (MCP01-MCP10)

### カリキュラム全体をMCP Specification 2025-11-25に整合

#### モジュール03 - はじめに
- **SDKのドキュメント**: 公式SDK一覧にGo SDKを追加し、すべてのSDK参照をMCP Specification 2025-11-25に整合するよう更新
- <strong>トランスポートの明確化</strong>: STDIOとHTTP Streamingのトランスポートの説明を、明示的な仕様参照とともに更新

#### モジュール04 - 実践的な実装
- **SDKの更新**: Go SDKを追加し、仕様バージョンの参照とともにSDK一覧を更新
- **Authorization仕様**: MCP Authorization仕様へのリンクを、現行の2025-11-25バージョンに更新

#### モジュール05 - 応用トピック
- <strong>新機能</strong>: MCP Specification 2025-11-25の新機能に関する注記を追加 (Tasks、Tool Annotations、URL Mode Elicitation、Roots)
- <strong>セキュリティリソース</strong>: 追加の参考資料にOWASP MCP Top 10とSherpa Workshopへのリンクを追加

#### モジュール06 - コミュニティへの貢献
- **SDK一覧**: SwiftとRustのSDKを追加し、仕様へのリンクを2025-11-25に更新
- <strong>仕様の参照</strong>: MCP Specificationへのリンクを仕様の直接URLに更新

#### モジュール07 - 早期導入からの教訓
- <strong>リソースの更新</strong>: 追加リソースにMCP Specification 2025-11-25へのリンクとOWASP MCP Top 10を追加

#### モジュール08 - ベストプラクティス
- <strong>仕様のバージョン</strong>: MCP Specificationの参照を2025-11-25に更新
- <strong>セキュリティリソース</strong>: 追加の参考資料にOWASP MCP Top 10とSherpa Workshopを追加

#### モジュール10 - AIワークフローの効率化
- <strong>バッジの更新</strong>: MCPバージョンバッジをSDKバージョンから (1.9.3) 仕様バージョンに変更 (2025-11-25)
- <strong>リソースリンク</strong>: MCP Specificationへのリンクを更新し、OWASP MCP Top 10を追加

#### モジュール11 - MCPサーバー実践ラボ
- <strong>仕様の参照</strong>: MCP Specificationへのリンクを2025-11-25バージョンに更新
- <strong>セキュリティリソース</strong>: 公式リソースにOWASP MCP Top 10を追加

## 2025年12月18日

### セキュリティドキュメントの更新 - MCP Specification 2025-11-25

#### MCP Security Best Practices (02-Security/mcp-best-practices.md) - 仕様バージョンの更新
- <strong>プロトコルバージョンの更新</strong>: 最新のMCP Specification 2025-11-25を参照するよう更新 (2025年11月25日リリース)
  - すべての仕様バージョン参照を2025-06-18から2025-11-25に更新
  - ドキュメントの日付参照を2025年8月18日から2025年12月18日に更新
  - すべての仕様URLが現行のドキュメントを指していることを確認
- <strong>コンテンツの検証</strong>: 最新の標準に照らしてセキュリティのベストプラクティスを包括的に検証
  - **Microsoftのセキュリティソリューション**: Prompt Shieldsの最新の用語とリンクを確認 (以前は「脱獄リスクの検出」)、Azure Content Safety、Microsoft Entra ID、Azure Key Vault
  - **OAuth 2.1のセキュリティ**: 最新のOAuthセキュリティのベストプラクティスとの整合性を確認
  - **OWASP標準**: OWASP Top 10 for LLMsへの参照が最新であることを検証
  - **Azureサービス**: すべてのMicrosoft Azureドキュメントへのリンクとベストプラクティスを確認
- <strong>標準との整合性</strong>: 参照されているすべてのセキュリティ標準が最新であることを確認
  - NIST AI Risk Management Framework
  - ISO 27001:2022
  - OAuth 2.1 Security Best Practices
  - Azureのセキュリティおよびコンプライアンスのフレームワーク
- <strong>実装リソース</strong>: すべての実装ガイドへのリンクとリソースを検証
  - Azure API Managementの認証パターン
  - Microsoft Entra IDの統合ガイド
  - Azure Key Vaultによるシークレット管理
  - DevSecOpsのパイプラインと監視ソリューション

### ドキュメントの品質保証
- <strong>仕様への準拠</strong>: MCPの必須セキュリティ要件がすべて (必須/禁止) 最新の仕様に整合していることを確認
- <strong>リソースの最新性</strong>: Microsoftのドキュメント、セキュリティ標準、実装ガイドへの外部リンクがすべて有効であることを確認
- <strong>ベストプラクティスの網羅性</strong>: 認証、認可、AI固有の脅威、サプライチェーンセキュリティ、エンタープライズパターンを包括的に網羅していることを確認

## 2025年10月6日

### 「はじめに」セクションの拡充 – 高度なサーバー利用とシンプルな認証

#### 高度なサーバー利用 (03-GettingStarted/10-advanced)
- <strong>新しい章を追加</strong>: 通常のサーバーアーキテクチャと低レベルのサーバーアーキテクチャの両方を扱う、MCPサーバーの高度な利用に関する包括的なガイドを導入。
  - <strong>通常のサーバーと低レベルのサーバー</strong>: 両方のアプローチについて、PythonとTypeScriptによる詳細な比較とコード例を掲載。
  - <strong>ハンドラーベースの設計</strong>: ハンドラーベースのツール管理の説明/リソース/スケーラブルで柔軟なサーバー実装のためのプロンプト管理。
  - <strong>実践的なパターン</strong>: 高度な機能やアーキテクチャで低レベルのサーバーパターンが役立つ実際のシナリオ。

#### シンプルな認証 (03-GettingStarted/11-simple-auth)
- <strong>新しい章を追加</strong>: MCPサーバーにシンプルな認証を実装するための手順を段階的に解説。
  - <strong>認証の概念</strong>: 認証と認可の違い、および資格情報の取り扱いを明確に説明。
  - <strong>基本的な認証の実装</strong>: Pythonでのミドルウェアベースの認証パターン (Starlette) およびTypeScriptでの (Express)のコードサンプル。
  - <strong>高度なセキュリティへの移行</strong>: シンプルな認証から始めてOAuth 2.1やRBACへ進むためのガイダンスを、高度なセキュリティモジュールへの参照とともに掲載。

これらの追加により、より堅牢で安全かつ柔軟なMCPサーバー実装を構築するための実践的な手引きが提供され、基礎概念と高度な本番環境向けパターンを結び付けます。

## 2025年9月29日

### MCPサーバーのデータベース統合ラボ - 包括的な実践学習パス

#### 11-MCPServerHandsOnLabs - データベース統合の完全な新カリキュラム
- **全13ラボの学習パス**: PostgreSQLデータベース統合を備えた本番環境対応のMCPサーバーを構築するための包括的な実践カリキュラムを追加
  - <strong>実世界の実装</strong>: エンタープライズレベルのパターンを示すZava Retailの分析ユースケース
  - <strong>体系的な学習ステップ</strong>:
    - **ラボ00-03：基礎** - はじめに、コアアーキテクチャ、セキュリティとマルチテナンシー、環境設定
    - **ラボ04-06：MCPサーバーの構築** - データベース設計とスキーマ、MCPサーバーの実装、ツール開発  
    - **ラボ07-09：高度な機能** - セマンティック検索の統合、テストとデバッグ、VS Codeとの統合
    - **ラボ10-12：本番環境とベストプラクティス** - デプロイ戦略、監視と可観測性、ベストプラクティスと最適化
  - <strong>エンタープライズ技術</strong>: FastMCPフレームワーク、pgvectorを使用したPostgreSQL、Azure OpenAIの埋め込み、Azure Container Apps、Application Insights
  - <strong>高度な機能</strong>: 行レベルセキュリティ (RLS)、セマンティック検索、マルチテナントのデータアクセス、ベクトル埋め込み、リアルタイム監視

#### 用語の標準化 - モジュールからラボへの変更
- <strong>包括的なドキュメント更新</strong>: 11-MCPServerHandsOnLabs内のすべてのREADMEファイルを体系的に更新し、「Module」ではなく「Lab」の用語を使用
  - <strong>セクション見出し</strong>: 全13ラボにわたり「What This Module Covers」を「What This Lab Covers」に更新
  - <strong>コンテンツの説明</strong>: ドキュメント全体で「This module provides...」を「This lab provides...」に変更
  - <strong>学習目標</strong>: 「By the end of this module...」を「By the end of this lab...」に更新 
  - <strong>ナビゲーションリンク</strong>: 相互参照とナビゲーションにある「Module XX:」をすべて「Lab XX:」に変更
  - <strong>完了状況の追跡</strong>: 「After completing this module...」を「After completing this lab...」に更新
  - <strong>技術的な参照を維持</strong>: 設定ファイル内のPythonモジュールへの参照を維持 (例： `"module": "mcp_server.main"`)

#### Study Guideの拡充 (study_guide.md)
- <strong>視覚的なカリキュラムマップ</strong>: ラボ構成を包括的に図示する、新しい「11. Database Integration Labs」セクションを追加
- <strong>リポジトリ構成</strong>: 詳細な11-MCPServerHandsOnLabsの説明とともに、メインセクションを10から11に更新
- <strong>学習パスのガイダンス</strong>: セクション00-11を網羅するようナビゲーションの説明を拡充
- <strong>技術の網羅</strong>: FastMCP、PostgreSQL、Azureサービスの統合に関する詳細を追加
- <strong>学習成果</strong>: 本番環境対応のサーバー開発、データベース統合パターン、エンタープライズセキュリティを重視

#### メインREADMEの構成を拡充
- <strong>ラボベースの用語</strong>: 11-MCPServerHandsOnLabsのメインREADME.mdを更新し、一貫して「Lab」の構成を使用
- <strong>学習パスの構成</strong>: 基礎概念から高度な実装を経て本番環境へのデプロイまで、明確な段階を設定
- <strong>実世界を重視</strong>: エンタープライズレベルのパターンと技術を用いた、実践的な学習を重視

### ドキュメントの品質と一貫性の改善
- <strong>実践学習の重視</strong>: ドキュメント全体で、実践的なラボベースのアプローチを強化
- <strong>エンタープライズパターンの重視</strong>: 本番環境対応の実装とエンタープライズセキュリティの考慮事項を強調
- <strong>技術の統合</strong>: 最新のAzureサービスとAI統合パターンを包括的に網羅
- <strong>学習の進行</strong>: 基礎概念から本番環境へのデプロイまで、明確で体系的な道筋

## 2025年9月26日

### ケーススタディの拡充 - GitHub MCP Registryの統合

#### ケーススタディ (09-CaseStudy/) - エコシステム開発を重視
- **README.md**: GitHub MCP Registryに関する包括的なケーススタディを大幅に拡充
  - **GitHub MCP Registryのケーススタディ**: 2025年9月のGitHub MCP Registry公開を検証する、新たな包括的ケーススタディ
    - <strong>課題分析</strong>: 断片化したMCPサーバーの発見とデプロイに関する課題を詳細に検証
    - <strong>ソリューションアーキテクチャ</strong>: ワンクリックでVS Codeにインストールできる、GitHubの一元化されたレジストリアプローチ
    - <strong>ビジネスへの影響</strong>: 開発者のオンボーディングと生産性における測定可能な改善
    - <strong>戦略的価値</strong>: モジュール式のエージェントデプロイとツール間の相互運用性を重視
    - <strong>エコシステム開発</strong>: エージェント型統合の基盤プラットフォームとして位置付け
  - <strong>ケーススタディの構成を拡充</strong>: 7つすべてのケーススタディを更新し、書式を統一して説明を充実
    - Azure AI Travel Agents：マルチエージェントオーケストレーションを重視
    - Azure DevOps Integration：ワークフロー自動化を重視
    - Real-Time Documentation Retrieval：Pythonコンソールクライアントの実装
    - Interactive Study Plan Generator：Chainlitによる対話型Webアプリ
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - <strong>包括的な結論</strong>: 複数のMCP実装領域にまたがる7つのケーススタディを取り上げた結論セクションに改稿
    - エンタープライズ統合、マルチエージェントオーケストレーション、開発者の生産性
    - エコシステム開発、教育アプリケーションの分類
    - アーキテクチャパターン、実装戦略、ベストプラクティスに関する知見を強化
    - 成熟し、本番環境で利用可能なプロトコルとしてのMCPを重視

#### 学習ガイドの更新 (study_guide.md)
- <strong>カリキュラムのビジュアルマップ</strong>: ケーススタディのセクションにGitHub MCP Registryを追加するようマインドマップを更新
- <strong>ケーススタディの説明</strong>: 一般的な説明から、7つの包括的なケーススタディの詳細な内訳に拡充
- <strong>リポジトリ構成</strong>: 具体的な実装の詳細を含む包括的なケーススタディを反映するよう、セクション10を更新
- <strong>変更履歴への統合</strong>: GitHub MCP Registryの追加とケーススタディの拡充を記録する、2025年9月26日の項目を追加
- <strong>日付の更新</strong>: 最新の改訂を反映するようフッターのタイムスタンプを更新 (2025年9月26日)

### ドキュメント品質の改善
- <strong>一貫性の向上</strong>: 7つすべての例で、ケーススタディの書式と構成を標準化
- <strong>包括的な網羅</strong>: ケーススタディで、エンタープライズ、開発者の生産性、エコシステム開発のシナリオを網羅
- <strong>戦略的な位置付け</strong>: エージェント型システムの展開を支える基盤プラットフォームとしてのMCPに焦点を強化
- <strong>リソースの統合</strong>: GitHub MCP Registryへのリンクを追加リソースに含めるよう更新

## 2025年9月15日

### 高度なトピックの拡充 - カスタムトランスポートとコンテキストエンジニアリング

#### MCPカスタムトランスポート (05-AdvancedTopics/mcp-transport/) - 新しい高度な実装ガイド
- **README.md**: カスタムMCPトランスポート機構の完全な実装ガイド
  - **Azure Event Gridトランスポート**: 包括的なサーバーレスのイベント駆動型トランスポート実装
    - C#、Azure Functions統合を含むTypeScriptおよびPythonの例
    - スケーラブルなMCPソリューションのためのイベント駆動型アーキテクチャパターン
    - Webhookレシーバーとプッシュベースのメッセージ処理
  - **Azure Event Hubsトランスポート**: 高スループットのストリーミングトランスポート実装
    - 低レイテンシーのシナリオに対応するリアルタイムストリーミング機能
    - パーティショニング戦略とチェックポイント管理
    - メッセージのバッチ処理とパフォーマンス最適化
  - <strong>エンタープライズ統合パターン</strong>: 本番環境に対応したアーキテクチャの例
    - 複数のAzure Functionsにまたがる分散MCP処理
    - 複数のトランスポートタイプを組み合わせたハイブリッドトランスポートアーキテクチャ
    - メッセージの永続性、信頼性、エラー処理の戦略
  - <strong>セキュリティと監視</strong>: Azure Key Vaultの統合と可観測性のパターン
    - マネージドID認証と最小権限アクセス
    - Application Insightsのテレメトリとパフォーマンス監視
    - サーキットブレーカーと耐障害性のパターン
  - <strong>テストフレームワーク</strong>: カスタムトランスポートの包括的なテスト戦略
    - テストダブルとモックフレームワークを使用した単体テスト
    - Azure Test Containersを使用した統合テスト
    - パフォーマンスおよび負荷テストに関する考慮事項

#### コンテキストエンジニアリング (05-AdvancedTopics/mcp-contextengineering/) - 新興のAI分野
- **README.md**: 新興分野としてのコンテキストエンジニアリングを包括的に解説
  - <strong>基本原則</strong>: 完全なコンテキスト共有、アクション決定の認識、コンテキストウィンドウ管理
  - **MCPプロトコルとの整合**: MCPの設計がコンテキストエンジニアリングの課題にどう対応するか
    - コンテキストウィンドウの制約と段階的な読み込み戦略
    - 関連性の判定と動的なコンテキスト取得
    - マルチモーダルなコンテキスト処理とセキュリティに関する考慮事項
  - <strong>実装アプローチ</strong>: シングルスレッドとマルチエージェントのアーキテクチャ
    - コンテキストの分割と優先順位付けの手法
    - 段階的なコンテキスト読み込みと圧縮の戦略
    - 階層化されたコンテキストアプローチと検索の最適化
  - <strong>測定フレームワーク</strong>: コンテキストの有効性を評価する新たな指標
    - 入力効率、パフォーマンス、品質、ユーザーエクスペリエンスに関する考慮事項
    - コンテキスト最適化の実験的アプローチ
    - 障害分析と改善手法

#### カリキュラムのナビゲーション更新 (README.md)
- <strong>モジュール構成の強化</strong>: 新しい高度なトピックを含めるようカリキュラム表を更新
  - コンテキストエンジニアリングを追加 (5.14) とカスタムトランスポートの (5.15) 項目
  - すべてのモジュールで書式とナビゲーションリンクを統一
  - 現在のコンテンツ範囲を反映するよう説明を更新

### ディレクトリ構成の改善
- <strong>命名規則の標準化</strong>: 他の高度なトピックのフォルダーと一貫性を持たせるため、「mcp transport」を「mcp-transport」に変更
- <strong>コンテンツの整理</strong>: 05-AdvancedTopics内のすべてのフォルダーで一貫した命名パターンを採用 (mcp-[topic])

### ドキュメント品質の向上
- **MCP仕様との整合**: 新しいすべてのコンテンツで、現行のMCP Specification 2025-06-18を参照
- <strong>複数言語の例</strong>: C#、TypeScript、Pythonの包括的なコード例
- <strong>エンタープライズへの重点</strong>: 全編を通して、本番環境に対応したパターンとAzureクラウド統合を採用
- <strong>ビジュアルドキュメント</strong>: アーキテクチャとフローの可視化にMermaid図を使用

## 2025年8月18日

### ドキュメントの包括的な更新 - MCP 2025-06-18標準

#### MCPセキュリティのベストプラクティス (02-Security/) - 全面的な刷新
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: MCP Specification 2025-06-18に準拠して全面改稿
  - <strong>必須要件</strong>: 明示的なMUST要件を追加/公式仕様のMUST NOT要件を、明確な視覚的表示とともに追加
  - **12の主要なセキュリティプラクティス**: 15項目のリストから、包括的なセキュリティ領域に再構成
    - 外部IDプロバイダー統合によるトークンセキュリティと認証
    - 暗号要件を伴うセッション管理とトランスポートセキュリティ
    - Microsoft Prompt Shieldsを統合したAI固有の脅威対策
    - 最小権限の原則に基づくアクセス制御と権限管理
    - Azure Content Safetyを統合したコンテンツの安全性と監視
    - 包括的なコンポーネント検証によるサプライチェーンセキュリティ
    - PKCEの実装によるOAuthセキュリティとConfused Deputyの防止
    - 自動化機能を備えたインシデント対応と復旧
    - 規制要件との整合を図るコンプライアンスとガバナンス
    - ゼロトラストアーキテクチャによる高度なセキュリティ制御
    - 包括的なソリューションによるMicrosoftセキュリティエコシステムとの統合
    - 適応型プラクティスによる継続的なセキュリティの進化
  - **Microsoftセキュリティソリューション**: Prompt Shields、Azure Content Safety、Entra ID、GitHub Advanced Securityに関する統合ガイダンスを強化
  - <strong>実装リソース</strong>: 公式MCPドキュメント、Microsoftセキュリティソリューション、セキュリティ標準、実装ガイド別に包括的なリソースリンクを分類

#### 高度なセキュリティ制御 (02-Security/) - エンタープライズ実装
- **MCP-SECURITY-CONTROLS-2025.md**: エンタープライズグレードのセキュリティフレームワークで全面的に刷新
  - **包括的な9つのセキュリティ領域**: 基本的な制御から詳細なエンタープライズフレームワークへ拡充
    - Microsoft Entra ID統合による高度な認証と認可
    - 包括的な検証を備えたトークンセキュリティとトークンパススルー対策
    - ハイジャック防止を含むセッションセキュリティ制御
    - プロンプトインジェクションとツールポイズニングを防止するAI固有のセキュリティ制御
    - OAuthプロキシセキュリティによるConfused Deputy攻撃の防止
    - サンドボックス化と分離によるツール実行セキュリティ
    - 依存関係の検証を含むサプライチェーンセキュリティ制御
    - SIEM統合による監視と検出の制御
    - 自動化機能を備えたインシデント対応と復旧
  - <strong>実装例</strong>: 詳細なYAML設定ブロックとコード例を追加
  - **Microsoftソリューションとの統合**: Azureセキュリティサービス、GitHub Advanced Security、エンタープライズID管理を包括的に網羅

#### 高度なトピックのセキュリティ (05-AdvancedTopics/mcp-security/) - 本番環境に対応した実装
- **README.md**: エンタープライズセキュリティの実装に向けて全面改稿
  - <strong>現行仕様との整合</strong>: 必須のセキュリティ要件を含むMCP Specification 2025-06-18に更新
  - <strong>認証の強化</strong>: 包括的な.NETおよびJava Spring Securityの例を含むMicrosoft Entra ID統合
  - **AIセキュリティの統合**: 詳細なPythonの例を含むMicrosoft Prompt ShieldsおよびAzure Content Safetyの実装
  - <strong>高度な脅威の緩和</strong>: 以下の包括的な実装例
    - PKCEとユーザー同意の検証によるConfused Deputy攻撃の防止
    - オーディエンス検証と安全なトークン管理によるトークンパススルーの防止
    - 暗号学的バインディングと行動分析によるセッションハイジャックの防止
  - <strong>エンタープライズセキュリティの統合</strong>: Azure Application Insightsによる監視、脅威検出パイプライン、サプライチェーンセキュリティ
  - <strong>実装チェックリスト</strong>: 必須と推奨のセキュリティ制御を明確に区別し、Microsoftセキュリティエコシステムの利点を提示

### ドキュメント品質と標準との整合
- <strong>仕様への参照</strong>: すべての参照を現行のMCP Specification 2025-06-18に更新
- **Microsoftセキュリティエコシステム**: すべてのセキュリティドキュメントで統合ガイダンスを強化
- <strong>実践的な実装</strong>: エンタープライズパターンを取り入れた.NET、Java、Pythonの詳細なコード例を追加
- <strong>リソースの整理</strong>: 公式ドキュメント、セキュリティ標準、実装ガイドを包括的に分類
- <strong>視覚的な表示</strong>: 必須要件と推奨プラクティスを明確に表示


#### 主要概念 (01-CoreConcepts/) - 全面的な刷新
- <strong>プロトコルバージョンの更新</strong>: 日付ベースのバージョン管理を採用した現行のMCP Specification 2025-06-18を参照するよう更新 (YYYY-MM-DD形式)
- <strong>アーキテクチャの改良</strong>: 現行のMCPアーキテクチャパターンを反映するよう、ホスト、クライアント、サーバーの説明を強化
  - ホストを、複数のMCPクライアント接続を調整するAIアプリケーションとして明確に定義
  - クライアントを、サーバーと1対1の関係を維持するプロトコルコネクターとして説明
  - ローカルとリモートのデプロイシナリオを含め、サーバーの説明を拡充
- <strong>プリミティブの再構成</strong>: サーバーとクライアントのプリミティブを全面的に見直し
  - サーバープリミティブ: リソース (データソース)、プロンプト (テンプレート)、ツール (実行可能な関数) について、詳細な説明と例を追加
  - クライアントプリミティブ: サンプリング (LLMの補完)、エリシテーション (ユーザー入力)、ロギング (デバッグ/監視)
  - 現行の発見 (`*/list`)、取得 (`*/get`)、実行 (`*/call`) メソッドパターンに基づいて更新
- <strong>プロトコルアーキテクチャ</strong>: 2層アーキテクチャモデルを導入
  - データ層: ライフサイクル管理とプリミティブを備えたJSON-RPC 2.0基盤
  - トランスポート層: STDIO (ローカル) およびSSEを使用するStreamable HTTP (リモート) トランスポート機構
- <strong>セキュリティフレームワーク</strong>: 明示的なユーザー同意、データプライバシー保護、ツール実行の安全性、トランスポート層セキュリティを含む包括的なセキュリティ原則
- <strong>通信パターン</strong>: 初期化、発見、実行、通知のフローを示すようプロトコルメッセージを更新
- <strong>コード例</strong>: 複数言語の例を刷新 (.NET、Java、Python、JavaScript) 現行のMCP SDKパターンを反映

#### セキュリティ (02-Security/) - 包括的なセキュリティ刷新  
- <strong>標準との整合</strong>: MCP Specification 2025-06-18のセキュリティ要件に完全準拠
- <strong>認証の進化</strong>: カスタムOAuthサーバーから外部IDプロバイダーへの委任に至る変遷を文書化 (Microsoft Entra ID)
- **AI固有の脅威分析**: 最新のAI攻撃ベクトルの網羅を強化
  - 実例を含む詳細なプロンプトインジェクション攻撃シナリオ
  - ツールポイズニングの仕組みと「rug pull」攻撃パターン
  - コンテキストウィンドウの汚染とモデル混乱攻撃
- **Microsoft AIセキュリティソリューション**: Microsoftセキュリティエコシステムを包括的に網羅
  - 高度な検出、スポットライト、区切り文字の手法を用いたAI Prompt Shields
  - Azure Content Safetyの統合パターン
  - サプライチェーン保護のためのGitHub Advanced Security
- <strong>高度な脅威の緩和</strong>: 以下に関する詳細なセキュリティ制御
  - MCP固有の攻撃シナリオと暗号学的なセッションID要件を含むセッションハイジャック
  - 明示的な同意要件を伴う、MCPプロキシシナリオにおけるConfused Deputy問題
  - 必須の検証制御を伴うトークンパススルーの脆弱性
- <strong>サプライチェーンセキュリティ</strong>: 基盤モデル、埋め込みサービス、コンテキストプロバイダー、サードパーティAPIを含め、AIサプライチェーンの対象範囲を拡大
- <strong>基盤セキュリティ</strong>: ゼロトラストアーキテクチャやMicrosoftセキュリティエコシステムを含むエンタープライズセキュリティパターンとの統合を強化
- <strong>リソースの整理</strong>: リソースリンクを種類別に包括的に分類 (公式ドキュメント、標準、調査、Microsoftソリューション、実装ガイド)

### ドキュメント品質の改善
- <strong>体系的な学習目標</strong>: 具体的で実行可能な成果を含むよう学習目標を強化 
- <strong>相互参照</strong>: 関連するセキュリティと主要概念のトピック間にリンクを追加
- <strong>最新情報</strong>: すべての日付と仕様へのリンクを現行の標準に更新
- <strong>実装ガイダンス</strong>: 両セクション全体に具体的で実行可能な実装ガイドラインを追加

## 2025年7月16日

### READMEとナビゲーションの改善
- README.mdのカリキュラムナビゲーションを全面的に再設計
- 置き換え `<details>` よりアクセスしやすい表形式のレイアウトにタグを変更
- 新しい「alternative_layouts」フォルダーに代替レイアウトの選択肢を作成
- カード形式、タブ形式、アコーディオン形式のナビゲーション例を追加
- リポジトリ構成セクションを更新し、最新のファイルをすべて掲載
- 明確な推奨事項を加えて「このカリキュラムの使い方」セクションを強化
- MCP仕様へのリンクを正しいURLに更新
- コンテキストエンジニアリングのセクションを追加 (5.14) カリキュラム構成に

### 学習ガイドの更新
- 現在のリポジトリ構成に合わせて学習ガイドを全面改訂
- MCPクライアントとツール、および人気のMCPサーバーの新しいセクションを追加
- すべてのトピックを正確に反映するようカリキュラムのビジュアルマップを更新
- すべての専門領域を網羅するよう高度なトピックの説明を強化
- 実際の例を反映するようケーススタディのセクションを更新
- 包括的な変更履歴を追加

### コミュニティからの貢献 (06-CommunityContributions/)
- 画像生成用MCPサーバーに関する詳細情報を追加
- VSCodeでClaudeを使用する方法に関する包括的なセクションを追加
- Clineターミナルクライアントのセットアップと使用手順を追加
- 人気のクライアントオプションをすべて含めるようMCPクライアントのセクションを更新
- より正確なコードサンプルで貢献例を強化

### 高度なトピック (05-AdvancedTopics/)
- 一貫した命名規則で、すべての専門トピックフォルダーを整理
- コンテキストエンジニアリングの資料と例を追加
- Foundryエージェント統合のドキュメントを追加
- Entra IDセキュリティ統合のドキュメントを強化

## 2025年6月11日

### 初回作成
- MCP for Beginnersカリキュラムの初版をリリース
- 全10の主要セクションの基本構成を作成
- ナビゲーション用のカリキュラムビジュアルマップを実装
- 複数のプログラミング言語による初期サンプルプロジェクトを追加

### はじめに (03-GettingStarted/)
- 最初のサーバー実装例を作成
- クライアント開発ガイドを追加
- LLMクライアントの統合手順を追加
- VS Codeとの統合に関するドキュメントを追加
- Server-Sent Eventsを実装 (SSE) サーバーの例

### コアコンセプト (01-CoreConcepts/)
- クライアント・サーバーアーキテクチャの詳細な説明を追加
- 主要なプロトコルコンポーネントに関するドキュメントを作成
- MCPのメッセージングパターンを文書化

## 2025年5月23日

### リポジトリ構成
- 基本的なフォルダー構成でリポジトリを初期化
- 各主要セクションのREADMEファイルを作成
- 翻訳インフラを整備
- 画像素材と図を追加

### ドキュメント
- カリキュラムの概要を記載した初期のREADME.mdを作成
- 追加 CODE_OF_CONDUCT.mdおよびSECURITY.md
- ヘルプを得るためのガイドを記載したSUPPORT.mdを作成
- 学習ガイドの初期構成を作成

## 2025年4月15日

### 計画とフレームワーク
- MCP for Beginnersカリキュラムの初期計画を策定
- 学習目標と対象読者を定義
- カリキュラムの全10セクションの構成を概説
- 例とケーススタディの概念的な枠組みを開発
- 主要な概念の初期プロトタイプ例を作成

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->