# JavaのURLモードelicitationクライアント

> このレッスンは [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

これは `url_client.py`のJava移植版です。レッスンの
[URLモードのラボ](../../README.md#run-the-url-mode-lab)で使われているクライアントです。最新の
API (`io.modelcontextprotocol.modern`) のみを使用し、公式の
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
を使ってPythonの `url_server.py`と通信します。このラボにはJavaサーバーはありません。

クライアントはサーバー名、完全なURL、宛先ホストを表示してから、
何かを開く前に確認を求めます。URL自体にはリクエストを送信せず、
元の呼び出しを再試行することでのみ結果を知ります `tools/call`.

## 前提条件

- Temurin JDK 25 (25.0.5.1+2で確認済み) およびMaven 3.9.x。
- 以下の [Pythonソリューション](../python/README.md) 環境。これを使って
  `url_server.py` とパリティチェックを実行します。

## ビルドとテスト

次の `solution/java`:

```powershell
mvn -B -ntp verify
```

以下を実行します `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` および
`BUILD SUCCESS`。ビルドの出力先は `target/url-client.jar`.

## 実行

STDIO経由では、クライアントは `../python/url_server.py` を使って `python` から
自分の `PATH`を起動します。Python環境を有効にしてから、 `solution/java`:

```powershell
java -jar target/url-client.jar
```

追加します `--python <path>` 別のインタープリターを使うには、 `--no-browser` を指定すると
ブラウザーを開く代わりにURLを表示し、 `--city` で都市を変更できます。

入力します `open`。既定のブラウザーでページが開きます。次のユーザーとしてサインインします `local-process`,
「 `demo-key-12345`」のような架空のキーを入力し、 <strong>接続</strong>. を選択します。
ターミナルに戻り、Enterキーを押します。

HTTPの場合は、環境を有効にした状態でサーバーを起動します `solution/python` ：

```powershell
python -W error url_server.py --http
```

次に、別のターミナルで `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

クライアントは `Bearer local-alice`を送信するので、ページ上で次のユーザーとしてサインインします `local-alice`.
この実行では `--no-browser`を使用し、ブラウザーの
手順が終わる前にEnterキーを1回押しました。ポートとリンクIDは実行ごとに異なります：

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

サーバーを再起動し、クライアントをもう一度実行して、 `decline` を入力すると、明確な
非成功の結果が表示されます：

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Pythonクライアントとのパリティを確認する

Python環境を有効にした状態で、ビルド後に `solution/java`で実行します：

```powershell
python -W error parity_check.py
```

以下を実行します `Ran 6 tests` および `OK`。各シナリオでは新しい `url_server.py`,
を起動します。サーバーは接続済みのキーを記憶するためです。スクリプトはユーザーの
回答を入力し、ブラウザーとして動作します。ページを読み込み、そのページ自身の
を使ってフォームを送信します。 `Origin`。実際のブラウザーは開きません。テストで確認できること：

- `test_http_open_connect_and_retry`：ポートとリンクIDをマスクすると、
  JavaとPythonのトランスクリプトは一致します。どちらも同意、早期の
  再試行、ブラウザーの手順、その後の `complete:`.
- `test_http_decline`： `error: decline:`.
- `test_http_unrecognized_answer_cancels`で終わるトランスクリプトが一致します。
  認識できない回答はキャンセルされ、ブラウザーは開きません。
- `test_stdio_open_connect_and_retry`：STDIO経由のトランスクリプトが一致し、
  サインイン `local-process` が含まれます。
- `test_unknown_result_type_is_invalid_not_complete`：プロキシによって
  最終的な `resultType` が `mystery`に変更されると、Javaクライアントは結果を
  表示せずに失敗します。
- `test_known_gap_absent_result_type_is_accepted_as_complete`：プロキシが最終的な
  を削除すると、 `resultType`Javaクライアントは結果を完了として受け入れます。
  参照： [この場合にJava SDKが行うこと、行わないこと](#what-the-java-sdk-does-and-doesnt-do-here).

のJUnitテストでは、 `UrlClientTest` 制御文字と
類似文字のエスケープ、同意、およびリンクを二度開かないことを確認します。

## 演習の手順と証拠

これらは、このレッスンのJavaパリティ演習の6つの手順です。

1. **リクエストごとに `elicitation.url` を通知する.** クライアントが登録するのは
   を使うURLハンドラーのみで、 `ToolSpec.urlElicitation`SDKは登録済みハンドラーから各
   リクエストのクライアント機能を構築します。 `url_server.py`
   を含まないリクエストを拒否する `elicitation.url` を指定せずに `-32021` リンクを作成するため、最初の呼び出しと早期再試行の両方でこの点を確認できます。
   。
2. **サーバー、完全なURL、ホストを表示して確認を求める.** を参照してください。
   `UrlModeUser.consent`トランスクリプトはPythonクライアントのものと一致します。
3. **後にのみ開く `open`.** のみが `open` を呼び出し、 `java.awt.Desktop.browse` (または
   を付けてURLを表示します。 `--no-browser`)クライアントには
   URLへのリクエストを送信するコードパスがありません。 `onlyOpenStartsTheBrowser` で同意ルールを確認します。
4. **元の呼び出しを再試行する.** 再試行ではそれぞれ `callOnce()` 新しいIDで新しいJSON-RPCリクエストを送信します。
   再試行では同じ引数、正確に同じ `requestState`,
   および `inputResponses.connect`を保持します。サーバーは封印された状態を受け入れ、それを
   呼び出し元と引数に関連付けて処理を完了します。
5. **未知の `resultType`.** を拒否する
   `test_unknown_result_type_is_invalid_not_complete` SDKがこれを行うことは
   `resultType` が示しています。欠落した
6. **への対応には既知のギャップがあり、次に説明します。.** Pythonクライアントと同じ行を出力する
   4つのトランスクリプトテストでは、 `complete:` および `error: decline:` の行を含め、出力全体を比較します。

## この場合にJava SDKが行うこと、行わないこと

- **対応する:** `ToolSpec.callOnce()` は `CallToolResult` または
  `InputRequiredResult`を返すため、クライアント自身が各ラウンドを実行し、Pythonクライアントと同様に各
  `input_required` 行を出力します。 `call()` は登録済みハンドラーを通じてラウンドを
  自動実行します。詳しくは
  [ラウンドを自分で実行する](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **対応する:** 各リクエストでは、
  ハンドラーがあるelicitationモードだけを宣言します。このクライアントが宣言するのはURLモードのみです。Pythonクライアントは1つのコールバックに対してSDKが両方を通知するため、フォームモードとURLモードを同時に宣言します。
  。
- **非対応:** 欠落した `resultType`を拒否する。2026-07-28以降、結果には
  が含まれ、 `resultType`クライアントは値がない場合を `complete` とみなします。ただし、これは
  以前のリビジョンのサーバーに限ります。Java SDK 2.2.0は、すべてのサーバーについて値がない場合を
  `complete` としてデコードします。また、デコードされたレコードには値が
  欠落していたかどうかが示されないため、このクライアントではチェックを追加できません。 `url_client.py` 欠落していれば拒否します。
- **仕様上の違い:** ターミナルの入力終了は `cancel`.
  として扱われます。Pythonクライアントは `EOFError`.
- **で停止します。:** 仕様上の違い `java.net.URI`クライアントは
  を使ってURLを解析します。これはPythonの `urlsplit`より厳密です。解析 `URI` できないURLはキャンセルします。
  ホストは生のauthorityから取得するため、非ASCII文字を含むホストにも
  Punycodeの警告が表示されます。
- **未検証:** を使って実際のブラウザーを開くこと。自動 `Desktop.browse`テストでは
  を使用するため、ブラウザーは起動しません。 `--no-browser`。
- **対象外:** JavaのURLモードサーバー、フォームモード、Tasks、およびその他の
  拡張機能。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->