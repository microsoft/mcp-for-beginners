# ラボ 3：天気サーバーの構築とデバッグ

MCP SDK を使って型付きの天気ツール、リソース、プロンプトを公開し、 **2.3.0**,
その後、stdio と Streamable HTTP 経由でそれらの動作を確認します。
このレッスンの対象は [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**レベル:** 中級。 **所要時間:** 45～90 分（セットアップ、ダウンロード、
クラウドのプロビジョニングを除く）。

## 学習目標

- 入力制約と構造化ツール出力を宣言する。
- ツール実行エラーと JSON-RPC プロトコルエラーを区別する。
- ツールに加えてリソースとプロンプトを公開する。
- レガシーなハンドシェイクを使わずに、現行プロトコルのサーバーをデバッグする。
- 生成された Toolkit ファイルがあることを前提とせず、互換性のあるデスクトップホストに接続する。

## 前提条件

「 [ラボ 2](../lab2/README.md)」を完了してください。CPython **3.13.17**, は任意です。
debugpy **1.8.22**, と Inspector も任意です。 **2.18.0** Node.js を使用する場合は **26.14.0 LTS**.
すべてのインストールと/実行コマンドは、 [weather sample README](code/weather_mcp/README.md).

## サーバーを確認する

MCP の <strong>ツール</strong> は処理を実行し、 <strong>リソース</strong> は URI で識別されるデータを提供し、
一方、 <strong>プロンプト</strong> は再利用可能なメッセージテンプレートです。スキーマは、
クライアントがツールを呼び出す前に確認できるフィールドと制約を記述します。

次を開きます： [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` は SDK 2.x の高水準サーバークラスで、1.x の
`FastMCP` という名前に代わります。 `get_weather` 関数は、制約付きの空でない
を受け取り、Pydantic の `Weather` モデルを返します。SDK は入力スキーマと出力スキーマの両方を生成し、
また、 `structuredContent`.

このツールは、ランダムな予報ではなく、学習用の決定論的なデータを返します。
その `source` フィールドには、結果が実際の天気ではないことが記されています。空または空白のみの
地点名を指定するとエラーになり、エラーが成功した文字列として返されることはありません。

この `weather://guide` リソースはこの制限を説明します。 `weather_report`
プロンプトはモデルにこの点を明示するよう求めます。Inspector で3種類すべての機能を一覧表示して呼び出してください。プロンプトテンプレートと、ツールを自動的に実行する指示を混同しないでください。
テンプレートと、ツールを自動的に実行する指示を混同しないでください。
ツールを自動的に実行する指示と混同しないでください。

## 実行と接続

次の手順に従います： [サンプルのセットアップ](code/weather_mcp/README.md#install-and-run).
エントリーポイントは `stdio`, `http`もサポートしており、 `streamable-http` エイリアスも利用できます。
HTTP は次のアドレスで待ち受け、 `http://127.0.0.1:3001/mcp`明示的な Host と/Origin のチェック、
JSON レスポンス、およびステートレスなリクエストを使用します。

現行プロトコルの Toolkit Agent Builder で、このエンドポイントをカスタムの
Streamable HTTP MCP サーバーとして追加し、利用可能なモデルデプロイメントを選択します。次のように尋ねてください：
`What does the Seattle weather fixture say, and is it a live forecast?`
回答で合成データであることが明示されるか確認します。

承認済みのデプロイメントがない場合は、Agent Builder を使わず、
Inspector または以下の自動テストを使用してください。このサンプルには
Agent Builder の自動起動プロファイルは含まれていません。

## デバッグと検証

次を使用します： [Inspector のソースセットアップと CLI コマンド](../inspector/README.md).
サーバーを検出し、ツール、/リソース、/プロンプトを一覧表示して、 `get_weather`を呼び出し、
`weather://guide`を読み取り、 `weather_report` 地点名を引数として指定して取得します。
構造化されたツールの内容と利用可能なキャッシュヒントを確認します。Inspector の
CLI では、ワイヤーエンベロープの `resultType: "complete"`.
シアトルの場合、 `temperature_c` 21, `condition` `Sunny`と、結果が学習用の固定データであることを示す `source`
が返されることを想定してください。同じ値が、
どの都市の予報にもなるわけではありません。

この [サンプルのデバッグ手順では、](code/weather_mcp/README.md#debug-and-test)
debugpy をループバック上でのみ起動します。 `get_weather`にブレークポイントを設定し、
VS Code を接続して、クライアントから呼び出します。デバッガープロセスが起動しただけでは、
ビジュアルホストが接続した証拠にはなりません。

モジュールルートの検証環境から、次を実行します：

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

これらは Python 関数を直接呼び出すだけではなく、実際の SDK ルートを使います。テストでは、
現行のメタデータとルーティングヘッダー、リソース、/プロンプト、無効な入力、
存在しないリソースのエラー `-32602`、さらに初期化やセッション ID を使わない独立した HTTP リクエストを
検証します。

## 確認とトラブルシューティング

ツールとリソースの両方を公開するのはなぜですか？ツールは地点に関する構造化された
観測結果を返し、リソースはその解釈方法を説明します。
プロンプトはテンプレートであり、それ自体がツールを呼び出すわけではありません。空の地点名は
予報ではなくエラーです。

HTTP ポートが使用中の場合や Inspector が接続できない場合は、別のリスナーを停止し、
URL とトランスポートを
[サンプルのトラブルシューティング](code/weather_mcp/README.md#troubleshooting).

のセクションで確認してください。3種類すべての機能とその制限について学びました。
[前のレッスン「ラボ 2」](../lab2/README.md)に戻るか、次の
[ラボ 4：開発ワークフローの自動化](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->