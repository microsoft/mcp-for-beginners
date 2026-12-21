# モジュール07の検証証拠

**確認日:** 2026-12-03. **対象範囲:** 英語のソースと新しいローカルPython
以下のサンプルは `07-LessonsfromEarlyAdoption` のみを対象とする。この記録は認証するものではない
他のモジュール、翻訳版、外部サーバー、本番環境へのデプロイ。

## 結果

置き換え後のPythonサーバーとクライアントは、公式の
`mcp==2.3.0` パッケージに対して実行される。 **9件の統合テストが成功した** 新しい環境に固定された直接依存関係を復元した
後に。実際の
stdioサブプロセスと生の最新形式のリクエストを検証しており、SDKのモックではない。

3つのビジネスシナリオは例示である。以前に主張されていた顧客の
成果とコンプライアンスの保証は、記事内の証拠で裏付けられていなかったため、
削除した。実際の顧客成果は依然として <strong>未検証</strong>.

## 指摘事項と置き換え内容の証拠

以下の元ソースへのリンクは、確認したベースラインに固定されており、
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`変動するブランチには固定されていない。

| 指摘事項 | 元の証拠 | 対応と証拠 |
| --- | --- | --- |
| 07-01：出典のない導入事例と数値的成果 | [サポートの成果](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) コスト30%削減、整合性45%向上を主張しているが、 [財務の成果](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) 導入を40%高速化すると主張している。これらの数値には、調査、顧客の明示、データセット、測定方法のいずれも添えられていない。 | <strong>未検証</strong>, 測定結果ではない。 [README.md](README.md) 現在はシナリオが創作であることを明記し、各分野の教訓を残したうえで、成果の測定方法を示している。代わりの性能数値は主張していない。 |
| 07-02：Pythonの断片は公式SDKの実行可能なサンプルではない | [元のインポート文とハンドラーは](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) を使用し、 `modelcontextprotocol.create_server`, `ServerConfig`アプリケーションのハンドラーも未定義だった。公式SDKをクリーンな環境に導入したところ、 `find_spec("modelcontextprotocol")` は `None`; `mcp.server.mcpserver.MCPServer` 正常にインポートされた。 | 以下に置き換えた： [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) と [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)。公式の [登録サンプル](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)を基にし、実際のstdioテストも追加した。 |
| 07-03：医療分野の断片とコンプライアンス保証に、実行可能な根拠がない | [元のC# 断片](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) は `MCPHostClient`, `EncryptionLevel.Medical`と `HIPAACompliantAuthProvider` をパッケージの実装なしに使用し、そのうえ完全なHIPAA準拠を主張している。/実行済みの合成医療リファレンスツールに置き換えた。臨床上の有用性とコンプライアンスは依然として | 未検証 **臨床的または法的な評価は実施していない。**; 削除した断片がコンパイルされたとは主張していない。 |
| 07-04：金融分野の断片に実行可能な実装がない | [元のJava断片](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) は `org.mcp`, `SOCCompliantAccessControl`を参照しており、ソースやビルドマニフェストのないアプリケーション固有のプロバイダーも使用している。 | MCP上の範囲を限定した10進数演算に置き換えた。テストでは、既知の結果、ゼロ/と完全な確率および回復、最大エクスポージャー、0.5セントの丸め、無効な入力を検証する。以前の断片のJavaコンパイルは <strong>未検証</strong>; このモジュールには完全なJavaプロジェクトが存在しなかった。 |
| 07-05：再構成されたPlaywrightおよびAzureの例は、実行可能な公開元の実装ではない | [元のブラウザーコード](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) は `createServer` を使用している。 `modelcontextprotocol`; [Azureのセクション](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) はマネージドホスティングと `mcp.microsoft.com/v1` 実装のないカスタムリソースを提示している。 | 公開元のソースへのリンクと、具体的な実験範囲に置き換えた。 [Playwrightのソース](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) では実際のパッケージを明記している。 [Azureのソース](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) ではサービスツールとリモートホスティングを区別している。どちらの外部実装も実行していない。 |
| 07-06：セットアップ手順に不一致のパッケージと古いホストの案内が含まれている | [元のベンダーガイド](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) では、VS Codeの設定先を `settings.json`としている。また、278、319、338行目には古いMarkItDown、Playwright、Dev Boxのパッケージ名が埋め込まれている。 | [改訂版ガイド](microsoft-mcp-servers.md) では、最新のホスト向け案内と、固定された公開元の証拠にリンクしている。文書で確認できる正しい識別名は、Python `markitdown-mcp`、npm `@playwright/mcp`、およびディレクトリに記載された `@microsoft/devbox-mcp`である。インストールは依然として <strong>未検証</strong>; であるため、固定されていないワンクリックコマンドは、黙って別のものに置き換えるのではなく削除した。 |
| 07-07：古いFoundryコマンドは現行サービスの案内ではない | [元のFoundryセットアップ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) では、Gitベースの実験的な実装をインストールする。 | その [公開元の告知](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) では、情報が古いことを明示し、リモートプレビューを案内している。ガイドではこの区別を維持した。プレビューの利用可能性とプロトコルのサポートは依然として <strong>未検証</strong>. |
| 07-08：外部サーバーの説明が互換性と成果を過大に述べている | [元の概要](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) は測定値なしに実社会への効果を主張し、 [ブラウザーに関する逸話](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) は、実行可能な成果物もないまま、生成されたテストが初回実行で成功したと主張している。 | 外部連携にはすべて、明示的な <strong>未検証</strong> プロトコル/の実行範囲を示した。ソースの説明は、検出結果、セキュリティ認証、測定された生産性の証拠ではない。入手できないSQLブログの出典と、裏付けのない逸話は削除した。 |

これらはドキュメントとサンプルの再現性に関する指摘である。この記録は
非公開の脆弱性情報を公開するものではなく、網羅的な
セキュリティ評価を主張するものでもない。

## ソースとバージョンの確認

確認時点で [最新仕様のURL](https://modelcontextprotocol.io/specification/latest)
は `2026-07-28.md` へリダイレクトした。
[バージョン付き変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
には、テストで使用したステートレスリクエスト、検出、結果メタデータ、キャッシュフィールド、
エラーコードの変更が定義されている。

公式Python SDKのタグ `v2.3.0` は、GitHubのGit参照APIを通じて
コミット `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
に解決された。インストール済みパッケージが報告したバージョンは `2.3.0`だった。登録、プロンプト、
検出、採用に関するソースへのリンクは [サンプルのREADME](samples/python/README.md).
にある。ドメインのフィクスチャと数式は、独自に作成した教材用コードである。

外部機能の説明は、以下の公開元のソースと照合した。

| 公開元リポジトリ | 確認したリビジョン | ソース |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [ディレクトリ](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) および [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [非推奨化の告知](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box、SQL、Microsoft 365 Agents Toolkitの説明は、
それらの実装を調査した結果ではなく、Microsoftのディレクトリに基づくものとしている。
10件の外部連携のいずれかを実行したとは主張していない。

## ローカルチェックを再現する

PowerShellでリポジトリのルートから実行する：

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

記録された実行では、仮想環境はリポジトリにコミットせず、セッションのアーティファクト
ストレージに配置した。コマンドでは、その環境のPython実行ファイルを絶対パスで指定した。上記の相対パス版は
同等のコントリビューター向け手順である。
。

| チェック | 確認された結果 |
| --- | --- |
| 実行環境 | Windows x64、CPython `3.13.17` |
| 依存関係の新規復元 | 終了コード0； `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | 終了コード0； `No broken requirements found.` |
| Pythonのコンパイル | 終了コード0 |
| Pytest | 終了コード0； `9 passed` |
| ドキュメント記載のクライアント | 終了コード0；以下にフィールドを記載 |
| Markdown lint | 終了コード0；CLI `0.24.2`、エンジン `0.42.2` |

クライアントで確認されたフィールド (抜粋であり、出力全体ではない):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

以下の [統合テスト](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) で次のことを確認した：

- キャッシュを無効にした状態でのサーバーからの実際の検出、その後の型付き
  機能チェック、ツール、リソース、プロンプト。
- 両方のサポートトピックと人手確認のマーカー、固定された医療フィクスチャ、
  および `"12.00"` 期待損失の結果。
- ゼロ/と全損失の範囲、最大
  エクスポージャー、0.5セントでの四捨五入を含む、5つの金融上の境界ケース。
- 不明な/および欠落したフィクスチャ引数、ならびに14種類の無効な
  金融入力に対する明示的なエラー。これには非有限値、負数、範囲外、
  過剰な精度、型違い、指数表記、末尾の改行が含まれる。
- リソース不在時のJSON-RPC `-32602`.
- ドキュメント記載の完全なクライアントを別プロセスとして実行。
- 生のstdioによる検出と一覧取得 <strong>初期化なしで実施</strong>, 必須の結果
  およびキャッシュフィールド、サーバーIDメタデータ、未サポートのバージョンに関する `-32022`.

生のリクエストは、高レベルクライアントのシリアライズに依存しない。
これは網羅的なプロトコル適合性テストではない。

## Inspector CLIによる独立チェック

2026-12-03、公式Inspector CLIはバージョン `2.17.0` を報告し、
新しいサーバーのツールを <strong>最新の</strong> モードで正常に一覧表示し、呼び出した。
読み取り専用のソースチェックアウトは、
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.jsが `v26.14.0`と報告したことを確認した。これはその **ソースからビルドしたCLI**,
の証拠であり、公開済みnpmパッケージ、ブラウザーUI、Inspectorツリーの監査を示すものではない。

どちらの実行も終了コード0だった。 `tools/list` は3つのツールを返した：
`lookup_support_article`, `get_training_case`、および `estimate_demo_expected_loss`.
を呼び出すと `estimate_demo_expected_loss` が返された。 `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`、および `formula_version="demo-el-v1"`.

以下のコマンドでは、上記と同じPython環境を使用する。 `$node` を
Nodeの実行ファイルに、 `$inspector` をソースビルドの
`clients\cli\build\index.js`に、また `$artifacts` を既存の非公開の一時
ディレクトリに設定する。その中には `inspector-client.json` を含め、 `{}`。設定と状態はその一時ディレクトリ内に保持し、他のユーザーのInspector設定には保存しない。
。

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` では、
キー/値の型変換に頼らず、10進数の入力を文字列として保持する。各コマンドは独自のstdioサーバープロセスを起動する。
記録された実行では、完全な結果JSONファイルと対応する
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`、および
`module07-inspector-loss.stderr.log` をセッションのアーティファクトストレージに保存した。解析した
結果について、ツールがちょうど3つであること、および合成データでの
期待損失の結果が `"12.00"`.

であることを確認した。これによりローカルサーバーについてクライアント横断の証拠が加わるが、
外部連携、HTTP、UIワークフロー、完全なプロトコル適合性は検証していない。

## 制約と継続的な検証

**未検証:** HTTPトランスポートとヘッダー、リモートOAuth/認可、クラウドへの
デプロイ、ブラウザーワークフロー、EHR/データベース連携、プロバイダー呼び出し、
臨床的有効性、リスクモデルの妥当性、コンプライアンス、外部サーバーの
改訂、Windows以外での実行、CPython以外の実行時バージョンは
`3.13.17`である。ローカルのフィクスチャテストでは、いずれも必要とせず、実行もしていない。

依存関係は直接依存のバージョンを固定しているが、推移的依存関係をすべて固定したロックファイルではない。
今後のパッケージ入手可能性とクリーンな環境での復元には、新たな証拠が必要となる。
これらのチェックに合格しても、将来にわたる最新性や安全性が確立されるわけではない。

検証の要件は、 `requirements-test.txt`、上記のpytest
コマンド、およびドキュメント記載のクライアントコマンドで構成される。これらは
調整を担当するルートCIオーナーに提供した。このモジュールのみの変更ではルートのワークフローを編集しておらず、
それらのワークフローが実行済みとも主張していない。

通常の自動再翻訳が必要な英語の変更箇所：
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`、および
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
配下のファイルは `translations/` も `translated_images/` 変更していない。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->