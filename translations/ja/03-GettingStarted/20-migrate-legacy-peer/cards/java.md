# Java移行カード

> このレッスンは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このカードを使って、Java MCPピアを2025-11-25リビジョンから
2026-07-28へ移行します。コア機能の同等性のみを扱い、拡張機能の演習はありません。

## ライブラリを選ぶ

- **公式SDK.** MCP Java SDK 2.2.0を使用します (`io.modelcontextprotocol.sdk:mcp`).
  2026-07-28 APIは `io.modelcontextprotocol.modern.server` (エントリー
  ポイント `McpServer`) と `io.modelcontextprotocol.modern.client` (エントリーポイント
  `McpClient`)にあります。従来の `io.modelcontextprotocol.server` および
  `io.modelcontextprotocol.client` パッケージは変更されておらず、引き続き
  以前のリビジョンを使用します。パッケージを選ぶことでプロトコルを選択します。詳細は
  [2.2.0リリースノート](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  と
  [モダンサーバーガイド](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** モダンプロトコルを明示的に選択してください。設定がない場合、サーバーまたは接続は従来のプロトコルのままです:
  設定がない場合、サーバーまたは接続は従来のプロトコルのままです:
  - サーバー: `spring.ai.mcp.server.protocol=MODERN`。詳細は
    [MCP 2026-07-28 (「モダン」) サーバー](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - クライアント: 各 `protocol: MODERN` エントリーで
    `spring.ai.mcp.client.streamable-http.connections.<name>` を設定します。詳細は
    [MCP 2026-07-28 (「モダン」) 接続](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** は公式MCP SDKではありません。
  [SDK一覧](https://modelcontextprotocol.io/docs/sdk) には
  `modelcontextprotocol/java-sdk` Java向けのものが掲載されています。LangChain4jのサンプルは
  2026-07-28への準拠を示すものではありません。

## 従来のステートレスは7月のステートレスではない

SDKの従来型ステートレスサーバー (`McpStatelessSyncServer` を使うと
`HttpServletStatelessServerTransport`) 2025-11-25以前のリビジョンを使用します
。セッションなしで実行しても、2026-07-28サーバーにはなりません。
2.2.0のリリースノートでは、新しいプロトコルを専用パッケージにした理由を「
この『モダンなステートレス』プロトコルを『従来型ステートレス』の
実装と区別するため」としています。

## 変更点

- はありません `initialize` ハンドシェイク。モダンサーバーは `initialize`
  未対応バージョンエラーで拒否します。クライアントは `server/discover`を呼び出すか、
  リクエストを直接送信します。
- すべてのリクエストには、プロトコルバージョン、クライアントの機能、クライアント
  情報が `_meta`に含まれます。エンベロープがない場合はInvalid Params (`-32602`)となり、
  未対応バージョンの場合は `-32022`.
- はありません `Mcp-Session-Id` ヘッダー。状態はサーバーが発行するハンドルに保持され
  呼び出し元に紐付けられます。
- HTTPクライアントは `Mcp-Method` と `Mcp-Name`を送信し、サーバーはそれらを
  本文内の値と (`-32020` 照合し、不一致の場合はエラーにします).
- サーバー起動リクエストは複数回のラウンドトリップを伴うリクエストに置き換えられます。
  サーバーは結果を返し、 `resultType: "input_required"`Roots、
  サンプリング、ロギングは
  [非推奨です](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  詳細は
  [変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## ティアと拡張機能

Javaは [SDK一覧](https://modelcontextprotocol.io/docs/sdk).
で [SDKティアのページ](https://modelcontextprotocol.io/community/sdk-tiers) によると
ティア2のSDKは「積極的に保守され、仕様の完全なサポートに向けて
取り組んでいます」。ただし、ティアによって拡張機能のサポートが保証されることはありません。同じページには、
Tasksなどのプロトコル拡張は「どのティアでも必須ではない」と記載されています。Java SDK
2.2.0ではTasksが「未サポート」に分類されているのは
[サーバー](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
であり、「Tasksを含む拡張機能」と記載されているのは
[クライアント](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
です。このカードを根拠に、Javaの拡張機能サポートをうたわないでください。

## 同等性チェックを実行する

Java版の
[ステートレスコアレッスン](../../17-stateless-core/solution/java/README.md) では、
Python、TypeScript、Cのソリューションと同じ言語非依存のテストが実行されます。# ソリューション。
Temurin JDK 25.0.5.1+2、Maven 3.9.x、Python 3.13.17を使用します。次のコマンドを実行します:
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

次の結果を確認します:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **プロトコルテスト:** `Ran 5 tests` と `OK`.
- **トランスクリプトテスト:** `Ran 1 test` および `OK`。テストでは共有ワイヤートランスクリプトの9つのステップすべてを再生します
  。

このチェックでは、ディスカバリー、リクエストごとのエンベロープとバージョンエラー、
ツール順序を固定したキャッシュヒント、および2つのレプリカ間で呼び出し元に紐付けられるハンドルを確認します。
複数回のラウンドトリップを伴うリクエスト、
`subscriptions/listen`リソース、またはいかなる拡張機能も対象外です。

## 旧ピア演習を実行する

この [Java旧ピア演習](../solution/java/README.md) では、SDK 2.2.0の
モダンクライアントと従来型クライアントを、Pythonソリューションと同じ固定されたPythonピアに接続し、ワイヤー上のやり取りを検証します。
同じJDKとMavenを使用し、Pythonは3.10以降を使用します。
次のように `python`実行します:
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

次の結果を確認します `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`。テストで
SDK 2.2.0について次のことが確認されました:

- **自動フォールバックはありません.** モダンクライアントは
  `initialize`を送信せず、従来型クライアントは常に送信します。パッケージを選ぶことは
  プロトコルの世代を選ぶことなので、ソリューションがフォールバックするのは、明示的に選択した場合のみです。
- **モダンクライアントは自動的にプローブしません.** まず `discover()` を呼び出してください。
  これを呼び出さない場合、2025-11-25のピアへの `tools/call` はエラーなく成功します。
  クライアントは、 `resultType` がないことを完了とみなすためです。この問題を検出できるのは、トレース
  ガードだけです。
- **モダンクライアントは検証しません `structuredContent`** を
  `outputSchema`に対して検証しません。ソリューションはSDKの
  `JsonSchemaValidator`を使って検証します。従来型クライアントが検証するのは、
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401および403は、ステータス、 `McpHttpStatusException`** ヘッダー、本文を伴う
  として届くため、 `WWW-Authenticate` チャレンジは維持されます。
  ソリューションはそれらの後に `initialize` を送信しません。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->