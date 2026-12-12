# モジュール07の検証エビデンス

**確認日:** 2026-12-03. **対象範囲:** 英語のソースと新しいローカルPython
サンプルのみを `07-LessonsfromEarlyAdoption` 使用。この記録は、以下を検証するものではありません。
その他のモジュール、翻訳版、外部サーバー、本番環境へのデプロイ。

## 結果

置き換え後のPythonサーバーとクライアントは、公式の
`mcp==2.3.0` パッケージに対して動作します。 **9件の統合テストに合格しました** 以下を復元した後に
新しい環境に固定された直接依存関係。実際の
stdioサブプロセスと最新形式の生リクエストをテストしており、SDKのモックは使用していません。

3つのビジネスシナリオは例示です。以前に主張されていた顧客
の成果とコンプライアンスの保証は、
記事内に裏付けとなる証拠がなかったため削除しました。実際の顧客成果は引き続き <strong>未検証</strong>.

## 指摘事項と置き換え内容のエビデンス

以下の原文ソースへのリンクは、レビュー対象のベースラインに固定されており、
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`移動するブランチには固定されていません。

| 指摘事項 | 原文の根拠 | 対応とエビデンス |
| --- | --- | --- |
| 07-01：採用事例と数値的成果に出典がない | [サポートの成果](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) コストを30%削減し、一貫性を45%向上させたと主張していますが、 [財務上の成果](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) デプロイを40%高速化したと主張しています。いずれの数値にも、調査、顧客の帰属、データセット、測定方法が示されていません。 | <strong>未検証</strong>, 測定された結果ではありません。 [README.md](README.md) では、シナリオが創作であることを明示し、ドメイン上の教訓を残し、成果を測定する方法を提示しています。代わりとなる性能数値は主張していません。 |
| 07-02：Pythonのコード断片が実行可能な公式SDKの例ではない | [元のインポートとハンドラー](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) は `modelcontextprotocol.create_server`, `ServerConfig`を使用しており、アプリケーションのハンドラーも未定義です。クリーンな公式SDK環境では、 `find_spec("modelcontextprotocol")` は `None`; `mcp.server.mcpserver.MCPServer` 正常にインポートされました。 | 以下に置き換えました： [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) と [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)。これらは [公式の登録例](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)に基づいており、実際のstdioテストもあります。 |
| 07-03：医療関連のコード断片とコンプライアンス保証に、実行可能な根拠がない | [元のC言語の# コード断片](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) は `MCPHostClient`, `EncryptionLevel.Medical`と `HIPAACompliantAuthProvider` をパッケージとして/プロジェクトに実装せずに使用し、そのうえHIPAAに完全準拠していると主張しています。 | 合成データを使った医療情報参照ツールに置き換え、実行しました。臨床上の有用性とコンプライアンスは引き続き <strong>未検証</strong>; であり、臨床的・法的な評価は実施していません。削除したコード断片をコンパイルしたとは主張していません。 |
| 07-04：財務関連のコード断片に実行可能な実装がない | [元のJavaコード断片](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) は `org.mcp`, `SOCCompliantAccessControl`と、ソースもビルドマニフェストもないアプリケーション固有のプロバイダーを参照しています。 | MCP上で範囲を限定した10進演算に置き換えました。テストでは、既知の結果、ゼロ/と全額の確率および復元、最大エクスポージャー、0.5セントの丸め、無効な入力を検証します。古いコード断片のJavaコンパイルは <strong>未検証</strong>; です。このモジュールには完全なJavaプロジェクトが存在しませんでした。 |
| 07-05：再構成されたPlaywrightとAzureの例は、実行可能な公開元の実装ではない | [元のブラウザーコード](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) は `createServer` を使用しています。 `modelcontextprotocol`; [Azureのセクション](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) では、マネージドホスティングと `mcp.microsoft.com/v1` カスタムリソースを実装なしで提示しています。 | 公開元のソースへのリンクと、具体的な実験範囲に置き換えました。 [Playwrightのソース](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) では、実際のパッケージを示しています。 [Azureのソース](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) では、サービスツールとリモートホスティングを区別しています。どちらの外部実装も実行していません。 |
| 07-06：セットアップ手順に不一致のパッケージ名と古いホスト情報が含まれている | [元のベンダーガイド](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) では、VS Codeの設定を `settings.json`に誘導しており、278、319、338行には古いMarkItDown、Playwright、Dev Boxのパッケージ名が含まれています。 | [改訂版ガイド](microsoft-mcp-servers.md) では、最新のホストガイダンスと、バージョンを固定した公開元のエビデンスにリンクしています。正しいパッケージ名はPython、 `markitdown-mcp`npm、 `@playwright/mcp`およびディレクトリに掲載された `@microsoft/devbox-mcp`です。インストールは引き続き <strong>未検証</strong>; です。固定されていないワンクリックコマンドは、黙って別のものに置き換えるのではなく削除しました。 |
| 07-07：以前のFoundryコマンドは現在のサービスに関する案内ではない | [元のFoundryセットアップ](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) では、実験的なGitベースの実装をインストールします。 | その [公開元の告知](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) では、その情報が古いと明示し、リモートプレビューを案内しています。ガイドではこの違いを明確にしています。プレビューの提供状況とプロトコルのサポートは引き続き <strong>未検証</strong>. |
| 07-08：外部サーバーの説明が互換性と成果を誇張している | [元の概要](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) では、測定結果なしに実世界への効果を主張し、 [ブラウザーの逸話](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) では、実行可能な成果物なしに、生成されたテストが初回実行で合格したと主張しています。 | すべての外部連携について、明示的に <strong>未検証</strong> としたプロトコル/の実行範囲を設けました。ソースの説明は、検出結果、セキュリティ認証、測定された生産性のエビデンスではありません。利用できないSQLブログの出典と、裏付けのない逸話は削除しました。 |

これらはドキュメントとサンプルの再現性に関する指摘です。この記録では、
非公開の脆弱性情報を公開したり、網羅的な
セキュリティ評価を主張したりしていません。

## ソースとバージョンの確認

レビュー中、 [最新仕様のURL](https://modelcontextprotocol.io/specification/latest)
は次の場所にリダイレクトされました： `2026-07-28.md` 。
[バージョン付き変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
には、テストで使用したステートレスリクエスト、検出、結果メタデータ、キャッシュフィールド、
エラーコードの変更が記載されています。

公式Python SDKのタグ `v2.3.0` は、GitHubのGit参照APIを通じて
のコミットに解決されました。 `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
インストール済みパッケージのバージョンは `2.3.0`でした。登録、プロンプト、
検出、採用に関するソースリンクは [サンプルのREADME](samples/python/README.md).
にあります。ドメインのフィクスチャと数式は、学習用に独自作成したコードです。

外部の機能に関する説明は、以下の公開元のソースと照合しました。

| 公開元のリポジトリ | 確認したリビジョン | ソース |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Directory](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) および [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [非推奨化の告知](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box、SQL、Microsoft 365 Agents Toolkitの説明は、
各実装を調査した結果ではなく、Microsoftのディレクトリを出典としています。
10件の外部連携のいずれかを実行したとは主張していません。

## ローカルのチェックを再現する

PowerShellでリポジトリのルートから実行します：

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

記録された実行では、仮想環境はリポジトリにコミットせず、セッションの成果物
ストレージに配置しました。コマンドでは、その環境のPython実行ファイルの
絶対パスを使用しました。上記の相対パスを使う方法は、
同等のコントリビューター向け手順です。

| チェック項目 | 確認された結果 |
| --- | --- |
| ランタイム | Windows x64、CPython `3.13.17` |
| 依存関係の新規復元 | 終了コード0； `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | 終了コード0； `No broken requirements found.` |
| Pythonのコンパイル | 終了コード0 |
| Pytest | 終了コード0； `9 passed` |
| ドキュメント記載のクライアント | 終了コード0；以下に確認されたフィールドを記載 |
| Markdownのlint | 終了コード0；CLI `0.24.2`、エンジン `0.42.2` |

クライアントで確認されたフィールド (抜粋であり、出力全体ではありません):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

以下の [統合テスト](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) で確認しています：

- キャッシュを無効にした状態でサーバーから実際に検出し、その後、型付きの
  機能チェック、ツール、リソース、プロンプトを実行。
- 両方のサポートトピックと人手レビューのマーカー、固定された医療フィクスチャ、
  および `"12.00"` 予想損失の結果。
- 5つの財務上の境界ケース。ゼロから/全額までの損失上限、最大
  エクスポージャー、0.5セントでの四捨五入を含みます。
- 不明な/に対する明示的なエラー、フィクスチャ引数の欠落、および14種類の無効な
  財務値。非有限値、負の値、範囲外の値、
  過剰な精度、型違い、指数表記、末尾の改行を含みます。
- リソースが見つからない場合のJSON-RPC `-32602`.
- ドキュメント記載のクライアント全体を別プロセスとして実行。
- 初期化 **不要の生stdioによる検出と一覧表示**, 必須の結果
  およびキャッシュフィールド、サーバーのIDメタデータ、未対応バージョンの `-32022`.

生リクエストは、高水準クライアントのシリアライズとは独立しています。
網羅的なプロトコル適合性テストではありません。

## Inspector CLIによる独立した確認

2026-12-03、公式Inspector CLIはバージョン `2.17.0` を報告し、
新しいサーバーのツールを正常に一覧表示および呼び出しました。実行 <strong>モダン</strong> モードでの結果です。
読み取り専用のソースチェックアウトは、以下であることを確認しました：
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.jsの報告値は `v26.14.0`でした。これはその **ソースからビルドしたCLI**,
のエビデンスであり、公開npmパッケージ、ブラウザーUI、Inspectorのリポジトリの監査に関するものではありません。

どちらの呼び出しも終了コード0でした。 `tools/list` は、次の3つのツールを返しました：
`lookup_support_article`, `get_training_case`、および `estimate_demo_expected_loss`.
を呼び出すと、 `estimate_demo_expected_loss` 次の値が返されました： `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`、および `formula_version="demo-el-v1"`.

以下のコマンドでは、上記と同じPython環境を使用します。 `$node` を次の値に設定します：
Node実行ファイル、 `$inspector` をソースビルドの
`clients\cli\build\index.js`に設定し、 `$artifacts` を既存の非公開の一時
ディレクトリに設定します。このディレクトリには `inspector-client.json` を配置し、 `{}`を指定します。設定と状態は
その一時ディレクトリに保存され、別のユーザーのInspector設定には保存されません。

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
キー/と値の型変換に頼らず、10進数の入力を文字列のまま保持します。各コマンドは、それぞれ独自のstdioサーバープロセスを起動します。
記録された実行では、対応する完全な結果JSONファイルと
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`、および
`module07-inspector-loss.stderr.log` をセッションの成果物ストレージに保存しました。解析した
結果について、ツールが厳密に3つであることと、合成データによる
予想損失の結果が成功していることを確認しました。値は `"12.00"`.

これにより、ローカルサーバーについてのみ、別のクライアントでのエビデンスが追加されます。
外部連携、HTTP、UIのワークフロー、完全なプロトコル適合性を検証するものではありません。

## 制限事項と継続的な検証

**未検証:** のHTTPトランスポートとヘッダー、リモートOAuth/認可、クラウド
デプロイ、ブラウザーのワークフロー、EHR/データベース連携、プロバイダー呼び出し、
臨床的有効性、リスクモデルの妥当性、コンプライアンス、外部サーバーの
リビジョン、Windows以外での実行、およびCPython以外のランタイム
`3.13.17`。ローカルのフィクスチャテストでは、これらはいずれも必要とせず、実行もしていません。

依存関係は直接依存パッケージのバージョンを固定したもので、推移的依存関係を完全に固定するロックファイルではありません。
今後のパッケージ提供状況やクリーンな環境での復元には、新たなエビデンスが必要です。
これらのチェックに合格しても、将来にわたる最新性や安全性が確立されるわけではありません。

検証の手順は、 `requirements-test.txt`、上記のpytest
コマンド、およびドキュメント記載のクライアントコマンドで構成されます。この内容は、
調整担当のルートCIオーナーに提供しました。このモジュールのみの変更では、ルートのワークフローを編集しておらず、
それらのワークフローが実行済みだとも主張していません。

通常の自動再翻訳が必要な英語の変更：
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`、および
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
配下のファイルは変更していません。 `translations/` または `translated_images/` 配下のファイルも変更していません。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->