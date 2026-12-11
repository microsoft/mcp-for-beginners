# MCPカリキュラム検証監査

> **2026年12月2日時点の履歴ベースライン:** この部分報告書では、
> 元の監査スナップショットとサンプル結果を保持しています。現在の移行状況
> 報告書でもセキュリティ審査でもありません。
> [修正報告書](./REMEDIATION_REPORT.md) では、その後の変更、現在の
> 検証範囲、および残るブロッカーを確認できます。付随資料は
> 別途 [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> として提出されており、相対リンクを利用するには当該PRの統合が必要です。
>
> **2026年12月3日訂正:** 調整監査による
> 各レコードの実際の状態の調査により、185件のレコードを含む両方のエクスポートには
> **未解決アラートが184件** (重大21件、高21件、中96件、低22件) と、中程度の
> アラートが1件含まれていることが判明しました。このアラートは監査前の10月23日にすでに修正済みでした。独立した
> ページネーション付きクエリでこれらの状態を確認しました。184件というプッシュ通知の数は
> 正しく、返されたレコードが185件であっても、未解決アラートが185件という意味ではありません。提案されたパッチによる未解決アラートの
> 解消は計上していません。以下では元の件数を
> 履歴上の報告値として保持しており、現在の状態を示す修正済み集計ではありません。
> [修正報告書](./REMEDIATION_REPORT.md) で最終的な照合結果を確認してください。
> 却下済みDependabot
> アラート、未解決のコードスキャンアラート、リポジトリアドバイザリはいずれも0件でした。
> この件数からスキャナーの適用範囲が確認できるわけではありません。シークレットスキャンは
> HTTP 404を返し、セキュリティ設定はHTTP 403/404を返したため、これらは
> 引き続き <strong>未検証</strong>. 未解決PR内のパッチは、実際に未解決アラートを解消したものではありません。

## エグゼクティブサマリー

**ステータス：部分的。セキュリティ審査ではありません.** この監査は、
`main` 時点の `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` を基準に2026年12月2日に開始しました。
2026. 生成された翻訳と翻訳済み画像は対象外です。
修正の説明は準備されたプルリクエストに関するものであり、すでに
統合された変更ではありません。 `main`.

現在の仕様は引き続き **2026-07-28**. テストした複数の例は
このリビジョンを使用しています。テストしたJavaScriptのうち8つの/TypeScriptサーバーは、依然として
2025-11-25をネゴシエートします。これらはレガシー互換性の例であり、現行プロトコルの
実装ではありません。

GitHubのページネーション付きスナップショットには、どちらも **未解決のDependabotアラートが185件含まれています。**.
アラートは却下されておらず、プルリクエストも統合されておらず、シークレットも
ローテーションされていません。シークレットスキャンにはアクセスできませんでした。コードスキャンアラートの
応答が空であっても、CodeQLがリポジトリをカバーしていることの証明にはなりません。

| 重大度 | 変更前の実数 | 変更後の実数 | 元の範囲からローカルで新たに外れたもの | 監査対象のmainですでに解消済み | ローカルで引き続き影響を受ける、またはアップグレードされていないもの |
|---|---:|---:|---:|---:|---:|
| 重大 | 21 | 21 | 4 | 2 | 15 |
| 高 | 45 | 45 | 36 | 0 | 9 |
| 中 | 97 | 97 | 89 | 1 | 7 |
| 低 | 22 | 22 | 20 | 0 | 2 |
| 合計 | 185 | 185 | 149 | 3 | 33 |

これらは **アラートインスタンス数であり、**, 一意の脆弱性の数ではありません。ローカルでの
範囲比較は、GitHub上での解決、新たな包括的アドバイザリスキャン、
または悪用可能性の証明ではありません。メンテナーが該当する変更を統合し、GitHubがアラートを再計算するまで、
GitHubの件数は変わりません。

アクセス制限付きの付随報告書には、185行のアラート登録簿、元の
バージョン比較と最終バージョン比較、アドバイザリ識別子、修正グループ、個別の
ブロッカー、および完全なインベントリが含まれています。認証済みアラートの生エクスポートと
編集済みのシークレットスキャン候補は、意図的に **この公開
リポジトリにはコミットしていません。これは**, に従ったものです。 [SECURITY.md](./SECURITY.md).
付随資料とコマンドの証跡は、監査セッションとともに保管されています。

## ベースライン

公式ソースを確認した日時： **2026-12-02 UTC**. パッケージのバージョンは
プロトコルのバージョンではなく、リリース告知もサンプルがビルドできる証明にはなりません。

| コンポーネント | 確認された最新の安定版 | ソースと補足事項 |
|---|---|---|
| MCP仕様 | 2026-07-28 | [仕様](https://modelcontextprotocol.io/specification), [リリース](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog)。ページネーション付きの完全なリリース履歴には、これより新しいリリースやRCはありませんでした。2026-07-28-RCは正式リリースより前です。 |
| Python `mcp` | 2.3.0 | [公式リリース](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)。Python 3.10以降。 |
| TypeScript分割SDK | 2.4.0 | [公式リリース](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0)。client、server、core、server-legacyは別々のパッケージです。Nodeアダプターのリリースは2.1.2です。 |
| TypeScriptモノリシック `@modelcontextprotocol/sdk` | 1.32.2 | [公式リリース](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2)。存在しないモノリシックSDK 2.4.0をインストールしないでください。 |
| C# `ModelContextProtocol` | 2.4.0 | [公式リリース](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0)。ここではランタイム実行を検証していません。 |
| Java SDK | 2.2.0 | [公式リリース](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [公式リリース](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0)。Spring AIと基盤となるJava SDKではバージョン番号が異なります。 |
| Rust `rmcp` | 3.12.1 | [公式リリース](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | 見つからず | 監査対象の英語モジュールに追跡対象のGo依存関係マニフェストは見つかりませんでした。 |
| MCP Inspector | 2.17.0リリース | [公式リリース](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0)。設定済みのnpmミラーが報告したのは2.16.0です。公開の一致状況とInspector 2.17.0の実行は <strong>未検証</strong>. |
| 認可 | 2026-07-28 | [公式の認可要件](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| セキュリティのベストプラクティス | 2026-07-28 | [公式セキュリティガイダンス](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## アラート登録簿

アクセス制限付きの登録簿には、ソース、
番号、GHSA/CVE、重大度と提示されたCVSSスコア、パッケージ、エコシステム、マニフェスト、
モジュール、影響範囲、修正版、依存関係とその範囲、
Dependabot PR、UTC日数で示した経過日数、ベースラインのバージョン、最終バージョン、および処置を含む、すべての未解決アラートの行があります。
欠落しているフィールドには <strong>未検証</strong>, と記載し、推測で補っていません。

エクスポートには、未解決および却下済みのDependabotアラート、未解決の
コードスキャンアラート、リポジトリアドバイザリの全ページが含まれています。両方のスナップショットで次の結果が返されました。

| ソース | 確認結果 |
|---|---|
| 未解決のDependabotアラート | 185件：npm 179件、pip 2件、Rust 4件 |
| 却下済みDependabotアラート | 0 |
| 未解決のコードスキャンアラート | 0件。スキャナーの有効化と言語のカバレッジは未検証 |
| 未解決のシークレットスキャンアラート | **未検証：HTTP 404**, 無効またはアクセス不可 |
| リポジトリのセキュリティアドバイザリ | 0 |
| 未解決のDependabot PR | 0件。レビューまたはマージ対象のDependabot PRはありません |

3件の未解決アラートは、監査対象の `main` ロックファイルに対して古い状態です。
アクセス制限付きの付録には正確な証跡が記録されており、
却下を検討する前に再計算することを推奨しています。これらは `inaccurate` 今回の修正による解消として計上していません。
それ以外の未解決グループには、担当者の役割、明示的なブロッカー、
および暫定的な緩和策が定められています。リポジトリによる個人担当者の割り当てはありません。

### 準備されたプルリクエスト

| 対象範囲 | プルリクエスト | 元のアラートのうち新たに対処した件数 | 制限事項 |
|---|---|---:|---|
| モジュール02のnpm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | 認証テストは12件すべて成功しました。npm-auditで問題がないという主張ではありません。 |
| モジュール03のnpmと計算機 | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | プレースホルダーのテストコマンド2件が失敗します。basic-hostのクリーンインストールはブロックされており、レガシーSDKの移行は未完了です。 |
| モジュール10のラボ用ロックファイル | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | すでにパッチ適用済みだった孤立したロックエントリー2件も削除しました。外部のGit/desktopアクションは実行していません。 |

ネイティブのパッケージマネージャーによる依存関係解決を使用しました。変更のないnpm成果物の既存のSHA512整合性値は
維持しました。Pythonのロックファイルでは元の
公開成果物URLとハッシュを維持しており、依存関係グラフはネイティブな `uv`
再生成結果と一致しています。ミラー固有のレジストリURLは意図的に導入していません。
モジュール04では依存関係に実質的な変更はありません。更新を試みましたが、
残るアラートは解消されませんでした。

## インベントリ

静的インベントリには、 **サンプル候補のルートが77個、/ラボのルートと** 依存関係マニフェストが含まれます。 **46
モジュール00から12に** わたります。一部のルートは包括的な
レッスンまたは埋め込みコードのラボであり、77個すべてが個別に実行可能な
アプリケーションであるという主張や、すべてのコードフェンスを網羅した列挙ではありません。

<!-- audit:inventory-summary -->

| 検出された種類 | 候補ルート数 |
|---|---|
| C# | 10 |
| C#、Java、Python、Rust、TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/埋め込みスニペット | 16 |
| ノートブック | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

アクセス制限付きのインベントリには、要求されたルートごとのフィールドが記載されています。モジュール、パス、
言語、宣言されたランタイム、MCP SDKの宣言と、利用可能な場合は解決済みバージョン、
言及されたプロトコルバージョンと確認されたプロトコルバージョン、トランスポートの兆候、認証の
レビュー状況、テストの検出状況、READMEの/実行手順レビュー状況、重大度別のアラート件数です。
キーワードの一致は、適切な認可やトランスポート動作の証明ではないことを明記しています。
。

### バージョン固定と互換性の判断

- 認証サンプルで現在使用されているモジュール型TypeScriptパッケージはSDK 2.4.0に解決されます。
  そのマニフェストのバージョン範囲は、この安定版系列と互換性があります。
- テスト済みのモノリシックSDK 1.xの例はレガシーのままです。
  インポート、API、マニフェスト、クライアント、プロトコルチェックをまとめて移行するまでは、ラベルを維持してください。
  TypeScriptビルドの成功だけでは不十分です。
- ケーススタディのPython `<2` 上限はChainlitとの/Semantic Kernel
  互換性を保護します。制約を付けた新たな依存関係解決は成功しました。 `pip-audit`。上限を取り除くことは、
  統合を実際に試さない限り <strong>未検証</strong>.
- です。 `rmcp` Rustの2.1.0の宣言は安定版3.12.1より遅れています。Spring
  AI 2.0.2を使用するJavaの例は2.1.0より遅れています。これらの制約下での互換性と修正には、
  不足しているツールチェーンが必要です。未検証のメジャーアップグレードは適用していません。
- C# の宣言は2.4.0で、確認されたSDKベースラインと一致しますが、パッケージの復元、
  ビルド、テスト、プロトコル実行は依然として <strong>未検証</strong>.
- です。Inspectorの依存関係には、古いSDKコンポーネントとプレリリース版SDKコンポーネントが含まれます。
  ミラーとの相違があるため、最新のInspectorがインストールされたとは断言できません。

アクセス制限付きの付録には、ソース行ごとのバージョン固定インデックスと判断を記載しています。
文章中での言及を、依存関係の強制的な上限として自動的に扱うことはありません。

## 仕様への適合性

以下のステータスは、 <strong>引用した証拠</strong>, に適用されるものであり、
リポジトリ内のすべての出現箇所に適用されるわけではありません。ドキュメントが正確であることと、ランタイムが仕様に適合することは別です。

<!-- audit:conformance -->

| 要件 | 評価 | ファイル/行の証拠 | 補足事項 |
|---|---|---|---|
| ステートレスなコアとリクエストメタデータ | ガイドの記述は正確ですが、コードにはレガシー版が残っています | `01-CoreConcepts/mcp-2026-07-28.md:73` | 最新のPythonでは探索チェック7件が成功しました。テストしたJSの8つの/TSターゲットは、依然としてレガシーのハンドシェイクを使用しています。 |
| 探索とバージョンエラー | ガイドとテスト済みの最新サブセットでは正確 | `01-CoreConcepts/mcp-2026-07-28.md:73` | 7つのターゲットが、未サポートのバージョンを-32022で拒否しました。 |
| ルーティングヘッダーと削除されたGET/再開可能性 | ガイドの記述は正確ですが、他のHTTPサンプルは未検証 | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | 認証HTTPテストは成功しました。リポジトリ全体を対象とするHTTP適合性の確認はありません。 |
| MRTRの入力リクエストとレスポンス | 誤った例を修正しました | `01-CoreConcepts/mcp-2026-07-28.md:106` | 例ではmethod/paramsとオブジェクトスキーマを使用するようになりました。InputRequiredResultはMCP 2.3.0の型に照らして検証済みです。 |
| 必須のresultType | 説明を追加し、テスト済みのサブセットで正しいことを確認しました | `01-CoreConcepts/mcp-2026-07-28.md:135` | 観測した最新のスモークテスト成功レスポンスには、すべてcompleteが含まれています。 |
| 削除されたpingとlogging/setLevel | 説明を追加しました | `01-CoreConcepts/mcp-2026-07-28.md:151` | リクエストごとのログレベルを文書化しました。これらのメソッドがないことは網羅的にはテストしていません。 |
| タスクと拡張機能 | ガイドの記述は正確です。学習ガイドのラベルも修正しました。 | `01-CoreConcepts/mcp-2026-07-28.md:170` | 試験的なTasks統合は完全には実行していません。 |
| キャッシュフィールドと決定的なリスト | 不完全な説明を修正し、テスト済みのサブセットで確認しました | `01-CoreConcepts/mcp-2026-07-28.md:144` | 最新のキャッシュ可能なスモークテストレスポンスを確認しました。同一プロセス内では、ツールリストの順序は繰り返し保持されました。 |
| リソース不在エラー-32602 | ガイドの記述は正確ですが、ランタイムのエラーカバレッジは未検証 | `01-CoreConcepts/mcp-2026-07-28.md:225` | すべてのサーバーでリソース不在時の分岐を実行したとは主張していません。 |
| 3.14 サンプリング | 廃止通知と代替手段は適切 | `03-GettingStarted/14-sampling/README.md:4` | プロバイダーを利用する代替呼び出しは、認証情報がない場合 UNVERIFIED。 |
| 5.4 ルート | 廃止通知と代替手段は適切 | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | ルートはアクセス制御の仕組みではないことを明記。 |
| 5.6 サンプリング | 廃止通知と代替手段は適切 | `05-AdvancedTopics/mcp-sampling/README.md:4` | チューニング/プロバイダーの例は網羅的に実行していない。 |
| 明示的な呼び出し間ハンドル | ガイド内の記述は適切。認可に関する説明を追加。 | `01-CoreConcepts/mcp-2026-07-28.md:93` | 呼び出し元との紐付け、操作ごとの認可、有効期限、取り消しを文書化。 |
| ホスト/クライアント/サーバー/モデルの用語 | サンプリングした主要な定義では適切。全体的なレビューは UNVERIFIED | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | ホストはクライアントコンポーネントを作成する。モデルの意図だけでは、MCP トランスポートの実装にはならない。 |

<!-- /audit:conformance -->

7つの Python ターゲットで 2026-07-28 のディスカバリーを受け入れ、未対応の
バージョンを拒否した。一方 `-32022`では8つの JavaScript/TypeScript ターゲットが従来の方式をネゴシエートした。
繰り返し `tools/list` リクエストは、テストした各プロセス内で安定した順序だった。
これは、インスタンス間での順序や、すべての
適合性スイートのシナリオを証明するものではない。

## サンプル結果

**PASS** 以下の PASS は、該当するチェックに合格したことを意味し、要求されたすべての
エンドツーエンドのシナリオに合格したことを意味しない。 **FIXED** 再現された不具合が修正されたことを示す。
不具合。 **FAIL** 実行したチェックが失敗したことを意味する。 **BLOCKED** 必要な
テスト範囲が不十分であることを意味する。ルートごとの完全なマトリックスを以下に示す。

<!-- audit:sample-results -->

| ルート | 実行したチェック | ステータス | 補足 |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm バンドル PASS | BLOCKED | ビルドと/インストールのチェックは合格。サンプル全体の/統合テスト範囲は依然として不十分 |
| `03-GettingStarted/01-first-server/solution/dotnet` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/01-first-server/solution/java` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/01-first-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | stdio のスモークテストに合格。README の完全な/クラウド/HTTP 検証ではない |
| `03-GettingStarted/01-first-server/solution/rust` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/01-first-server/solution/typescript` | npm バンドル PASS、stdio PASS (2025-11-25) | BLOCKED | stdio のスモークテストに合格。README の完全な/クラウド/HTTP 検証ではない |
| `03-GettingStarted/02-client` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/02-client/solution/dotnet` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/02-client/solution/java` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/02-client/solution/python` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/02-client/solution/rust` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/02-client/solution/server` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/02-client/solution/typescript` | npm バンドル PASS、stdio PASS (2025-11-25) | BLOCKED | stdio のスモークテストに合格。README の完全な/クラウド/HTTP 検証ではない |
| `03-GettingStarted/03-llm-client/solution/dotnet` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/03-llm-client/solution/java` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/03-llm-client/solution/python` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/03-llm-client/solution/rust` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm バンドル PASS、stdio PASS (2025-11-25) | BLOCKED | stdio のスモークテストに合格。README の完全な/クラウド/HTTP 検証ではない |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | stdio のスモークテストに合格。README の完全な/クラウド/HTTP 検証ではない |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm バンドル PASS、stdio PASS (2025-11-25) | BLOCKED | stdio のスモークテストに合格。README の完全な/クラウド/HTTP 検証ではない |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/06-http-streaming/solution/python` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/10-advanced/code/python` | stdio PASS (2026-07-28) | BLOCKED | stdio のスモークテストに合格。README の完全な/クラウド/HTTP 検証ではない |
| `03-GettingStarted/10-advanced/code/typescript` | npm バンドル FAIL | FAIL | ビルドは成功。宣言されたテストは失敗するプレースホルダー |
| `03-GettingStarted/11-simple-auth/code/basic/python` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm バンドル PASS | BLOCKED | ビルドと/インストールのチェックは合格。サンプル全体の/統合テスト範囲は依然として不十分 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm バンドル PASS | BLOCKED | ビルドと/インストールのチェックは合格。サンプル全体の/統合テスト範囲は依然として不十分 |
| `03-GettingStarted/11-simple-auth/solution/python` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm バンドル PASS | BLOCKED | ビルドと/インストールのチェックは合格。サンプル全体の/統合テスト範囲は依然として不十分 |
| `03-GettingStarted/14-sampling/code/python` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/14-sampling/solution/python` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm バンドル FAIL | FAIL | ビルドは成功。宣言されたテストは失敗するプレースホルダー |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm バンドル FAIL | BLOCKED | 必要なミラー成果物を入手できず、クリーンインストールが阻まれた |
| `03-GettingStarted/samples/csharp/src` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/samples/java/calculator` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/samples/javascript` | npm バンドル PASS、stdio PASS (2025-11-25) | FIXED | 再現した stdout プロトコルの障害を修正。算術演算とゼロ除算の回帰テストに合格 |
| `03-GettingStarted/samples/python` | stdio PASS (2026-07-28)。2件の pytest テストと直接のプロトコル/関数チェックに合格 | PASS | Calculator の stdio チェックに合格。一般的な適合性認証ではない |
| `03-GettingStarted/samples/rust` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `03-GettingStarted/samples/typescript` | npm バンドル PASS、stdio PASS (2025-11-25) | FIXED | 再現した stdout プロトコルの障害を修正。算術演算とゼロ除算の回帰テストに合格 |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `04-PracticalImplementation/samples/java/containerapp` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `04-PracticalImplementation/samples/javascript` | npm バンドル PASS、stdio PASS (2025-11-25) | BLOCKED | stdio のスモークテストに合格。README の完全な/クラウド/HTTP 検証ではない |
| `04-PracticalImplementation/samples/python` | stdio PASS (2026-07-28) | BLOCKED | stdio のスモークテストに合格。README の完全な/クラウド/HTTP 検証ではない |
| `04-PracticalImplementation/samples/typescript` | npm バンドル PASS、stdio PASS (2025-11-25) | BLOCKED | stdio のスモークテストに合格。README の完全な/クラウド/HTTP 検証ではない |
| `05-AdvancedTopics` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `05-AdvancedTopics/mcp-oauth2-demo` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `05-AdvancedTopics/web-search-mcp` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `08-BestPractices/reliability-sidecars/python` | unittest の6ケースに合格 | PASS | 文書化されたローカル信頼性テストを実施。ホストされたサービスとの統合は主張していない |
| `09-CaseStudy/docs-mcp/solution/python` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio PASS (2026-07-28) | BLOCKED | stdio のスモークテストに合格。README の完全な/クラウド/HTTP 検証ではない |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm バンドル PASS | BLOCKED | ビルドと/インストールのチェックは合格。サンプル全体の/統合テスト範囲は依然として不十分 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOCKED (2026-07-28) | BLOCKED | ディスカバリーと/モックの天気機能は成功。外部の Git および VS Code ツールは意図的に呼び出していない |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm バンドル PASS | BLOCKED | ビルドと/インストールのチェックは合格。サンプル全体の/統合テスト範囲は依然として不十分 |
| `11-MCPServerHandsOnLabs/00-Introduction` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `11-MCPServerHandsOnLabs/01-Architecture` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `11-MCPServerHandsOnLabs/02-Security` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `11-MCPServerHandsOnLabs/03-Setup` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `11-MCPServerHandsOnLabs/04-Database` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | ランタイム UNVERIFIED。静的な一覧のみ | BLOCKED | README のみを使ったクリーンなセットアップ、ランタイム、/ツール呼び出し、または統合を十分に実施できていない |
| `11-MCPServerHandsOnLabs/06-Tools` | ランタイム未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、ランタイム/ツール呼び出し、または統合を完全には実行していない |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | ランタイム未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、ランタイム/ツール呼び出し、または統合を完全には実行していない |
| `11-MCPServerHandsOnLabs/08-Testing` | ランタイム未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、ランタイム/ツール呼び出し、または統合を完全には実行していない |
| `11-MCPServerHandsOnLabs/09-VS-Code` | ランタイム未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、ランタイム/ツール呼び出し、または統合を完全には実行していない |
| `11-MCPServerHandsOnLabs/10-Deployment` | ランタイム未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、ランタイム/ツール呼び出し、または統合を完全には実行していない |
| `11-MCPServerHandsOnLabs/11-Monitoring` | ランタイム未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、ランタイム/ツール呼び出し、または統合を完全には実行していない |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | ランタイム未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、ランタイム/ツール呼び出し、または統合を完全には実行していない |

<!-- /audit:sample-results -->

### コマンドと観測された出力

| チェック項目 | コマンド | 観測された証拠 |
|---|---|---|
| npmプロジェクトのチェック | 17プロジェクトそれぞれで実施： `npm ci --ignore-scripts --no-audit --no-fund`宣言されているビルド、存在する場合は宣言されたテスト | 14個のコマンド一式は成功、3個は失敗。ほとんどのプロジェクトにはテストがない。ライフサイクルスクリプトは意図的に無効化したため、READMEに記載されたセットアップ手順をすべて文字どおり実行したわけではない。 |
| Calculatorの回帰テスト | JavaScript `npm test`; TypeScript `npm test` ビルド後に共通テストを実行 | 両方とも成功。修正前は、標準出力の起動メッセージによってJSONの解析に失敗していた。4つすべての算術ツールとゼロ除算を確認。 |
| TypeScript認証 | `npm run build` および `npm test` | ビルドと12件のテストが成功。外部認可プロバイダーによるサインインは実施していない。 |
| Python Calculator | `python -m pytest -q`; 既存の `test_calculator.py` | 2件のpytestテストと直接のプロトコル/関数チェックが成功。 |
| 信頼性サイドカー | `python -m unittest discover` そのサンプルディレクトリ内 | 失敗時の/再起動/と並行処理のケースを含む6件のテストが成功。 |
| 標準入出力プロトコルのスモークテスト | セッションごとに `smoke-stdio.py` 各サーバーを起動し、JSON-RPCを送信 | 14件成功、1件ブロック。検出またはレガシー初期化、ツール一覧の再取得、レビュー済みの安全なツール呼び出し、公開されたリソース/テンプレートとプロンプトを実行した。必須の最新の `resultType` フィールドとキャッシュのフィールドを確認。 |
| Python構文 | 追跡対象の英語Pythonファイルをすべて解析 `ast.parse` | 39ファイルを解析。これはランタイムの正しさを証明するものではない。 |
| ラボのロックファイル復元 | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | 最終的な正規ロックファイルを両方とも復元。各38パッケージ。スモークテストでは、これらのラボ環境をそのまま使用した。 |

高度なTypeScriptおよびMCP Appsのmy-appプロジェクトはビルドできるが、宣言された
テストスクリプトは失敗するプレースホルダー。basic-hostは、設定されたミラーが必須アーティファクトに対して404を返すため、クリーンな
インストールを完了できない。
これらの失敗を黙って取り除いたり、サンプルを完全にテスト済みと呼んだりしないこと。

分離された監査ツールではNode 24.23.0とPython 3.13.14を使用。ホスト
には.NETランタイムはあったが.NET SDKはなく、Javaの/MavenまたはRustの/Cargoツールチェーンもなかった。
これらのビルド、テスト、ネイティブスキャナー、ライブプロトコルチェックは <strong>未検証</strong>.
共有マシン上でグローバルなランタイム変更は行っていない。

クラウド依存コード、モデルの廃止/デプロイの可用性、Azure
構成、実際のOAuthプロバイダーフロー、データベースのRLS分離、VS Codeでの
操作、および認証テスト以外のHTTP動作は引き続き <strong>未検証</strong>.
認証情報は提供されていない。デプロイ用エイリアスを
正規モデルIDと見なしてはならない。すべてのREADMEのコード例をコンパイルしたり、
実装と照合したりしたわけではなく、すべてのラボに不足しているスモークテストを追加したわけでもない。

## セキュリティ上の所見

### コンテンツレビュー

この [セキュリティガイドのソース](./02-Security/mcp-security-best-practices.md)
では、トークンのオーディエンス検証、パススルーを行わないこと、呼び出し元に紐づくハンドル、
最小権限、入力境界、ツール定義の変更、プロキシの同意について、すでに説明している。
この [認証サンプル](./02-Security/samples/cimd-dcr-auth/README.md) では、
リソースサーバーの検証とクライアントの/認可サーバーの責務を区別し、
CIMDを優先し、PKCEとSSRF対策を記載しており、JWTと
スコープのテストも実施済み。これらの所見は、すべてのセキュリティ関連コード例を完全にレビューしたという意味ではない。

<!-- audit:security-coverage -->

| トピック | 評価 | ファイル/行の根拠 |
|---|---|---|
| OAuth 2.1 / PKCE | 認証セットアップに記載あり。実際のプロバイダーフローは未検証 | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| 保護対象リソースのメタデータとリソースインジケーター | 認証ガイダンスに記載あり。プロバイダー間の相互運用性は未検証 | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| オーディエンス検証 / パススルーを行わない | 記載あり。JWT/スコープテストは認証サンプルで成功 | `02-Security/mcp-security-best-practices.md:42` |
| RFC 9207のissuer検証 | issuer欠落時の条件付きルールを修正。クライアントのブラウザーフローは未検証 | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMDを優先 / DCRは非推奨 | 記載あり。方式の分類をテスト済み | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| 混乱した代理人 | 記載あり。プロキシ実装全体は未検証 | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | 認可サーバーの責務として文書化。実装の網羅性は未検証 | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| セッションとハンドルの乗っ取り | ハンドルについては記載あり。保持されているすべてのレガシーセッションは未検証 | `02-Security/mcp-security-best-practices.md:56` |
| プロンプトインジェクション、汚染、ラグプル | 境界/メタデータ変更の制御は記載あり。有効性は未検証 | `02-Security/mcp-security-best-practices.md:76` |
| 最小権限と入力検証 | 記載あり。埋め込まれたすべての例で実施されている証拠ではない | `02-Security/mcp-security-best-practices.md:83` |
| ループバック / Origin / DNSリバインディング | すべてのHTTP例について未検証 | `03-GettingStarted/11-simple-auth/README.md:235` |
| シークレットの取り扱いとトークン/PIIのログ記録 | スキャナーのカバレッジは部分的。履歴とすべてのログ経路は未検証 | `02-Security/mcp-security-best-practices.md:45` |
| Entra IDとデータベースRLS | 選択したテキストを確認。テナント分離と実際のIDフローは未検証 | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

修正された説明文では、条件付きの欠落時`iss` 拒否、
完全性が保護されたMRTR状態、およびすべてのハンドル操作での認可について説明している。
データベース、高度なOAuth、Entra ID、その他の大規模な埋め込み例は、
引き続きランタイムでの確認と行ごとの意味レビューが必要。
すべての認可、シェル、SQL、ファイルパス、Origin、トークンのログ記録、またはPIIの取り扱いが
安全であるとは主張しない。

### コードレビューの対象範囲

この環境で利用可能なセキュリティレビュー用ヘルパーは、変更された
ファイルのみを受け付け、初期差分が空の場合のベースラインレビューを拒否した。そのため、
空の差分に対する応答は <strong>ベースラインの脆弱性評価では</strong> ない。
ここでは、新たに確認されたベースラインのソースコード脆弱性を独立に特定したとは主張しない。

| # | 深刻度 | ファイル | 行 | 脆弱性 | 確信度 |
|---|----------|------|-------|---------------|------------|

空の表は、 **ベースラインレビューが不完全であることを示し、**, リポジトリのリスクがゼロであることを示すものではない。
既知の依存関係アラートは、制限付きアラート登録簿にすべて列挙されている。
機密性が高い可能性のあるソースコードの所見は、公開課題ではなくMSRCの手順に従うこと。

### 依存関係およびシークレットのスキャナー

| スキャナー | 結果 | カバレッジの制限 |
|---|---|---|
| `npm audit --package-lock-only --json` | 17個すべてのnpmマニフェストで試行。設定された監査サービスでHTTP 429が発生し、広範囲にブロックされた | その後、認証プロジェクトの監査には成功したが、未解決の既知のアドバイザリが引き続き報告されている。レジストリへの直接アクセスはTLSエラーで失敗。失敗は脆弱性ゼロを意味しない。新しいアドバイザリのカバレッジは未検証。 |
| `pip-audit` | Pythonマニフェスト5件すべての/解決対象に既知の脆弱性なし | Calculator環境、高度なrequirements、制約付きケーススタディのrequirements、および凍結されたラボ環境2つの正確な環境。ツールの古いpipは分離環境内でアップグレードして再監査した。ここで示すのは、新規解決または正確な環境のチェックであり、特定したとおりのもので、過去のロックファイルすべてをスキャンしたわけではない。 |
| NuGetネイティブスキャン | <strong>未検証</strong> | `dotnet list package --vulnerable --include-transitive` SDKがないため実施できない。 |
| OWASP dependency-check | <strong>未検証</strong> | Java/Mavenツールがない。 |
| `cargo audit` | <strong>未検証</strong> | Rust/Cargoツールがない。Rustのアラート4件は引き続き文書化されている。 |
| `govulncheck` | 該当なし | Goマニフェストは検出されなかった。 |
| Gitleaks 8.30.1 | 作業ツリー内の候補3件（値は伏せ字） | 非公開のトリアージにより、秘密情報ではないシェル置換が1件と、期限切れのドキュメント用JWTが2件特定された。署名の有効性と、これらのトークンが現在も受け入れられるかは未検証。いずれも有効な認証情報とは確認されていない。生成された翻訳、依存関係、ビルド成果物は対象外。Git履歴はスキャンしていない。 |

完了した追加スキャンでは、現在の登録簿に記載されたもの以外に、新たに確認されたアプリケーション関連アドバイザリはなかった。
ネイティブスキャンが不完全であるため、これが
GitHubがすべての問題を検出した証拠ではない。候補が実際の認証情報である場合は、漏えいしたものとして扱うこと。
所有者は直ちにローテーションし、履歴を書き換えるかどうかを判断すること。
トークンの値を課題、PR、またはこのレポートに転載しないこと。

### リポジトリのセキュリティ設定

設定は確認したのみで、変更はしていない。

| 設定 | 観察結果 | 推奨アクション |
|---|---|---|
| Dependabotアラート | 現在のアラート185件への読み取りアクセスは可能。設定エンドポイントはHTTP 404 | 管理者は設定を確認し、マージ後に再計算を許可すること。 |
| セキュリティ更新 | **未検証：HTTP 404** | 管理者による確認が必要。Dependabot PRが開かれていないことは、更新が無効である証拠にはならない。 |
| バージョン更新 | 追跡対象の `.github/dependabot.yml` または `.yaml` が見つからない | メンテナーのレビュー後、すべてのマニフェストディレクトリとエコシステムを対象に追加する。 |
| CodeQLのデフォルトセットアップ/言語 | **未検証：HTTP 403**, 管理者権限が必要。追跡対象のCodeQLワークフローは見つからなかった | 存在する言語について、実際の構成とカバレッジを確認する。 |
| シークレットスキャン/プッシュ保護 | <strong>未検証</strong>: アラートエンドポイントは404。リポジトリのセキュリティ設定は応答に含まれなかった | 管理者は、機能が無効なのか、アクセス権限が不足しているのかを区別する必要がある。 |
| 非公開の脆弱性報告 | APIは明示的に `enabled: false` | と返した。ポリシーをメンテナーに確認すること。文書化された報告先はMSRC。承認なしに競合する報告経路を有効にしないこと。 |

## ドキュメントの問題

リンクチェッカーが解析したのは **英語のMarkdownファイル158件で、**, 検出したのは **ローカル
リンクの出現599件<strong> および </strong>外部URLの一意なターゲット601件。** 新しいレポートの前に確認した。
既存のローカルパス583件と、パス欠落16件を検出した。外部リンクの
結果は、到達可能530件、HTTP 404が34件、/GETで確認した410候補、
未検証のHTTP応答27件、ネットワーク障害9件、例で使用されていたローカルURLの/スキップ1件だった。
認証が必要な場合やコンテキストに依存する場合、404でもリソースが廃止されたとは限らない。

<!-- audit:links -->

| ソース | ターゲット | 検出結果 |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | パスが見つからない (4か所) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | パスが見つからない (2か所) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | パスが見つからない (2か所) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | パスが見つからない (4か所) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | パスが見つからない (2か所) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | パスが見つからない (2か所) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GETで404。代替先は未検証 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GETで404。代替先は未検証 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GETで404。代替先は未検証 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GETで404。代替先は未検証 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GETで404。代替先は未検証 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GETで404。代替先は未検証 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GETで404。代替先は未検証 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GETで404。代替先は未検証 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GETで404。代替先は未検証 |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GETで404。代替先は未検証 |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GETで404。代替先は未検証 |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GETで404。代替先は未検証 |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GETで404。代替先は未検証 |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GETで404。代替先は未検証 |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404；置換先未検証 |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404；置換先未検証 |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404；置換先未検証 |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404；置換先未検証 |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404；置換先未検証 |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404；置換先未検証 |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404；置換先未検証 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404；置換先未検証 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404；置換先未検証 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404；置換先未検証 |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404；置換先未検証 |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404；置換先未検証 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404；置換先未検証 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404；置換先未検証 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404；置換先未検証 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404；置換先未検証 |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404；置換先未検証 |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404；置換先未検証 |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404；置換先未検証 |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404；置換先未検証 |

<!-- /audit:links -->

生のHTMLリンク、見出しアンカー、動的に生成されるURL、および
フェンス付きの例に含まれるURLは網羅的に確認していない。制限付きの証拠には
すべてのURL/ソースマッピングが保持されている。確認を通すためだけに置換URLを推測したわけではない
。

ルートREADMEと学習ガイドにこの監査へのリンクを追加し、レガシーサンプルと現在のSDK利用可否を区別した。
変更履歴にはこれらの修正を記録している。
2つの計算機のREADMEには、実際のレガシープロトコル、テスト、および
stderr要件を記載した。その他のスニペットとカリキュラム全体の表は、変更されたすべての依存関係と
網羅的に照合されてはいない。

PR #1279により、first-server、client、およびLLM-clientのTypeScript READMEに記載された
最低Node.jsバージョンが20に引き上げられた。Node.js 18との互換性をうたうのではなく、ロック済みのHonoアダプターに合わせている。
これらのプロジェクトでロックされているNodeエンジンの範囲はすべて
20.0.0を受け入れる。これはメタデータの確認であり、Node.js 20での実行ではない。

## 優先度付きの修正対応

| 優先度 | 対応内容 | 担当モジュール/役割 | 工数 |
|---|---|---|---|
| 重大 | 対象を絞った3件のPRをレビューしてマージし、その後アラートを再照会する。自動的に解消されると想定しないこと | モジュール02、03、10のメンテナー | M |
| 重大 | 残るアドバイザリーグループを解決し、影響を受けるすべての経路を検証する。阻害要因は制限付き台帳に記載 | モジュール03、04、10およびRustサンプルのメンテナー | L |
| 高 | シークレット候補とアクセス不能なシークレットスキャンアラートを非公開でトリアージし、実際の認証情報が特定された場合にのみローテーションする | リポジトリのセキュリティ責任者、認証情報の所有者 | M |
| 高 | ベースラインのソースセキュリティレビュー、ネイティブエコシステムのスキャン、HTTPチェック、クラウド/データベースのチェック、およびREADMEのみのクリーンインストールを完了する | すべてのサンプルの所有者 | L |
| 高 | レガシーSDKサンプルをプロトコルレベルの回帰テストとともに移行し、検証が済むまでは明示的なレガシー表示を維持する | モジュール03、04、09、10 | L |
| 中 | 失敗するプレースホルダーテストを置き換え、不足しているスモークテストを追加する。サンプルごとの実行証跡を完成させる | モジュール03および残りのラボ | L |
| 中 | 正当な却下を行う前に、デフォルトブランチの依存関係グラフと照合して、古いアラート3件を再確認する | リポジトリのセキュリティ管理者 | S |
| 中 | セキュリティ設定を確認し、メンテナーのレビューのもとでバージョン更新のカバレッジを追加する | リポジトリ管理者 | M |
| 低 | 確認済みのローカルリンクを修復し、外部の404候補に対する置換先を検証する | モジュール02から12およびルートナビゲーション | M |
| 低 | 承認済みの英語ソースの変更がマージされた後に翻訳を再生成する | 翻訳自動化の担当者 | S |

## 人による判断事項

- 未解決のアラートグループと未完了のサンプルに責任を持つ担当者を割り当てる
  実行を担当する。本文書の担当役割は、個人名の割り当てではない。
- レガシー教材を維持するか、十分に検証されたSDK移行に予算を充てるかを決定する。
- 利用できないパッチ済みアーティファクトへのアクセスを復旧するか、互換性レビュー後にサポート対象の
  代替品を選ぶ。証明書チェックを回避してはならない。
- 制限付きの適用可能性に関する
  証拠を確認した後にのみ、アラートを却下するか判断する。ここでは却下していない。
- シークレット候補が本物であれば、ローテーションし、履歴の書き換えが必要か判断する。
  認証情報のローテーションや、履歴を破壊する操作は試みていない。
- 管理者にアクセス不能なスキャナー設定を確認してもらい、
  MSRCポリシーのもとで非公開レポート機能が無効になっていることが意図的か判断してもらう。
- 承認済みのクラウド/データベースのテスト環境と認証情報を
  安全な経路で提供し、残る実環境での検証を可能にする。

## 証拠と判定

監査セッションには、タイムスタンプ付きの変更前後のアラート/エクスポート、APIエラー、
公式リリースメタデータ、インベントリとピンのJSON、npmコマンドのログ、
`pip-audit` 出力、標準入出力の正確なリクエストチェック結果、リンクチェック結果、および
編集済みのGitleaksレポートが保持されている。制限付きの補足資料では、これらのアーティファクトを参照しつつ、
認証情報や認証済みセキュリティ記録の生データをコミットしていない。

**最新のMCP仕様への準拠：一部。すべてのサンプルが動作するか：
確認されていない。セキュアか：確認されていない.** ベースラインは最新であり、
特定された教材および計算機の不具合は修正済みだが、確認されたサーバーのうち8つは
レガシープロトコルを使用しており、実行時の/セキュリティカバレッジの大部分は
未検証である。最後に実施した実環境での照会では、 **Dependabotアラートが未解決のまま185件残っている：
重大21件、高21件、高45件、中97件、低22件**. 新たに作成された3件のPRにより、元のアラートインスタンス149件はローカル環境で報告対象範囲外となった。
他の実環境アラート3件は監査対象のmainですでに解消済みであり、33件は引き続き影響を受けているか、
ローカル環境で未修正のままである。
シークレットスキャンの件数は不明であり、ゼロではない。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->