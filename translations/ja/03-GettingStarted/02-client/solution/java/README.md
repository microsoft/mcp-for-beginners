# MCP Java計算機クライアント

このレッスンが対象とするのは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
公式MCP Java SDK 2.2.0を使用し、Spring AI 2.1.0で管理します。
Spring Boot 4.1.2上で動作します。

## 学習内容

- サーバーを検出し、ツールの一覧を取得する。
- 型付きSDKリクエストビルダーを使って、各計算機ツールを呼び出す。
- セッションや起動時のハンドシェイクなしで、独立したHTTPリクエストを送信する。

## 前提条件

- Temurin 25.0.5.1+2などのJava 25 LTS。
- Maven 3.9.16、または付属のMavenラッパー。
- 次の [第1章の計算機サーバー](../../../01-first-server/solution/java/README.md)
  で稼働しており `http://127.0.0.1:8080/mcp` を使用している `spring.ai.mcp.server.protocol=MODERN`.
- 次のレッスンを [最初のクライアントレッスン](../../README.md).

## ビルドとテスト

このディレクトリから実行します。

```powershell
.\mvnw.cmd clean verify
```

macOSまたはLinuxでは、 `./mvnw clean verify`.

## 実行する

計算機サーバーを別のターミナルで起動したままにします。

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

クライアントは、検出結果、ツール一覧、および加算、
減算、乗算、除算、べき乗、平方根、剰余、
絶対値、ヘルプの結果を出力します。たとえば、加算の結果は `5.00 + 3.00 = 8.00`.
小数点の区切り文字はロケールによって異なります。

## リクエストの仕組み

`SDKClient.java` は、公式SDKの最新のパッケージを使用します。

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

同期クライアントを作成して、サーバーを検出します。

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

ツールを呼び出します。

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDKはリクエストごとのバージョンおよび機能メタデータに加えて、
`MCP-Protocol-Version`, `Mcp-Method` と `Mcp-Name` HTTPヘッダーを提供します。
サーバーは結果を `resultType: "complete"` およびキャッシュメタデータとともに返します
検出と一覧取得に使用されます。

## トラブルシューティング

接続が拒否された場合は、先に第1章のサーバーを起動してください。検出に
失敗する場合は、Spring AI 2.1.0と `MODERN`を使用していることを確認してください。従来のセッションベースの
トランスポート方式ではありません。このクライアントは組み込みサーバーを起動しません。

## 理解度を確認する

なぜ計算機サーバーを別に起動する必要があるのでしょうか。このクライアントは、
サーバープロセスを起動するのではなく、そのStreamable HTTPエンドポイントに接続します。

## まとめ

このクライアントは、稼働中のHTTPサーバーを検出し、その計算機ツールを呼び出します。

## 次のステップ

続けて、 [LLMクライアントのレッスン](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->