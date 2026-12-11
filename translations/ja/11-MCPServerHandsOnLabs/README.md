# MCPデータベースと検索のラボ

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

この任意の上級向けコースでは、モジュール10に続いて、これまでのMCPの概念を
小売のシナリオに適用します。PostgreSQLを使った読み取り専用の小売分析サーバーを構築し、
行レベルセキュリティ (RLS)と、Microsoft
Foundryでの商品検索を、Azure OpenAIを使って実装します。使用するのは **CPython 3.13.17**, **mcp 2.3.0**, および、任意で
**MCP Inspector 2.18.0**.
このカリキュラムには、 [固定バージョンの依存関係](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) と
[実行可能なソリューション](./solution/README.md) が含まれています。
検索拡張生成 (RAG) では、取得したデータを使ってモデルの
マルチラウンドトリップリクエスト (MRTR) により、サーバーは処理を完了する前にクライアントへ
不足している入力を求めることができます。

## 次のラボを選ぶ

この13のラボでは、1つの共有アプリケーションを使用します。個別のサーバーではありません。
セットアップ、ダウンロード、クラウドのプロビジョニングを除き、各ラボに45～90分を見込んでください。
前半のラボでは設計を説明し、後半のラボではセットアップとデータベースの
作業を基盤として進めます。クラウドとホストに関する演習は任意で、追加のサービスが必要です。
この学習用サンプルは、本番環境への適合を認定するものではありません。

| レッスン | 内容 | ソースまたは演習 |
| --- | --- | --- |
| [00 はじめに](./00-Introduction/README.md) | MCPの利点、小売業の要件、アーキテクチャ、エンタープライズパターン、テクノロジー | ビジネス上の理由と信頼境界 |
| [01 アーキテクチャ](./01-Architecture/README.md) | レイヤー、マルチテナント、プーリング、リソースのライフタイム、エラーとトレードオフ | `server.py`, `retail.py`, `schema.sql` |
| [02 セキュリティ](./02-Security/README.md) | RLS、Azure ID、認可、監査、テスト、脅威への対応 | プリンシパルの検証、トランザクション単位のコンテキスト、現在のHTTP認可設計 |
| [03 セットアップ](./03-Setup/README.md) | ツール、Azureのプロビジョニング、コンテナー、接続、トラブルシューティング、ワークフロー | まずオフラインでセットアップ。サービスは任意で、オペレーターが管理 |
| [04 データベース](./04-Database/README.md) | 小売スキーマ、pgvector、RLS、合成データ、パフォーマンス、バックアップと復旧 | `schema.sql`, `seed.sql`、実データベースでの検証 |
| [05 サーバー](./05-MCP-Server/README.md) | SDKサーバー、プーリング、イントロスペクション、クエリ実行、コンテキスト、ヘルスチェック、ローカルテスト | 公式の `MCPServer`、ディスカバリー、stdioによる構成 |
| [06 ツール](./06-Tools/README.md) | 検証、安全なクエリ、イントロスペクション、分析、エラー、最適化 | ルーティングされる5つのツールとMRTRによるストア選択 |
| [07 検索](./07-Semantic-Search/README.md) | 埋め込み、pgvector、セマンティック/ハイブリッド検索、最適化、レコメンデーション | プロバイダーアダプター、データ取り込み、ランキング、レコメンデーションツール |
| [08 テスト](./08-Testing/README.md) | 単体/統合テスト、デバッグ、現実的な負荷、モニタリング、CI | オフラインのSDK/ワイヤーテストに加え、オプトイン方式の実RLSテスト |
| [09 VS Code](./09-VS-Code/README.md) | ホスト設定、チャット、デバッグ、プロンプト、ワークスペース、複数サーバー | 現在のstdio構成と明示的なリクエスト引数 |
| [10 デプロイ](./10-Deployment/README.md) | マルチステージコンテナー、Container Apps、ネットワーク、PostgreSQL HA、CI/CD、スケーリング、モニタリング | stdioコンテナーと条件付きのリモートデプロイ演習。選択制 [2レプリカのラボ](./10-Deployment/two-replicas/README.md) |
| [11 モニタリング](./11-Monitoring/README.md) | Application Insights、ログ、メトリクス、アラート、ダッシュボード、運用手順書 | ローカルテレメトリと任意のクラウド可観測性演習 |
| [12 ベストプラクティス](./12-Best-Practices/README.md) | パフォーマンス、強化、スケーリング、運用、コスト、コミュニティ | 測定可能な総合課題と本番環境への移行判定基準 |

## ここから始める

**前の学習コース:** [モジュール10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
同等の経験としてMCPサーバーとクライアントを実行したことがある場合は、
この任意のステージに進んでください。Python、ターミナル、基本的な
SQL、環境変数の知識があると役立ちます。
まず [概要](./00-Introduction/README.md)を読み、その後、ラボを順番に進めてください。
まず [オフラインテスト](./solution/README.md#run-without-external-services)
から始めてから、何かをプロビジョニングしてください。Pythonと依存関係のダウンロードは必要ですが、
オフラインテストにAzure、PostgreSQL、Docker、VS Codeは必要ありません。

アプリが公開するのは、モデルが自由に作成したSQLではなく、名前付きのパラメーター化された読み取り操作です。
安全なクエリに関するレッスンでは、イントロスペクションと分析も扱いますが、
SQLキーワードのフィルターをセキュリティ境界として示すことはありません。
ストアの選択は呼び出しごとに明示します。選択がない場合は、
マルチラウンドトリップリクエスト (MRTR)を使用し、接続状態には依存しません。

## 適切なチェックを選ぶ

オフラインテストでは、 **実際の公式SDK**, のディスカバリー、JSON-RPC stdio、
必須引数 `resultType`、バージョンの拒否、5つすべてのツール、MRTR、引数の
検証、stderrへのオペレーターログ出力、注入されたデータベース/プロバイダー境界をテストします。
一方、 <strong>証明</strong> されないのは、PostgreSQL RLS、pgvectorのランキング品質、Azure ID、
Foundryのデプロイ可用性、VS Codeとの相互運用性、コンテナービルド、
Azureインフラストラクチャです。

実データベーステストは、 `TEST_DATABASE_URL` すでに
プロビジョニングされ、データが投入された使い捨て可能なラボ用データベースを特定する場合にのみ実行されます。この設定がなければ、pytest
は実テストをスキップします。RLSの確認には実データベースを使用してください。既定のテストコマンドでは、
クラウドリソースのデプロイも、Dockerの起動も行われず、クラウド料金も発生しません。

## 公式リファレンス

- [改訂履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [認可](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [セキュリティのベストプラクティス](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [MCPコミュニティ](https://modelcontextprotocol.io/community/communication)

総合課題の後は、 [モジュール12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->