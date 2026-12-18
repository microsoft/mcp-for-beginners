# MCP stdioサーバーのソリューション

このレッスンの対象となる仕様は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

前述の [stdioレッスン](../README.md)を終えたら、ソリューションを選択してください。各ガイドでは
実行環境の前提条件と実行方法を説明します。stdio（ (標準入力と標準出力)
）はクライアントをローカルプロセスに接続します。別途ホストされたサーバーにはStreamable HTTPを使用してください。
レガシーのHTTP+SSEは非推奨です。

実行環境を選択してください:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

ソリューションでは、stdio経由でツールを提供する方法を紹介します。stdioを使えばローカルのHTTPリスナーは不要ですが、
安全なツール実装や認可の代わりにはなりません。各ガイドの指示に従って、対象プロトコルに対応するクライアントを使用してください。
ガイドの指示に従って、対象プロトコルに対応するクライアントを使用してください。

## 次のステップ

次は [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->