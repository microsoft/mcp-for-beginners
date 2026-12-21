# 変更履歴：MCP初心者向けカリキュラム

このドキュメントは、Model Context Protocol (（MCP）) 初心者向けカリキュラムに加えられた重要な変更を記録したものです。変更は新しいものから順に記載しています (（新しい変更が先）).

## 2026年12月10日

### ツール、モデルの例、依存関係を更新

- 任意の [ローカルコード検索演習を追加](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  使い捨てリポジトリとPythonのstdioクライアントおよびサーバーを使用します。演習では
  プロセス権限、ローカルキャッシュ、モデルデータの露出について説明します。
- Inspectorの最新の説明と実行可能なコマンドを、パッチ適用済みの
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  に更新しました。それ以前の2.17.0リリースは、次の影響を受けています
  [上流のセキュリティ勧告](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  過去の検証記録には、検証時に使用したバージョンがそのまま記載されています。
- Foundry Toolboxの設定と
  の [直接生成のレッスン](./05-AdvancedTopics/mcp-sampling/README.md)
  にある非推奨モデルの例を、以下に置き換えました `gpt-5.6-sol`。生成サンプルではResponses APIのreasoning effortを使用し、
  出力トークンの上限について説明します。
- 該当するサンプルのOpenAI、httpx2、Azure Identityの依存関係を更新しました。
  モジュール10ではロックファイルの整合性を確認し、CIで `uv` 固定バージョンの
  ハッシュ検証付き `pip` インストールを検証するようになりました。
- モジュール11の `httpx2` を `2.17.1`に固定しました。ドキュメントに記載された
  Python 3.13ランタイムと互換性があり、非同期Azure Identityに必要な `aiohttp`も追加しました。
- 次の不具合を修正しました： [C# クライアントのレッスンにある](./03-GettingStarted/02-client/README.md)
  公式のプロンプトおよびリソースの例へのリンク。

## 2026年12月5日

### 一般公開に向けた指摘事項に対応

- 不変の `cross-spawn` 上書きを、上流の7.1.1リリースの
  コミットに更新し、影響を受けるnpmロックファイルを更新して、
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  に対応しました。これは新たに公開された勧告に対する、以前の7.1.0による緩和策に代わるものです。
  日付付きの移行記録は変更していません。
- プロバイダーのリクエストを転送する前に、承認されていないbaggageプロパティを削除し、
  ローカルトークンの両方の
  エンドポイントで複数のクライアント認証方式を拒否するようにしました。PythonとTypeScriptの回帰テストで修正を確認します。
- Microsoftのセキュリティ報告テンプレートを更新し、ローカルの
  環境のバリエーション、ネストされたビルド出力、pytestキャッシュを無視するようにしました。一方で
  環境テンプレートは維持しています。
- 生成されたMCP Appsのファイル3つをソース管理から削除しました。サンプルの
  手順では起動前にUIバンドルをビルドするようになりました。クリーンビルドと
  SDKを使ったリソーステストで、必要な出力を再生成します。
- 最新の適合性サマリーを修正し、READMEのサンプルCIの
  証跡を最新の37/37回目のmainブランチ実行に更新し、壊れていたWatchとStarのバッジのリンク先を2つ修正しました。
  以前の日付付き監査結果は変更していません。

### クライアント／/サーバー適合性ゲートを完成

- 上流の必須クライアントシナリオ32件すべてを実行する、ループバック専用のPython SDKドライバーを追加しました。失敗のベースラインは設けず、各シナリオの通信記録を保持します。
  シナリオごとの通信記録を保持します。
- メタデータ不足の正確なチェックで失敗しなければならない、ネガティブテスト用クライアントを追加しました。
  ランナーテストでは、証跡の欠落、予期しない成功、無関係な失敗を拒否します。
- 正規のPythonゲートウェイでサブスクリプション応答がバッファリングされる問題を修正し、
  レプリカ識別メタデータを追加しました。4つのチェックに合格し、ベースラインは
  34件から30件に減りました。残るギャップは明示されており、適合性が完全であるとは主張していません。
- その後、ループバックOriginの修正でベースラインは29件に減り、
  各項目に `not implemented in lesson scope`のラベルが付きました。別の参照
  フィクスチャは必須サーバーシナリオ37/37件にベースラインなしで合格します。この
  結果は、basketのレッスンサンプルの適合性を証明するものではありません。
- 次を更新しました： [ゲートのドキュメント](./.github/conformance/README.md)、
  テストレッスン、機能マトリックス、実装レポート。これは以前のサーバー専用ゲートの主張に代わるものです。
  過去の結果はGitの履歴に残っています。

### 日付付きのリモート相互運用性の証跡を保持

- 次を追加しました： [Microsoft Learnでの通信観測](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  7月の探索プローブが拒否された記録と、それとは別に、旧方式で接続して2025-06-18をネゴシエートし、ツールを列挙した明示的な記録。ツール呼び出しや認証情報はありません。
  ツール呼び出しや認証情報はありません。
- オプトイン方式のオブザーバーと、サイレントダウングレードを拒否し、
  認可エラーを区別し、旧方式のカタログを7月の証跡として
  説明できないことを確認するオフラインテスト5件を追加しました。キャプチャが変更された場合、サンプルCIでも再実行します。
- Foundryのホスト型エンドポイントに関する注意事項と12月3日の観測記録を残しつつ、機能マトリックスと実装レポートを更新しました。
  Foundryのホスト型エンドポイントに関する注意事項と12月3日の観測記録を維持しました。

## 2026年12月4日

### 意思決定ブリーフの本番環境向けの不足事項に対応

- ローカルフィクスチャとネガティブテストを備えた実習ラボを追加しました：
  - [Durable Tasks](./05-AdvancedTopics/mcp-tasks/README.md)：オプトイン方式、
    永続化されたハンドル、 `tasks/update` 入力、キャンセルの意図、および
    異なる呼び出し元は拒否されます。
  - [ゲートウェイポリシー](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    ルーティングと `Mcp-Param-*` 本文と照合するヘッダー、スコープのステップアップ、
    W3Cトレースコンテキスト。
  - [エンタープライズ認証の選択科目](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    ユーザー委任、クライアント認証情報、EMA ID-JAG交換を扱い、
    3種類の異なるオーディエンスを使用します。
  - [Discoverは信頼を意味しない](./06-CommunityContributions/discover-vs-trust/README.md):
    ローカルの `server.json` 検証、段階を明示したBeta拡張機能、および
    信頼できるスキルと変更されたスキルを比較するSkillsの選択科目。
  - [11月のピアから移行](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    移行前後のトレース、サイレントダウングレード時の失敗、言語ごとの移行カードを用意しました。
    Python、TypeScript、C#、Rust、Javaの各ソリューションで、同じ固定済みのピアをそれぞれのSDKで実行し、権限エラー時に古いリビジョンが選択されないことを確認します。
    権限エラー時に古いリビジョンが選択されないことを、それぞれのSDKで確認します。
    権限エラーによって古いリビジョンが選択されることはありません。
  - [実際のレプリカ2つ](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    と [ツール設計](./08-BestPractices/tool-design/README.md).
- 既存のレッスンを拡張しました：
  - 3.18にURLモードの同意フローを追加しました。
  - 3.19にアプリケーションレベルの重複排除と通信レコーダーを追加しました。
  - 5.4では明示的な引数、リソースURI、認可を中心に扱うようになりました。
  - 5.6のタイトルを「モデルを直接呼び出す」に変更しました。
  - 3.2と3.13のライフサイクルに関する文から、最初のリクエストが常に
    特定のものであるという主張を削除しました。
- ステートレスなコアのレッスンをJavaとRustに、複数回のラウンドトリップのレッスンをJavaに移植しました。5つの言語すべてで、サンプルCIにおいて共通の通信記録を再生します。
  サンプルCIでは5つの言語すべてで、共通の通信記録を再生します。
  5つの言語すべてで、共通の通信記録を再生します。
- TypeScript SDK 2.4.0の `serveStdio` は、最初の新しい形式のリクエストの後、プロトコルバージョンの確認を停止することがわかりました。
  TypeScriptのステートレスなコアサンプルでは、リクエストごとにラベル付きのチェックを追加し、
  を返すようにしました。 `-32022`を返し、
  [TypeScriptの移行カード](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  でその理由を説明します。
- Cの# サンプルとテストで使用する `ModelContextProtocol` バージョンを2.4.0から2.4.1に更新しました。
- 上流の適合性ワークフローを追加し、次のバージョンに固定しました：
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`。レッスン3.17の
  サーバーを、既知の失敗の記録済みベースラインに対して実行し、フィクスチャ
  サーバーには必須シナリオすべてへの合格を要求します。また、意図的に不具合を入れた
  サーバーにはバージョンチェックでの失敗を要求します。
- 以下を更新しました： `AGENTS.md`00～12の対象範囲、日付付きSDKマトリックス、Inspector、パッケージの復元、適合性結果の区別。
  Inspector、パッケージの復元、適合性結果の区別。
- TypeScript版を追加しました：
  [キャッシュラボ](./04-PracticalImplementation/caching/typescript/README.md),
  、 [ゲートウェイポリシーラボ](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  、エンタープライズ認証の選択科目の
  [コアとなる契約](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  いずれもサンプルCIで実行されます。
- キャプチャしたトレースを追加しました： [リアルタイムストリーミング](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  および [信頼性のサイドカー](./08-BestPractices/reliability-sidecars/README.md):
  「後でもう一度尋ねる」「カタログが変更されたら知らせる」「このリクエストの進行状況を知らせる」を並べて示し、それぞれに失敗トレースを1つ用意しました。
  それぞれに失敗トレースを1つ用意しました。
- 次を追加しました： [機能マトリックス](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  各言語の項目について、証跡、または未検証の理由を明記しています。

### サブスクリプションとキャッシュのラボを追加

- 次を追加しました： [レッスン3.19](./03-GettingStarted/19-subscriptions/README.md) の
  Python版： `subscriptions/listen` リソースフィルター付きストリーム、
  確認済みのフィルターとサブスクリプションID、 `ResourceUpdated`,
  サーバーの正常終了時のキャッシュ破棄、見逃したイベントは再生されないため再取得して再度リッスンする処理。
  CIではSDKテスト8件を実行します。これには、予期しないトランスポートEOF、新しい接続、古いキャッシュの調整、復旧後の更新が含まれます。
  復旧後の更新が含まれます。
- 次を追加しました： [キャッシュラボ](./04-PracticalImplementation/caching/README.md) を
  モジュール4に追加しました： `ttlMs` と `cacheScope` ヒント、 `use`/`refresh`/`bypass` キャッシュ
  モード、古いカーソルの破棄、パーティション分割された共有ストア。プライベートキャッシュの
  パーティションにはユーザーIDだけでなく、検証済みの認証情報と有効な認可コンテキストも含めます。
  回帰テストでは、同じ対象に対するスコープの縮小、トークンのローテーション、ポリシーの変更、
  テナントの変更を確認します。
- Inspectorのメッセージログを修正しました (探索を先に行う例であり、
  必須のハンドシェイクではありません)。クライアントのレッスンにおける `ping` と探索に関する注記、
  セキュリティレッスンの `_meta` 要件とOAuth強化項目、さらに
  2026-07-28ガイドのサブスクリプション復旧の表現と拡張段階を修正しました。
  ベストプラクティスに、Tasks拡張機能の `task` 結果型が記載されるようになりました。

### 新しいゲートウェイでチャンク化リクエストを転送

- レッスン3.17のTypeScriptゲートウェイが有効なチャンク化
  リクエストに対してHTTP 500を返す問題を修正しました。本文をバッファリングして転送する前に、受信したtransfer-encodingヘッダーを削除します。
  言語ごとのゲートウェイを通して、テストレコーダーを介さずにチャンク化リクエストを直接送信する、レプリカ間テストを追加しました。
  レプリカ間テストでは、テストレコーダーを介しません。

### 新しいサンプルでプロセス起動依存関係にパッチを適用

- 新しいTypeScriptサンプル2つの推移的な `cross-spawn` 依存関係を、
  既存サンプルと同じく、検証済みの上流7.1.0リリースコミットに固定しました。
  これにより、次の問題を修正します： [Windowsのバッチファイルを介したコマンドインジェクション](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  および [Windowsの引数インジェクション](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  MCP SDKのバージョン固定は変更していません。

### 複数回のラウンドトリップを伴うelicitationサンプルを追加

- 次を追加しました： [レッスン3.18](./03-GettingStarted/18-multi-round-trip/README.md) の
  Python、TypeScript、C版：#明示的なユーザー判断を伴う、機密性のないスタイル選択、保護された状態、再試行ごとに新しいID、状態の正確なエコー。
  状態の正確なエコー。
- 機能、受諾、/拒否、/キャンセル、不正な入力、改ざん、期限切れ、
  呼び出し元と/引数のバインド、および実際のSDKサーバーとクライアントを使ったリプレイのチェックを追加しました。
  プレビューは読み取り専用です。状態の保護は単回使用を強制するものではありません。
- 新しいelicitationレッスンと明示的なコンテキストのレッスンを、次からリンクしました：
  [Samplingの置き換えに関する注記](./03-GettingStarted/14-sampling/README.md).
  生成方法の置き換えとしては、プロバイダーを直接使う例を引き続き推奨します。

### 最新のステートレスサンプルを追加

- 次を追加しました： [レッスン3.17](./03-GettingStarted/17-stateless-core/README.md) のPython版、
  TypeScript版、C版：#実際の探索、リクエストごとに独立したメタデータ、明示的に呼び出し元に紐づけられたbasketハンドル、許可リストに登録されたドキュメント、ラウンドロビンゲートウェイの背後にある2つのSDKリスナー。
  ラウンドロビンゲートウェイの背後にある2つのSDKリスナー。
  ラウンドロビンゲートウェイの背後にある2つのSDKリスナー。
- レプリカ間の継続、所有権、ヘッダーの整合性、バージョンエラー、プライベートキャッシュヒントについて、通信とSDKクライアントのテストを追加しました。
  この例では、ループバック用の学習目的のIDとプロセス内の共有ストレージを使います。本番用の
  認証や分散永続化は使用しません。
  認証や分散永続化は使用しません。

### 脆弱なdotenv依存関係にパッチを適用

- Pythonのモデルクライアントとスコープ付き認証のソリューションを
  `python-dotenv==1.2.1` から `1.2.2`に更新しました。これは
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  の最初の修正済みリリースです。この勧告は、書き換え時にシンボリックリンクをたどることに関するものですが、これらの `.env` サンプルは、影響を受ける書き込みAPIを呼び出すのではなく、
  環境ファイルを読み込みます。
- 他の2件のdotenvアラートは、削除レイヤーで削除されたレッスン3.14のマニフェストを参照していました。GitHubでは、削除後に
  アラート1602と/1603が修正済みとして報告されました。
  手動で却下したものではありません。

### 無効な単独MCPサンプルを削除

- 孤立したRustクライアントの一覧を削除しました。旧式のライフサイクルと存在しない
  兄弟パスは、実行可能な
  [最新のRustクライアントに置き換えられています。](./03-GettingStarted/02-client/solution/rust/README.md).
- レッスン3.14の単独Samplingコード、製品への割り当て、重複するプロバイダー直接利用の比較を削除しました。
  MRTR内であってもSamplingは引き続き非推奨です。
  MRTR内でも非推奨です。 [この置き換え](./03-GettingStarted/14-sampling/README.md)
  は、プロバイダーを直接利用するクライアント、直接生成、最新のelicitationへのリンクです。
- ナビゲーションとサンプルスイートの構成を更新。継続性の完全性、
  有効期限、リクエスト/呼び出し元のバインディング、リプレイの検証は、引き続き
  elicitation専用のテストフィクスチャで行います。非推奨のSamplingペイロードは不要です。
- 維持したのは、 [変更点の解説](./01-CoreConcepts/mcp-2026-07-28.md),
  Module 05の明示的なコンテキストと直接生成に関する解説、および以下の履歴
  項目です。SDKのバージョン変更も、新しいカリキュラム用サンプルの追加もありません。
- 翻訳ファイルは編集していません。正確な削除内容、置き換えリンク、
  検証の制限、再生成元は
  [移行台帳](./working/mcp-2026-07-28-migration.md#removal-ledger).

### MCP 2026-07-28 サンプル移行監査

すべてのサンプルを [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
に照らして監査したところ、リポジトリはすでに対象SDKを使用していたため、移行は小規模です。
全件の一覧と結果は、
[作業用の/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **データベースラボサーバー (`11-MCPServerHandsOnLabs/solution`)** は、SDKの非推奨プロトコルログヘルパーを
  使用しなくなりました。レポートツールは、サニタイズした行数をPythonの
  モジュールを通じてstderrにログ出力します。Logging `logging` 機能は2026-07-28で非推奨となっているためです。ワイヤテストと英語のラボ
  テキストもこれに合わせて更新し、スイートは非推奨警告を
  エラーとして扱っても
  合格するようになりました。
- **TypeScript stdioサーバーの (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  パッケージの説明で、仕様を2025-11-25ではなく2026-07-28と記載しました。
  コードはすでに最新の `serveStdio` エントリポイントを使用していました。
- SDKのバージョン変更はありません。既存の固定バージョンはすでに現在の対象に一致しています。

## 2026年12月3日

この日付の項目は新しい順に記載しています。

### Microsoft Foundry Toolboxの対応 (フェーズ1～3)

2026年12月3日に、3つのPRを積み重ねてマージしました。
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (フェーズ1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (フェーズ2) 、および
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (フェーズ3),
はそれぞれ、ひとつ前の内容を基にしています。

- **Foundry Toolkit、Toolbox、MCPブリッジの違いを** レッスン3.7と
  レッスン5.13で解説しました。Foundry Toolkit、Foundry
  Toolbox、MCPブリッジの用語集項目を相互リンク付きで追加し、
  [用語集は](./00-Introduction/glossary.md) 45語になりました。 (#1335).
- **任意レッスン3.16「
  [Foundry Toolboxとは？](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  」を追加し、 <em>任意・クラウドが必要</em>. と表示しました。MCP InspectorとPythonクライアントを使ってToolboxのツールを一覧表示し、
  エンドポイントで呼び出しがブロックされないことを説明し、 `require_approval=always`
  クリーンアップ手順も含みます。オフライン
  テストは `03-GettingStarted/tests/python/test_toolbox.py`にあります。実際のToolboxに対するライブ実行は
  行っていません。 (#1336).
- **任意レッスン5.18「
  [Foundry Toolboxを使用したホステッドエージェント](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  」を追加し、 <em>任意・クラウドが必要</em>, と表示しました。サンプルはPythonと.NETのみです。
  呼び出し元は、承認が必要なツールを使う前にユーザーに確認し、回答できる人がいない場合は拒否します。
  このレッスンでは、バージョンの固定、ツール検索、ユーザーに代わってのサインインも扱い、
  Preview機能を明示し、
  クリーンアップ手順も含みます。オフラインの承認テストはCIで実行します。 (Pythonではpytest、
  .NETではスモークテストランナーを使用します。)実際のToolboxに対するライブ実行は行っていません。
  (#1337).
- **両方のレッスンを *任意・クラウドが必要*** としてルートREADME、
  学習ガイド、Module 03とModule 05のレッスン一覧に記載しました。各一覧には、レッスンでAzureの
  有料 (リソースが必要と記載しています。)サンプル検証レジストリ
  (`.github/samples.json`) にはレッスン3.16のPythonサンプルと
  レッスン5.18の.NETプロジェクトが含まれるようになり、Dependabotは
  `05-AdvancedTopics`.
- **メインブランチの検証:** は `main` コミット `8c13e61`時点で、
  [サンプル検証の実行は](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  31件すべてのジョブに合格しました。 (内訳は選択ジョブ1件とサンプルプロジェクトのジョブ30件です。)これらには、レッスン3.16を対象とするModule 03のPythonテストと、レッスン5.18の
  Pythonおよび.NETのジョブが含まれます。
  CodeQLの実行は
  [6言語すべての解析に合格しました。先行する2つのマージコミットに対するサンプル検証は、](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  新しいプッシュがあると実行中のワークフローがキャンセルされるため、キャンセルされました。サンプルテストはオフラインで実行され、ライブのToolbox、
  Azureリソース、デプロイ済みモデルは使用していません。
  このコースではToolboxとの互換性を
  テストしていません。
- MCPとのToolboxの互換性 `2026-07-28` は、この
  コースでテストされていません。追跡課題
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)は
  Toolboxチームと検証をフォローアップする旨を記して
  クローズされました。ここには互換性テストの結果は記録されていません。
- 英語ソースの変更には、新しい
  レッスンとサンプルのREADMEを含め、自動再翻訳が必要です。生成済みの翻訳と翻訳画像は
  編集していません。

### 初学者向け学習の道筋と現在の状況

PRでマージしました。 [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
から [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)まで、領域ごとに1つのPRです。大部分はドキュメントの変更ですが、4つのPRではコード、ノートブック、またはテストも
変更しました。
以下に記載します。 (初学者向けのクイックスタート、学習目標、5段階の).

- **学習の道筋、レベルと所要時間の目安、必要な基礎知識に焦点を当てるよう、ルートREADMEを** 再構成しました。
  メンテナー向けの状況説明は学習者向けの文章から移し、
  この変更履歴と
  修正レポートに記載しました。 [修正レポート](./REMEDIATION_REPORT.md).
- **42個の主要用語を収録した用語集を追加し、** を更新しました。
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) 学習ガイド
  に学習パスを追加し、 [その中に](./study_guide.md) 短期集中ルート
  も設けました。 (00、01、03.01、03.02、03.13、続いて02) 所要時間の目安も記載しました。
- **全13モジュールを初学者向けに改訂し、 (00-12)** 目標をより明確にしました。
  前提条件と次のステップも明示しました。各モジュールのPRには、変更した英語の
  ソースが記載されています。
- **レッスンと併せてコードとテストを変更:**
  - LLMクライアントのソリューションでは、モデルが提案するツール呼び出しに承認が必要になりました（5言語すべて）。MCP Appsのレッスンではコントロールに
    ラベルを付けました。
    (#1332).
  - シンプル認証のTypeScriptソリューションでは、専用
    モジュールでトークンファイルを処理し、トークンテストを追加しました。 (#1332).
  - Pythonの計算機テストと
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) データベースラボの
    ドキュメントテストを追加しました。
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - Module 05のノートブックを2つ改訂し、 (#1323) サンプル検証
    レジストリと (`.github/samples.json`) そのテストを更新しました。 (#1332).
- **メインブランチの検証:** コミット `main` 時点で、 `5fea3b7`サンプル検証の実行は
  [29件すべてのジョブに合格し、](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  内訳は選択ジョブ1件とサンプルプロジェクトのジョブ28件でした。 (CodeQLの実行は)6言語すべての解析に合格しました。これらの件数は該当ワークフローのみを対象としています。
  [すべてのレッスンのスニペットが実行できる証明ではなく、ライブ](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  プロバイダー、グラフィカルツール、支援技術、Windowsのトークンファイルの
  プライバシー、セキュリティアラートの解決状況も対象外です。
  英語ソースの変更には自動再翻訳が必要です。
  12月2日以降、翻訳の変更はマージされていないため、翻訳版には今回の更新が反映されていない可能性があります。生成済みの翻訳と翻訳画像は編集していません。
- 英語ソースの変更には自動再翻訳が必要です。
  12月2日以降、翻訳の変更はマージされていないため、翻訳版には今回の更新が反映されていない可能性があります。
  生成済みの翻訳と翻訳画像は編集していません。

### MCP 2026-07-28への移行、CIカバレッジ、依存関係の更新

2026年12月3日に、PRでマージしました。
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) から
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **モジュール00～12のファーストパーティのレッスンとサンプルを移行し、** MCP
  `2026-07-28`のステートレスリクエスト、 `server/discover`リクエストメタデータ、
  `resultType`改訂された認証とセキュリティのガイダンスに対応しました。各モジュールの
  PR： [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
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
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)、および
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **古くなった例やサポート対象外の例を、** (架空のAPI、旧式の
  バックチャネル、サポート対象外の統計やコンプライアンスに関する主張から) 実行可能で現行の例に置き換えました。
  現行の実行可能な例に置き換えました。
- **モジュール単位の依存関係更新をマージしました。** 対象はモジュール02、03、04、
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)および
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))です。Module 04の
  完全な移行（ #1301）は、最小限の #1282更新に優先します。
- **サンプル検証と更新のカバレッジを追加しました。** で
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)：サンプルレジストリ、パスで絞り込むネイティブ検証、マニフェストの検出、
  Dependabotのカバレッジを追加しました。また、
  修正レポートも追加しました。 [修正レポート](./REMEDIATION_REPORT.md).
  コマンドの欠落、ゼロ以外の終了コード、テストが検出されない状態は、
  スキップではなく失敗になります。
- **過去の文書の更新をマージしました。** で
  [PR #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **定例の依存関係更新をマージしました。:** `@modelcontextprotocol/node` 2.1.0（
  CIMD/DCR認証サンプル）、Spring Bootスターターペアレント4.2.0、 (#1304)、pydantic、httpx、python-dotenvを更新しました。 (#1313),
  および (#1314から #1317).
- マージ済みのパッチだけでは、GitHubのセキュリティアラートが解決済みであることは確認できません。
  メンテナーは、Securityタブへの認可済みアクセスを使って、アラートの状態、シークレットスキャン、CodeQLの実効設定を確認してください。詳細はこの
  公開ファイルには記載しません。
  公開ファイルには記載しません。

### 過去の基準点と修正情報への案内

- 監査レポートを [2026年12月2日時点の過去の](./AUDIT_REPORT.md) ベースラインとして示し、元の件数やサンプル結果は書き換えませんでした。
  後続の変更、現在の検証カバレッジ、残るブロッカーについては
- 修正レポートに [リンクしました。](./REMEDIATION_REPORT.md) この補足資料は
  PRでマージされました。
  PR
  [ルートREADMEと学習ガイドで、ホスト、クライアント、サーバー、モデルの役割を明確にしました。SDKのバージョンだけでは仕様への準拠を確認できません。 #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- ルートREADMEと学習ガイドで、ホスト、クライアント、サーバー、モデルの役割を明確にしました。SDKのバージョンだけでは仕様への準拠を確認できません。
  12月3日初旬に取得した、ページネーション対応のDependabotアラートのスナップショットを記録しました。
- 返されたレコードは18件で、そのうち1件はすでに修正済みでした。 (185
  過去の記録であり、現在の) アラート状態を示すものではありません。未マージのパッチは解決済みを意味しません。アクセスできないシークレットスキャンと
  セキュリティ設定は未検証のままです。
  2026年12月2日

## 検証監査とプロトコルの明確化

### 日付入りの

- 監査レポートを追加しました。 [公式情報に基づく](./AUDIT_REPORT.md) ベースライン、サンプル一覧、確認したコマンドの結果、カバレッジの不足、優先順位を付けたフォローアップ作業を記載しています。これは部分的な監査であり、セキュリティ審査の合格を示すものでも、すべてのサンプルが動作するという主張でもありません。
  カバレッジの不足と優先順位を付けたフォローアップ作業を記載しています。
  これは部分的な監査であり、セキュリティ審査の合格を示すものでも、すべてのサンプルが動作するという主張でもありません。
  すべてのサンプルが動作するという主張ではありません。
- MRTRの例、必須のresultフィールドとcacheフィールド、 `2026-07-28` トランスポートの削除、ディスカバリー要件、認証応答のissuer検証を修正しました。
  エコーされた状態値の完全性保護と呼び出し元のバインディングを明確にしました。
  意図的に残している旧式SDKの例と、現在のSDKの提供状況を区別し、学習ガイドのTasksとSSEのラベルを修正しました。
- 意図的に残している旧式SDKの例と、現在のSDKの提供状況を区別し、学習ガイドのTasksとSSEのラベルを修正しました。
  学習ガイドのTasksとSSEのラベルを修正しました。
- 個別のモジュールに限定した依存関係と計算機の修正を準備しました。その
  検証とマージの状況は監査レポートに記録されており、後続の移行については
  修正レポートにも記録されています [修正レポート](./REMEDIATION_REPORT.md).
- 12月2日には、Pythonクライアントがツールカタログの
  ページネーションに対応したこともマージされました ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  Advanced Securityの壊れていたリソースリンクを修正しました
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271))、Python
  のサンプルをサポート対象のMCP SDKバージョンに合わせました
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272))、さらに
  定期的な依存関係の更新を取り込みました (#1257～ #1269および #1273～
  #1276).
- 英語のソース変更には自動再翻訳が必要です。生成された翻訳
  と翻訳済み画像は編集していません。

## 2026年9月9日

### MCP 2026-07-28最終仕様への準拠

リリース候補版と `2025-11-25`
MCPの最終仕様に関する基礎ガイダンスに基づき、英語カリキュラムを更新しました `2026-07-28` 。

- <strong>更新内容</strong>: 現行バージョンへの参照、仕様リンク、ステートレス
  リクエストに関するガイダンス、 `server/discover`Streamable HTTPヘッダー、およびTasks
  拡張のライフサイクルを、英語ドキュメント38ファイルに反映しました。
- <strong>修正内容</strong>: Elicitationでは `elicitation/create`が使用されるようになり、Samplingでは
  `sampling/createMessage`が、 `InputRequiredResult.resultType` では
  `"input_required"`.
- <strong>置き換えました</strong>: 不正確だったRoot Contextの会話状態に関するレッスンを、
  情報提供を目的とするファイルシステムのヒント、
  現在の複数ラウンドトリップのフロー、セキュリティ境界、および移行オプションを扱う、プロトコルに準拠したRootsのレッスンに置き換えました。
- <strong>明確化しました</strong>: Roots、Sampling、Logging、Dynamic Client Registrationは
  で非推奨となっていることを明記し、それぞれの推奨される代替手段と最も早い `2026-07-28`削除予定日を記載しました
  。
- <strong>ラベル付けしました</strong>: 引き続きMCPに依存するサンプル `2025-11-25`、HTTP+SSE、
  初期化ハンドシェイク、またはプロトコルセッションを使用するものは、現行の実装としてではなく、レガシーの
  互換性サンプルとして保持しています。
- <strong>セキュリティガイダンス</strong>: 単独のセキュリティガイドを更新し、
  削除されたプロトコルセッションIDの代わりに、リクエストごとの認可と明示的なアプリケーション状態ハンドルを使用するようにしました。
  Client ID Metadata Documentsを推奨される登録方法とし、DCRは互換性維持のみを目的とするものとして記載しました。
  。
- <strong>補足資料</strong>: 学習ガイド、コントリビューター用チェックリスト、
  Publoraの事例研究、APIMの事例研究を更新しました。APIMの手順では、現在のStreamable HTTP
  エンドポイントを推奨するようになりました `/mcp` （非推奨の `/sse`.
- <strong>正規リンク</strong>: 英語のソースMarkdownに含まれる廃止済みおよびドラフト仕様のURLを、バージョン付き
  リンクに置き換えました。また、サンプルが古いツールに固定されている場合は、レガシーバージョンへの明示的な `2026-07-28` リンクを維持しました
  。
- <strong>安定したファイル名</strong>: 最終仕様ガイドと2つのセキュリティガイドの名前から、リリース候補版および年の接尾辞を削除し、
  英語のすべてのハイパーリンクを安定したパスに更新しました。
  。
- <strong>新しい認可サンプル</strong>: テスト済みの
  [TypeScript MCP `2026-07-28` リソースサーバーを追加しました](./02-Security/samples/cimd-dcr-auth/README.md)
  。このサーバーは、推奨されるClient ID Metadata Documentsと、非推奨のDynamic
  Client Registrationへのフォールバックを比較します。このサンプルには、RFC 9728のディスカバリー、JWKS
  検証、ツールごとのスコープ、12個のテスト、およびAuth0のセットアップ手順が含まれます。
- <strong>翻訳の範囲</strong>: 英語のソースファイルのみを編集しました。生成された
  翻訳と翻訳済み画像は自動翻訳されるため、変更していません。

## 2026年7月29日

### 新しいModule 08補足資料：信頼性サイドカーと安全な再試行

実世界に影響を及ぼすMCPツール向けに、ベンダーに依存しない補足レッスンを追加しました。これは最終
仕様に準拠しています `2026-07-28` 。

- <strong>新規</strong>: この [信頼性サイドカーの補足レッスン][reliability-sidecar]
  では、1つのサポートチケットに関するストーリー、2つのMermaid図、再試行の判断
  フローを使って、安定した操作キー、重複リクエストのアトミックな受け付け、
  整合性の確認、証跡、およびTasks拡張の適用範囲を説明します。
- <strong>新規</strong>: 標準ライブラリのPythonとSQLiteを使った障害注入演習では、
  操作用ストアとチケット用ストアを分離し、外部処理のコミット後に応答が失われる状況を示します。6つの決定論的なテストで、単純な
  重複実行、ガード付き再起動復旧、ペイロードの競合、キャッシュ済み結果、
  実行中の要求、および重複要求の同時受け付けを扱います。
  。
- <strong>更新</strong>: Module 08から補足レッスンへのリンクを追加し、
  最終版の `2026-07-28` ステートレスなリクエストモデルを明確にし、OpenTelemetryによる
  可観測性と非推奨のMCP Logging機能を区別するとともに、汎用的な
  再試行の例を読み取り専用操作に限定しました。
- <strong>任意</strong>: このレッスンでは、移植可能な概念を、タグ付けされたコミュニティの実装の1つに対応付けています。ただし、ホスト型サービスやネットワーク呼び出しを
  演習の一部とはしていません
  。

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2026年7月2日

### 新しいレッスン：2026-07-28 MCP仕様リリース候補版

近日公開予定の `2026-07-28` MCP仕様リリース候補版について取り上げる内容を追加しました (。これは2026年5月21日に発表され、最終リリースは2026年7月28日の予定です)。内容は [公式発表ブログ記事](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)を要約したものです。カリキュラムの基準は、新バージョンのリリースまで **MCP仕様2025-11-25** のままです。そのため、既存のレッスンを書き換えるのではなく、今後を見据えたガイダンスとして提示しています。

- <strong>新規</strong>: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — ステートレスなプロトコルコアを網羅するレッスン (の削除、 `initialize` ハンドシェイクと `Mcp-Session-Id`)、新しい `Mcp-Method`/`Mcp-Name` ルーティングヘッダー、 `ttlMs`/`cacheScope` キャッシュメタデータ、におけるW3C Trace Context `_meta`、正式なExtensionsフレームワーク、 (MCP Appsと新しいTasks拡張)、認可強化に関する6つのSEP、Rootsの非推奨化、/Sampling、/Logging、およびツールスキーマでの完全なJSON Schema 2020-12への移行を扱います。
- <strong>更新</strong> 新しいレッスンへの今後を見据えた案内を追加しました：
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md)：プロトコルバージョンに関する注記、Sampling、/Roots、/Logging、/Tasksの各セクション、および「次のステップ」
  - [02-Security/README.md](./02-Security/README.md)：認可強化に関する案内
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md)：ステートレスなトランスポートに関する案内
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md)：Samplingの非推奨化に関する案内
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md)：Loggingの非推奨化とTasks拡張に関する案内
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md)：ステートレスな/セッションルーティングに関する案内
  - [README.md](./README.md)：「今後に向けて」という仕様セクション内の注記と、新しい `1.1` カリキュラムモジュール表の項目
  - [study_guide.md](./study_guide.md)：Core Conceptsの概要に今後を見据えた箇条書きを追加し、日付入りの補足注記を掲載
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md)： `mcp-session-id` ステートレスなリクエストモデルの前に、トランスポートの概要図に関する案内を追加
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md)：Root Contextに関するモジュール概要の案内/Samplingの非推奨化とTasks拡張
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md)：認可強化に関する案内

## 2026年6月24日

### 新しいレッスン：CopilotアプリでのMCPの使用

- [ツールセクション](./12-tooling/README.md) ツールセクションを追加しました。
- [CopilotアプリでのMCP](./12-tooling/01-copilot-app/README.md)

## 2026年6月16日

### MCP仕様への準拠とサンプルの検証

カリキュラムを現行の **MCP仕様2025-11-25** および最新の公式SDKに照らして検証し、残っていた古い仕様への参照を修正したうえで、主要なサンプルが引き続きビルドおよび実行できることを確認しました。

#### 仕様バージョンの修正 (2025-06-18 / 2025-03-26 → 2025-11-25)

古い仕様改訂版を *現行の/最新の* 標準としていた箇所の英語コンテンツを更新し、リンク先を正規の `modelcontextprotocol.io` 仕様パスに変更しました：
- **05-AdvancedTopics/mcp-security/README.md**: 「現行標準」バナー、導入部、セキュリティの基本原則の見出し、必須要件の見出し、Microsoft Entra IDのセクション、「参考資料とリソース」のリンク、および最後のセキュリティに関する注意書きを更新しました (8件の参照) を2025-11-25に更新
- **05-AdvancedTopics/mcp-transport/README.md**: 追加リソースの仕様リンクと「現行標準」バナーを2025-11-25に更新しました
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: 古くなった `2025-03-26` security-and-trustリンクを、現行の2025-11-25セキュリティベストプラクティスページへのリンクに置き換えました
- **03-GettingStarted/14-sampling/README.md**: Samplingの公式ドキュメントへのリンクを2025-11-25に更新しました
- **03-GettingStarted/05-stdio-server/README.md**: 現在形で記載されていた「現行のMCP仕様」への参照と、追加リソースの仕様リンクを2025-11-25に更新しました (過去のSSE非推奨化に関する注記は、正確性を保つためそのまま残しました)

#### 現行SDKを使用したサンプルの検証

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` 依存関係の解決に問題はありませんでした `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` 。型エラーなしで合格しました。既存の `McpServer`/`StdioServerTransport` APIも引き続き有効です
- **Python (03-GettingStarted/01-first-server/solution/python)**: 隔離環境で検証しました `.venv` を使用 `mcp[cli]` (1.27.2); `py_compile` テストに合格し、 `FastMCP.list_tools()` を正しく返し、 `add` および `subtract` ツールも正しく返すことを確認しました
- すべてのサンプルの `@modelcontextprotocol/sdk` バージョン範囲が (`>=1.26.0` / `^1.26.0` / `^1.27.0`) 現在のものに問題なく解決されることを確認しました `1.29.0` 。APIに破壊的変更はありません

#### 。 (依存関係のバージョン固定を整合)

バージョンのずれを解消するため、古くなったSDKのバージョン固定を更新し、すべてのサンプルで現行のMCPリリースを追跡するようにしました。リポジトリ全体の規約にも準拠しています：
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: 更新しました `@modelcontextprotocol/sdk` のバージョンを `^1.8.0` → `>=1.26.0` に変更し、古くなった `"updated for MCP 2025-06-18"` パッケージの説明も `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** および **lab4/code/github_mcp_server/pyproject.toml**: 厳密なバージョン固定を更新しました `mcp==1.23.0` → `mcp>=1.26.0`。両方の `uv.lock` ファイルを再生成し、 (`uv lock`) ロックファイルの依存関係が現行のものに解決されるようにしました `mcp 1.27.2` 。マニフェストとの同期も維持されています

#### カリキュラムのギャップ分析 — 最新仕様の機能網羅状況

MCP 2025-11-25で導入・/拡張されたすべてのプリミティブをカリキュラムがすでに扱っており、内容の不足がないことを確認しました：
- **Sampling**: レッスン03-GettingStarted/14-samplingおよび05-AdvancedTopics/mcp-sampling
- **Elicitation (URLモードを含む)**: 01-CoreConceptsおよび05-AdvancedTopicsに記載/mcp-protocol-features
- **Roots**: 00-Introduction、01-CoreConcepts、および05-AdvancedTopicsに記載/mcp-root-contexts
- **Tasks (実験的な長時間実行操作)**: 01-CoreConceptsおよび05-AdvancedTopicsに記載/mcp-protocol-features
- <strong>ツールアノテーション</strong> (`readOnlyHint` / `destructiveHint`)：01-CoreConceptsおよび05-AdvancedTopicsに記載/mcp-protocol-features

### セキュリティ強化と依存関係の脆弱性修正

すべての依存関係マニフェストとサンプルのソースコードを対象にセキュリティ検査を実施し、報告されたnpmの勧告とコードレベルの問題1件をすべて修正しました。修正後、 `npm audit` レポート上の **脆弱性は0件となり、** 監査対象のすべてのディレクトリで確認されました。

#### npm依存関係の脆弱性 (間接依存関係の) — 修正済み

コミット済みの `package-lock.json` ファイルを15個すべて監査しました。脆弱性は、MCP Inspectorの開発ツール、OpenAIクライアント、およびMCP SDKが取り込む間接依存関係に限られており、サンプルを壊すことなくすべて解消しました：
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** および **lab3/code/weather_mcp/inspector**: バージョンを引き上げ `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`)し、バンドルされた `ajv`, `brace-expansion`, `diff`, `path-to-regexp` と `ws` アドバイザリを解消しました。パッチ適用済みの `overrides` を強制する npm `shell-quote@1.8.4` エントリを追加し、 `concurrently`に残っていた重大なアドバイザリを解消しました。両方のロックファイルを再生成し (脆弱性は0件になりました)
- **03-GettingStarted/samples/typescript**: `npm audit fix` 推移的依存関係を更新し `qs` (中程度の脆弱性) を修正済みバージョンに更新しました
- **03-GettingStarted/samples/javascript**: `npm audit fix` 推移的依存関係を更新し `hono` (中程度の脆弱性) を修正済みバージョンに更新しました
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` 推移的依存関係を更新し `form-data` (高) の脆弱性を修正済みバージョンに更新しました
- **03-GettingStarted/11-simple-auth/solution/typescript**: 不足していた `package-lock.json` を生成したため、プロジェクトの再現性と監査可能性が確保されます (脆弱性は0件)

#### コードレベルのセキュリティ修正 (OWASP A03: インジェクション)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: 削除しました `shell=True` を `open_in_vscode` ツールから削除しました。以前の `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` では、フォルダーパス内のシェルメタ文字が `cmd.exe` (コマンドインジェクションの攻撃経路)として解釈される可能性がありました。現在は解決済みの `Code.exe` をフォルダー引数としてシェルを介さず直接起動します。機能は同等で安全です

#### Python依存関係の監査

- を使用して、すべてのPython requirementsセットを監査しました `pip-audit`. `05-AdvancedTopics` および `03-GettingStarted/samples/python` 報告された結果は <strong>既知の脆弱性なし</strong> (それらの `mcp` / `httpx` / `pydantic` / `python-dotenv` 範囲は現在の修正済みリリースに解決されます)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` 推移的依存関係として検出されたのは **`werkzeug` 3.1.1** 3件の `safe_join` Windowsデバイス名に関するDoSアドバイザリでした。 `CVE-2025-66221`, `CVE-2026-21860`、また `CVE-2026-27199` (すべて3.1.6で修正されています)。セキュリティ上の明示的な固定バージョンを追加し `werkzeug>=3.1.6` 修正済みリリースが解決されるようにしました。制約が正常に解決されることを `chainlit` / `mcp` / `semantic-kernel` スタックで確認しました

### 製品名のブランド変更

Microsoftによる製品のブランド変更を反映するため、カリキュラム全体のコンテンツを更新しました。

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Discordコミュニティへのリンクを更新
- **AGENTS.md**: Discordサーバーの記載を更新
- **README.md**: テクノロジーエコシステムへの言及を更新
- **study_guide.md**: ケーススタディへの言及を更新
- **05-AdvancedTopics/README.md**: モジュール5.13のタイトルと説明を更新
- **05-AdvancedTopics/mcp-integration/README.md**: セクション見出しと説明を更新
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: モジュールのタイトルと内容を全面更新
- **05-AdvancedTopics/mcp-security-entra/README.md**: 相互参照リンクを更新
- **07-LessonsfromEarlyAdoption/README.md**: ケーススタディへの言及を更新
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: セクション9の見出し、バッジ、機能を更新
- **08-BestPractices/README.md**: Discordコミュニティへのリンクを更新
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Discordチャンネルへの言及を更新
- **09-CaseStudy/docs-mcp/solution/python/README.md**: モデルのデプロイに関する記述を更新
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: AIサービスの表を更新
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: リソースに関する記述を更新

#### AI Toolkit / AITK → VS Code用Microsoft Foundry Toolkit Extension
- **README.md**: カリキュラムの主要な記述を更新
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: モジュールのタイトル、概要、すべてのモジュール見出しを更新
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: タイトル、学習目標、セットアップ手順、リソースを更新
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: タイトル、学習目標、MCPホストの表、相互参照を更新
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: タイトル、バッジ、前提条件、リソースを更新
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Agent Builderに関する記述とフィードバックリンクを更新
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: 前提条件と拡張機能に関する記述を更新

---

## 2026年4月11日

### 新しいレッスン、ドキュメントの修正、依存関係の更新

#### 新しいカリキュラムコンテンツの追加

**モジュール05 - 発展的なトピック**
- **レッスン5.17：MCPを使った敵対的マルチエージェント推論** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`)：マルチエージェントシステム向けの敵対的討論パターンを網羅した新しい包括的ガイド
  - Mermaidによるアーキテクチャ図：2つのエージェント → 共有MCPサーバー → 討論記録 → 判定者 → 結論
  - 共有MCPツールサーバー (`web_search` + `run_python`) PythonとTypeScriptで実装
  - 対立するシステムプロンプト (賛成 / 反対 / 判定者) 明示的なツール使用要件を設定
  - Python、TypeScript、Cによる討論オーケストレーター# ラウンドの管理と論点のルーティング
  - MCP `ClientSession` オーケストレーターから実際のツール呼び出しへの接続
  - ユースケースの表 (ハルシネーション検出、脅威モデリング、API設計レビュー、事実確認、技術選定)
  - セキュリティ上の考慮事項：サンドボックス実行、ツール呼び出しの検証、レート制限、監査ログ記録
  - 3つの実践的シナリオを使った構成演習 (コードレビュー、アーキテクチャの決定、コンテンツモデレーション)

#### ドキュメントの修正

**モジュール03 - はじめに**
- **05-stdio-server/README.md**: 不完全だったTypeScriptのstdioサーバーの例を修正し、不足していたトランスポートのインスタンス化を追加 (`new StdioServerTransport()`) および `server.connect(transport)` 同じセクションのPythonおよび.NETの例に合わせて呼び出しを追加
- **14-sampling/README.md**: 誤字を修正 — 正しい表記に変更 `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### カリキュラムの更新

**メインのREADME.md**
- 項目5.17を追加 (MCPを使った敵対的マルチエージェント推論) 新しいレッスンへの直接リンクとともに、カリキュラムの表に追加

**05-AdvancedTopics/README.md**
- レッスン一覧にレッスン5.17の行を追加

**study_guide.md**
- マインドマップと「発展的なトピック」の説明文に、敵対的マルチエージェント推論のトピックを追加

#### コードとセキュリティの修正

**モジュール05 - 敵対的エージェント (`mcp-adversarial-agents`)**
- **セキュリティ修正 — コマンドインジェクション**: 置き換えました `execSync` シェル補間を `execFile` + `promisify` TypeScriptの `run_python` ツールで使うようにし、コマンドインジェクションの攻撃面を排除 (LLMが制御するコードはシェルを介さず、リテラルなargv要素として渡されるようになりました)
- **MCPツールループの接続**: Pythonの討論オーケストレーターを更新し、次を使用するようにしました： `AsyncAnthropic` クライアント (ブロッキングする同期処理を置き換え `Anthropic`)、有効な `ClientSession` を各エージェントのターンに直接渡し、ツール定義を `session.list_tools()` 各ターンで取得し、 `tool_use` ブロックを `session.call_tool()` モデルが最終テキスト応答を出すまでループ内で実行

#### 依存関係の更新

- バージョンを引き上げ `hono` 複数のパッケージで4.12.12に更新 (03-GettingStarted、04-PracticalImplementation、10-StreamliningAIWorkflows)
- バージョンを引き上げ `@hono/node-server` TypeScriptパッケージで1.19.11から1.19.13に更新
- バージョンを引き上げ `cryptography` Pythonパッケージで46.0.5から46.0.7に更新 (10-StreamliningAIWorkflowsのラボ3および4)
- バージョンを引き上げ `lodash` 10-StreamliningAIWorkflowsのinspectorで4.17.23から4.18.1に更新

#### 翻訳

- 最新のソース変更に合わせて48以上の言語の翻訳を同期 (i18nの更新)

---

## 2026年2月5日

### リポジトリ全体の検証とナビゲーションの改善

#### 新しいカリキュラムコンテンツの追加

**モジュール03 - はじめに**
- **12-mcp-hosts/README.md**: MCPホストのセットアップに関する新しい包括的ガイド
  - Claude Desktop、VS Code、Cursor、Cline、Windsurfの設定例
  - 主要なすべてのホスト向けJSON設定テンプレート
  - トランスポートの種類の比較表 (stdio、SSE/HTTP、WebSocket)
  - 一般的な接続問題のトラブルシューティング
  - ホスト設定のセキュリティに関するベストプラクティス

- **13-mcp-inspector/README.md**: MCP Inspectorの新しいデバッグガイド
  - インストール方法 (npx、npmグローバル、ソースからのインストール)
  - stdioおよびHTTPを介したサーバーへの接続/SSE
  - ツール、リソース、プロンプトのワークフローをテスト
  - MCP InspectorとのVS Code統合
  - 解決策を含む一般的なデバッグシナリオ

**モジュール04 - 実践的な実装**
- **pagination/README.md**: 新しいページネーション実装ガイド
  - Python、TypeScript、Javaでのカーソルベースのページネーションパターン
  - クライアント側のページネーション処理
  - カーソル設計の方針 (不透明形式と構造化形式)
  - パフォーマンス最適化に関する推奨事項

**モジュール05 - 発展的なトピック**
- **mcp-protocol-features/README.md**: 新しいプロトコル機能の詳細解説
  - 進捗通知の実装
  - リクエストキャンセルのパターン
  - URIパターンを使ったリソーステンプレート
  - サーバーライフサイクルの管理
  - ログレベルの制御
  - JSON-RPCコードを使ったエラー処理パターン

#### ナビゲーションの修正 (24以上のファイルを更新)

**メインモジュールのREADME**
 最初のレッスンと次のモジュールの両方にリンクするようになりました

**02-Securityのサブファイル**
- セキュリティ関連の補足ドキュメント5件すべてに「次の内容」ナビゲーションを追加：

**09-CaseStudyのファイル**
- すべてのケーススタディファイルに順次ナビゲーションを追加：

**10-StreamliningAIのラボ**
モジュール10の概要とモジュール11に「次の内容」セクションを追加

#### コードとコンテンツの修正

**SDKと依存関係の更新**
空だったopenaiのバージョンを修正 `^4.95.0`
SDKを更新 `^1.8.0` から `>=1.26.0`
mcpのバージョン固定を更新 `>=1.26.0`

<strong>コードの修正</strong>
無効なモデルを修正 `gpt-4o-mini` から `gpt-4.1-mini`

<strong>コンテンツの修正</strong>
壊れたリンクを修正 `READMEmd` → `README.md`、カリキュラムの見出しを修正 `Module 1-3` → `Module 0-3`、大文字と小文字を区別するパスを修正
破損して重複していたケーススタディ5のコンテンツを削除

<strong>初心者向けガイダンスの改善</strong>
初心者向けに適切な導入、学習目標、前提条件を追加

#### カリキュラムの更新

**メインのREADME.md**
- 項目3.12を追加 (MCPホスト), 3.13 (MCP Inspector), 4.1 (ページネーション), 5.16 (プロトコル機能) をカリキュラムの表に追加

**モジュールのREADME**
レッスン一覧にレッスン12と13を追加
ページネーションへのリンクを含む実践ガイドのセクションを追加
レッスン5.15を追加 (カスタムトランスポート) および5.16 (プロトコル機能)

**study_guide.md**
- MCPホストのセットアップ、MCP Inspector、ページネーション戦略、プロトコル機能の詳細解説など、すべての新しいトピックを含めてマインドマップを更新

## 2026年1月28日

### MCP仕様2025-11-25への準拠レビュー

#### コア概念の強化 (01-CoreConcepts/)
- **新しいクライアントプリミティブ — Roots**: サーバーがファイルシステムの境界とアクセス許可を把握できるようにする、Rootsクライアントプリミティブに関する包括的なドキュメントを追加
- <strong>ツールのアノテーション</strong>: ツールの動作に関するアノテーションのドキュメントを追加 (`readOnlyHint`, `destructiveHint`) より適切なツール実行の判断に役立てるため
- <strong>サンプリングにおけるツール呼び出し</strong>: サンプリングのドキュメントを更新し、次を含めました： `tools` および `toolChoice` サンプリングリクエスト中にモデル主導でツールを呼び出すためのパラメーター
- **URLモードのElicitation**: サーバー起点の外部Web操作に向けた、URLベースのElicitationに関するドキュメントを追加
- **タスク (実験的)**: 永続的な実行ラッパーと遅延結果取得を実現する実験的なTasks機能を説明する新しいセクションを追加
- <strong>アイコンのサポート</strong>: ツール、リソース、リソーステンプレート、プロンプトに追加のメタデータとしてアイコンを含められるようになったことを記載

#### ドキュメントの更新
- **README.md**: MCP仕様2025-11-25のバージョン参照と、日付ベースのバージョン管理に関する説明を追加
- **study_guide.md**: カリキュラムマップの「コアコンセプト」セクションにTasksとTool Annotationsを追加し、ドキュメントのタイムスタンプを更新

#### 仕様準拠の検証
- <strong>プロトコルバージョン</strong>: すべてのドキュメントで、現行のMCP仕様2025-11-25への参照を確認
- <strong>アーキテクチャの整合性</strong>: 2層アーキテクチャを確認 (データ層＋トランスポート層) ドキュメントの正確性
- <strong>プリミティブのドキュメント</strong>: サーバープリミティブを検証 (リソース、プロンプト、ツール) およびクライアントプリミティブ (サンプリング、エリシテーション、ロギング、ルーツ)
- <strong>トランスポートの仕組み</strong>: STDIOおよびStreamable HTTPトランスポートのドキュメントの正確性を検証
- <strong>セキュリティガイダンス</strong>: 現行のMCPセキュリティベストプラクティスのドキュメントとの整合性を確認

#### ドキュメント化されたMCP 2025-11-25の主な機能
- **OpenID Connect Discovery**: OIDCによる認可サーバーの検出
- **OAuthクライアントIDメタデータドキュメント**: 推奨されるクライアント登録メカニズム
- **JSON Schema 2020-12**: MCPスキーマ定義のデフォルト方言
- **SDKのティア制度**: SDKの機能サポートと保守に関する要件を正式化
- <strong>ガバナンス構造</strong>: MCPガバナンスにおけるワーキンググループとインタレストグループを正式化

### セキュリティドキュメントの大幅な更新 (02-Security/)

#### MCP Security Summitワークショップ (Sherpa) との統合
- <strong>新しい実践型トレーニング資料</strong>: 以下との包括的な統合を追加 [MCP Security Summitワークショップ (Sherpa)](https://azure-samples.github.io/sherpa/) すべてのセキュリティドキュメントにわたって
- <strong>遠征ルートの網羅</strong>: ベースキャンプから山頂までのキャンプ間の進行をすべて記載
- **OWASPとの整合**: すべてのセキュリティガイダンスをOWASP MCP Azure Security Guideのリスクに対応付け

#### OWASP MCP Top 10との統合
- <strong>新しいセクション</strong>: メインのSecurity READMEに、Azureによる緩和策を含むOWASP MCP Top 10セキュリティリスクの表を追加
- <strong>リスクベースのドキュメント</strong>: mcp-security-controls-2025.mdを更新し、各セキュリティ領域にOWASP MCPのリスク参照を追加
- <strong>リファレンスアーキテクチャ</strong>: OWASP MCP Azure Security Guideのリファレンスアーキテクチャと実装パターンへのリンクを追加

#### 更新したセキュリティファイル
- **README.md**: Sherpaワークショップの概要、遠征ルート表、OWASP MCP Top 10リスクの概要、実践型トレーニングのセクションを追加
- **mcp-security-controls-2025.md**: ヘッダーを2026年2月に更新し、OWASPリスク参照を追加 (MCP01-MCP08)、仕様バージョンの不整合を修正
- **mcp-security-best-practices-2025.md**: SherpaとOWASPのリソースセクションを追加し、タイムスタンプを更新
- **mcp-best-practices.md**: SherpaとOWASPへのリンクを含む実践型トレーニングのセクションを追加
- **azure-content-safety-implementation.md**: OWASP MCP06への参照、Sherpa Camp 3との整合、追加リソースのセクションを追加

#### 新たに追加したリソースリンク
- [MCP Security Summitワークショップ (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- OWASP MCPの個別リスクページ (MCP01-MCP10)

### カリキュラム全体をMCP仕様2025-11-25に整合

#### モジュール03 - はじめに
- **SDKドキュメント**: 公式SDK一覧にGo SDKを追加し、すべてのSDK参照をMCP仕様2025-11-25に整合するよう更新
- <strong>トランスポートの明確化</strong>: STDIOおよびHTTP Streamingのトランスポート説明を、仕様への明示的な参照付きで更新

#### モジュール04 - 実践的な実装
- **SDKの更新**: Go SDKを追加し、仕様バージョンへの参照とともにSDK一覧を更新
- <strong>認可仕様</strong>: MCP認可仕様へのリンクを、現行の2025-11-25バージョンに更新

#### モジュール05 - 発展的なトピック
- <strong>新機能</strong>: MCP仕様2025-11-25の新機能に関する注記を追加 (Tasks、Tool Annotations、URL Mode Elicitation、Roots)
- <strong>セキュリティリソース</strong>: 追加の参考資料にOWASP MCP Top 10とSherpaワークショップへのリンクを追加

#### モジュール06 - コミュニティへの貢献
- **SDK一覧**: SwiftおよびRust SDKを追加し、仕様へのリンクを2025-11-25に更新
- <strong>仕様の参照</strong>: MCP仕様へのリンクを仕様の直接URLに更新

#### モジュール07 - 早期導入からの教訓
- <strong>リソースの更新</strong>: 追加リソースにMCP仕様2025-11-25へのリンクとOWASP MCP Top 10を追加

#### モジュール08 - ベストプラクティス
- <strong>仕様バージョン</strong>: MCP仕様への参照を2025-11-25に更新
- <strong>セキュリティリソース</strong>: 追加の参考資料にOWASP MCP Top 10とSherpaワークショップを追加

#### モジュール10 - AIワークフローの効率化
- <strong>バッジの更新</strong>: MCPバージョンバッジをSDKバージョンから変更 (1.9.3) 仕様バージョンに変更 (2025-11-25)
- <strong>リソースリンク</strong>: MCP仕様へのリンクを更新し、OWASP MCP Top 10を追加

#### モジュール11 - MCPサーバーの実践ラボ
- <strong>仕様の参照</strong>: MCP仕様へのリンクを2025-11-25バージョンに更新
- <strong>セキュリティリソース</strong>: 公式リソースにOWASP MCP Top 10を追加

## 2025年12月18日

### セキュリティドキュメントの更新 - MCP仕様2025-11-25

#### MCPセキュリティのベストプラクティス (02-Security/mcp-best-practices.md) - 仕様バージョンの更新
- <strong>プロトコルバージョンの更新</strong>: 最新のMCP仕様2025-11-25を参照するよう更新 (2025年11月25日公開)
  - 仕様バージョンの参照をすべて2025-06-18から2025-11-25に更新
  - ドキュメントの日付参照をすべて2025年8月18日から2025年12月18日に更新
  - すべての仕様URLが現行ドキュメントを指していることを確認
- <strong>コンテンツの検証</strong>: 最新の標準に照らしてセキュリティのベストプラクティスを包括的に検証
  - **Microsoftのセキュリティソリューション**: Prompt Shieldsの現行の用語とリンクを確認 (以前は「Jailbreak risk detection」)、Azure Content Safety、Microsoft Entra ID、Azure Key Vault
  - **OAuth 2.1のセキュリティ**: 最新のOAuthセキュリティのベストプラクティスとの整合性を確認
  - **OWASP標準**: OWASP Top 10 for LLMsへの参照が最新であることを検証
  - **Azureサービス**: Microsoft Azureのドキュメントへのリンクとベストプラクティスをすべて確認
- <strong>標準との整合</strong>: 参照されているセキュリティ標準がすべて最新であることを確認
  - NIST AIリスク管理フレームワーク
  - ISO 27001:2022
  - OAuth 2.1セキュリティのベストプラクティス
  - Azureのセキュリティおよびコンプライアンスのフレームワーク
- <strong>実装リソース</strong>: 実装ガイドへのリンクとリソースをすべて検証
  - Azure API Managementの認証パターン
  - Microsoft Entra ID統合ガイド
  - Azure Key Vaultのシークレット管理
  - DevSecOpsパイプラインと監視ソリューション

### ドキュメントの品質保証
- <strong>仕様への準拠</strong>: MCPの必須セキュリティ要件がすべて (必須/禁止) 最新の仕様に整合することを確認
- <strong>リソースの最新性</strong>: Microsoftのドキュメント、セキュリティ標準、実装ガイドへの外部リンクをすべて検証
- <strong>ベストプラクティスの網羅性</strong>: 認証、認可、AI固有の脅威、サプライチェーンセキュリティ、エンタープライズパターンを包括的に網羅していることを確認

## 2025年10月6日

### 「はじめに」セクションの拡充 – 高度なサーバーの使い方とシンプルな認証

#### 高度なサーバーの使い方 (03-GettingStarted/10-advanced)
- <strong>新しい章を追加</strong>: 通常のサーバーアーキテクチャと低レベルのサーバーアーキテクチャの両方を扱う、高度なMCPサーバーの使い方に関する包括的なガイドを追加。
  - <strong>通常のサーバーと低レベルサーバー</strong>: 両方のアプローチについて、PythonとTypeScriptによる詳細な比較とコード例。
  - <strong>ハンドラーに基づく設計</strong>: スケーラブルで柔軟なサーバー実装のための、ハンドラーに基づくツール/リソース/およびプロンプト管理の説明。
  - <strong>実践的なパターン</strong>: 高度な機能やアーキテクチャに低レベルサーバーパターンが役立つ実際のシナリオ。

#### シンプルな認証 (03-GettingStarted/11-simple-auth)
- <strong>新しい章を追加</strong>: MCPサーバーにシンプルな認証を実装するための手順を段階的に解説。
  - <strong>認証の概念</strong>: 認証と認可の違い、および認証情報の取り扱いを明確に説明。
  - <strong>基本的な認証の実装</strong>: Pythonでのミドルウェアベースの認証パターン (Starlette) とTypeScriptでの (Express)を使ったコードサンプル。
  - <strong>高度なセキュリティへの発展</strong>: シンプルな認証から始め、OAuth 2.1やRBACに発展させる方法を、高度なセキュリティモジュールへの参照とともに案内。

今回の追加により、より堅牢で安全かつ柔軟なMCPサーバー実装の構築に役立つ、実践的なガイダンスが提供され、基礎概念と高度な本番環境向けパターンが結び付けられます。

## 2025年9月29日

### MCPサーバーのデータベース統合ラボ - 包括的な実践学習パス

#### 11-MCPServerHandsOnLabs - 新たに完成したデータベース統合カリキュラム
- **全13ラボの学習パス**: PostgreSQLデータベース統合を備えた本番環境対応MCPサーバーを構築するための、包括的な実践カリキュラムを追加
  - <strong>実世界の実装</strong>: エンタープライズ級のパターンを示すZava Retailの分析ユースケース
  - <strong>体系的な学習の進行</strong>:
    - **ラボ00～03：基礎** - 概要、コアアーキテクチャ、セキュリティとマルチテナンシー、環境構築
    - **ラボ04～06：MCPサーバーの構築** - データベース設計とスキーマ、MCPサーバーの実装、ツール開発  
    - **ラボ07～09：高度な機能** - セマンティック検索の統合、テストとデバッグ、VS Codeとの統合
    - **ラボ10～12：本番環境とベストプラクティス** - デプロイ戦略、監視と可観測性、ベストプラクティスと最適化
  - <strong>エンタープライズテクノロジー</strong>: FastMCPフレームワーク、pgvectorを備えたPostgreSQL、Azure OpenAIの埋め込み、Azure Container Apps、Application Insights
  - <strong>高度な機能</strong>: 行レベルセキュリティ (RLS)、セマンティック検索、マルチテナントのデータアクセス、ベクトル埋め込み、リアルタイム監視

#### 用語の標準化 - モジュールからラボへの変更
- <strong>ドキュメントの包括的な更新</strong>: 11-MCPServerHandsOnLabs内のすべてのREADMEファイルを体系的に更新し、「Module」ではなく「Lab」という用語を使用
  - <strong>セクション見出し</strong>: 全13ラボで「What This Module Covers」を「What This Lab Covers」に更新
  - <strong>コンテンツの説明</strong>: ドキュメント全体で「This module provides...」を「This lab provides...」に変更
  - <strong>学習目標</strong>: 「By the end of this module...」を「By the end of this lab...」に更新 
  - <strong>ナビゲーションリンク</strong>: 相互参照とナビゲーションにある「Module XX:」をすべて「Lab XX:」に変更
  - <strong>完了状況の記録</strong>: 「After completing this module...」を「After completing this lab...」に更新
  - <strong>技術的な参照を維持</strong>: 設定ファイル内のPythonモジュール参照を維持 (例： `"module": "mcp_server.main"`)

#### 学習ガイドの強化 (study_guide.md)
- <strong>カリキュラムのビジュアルマップ</strong>: 包括的なラボ構成を可視化する新しい「11. Database Integration Labs」セクションを追加
- <strong>リポジトリ構成</strong>: 主要セクションを10から11に増やし、11-MCPServerHandsOnLabsの詳細な説明を追加
- <strong>学習パスのガイダンス</strong>: セクション00～11を網羅するようナビゲーション手順を拡充
- <strong>対象テクノロジー</strong>: FastMCP、PostgreSQL、Azureサービスの統合に関する詳細を追加
- <strong>学習成果</strong>: 本番環境対応サーバーの開発、データベース統合パターン、エンタープライズセキュリティを重視

#### メインREADMEの構成強化
- <strong>ラボベースの用語</strong>: 11-MCPServerHandsOnLabs内のメインREADME.mdを更新し、「Lab」の構成を一貫して使用
- <strong>学習パスの構成</strong>: 基礎概念から高度な実装を経て本番環境へのデプロイに至る、明確な進行順序
- <strong>実世界を重視</strong>: エンタープライズ級のパターンとテクノロジーを用いた、実践的な学習を重視

### ドキュメントの品質と一貫性の向上
- <strong>実践的な学習を重視</strong>: ドキュメント全体で、実践的なラボ形式のアプローチをさらに強調
- <strong>エンタープライズパターンを重視</strong>: 本番環境対応の実装とエンタープライズセキュリティ上の考慮事項を強調
- <strong>テクノロジーの統合</strong>: 最新のAzureサービスとAI統合パターンを包括的に網羅
- <strong>学習の進行</strong>: 基本概念から本番環境へのデプロイまで、明確で体系的な学習パス

## 2025年9月26日

### ケーススタディの強化 - GitHub MCP Registryとの統合

#### ケーススタディ (09-CaseStudy/) - エコシステム開発を重視
- **README.md**: GitHub MCP Registryの包括的なケーススタディを大幅に拡充
  - **GitHub MCP Registryのケーススタディ**: 2025年9月のGitHub MCP Registryの公開を検証する、新たな包括的ケーススタディ
    - <strong>課題分析</strong>: MCPサーバーの発見とデプロイが断片化している課題を詳細に検証
    - <strong>ソリューションアーキテクチャ</strong>: ワンクリックでVS Codeにインストールできる、GitHubの一元化されたレジストリアプローチ
    - <strong>ビジネスへの影響</strong>: 開発者のオンボーディングと生産性の測定可能な向上
    - <strong>戦略的価値</strong>: モジュール型エージェントのデプロイと、ツール間の相互運用性を重視
    - <strong>エコシステム開発</strong>: エージェント統合の基盤プラットフォームとして位置付け
  - <strong>ケーススタディの構成を強化</strong>: 7件すべてのケーススタディを更新し、書式を統一するとともに説明を充実
    - Azure AI Travel Agents：マルチエージェントオーケストレーションを重視
    - Azure DevOpsとの統合：ワークフロー自動化を重視
    - リアルタイムのドキュメント取得：Pythonコンソールクライアントの実装
    - 対話型学習計画ジェネレーター：Chainlitによる会話型Webアプリ
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - <strong>包括的な結論</strong>: 複数のMCP実装領域にまたがる7つのケーススタディを取り上げるよう、結論セクションを書き直しました
    - エンタープライズ統合、マルチエージェントのオーケストレーション、開発者の生産性
    - エコシステム開発、教育用途の分類
    - アーキテクチャパターン、実装戦略、ベストプラクティスに関する洞察を強化
    - 成熟し、本番環境で利用可能なプロトコルとしてのMCPを重視

#### 学習ガイドの更新 (study_guide.md)
- <strong>カリキュラムのビジュアルマップ</strong>: ケーススタディセクションにGitHub MCP Registryを含めるようマインドマップを更新
- <strong>ケーススタディの説明</strong>: 一般的な説明から、7つの包括的なケーススタディの詳細な内訳へと強化
- <strong>リポジトリ構造</strong>: 具体的な実装詳細を含む包括的なケーススタディを反映するよう、セクション10を更新
- <strong>変更履歴への統合</strong>: GitHub MCP Registryの追加とケーススタディの強化を記録する、2025年9月26日のエントリーを追加
- <strong>日付の更新</strong>: 最新の改訂を反映するよう、フッターのタイムスタンプを更新 (2025年9月26日)

### ドキュメント品質の向上
- <strong>一貫性の強化</strong>: 7つのすべての例でケーススタディの書式と構成を標準化
- <strong>包括的な網羅</strong>: ケーススタディで、エンタープライズ、開発者の生産性、エコシステム開発の各シナリオを網羅
- <strong>戦略的な位置付け</strong>: エージェントシステムの展開を支える基盤プラットフォームとしてのMCPに、より重点を置く
- <strong>リソースの統合</strong>: 追加リソースにGitHub MCP Registryへのリンクを追加

## 2025年9月15日

### 高度なトピックの拡充 - カスタムトランスポートとコンテキストエンジニアリング

#### MCPカスタムトランスポート (05-AdvancedTopics/mcp-transport/) - 新しい高度な実装ガイド
- **README.md**: カスタムMCPトランスポート機構の完全な実装ガイド
  - **Azure Event Gridトランスポート**: サーバーレスのイベント駆動型トランスポート実装を包括的に解説
    - C#、TypeScript、Pythonの例とAzure Functionsとの統合
    - スケーラブルなMCPソリューションのイベント駆動型アーキテクチャパターン
    - Webhookレシーバーとプッシュベースのメッセージ処理
  - **Azure Event Hubsトランスポート**: 高スループットのストリーミングトランスポート実装
    - 低レイテンシのシナリオに対応するリアルタイムストリーミング機能
    - パーティショニング戦略とチェックポイント管理
    - メッセージのバッチ処理とパフォーマンスの最適化
  - <strong>エンタープライズ統合パターン</strong>: 本番環境に対応したアーキテクチャの例
    - 複数のAzure Functionsにまたがる分散MCP処理
    - 複数のトランスポートタイプを組み合わせたハイブリッドトランスポートアーキテクチャ
    - メッセージの耐久性、信頼性、エラー処理戦略
  - <strong>セキュリティと監視</strong>: Azure Key Vaultとの統合と可観測性のパターン
    - マネージドID認証と最小権限アクセス
    - Application Insightsのテレメトリとパフォーマンス監視
    - サーキットブレーカーとフォールトトレランスのパターン
  - <strong>テストフレームワーク</strong>: カスタムトランスポートの包括的なテスト戦略
    - テストダブルとモックフレームワークを用いた単体テスト
    - Azure Test Containersを用いた統合テスト
    - パフォーマンスおよび負荷テストに関する考慮事項

#### コンテキストエンジニアリング (05-AdvancedTopics/mcp-contextengineering/) - 新興のAI分野
- **README.md**: 新興分野としてのコンテキストエンジニアリングを包括的に解説
  - <strong>中核となる原則</strong>: 完全なコンテキスト共有、アクション判断の認識、コンテキストウィンドウの管理
  - **MCPプロトコルとの整合性**: MCPの設計がコンテキストエンジニアリングの課題にどう対処するか
    - コンテキストウィンドウの制限と段階的な読み込み戦略
    - 関連性の判断と動的なコンテキスト取得
    - マルチモーダルなコンテキスト処理とセキュリティ上の考慮事項
  - <strong>実装アプローチ</strong>: シングルスレッド型アーキテクチャとマルチエージェント型アーキテクチャ
    - コンテキストの分割と優先順位付けの手法
    - 段階的なコンテキスト読み込みと圧縮戦略
    - 階層型コンテキストアプローチと取得の最適化
  - <strong>測定フレームワーク</strong>: コンテキストの有効性を評価する新たな指標
    - 入力効率、パフォーマンス、品質、ユーザーエクスペリエンスに関する考慮事項
    - コンテキスト最適化の実験的アプローチ
    - 失敗分析と改善の手法

#### カリキュラムのナビゲーション更新 (README.md)
- <strong>モジュール構成の強化</strong>: 新しい高度なトピックを含めるようカリキュラム表を更新
  - コンテキストエンジニアリングを追加 (5.14) およびカスタムトランスポートの (5.15) 項目
  - すべてのモジュールで書式とナビゲーションリンクを統一
  - 現在のコンテンツ範囲を反映するよう説明を更新

### ディレクトリ構造の改善
- <strong>命名の標準化</strong>: 他の高度なトピックのフォルダーとの一貫性を保つため、「mcp transport」を「mcp-transport」に変更
- <strong>コンテンツの整理</strong>: 05-AdvancedTopics内のすべてのフォルダーで一貫した命名パターンを採用 (mcp-[topic])

### ドキュメント品質の強化
- **MCP仕様との整合性**: すべての新しいコンテンツで、現行のMCP Specification 2025-06-18を参照
- <strong>多言語の例</strong>: C#、TypeScript、Pythonによる包括的なコード例
- <strong>エンタープライズ重視</strong>: 全体を通じて本番環境に対応したパターンとAzureクラウド統合を採用
- <strong>ビジュアルドキュメント</strong>: アーキテクチャとフローを可視化するMermaid図

## 2025年8月18日

### ドキュメントの包括的な更新 - MCP 2025-06-18標準

#### MCPセキュリティのベストプラクティス (02-Security/) - 全面的な最新化
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: MCP Specification 2025-06-18に準拠して全面的に書き直し
  - <strong>必須要件</strong>: 公式仕様の明示的なMUST/およびMUST NOT要件を、わかりやすい視覚的な表示とともに追加
  - **12の中核的なセキュリティ対策**: 15項目のリストを、包括的なセキュリティ領域に再構成
    - 外部IDプロバイダーとの統合を含むトークンセキュリティと認証
    - 暗号要件を伴うセッション管理とトランスポートセキュリティ
    - Microsoft Prompt Shieldsとの統合を含むAI固有の脅威対策
    - 最小権限の原則に基づくアクセス制御と権限管理
    - Azure Content Safetyとの統合を含むコンテンツの安全性と監視
    - 包括的なコンポーネント検証を伴うサプライチェーンセキュリティ
    - PKCEの実装を含むOAuthセキュリティとConfused Deputyの防止
    - 自動化機能を備えたインシデント対応と復旧
    - 規制要件との整合性を備えたコンプライアンスとガバナンス
    - ゼロトラストアーキテクチャを含む高度なセキュリティ制御
    - 包括的なソリューションを含むMicrosoftセキュリティエコシステムとの統合
    - 適応型の対策による継続的なセキュリティの進化
  - **Microsoftのセキュリティソリューション**: Prompt Shields、Azure Content Safety、Entra ID、GitHub Advanced Securityとの統合ガイダンスを強化
  - <strong>実装リソース</strong>: 公式MCPドキュメント、Microsoftセキュリティソリューション、セキュリティ標準、実装ガイド別に包括的なリソースリンクを分類

#### 高度なセキュリティ制御 (02-Security/) - エンタープライズ実装
- **MCP-SECURITY-CONTROLS-2025.md**: エンタープライズグレードのセキュリティフレームワークで全面的に刷新
  - **9つの包括的なセキュリティ領域**: 基本的な制御から詳細なエンタープライズフレームワークへ拡充
    - Microsoft Entra IDとの統合による高度な認証と認可
    - 包括的な検証を備えたトークンセキュリティとトークンのパススルー防止
    - セッションハイジャックを防ぐセッションセキュリティ制御
    - プロンプトインジェクションとツールポイズニングを防ぐAI固有のセキュリティ制御
    - OAuthプロキシのセキュリティによるConfused Deputy攻撃の防止
    - サンドボックス化と分離によるツール実行のセキュリティ
    - 依存関係の検証を含むサプライチェーンセキュリティ制御
    - SIEM統合による監視と検知の制御
    - 自動化機能を備えたインシデント対応と復旧
  - <strong>実装例</strong>: 詳細なYAML設定ブロックとコード例を追加
  - **Microsoftソリューションとの統合**: Azureセキュリティサービス、GitHub Advanced Security、エンタープライズID管理を包括的に網羅

#### 高度なトピックのセキュリティ (05-AdvancedTopics/mcp-security/) - 本番環境に対応した実装
- **README.md**: エンタープライズセキュリティの実装向けに全面的に書き直し
  - <strong>現行仕様との整合性</strong>: 必須のセキュリティ要件を含むMCP Specification 2025-06-18に更新
  - <strong>認証の強化</strong>: 包括的な.NETおよびJava Spring Securityの例を含むMicrosoft Entra IDとの統合
  - **AIセキュリティの統合**: 詳細なPythonの例を含むMicrosoft Prompt ShieldsとAzure Content Safetyの実装
  - <strong>高度な脅威の緩和</strong>: 以下の包括的な実装例
    - PKCEとユーザー同意の検証によるConfused Deputy攻撃の防止
    - 対象者の検証と安全なトークン管理によるトークンのパススルー防止
    - 暗号学的バインディングと行動分析によるセッションハイジャックの防止
  - <strong>エンタープライズセキュリティの統合</strong>: Azure Application Insightsによる監視、脅威検知パイプライン、サプライチェーンセキュリティ
  - <strong>実装チェックリスト</strong>: 必須と推奨のセキュリティ制御を明確に区別し、Microsoftセキュリティエコシステムの利点を提示

### ドキュメント品質と標準への整合性
- <strong>仕様への参照</strong>: すべての参照を現行のMCP Specification 2025-06-18に更新
- **Microsoftセキュリティエコシステム**: すべてのセキュリティドキュメントで統合ガイダンスを強化
- <strong>実践的な実装</strong>: .NET、Java、Pythonによる詳細なコード例とエンタープライズパターンを追加
- <strong>リソースの整理</strong>: 公式ドキュメント、セキュリティ標準、実装ガイドを包括的に分類
- <strong>視覚的な表示</strong>: 必須要件と推奨プラクティスを明確に表示


#### 中核概念 (01-CoreConcepts/) - 全面的な最新化
- <strong>プロトコルバージョンの更新</strong>: 日付ベースのバージョン管理を採用した現行のMCP Specification 2025-06-18を参照するよう更新 (YYYY-MM-DD形式)
- <strong>アーキテクチャの改良</strong>: 現行のMCPアーキテクチャパターンを反映するよう、ホスト、クライアント、サーバーの説明を強化
  - ホストを、複数のMCPクライアント接続を調整するAIアプリケーションとして明確に定義
  - クライアントを、サーバーと1対1の関係を維持するプロトコルコネクターとして説明
  - ローカルとリモートの展開シナリオを踏まえてサーバーの説明を強化
- <strong>プリミティブの再構成</strong>: サーバーおよびクライアントのプリミティブを全面的に刷新
  - サーバープリミティブ：リソース (データソース)、プロンプト (テンプレート)、ツール (実行可能な関数) について、詳細な説明と例を掲載
  - クライアントプリミティブ：サンプリング (LLMの補完)、エリシテーション (ユーザー入力)、ロギング (デバッグ/監視)
  - 現行の探索 (`*/list`)、取得 (`*/get`)、実行 (`*/call`) のメソッドパターンに合わせて更新
- <strong>プロトコルアーキテクチャ</strong>: 2層アーキテクチャモデルを導入
  - データ層：ライフサイクル管理とプリミティブを備えたJSON-RPC 2.0基盤
  - トランスポート層：STDIO (ローカル) とSSEを備えたStreamable HTTP (リモート) のトランスポート機構
- <strong>セキュリティフレームワーク</strong>: 明示的なユーザー同意、データプライバシーの保護、ツール実行の安全性、トランスポート層セキュリティを含む包括的なセキュリティ原則
- <strong>通信パターン</strong>: 初期化、探索、実行、通知のフローを示すようプロトコルメッセージを更新
- <strong>コード例</strong>: 多言語の例を更新 (.NET、Java、Python、JavaScript) 現行のMCP SDKパターンに合わせて

#### セキュリティ (02-Security/) - 包括的なセキュリティの見直し  
- <strong>標準への整合性</strong>: MCP Specification 2025-06-18のセキュリティ要件に全面的に準拠
- <strong>認証の変遷</strong>: カスタムOAuthサーバーから外部IDプロバイダーへの委任への移行を文書化 (Microsoft Entra ID)
- **AI固有の脅威分析**: 最新のAI攻撃ベクトルへの対応を強化
  - 実例を含む詳細なプロンプトインジェクション攻撃シナリオ
  - ツールポイズニングの仕組みと「rug pull」攻撃パターン
  - コンテキストウィンドウのポイズニングとモデル混乱攻撃
- **MicrosoftのAIセキュリティソリューション**: Microsoftセキュリティエコシステムを包括的に網羅
  - 高度な検出、スポットライト、区切り文字の手法を備えたAI Prompt Shields
  - Azure Content Safetyの統合パターン
  - サプライチェーン保護のためのGitHub Advanced Security
- <strong>高度な脅威の緩和</strong>: 以下に対する詳細なセキュリティ制御
  - MCP固有の攻撃シナリオと暗号学的なセッションID要件を伴うセッションハイジャック
  - MCPプロキシのシナリオにおけるConfused Deputy問題と明示的な同意要件
  - 必須の検証制御を伴うトークンのパススルー脆弱性
- <strong>サプライチェーンセキュリティ</strong>: 基盤モデル、埋め込みサービス、コンテキストプロバイダー、サードパーティAPIを含むAIサプライチェーンの網羅を拡充
- <strong>基盤セキュリティ</strong>: ゼロトラストアーキテクチャやMicrosoftセキュリティエコシステムを含む、エンタープライズセキュリティパターンとの統合を強化
- <strong>リソースの整理</strong>: 種類ごとに包括的なリソースリンクを分類 (公式ドキュメント、標準、研究、Microsoftソリューション、実装ガイド)

### ドキュメント品質の向上
- <strong>体系化された学習目標</strong>: 具体的で実行可能な成果を示すよう学習目標を強化 
- <strong>相互参照</strong>: 関連するセキュリティトピックと中核概念のトピック間にリンクを追加
- <strong>最新情報</strong>: すべての日付と仕様へのリンクを現行の標準に合わせて更新
- <strong>実装ガイダンス</strong>: 両セクション全体に、具体的で実行可能な実装ガイドラインを追加

## 2025年7月16日

### READMEとナビゲーションの改善
- README.mdのカリキュラムナビゲーションを全面的に再設計
- 置き換え `<details>` タグを、より利用しやすい表形式に変更
- 新しい「フォルダーに代替レイアウトの選択肢を作成alternative_layouts」
- カード型、タブ型、アコーディオン型のナビゲーション例を追加
- 最新のファイルをすべて含めるようリポジトリ構成セクションを更新
- 明確な推奨事項を示すよう「このカリキュラムの使い方」セクションを強化
- MCP仕様へのリンクを正しいURLに更新
- コンテキストエンジニアリングのセクションを追加 (5.14) カリキュラム構成に

### 学習ガイドの更新
- 現行のリポジトリ構造に合わせて学習ガイドを全面的に改訂
- MCPクライアントとツール、および人気のMCPサーバーのセクションを追加
- すべてのトピックを正確に反映するようカリキュラムのビジュアルマップを更新
- すべての専門領域を網羅するよう高度なトピックの説明を強化
- 実際の例を反映するようケーススタディセクションを更新
- 包括的な変更履歴を追加

### コミュニティによる貢献 (06-CommunityContributions/)
- 画像生成用MCPサーバーに関する詳細情報を追加
- VSCodeでClaudeを使用する方法に関する包括的なセクションを追加
- Clineターミナルクライアントのセットアップと使用手順を追加
- 人気のあるクライアントの選択肢をすべて含めるようMCPクライアントのセクションを更新
- より正確なコードサンプルを使って貢献例を強化

### 高度なトピック (05-AdvancedTopics/)
- 一貫した命名で、すべての専門トピックのフォルダーを整理
- コンテキストエンジニアリングの資料と例を追加
- Foundryエージェント統合のドキュメントを追加
- Entra IDセキュリティ統合のドキュメントを強化

## 2025年6月11日

### 初版作成
- MCP for Beginnersカリキュラムの初版をリリース
- 10個の主要セクションすべての基本構成を作成
- ナビゲーション用のビジュアルカリキュラムマップを実装
- 複数のプログラミング言語で初期サンプルプロジェクトを追加

### はじめに (03-GettingStarted/)
- 最初のサーバー実装例を作成
- クライアント開発のガイダンスを追加
- LLMクライアントの統合手順を掲載
- VS Code統合のドキュメントを追加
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
- 追加した CODE_OF_CONDUCT.mdおよびSECURITY.md
- サポートを受けるためのガイダンスを記載したSUPPORT.mdを整備
- 予備的な学習ガイドの構成を作成

## 2025年4月15日

### 計画とフレームワーク
- MCP for Beginnersカリキュラムの初期計画を策定
- 学習目標と対象者を定義
- カリキュラムを10セクション構成として概説
- 例とケーススタディの概念的な枠組みを策定
- 主要なコンセプトに関する初期プロトタイプ例を作成

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->