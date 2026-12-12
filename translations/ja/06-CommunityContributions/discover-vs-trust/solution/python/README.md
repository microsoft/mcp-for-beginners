# Pythonでは、発見することと信頼することは同じではない

> このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ローカルのレジストリ一覧を検証し、人が承認したツール定義を固定し、
ツールの出力を引用データとして扱います。まず [ラボの概要](../../README.md)
を読んでください。

## 前提条件とセットアップ

Python 3.13.17を使用します。このディレクトリで:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linuxでは、 `source .venv/bin/activate` を代わりに使います。固定するのは
MCP SDK 2.3.0だけです。スキーマの検証には `jsonschema`を使用します。これはSDKが
すでにインストールしています。

## 実行するには

```powershell
python -W error client.py
```

クライアントは、次の3つの一覧を検証し、 `fixtures`を起動して `server.py` を介して
stdioで3回通信し、JSONレポートを出力します。これを
[期待される出力](../../README.md#run-the-lab).

選択課題はBetaで、任意です。実行のたびにフィクスチャを空き
`127.0.0.1` ポートで起動し、その後停止します:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## ファイル

| ファイル | 用途 |
| --- | --- |
| `trust_gate.py` | 一覧の検証、パッケージの照合、オリジンをキーとする許可リスト、定義のハッシュ化、ツールゲート、引用データとしての出力 |
| `server.py` | この `MCPServer` フィクスチャです。次のコマンドで実行します: `--variant trusted` または `--variant changed` stdioを介して実行します。選択課題では、 `loopback_http` これを次の場所で提供します: `127.0.0.1` AI CatalogとServer Cardを備えています。 |
| `client.py` | 3回の実行の概要 |
| `server_card.py` | Beta選択課題におけるカードの取得、検証、およびとの比較 `server/discover` |
| `server_card_elective.py` | カードのバリアントを1つ指定して選択課題を実行します |
| `skill_gate.py` | Skills選択課題におけるホスト側のゲート: マニフェストの検査、オリジンに紐づく承認、遅延検証付き読み込み、および `allowed-tools` 権限付与 |
| `fixtures/skills.json` | 記録された3つの `skills/list` スナップショット: 信頼済み、ファイル追加後、説明変更後 |
| `test_discover_vs_trust.py` | 37件のオフラインテスト |
| `fixtures/` | 有効な一覧、無効な一覧、誤った名前空間の一覧、およびそのマーカーを含むローカルのパッケージメタデータ `mcp-name` マーカー |
| `schema/` | 固定されたレジストリとServer Cardのスキーマ、それらのライセンス、および [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) URL、コミット、SHA-256ハッシュを記載 |

## 検証

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

37件のテストが成功することを確認してください。次のコマンドでも実行できます:
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

テストでは、 `127.0.0.1` 以外へのネットワーク接続も認証情報も不要で、フィクスチャは
どこにも書き込みません。ほとんどのテストはプロセス内サーバーに接続します。選択課題の
テストは空きループバックポートでHTTPフィクスチャを起動し、ドキュメントに記載されたスクリプトの
テストは `client.py` と `server_card_elective.py` をサブプロセスとして実行し、
警告をエラーとして扱います。

| テストクラス | 検証内容 |
| --- | --- |
| `ListingTests` | 有効な一覧は合格します。無効な一覧は固定されたスキーマに適合せず、誤った名前空間の一覧は名前空間と所有権の検査に失敗します。類似した名前空間、パッケージの不一致、誤ったnpmまたはOCIマーカー、バージョン範囲、変更されたスキーマのバイト列は拒否されます。 |
| `DiscoveryIsNotPermissionTests` | 発見されたツールは、許可リストに登録されるまで呼び出せません。 `readOnlyHint` は承認を与えません。承認は、設定されたオリジンに基づき、 `serverInfo`. |
| `ToolPoisoningTests` | 定義に変更がなければ合格します。説明の変更、新しいツールの追加、または注釈のみの変更は、人が承認するまでブロックされます。変更された出力や挿入されたテキストは、そのオリジンとともに引用データとして扱われます。 |
| `ServerCardElectiveTests` | Beta選択課題: 正確なカードは `server/discover` に一致し、何も許可しません。内容にずれのあるカードは `server/discover`に劣り、無効なカードはスキーマ検証に失敗します。ループバック以外の平文HTTPは拒否され、カタログ項目には次のいずれか一方だけが必要です: `url` または `data`. |
| `DocumentedScriptsTests` | どちらのスクリプトも `-W error`を指定して実行でき、標準エラーには何も出力せず、主要な結果を出力します。 |

次に戻る: [ラボの概要](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->