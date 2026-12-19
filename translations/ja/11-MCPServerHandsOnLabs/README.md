# MCPデータベースと検索のラボ

このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

この任意の上級者向けコースはモジュール10の後に続き、これまでに学んだMCPの概念を
小売業のシナリオに適用します。PostgreSQLを使った読み取り専用の小売分析サーバーを構築し、
行レベルセキュリティ (RLS)と、Microsoft
FoundryのAzure OpenAIを使った商品検索を実装します。使用するのは **CPython 3.13.17**, **mcp 2.3.0**, および任意で
**MCP Inspector 2.18.0**.
このカリキュラムには、 [バージョンを固定した依存関係](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) と
[実行可能なソリューション](./solution/README.md) が含まれます。
検索拡張生成 (RAG) では、取得したデータを使ってモデルの
複数ラウンドトリップリクエスト (MRTR) により、サーバーは処理を完了する前にクライアントに
不足している入力を要求できます。

## 次のラボを選ぶ

この13のラボでは、共通のアプリケーションを使います。個別のサーバーを構築するわけではありません。各ラボの所要時間は
セットアップ、ダウンロード、クラウドのプロビジョニングを除き、45～90分です。
前半のラボでは設計を解説し、後半のラボではセットアップやデータベースの
作業を基盤として進めます。クラウドとホストに関する演習は任意で、追加のサービスが必要です。
この学習用サンプルは、本番環境での利用を認定するものではありません。

| レッスン | 内容 | 資料または演習 |
| --- | --- | --- |
| [00 はじめに](./00-Introduction/README.md) | MCPの利点、小売業の要件、アーキテクチャ、エンタープライズパターン、テクノロジー | ビジネス上の根拠と信頼境界 |
| [01 アーキテクチャ](./01-Architecture/README.md) | レイヤー、マルチテナント、プーリング、リソースのライフタイム、エラーとトレードオフ | `server.py`, `retail.py`, `schema.sql` |
| [02 セキュリティ](./02-Security/README.md) | RLS、Azure ID、認可、監査、テスト、脅威への対応 | プリンシパルのチェック、トランザクション単位のコンテキスト、現在のHTTP認可設計 |
| [03 セットアップ](./03-Setup/README.md) | ツール、Azureのプロビジョニング、コンテナー、接続、トラブルシューティング、ワークフロー | まずオフラインでセットアップ。サービスの操作は任意で、運用者が制御 |
| [04 データベース](./04-Database/README.md) | 小売スキーマ、pgvector、RLS、合成データ、パフォーマンス、バックアップと復旧 | `schema.sql`, `seed.sql`、実データベースでの検証 |
| [05 サーバー](./05-MCP-Server/README.md) | SDKサーバー、プーリング、イントロスペクション、クエリ実行、コンテキスト、ヘルスチェック、ローカルテスト | 公式 `MCPServer`、検出、stdioの構成 |
| [06 ツール](./06-Tools/README.md) | 検証、安全なクエリ、イントロスペクション、分析、エラー、最適化 | 5つのルーティングされたツールとMRTRによるストア選択 |
| [07 検索](./07-Semantic-Search/README.md) | 埋め込み、pgvector、セマンティック/ハイブリッド検索、最適化、レコメンデーション | プロバイダーアダプター、取り込み、ランキング、レコメンデーションツール |
| [08 テスト](./08-Testing/README.md) | 単体/テスト、デバッグ、実環境に即した負荷、監視、CI | オフラインのSDK/ワイヤーテストと、オプトイン方式のライブRLSテスト |
| [09 VS Code](./09-VS-Code/README.md) | ホスト設定、チャット、デバッグ、プロンプト、ワークスペース、複数のサーバー | 現行のstdio構成と、明示的なリクエスト引数 |
| [10 デプロイ](./10-Deployment/README.md) | マルチステージコンテナー、Container Apps、ネットワーク、PostgreSQL HA、CI/CD、スケーリング、監視 | stdioコンテナーと、条件付きのリモートデプロイ演習。選択制 [2レプリカのラボ](./10-Deployment/two-replicas/README.md) |
| [11 監視](./11-Monitoring/README.md) | Application Insights、ログ、メトリクス、アラート、ダッシュボード、運用手順書 | ローカルテレメトリと、任意のクラウド監視演習 |
| [12 ベストプラクティス](./12-Best-Practices/README.md) | パフォーマンス、強化、スケーリング、運用、コスト、コミュニティ | 測定可能な総合課題と、本番受け入れ基準 |

## ここから始める

**前の学習ステージ:** [モジュール10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
同等の経験があり、MCPサーバーとクライアントを実行したことがある場合は、
この任意のステージに進んでください。Python、ターミナル、基本的な
SQL、環境変数に関する知識があると役立ちます。
まず [概要](./00-Introduction/README.md)を読み、その後ラボを順番に進めてください。
最初に [オフラインテスト](./solution/README.md#run-without-external-services)
を実行してから、何かをプロビジョニングしてください。オフラインテストにはPythonと依存関係のダウンロードが必要ですが、
Azure、PostgreSQL、Docker、VS Codeは必要ありません。

このアプリは、モデルが作成した無制限のSQLではなく、名前付きのパラメーター化された読み取り操作を公開します。
安全なクエリを扱うレッスンでは、SQLキーワードのフィルターがセキュリティ境界になると示唆することなく、イントロスペクションと
分析についても説明します。
各呼び出しでストアを明示的に選択します。選択されていない場合は、
複数ラウンドトリップリクエスト (MRTR)が使われ、接続状態は使用されません。

## 適切なチェックを選ぶ

オフラインテストでは、 **実際の公式SDK**, による検出、JSON-RPC stdio、
必須の `resultType`バージョン拒否、5つすべてのツール、MRTR、引数
検証、stderrへの運用者向けログ出力、注入されたデータベース/プロバイダーとの境界をテストします。
ただし、 <strong>証明</strong> できるのはPostgreSQL RLS、pgvectorのランキング品質、Azure ID、
Foundryのデプロイ可用性、VS Codeとの相互運用性、コンテナービルド、
Azureインフラストラクチャではありません。

ライブデータベーステストは、 `TEST_DATABASE_URL` すでにプロビジョニングされ、シードデータが投入された使い捨てのラボ用データベースを
示す場合にのみ実行されます。この設定がなければ、pytestはライブテストをスキップします。RLSを確認するには実際のデータベースを使用してください。デフォルトのテストコマンドでは、
クラウドリソースのデプロイやDockerの起動は行わず、クラウド料金も発生しません。
。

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