# Java移行カード

> このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このカードを使って、Java MCPピアを2025-11-25リビジョンから
2026-07-28へ移行します。コア機能の同等性のみを扱い、拡張機能の演習はありません。

## ライブラリを選ぶ

- **公式SDK.** MCP Java SDK 2.2.0を使用します (`io.modelcontextprotocol.sdk:mcp`).
  2026-07-28 APIは `io.modelcontextprotocol.modern.server` (エントリー
  ポイント `McpServer`) および `io.modelcontextprotocol.modern.client` (エントリーポイント
  `McpClient`)です。レガシーの `io.modelcontextprotocol.server` および
  `io.modelcontextprotocol.client` パッケージは変更されておらず、引き続き
  以前のリビジョンに対応しています。プロトコルはパッケージを選択することで選びます。
  [2.2.0リリースノート](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  と
  [モダンサーバーガイド](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** モダンプロトコルを明示的に選択します。
  設定がない場合、サーバーまたは接続はレガシープロトコルのままです。
  - サーバー： `spring.ai.mcp.server.protocol=MODERN`。参照：
    [MCP 2026-07-28 (「Modern」) サーバー](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - クライアント：各 `protocol: MODERN` で
    `spring.ai.mcp.client.streamable-http.connections.<name>` エントリを設定します。参照：
    [MCP 2026-07-28 (「Modern」) 接続](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** は公式MCP SDKではありません。
  [SDK一覧](https://modelcontextprotocol.io/docs/sdk) にはJava用のものとして
  `modelcontextprotocol/java-sdk` が記載されています。LangChain4jのサンプルは
  2026-07-28への準拠を示すものではありません。

## レガシーのステートレスは7月版のステートレスではない

SDKのレガシーなステートレスサーバー (`McpStatelessSyncServer` と
`HttpServletStatelessServerTransport`) は2025-11-25以前のリビジョンに対応しています。
セッションなしで実行しても、2026-07-28サーバーになるわけではありません。
2.2.0のリリースノートでは、新しいプロトコルを独自のパッケージに配置した理由を「この
『モダンなステートレス』プロトコルを『レガシーなステートレス』
実装と区別するため」と説明しています。

## 変更点

- ありません `initialize` ハンドシェイクはありません。モダンサーバーは `initialize`
  unsupported-versionエラーで拒否します。クライアントは `server/discover`を呼び出すか、
  リクエストを直接送信します。
- すべてのリクエストには、プロトコルバージョン、クライアント機能、およびクライアント
  情報が含まれます `_meta`。エンベロープがない場合はInvalid Params (`-32602`)が返され、
  未対応のバージョンの場合は `-32022`.
- ありません `Mcp-Session-Id` ヘッダーはありません。状態はサーバーが発行するハンドルに保持され、
  呼び出し元に紐付けられます。
- HTTPクライアントは `Mcp-Method` および `Mcp-Name`を送信し、サーバーはそれらを
  本文と照合します (`-32020` 不一致の場合).
- サーバー起点のリクエストは、複数回のラウンドトリップを行うリクエストに置き換えられます。サーバーは
  を含む結果を返します `resultType: "input_required"`Roots、
  サンプリング、ロギングは
  [非推奨です](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  を参照してください
  [変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## ティアと拡張機能

Javaは [SDK一覧](https://modelcontextprotocol.io/docs/sdk).
の [SDKティアのページ](https://modelcontextprotocol.io/community/sdk-tiers) には次のように記載されています。
Tier 2のSDKは「積極的に保守されており、仕様の完全なサポートを目指して
取り組んでいます」。ティアが拡張機能のサポートを保証することはありません。同じページには、
Tasksなどのプロトコル拡張機能は「どのティアでも必須ではない」と記載されています。Java SDK
サーバー
[ではTasksは「未サポート」とされ、](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
クライアント
[では「Tasksを含む拡張機能」が挙げられています。](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
このカードを根拠に、Javaが拡張機能をサポートすると主張しないでください。

## 同等性チェックを実行する

Java版の
[ステートレスコアレッスン](../../17-stateless-core/solution/java/README.md) では、
Python、TypeScript、Cの各# ソリューションと同じ言語非依存テストを実行します。
Temurin JDK 25.0.5.1+2、Maven 3.9.x、Python 3.13.17を使用します。次の場所から
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

次の結果を確認します：

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **プロトコルテスト:** `Ran 5 tests` および `OK`.
- **トランスクリプトテスト:** `Ran 1 test` の `OK`。テストでは共有ワイヤートランスクリプトの9つのステップをすべて再生します
  。

これらのチェックでは、ディスカバリー、リクエストごとのエンベロープとバージョンエラー、固定されたツール順でのキャッシュヒント、
および2つのレプリカ間で呼び出し元に紐付けられたハンドルを確認します。
複数回のラウンドトリップを行うリクエスト、
`subscriptions/listen`、リソース、またはいかなる拡張機能も対象外です。

## 旧ピア演習を実行する

この [Java旧ピア演習](../solution/java/README.md) では、SDK 2.2.0の
モダンおよびレガシークライアントを、Python版ソリューションと同じ固定されたPythonピアに接続し、ワイヤー上の動作を確認します。
同じJDKとMavenを使用し、Python 3.10以降を
用意します `python`。次の場所から
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

次の結果を確認します `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`。テストで
SDK 2.2.0について次のことが確認されました。

- **自動フォールバックはありません.** モダンクライアントは決して送信せず、
  `initialize`レガシークライアントは必ず送信します。パッケージを選ぶことは
  時代を選ぶことなので、このソリューションでは明示的に選択した場合にのみフォールバックします。
- **モダンクライアントは自動ではプローブしない.** 最初に `discover()` を呼び出します。
  これを行わない場合、 `tools/call` 2025-11-25のピアへのリクエストはエラーなしで成功します。
  クライアントは欠落した `resultType` を完全なものとして扱うためです。この問題を検出できるのはトレース
  ガードだけです。
- **モダンクライアントは `structuredContent`** に対する検証を行わない
  `outputSchema`。このソリューションではSDKの
  `JsonSchemaValidator`を使って検証します。レガシークライアントが検証するのは、次を呼び出した場合のみです。
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401と403は、ステータス、 `McpHttpStatusException`** ヘッダー、
  および本文を含む `WWW-Authenticate` として届くため、チャレンジは保持されます。
  このソリューションはそれらの後に `initialize` を送信することはありません。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->