# Pythonでは、発見することと信頼することは同じではない

> このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ローカルレジストリの一覧を検証し、人が承認したツール定義を固定し、
ツールの出力を引用データとして保持します。まず [ラボの概要](../../README.md)
を読んでください。

## 前提条件とセットアップ

Python 3.13.17を使用します。このディレクトリで、

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linuxでは、次のコマンドで有効化します。 `source .venv/bin/activate` を代わりに使用します。固定するのは
MCP SDK 2.3.0だけです。スキーマ検証には `jsonschema`を使用します。これはSDKが
すでにインストールしています。

## 実行

```powershell
python -W error client.py
```

クライアントは、次の3つの一覧を検証し、 `fixtures`を起動して `server.py` stdio経由で3回実行し、JSONレポートを出力します。これを
期待される出力
[と比較してください。](../../README.md#run-the-lab).

選択式の課題はBetaで、任意です。実行するたびに、フィクスチャを空いている
`127.0.0.1` ポートで起動し、その後停止します。

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## ファイル

| ファイル | 目的 |
| --- | --- |
| `trust_gate.py` | 一覧の検証、パッケージの照合、オリジンをキーとする許可リスト、定義のハッシュ化、ツールのゲート、引用データとしての出力 |
| `server.py` | この `MCPServer` フィクスチャ。次のコマンドで実行します。 `--variant trusted` または `--variant changed` stdio経由で実行します。選択式の課題では、 `loopback_http` で提供されます。 `127.0.0.1` AI CatalogとServer Cardを備えています。 |
| `client.py` | 3回実行する手順 |
| `server_card.py` | Betaの選択式課題における、カードの取得、検証、および `server/discover` |
| `server_card_elective.py` | との比較 |
| `skill_gate.py` | Skillsの選択式課題におけるホスト側のゲート：マニフェストの確認、オリジンに紐づく承認、遅延検証付き読み取り、および `allowed-tools` 権限付与 |
| `fixtures/skills.json` | 記録された3つの `skills/list` スナップショット：信頼済み、ファイル追加後、説明変更後 |
| `test_discover_vs_trust.py` | オフラインテスト37件 |
| `fixtures/` | 有効な一覧、無効な一覧、名前空間が誤った一覧、およびローカルのパッケージメタデータとその `mcp-name` マーカー |
| `schema/` | 固定されたレジストリとServer Cardのスキーマ、そのライセンス、および [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) URL、コミット、SHA-256ハッシュを含む情報 |

## 検証

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

テスト37件が成功することを確認してください。次のコマンドでも実行できます。
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

テストでは、次のもの以外とのネットワーク通信は行わず、 `127.0.0.1` 認証情報も使用しません。また、フィクスチャが
どこにも書き込みを行うことはありません。大半のテストはプロセス内サーバーに接続します。選択式の課題の
テストはHTTPフィクスチャを空いているループバックポートで起動し、ドキュメント記載のスクリプトの
テストは `client.py` と `server_card_elective.py` をサブプロセスとして実行し、
警告をエラーとして扱います。

| テストクラス | 検証内容 |
| --- | --- |
| `ListingTests` | 有効な一覧は合格します。無効な一覧は固定されたスキーマに適合せず、名前空間が誤った一覧は名前空間と所有権の検証で失敗します。類似した名前空間、パッケージの不一致、誤ったnpmまたはOCIマーカー、バージョン範囲、変更されたスキーマのバイト列は拒否されます。 |
| `DiscoveryIsNotPermissionTests` | 発見されたツールは、許可リストに追加されるまで呼び出せません。 `readOnlyHint` は承認を付与しません。承認は、設定されたオリジンに基づき、 `serverInfo`. |
| `ToolPoisoningTests` | 定義に変更がなければ合格します。説明の変更、新しいツール、または注釈のみの変更は、人が承認するまでブロックされます。変更された出力や挿入されたテキストは、そのオリジンとともに引用データとして保持されます。 |
| `ServerCardElectiveTests` | Betaの選択式課題：正確なカードは `server/discover` と一致し、何も付与しません。ドリフトしたカードは `server/discover`より優先されます。無効なカードはスキーマ検証に失敗し、ループバック以外の通常のHTTPは拒否され、カタログ項目には次のいずれか一方だけが必要です： `url` または `data`. |
| `DocumentedScriptsTests` | どちらのスクリプトも `-W error`で実行でき、標準エラー出力には何も書き込まず、主な結果を出力します。 |

に戻る： [ラボの概要](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->