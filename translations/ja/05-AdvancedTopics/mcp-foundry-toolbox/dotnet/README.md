# .NET のサンプル：Foundry Toolbox を使用するホスト型エージェント

**任意 — クラウドが必要.** このサンプルは
[レッスン 5.18](../README.md)に属しており、無料の初心者向けトラックの対象外です。

> [!WARNING]
> **Azure が必要 (有料リソース).** Azure サブスクリプション、
> toolbox を備えた Microsoft Foundry プロジェクト、およびデプロイ済みモデルが必要です。これらの
> リソースは存在している間、料金が発生する場合があります。作業が終わったら
> [クリーンアップ](#clean-up) してください。

<!-- Separate callouts. -->

> このレッスンの対象は [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ホスト型エンドポイントに関する注意:** この対象は、このコースのローカルコード
とツールに適用されるものであり、ホスト型 Foundry Toolbox エンドポイントには適用されません。このサンプルは、そのエンドポイントがどの MCP リビジョンに対応しているかを
保証しません。依存する前に、
[レッスン 5.18](../README.md) の注意事項を確認し、 `2026-07-28` 動作を確認してください。また、
で進捗を追跡してください [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 内容

| プロジェクト | 目的 |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | 上で動作するホスト型エージェント `http://localhost:8088`。ツールは、 `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | エージェントに質問を送信し、承認が必要なツールを実行する前に確認を求めます。 |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | 承認チェックです。パッケージ依存関係がないため、簡単にテストできます。 |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | 承認チェックのオフラインスモークテストです。Azure は不要です。 |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | 設定用テンプレートです。 `.env`にコピーしてください。決してコミットしないでください。 `.env`. |

`HostedAgent` を使用します `Microsoft.Agents.AI.Foundry` および
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`。これらは
プレリリースパッケージです。

## 前提条件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Azure サブスクリプション、Foundry プロジェクト、デプロイ済みチャットモデル、および
  toolbox が必要です。承認デモでは、toolbox のツールを1つ
  `require_approval=always`に設定してください。詳細は
  [toolbox エンドポイントを取得する](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- に記載されています。 [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  でサインインし、 `az login`プロジェクトへのアクセス権があることを確認してください。

## セットアップ

次のコマンドをこの `dotnet` フォルダーから実行します：

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

を編集して、 `.env` を設定します：

- `FOUNDRY_PROJECT_ENDPOINT`：プロジェクトのエンドポイント
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`：モデルのデプロイ名
- `TOOLBOX_NAME`：toolbox の名前

いずれかが設定されていない場合、エージェントはエラーで停止します。 `AddFoundryToolboxes`
toolbox のコンシューマーエンドポイントに接続するため、このサンプルは常に
toolbox のデフォルトバージョンを使用します。新しいバージョンを使用するには、昇格させてください。詳しくは
[toolbox のバージョンを固定する](../README.md#pin-a-toolbox-version).

## オフラインテストを実行する

```bash
dotnet run --project tests
```

実行すると、各チェックの結果として `PASS` が出力され、いずれかの
チェックが失敗すると、ゼロ以外のコードで終了します。

## エージェントと呼び出し側を実行する

1. 1つ目のターミナルで、ホスト型エージェントを起動します：

   ```bash
   dotnet run --project HostedAgent
   ```

2. 2つ目のターミナルで、承認が必要なツールを使う質問をします：

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. エージェントが承認を必要とするツールを使おうとすると、呼び出し側はツール名と引数を表示し、
   確認を求めます `Approve this MCP tool call? (y/N):`。次に入力する値は `n`
   (または Enter キーを押す) とツールが実行されないことを確認します。呼び出し側をもう一度実行し、
   を入力すると `y` ツールが実行されます。

呼び出し側に入力をリダイレクトすると、確認を求めずにすべての承認リクエストを拒否します。
呼び出し側が送信することはありません `"store": false`。ホストが応答をリクエストに対応付けるには、
保存された状態が必要だからです。詳しくは
[承認はあなたのコードの役割](../README.md#approval-is-your-codes-job).

## クリーンアップ

1. Ctrl+C でエージェントを停止し、 `.env`.
2. toolbox と、作成したその他のリソースを削除します。作業が終わったら
   [クリーンアップする](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->