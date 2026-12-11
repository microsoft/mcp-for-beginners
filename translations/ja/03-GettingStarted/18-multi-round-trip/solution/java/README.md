# JavaのURLモード用エリシテーションクライアント

> このレッスンでは [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

これは `url_client.py`をJavaに移植したもので、レッスンの
[URLモードのラボ](../../README.md#run-the-url-mode-lab)のクライアントです。最新の
API (`io.modelcontextprotocol.modern`) 公式の
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
とPythonの `url_server.py`を使用します。このラボにはJavaサーバーはありません。

クライアントはサーバー名、完全なURL、接続先ホストを表示してから、
何かを開く前に確認を求めます。URL自体にはリクエストを送信せず、
元の呼び出しを再試行したときにのみ結果を把握します `tools/call`.

## 前提条件

- Temurin JDK 25 (25.0.5.1+2で確認済み) およびMaven 3.9.x。
- また、 [Pythonのソリューション](../python/README.md) 環境では、
  `url_server.py` とパリティチェックを実行します。

## ビルドとテスト

では `solution/java`:

```powershell
mvn -B -ntp verify
```

以下を想定します `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` および
`BUILD SUCCESS`。ビルドの出力先は `target/url-client.jar`.

## 実行

STDIO経由では、クライアントは `../python/url_server.py` を使って `python` から
自分の `PATH`を起動します。Python環境を有効にしてから、 `solution/java`:

```powershell
java -jar target/url-client.jar
```

別のインタープリターを使うには `--python <path>` を追加し、 `--no-browser` を表示するには
ブラウザーを開く代わりに、または `--city` 都市を変更するには

を入力します `open`。既定のブラウザーでページが開きます。 `local-process`,
には `demo-key-12345`などの架空のキーを入力し、 <strong>接続</strong>. を選択します。
ターミナルに戻り、Enterキーを押します。

HTTPの場合は、 `solution/python` で環境を有効にしてサーバーを起動します。

```powershell
python -W error url_server.py --http
```

次に、別のターミナルで `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

クライアントは `Bearer local-alice`を送信するので、ページに `local-alice`.
としてサインインします。この実行では `--no-browser`を使い、ブラウザーの
処理が完了する前にEnterキーを1回押しました。ポートとリンクIDは実行ごとに異なります。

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
非成功の結果が表示されます。

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Pythonクライアントとのパリティを確認する

Python環境を有効にし、 `solution/java`でビルドした後に、

```powershell
python -W error parity_check.py
```

以下を想定します `Ran 6 tests` および `OK`。各シナリオでは新しい `url_server.py`,
を開始します。サーバーは接続済みのキーを記憶するためです。スクリプトはユーザーの
回答を入力してブラウザーの役割を果たします。ページを読み込み、ページ自身の
を使ってフォームを送信します。 `Origin`。実際のブラウザーは開きません。テストでは次のことを確認します。

- `test_http_open_connect_and_retry`：ポートとリンクIDをマスクすると、
  JavaとPythonのトランスクリプトは同一になります。どちらも同意、早期の
  再試行、ブラウザー処理、そして `complete:`.
- `test_http_decline`を示します。トランスクリプトが同一で、最後は `error: decline:`.
- `test_http_unrecognized_answer_cancels`となります。トランスクリプトは同一で、
  未認識の回答はキャンセルされ、ブラウザーは開きません。
- `test_stdio_open_connect_and_retry`：STDIO経由のトランスクリプトは同一で、
  サインインが含まれます。 `local-process` サインイン
- `test_unknown_result_type_is_invalid_not_complete`：プロキシによって
  最終的な `resultType` が `mystery`に変更されると、Javaクライアントは結果を
  表示せずに失敗します。
- `test_known_gap_absent_result_type_is_accepted_as_complete`：プロキシによって
  最終的な `resultType`が削除されると、Javaクライアントは結果を完了として受け入れます。
  詳細は [こちら：Java SDKがここで行うこと、行わないこと](#what-the-java-sdk-does-and-doesnt-do-here).

のJUnitテストでは、URLの検査、制御文字 `UrlClientTest` および類似文字のエスケープ、同意、およびリンクを二度開かないことを
確認します。

## 演習の手順と証拠

ここでは、レッスンのJavaパリティ演習の6つの手順を説明します。

1. **各リクエストで `elicitation.url` を通知する.** クライアントが登録するのは
   を使うURLハンドラーだけです。 `ToolSpec.urlElicitation`SDKは、登録されたハンドラーから各リクエストのクライアント機能を構築します。
   リクエストごとのクライアント機能を構築します。 `url_server.py`
   を含まないリクエストを拒否し、 `elicitation.url` を使って `-32021` リンクを作成する前に確認するため、最初の呼び出しと早期の再試行の両方でこの動作を検証できます。
   リンクを作成する前に確認します。
2. **サーバー、完全なURL、ホストを表示してから確認を求める.** を参照してください。
   `UrlModeUser.consent`トランスクリプトはPythonクライアントのものと一致します。
3. **後にのみ開く `open`.** のみが `open` を呼び出し、 `java.awt.Desktop.browse` (または
   を使ってURLを表示します。 `--no-browser`)クライアントには、
   URLへのリクエストを送信するコードパスがありません。 `onlyOpenStartsTheBrowser` が同意ルールを確認します。
4. **元の呼び出しを再試行する.** 各 `callOnce()` は新しいIDを持つ新しいJSON-RPCリクエストを送信します。
   再試行では引数、正確な `requestState`,
   および `inputResponses.connect`が維持されます。サーバーは封印された状態を受け入れ、それを
   呼び出し元と引数に紐付けて処理を完了します。
5. **未知の `resultType`.** を拒否する
   `test_unknown_result_type_is_invalid_not_complete` SDKがこれを行います。
   `resultType` が示すとおりです。値が存在しない場合の扱いは既知の未対応事項で、次に説明します。
6. **Pythonクライアントと同じ行を出力する.** 4つのトランスクリプトテストでは、
   および `complete:` の行を含む完全な出力を比較します。 `error: decline:` の行も比較します。

## Java SDKがここで行うこと、行わないこと

- **行うこと:** `ToolSpec.callOnce()` は、 `CallToolResult` または
  `InputRequiredResult`を返すため、クライアントが各ラウンドを自分で実行し、それぞれの
  `input_required` 行をPythonクライアントと同じように表示します。 `call()` 登録されたハンドラーを通じてラウンドを実行します。詳しくは
  を参照してください。
  [ラウンドを自分で実行する](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **行うこと:** 各リクエストでは、
  ハンドラーがあるエリシテーションモードだけを宣言します。このクライアントはURLモードのみを宣言します。Pythonクライアントは、1つのコールバックに対してSDKが両方を通知するため、フォームモードとURLモードを同時に宣言します。
  フォームモードとURLモードを同時に宣言します。
- **行わないこと:** がない場合に拒否すること。 `resultType`2026-07-28以降、結果には
  が含まれ、クライアントは値がない場合、 `resultType`のみとして扱います。 `complete` 以前のリビジョンのサーバーに限ります。Java SDK 2.2.0では、サーバーにかかわらず値がない場合も
  としてデコードされ、デコードされたレコードからは値が存在しなかったかどうかが分かりません。そのため、このクライアントではチェックを追加できません。
  `complete` 値がなかったかどうかは分かりません。
  そのため、このクライアントではチェックを追加できません。 `url_client.py` これを拒否します。
- **設計上の違い:** ターミナルでの入力終了は `cancel`.
  として扱われます。Pythonクライアントは `EOFError`.
- **で終了します。:** 設計上の違い `java.net.URI`クライアントはURLの解析に
  を使います。これはPythonの `urlsplit`より厳格です。解析できないURLはキャンセルされます。 `URI` 解析できないURLはキャンセルされます。
  ホストは未加工のauthorityから読み取るため、ASCII以外のホストでも
  Punycodeの警告が表示されます。
- **未検証:** を使って実際のブラウザーを開くこと。 `Desktop.browse`自動
  では `--no-browser`を使用するため、ブラウザーは起動しません。
- **対象外:** JavaのURLモードサーバー、フォームモード、Tasks、およびその他の
  拡張機能。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->