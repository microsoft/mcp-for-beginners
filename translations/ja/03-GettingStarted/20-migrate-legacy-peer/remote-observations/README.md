# リビジョンを前提とせずにホスト型エンドポイントを観察する

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ローカルの移行ラボでは、コースの7月時点の動作を確認します。ホスト型サービスは
別個の観察対象であり、保証ではありません。以下の日付付きキャプチャは、公開されている
[Microsoft Learn MCPエンドポイントが](https://github.com/MicrosoftDocs/mcp) に応答している様子を示します
SDKクライアント。ツールは呼び出しておらず、認証情報も提供せず、有料の
リソースも使用していません。

## 2026年12月5日の観察

クライアント: Python 3.13.14、 `mcp==2.3.0`、Windows。エンドポイント:
`https://learn.microsoft.com/api/mcp`.

| UTC開始時刻 | モードと証拠 | 結果 | 証明されること |
| --- | --- | --- | --- |
| 01:47:55.487194 | [最新の必須方式](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json)、1回の `server/discover` 7月仕様のリクエスト `_meta` | JSON-RPCを含むHTTP 200 `-32601`: `Method 'server/discover' is not available.` クライアントは終了コード1で終了し、何も送信しません `initialize`. | このプローブでは7月仕様のサポートは確認できませんでした。HTTPの成功だけではRPCの成功を意味しません。エラーだけでは、より古いリビジョンであるとは特定できません。 |
| 01:47:56.823829 | [明示的なレガシー方式](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json)、別個の接続で `initialize`, `notifications/initialized`、および `tools/list` | ハンドシェイクでは2025-11-25を要求し、サーバーは **2025-06-18**. カタログの1ページには `microsoft_docs_search`, `microsoft_code_sample_search`、および `microsoft_docs_fetch`が掲載され、次のカーソルはありませんでした。 | キャプチャした接続では2025-06-18が使用されました。ツールの一覧表示によって、その実行、7月の動作、サブスクリプション配信、拡張機能のサポートが確認されたわけではありません。 |

最新方式での失敗は、この日付付き観察では想定どおりの未サポートケースであり、
暗黙にダウングレードしてよいという意味ではありません。以下の2つ目のコマンドは、別個の
明示的な互換性の選択です。HTTP 401または403は認可エラーであり、
古いプロトコルの証拠ではありません。オブザーバーは成功したレガシー観察として記録せず、
エラーを発生させます。

これらはデコード済みのJSON-RPCフレームとHTTPステータスの観察結果であり、パケット
キャプチャではありません。 `event` の記録はレコーダーの注記です。レガシーSDKは、トランスポートの後処理も試みました。
HTTP 405のステータス記録が2件ありますが、RPCメソッドはなく、
プロトコルのリビジョンも特定できません。どちらのトレースにも、HTTP認証情報、
Cookie、セッションハンドルは記録されていません。
キャプチャ内のサーバー命令やツールの説明は信頼できないデータであり、
読者への指示でも、ツールを呼び出す許可でもありません。

## 意図的に再現する

通常のラボとCIは引き続きオフラインです。
[Pythonのセットアップ](../solution/python/README.md#prerequisites-and-setup)の後、
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

上記の観察では、終了コードとして **1**, `Wire evidence: unproven`,
とディスカバリーエラーが想定されます。レガシー方式で自動的に再試行しないでください。意図的に独立した
レガシー方式での観察を行うには、

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

終了コードとして **0** と
`Wire evidence: legacy (initialize negotiated 2025-06-18)` キャプチャしたサービスバージョンの
が想定されます。今後の応答は異なる場合があります。どちらのコマンドにも45秒の
全体制限時間があり、UTCタイムスタンプ、クライアントのバージョン、フレームを保存します。オブザーバーには
固定の公開エンドポイントがあり、認証情報のオプションも `tools/call` パスもありません。
がない場合は、 `--live`接続や観察結果の書き込みを行う前に失敗します。

再確認するときは新しい日付付きファイルを作成し、テストに合格させるために過去のキャプチャを上書きしないでください。変化した結果は、ワイヤ上の証拠に基づいて分類してください。
新しい結果を、テストに合格させるために過去のキャプチャへ上書きしないでください。変化した結果は、ワイヤ上の証拠に基づいて分類してください。

## オフラインで検証する

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` はループバックのピアを使用して、拒否、明示的なレガシー方式の
一覧表示、認可エラー、ライブでのオプトインを確認します。また、コミット済みの
キャプチャを読み込み、 <strong>どちらも</strong> を満たさないことを証明します `require_modern`。これらのチェックは
Microsoft Learnへのリクエストを行わずにサンプルCIで実行されます。これらが保護するのは、
日付付き証拠の解釈であり、ライブサービスが継続して利用可能であることではありません。

## 制限事項

- Foundry Toolboxのホスト型の例2件は、引き続き <strong>未検証</strong>: プロジェクトのエンドポイントも実際の認証情報も使用していません。
  参照先: [レッスン3.16](../../16-foundry-toolbox/README.md)
  および [Foundry上級レッスン。](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- これは、単一の公開リモートサーバーに接続するPythonクライアントの検証であり、Inspector、
  VS Code、ブラウザー、認証済みテナント、ホスト間の適合性を検証したものではありません。
- の告知は `listChanged` 通知が配信された証拠にはなりません。
  Tasks、Apps、認可、ツールのリモート実行は検証していません。
- この [12月3日の観察](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  は履歴として保持されています。これらのキャプチャは、
  コースの7月時点の対象を変更せずに、再現可能な証拠を追加するものです。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->