# MCPカリキュラム検証監査

> **2026年12月2日時点の履歴ベースライン:** この部分報告書は、
> 元の監査スナップショットとサンプル結果を保持したものです。現在の移行状況
> 報告書でも、セキュリティ承認でもありません。
> [是正報告書](./REMEDIATION_REPORT.md) には、その後の変更、現在の
> 検証範囲、残っているブロッカーが記載されています。この関連報告書は
> 別途 [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> で提出されます。相対リンクを有効にするには、そのPRの統合が必要です。
>
> **2026年12月3日訂正:** 調整監査で
> 各レコードの実際の状態を調べたところ、185件のレコードを含む両方のエクスポートに
> **未解決のアラートが184件ありました** (重大21件、高21件、中96件、低22件) および中程度のアラート1件
> は、この監査前の10月23日にすでに修正済みでした。ページ分割を用いた独立した
> クエリでもこれらの状態が確認されました。184件というプッシュ通知の表示は
> 正しく、返されたレコードが185件だからといって、未解決アラートが185件という意味ではありません。ライブ環境での解決は
> 提案されたパッチによるものとして計上していません。以下には元の件数を
> 現在の状態を示す修正済み合計ではなく、履歴上の報告値として保持しています。詳細は
> [是正報告書](./REMEDIATION_REPORT.md) を参照してください。最終的な照合結果が記載されています。
> 却下済みのDependabot
> アラート、未解決のコードスキャンアラート、リポジトリアドバイザリはいずれも0件でしたが、
> これらの件数はスキャナーのカバレッジを示すものではありません。シークレットスキャンは
> HTTP 404を返し、セキュリティ設定はHTTP 403を返しました/404のため、これらは
> 依然として <strong>未検証</strong>. 未解決PR内のパッチは、ライブ環境のアラート解決ではありません。

## エグゼクティブサマリー

**ステータス：部分的。セキュリティ承認ではありません.** この監査は
`main` 時点の `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` 2026年12月2日に開始しました。
2026. 生成翻訳と翻訳済み画像は対象外としました。
修正内容の説明は、準備されたプルリクエストを指しており、すでに
マージされた変更を指すものではありません。 `main`.

現在の仕様は依然として **2026-07-28**. テストしたいくつかの例
はそのリビジョンを使用しており、テストした8つのJavaScript/TypeScriptサーバーは依然として
2025-11-25をネゴシエートします。これらは旧式の互換性例であり、現行プロトコルの
実装ではありません。

ページ分割されたGitHubスナップショットの両方に、 **未解決のDependabotアラートが185件**.
含まれています。アラートは却下されておらず、プルリクエストもマージされておらず、シークレットも
ローテーションされていません。シークレットスキャンにはアクセスできませんでした。コードスキャンアラートの
空の応答は、CodeQLがリポジトリを網羅していることを示すものではありません。

| 重大度 | 変更前のライブ件数 | 変更後のライブ件数 | ローカルで元の範囲から新たに外れたもの | 監査対象のmainですでに解消済み | ローカルで依然として影響を受けている、またはアップグレードされていないもの |
|---|---:|---:|---:|---:|---:|
| 重大 | 21 | 21 | 4 | 2 | 15 |
| 高 | 45 | 45 | 36 | 0 | 9 |
| 中 | 97 | 97 | 89 | 1 | 7 |
| 低 | 22 | 22 | 20 | 0 | 2 |
| 合計 | 185 | 185 | 149 | 3 | 33 |

これらは <strong>アラートインスタンスの件数であり</strong>, 一意の脆弱性の件数ではありません。ローカルでの
範囲比較は、GitHub上での解決、新たな包括的アドバイザリスキャン、
または悪用可能性の証明ではありません。メンテナーが該当する変更を
マージし、GitHubがアラートを再計算するまで、GitHubの件数は変わりません。

アクセス制限付きの関連報告書には、185行のアラート台帳、元の
バージョンと最終バージョンの比較、アドバイザリ識別子、修正グループ、個別の
ブロッカー、完全なインベントリが記載されています。認証済みの生アラートエクスポートと、
秘匿化されたシークレットスキャン候補は、意図的に **この公開リポジトリに
コミットしていません**, 。これは [SECURITY.md](./SECURITY.md).
に従ったものです。関連報告書とコマンドの証拠は、監査セッションとともに保管されています。

## ベースライン

公式情報源を確認した日時： **2026-12-02 UTC**. パッケージのバージョンは
プロトコルのバージョンではなく、リリース告知もサンプルがビルドできる証拠にはなりません。

| コンポーネント | 確認した最新安定版 | 情報源と補足 |
|---|---|---|
| MCP仕様 | 2026-07-28 | [仕様](https://modelcontextprotocol.io/specification), [リリース](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog)。ページ分割された完全なリリース履歴に、これより新しいリリースやRCはありませんでした。2026-07-28-RCは正式リリースより前です。 |
| Python `mcp` | 2.3.0 | [公式リリース](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)。Python 3.10以降。 |
| TypeScript分割SDK | 2.4.0 | [公式リリース](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0)。client、server、core、server-legacyは個別のパッケージです。Nodeアダプターのリリースは2.1.2です。 |
| TypeScriptモノリシックSDK `@modelcontextprotocol/sdk` | 1.32.2 | [公式リリース](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2)。存在しないモノリシックSDK 2.4.0をインストールしないでください。 |
| C# `ModelContextProtocol` | 2.4.0 | [公式リリース](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0)。ここではランタイム実行を検証していません。 |
| Java SDK | 2.2.0 | [公式リリース](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [公式リリース](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0)。Spring AIと基盤となるJava SDKでは、バージョン番号が異なります。 |
| Rust `rmcp` | 3.12.1 | [公式リリース](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | 見つからず | 監査対象の英語モジュールに、追跡対象のGo依存関係マニフェストは見つかりませんでした。 |
| MCP Inspector | 2.17.0リリース | [公式リリース](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0)。設定済みのnpmミラーは2.16.0を報告しました。公開状況の整合性とInspector 2.17.0の実行は <strong>未検証</strong>. |
| 認可 | 2026-07-28 | [公式の認可要件](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| セキュリティのベストプラクティス | 2026-07-28 | [公式のセキュリティガイダンス](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## アラート台帳

アクセス制限付き台帳には、すべてのライブアラートについて、情報源、
番号、GHSA/CVE、重大度と提供されたCVSSスコア、パッケージ、エコシステム、マニフェスト、
モジュール、影響を受ける範囲、修正済みバージョン、依存関係とその範囲、
Dependabot PR、UTC日数での経過期間、ベースラインバージョン、最終バージョン、処置が記録されています。
欠落しているフィールドには <strong>未検証</strong>, と記し、推測で補っていません。

エクスポートには、未解決および却下済みのDependabotアラート、未解決の
コードスキャンアラート、リポジトリアドバイザリの全ページが含まれています。両方のスナップショットの結果は次のとおりです。

| 情報源 | 確認結果 |
|---|---|
| 未解決のDependabotアラート | 185件：npm 179件、pip 2件、Rust 4件 |
| 却下済みのDependabotアラート | 0 |
| 未解決のコードスキャンアラート | 0件。スキャナーの有効化状況と言語カバレッジは未検証 |
| 未解決のシークレットスキャンアラート | **未検証：HTTP 404**, 無効またはアクセス不可 |
| リポジトリのセキュリティアドバイザリ | 0 |
| 未解決のDependabot PR | 0件。レビューまたはマージ対象のDependabot PRはありません |

3件のライブアラートは、監査対象の `main` ロックファイルと比較して古い状態です。
アクセス制限付き付録には正確な証拠を記録し、
却下を検討する前に `inaccurate` 再計算することを推奨しています。これらは今回の修正によるものとして計上していません。
その他の未解決グループには、担当者の役割、明確なブロッカー、暫定的な緩和策がそれぞれ示されています。
リポジトリによって個人の担当者が割り当てられているわけではありません。

### 準備されたプルリクエスト

| 対象範囲 | プルリクエスト | 元のアラートインスタンスのうち、新たに対処した件数 | 制限事項 |
|---|---|---:|---|
| Module 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | 認証テストは12件すべて成功しています。これはnpm auditで問題がないという主張ではありません。 |
| Module 03 npmと計算機 | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | プレースホルダーのテストコマンド2つが失敗します。basic-hostのクリーンインストールはブロックされており、旧SDKの移行も未完了です。 |
| Module 10のラボ用ロックファイル | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | すでにパッチ適用済みだった孤立したロックエントリー2件も削除しました。外部のGit/デスクトップ操作は実行していません。 |

ネイティブのパッケージマネージャーによる依存関係解決を使用しました。変更のないnpm成果物の既存のSHA512整合性値は
保持しました。Pythonのロックファイルでは元の
公開成果物URLとハッシュを維持しており、依存関係グラフはネイティブな `uv`
再生成の結果と一致します。ミラー固有のレジストリURLは意図的に導入していません。
Module 04では依存関係に正味の変更はありません。試みた更新では
残りのアラートを解決できませんでした。

## インベントリ

静的インベントリには、 **サンプル候補となるラボのルートが77件/と** 依存関係マニフェストが **46
含まれ、** Module 00から12にまたがっています。一部のルートは、上位の
レッスンやコード埋め込み型のラボです。独立して実行可能なアプリケーションが77個ある、あるいは
すべてのコードフェンス内のスニペットを網羅しているという主張ではありません。

<!-- audit:inventory-summary -->

| 検出された種類 | 候補ルート数 |
|---|---|
| C# | 10 |
| C#、Java、Python、Rust、TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/埋め込みスニペット | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

アクセス制限付きインベントリには、要求されたルートごとのフィールドが含まれています。モジュール、パス、
言語、宣言されたランタイム、利用可能な場合はMCP SDKの宣言と解決済みバージョン、
言及されているプロトコルバージョンと観測されたプロトコルバージョン、トランスポートの兆候、認証の
レビュー状況、テストの検出状況、READMEの/実行手順のレビュー状況、重大度別アラート件数です。
キーワードの一致は、正しい認可や
トランスポート動作の証明ではないことを明記しています。

### バージョン固定と互換性に関する判断

- 認証サンプルの現行の分割TypeScriptパッケージは、SDK 2.4.0に解決されます。
  そのマニフェストの範囲指定は、この安定版系列と互換性があります。
- テスト済みのモノリシックSDK 1.xの例は旧式のままです。
  インポート、API、マニフェスト、クライアント、プロトコルチェックをまとめて移行するまでは、ラベルを維持してください。
  TypeScriptのビルドが通るだけでは不十分です。
- ケーススタディのPythonの `<2` 上限指定はChainlitの/Semantic Kernelとの互換性を保護します。
  制約を設けた新たな依存関係解決は成功しました。 `pip-audit`。連携を実際に動作させずに上限指定を
  削除することは <strong>未検証</strong>.
- Rustの `rmcp` バージョン2.1.0の宣言は、安定版3.12.1より遅れています。Spring
  AI 2.0.2を使用するJavaの例は2.1.0より遅れています。これらの制約下での互換性確認と修正には、
  不足しているツールチェーンが必要です。未テストのメジャーアップグレードは適用していません。
- Cの# バージョン2.4.0の宣言は、観測されたSDKのベースラインと一致しますが、パッケージの復元、
  ビルド、テスト、プロトコルの実行は依然として <strong>未検証</strong>.
- Inspectorの依存関係には、古いSDKコンポーネントとプレリリース版のSDKコンポーネントが含まれます。
  ミラーとの不一致があるため、最新のInspectorがインストールされたとは断言できません。

アクセス制限付き付録には、情報源の行ごとのバージョン固定一覧と判断が記載されています。
文章中での言及は、自動的に強制適用される依存関係の上限として扱われるわけではありません。

## 仕様への準拠

以下のステータスは、 <strong>引用した証拠</strong>, に適用されるものであり、リポジトリ内の
すべての箇所に適用されるわけではありません。文書が正確であることと、実行時に仕様へ準拠することは別です。

<!-- audit:conformance -->

| 要件 | 評価 | ファイル/行の証拠 | 補足 |
|---|---|---|---|
| ステートレスなコアとリクエストメタデータ | ガイドの記述は正しいが、コードには旧式のものが残っています | `01-CoreConcepts/mcp-2026-07-28.md:73` | 現行のPythonディスカバリーチェック7件は成功しました。テストしたJavaScript/TypeScriptの対象8件は、依然として旧式のハンドシェイクを使用しています。 |
| ディスカバリーとバージョンエラー | ガイドとテスト済みの現行サブセットでは正しい | `01-CoreConcepts/mcp-2026-07-28.md:73` | 7つの対象が、未サポートのバージョンを-32022で拒否しました。 |
| ルーティングヘッダーと廃止されたGET/再開可能性 | ガイドの記述は正しいが、その他のHTTPサンプルは未検証 | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | 認証HTTPテストは成功しましたが、リポジトリ全体を対象とするHTTP準拠の検証はありません。 |
| MRTRの入力リクエストとレスポンス | 誤った例を修正 | `01-CoreConcepts/mcp-2026-07-28.md:106` | 例では現在、メソッド/paramsとオブジェクトスキーマを使用し、InputRequiredResultはMCP 2.3.0の型に照らして検証済みです。 |
| 必須のresultType | 説明を追加し、テスト済みサブセットは正しい | `01-CoreConcepts/mcp-2026-07-28.md:135` | 観測した現行のスモークテスト応答はすべて、completeを含んでいます。 |
| 廃止されたpingとlogging/setLevel | 説明を追加 | `01-CoreConcepts/mcp-2026-07-28.md:151` | リクエストごとのログレベルを文書化しました。これらのメソッドが存在しないことを網羅的にテストしたわけではありません。 |
| タスクと拡張機能 | ガイドの記述は正しく、学習ガイドのラベルも修正済み | `01-CoreConcepts/mcp-2026-07-28.md:170` | 実験的なTasks連携は、完全には実行していません。 |
| キャッシュフィールドと決定的なリスト | 不完全だった説明を修正し、テスト済みサブセットで確認 | `01-CoreConcepts/mcp-2026-07-28.md:144` | キャッシュ可能な現行スモークテストの応答を調査しました。同一プロセス内でツールのリスト順は維持されました。 |
| リソース不在エラー-32602 | ガイドの記述は正しいが、実行時のエラー網羅性は未検証 | `01-CoreConcepts/mcp-2026-07-28.md:225` | すべてのサーバーでリソース不在時の分岐を実行したという主張ではありません。 |
| 3.14 サンプリング | 非推奨の通知と代替手段は適切 | `03-GettingStarted/14-sampling/README.md:4` | プロバイダーに依存する代替呼び出しは、認証情報がない場合「未検証」となる。 |
| 5.4 ルート | 非推奨の通知と代替手段は適切 | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | ルートはアクセス制御の仕組みではないことを明示。 |
| 5.6 サンプリング | 非推奨の通知と代替手段は適切 | `05-AdvancedTopics/mcp-sampling/README.md:4` | チューニング/プロバイダーの例を網羅的には実行していない。 |
| 明示的な呼び出し間ハンドル | ガイド内で適切。認可に関する説明を追加。 | `01-CoreConcepts/mcp-2026-07-28.md:93` | 呼び出し元との紐付け、操作ごとの認可、有効期限、取り消しについて記載。 |
| ホスト/クライアント/サーバー/モデルに関する用語 | 抽出した主要定義では適切。全体のレビューは未検証。 | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | ホストはクライアントコンポーネントを作成する。モデルの意図だけではMCPトランスポートの実装とはならない。 |

<!-- /audit:conformance -->

7つのPythonターゲットで、2026-07-28のディスカバリーが受け入れられ、未サポートの
バージョンは拒否された `-32022`。8つのJavaScript/TypeScriptターゲットでは、従来の
同等のものが代わりにネゴシエートされた。繰り返し `tools/list` リクエストの順序は、テストした各プロセス内で安定していた。
これは、インスタンス間での順序や、すべての
適合性スイートのシナリオを証明するものではない。

## サンプル結果

<strong>合格</strong> は以下の名前付きチェックに合格したことを意味し、要求されたすべての
エンドツーエンドのシナリオに合格したことを意味するわけではない。 <strong>修正済み</strong> 再現され、修正された
不具合を示す。 <strong>不合格</strong> 実行したチェックが失敗したことを意味する。 <strong>ブロック</strong> 必要な
テスト範囲が不完全であることを意味する。ルートごとの完全な一覧は以下のとおり。

<!-- audit:sample-results -->

| ルート | 実行したチェック | ステータス | 補足 |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npmバンドル合格 | ブロック | ビルドと/インストールのチェックには合格。サンプル全体の/統合テスト範囲は不完全なまま |
| `03-GettingStarted/01-first-server/solution/dotnet` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/01-first-server/solution/java` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/01-first-server/solution/python` | stdio合格 (2026-07-28) | ブロック | stdioのスモークテストには合格したが、README全体や/クラウド/HTTPの検証は行っていない |
| `03-GettingStarted/01-first-server/solution/rust` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/01-first-server/solution/typescript` | npmバンドル合格、stdio合格 (2025-11-25) | ブロック | stdioのスモークテストには合格したが、README全体や/クラウド/HTTPの検証は行っていない |
| `03-GettingStarted/02-client` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/02-client/solution/dotnet` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/02-client/solution/java` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/02-client/solution/python` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/02-client/solution/rust` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/02-client/solution/server` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/02-client/solution/typescript` | npmバンドル合格、stdio合格 (2025-11-25) | ブロック | stdioのスモークテストには合格したが、README全体や/クラウド/HTTPの検証は行っていない |
| `03-GettingStarted/03-llm-client/solution/dotnet` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/03-llm-client/solution/java` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/03-llm-client/solution/python` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/03-llm-client/solution/rust` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/03-llm-client/solution/typescript` | npmバンドル合格、stdio合格 (2025-11-25) | ブロック | stdioのスモークテストには合格したが、README全体や/クラウド/HTTPの検証は行っていない |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio合格 (2026-07-28) | ブロック | stdioのスモークテストには合格したが、README全体や/クラウド/HTTPの検証は行っていない |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npmバンドル合格、stdio合格 (2025-11-25) | ブロック | stdioのスモークテストには合格したが、README全体や/クラウド/HTTPの検証は行っていない |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/06-http-streaming/solution/python` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/10-advanced/code/python` | stdio合格 (2026-07-28) | ブロック | stdioのスモークテストには合格したが、README全体や/クラウド/HTTPの検証は行っていない |
| `03-GettingStarted/10-advanced/code/typescript` | npmバンドル不合格 | 不合格 | ビルドには合格したが、宣言されたテストは失敗するプレースホルダー |
| `03-GettingStarted/11-simple-auth/code/basic/python` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npmバンドル合格 | ブロック | ビルドと/インストールのチェックには合格。サンプル全体の/統合テスト範囲は不完全なまま |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npmバンドル合格 | ブロック | ビルドと/インストールのチェックには合格。サンプル全体の/統合テスト範囲は不完全なまま |
| `03-GettingStarted/11-simple-auth/solution/python` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npmバンドル合格 | ブロック | ビルドと/インストールのチェックには合格。サンプル全体の/統合テスト範囲は不完全なまま |
| `03-GettingStarted/14-sampling/code/python` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/14-sampling/solution/python` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npmバンドル不合格 | 不合格 | ビルドには合格したが、宣言されたテストは失敗するプレースホルダー |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npmバンドル不合格 | ブロック | 必要なミラーの成果物を取得できず、クリーンインストールがブロックされた |
| `03-GettingStarted/samples/csharp/src` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/samples/java/calculator` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/samples/javascript` | npmバンドル合格、stdio合格 (2025-11-25) | 修正済み | 再現したstdoutプロトコルの不具合を修正。算術演算とゼロ除算の回帰テストに合格 |
| `03-GettingStarted/samples/python` | stdio合格 (2026-07-28)。pytestの2つのテストと直接的なプロトコル/関数チェックに合格 | 合格 | Calculatorのstdioチェックには合格したが、一般的な適合性認証ではない |
| `03-GettingStarted/samples/rust` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `03-GettingStarted/samples/typescript` | npmバンドル合格、stdio合格 (2025-11-25) | 修正済み | 再現したstdoutプロトコルの不具合を修正。算術演算とゼロ除算の回帰テストに合格 |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `04-PracticalImplementation/samples/java/containerapp` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `04-PracticalImplementation/samples/javascript` | npmバンドル合格、stdio合格 (2025-11-25) | ブロック | stdioのスモークテストには合格したが、README全体や/クラウド/HTTPの検証は行っていない |
| `04-PracticalImplementation/samples/python` | stdio合格 (2026-07-28) | ブロック | stdioのスモークテストには合格したが、README全体や/クラウド/HTTPの検証は行っていない |
| `04-PracticalImplementation/samples/typescript` | npmバンドル合格、stdio合格 (2025-11-25) | ブロック | stdioのスモークテストには合格したが、README全体や/クラウド/HTTPの検証は行っていない |
| `05-AdvancedTopics` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `05-AdvancedTopics/mcp-oauth2-demo` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `05-AdvancedTopics/web-search-mcp` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `08-BestPractices/reliability-sidecars/python` | unittestの6ケースに合格 | 合格 | 文書化されたローカル信頼性テストを実施。ホスト型サービスとの統合は主張していない |
| `09-CaseStudy/docs-mcp/solution/python` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio合格 (2026-07-28) | ブロック | stdioのスモークテストには合格したが、README全体や/クラウド/HTTPの検証は行っていない |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npmバンドル合格 | ブロック | ビルドと/インストールのチェックには合格。サンプル全体の/統合テスト範囲は不完全なまま |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdioはブロック (2026-07-28) | ブロック | ディスカバリーと/モックの天気ツールは合格。外部GitおよびVS Codeツールは意図的に呼び出していない |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npmバンドル合格 | ブロック | ビルドと/インストールのチェックには合格。サンプル全体の/統合テスト範囲は不完全なまま |
| `11-MCPServerHandsOnLabs/00-Introduction` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `11-MCPServerHandsOnLabs/01-Architecture` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `11-MCPServerHandsOnLabs/02-Security` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `11-MCPServerHandsOnLabs/03-Setup` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `11-MCPServerHandsOnLabs/04-Database` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | 実行時の動作は未検証。静的な一覧のみ | ブロック | READMEのみを使ったクリーンなセットアップ、実行時の/ツール呼び出し、または統合を十分にテストしていない |
| `11-MCPServerHandsOnLabs/06-Tools` | ランタイムは未検証。静的な一覧確認のみ | ブロック | READMEのみを使ったクリーンなセットアップ、ランタイム/ツール呼び出し、または統合機能をすべて十分に実行する必要があった |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | ランタイムは未検証。静的な一覧確認のみ | ブロック | READMEのみを使ったクリーンなセットアップ、ランタイム/ツール呼び出し、または統合機能をすべて十分に実行する必要があった |
| `11-MCPServerHandsOnLabs/08-Testing` | ランタイムは未検証。静的な一覧確認のみ | ブロック | READMEのみを使ったクリーンなセットアップ、ランタイム/ツール呼び出し、または統合機能をすべて十分に実行する必要があった |
| `11-MCPServerHandsOnLabs/09-VS-Code` | ランタイムは未検証。静的な一覧確認のみ | ブロック | READMEのみを使ったクリーンなセットアップ、ランタイム/ツール呼び出し、または統合機能をすべて十分に実行する必要があった |
| `11-MCPServerHandsOnLabs/10-Deployment` | ランタイムは未検証。静的な一覧確認のみ | ブロック | READMEのみを使ったクリーンなセットアップ、ランタイム/ツール呼び出し、または統合機能をすべて十分に実行する必要があった |
| `11-MCPServerHandsOnLabs/11-Monitoring` | ランタイムは未検証。静的な一覧確認のみ | ブロック | READMEのみを使ったクリーンなセットアップ、ランタイム/ツール呼び出し、または統合機能をすべて十分に実行する必要があった |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | ランタイムは未検証。静的な一覧確認のみ | ブロック | READMEのみを使ったクリーンなセットアップ、ランタイム/ツール呼び出し、または統合機能をすべて十分に実行する必要があった |

<!-- /audit:sample-results -->

### コマンドと確認された出力

| 確認項目 | コマンド | 確認された証拠 |
|---|---|---|
| npmプロジェクトのチェック | 17プロジェクトそれぞれで実施: `npm ci --ignore-scripts --no-audit --no-fund`定義済みのビルド、存在する場合は定義済みのテスト | 14個のコマンド一式は合格、3個は失敗。ほとんどのプロジェクトにはテストがない。ライフサイクルスクリプトは意図的に無効化したため、READMEに記載されたセットアップ手順をすべて文字どおり実行したわけではない。 |
| 計算機の回帰テスト | JavaScript `npm test`、TypeScript `npm test` をビルドしてから共通テストを実行 | どちらも合格。修正前は、起動時に標準出力へ出力されたテキストが原因でJSON解析に失敗した。4つすべての算術ツールとゼロ除算を確認。 |
| TypeScript認証 | `npm run build` と `npm test` | ビルドと12件のテストに合格。外部の認証プロバイダーを使ったサインインは未実施。 |
| Python計算機 | `python -m pytest -q`。既存の `test_calculator.py` | 2件のpytestテストと直接のプロトコル/関数チェックに合格。 |
| 信頼性サイドカー | `python -m unittest discover` そのサンプルディレクトリ内で | 失敗時の/再起動/と並行処理のケースを含む6件のテストに合格。 |
| Stdioプロトコルのスモークテスト | セッション単位で `smoke-stdio.py` 各サーバーを起動してJSON-RPCを送信 | 14件は合格、1件はブロック。ディスカバリーまたは旧式の初期化、繰り返しのツール一覧取得、レビュー済みの安全なツール呼び出し、公開されたリソース/テンプレートとプロンプトを実行した。必須の最新の `resultType` フィールドとキャッシュフィールドを確認。 |
| Python構文 | 追跡対象の英語Pythonファイルをすべて解析 `ast.parse` | 39ファイルを解析。これはランタイムでの正しさを証明するものではない。 |
| ラボのロックファイル復元 | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | 最終的な正規ロックファイルを両方復元。各38パッケージ。スモークテストにはこれらのラボ環境をそのまま使用。 |

高度なTypeScriptプロジェクトとMCP Appsのmy-appプロジェクトはビルドできるが、定義済みの
テストスクリプトは失敗するプレースホルダーである。basic-hostは、設定されたミラーが必須アーティファクトに対して404を返すため、クリーンな
インストールを完了できない。
これらの失敗を黙って取り除いたり、サンプルを十分にテスト済みと呼んだりしてはならない。

分離された監査ツール環境ではNode 24.23.0とPython 3.13.14を使用した。ホストには.NET
ランタイムはあったが.NET SDKはなく、Java/MavenやRust/Cargoのツールチェーンもなかった。
これらのビルド、テスト、ネイティブスキャナー、および実際のプロトコルチェックは <strong>未検証</strong>.
共有マシン上でグローバルなランタイム変更は行っていない。

クラウド接続が必要なコード、モデルの廃止/デプロイの可用性、Azure
設定、実際のOAuthプロバイダーフロー、データベースのRLS分離、VS Code
での操作、認証テスト以外のHTTP動作は引き続き <strong>未検証</strong>.
認証情報は提供されていない。デプロイ用エイリアスを
正規のモデルIDと見なしてはならない。すべてのREADMEのコード例をコンパイルしたり実装と照合したりしたわけではなく、
不足しているスモークテストも、すべてのラボに追加したわけではない。

## セキュリティ上の所見

### コンテンツレビュー

この [ソースセキュリティガイド](./02-Security/mcp-security-best-practices.md)
では、トークンのaudience検証、パススルーの禁止、呼び出し元に紐づくハンドル、
最小権限、入力境界、ツール定義の変更、プロキシの同意をすでに扱っている。
この [認証サンプル](./02-Security/samples/cimd-dcr-auth/README.md) では、
リソースサーバーの検証とクライアントの/認可サーバーの責任を区別し、
CIMDを優先し、PKCEとSSRF対策を文書化しており、JWTと
スコープのテストも実施済み。これらの所見は、すべてのセキュリティ関連コード例を完全にレビューしたことを意味しない。

<!-- audit:security-coverage -->

| トピック | 評価 | ファイル/行の根拠 |
|---|---|---|
| OAuth 2.1 / PKCE | 認証セットアップに存在。実際のプロバイダーフローは未検証 | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| 保護対象リソースのメタデータとリソースインジケーター | 認証ガイダンスに存在。プロバイダー間の相互運用性は未検証 | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| audience検証 / パススルーなし | 存在。JWT/スコープテストは認証サンプルで合格 | `02-Security/mcp-security-best-practices.md:42` |
| RFC 9207のissuer検証 | issuer欠落時の条件付きルールを修正。クライアントのブラウザーフローは未検証 | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMDを優先 / DCRは非推奨 | 存在。方式の分類をテスト済み | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| 混乱した代理人 | 存在。プロキシ実装全体は未検証 | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | 認可サーバーの責任として文書化。実装の網羅性は未検証 | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| セッションおよびハンドルの乗っ取り | ハンドルについては存在。保持されるすべてのレガシーセッションは未検証 | `02-Security/mcp-security-best-practices.md:56` |
| プロンプトインジェクション、ポイズニング、ラグプル | 境界/メタデータ変更の制御は存在。有効性は未検証 | `02-Security/mcp-security-best-practices.md:76` |
| 最小権限と入力検証 | 存在。ただし、埋め込みコード例すべてで強制されている証明にはならない | `02-Security/mcp-security-best-practices.md:83` |
| ループバック / Origin / DNSリバインディング | すべてのHTTP例を対象とする確認は未検証 | `03-GettingStarted/11-simple-auth/README.md:235` |
| シークレットの取り扱いとトークン/PIIのログ記録 | スキャナーのカバー範囲は一部のみ。履歴とすべてのログ経路は未検証 | `02-Security/mcp-security-best-practices.md:45` |
| Entra IDとデータベースRLS | 一部のテキストを確認。テナント分離と実際のIDフローは未検証 | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

修正した説明文では、条件付きの欠落時`iss` 拒否、
整合性保護されたMRTR状態、およびすべてのハンドル操作での認可について説明している。
データベース、高度なOAuth、Entra ID、およびその他の大規模な埋め込みコード例は、
引き続きランタイムでの確認と行単位の意味レビューが必要である。
すべての認可、シェル、SQL、ファイルパス、Origin、トークンのログ記録、またはPIIの取り扱いが安全だとは
主張しない。

### コードレビューの対象範囲

この環境で利用可能なセキュリティレビューヘルパーは変更されたファイルのみを受け付け、
初回の差分が空だったためベースラインレビューを拒否した。したがって、
差分が空であるとの応答は、 <strong>ベースラインの脆弱性評価</strong> ではない。
新たなベースラインのソースコード脆弱性が独立に確認されたとは主張しない。

| # | 深刻度 | ファイル | 行 | 脆弱性 | 確信度 |
|---|----------|------|-------|---------------|------------|

空の表は、 **ベースラインレビューが不完全であり、**, リポジトリにリスクがないわけではないことを示す。
既知の依存関係アラートは、制限付きアラート登録簿にすべて記載されている。
機密性の高い可能性があるソースコードの所見は、公開課題ではなくMSRCの手順に従う必要がある。

### 依存関係およびシークレットのスキャナー

| スキャナー | 結果 | カバー範囲の制限 |
|---|---|---|
| `npm audit --package-lock-only --json` | 17個すべてのnpmマニフェストで試行したが、設定された監査サービスでHTTP 429が発生し、ほぼ全面的にブロックされた | 後に成功したauthプロジェクトの監査でも、未解決の既知のアドバイザリが報告された。レジストリへの直接アクセスはTLSエラーで失敗。失敗は脆弱性ゼロを意味しない。新しいアドバイザリのカバー範囲は未検証。 |
| `pip-audit` | 5つすべてのPythonマニフェスト/解決対象に既知の脆弱性なし | 計算機環境、高度なrequirements、制約付きケーススタディのrequirements、およびラボの凍結済み環境そのもの2つ。ツール環境の古いpipは分離環境内で更新し、再監査した。これは記載どおりの新規解決または環境の厳密なチェックであり、すべての過去のロックファイルをスキャンしたものではない。 |
| NuGetのネイティブスキャン | <strong>未検証</strong> | `dotnet list package --vulnerable --include-transitive` SDKがないため必要。 |
| OWASP dependency-check | <strong>未検証</strong> | Java/Mavenツールがない。 |
| `cargo audit` | <strong>未検証</strong> | Rust/Cargoツールがない。Rustのアラート4件は引き続き文書化されている。 |
| `govulncheck` | 該当なし | Goマニフェストは検出されなかった。 |
| Gitleaks 8.30.1 | 作業ツリー内の候補3件（値はマスキング済み） | 非公開のトリアージにより、シェルの置換式1件はシークレットではなく、ドキュメント内のJWT 2件は期限切れと特定された。署名の有効性と、現在もこれらのトークンが受け入れられるかは未検証。いずれも有効な認証情報とは確認されていない。生成された翻訳、依存関係、ビルド成果物は対象外。Git履歴はスキャンしていない。 |

完了した補足スキャンでは、稼働中の登録簿にあるもの以外に、新たなアプリケーションアドバイザリは確認されなかった。
ネイティブスキャンが不完全なため、これはGitHubがすべての問題を検出したことの
証明ではない。候補が実際の認証情報である場合は、漏えいしたものとして扱うこと。
所有者は直ちにローテーションし、履歴の書き換えが必要か判断する。
トークン値を課題、PR、またはこのレポートに転記してはならない。

### リポジトリのセキュリティ設定

設定は確認のみ行い、変更はしていない。

| 設定 | 確認事項 | 推奨アクション |
|---|---|---|
| Dependabotアラート | 稼働中の185件のアラートを読み取れた。設定エンドポイントはHTTP 404 | 管理者は設定を確認し、マージ後に再計算が行われるようにする必要がある。 |
| セキュリティ更新 | **未検証: HTTP 404** | 管理者による確認が必要。Dependabot PRが開かれていないことは、更新が無効である証拠にはならない。 |
| バージョン更新 | 追跡対象の `.github/dependabot.yml` も `.yaml` 見つからなかった | メンテナーによるレビュー後、すべてのマニフェストのディレクトリとエコシステムを対象に追加する。 |
| CodeQLのデフォルト設定/言語 | **未検証: HTTP 403**, 管理者権限が必要。追跡対象のCodeQLワークフローは見つからなかった | 実際の設定と、使用されている言語に対するカバー範囲を確認する。 |
| シークレットスキャン/プッシュ保護 | <strong>未検証</strong>: アラートエンドポイントは404。リポジトリのセキュリティ設定は応答に含まれていない | 機能が無効なのか、アクセスが不十分なのかを管理者が区別する必要がある。 |
| 非公開の脆弱性報告 | APIは明示的に返した `enabled: false` | メンテナーに方針を確認する。文書化された報告窓口はMSRCである。承認なしに競合する報告経路を有効にしないこと。 |

## ドキュメントの問題

リンクチェッカーは解析した **英語のMarkdownファイル158個を**, 検出し、 **ローカルリンクの出現箇所599件
と<strong> 外部リンクの出現箇所599件 </strong>および外部リンク先601件を** 新しいレポートより前に確認した。
既存のローカルパス583件と、パス欠落の出現箇所16件が見つかった。外部リンクの
結果は、到達可能530件、HTTP 404が34件、/GETで確認された410候補、
未検証のHTTP応答27件、ネットワーク障害9件、スキップされた例示用の/ローカルURL1件だった。
認証が必要、または状況に依存する404は、リソースが廃止されたことを意味しない場合がある。

<!-- audit:links -->

| ソース | リンク先 | 所見 |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | パスが見つからない (4箇所) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | パスが見つからない (2箇所) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | パスが見つからない (2箇所) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | パスが見つからない (4箇所) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | パスが見つからない (2箇所) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | パスが見つからない (2箇所) |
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
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404；置換先 未検証 |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404；置換先 未検証 |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404；置換先 未検証 |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404；置換先 未検証 |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404；置換先 未検証 |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404；置換先 未検証 |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404；置換先 未検証 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404；置換先 未検証 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404；置換先 未検証 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404；置換先 未検証 |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404；置換先 未検証 |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404；置換先 未検証 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404；置換先 未検証 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404；置換先 未検証 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404；置換先 未検証 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404；置換先 未検証 |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404；置換先 未検証 |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404；置換先 未検証 |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404；置換先 未検証 |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404；置換先 未検証 |

<!-- /audit:links -->

生のHTMLリンク、見出しアンカー、動的に生成されるURL、および
フェンス付きサンプル内のURLは、網羅的に確認していません。制限付きの証拠資料には
すべてのURL/ソース対応関係が含まれています。確認を通すためだけに、置換URLを推測してはいません
。

ルートREADMEと学習ガイドは、この監査へのリンクを追加し、旧式のサンプルと現在のSDKの提供状況を区別しています。
変更履歴にはこれらの修正が記録されています。
2つの計算機READMEには、実際の旧式プロトコル、テスト、および
stderr要件が記載されています。その他のスニペットとカリキュラム全体の表は、
変更された依存関係すべてとの整合性を網羅的に確認していません。

PR #1279では、最初のサーバー、クライアント、およびLLMクライアントのTypeScript READMEに記載された
最低要件をNode.js 20に引き上げ、Node.js 18との互換性を約束するのではなく、ロックされたHonoアダプターに合わせています。
これらのプロジェクトでロックされたNodeのバージョン範囲はすべて
20.0.0を許容します。これはメタデータの確認であり、Node.js 20上での実行確認ではありません。

## 優先度付きの是正措置

| 優先度 | 対応 | 担当モジュール/役割 | 工数 |
|---|---|---|---|
| 重大 | 対象を限定した3件のPRをレビューしてマージし、その後アラートを再照会する。自動的に解消されると想定しないこと | モジュール02、03、10のメンテナー | M |
| 重大 | 残りのアドバイザリーグループを解消し、影響を受けるすべての経路を検証する。阻害要因は制限付き登録簿に記載 | モジュール03、04、10およびRustサンプルのメンテナー | L |
| 高 | シークレット候補とアクセスできないシークレットスキャンアラートを非公開でトリアージする。実際の認証情報が特定された場合に限りローテーションする | リポジトリのセキュリティ担当者、認証情報の所有者 | M |
| 高 | ソースセキュリティのベースラインレビュー、ネイティブエコシステムのスキャン、HTTPチェック、クラウドおよび/データベースのチェック、READMEのみからのクリーンインストールを完了する | すべてのサンプルの担当者 | L |
| 高 | 旧式SDKのサンプルをプロトコルレベルの回帰テストとともに移行し、検証が済むまでは明示的な旧式ラベルを維持する | モジュール03、04、09、10 | L |
| 中 | 失敗するプレースホルダーテストを置き換え、不足しているスモークテストを追加し、サンプルごとの実行証跡を完成させる | モジュール03および残りのラボ | L |
| 中 | 正当な却下を行う前に、古いアラート3件をデフォルトブランチの依存関係グラフと照合する | リポジトリのセキュリティ管理者 | S |
| 中 | セキュリティ設定を確認し、メンテナーのレビューのもとでバージョン更新のカバレッジを追加する | リポジトリ管理者 | M |
| 低 | 確認済みのローカルリンクを修正し、外部404候補の置換先を検証する | モジュール02から12およびルートナビゲーション | M |
| 低 | 承認済みの英語ソース変更がマージされた後、翻訳を再生成する | 翻訳自動化の担当者 | S |

## 人による判断事項

- 未解決のアラートグループと未完了のサンプル実行に対する責任者を割り当てる。
  このレポートに記載された役割は、実名の担当者を割り当てるものではありません。
- 旧式のレッスンを維持するか、完全に検証されたSDK移行に予算を充てるかを決定する。
- 入手できない修正済みアーティファクトへのアクセスを復旧するか、互換性レビュー後にサポート対象の
  代替品を選ぶ。証明書チェックを回避しないこと。
- 制限付きの適用可能性の証拠を確認した後に限り、アラートの却下を決定する。
  ここでは却下を行っていません。
- シークレット候補が本物であれば、ローテーションし、履歴を書き換える必要があるか判断する。
  認証情報のローテーションも、履歴を破壊的に変更する操作も試みていません。
- 管理者に、アクセスできないスキャナー設定を確認してもらい、
  MSRCポリシーに基づき非公開レポートが無効になっていることが意図的かどうか判断してもらう。
- 承認済みのクラウドおよび/データベースのテスト環境と認証情報を、
  残りの実環境での検証のため、安全な経路で提供する。

## 証拠と判定

監査セッションには、タイムスタンプ付きの変更前後の/アラートエクスポート、APIエラー、
公式リリースメタデータ、インベントリとピン留めJSON、npmコマンドのログ、
`pip-audit` 出力、stdioリクエストチェックの正確な結果、リンクの確認結果、および
秘匿化済みのGitleaksレポートが保持されています。制限付きの付属資料では、これらのアーティファクトを参照しています
が、認証情報や未加工の認証済みセキュリティ記録はコミットしていません。

**最新のMCP仕様に対応済み：一部。すべてのサンプルが動作するか：
確認できていません。安全か：確認できていません.** ベースラインは最新であり、
特定された教材および計算機の不具合は修正済みですが、観測された8つの
サーバーは旧式プロトコルを使用しており、実行と/セキュリティの広範なカバレッジは
未検証です。直近の実環境での照会でも、 **Dependabotアラートは185件が未解決です。内訳は
重大21件、高21?件ではなく高45件、中97件、低22件です**. 3件のPRにより、報告された範囲外へ移動した元のアラートインスタンスは149件です
他の実環境のアラート3件は監査済みのmainですでに解消されており、さらに33件は
ローカルで引き続き影響を受けているか未修正です。シークレットスキャンの件数は不明であり、ゼロではありません。
シークレットスキャンの件数は不明であり、ゼロではありません。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->