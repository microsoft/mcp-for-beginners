# ケーススタディ：API ManagementでREST APIをMCPサーバーとして公開する

このレッスンでは、次を対象とします [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 中級。 **所要時間:** 20～40分（アカウント設定および
クラウドのプロビジョニングを除く）。まず [ドキュメントのケース](./docs-mcp/README.md)
を完了し、最初に [セキュリティ](../02-Security/README.md) を確認してください。以下の無料演習
には例のシナリオのみが必要です。ポータルを使ったオプションの手順
には、Azureサブスクリプション、API Managementインスタンス、インポート済みのREST
API、VS Code、およびCopilotへのアクセスが必要です。Azureリソースには料金が発生する場合があります。

APIエンドポイントは、操作を実行するためのアドレスです。ゲートウェイは
APIの前段に配置され、リクエストに設定済みのルールを適用します。JSON Web Token（ (JWT) ）には、認可に使用する
クレームを含めることができます。レート制限は、一定時間内のリクエスト数に上限を設けます。

## 学習目標

- ゲートウェイを通じて、API操作がMCPツールになる仕組みを説明する。
- 読み取り専用の操作を選び、そのアクセス要件とレート制限の必要性を特定する。

Azure API Managementは、APIの前段にゲートウェイを配置します。
構成によって、資格情報の確認、リクエストレートの制限、
バックエンドエンドポイントへのリクエストのルーティングが可能です。また、次の機能も備えています。
[AIゲートウェイ機能](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## MCPとAzure API Managementを組み合わせる理由

MCPツールでは、既存のAPI操作を使用できます。API Managementは、選択した
操作をMCPサーバー経由で公開し、設定したゲートウェイポリシーを適用します。

## 概要

このケースでは、選択したAPI操作をMCPツールとして公開する方法を見ていきます。

オプションのポータルでの手順は、次の
[API Managementの手順](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
に沿って進めます。デプロイ環境で対象のリビジョンがサポートされているかどうかは、別途テストする必要があります。
Streamable HTTPエンドポイントがMCP 2026-07-28をサポートしていることを確認するには、
厳密な最新SDKクライアント
を使用して送信し `server/discover`、確認し `supportedVersions`、テストしてください
`tools/list` 。さらに、読み取り専用の `tools/call`操作もテストします。
[ドキュメントのクライアント](./docs-mcp/solution/python/README.md) で確認できるのは、
検出の範囲です。APIMのデプロイ環境では、独自の認証設定も必要です。

## 主な機能

- ツールとして公開する操作を選択する。
- レート制限などのポリシーを、選択した操作に設定する。

## デプロイせずに練習する

次の操作を持つAPIがあるとします。 `GET /orders/{id}` および `DELETE /orders/{id}`。最初のツールには、
読み取り専用の `GET` 操作を選びます。必要な注文ID、
呼び出し元に必要な権限、および注文が
見つからない場合の動作を書き留めます。レート制限は処理能力を保護しますが、アクセスを認可するものではありません。明示的な業務上の必要性と承認なしに、
削除操作を公開しないでください。

## オプション：APIをインポートする

API ManagementインスタンスにAPIが含まれていない場合は、次の手順に従ってください。
[バックエンドAPIをインポートして公開する](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## オプション：APIをMCPサーバーとして公開する

APIエンドポイントを公開するには、次の手順に従います。

1. Azure Portalに移動し、次のアドレスを開きます <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
API Managementインスタンスに移動します。

1. 左側のメニューで「API」を選択し、 > 「MCP Servers」から > 「+ Create new MCP Server」を選択します。

1. 「API」で、MCPサーバーとして公開するREST APIを選択します。

1. ツールとして公開するAPI操作を1つ以上選択します。すべての操作を選択することも、特定の操作だけを選択することもできます。

    ![公開するメソッドを選択](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. 「 **Create**.

1. 」を選択します。 **「** 」と **「**, 」がメニューに表示されます。

    ![メインペインにMCPサーバーが表示されます](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    MCPサーバーが作成され、API操作がツールとして公開されます。MCPサーバーは「MCP Servers」ペインに一覧表示されます。「URL」列には、テスト時やクライアントアプリケーション内で呼び出すMCPサーバーのエンドポイントが表示されます。

## オプション：ポリシーを構成する

ポリシーは、リクエストに適用されるXMLルールです。次の例では、
クライアントIPアドレスによる呼び出し制限を設定します。レート制限は認証や認可の代わりにはなりません。

MCPサーバーのレート制限ポリシーは、次の手順で設定できます。

1. ポータルの「APIs」で、 **「MCP Servers」を選択します。**.

1. 作成したMCPサーバーを選択します。

1. 左側のメニューの「MCP」で、 **「Policies」を選択します。**.

1. ポリシーエディターで、MCPサーバーのツールに適用するポリシーを追加または編集します。ポリシーはXML形式で定義します。たとえば、MCPサーバーのツールへの呼び出しを制限するポリシーを追加できます (この例では、クライアントIPアドレスごとに30秒間で5回)に制限するXMLは次のとおりです。

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    ポリシーエディターの画面を次に示します。

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## 試してみる

MCPサーバーが意図したとおりに動作することを確認しましょう。

> [!NOTE]
> Azure API Managementは現在、このサーバーをStreamable
> HTTP `/mcp` エンドポイント経由で公開します。従来のHTTP+SSE `/sse` トランスポートは非推奨であり、
> レガシークライアントでのみ使用してください。

VS CodeとGitHub Copilotがホストアプリケーションとなり、構成済みのサーバーごとにMCPクライアントを作成します。ネイティブ設定には、
「 **MCP: Add Server** 」を使用し、
サーバーを **Copilot Global** 、または選択肢として表示される場合はワークスペースルートの `.mcp.json`.
に保存します。これらのネイティブ保存先では、次の `mcpServers` スキーマが使用されます。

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

新しいCopilot設定では、 `.vscode/mcp.json` を使用しないでください。このエディター管理ファイルは、
非推奨のLocalハーネス用の `servers` スキーマを使用します。最新の保存先と互換性の詳細については、次を参照してください。
[VS CodeのMCP構成ガイド](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
。

APIM製品でサブスクリプションキーが必要な場合は、
**Ocp-Apim-Subscription-Key**. を構成してください。このAPIM固有のアクセス方式は、
OAuthベアラートークンではありません。キーの前に `Bearer` プレフィックスを付けずに指定し、
共有構成ファイルには保存しないでください。ネイティブ構成では、
環境変数を参照できます。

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

Copilotホストから利用できる環境に `APIM_KEY` を設定します。OAuthで保護されたMCPデプロイ環境については、次の
に従ってください。
[APIMのMCPセキュリティガイダンス](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
および [現在のMCP認可仕様](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
サブスクリプションキーは、ユーザー認可の代わりにはなりません。

リンク先のAPIMのスクリーンショットは、以前のエディター管理方式の設定を示しているため、
現在のCopilotのUIとは異なる場合があります。このレッスンでは、VS CodeのUIでの手順とリモートエンドポイントは
テストしていません。

### Agentモードを使用する

ネイティブのCopilot保存先からサーバーを追加したら、Agentモードを開き、
そのツールが一覧表示されるか確認します。現在のUIは、リンク先の
以前の設定手順を示すスクリーンショットとは異なる場合があります。

次のようにツールアイコンが表示され、サーバーから公開されたツールが一覧表示されます。

![サーバーのツール](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. ツールアイコンをクリックすると、次のようにツールの一覧が表示されます。

    ![ツール](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. チャットにプロンプトを入力してツールを呼び出します。たとえば、注文情報を取得するツールを選択した場合は、エージェントに注文について質問できます。プロンプトの例を次に示します。

    ```text
    get information from order 2
    ```

    ツールアイコンが表示され、ツールの呼び出しを続行するか尋ねられます。続行を選択してツールを実行すると、次のような出力が表示されます。

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## 確認とトラブルシューティング

読み取り専用の注文ツールでは、呼び出し元に読み取り権限がある注文について、
応答が返されるか、注文が存在しない場合は明示的なエラーが返されることを想定してください。正確な応答は
バックエンドによって異なります。例で使われている注文IDが必ず存在するとは限りません。
VS Codeにサーバーが表示されない場合は、URLと構成を次のガイドと照らし合わせて確認してください。
[VS CodeのMCP構成ガイド](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
リクエストが拒否された場合は、APIMのサブスクリプションと認可ポリシーを確認してください。キーをソース管理対象のファイルに貼り付けてはいけません。
検出に失敗する場合は、HTTPエンドポイントが最新のものだと決めつけず、
デプロイ済みゲートウェイがサポートするプロトコルバージョンを
確認してください。

## まとめ

ゲートウェイは選択したAPI操作をツールとして公開し、構成済みの
ポリシーを適用します。操作の選択、認可、レート制限はそれぞれ別の判断です。
この演習で作成したリソースが不要になったら、
組織のクリーンアップおよび保持ポリシーに従って削除してください。


## 参考資料

詳しくは、次の資料をご覧ください。

- [Azure API ManagementとMCPのチュートリアル](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Pythonサンプル：Azure API Managementを使用してリモートMCPサーバーを保護する (（実験的）)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [MCPクライアント認可のラボ](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [VS Code用Azure API Management拡張機能を使用してAPIをインポートおよび管理する](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Azure API CenterでリモートMCPサーバーを登録および検出する](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI Gateway](https://github.com/Azure-Samples/AI-Gateway) Azure API ManagementのさまざまなAI機能を紹介する優れたリポジトリ
- [AI Gatewayワークショップ](https://azure-samples.github.io/AI-Gateway/)  Azure Portalを使用するワークショップが含まれており、AI機能の評価を始めるのに最適です。

## 次のステップ

- 前のオプションのケース： [Azure DevOpsとYouTube](./UpdateADOItemsFromYT.md)
- 次のオプションのケース： [ソーシャルメディアへの投稿](./publora-social-publishing.md)
- 戻る： [ケーススタディの概要](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->