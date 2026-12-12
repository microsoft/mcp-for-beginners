# MCPサーバーのデプロイ

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 中級。 **所要時間の目安:** 60～120分（セットアップを除く）
およびプロビジョニング。 **前提条件:** [テスト](../08-testing/README.md) および
ラーニングパスで説明されているセキュリティ段階 [ラーニングパス](../README.md#your-learning-path).

**学習の流れ:** [前へ：テスト](../08-testing/README.md) |
[次へ：実践的な実装](../../04-PracticalImplementation/README.md).

ホスティングプラットフォームを選ぶ前に、現行のMCPサーバーをパッケージ化します。パッケージの
アップグレードだけでは不十分です。デプロイ済みのクライアントは最新のディスカバリーを使用し、
すべての呼び出しでリクエストメタデータとHTTPルーティングヘッダーを送信する必要があります。

## 学習目標

- ローカルのサブプロセスとネットワークサービスを使い分ける。
- チェックイン済みの現行サーバーをコンテナにパッケージ化する。
- クラウドにデプロイする前に必要な認可とネットワーク制御を特定する。

## ローカルのサブプロセス

stdioホストはサーバーを自ら起動します。
[TypeScript製の最初のサーバー](../01-first-server/solution/typescript/README.md)
をNode.js 26.14.0 LTSでビルドします。
次のコマンドを `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

ホストが起動するよう設定し、 `node` の絶対パスを指定します。 `build/index.js`.
対応するホストを使用してください `2026-07-28`。カスタムクライアントでは、そのリビジョンを固定する必要があります。
起動時の診断情報をstdoutに出力しないでください。

## ローカルHTTPコンテナ

チェックイン済みの [Java製計算機](../samples/java/calculator/README.md),
を使用します。これは、無関係な旧式の天気サーバーではなく、最新のMCPを実装しています。
そのDockerfileはJava 25とMaven 3.9.16をベースにビルドします。

から `03-GettingStarted/samples/java/calculator`、次を実行します。

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

アドレスのオーバーライドを指定すると、サービスはトラフィックを <strong>コンテナ内で受信できます</strong>.
ホスト側のポートは引き続きループバックのみにバインドされます。ホスト側のポートのバインド先を変更して
`0.0.0.0` にしたり、インターネットに公開したりしないでください。このローカル計算機は、
認証されたリモートサービスではありません。

Inspector 2.18.0に接続します。

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

最新のStreamable HTTPでは、 `/sse`,
`initialize`、セッションID、独立したGET通知ストリームではなく、自己完結型のPOSTリクエストを使用します。SDKは
を設定し、名前付き操作の場合は `MCP-Protocol-Version`, `Mcp-Method`も、
`Mcp-Name`JSON-RPC本文と整合するように設定します。

## クラウドへのデプロイ

コンテナサービス、Kubernetes、適切なサーバーレスプラットフォームで、
同じプロトコルをホストできます。このローカルの例を外部に公開する前に、次を実装して検証してください。

1. 次に準拠したHTTPSと認可：
   [最新の認可要件](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. デプロイ先エンドポイントに対する、信頼するHostおよびOriginの厳密なポリシー。
1. シークレットの保管、トークンのオーディエンス検証、すべての操作での認可。
1. リクエスト制限、キャンセル、タイムアウト、ヘルスプローブ、stderrまたはテレメトリーへのログ記録。
1. 必要に応じた、明示的なアプリケーションハンドル用の共有永続ストレージ。さらに、
   呼び出し元との紐付け、有効期限、操作ごとの認可も必要です。

プロトコルセッションを本人確認や認可に使用しないでください。
デプロイ先のエンドポイント用にクライアントを設定し、 `/mcp` ディスカバリー、公開するすべての
ツール、ルーティングヘッダーの拒否、未対応バージョンのエラーを検証してください。 `-32022`.

**検証上の制約:** ローカルのJavaプロトコルテストは、クラウドリソースなしで実行できます。
Dockerイメージのビルド、プラットフォームのプロビジョニング、外部からのイングレス、実環境でのクラウド
認可については、引き続きご利用の環境で確認する必要があります。
この演習には、クラウドへのデプロイや課金対象リソースの作成は含まれません。

## トラブルシューティング

ローカルコンテナを起動できない場合は、Dockerの出力とポート
8080がすでに使用中でないかを確認してください。Inspectorが接続できない場合は、コンテナが
実行中であり、ホスト側のポートがループバックにバインドされていることを確認してください。

## 理解度チェック

1. コンテナの例では、なぜホスト側のポートを `127.0.0.1`?
2. MCPプロトコルのセッションは認証の仕組みですか？

ループバックへのバインドにより、他のホストからのアクセスが制限されます。プロトコルセッションは
認証の仕組みではありません。代わりに、すべての操作に認可を適用してください。

## まとめ

サーバーは公開範囲を制限してローカルで実行し、リモートアクセス用にデプロイする前に、トランスポートと認可の
制御を検証してください。

## 追加リソース

- [Azure Container Appsの概要](https://learn.microsoft.com/azure/container-apps/overview)
- [MCPのトランスポート要件](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCPのセキュリティに関するベストプラクティス](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## 次のステップ

次は [実践的な実装](../../04-PracticalImplementation/README.md).
さらに詳しく知りたい場合は、 [サーバーの高度なトピックをご覧ください](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->