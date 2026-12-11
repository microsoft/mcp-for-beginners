# リビジョンを前提とせず、ホスト型エンドポイントを観察する

このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ローカル移行ラボでは、コースの7月時点の動作を検証します。ホスト型サービスは
別個に観察する対象であり、保証されるものではありません。以下の日付入りキャプチャは、公開されている
[Microsoft Learn MCPエンドポイントが](https://github.com/MicrosoftDocs/mcp) SDKクライアントに応答する様子を示しています。
ツールは呼び出しておらず、認証情報も提供していません。また、有料
リソースも使用していません。

## 2026年12月5日の観察

クライアント：Python 3.13.14、 `mcp==2.3.0`、Windows。エンドポイント：
`https://learn.microsoft.com/api/mcp`.

| UTC開始時刻 | モードと証拠 | 結果 | 証明されること |
| --- | --- | --- | --- |
| 01:47:55.487194 | [最新仕様の必須モード](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json)、1件の `server/discover` 7月仕様を使ったリクエスト `_meta` | JSON-RPCを含むHTTP 200 `-32601`: `Method 'server/discover' is not available.` クライアントは終了コード1で終了し、何も送信しません。 `initialize`. | このプローブでは、7月仕様への対応は確認できませんでした。HTTPの成功だけではRPCの成功とは言えません。このエラーだけでは、古いリビジョンかどうかは特定できません。 |
| 01:47:56.823829 | [明示的なレガシーモード](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json)、別個の接続で `initialize`, `notifications/initialized`を指定し、 `tools/list` | ハンドシェイクでは2025-11-25を要求し、サーバーは **2025-06-18**. カタログの1ページには `microsoft_docs_search`, `microsoft_code_sample_search`と `microsoft_docs_fetch`が記載されており、次のカーソルはありませんでした。 | キャプチャされた接続では2025-06-18が使用されました。ツールの一覧表示から、その実行、7月仕様での動作、サブスクリプションの配信、拡張機能への対応が確認できるわけではありません。 |

この日付の観察において、最新仕様での失敗は想定された未対応ケースであり、
暗黙にダウングレードしてよいという意味ではありません。以下の2つ目のコマンドは、明示的に選択する別個の互換性オプションです。HTTP 401または403は認可エラーであり、
古いプロトコルの証拠ではありません。観察プログラムは成功したレガシー観察として記録せず、
エラーを発生させます。
成功したレガシー観察として記録しません。

これらはデコード済みのJSON-RPCフレームとHTTPステータスの観察結果であり、パケット
キャプチャではありません。 `event` レコードは記録担当者のメモです。レガシーSDKはトランスポートの
維持管理処理も試みました。HTTP 405のステータス記録が2件ありますが、RPCメソッドはなく、
プロトコルのリビジョンも特定できません。どちらのトレースにもHTTP認証情報、
Cookie、セッションハンドルは記録されていません。
キャプチャ内のサーバー指示やツールの説明は信頼できないデータであり、
読者への指示でも、ツールを呼び出す許可でもありません。

## 意図的に再現する

通常のラボとCIは引き続きオフラインです。
[Pythonのセットアップ](../solution/python/README.md#prerequisites-and-setup)の後、
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

上記の観察では、終了コード **1**, `Wire evidence: unproven`,
とディスカバリーエラーを予期してください。自動的にレガシーモードで再試行しないでください。独立したレガシー観察を意図的に実施するには、
次のコマンドを実行します。

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

終了コード **0** と
`Wire evidence: legacy (initialize negotiated 2025-06-18)` キャプチャされた
サービスバージョンに対する結果を予期してください。今後の応答は異なる可能性があります。どちらのコマンドも全体で45秒の上限があり、UTCタイムスタンプ、クライアントバージョン、フレームを保存します。観察プログラムには、固定された公開エンドポイントが設定されており、認証情報のオプションはなく、
パスもありません。
を指定しない場合、接続も観察結果の書き込みも行わずに失敗します。 `tools/call` の指定なしでは、接続前に失敗します。
を指定しないと `--live`、接続も観察結果の書き込みも行わずに失敗します。

再確認時は新しい日付のファイルを作成し、テストを通すために過去のキャプチャを上書きしないでください。変更された結果は、ワイヤ上の証拠に基づいて分類してください。
新しい日付のファイルを作成し、テストを通すために過去のキャプチャを上書きしないでください。変更された結果は、ワイヤ上の証拠に基づいて分類してください。

## オフラインで検証する

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` はループバックのピアを使って、拒否、明示的なレガシー
一覧表示、認可エラー、ライブ環境でのオプトインを検証します。また、コミット済みの
キャプチャも読み込み、 <strong>いずれも</strong> を満たさないことを証明します。 `require_modern`これらの検証は、Microsoft Learnへのリクエストなしで
サンプルCI上で実行されます。日付入りの証拠の解釈を保護するものであり、
ライブサービスが今後も利用可能であることを保証するものではありません。

## 制限事項

- Foundry Toolboxの2つのホスト型サンプルは、引き続き <strong>未検証です</strong>: プロジェクト
  エンドポイントも実際の認証情報も使用していません。詳しくは、 [レッスン3.16](../../16-foundry-toolbox/README.md)
  と [Foundryの上級レッスン](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- を参照してください。これは1台の公開リモートサーバーに対するPythonクライアントの検証であり、Inspector、
  VS Code、ブラウザー、認証済みテナント、ホスト間の認証ではありません。
- 広告されていること `listChanged` は、通知が配信された証拠ではありません。
  タスク、Apps、認可、ツールのリモート実行は検証していません。
- は、 [12月3日の観察](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  として履歴に残されています。今回のキャプチャは再現可能な証拠を追加するものであり、
  コースの7月時点の対象を変更するものではありません。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->