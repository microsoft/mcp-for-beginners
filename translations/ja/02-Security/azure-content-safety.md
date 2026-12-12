# Azure Content Safetyによる高度なMCPセキュリティ

このレッスンは [MCP仕様2026-07-28][mcp-spec].
現行の [認可要件](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
および [セキュリティのベストプラクティス](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
を適用してから、コンテンツ検査を追加します。コンテンツフィルタリングは防御層の1つであり、
操作が認可されていることや、ツールの出力が安全であることの証明にはなりません。

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**レベル:** 初級から中級向けの概念。 **所要時間:** 20分、
セットアップ時間を除く。

**前提条件:** まず [セキュリティレッスン](./README.md) を完了してください。
<strong>ジェイルブレイクの試み</strong> とは、AIシステムにセーフガードを無視させようとするものです。
コンテンツ検査はテキストにリスクがないか確認しますが、呼び出し元に
権限があるかどうかは判断しません。この概念を学ぶのにAzureアカウントやデプロイは必要ありません。

## 学習目標

この概念を学ぶと、次のことができるようになります。

- コンテンツ検査がリスクのあるテキストの特定にどう役立つかを説明する。
- 検査に合格しても認可の代わりにはならない理由を説明する。

JWTとMRTRについては、 [高度な用語](./README.md#terms-for-the-advanced-references).

> **対処するOWASP MCPリスク**: [MCP06 - 意図フローのサブバージョン](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safetyには、MCP実装のセキュリティを強化できる強力なツールがいくつか用意されています。実践的な実装経験については、 [MCP Security Summitワークショップ (Sherpa)](https://azure-samples.github.io/sherpa/) キャンプ3：I/Oセキュリティ。

## Prompt Shields

MicrosoftのAI Prompt Shieldsは、直接的および間接的なプロンプトインジェクションの
試みを検出するのに役立ちます。

1. <strong>高度な検出</strong>: 機械学習を使用して、コンテンツに埋め込まれた悪意のある指示を特定します。
2. <strong>スポットライティング</strong>: 入力テキストを変換し、AIシステムが正当な指示と外部入力を区別できるようにします。
3. <strong>区切り文字とデータマーキング</strong>: 信頼できるデータと信頼できないデータの境界を示します。
4. **Content Safetyとの統合**: Azure AI Content Safetyと連携して、ジェイルブレイクの試みや有害なコンテンツを検出します。
5. <strong>継続的な更新</strong>: Microsoftは、新たな脅威に対抗するため、保護メカニズムを定期的に更新しています。

## MCPでAzure Content Safetyを実装する

アプリケーションでは、複数の制御を組み合わせることができます。
- 処理前に入力をスキャンする
- 返却前に出力を検証する
- 既知の有害なパターンに対してブロックリストを使用する
- Azureの継続的に更新されるコンテンツセーフティモデルを活用する

## リクエストと信頼境界を維持する

各リクエストを個別に認可します。必要な `_meta` フィールド
とHTTP `MCP-Protocol-Version`, `Mcp-Method`、および該当する `Mcp-Name`
ヘッダーを、ディスパッチ前に検証します。MCPハンドシェイクやプロトコルセッションはありません。
モジュールのチェックリストに記載されている `server/discover`、明示的なツール引数、およびプリンシパルに紐づく状態
ハンドルを使用してください。詳細は [モジュールのチェックリスト](./README.md#secure-the-current-request-model).

に記載されています。分類器が受け入れた後でも、取得したドキュメントやツールの出力は信頼できないデータとして
扱ってください。ツールの権限を制限し、ファイルシステムへのアクセスを隔離し、
機密性の高い操作には承認を必須にしてください。検出器はインジェクションを見逃すことがあります。
新たな権限を決して付与してはならず、JWTの/スコープ検証に代わるものでもありません。
MRTRの再試行では、改めて認可とコンテンツのチェックが必要です。

## 理解度チェック

認可された呼び出し元が、取得したドキュメントの要約を要求しています。コンテンツ
検査サービスはそのドキュメントに問題があると判定しませんでしたが、ほかのファイルを別の場所に送るよう指示する内容が含まれています。
アシスタントはそのファイルを送るべきでしょうか？

**回答:** いいえ。検出器は攻撃を見逃すことがあり、検査に合格してもファイルを送る
権限が付与されるわけではありません。そのドキュメントは信頼できないものとして扱い、提案された操作を別途
認可し、必要に応じて承認を求めてください。

## Azure Content Safetyのリソース

MCPサーバーでのAzure Content Safetyの実装について詳しく知るには、次の公式リソースを参照してください。

1. [Azure AI Content Safetyのドキュメント](https://learn.microsoft.com/azure/ai-services/content-safety/) - Azure Content Safetyの公式ドキュメント。
2. [Prompt Shieldのドキュメント](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - プロンプトインジェクション攻撃を防ぐ方法を学びます。
3. [Content Safety APIリファレンス](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Content Safetyを実装するための詳細なAPIリファレンス。
4. [クイックスタート: Azure Content SafetyとC#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Cを使用した簡単な実装ガイド#.
5. [Content Safetyクライアントライブラリ](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - さまざまなプログラミング言語向けのクライアントライブラリ。
6. [ジェイルブレイクの試みの検出](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - ジェイルブレイクの試みを検出し、防止するための具体的なガイダンス。
7. [Azure AIセキュリティのベストプラクティス](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - コンテンツフィルタリングやPrompt Shieldsを含む、多層防御のガイダンス。

より詳細な実装については、 [Azure Content Safetyの実装ガイド](./azure-content-safety-implementation.md).

## 要点

コンテンツ検査はリスクのあるテキストの特定に役立ちますが、信頼できないコンテンツを
認可された指示に変えるものではありません。

## 次のステップ

- 前へ: [セキュリティレッスン](./README.md)
- 任意の次のステップ: [Azure Content Safetyの実装パターン](./azure-content-safety-implementation.md)
- 戻る: [セキュリティモジュールの概要](./README.md)
- コアの学習を続ける: [シンプルな認証](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->