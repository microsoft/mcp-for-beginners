# レッスン3.14の移行先：ユーザーまたはモデルに尋ねる

このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

独立したブログ要約と製品説明の例は
削除されました。SamplingはSEP-2577により非推奨となっており、ペイロードが
複数回の往復を伴うリクエストを通じて送られる場合も同様です (MRTR)。新しい実装では、
プロバイダーの直接APIを使用してください。詳しくは、 [非推奨機能レジストリ](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
および [改訂履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## 代わりに何を使うか

目的に合った行を選んでください：

| したいこと… | 参照先 | 理由 |
| --- | --- | --- |
| <strong>ユーザーに尋ねる</strong> 不足している機微情報ではない値を | [3.18 複数回の往復を伴うリクエスト](../18-multi-round-trip/README.md) | サーバーは `input_required` 結果を返し、elicitationリクエストを含めます。クライアントはユーザーの回答を添えて再試行します。Python、TypeScript、C# の例は実行可能です。 |
| <strong>モデルに依頼する</strong> サーバーからテキストを生成する | [5.6 モデルを直接呼び出す](../../05-AdvancedTopics/mcp-sampling/README.md) | プロバイダーの設定、コスト上限、認証情報はサーバーが管理します。これは削除されたLLM直接比較の代替にもなります。 |
| <strong>モデルに依頼する</strong> クライアントまたはホストから | [3.3 LLMクライアント](../03-llm-client/README.md) | プロバイダーの認証情報、モデルの選択、ツールの承認はクライアント側で管理します。例はPython、TypeScript、C#、Java、Rustを対象としています。 |
| <strong>サーバーにコンテキストを渡す</strong>, 使用するドキュメントなどの | [3.17 ステートレスコア](../17-stateless-core/README.md) および [5.4 明示的なコンテキスト](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Roots機能の代わりに、許可リストに登録された引数、リソースURI、呼び出し元に紐付いたハンドルを使用してください。 |

継続状態は不透明なまま保持し、変更せずにそのまま返してください。状態の完全性や
有効期限だけでは、呼び出し元の認可を代替できず、重複書き込みも防げません。
再試行のたびに認可を確認し、変更操作には永続的で呼び出し元に紐付いた冪等性を使用してください。
この [共通のPythonチェックは](../tests/python/README.md#protocol-and-security-checks)
改ざん、有効期限切れ、リクエスト/元の呼び出し元への紐付け、およびリプレイのテストを
elicitation専用のテストフィクスチャで維持します。

この経路は、既存のブックマーク向けの代替案として引き続き掲載されています。Samplingの割り当てや
実行可能なSamplingの例は、ここには残っていません。

## 次のステップ

続けて [MCP Apps](../15-mcp-apps/README.md) または
[学習パスに戻る](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->