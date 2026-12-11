# ケーススタディ：API Management で REST API を MCP サーバーとして公開する

このレッスンの対象は [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 中級。 **所要時間:** 20～40 分（アカウントのセットアップと
クラウドのプロビジョニングを除く）。まず [ドキュメントのケース](./docs-mcp/README.md)
を完了し、 [セキュリティ](../02-Security/README.md) を確認してください。以下の無料演習ではサンプルシナリオのみを使用します。オプションのポータル操作には、Azure サブスクリプション、API Management インスタンス、インポート済みの REST
API、VS Code、Copilot へのアクセスが必要です。Azure リソースには料金が発生する場合があります。
API エンドポイントは、操作を実行するためのアドレスです。ゲートウェイは API の前段に配置され、リクエストに設定済みのルールを適用します。JSON Web Token（
JWT

）には認可に使われるクレームを含めることができます。レート制限は、一定時間内のリクエスト数に上限を設けます。
学習目標 (ゲートウェイを介して、API 操作を MCP ツールにする方法を説明する。) 読み取り専用の操作を選び、そのアクセス要件とレート制限の必要性を特定する。
Azure API Management は、API の前段にゲートウェイを配置します。設定によって、認証情報の確認、リクエストレートの制限、バックエンドエンドポイントへのリクエストのルーティングが可能です。また、

## AI ゲートウェイ機能

- も提供しています。
- MCP と Azure API Management を組み合わせる理由

MCP ツールでは、既存の API 操作を利用できます。API Management は、選択した操作を MCP サーバー経由で公開しながら、設定したゲートウェイポリシーを適用します。
概要
このケースでは、選択した API 操作を MCP ツールとして公開する方法を学びます。
[オプションのポータルでの手順は、](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## API Management の手順

に沿っています。
対象のリビジョンがデプロイ環境でサポートされているかは、別途テストする必要があります。

## Streamable HTTP エンドポイントで MCP 2026-07-28 がサポートされていることを確認するには、

最新仕様に厳密に準拠した SDK クライアント

を使用して
[を送信し、](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
を検査し、
を実行します。さらに、
読み取り専用の
も確認します。 `server/discover`ドキュメントのクライアント `supportedVersions`は、検出の境界を示しています。APIM のデプロイには、独自の認証設定も必要です。
`tools/list` 主な機能 `tools/call`ツールとして公開する操作を選択する。
[これらの操作にレート制限などのポリシーを設定する。](./docs-mcp/solution/python/README.md) デプロイせずに練習する
API に

## と

- があると想定します。最初のツールには、
- 読み取り専用の

## 操作を選びます。必須の注文 ID、呼び出し元に必要な権限、注文が存在しない場合の動作を書き留めてください。レート制限は容量を保護しますが、アクセスを認可するものではありません。明確な業務上の必要性と承認なしに、削除操作を公開しないでください。

オプション：API をインポートする `GET /orders/{id}` API Management インスタンスに API がない場合は、 `DELETE /orders/{id}`バックエンド API のインポートと公開
に従ってください。 `GET` オプション：API を MCP サーバーとして公開する
API エンドポイントを公開するには、次の手順に従います。
Azure Portal に移動し、次のアドレスを開きます
API Management インスタンスに移動します。

## 左側のメニューで「API」

「MCP サーバー」
[「+ 新しい MCP サーバーの作成」の順に選択します。](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## 「API」で、MCP サーバーとして公開する REST API を選択します。

ツールとして公開する API 操作を 1 つ以上選択します。すべての操作を選択することも、特定の操作だけを選択することもできます。

1. 公開するメソッドを選択 <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
「作成」を選択します。

1. メニュー項目の > 「API」 > から

1. 「MCP サーバー」

1. に移動すると、次のように表示されます。

    ![メインペインに MCP サーバーが表示されます](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. MCP サーバーが作成され、API 操作がツールとして公開されます。MCP サーバーは「MCP サーバー」ペインに表示されます。「URL」列には、テストやクライアントアプリケーション内での呼び出しに使用できる MCP サーバーのエンドポイントが表示されます。 **オプション：ポリシーを設定する**.

1. ポリシーは、リクエストに適用される XML ルールです。次の例では、クライアントの IP アドレスごとに呼び出しを制限します。レート制限は、認証や認可の代わりにはなりません。 **MCP サーバーにレート制限ポリシーを設定する方法は次のとおりです。** ポータルの「API」で **「MCP サーバー」**, を選択します。

    ![作成した MCP サーバーを選択します。](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    左側のメニューで「MCP」の下にある

## 「ポリシー」

を選択します。
ポリシーエディターで、MCP サーバーのツールに適用するポリシーを追加または編集します。ポリシーは XML 形式で定義します。たとえば、MCP サーバーのツールへの呼び出しを制限するポリシーを追加できます

この例では、クライアントの IP アドレスごとに 30 秒間で 5 回の呼び出しに制限します

1. 次の XML でレート制限を設定できます。 **ポリシーエディターの画像を以下に示します。**.

1. 試してみる

1. MCP サーバーが意図したとおりに動作することを確認しましょう。 **現在、Azure API Management は Streamable**.

1. HTTP (エンドポイント経由でこのサーバーを公開します。以前の HTTP+SSE)トランスポートは非推奨であり、

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    レガシークライアントでのみ使用してください。

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## VS Code と GitHub Copilot がホストアプリケーションとなり、設定済みの各サーバーに対して MCP クライアントを作成します。ネイティブのセットアップでは、

MCP: Add Server

> [!NOTE]
> を使用してサーバーを保存し、
> Copilot Global `/mcp` または、選択できる場合はワークスペースのルートにある `/sse` に保存します。
> これらのネイティブ保存先では、次の

スキーマを使用します。
新しい Copilot のセットアップでは **を使用しないでください。このエディター管理ファイルは、非推奨の Local ハーネス用の** スキーマを使用します。現在の保存先と互換性の詳細については、
VS Code の MCP 構成ガイド **を参照してください。** APIM 製品でサブスクリプションキーが必要な場合は、 `.mcp.json`.
Ocp-Apim-Subscription-Key `mcpServers` を設定します。この APIM 固有のアクセス方式は

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp"
    }
  }
}
```

OAuth ベアラートークンではありません。キーは `.vscode/mcp.json` プレフィックスなしで指定し、共有構成ファイルには保存しないでください。ネイティブ構成では、環境変数を参照できます。
環境変数を Copilot ホストから利用できる環境に設定します。OAuth で保護された MCP のデプロイについては、 `servers` APIM の MCP セキュリティガイダンス
[と](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
最新の MCP 認可仕様

に従ってください。サブスクリプションキーはユーザー認可の代わりにはなりません。
**リンク先の APIM のスクリーンショットは、以前のエディター管理型セットアップを示しており、現在の Copilot UI と一致しない場合があります。このレッスンでは、VS Code の UI 手順とリモートエンドポイントをテストしていません。**. Agent モードを使用する
ネイティブの Copilot 保存先からサーバーを追加した後、Agent モードを開き、ツールが一覧表示されるか確認します。現在の UI は、以前のセットアップ手順を示すリンク先のスクリーンショットと異なる場合があります。 `Bearer` 以下のようにツールアイコンが表示され、サーバーから公開されたツールが一覧に表示されます。
サーバーのツール
ツールアイコンをクリックすると、次のようなツールの一覧が表示されます。

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp",
      "headers": {
        "Ocp-Apim-Subscription-Key": "${APIM_KEY}"
      }
    }
  }
}
```

ツール `APIM_KEY` チャットにプロンプトを入力して、ツールを呼び出します。たとえば、注文情報を取得するツールを選択した場合、注文についてエージェントに質問できます。プロンプトの例を以下に示します。
ツールアイコンが表示され、ツールの呼び出しを続行するか確認されます。続行を選択すると、次のような出力が表示されます。
[確認とトラブルシューティング](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
読み取り専用の注文ツールでは、呼び出し元に読み取り権限がある注文について応答が返るか、注文が存在しない場合は明示的なエラーが返ることを想定します。実際の応答はバックエンドによって異なり、サンプルの注文 ID が必ず存在するとは限りません。 [VS Code にサーバーが表示されない場合は、URL と構成を](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
VS Code の MCP 構成ガイド

に照らして確認してください。
リクエストが拒否された場合は、APIM のサブスクリプションと認可ポリシーを確認してください。キーをソース管理対象のファイルに貼り付けてはいけません。検出に失敗した場合は、HTTP エンドポイントが最新だと決めつけず、デプロイ済みゲートウェイでサポートされているプロトコルのバージョンを確認してください。
まとめ

### ゲートウェイは選択した API 操作をツールとして公開し、設定済みのポリシーを適用します。操作の選択、認可、レート制限はそれぞれ別の判断事項です。

この演習で作成したリソースが不要になったら、組織のクリーンアップおよび保持ポリシーに従って削除してください。
参考資料
詳しくは、以下を参照してください。

Azure API Management と MCP のチュートリアル

![Python サンプル：Azure API Management を使用したリモート MCP サーバーのセキュリティ保護](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. 実験的

    ![MCP クライアント認可ラボ](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. VS Code 用 Azure API Management 拡張機能を使用した API のインポートと管理

    ```text
    get information from order 2
    ```

    Azure API Center でのリモート MCP サーバーの登録と検出

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## AI ゲートウェイ

Azure API Management の多くの AI 機能を紹介する優れたリポジトリ
AI ゲートウェイのワークショップ
Azure Portal を使用するワークショップが含まれており、AI 機能の評価を始めるのに最適です。
次のステップ
[前のオプションケース：](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Azure DevOps と YouTube
次のオプションケース：
ソーシャルメディアへの投稿
戻る：

## ケーススタディの概要に戻る

選択した API 操作をツールとして公開し、設定済みのポリシーを適用します。操作の選択、認可、レート制限はそれぞれ別の判断事項です。
この演習で作成したリソースが不要になったら、組織のクリーンアップおよび保持ポリシーに従って削除してください。
参考資料
詳しくは、以下を参照してください。


## 関連資料

詳しく知るには、次の資料を参照してください。

- [Azure API Management と MCP のチュートリアル](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Python サンプル：Azure API Management を使用したリモート MCP サーバーのセキュリティ保護 (実験的)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [MCP クライアント認可ラボ](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [VS Code 用 Azure API Management 拡張機能を使用した API のインポートと管理](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Azure API Center でのリモート MCP サーバーの登録と検出](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI ゲートウェイ](https://github.com/Azure-Samples/AI-Gateway) Azure API Management の多くの AI 機能を紹介する優れたリポジトリ
- [AI ゲートウェイのワークショップ](https://azure-samples.github.io/AI-Gateway/)  Azure Portal を使用するワークショップが含まれており、AI 機能の評価を始めるのに最適です。

## 次のステップ

- 前のオプションケース： [Azure DevOps と YouTube](./UpdateADOItemsFromYT.md)
- 次のオプションケース： [ソーシャルメディアへの投稿](./publora-social-publishing.md)
- 戻る： [ケーススタディの概要](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->