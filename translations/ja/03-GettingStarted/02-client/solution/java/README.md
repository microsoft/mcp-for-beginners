# MCP Java計算機クライアント

このレッスンは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
公式MCP Java SDK 2.2.0を使用し、Spring AI 2.1.0で管理します。
Spring Boot 4.1.2上で動作します。

## 学習内容

- サーバーを検出し、ツールを一覧表示する。
- 型付きSDKリクエストビルダーを使って、各計算機ツールを呼び出す。
- セッションや起動時のハンドシェイクなしで、独立したHTTPリクエストを送信する。

## 前提条件

- Temurin 25.0.5.1+2などのJava 25 LTS。
- Maven 3.9.16、または同梱のMavenラッパー。
- 次の [第1章の計算機サーバー](../../../01-first-server/solution/java/README.md)
  で実行されていること `http://127.0.0.1:8080/mcp` 以下を使って `spring.ai.mcp.server.protocol=MODERN`.
- 次を確認してください： [最初のクライアントレッスン](../../README.md).

## ビルドとテスト

このディレクトリから実行します：

```powershell
.\mvnw.cmd clean verify
```

macOSまたはLinuxでは、次を使用します： `./mvnw clean verify`.

## 実行

別のターミナルで計算機サーバーを起動したままにします：

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

クライアントは、検出結果、ツール一覧、および加算、
減算、乗算、除算、べき乗、平方根、剰余の結果を表示します。
絶対値とヘルプ。たとえば、加算の結果は `5.00 + 3.00 = 8.00`.
小数点の区切り文字はロケールに従います。

## リクエストの仕組み

`SDKClient.java` は、公式SDKの最新のパッケージを使用します：

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

同期クライアントを作成し、サーバーを検出します：

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

ツールを呼び出します：

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDKは、リクエストごとのバージョンおよび機能のメタデータに加えて、
`MCP-Protocol-Version`, `Mcp-Method` と `Mcp-Name` HTTPヘッダーを提供します。
サーバーは次の情報とともに結果を返します： `resultType: "complete"` およびキャッシュメタデータ
検出と一覧表示のための。

## トラブルシューティング

接続が拒否された場合は、まず第1章のサーバーを起動してください。検出に
失敗する場合は、Spring AI 2.1.0を使用していること、また `MODERN`を使用していないことを確認してください。従来のセッションベースの
トランスポート。このクライアントは組み込みサーバーを起動しません。

## 理解度チェック

なぜ計算機サーバーを別に起動するのでしょうか？このクライアントは、サーバープロセスを起動する代わりに、
Streamable HTTPエンドポイントに接続します。

## まとめ

このクライアントは、稼働中のHTTPサーバーを検出し、その計算機ツールを呼び出します。

## 次のステップ

次に進み、 [LLMクライアントレッスン](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->