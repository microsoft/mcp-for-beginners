# ラボ 3：天気サーバーの構築とデバッグ

MCP SDK を使って型付きの天気ツール、リソース、プロンプトを公開し、 **2.3.0**,
stdio と Streamable HTTP 経由でその動作を調べます。
このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**レベル:** 中級。 **所要時間:** 45～90分（セットアップ、ダウンロード、
クラウドのプロビジョニングを除く）。

## 学習目標

- 入力制約と構造化されたツール出力を宣言する。
- ツール実行エラーと JSON-RPC プロトコルエラーを区別する。
- ツールと併せてリソースとプロンプトを公開する。
- レガシーなハンドシェイクを使わずに、現行プロトコルのサーバーをデバッグする。
- 生成された Toolkit ファイルがあると仮定せずに、互換性のあるデスクトップホストへ接続する。

## 前提条件

以下を完了してください： [ラボ 2](../lab2/README.md)。CPython を使用します。 **3.13.17**, 任意の
debugpy **1.8.22**, と、任意の Inspector（ **2.18.0** Node.js **26.14.0 LTS**.
すべてのインストール/および実行コマンドは、 [天気サンプルの README](code/weather_mcp/README.md).

## サーバーを確認する

MCP の <strong>ツール</strong> は操作を実行し、 <strong>リソース</strong> は次によって識別されるデータを提供し、
URI、および <strong>プロンプト</strong> は再利用可能なメッセージテンプレートです。スキーマは、
クライアントがツールを呼び出す前に確認できるフィールドと制約を記述します。

開いてください： [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` は SDK 2.x の高水準サーバークラスで、1.x の
`FastMCP` という名前に代わるものです。 `get_weather` 関数は、空でなく上限のある
場所を受け取り、Pydantic `Weather` モデルを返します。SDK は入力と
出力の両方のスキーマを生成し、 `structuredContent`.

このツールはランダムな天気予報ではなく、決定論的な学習用データを返します。
その `source` フィールドは、結果が実際の天気ではないことを示します。空または空白だけの
場所を指定するとエラーになり、エラーが成功した文字列として返されることはありません。

この `weather://guide` リソースはこの制限を説明します。 `weather_report`
プロンプトはモデルにその点を明示するよう求めます。Inspector で3種類すべての機能を一覧表示して呼び出してください。プロンプトテンプレートと、
ツールを自動的に実行する指示とを混同しないでください。
。

## 実行して接続する

次の手順に従ってください： [サンプルのセットアップ](code/weather_mcp/README.md#install-and-run).
エントリーポイントは、 `stdio`, `http`にも対応し、 `streamable-http` エイリアスも使えます。
HTTP は `http://127.0.0.1:3001/mcp`でリッスンし、Host/と Origin のチェック、
JSON 応答、およびステートレスなリクエストを明示的に使用します。

現行プロトコルの Toolkit Agent Builder で、このエンドポイントをカスタムの
Streamable HTTP MCP サーバーとして追加し、利用可能なモデルデプロイメントを選択します。次のように質問してください：
`What does the Seattle weather fixture say, and is it a live forecast?`
回答で合成データであることが明示されているか確認してください。

承認済みのデプロイメントがない場合は、Agent Builder を使わず、
Inspector または以下の自動テストを使用してください。このサンプルには
Agent Builder の自動起動プロファイルは含まれていません。

## デバッグと検証

次を使用してください： [Inspector のソースセットアップと CLI コマンド](../inspector/README.md).
サーバーを検出し、ツール、/リソース、/プロンプトを一覧表示し、 `get_weather`を呼び出し、
`weather://guide`を読み取り、 `weather_report` 場所を引数として取得します。
構造化されたツールコンテンツと利用可能なキャッシュヒントを確認してください。Inspector の
CLI では、ワイヤーエンベロープの `resultType: "complete"`.
シアトルの場合、 `temperature_c` 21, `condition` `Sunny`と、結果が学習用の固定データであることを示す `source`
が期待されます。同じ値は、
どの都市の天気予報でもありません。

この [サンプルのデバッグ手順](code/weather_mcp/README.md#debug-and-test)
では、debugpy をループバックインターフェースでのみ起動します。 `get_weather`にブレークポイントを設定し、
VS Code を接続して、クライアントから呼び出します。デバッガープロセスが起動しただけでは、
視覚的なホストが接続した証拠にはなりません。

モジュールルートの検証環境から、次を実行してください：

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

これらは Python 関数だけを呼び出すものではなく、実際の SDK ルートです。テストでは、
現行のメタデータとルーティングヘッダー、リソース、/プロンプト、無効な入力、
リソース不在エラー `-32602`、および初期化やセッション ID を使わない独立した HTTP リクエストを
対象としています。

## 確認とトラブルシューティング

ツールとリソースの両方を公開するのはなぜでしょうか？ツールは場所に関する構造化された
観測結果を返し、リソースはその解釈方法を説明します。
プロンプトはテンプレートであり、それ自体がツールを呼び出すことはありません。空の場所は
天気予報ではなくエラーになります。

HTTP ポートが使用中の場合や Inspector が接続できない場合は、別のリスナーを停止し、
URL とトランスポートを次の
[サンプルのトラブルシューティング](code/weather_mcp/README.md#troubleshooting).

3種類すべての機能とその制限を確認しました。
[前のレッスン「ラボ 2」に戻る](../lab2/README.md)か、次に進んでください：
[ラボ 4：開発ワークフローを自動化する](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->