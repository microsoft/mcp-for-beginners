# Azure Content SafetyをMCPで実装する

このレッスンでは、 [MCP仕様 2026-07-28][mcp-spec].
最新の [認可要件](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
および [公式のセキュリティに関するベストプラクティス](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
を適用します。ここでは統合パターンを説明します。実行可能なAzure SDK実装ではありません。
付属のローカル認可サンプルでは、Azureリソースはデプロイされません。

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**レベル:** 中級者向け設計リファレンス。 **所要時間:** 20分。
セットアップ時間を除きます。

**前提条件:** 「 [Azure Content Safetyの概念](./azure-content-safety.md)
」を読み、 [セキュリティのレッスン](./README.md). **を完了してください。ミドルウェア** とは、
リクエスト処理の一部として実行されるコードです。一方、 <strong>分類器</strong> はコンテンツを分析して、
潜在的なリスクを特定します。分類器の結果によって認可が付与されることはありません。OAuthの
[高度な用語](./README.md#terms-for-the-advanced-references) については、
リクエストに関する用語を参照してください。このページではチェックを行う場所を説明します。実行可能な
Azure SDK実装ではありません。サービスのセットアップには、リンク先のAzureクイックスタートを使用してください。

## 学習目標

この設計リファレンスを読むと、次のことができるようになります。

- リクエストフロー内でコンテンツ検査と認可を行う場所を説明する。
- 必須の検査チェックがタイムアウトした場合の対応を説明する。

> **該当するOWASP MCPリスク**: [MCP06 - 意図フローのすり替え](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

プロンプトインジェクション、ツールポイズニング、その他のAI固有の脆弱性に対するMCPのセキュリティを強化するには、Azure Content Safetyの統合を強く推奨します。この実装ガイドは、以下に沿っています。 [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security。

## MCPサーバーとの統合

Azure Content SafetyをMCPサーバーに統合するには、コンテンツセーフティフィルターをリクエスト処理パイプラインのミドルウェアとして追加します。

1. サーバーの起動時にフィルターを初期化します。
2. 各リクエストを認証し、スコープと引数を検証したうえで、
   `Host`, `Origin`、予約済み `_meta`、およびミラーされたHTTPヘッダーを確認します。
3. ツールの実行前に信頼できないコンテンツを検査します。操作の権限は、
   コンテンツ分類器の判定とは独立して管理します。
4. 下流のツールから取得したコンテンツを含め、返却前に出力コンテンツを検査します。
   プロトコルの `resultType` エンベロープを維持します。
5. 機密情報を削除した安全性イベントを記録し、トークン、個人データ、または機密コンテンツの生データを
   ログに記録することなく、ポリシー違反を通知します。
6. 検査に失敗した場合は、保護対象のアクションを中止し、明示的な
   エラーを返します。安全性チェックに合格したかのように処理を続行してはいけません。

MCP `2026-07-28` には初期化ハンドシェイクもプロトコルセッションもありません。
`server/discover` と明示的な引数、またはプリンシパルにバインドされたハンドルを使用します。
MRTRでは、再試行のたびに認可とコンテンツ検査を行い、保護対象の
`requestState` を使用する前に検証します。
[リクエストモデルのチェックリスト](./README.md#secure-the-current-request-model).

コンテンツ検査は、安全でないテキストや敵対的なテキストの特定に役立ちますが、
ツールポイズニング、データ流出、有害なコンテンツをすべて検出できるとは限りません。
ツールの完全性チェック、アクセス制御、出力処理を、それぞれ別の
防御策として使用してください。

## 失敗時の動作を確認する

ポリシー上、検査が必要なアクションをツールが実行する前に、検査サービスがタイムアウトしたとします。
そのアクションを中止し、タイムアウトを合格と見なすのではなく、
明示的なエラーを返します。再試行するのは、新しいリクエストが認可され、検査に成功した後に限ります。
。

## Azure Content Safety統合のベストプラクティス

1. <strong>カスタムブロックリスト</strong>: MCPのインジェクションパターンに特化したカスタムブロックリストを作成する
2. <strong>重大度の調整</strong>: 具体的なユースケースとリスク許容度に基づいて、重大度のしきい値を調整する
3. <strong>包括的な適用範囲</strong>: すべての入力と出力にコンテンツセーフティチェックを適用する
4. <strong>キャッシュ</strong>: 検査結果を、コンテンツ、ポリシー、/モデルバージョン、
   テナント境界ごとにキー付けします。MCPの結果については `ttlMs`/`cacheScope` を遵守し、
   別のプリンシパルのキャッシュ済みコンテンツや認可判断を再利用しないでください。
5. <strong>失敗時の動作</strong>: 検査が必要な操作ではフェイルクローズにする
   サービスがタイムアウトまたは利用不能になった場合は、明示的なエラーを返す
6. <strong>ユーザーへのフィードバック</strong>: 安全上の懸念によりコンテンツがブロックされた場合は、ユーザーに明確なフィードバックを提供する
7. <strong>継続的な改善</strong>: 新たな脅威に応じて、ブロックリストとパターンを定期的に更新する

分類器ですべてのプロンプトインジェクションを確実に防ぐことはできません。受け入れた
コンテンツも信頼できないものとして扱い、最小権限を徹底し、シンボリックリンクの解決後に
ファイルシステムへのアクセスを制限し、機密性の高い操作には人間の承認を必須にしてください。

## その他のリソース

### OWASP MCPセキュリティガイダンス
- [OWASP MCP Azureセキュリティガイド](https://microsoft.github.io/mcp-azure-security-guide/) - Azureでの実装を含むOWASP MCP Top 10の包括的なガイド
- [MCP06 - プロンプトインジェクション](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - プロンプトインジェクションを軽減するための詳細なパターン
- [MCP Security Summit Workshop](https://azure-samples.github.io/sherpa/) - 実践形式のCamp 3: I/O Securityではコンテンツセーフティを扱います

### Azureのドキュメント
- [Azure Content Safetyの概要](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Prompt Shieldsのドキュメント](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure AI Content Safetyクイックスタート](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## 要点

コンテンツ検査を独立したレイヤーとして実施し、必須の検査に失敗した場合は、
保護対象のアクションを中止します。引き続きリクエストを認可し、ツールへのアクセスを制限してください。

## 次のステップ

- 前へ： [Azure Content Safetyの概念](./azure-content-safety.md)
- 戻る： [セキュリティのレッスン](./README.md)
- コア学習パスを続ける： [シンプルな認証](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->