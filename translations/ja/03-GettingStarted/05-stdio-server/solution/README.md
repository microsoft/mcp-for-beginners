# MCP stdioサーバーのソリューション

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

「 [stdioレッスン](../README.md)」の後に、ソリューションを選んでください。各ガイドでは、
実行時の前提条件と実行方法を説明しています。stdio (標準入力と標準出力)
はクライアントをローカルプロセスに接続します。別途
ホストされるサーバーにはStreamable HTTPを使用してください。従来のHTTP+SSEは非推奨です。

ランタイムを選択してください：

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

各ソリューションではstdio経由のツールを紹介します。stdioはローカルのHTTPリスナーを必要としませんが、
安全なツールの実装や認可が不要になるわけではありません。各
ガイドの指示に従い、対象のプロトコルに対応するクライアントを使用してください。

## 次のステップ

続いて [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->