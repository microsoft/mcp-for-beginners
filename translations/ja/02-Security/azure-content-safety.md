# Azure Content Safety を使用した高度な MCP セキュリティ

このレッスンは、 [MCP 仕様 2026-07-28][mcp-spec].
最新の [認可要件](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
と [セキュリティのベストプラクティス](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
を適用してから、コンテンツ検査を追加してください。コンテンツフィルタリングは防御層の1つであり、
操作が認可されていることや、ツールの出力が安全であることを証明するものではありません。

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**レベル:** 初級から中級向けの概念。 **所要時間:** 20 分。
セットアップ時間を除く。

**前提条件:** まず [セキュリティのレッスン](./README.md) を完了してください。
<strong>ジェイルブレイクの試み</strong> とは、AI システムにセーフガードを無視させようとするものです。
コンテンツ検査はテキストのリスクを確認するものであり、呼び出し元に
権限があるかどうかは判断しません。この概念を学ぶのに Azure アカウントやデプロイは不要です。

## 学習目標

この概念を学ぶと、次のことができるようになります。

- コンテンツ検査がリスクのあるテキストの特定にどう役立つかを説明する。
- 検査に合格しても認可の代わりにはならない理由を説明する。

JWT と MRTR については、 [高度な用語](./README.md#terms-for-the-advanced-references).

> **該当する OWASP MCP リスク**: [MCP06 - 意図フローの乗っ取り](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety は、MCP 実装のセキュリティを強化できる、さまざまな強力なツールを提供しています。実践的な実装経験を得るには、次を参照してください。 [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) キャンプ 3: I/O Security。

## Prompt Shields

Microsoft の AI Prompt Shields は、次のような直接的および間接的なプロンプトインジェクションの
試みの検出に役立ちます。

1. <strong>高度な検出</strong>: 機械学習を使用して、コンテンツに埋め込まれた悪意のある指示を特定します。
2. <strong>スポットライト表示</strong>: 入力テキストを変換し、AI システムが有効な指示と外部入力を区別できるようにします。
3. <strong>区切り文字とデータマーキング</strong>: 信頼できるデータと信頼できないデータの境界を示します。
4. **Content Safety との統合**: Azure AI Content Safety と連携して、ジェイルブレイクの試みや有害なコンテンツを検出します。
5. <strong>継続的な更新</strong>: Microsoft は、新たな脅威に対抗するための保護メカニズムを定期的に更新しています。

## MCP で Azure Content Safety を実装する

アプリケーションでは、複数の制御を組み合わせることができます。
- 処理前に入力をスキャンする
- 返却前に出力を検証する
- 既知の有害なパターンにブロックリストを使用する
- Azure の継続的に更新されるコンテンツセーフティモデルを活用する

## リクエストと信頼の境界を維持する

各リクエストを個別に認可します。必要な `_meta` フィールド
と HTTP `MCP-Protocol-Version`, `Mcp-Method`、および該当する `Mcp-Name`
ヘッダーを検証してからディスパッチします。MCP ハンドシェイクやプロトコルセッションはありません。
説明されているように、 `server/discover`、明示的なツール引数、プリンシパルに紐づく状態を使用します。
ハンドルについては、 [モジュールのチェックリスト](./README.md#secure-the-current-request-model).

で説明されているとおりです。分類器が問題なしと判定した後でも、取得したドキュメントやツールの出力は信頼できないデータとして扱ってください。
ツールの権限を制限し、ファイルシステムへのアクセスを隔離し、
機密性の高い操作には承認を必須にしてください。検出器はインジェクションを見逃すことがあります。
検出器によって新たな権限が付与されたり、JWT の/スコープ検証が置き換えられたりすることは、決してあってはなりません。
MRTR の再試行では、認可とコンテンツチェックを再度行う必要があります。

## 理解度を確認する

認可された呼び出し元が、取得したドキュメントの要約を要求しています。コンテンツ
検査サービスはそのドキュメントに問題があると判定しませんでしたが、そこには
ほかのファイルを別の場所に送信する指示が含まれています。アシスタントはそれらのファイルを送信すべきでしょうか。

**回答:** いいえ。検出器は攻撃を見逃すことがあり、検査に合格しても
ファイルを送信する権限は付与されません。ドキュメントを信頼できないものとして扱い、提案された操作を個別に
認可し、必要に応じて承認を求めてください。

## Azure Content Safety のリソース

MCP サーバーでの Azure Content Safety の実装について詳しくは、次の公式リソースを参照してください。

1. [Azure AI Content Safety のドキュメント](https://learn.microsoft.com/azure/ai-services/content-safety/) - Azure Content Safety の公式ドキュメント。
2. [Prompt Shield のドキュメント](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - プロンプトインジェクション攻撃を防ぐ方法について説明します。
3. [Content Safety API リファレンス](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Content Safety を実装するための詳細な API リファレンス。
4. [クイックスタート: C で Azure Content Safety を使用する#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - C を使用した簡易実装ガイド#.
5. [Content Safety クライアントライブラリ](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - さまざまなプログラミング言語向けのクライアントライブラリ。
6. [ジェイルブレイクの試みの検出](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - ジェイルブレイクの試みの検出と防止に関する具体的なガイダンス。
7. [Azure AI セキュリティのベストプラクティス](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - コンテンツフィルタリングや Prompt Shields を含む、多層防御のガイダンス。

より詳細な実装については、 [Azure Content Safety 実装ガイド](./azure-content-safety-implementation.md).

## まとめ

コンテンツ検査はリスクのあるテキストの特定に役立ちますが、信頼できないコンテンツを
認可された指示に変えるものではありません。

## 次のステップ

- 前へ: [セキュリティのレッスン](./README.md)
- 任意の次のステップ: [Azure Content Safety の実装パターン](./azure-content-safety-implementation.md)
- 戻る: [セキュリティモジュールの概要](./README.md)
- コア学習を続ける: [シンプルな認証](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->