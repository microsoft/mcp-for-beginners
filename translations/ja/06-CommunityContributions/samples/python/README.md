# ローカルCSV貢献の例

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 中級。 **所要時間:** セットアップと
依存関係のダウンロードを除き、45～90分。

このカリキュラム作成のサーバーは公式Python SDKを使用し、
データベース、モデル、APIキー、ネットワークサービスを使わずに、実用的な貢献の例を示します。
これには `mcp==2.3.0` およびCPythonを使用します `3.13.17`。SDKの最小Pythonバージョン
は3.10です。このサンプルでは、ほかのランタイムは十分に検証されていません。

## このレッスンで行うこと

ローカルサーバーを起動してツールを検出し、CSVを要約、
フィルター処理、変換するよう依頼するクライアントを実行します (カンマ区切り値) テキストを対象にします。次に、クライアントのフィルターを変更して、結果を予測します。基本的なPython、JSON、
ターミナル、およびMCPツール呼び出しの知識が必要です。これらについては、
で学んだ内容を使います。
[コミュニティレッスン](../../README.md).

このリポジトリのローカルコピー、CPython `3.13.17`、ターミナル、
および固定バージョンのパッケージをインストールするためのネットワーク接続が必要です。アカウントやAPIキーは
不要です。合成データを使用してください。個人情報や機密情報を含むCSVデータを、サンプルコード、公開課題、ログに含めないでください。
例のコード、公開課題、ログに含めないでください。

## セットアップと実行

リポジトリのルートからサンプルディレクトリに移動し、分離された
Python環境を作成します。パッケージのインストールにはネットワーク接続が必要ですが、
サンプルの実行には不要です。

選択したCPythonを使ってWindows PowerShellで実行する場合、 `PATH`:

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

続行する前に、バージョン出力を確認してください。テストとクライアントは、
Linux上のCPython `3.13.17`で実行されています。macOSおよびWindowsでの仮想環境の新規作成手順と
CPython `3.13.17` の組み合わせは、 <strong>未検証</strong> です。実行されていないためです。WindowsでCPython
を使用した場合、 `3.13.14`断続的な検出および終了時のタイムアウトが発生しました
が、これは必ずしもセットアップの誤りを示すものではありません。
実行のみを行う場合は、代わりに `requirements.txt` をインストールしてください。テストコマンドには
が必要です。 `requirements-test.txt`.

クライアントは、 `csv_server.py` を同じインタープリターで起動し、実際の
`server/discover`を送信して、その結果を確認して採用し、ツールを一覧表示して、3つの操作すべてを呼び出します。
最新のリビジョンを固定しており、従来の初期化ハンドシェイクにはフォールバックしません。失敗は成功結果として表示されず、呼び出し元に伝播します。
失敗は成功結果として表示されず、呼び出し元に伝播します。サーバーはプロトコルメッセージのみを標準出力に書き込み、
SDKの診断情報は標準エラー出力に書き込みます。
SDKの診断情報は標準エラー出力に書き込みます。

JSON出力には `protocol: "2026-07-28"`、次の名前のツール
`csv_processor`、次の内容の要約 `rowCount: 2`、および
New YorkのGraceを返すフィルターと、変換された2件のレコードが含まれます。 `supported_versions` は実際の
サーバーが公開している一覧であり、サポートするリビジョンが1つだけだというハードコードされた想定ではありません。
サポートするリビジョンが1つだけだというハードコードされた想定ではありません。

## 別のフィルターを試す

1. テキストエディターで `client.py` を開きます。 `filter_value="York"` を探して
   `York` を `London`に変更します。ファイルを保存してください。
2. サンプルディレクトリから、同じインタープリターを使ってクライアントを再実行します。
   `.\.venv\Scripts\python.exe client.py` PowerShellでは
   `.venv/bin/python client.py` 、macOSまたは/Linuxでは
3. で、 `results.filter`は `filteredRowCount` になり、 `1` は `data` になると予想されます。
   結果には、New YorkのGraceの代わりにLondonのAdaが含まれます。要約と
   変換結果には、引き続き両方のレコードが含まれます。
4. を `London` に戻して保存します。クライアントとテストを再実行して、 `York` 元の例に戻ったことを確認してください。
   元の例に戻ったことを確認してください。

なぜフィルターはLondonに一致したのでしょうか。フィルター値が、
フィールド内に大文字と小文字を区別するリテラル部分文字列として含まれるかどうかを確認するためです。 `city` フィールド。

## トラブルシューティング

- **Pythonのバージョンが異なる、またはコマンドが見つからない:** CPythonをインストールし、
  `3.13.17` バージョンを指定したインタープリターがターミナルのPATHにあることを確認してください。
  そのインタープリターを使って仮想環境を作り直してください。
- **パッケージのインストールに失敗する:** ネットワーク接続を確認し、このディレクトリからインストール
  コマンドを再実行してください。テスト用の要件にもSDKが含まれています。
- **`No module named mcp` または `pytest`:** 仮想環境のPythonを使い、
  上記の手順で示した環境に `requirements-test.txt` をインストールしてください。
- **`server/discover` タイムアウトする:** 仮想環境で、
  ドキュメントに記載されたPythonバージョンと依存関係が使われていることを確認してから、再試行してください。クライアントは応答を
  10秒間待ちます。サーバーの起動が遅いと、この制限を超えることがあります。
- **CSVのヘッダーまたは行の幅に関するエラー:** 空でなく重複のないヘッダーを指定し、
  各行のフィールド数を一致させてください。制限については以下を参照してください。
- **フィルター実験の後にクライアントまたはテストが失敗する:** を元に戻して、 `York` の中で
  `client.py`ください。ドキュメント記載のクライアントを使うテストでは、元の例が想定されています。

## ツールの仕様

すべての呼び出しで必要なのは `csv_data` (CSVテキスト) および `operation`.

| 操作 | 追加の引数 | 構造化された結果 |
| --- | --- | --- |
| `summary` | なし | 列、件数、先頭5行のサンプル |
| `filter` | `filter_column`, `filter_value` | 件数と一致したレコード |
| `convert` | なし | `columns`, `rowCount`、すべての行を `data` |

要約のフィールドは `columns`, `columnCount`, `rowCount`で、 `sampleRows`.
フィルターのフィールドは `originalRowCount`, `filteredRowCount`です。 `data`.

フィルタリングは、大文字と小文字を区別する <strong>リテラル部分文字列</strong> 一致であり、正規表現ではありません。
空のフィルター値はすべての行に一致します。別の操作に対するフィルター引数はエラーになります。変換では、
識別子なども含め、値は文字列のまま保持されます。
例： `"001"`。ヘッダーのみのCSVは有効で、
データ行なしで返されます。

サーバーが受け付ける上限は、UTF-8で16,384バイト、データ行100行、列32列です。
ヘッダーは空でなく重複していない必要があり、各レコードの幅はヘッダーと一致していなければなりません。
引用符で囲まれたカンマや改行はサポートされています。フィールドのない空レコードは、幅の不一致として拒否されます。
入力の欠落、未サポートの操作、不正なCSV、上限超過は、
目に見えるエラーツール結果を返します。

サーバーはURLを受け付けず、ファイルを開かず、数式を評価せず、
数値データ型を推測しません。変換ではJSON互換のレコードを返しますが、
スプレッドシートとしてエクスポートするわけではありません。これらはアプリケーションレベルの制限であり、通信レベルの
メッセージサイズやレートの制限ではありません。ホスト側でも受信メッセージ、同時実行数、プロセス全体のリソースを制限する必要があります。
同時実行数、プロセス全体のリソースを制限する必要があります。このローカル演習では、
リモートHTTPへのデプロイ、認証、レジストリへの公開、
ホストUIとの統合は扱いません。

## テスト

`python -m pytest -q` では、インストール済みの公式SDKを実際のサブプロセス標準入出力で
テストし、モックの通信方式は使いません。ツール検出、生成された入力スキーマ、
3つの操作すべて、リテラルによるフィルタリング、引用符で囲まれたフィールド、文字列値の保持、空の結果、
不正な入力、正確な上限と上限違反、およびドキュメント記載のクライアントを網羅します。
生のワイヤーテストでは、最新のメタデータ、完全な結果エンベロープ、未サポートのバージョンの拒否を、
を送信せずに検証します。
を送信せずに検証します。 `initialize`.

Pythonのソースファイルにはコンパイルや/ビルドの手順はありません。インストール、
インポート、テスト、エンドツーエンドのクライアント実行が、実行可能な確認項目となります。これはパッケージ配布用の
ビルドではありません。

## 参考資料

CSVの動作はカリキュラムのコードであり、MCP標準ライブラリの組み込み機能ではありません。
ここで使用しているSDK APIについては、以下を参照してください。

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`、型から導出されるスキーマ、公式パッケージ名。
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  ツールの登録とstdioによるサービス提供。
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` アプリケーションで発生したエラーを表示します。
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  クライアントの固定バージョンモードと型付きの検出/一覧/呼び出し結果。
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` および `adopt`.

プロトコルの参考資料：
[MCPのバージョン管理と互換性](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## 重要なポイント

クライアントはローカルツールを検出し、CSVテキストを渡して呼び出します。サーバーは
構造化された結果を返し、文字列を保持し、不正な入力を拒否します。

## 次のステップ

に戻るか、 [コミュニティレッスン](../../README.md)、または続けて
[初期導入から学んだこと](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->