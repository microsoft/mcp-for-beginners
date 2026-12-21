# Azure Content Safety を MCP で実装する

このレッスンは、 [MCP仕様 2026-07-28][mcp-spec].
現行の [認可要件](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
と [公式のセキュリティに関するベストプラクティス](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
を適用します。ここでは統合パターンを説明しますが、実行可能な Azure SDK 実装ではありません。
付属のローカル認可サンプルでは、Azure リソースはデプロイされません。

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**レベル:** 中級者向け設計リファレンス。 **所要時間:** 20分、
セットアップ時間を除く。

**前提条件:** 「 [Azure Content Safety の概念](./azure-content-safety.md)
」を読み、 [セキュリティのレッスン](./README.md). <strong>ミドルウェア</strong> とは、
リクエスト処理の一部として実行されるコードです。一方、 <strong>分類器</strong> はコンテンツを分析して
潜在的なリスクを検出します。分類器の結果によって認可が付与されるわけではありません。OAuth の
[高度な用語](./README.md#terms-for-the-advanced-references) に関する
リクエスト用語も参照してください。このページではチェックをどこに配置するかを説明しますが、実行可能な
Azure SDK 実装ではありません。サービスのセットアップには、リンク先の Azure クイックスタートを使用してください。

## 学習目標

この設計リファレンスを読むと、次のことができるようになります。

- リクエストフローにコンテンツ検査と認可を配置する。
- 必須の検査チェックがタイムアウトした場合の対処を説明する。

> **対応する OWASP MCP リスク**: [MCP06 - 意図フローの改ざん](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

プロンプトインジェクション、ツールポイズニング、その他の AI 固有の脆弱性に対する MCP のセキュリティを強化するため、Azure Content Safety の統合を強く推奨します。この実装ガイドは、次の内容に沿っています。 [MCP セキュリティサミットワークショップ (Sherpa)](https://azure-samples.github.io/sherpa/) キャンプ3：I/O セキュリティ。

## MCP サーバーとの統合

Azure Content Safety を MCP サーバーに統合するには、リクエスト処理パイプラインのミドルウェアとしてコンテンツセーフティフィルターを追加します。

1. サーバーの起動時にフィルターを初期化します。
2. 各リクエストを認証し、スコープと引数を検証して、その
   `Host`, `Origin`、予約済みの `_meta`、およびミラーされた HTTP ヘッダーを確認します。
3. ツールの実行前に信頼できないコンテンツを検査します。操作の権限は、
   コンテンツ分類器の判定とは独立させます。
4. 返却前に、下流のツールから取得したコンテンツを含め、送信するコンテンツを検査します。プロトコルの
   エンベロープを維持します。 `resultType` 。
5. トークン、個人データ、生の機密コンテンツをログに記録せずに、秘匿化した安全性イベントを記録し、ポリシー違反を通知します。
   。
6. 検査に失敗した場合は、保護対象のアクションを停止し、明示的な
   エラーを返します。安全性チェックに合格したかのように処理を続行してはいけません。

MCP `2026-07-28` には初期化ハンドシェイクもプロトコルセッションもありません。
`server/discover` と明示的な引数、またはプリンシパルにバインドされたハンドルを使用します。
MRTR では、リトライのたびに再認可してコンテンツを検査し、保護された
`requestState` を使用する前に検証します。
[リクエストモデルのチェックリスト](./README.md#secure-the-current-request-model).

コンテンツ検査は安全でないテキストや敵対的なテキストの特定に役立ちますが、
ツールポイズニング、データ流出、有害なコンテンツをすべて検出できるとは限りません。
ツールの完全性チェック、アクセス制御、出力処理を、それぞれ別の
防御策として使用してください。

## 障害時の動作を確認する

ポリシー上検査が必要なアクションをツールが実行する前に、検査サービスがタイムアウトしたとします。
そのアクションを停止し、タイムアウトを合格結果として扱うのではなく、
明示的なエラーを返します。新しいリクエストが認可され、検査に成功した後にのみ
再試行してください。

## Azure Content Safety 統合のベストプラクティス

1. <strong>カスタムブロックリスト</strong>: MCP のインジェクションパターンに特化したカスタムブロックリストを作成する
2. <strong>重大度の調整</strong>: 具体的なユースケースとリスク許容度に応じて重大度のしきい値を調整する
3. <strong>包括的な適用</strong>: すべての入力と出力にコンテンツセーフティチェックを適用する
4. <strong>キャッシュ</strong>: コンテンツ、ポリシー、/モデルのバージョン、および
   テナントの境界をキーにします。 `ttlMs`/`cacheScope` MCP の結果についてはこれを守り、
   別のプリンシパルのキャッシュ済みコンテンツや認可判断を再利用しないでください。
5. <strong>障害時の動作</strong>: 検査を必要とする操作ではフェイルクローズにする
   サービスがタイムアウトした場合や利用できない場合は、明示的なエラーを返す
6. <strong>ユーザーへのフィードバック</strong>: 安全上の懸念によってコンテンツがブロックされた場合は、ユーザーに明確なフィードバックを提供する
7. <strong>継続的な改善</strong>: 新たな脅威に応じて、ブロックリストとパターンを定期的に更新する

分類器は、あらゆるプロンプトインジェクションを確実に防止できるわけではありません。受け入れた
コンテンツも信頼できないものとして扱い、最小権限を適用し、シンボリックリンクを解決した後で
ファイルシステムへのアクセスを制限し、機密性の高い操作には人間による承認を維持してください。

## その他のリソース

### OWASP MCP セキュリティガイダンス
- [OWASP MCP Azure セキュリティガイド](https://microsoft.github.io/mcp-azure-security-guide/) - Azure での実装を含む OWASP MCP Top 10 の包括的なガイド
- [MCP06 - プロンプトインジェクション](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - プロンプトインジェクションの詳細な緩和パターン
- [MCP セキュリティサミットワークショップ](https://azure-samples.github.io/sherpa/) - 実践的なキャンプ3：I/O セキュリティではコンテンツセーフティを扱います

### Azure のドキュメント
- [Azure Content Safety の概要](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Prompt Shields のドキュメント](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure AI Content Safety クイックスタート](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## 要点

コンテンツ検査は独立したレイヤーとして実施し、必須の検査に失敗した場合は
保護対象のアクションを停止します。引き続きリクエストを認可し、ツールへのアクセスを制限してください。

## 次のステップ

- 前へ： [Azure Content Safety の概念](./azure-content-safety.md)
- 戻る： [セキュリティのレッスン](./README.md)
- コア学習パスを続ける： [シンプルな認証](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->