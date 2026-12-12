# ローカルCSVの投稿例

このレッスンでは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 中級。 **所要時間:** 45～90分（セットアップと
依存関係のダウンロードを除く）。

このカリキュラムで作成したサーバーでは、公式Python SDKを使って、
データベース、モデル、APIキー、ネットワークサービスを使わずに役立つ貢献をする方法を紹介します。
使用しているのは `mcp==2.3.0` およびCPythonです `3.13.17`。SDKの最低Pythonバージョン
は3.10です。このサンプルでは、ほかのランタイムは十分に検証されていません。

## このレッスンで行うこと

ローカルサーバーを起動するクライアントを実行し、ツールを検出して、
CSVを要約、絞り込み、変換する (カンマ区切り値) テキストを実行します。次に、クライアントのフィルターを変更して、結果を予想します。基本的なPython、JSON、
ターミナル、およびMCPのツール呼び出しに関する知識が必要です。これらは
から学べます。
[コミュニティレッスン](../../README.md).

このリポジトリのローカルコピー、CPython `3.13.17`、ターミナル、
および固定バージョンのパッケージをインストールするためのネットワーク接続が必要です。アカウントやAPIキーは
不要です。合成データを使用してください。個人情報や機密情報を含むCSVデータを、サンプルコード、公開イシュー、ログに含めないでください。
。

## セットアップと実行

リポジトリのルートからサンプルディレクトリに移動し、分離された
Python環境を作成します。パッケージのインストールにはネットワーク接続が必要ですが、サンプルの
実行には必要ありません。

選択したCPythonを使ってWindows PowerShellで `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

macOSまたはLinuxの場合：

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

続行する前に、バージョンの出力を確認してください。テストとクライアントの実行が確認されているのは
Linux上のCPython `3.13.17`です。macOSとWindowsでの仮想環境の新規作成手順と
CPython `3.13.17` の組み合わせは、 <strong>未検証</strong> です。実行されていないためです。WindowsでCPythonを使うと
、 `3.13.14`ツール検出や終了処理で、ときおりタイムアウトが発生しました。
これは必ずしもセットアップの誤りを示すものではありません。
実行時のみの利用には、代わりに `requirements.txt` をインストールしてください。テストコマンドでは
が必要です。 `requirements-test.txt`.

クライアントは `csv_server.py` を同じインタープリターで起動し、実際の
`server/discover`を送信して、その結果を確認して採用し、ツールを一覧表示して、すべての
3つの操作を呼び出します。新しいリビジョンを固定しており、従来の初期化ハンドシェイクにはフォールバックしません。失敗は成功した結果として表示されず、そのまま伝播します。サーバーはプロトコルメッセージのみを標準出力に書き込み、
SDKの診断情報は標準エラー出力に書き込みます。
。
。

JSON出力には `protocol: "2026-07-28"`、次の名前のツール
`csv_processor`、次を含む要約 `rowCount: 2`、ニューヨークのGraceを返すフィルター
、および変換された2件のレコードが含まれます。 `supported_versions` は実際に
サーバーが通知した一覧であり、サポートするリビジョンが1つだけだというハードコードされた想定ではありません。
。

## 別のフィルターを試す

1. テキストエディターで `client.py` を開きます。 `filter_value="York"` を探して
   `York` を `London`に変更します。ファイルを保存します。
2. サンプルディレクトリから、同じインタープリターを使ってクライアントを再実行します。
   `.\.venv\Scripts\python.exe client.py` PowerShellでは
   `.venv/bin/python client.py` macOSまたは/Linuxでは。
3. で `results.filter`が `filteredRowCount` となり、 `1` が `data` となることを確認します。
   Grace（ニューヨーク）ではなくAda（ロンドン）が含まれます。要約と
   変換結果には、引き続き両方のレコードが含まれます。
4. を `London` に戻して保存します。クライアントとテストを再実行し、 `York` 元のサンプルに戻ったことを確認します。
   。

フィルターがロンドンに一致したのはなぜでしょうか。フィルター値が
フィールド内に大文字と小文字を区別するリテラル部分文字列として含まれているかを確認するためです。 `city` 。

## トラブルシューティング

- **Pythonのバージョンが異なる、またはコマンドが見つからない:** CPythonをインストールし、
  `3.13.17` バージョン指定付きのインタープリターがターミナルのパスに含まれていることを確認してください。
  そのインタープリターを使って仮想環境を作り直します。
- **パッケージのインストールに失敗する:** ネットワーク接続を確認し、このディレクトリからインストール
  コマンドを再実行してください。テスト用の依存関係にもSDKが含まれています。
- **`No module named mcp` または `pytest`:** 仮想環境のPythonを使い、
  上記の手順でその環境に `requirements-test.txt` をインストールしてください。
- **`server/discover` タイムアウトする:** 仮想環境で、
  文書に記載されたPythonのバージョンと依存関係が使われていることを確認してから、再試行してください。クライアントの待機時間は
  10秒です。サーバーの起動に時間がかかると、この制限を超えることがあります。
- **CSVのヘッダーまたは行幅に関するエラーが表示される:** 空欄のない一意なヘッダーを用意し、
  各行のフィールド数をヘッダーと一致させてください。下記の制限を参照してください。
- **フィルター実験後にクライアントまたはテストが失敗する:** を `York` 内で
  `client.py`に戻してください。文書化されたクライアントのテストでは、元のサンプルを想定しています。

## ツールの仕様

すべての呼び出しで必要なのは `csv_data` (CSVテキスト) と `operation`.

| 操作 | 追加の引数 | 構造化された結果 |
| --- | --- | --- |
| `summary` | なし | 列、件数、先頭5行のサンプル |
| `filter` | `filter_column`, `filter_value` | 件数と一致したレコード |
| `convert` | なし | `columns`, `rowCount`、すべての行が `data` |

要約のフィールドは `columns`, `columnCount`, `rowCount`、および `sampleRows`.
フィルターのフィールドは `originalRowCount`, `filteredRowCount`、および `data`.

フィルタリングでは、大文字と小文字を区別する <strong>リテラル部分文字列</strong> 一致を行い、正規表現は使いません。
空のフィルター値はすべての行に一致します。別の操作にフィルター引数を指定するとエラーになります。変換では値を文字列として保持し、
などの識別子も例外ではありません。
ヘッダーのみのCSVも有効で、 `"001"`データ行は返されません。
。

サーバーが受け付けるのは、最大16,384 UTF-8バイト、データ行100行、列32列です。
ヘッダーは空欄不可かつ一意でなければならず、すべてのレコードの幅はヘッダーと一致する必要があります。
引用符で囲まれたカンマや改行も使用できます。フィールドがない空レコードは幅の不一致として拒否されます。
入力の欠落、未対応の操作、不正なCSV、
および上限超過は、ツールのエラー結果として明示されます。

サーバーはURLを受け付けず、ファイルを開かず、数式を評価せず、数値データ型を推測しません。
変換ではJSON互換のレコードを返しますが、スプレッドシートをエクスポートするわけではありません。
これらはアプリケーションレベルの制限であり、トランスポートレベルのメッセージサイズやレートの制限ではありません。
ホスト側でも、受信メッセージ、同時実行数、プロセス全体のリソースを制限する必要があります。
このローカル演習では、リモートHTTPへのデプロイ、認証、レジストリへの公開、
またはホストUIとの統合は扱いません。
。

## テスト

`python -m pytest -q` では、実際のサブプロセスと標準入出力を通じて、インストール済みの公式SDKを
モックのトランスポートを使わずにテストします。ツールの検出、生成された入力スキーマ、
3つすべての操作、リテラルによるフィルタリング、引用符付きフィールド、文字列値の保持、空の結果、不正な入力、
厳密な上限と上限違反、および文書化されたクライアントを検証します。生のワイヤーレベルのテストでは、新しい
メタデータ、完全な結果エンベロープ、未対応バージョンの拒否を、
を送信せずに確認します。
。 `initialize`.

これらのPythonソースファイルにはコンパイルや/ビルド手順はありません。インストール、
インポート、テスト、エンドツーエンドのクライアント実行が、実行可能なチェックとして重要です。
これはパッケージ配布物のビルドではありません。

## 参考資料

CSVの動作はカリキュラム用のコードであり、MCP標準ライブラリの組み込み機能ではありません。
ここで使用するSDKのAPIについては、以下を参照してください。

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`、型から導出されるスキーマ、公式パッケージ名。
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  ツールの登録と標準入出力によるサーバーの実行。
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` アプリケーションで発生したエラーを明示するためのものです。
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  クライアントの固定バージョンモードと型付きの検出/一覧/呼び出し結果。
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` および `adopt`.

プロトコルの参考資料：
[MCPのバージョン管理と互換性](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## 主なポイント

クライアントはローカルツールを検出し、CSVテキストを渡して呼び出します。サーバーは
構造化された結果を返し、文字列を保持し、不正な入力を拒否します。

## 次のステップ

に戻るか、 [コミュニティレッスン](../../README.md)、または次のレッスンへ進んでください：
[初期導入から得た教訓](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->