# レッスン3.14の移動先：ユーザーまたはモデルに尋ねる

このレッスンは [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

スタンドアロンのブログ要約と製品説明の例は
削除されました。サンプリングは、ペイロードが
複数回のラウンドトリップを伴うリクエストを通じて送信される場合でも、SEP-2577により非推奨となっています (MRTR)。新しい実装では、次を使用してください
モデルプロバイダーの直接API。詳細は [非推奨機能の一覧](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
と [改訂履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## 置き換え先

目的に合った行を選んでください：

| したいこと… | 移動先 | 理由 |
| --- | --- | --- |
| <strong>ユーザーに尋ねる</strong> 不足している機密性のない値を | [3.18 複数回のラウンドトリップを伴うリクエスト](../18-multi-round-trip/README.md) | サーバーは `input_required` エリシテーション要求を含む結果を返し、クライアントはユーザーの回答を添えて再試行します。Python、TypeScript、C# の例は実行可能です。 |
| <strong>モデルに尋ねる</strong> サーバーからテキストを生成するよう | [5.6 モデルを直接呼び出す](../../05-AdvancedTopics/mcp-sampling/README.md) | プロバイダーの設定、コスト制限、認証情報はサーバーが管理します。削除されたLLM直接比較の代わりにもなります。 |
| <strong>モデルに尋ねる</strong> クライアントまたはホストから | [3.3 LLMクライアント](../03-llm-client/README.md) | プロバイダーの認証情報、モデルの選択、ツールの承認はクライアントが管理します。Python、TypeScript、C#、Java、Rustの例を紹介します。 |
| <strong>サーバーにコンテキストを渡す</strong>, たとえば、使用するドキュメントなど | [3.17 ステートレスコア](../17-stateless-core/README.md) と [5.4 明示的なコンテキスト](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Roots機能の代わりに、許可リストに登録した引数、リソースURI、呼び出し元に紐付けたハンドルを使用します。 |

継続状態は不透明なままにし、変更せずにそのまま返してください。状態の完全性と
有効期限は呼び出し元の認可に代わるものではなく、重複書き込みを防ぐものでもありません。
再試行のたびに認可を行い、変更操作には永続的で呼び出し元に紐付けられた冪等性を使用してください。
この [共通のPythonチェックでは](../tests/python/README.md#protocol-and-security-checks)
改ざん、有効期限、リクエスト/と呼び出し元の紐付け、リプレイのテストを
エリシテーション専用のテストフィクスチャで引き続きカバーします。

既存のブックマーク向けに、この移行案内は引き続き掲載されています。サンプリングの
割り当ても、実行可能なサンプリングの例も、ここには残っていません。

## 次のステップ

続けて [MCP Apps](../15-mcp-apps/README.md) 、または
[学習パスに戻る](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->