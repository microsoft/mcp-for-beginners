# MCPサーバーのデプロイ

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**難易度:** 中級。 **所要時間の目安:** セットアップを除き60～120分
およびプロビジョニング。 **前提条件:** [テスト](../08-testing/README.md) および
学習パスで説明されているセキュリティ段階 [学習パス](../README.md#your-learning-path).

**学習の流れ:** [前へ: テスト](../08-testing/README.md) |
[次へ: 実践的な実装](../../04-PracticalImplementation/README.md).

現在のMCPサーバーをパッケージ化してから、ホスティングプラットフォームを選択します。パッケージの
アップグレードだけでは不十分です。デプロイ済みクライアントは最新のディスカバリーを使用し、
すべての呼び出しでリクエストメタデータとHTTPルーティングヘッダーを送信する必要があります。

## 学習目標

- ローカルサブプロセスとネットワークサービスのどちらを選ぶか判断する。
- チェックイン済みの現行サーバーをコンテナにパッケージ化する。
- クラウドへのデプロイ前に必要な認可およびネットワーク制御を特定する。

## ローカルサブプロセス

stdioホストはサーバー自体を起動します。まず
[TypeScriptの最初のサーバー](../01-first-server/solution/typescript/README.md)
Node.js 26.14.0 LTSを使用して
以下のコマンドを実行します `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

ホストが起動するように設定します `node` の絶対パスを指定して `build/index.js`.
に対応するホストを使用してください `2026-07-28`。カスタムクライアントではこのリビジョンを固定する必要があります。
起動時の診断情報をstdoutに出力しないでください。

## ローカルHTTPコンテナ

チェックイン済みの [Java計算機](../samples/java/calculator/README.md),
を使用します。これは無関係な旧式の天気サーバーではなく、最新のMCPを実装しています。
DockerfileはMaven 3.9.16を使用してJava 25上でビルドします。

から `03-GettingStarted/samples/java/calculator`、次を実行します:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

アドレスの上書きにより、サービスはコンテナ内で <strong>トラフィックを受信できます</strong>.
ホストポートは引き続きループバック限定です。ホストポートのバインドを
`0.0.0.0` に変更したり、インターネットに公開したりしないでください。このローカル計算機は
認証済みのリモートサービスではありません。

Inspector 2.18.0に接続します:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

最新のStreamable HTTPでは、自己完結型のPOSTリクエストを使用し、 `/sse`,
`initialize`、セッションID、または独立したGET通知ストリームは使用しません。SDKは
を設定し、 `MCP-Protocol-Version`, `Mcp-Method`名前付き操作では
`Mcp-Name`をJSON-RPC本文と一貫性のある形で設定します。

## クラウドへのデプロイ

コンテナサービス、Kubernetes、および適切なサーバーレスプラットフォームで
同じプロトコルをホストできます。このローカル例を外部に公開する前に、次を実装して検証してください:

1. HTTPSと認可。認可は
   [現行の認可要件に従ってください](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. デプロイ済みエンドポイントに対する、信頼するHostおよびOriginの厳密なポリシー。
1. シークレットの保存、トークンのaudience検証、およびすべての操作での認可。
1. リクエスト制限、キャンセル、タイムアウト、ヘルスプローブ、stderrまたはテレメトリのログ記録。
1. 必要に応じて、明示的なアプリケーションハンドル用の共有永続ストレージと、
   呼び出し元とのバインド、有効期限、および操作ごとの認可。

プロトコルセッションをIDや認可に使用しないでください。クライアントを
デプロイ済みの `/mcp` エンドポイント向けに設定し、ディスカバリーと公開されるすべての
ツール、ルーティングヘッダーの拒否、未対応バージョンエラーを検証してください `-32022`.

**検証範囲:** ローカルのJavaプロトコルテストはクラウドリソースなしで実行できます。
Dockerイメージのビルド、プラットフォームのプロビジョニング、パブリックなイングレス、クラウドでの
認可の実動確認は、引き続きお使いの環境で行う必要があります。
この演習にはクラウドへのデプロイも、課金対象リソースの作成も含まれません。

## トラブルシューティング

ローカルコンテナが起動しない場合は、Dockerの出力とポート
8080がすでに使用中でないかを確認してください。Inspectorが接続できない場合は、コンテナが
実行中であり、ホストポートがループバックにバインドされていることを確認してください。

## 理解度チェック

1. なぜコンテナの例ではホストポートを `127.0.0.1`?
2. MCPプロトコルのセッションは認証メカニズムですか？

ループバックへのバインドにより、他のホストからのアクセスが制限されます。プロトコルセッションは
認証メカニズムではありません。代わりに各操作に認可を適用してください。

## まとめ

ローカルサーバーは公開範囲を限定して実行し、リモートアクセス用にサーバーをデプロイする前にトランスポートと認可の
制御を検証してください。

## 参考資料

- [Azure Container Appsの概要](https://learn.microsoft.com/azure/container-apps/overview)
- [MCPトランスポート要件](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCPセキュリティのベストプラクティス](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## 次のステップ

続けて [実践的な実装](../../04-PracticalImplementation/README.md).
さらに詳しく知りたい場合は、 [高度なサーバートピックを確認してください](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->