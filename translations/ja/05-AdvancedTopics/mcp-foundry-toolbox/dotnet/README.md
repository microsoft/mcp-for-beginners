# .NET サンプル：Foundry Toolbox を使うホステッドエージェント

**任意 — クラウドが必要.** このサンプルは次に含まれています
[レッスン5.18](../README.md)無料の初級者向けトラックの対象外です。

> [!WARNING]
> **Azure が必要 (有料リソース).** 必要なのは、Azure サブスクリプション、
> ツールボックスを備えた Microsoft Foundry プロジェクト、およびデプロイ済みのモデルです。これらの
> リソースは存在している間、料金が発生する可能性があります。完了したら
> [クリーンアップ](#clean-up) してください。

<!-- Separate callouts. -->

> このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ホステッドエンドポイントに関する注意:** この対象バージョンは、このコースのローカルコード
およびツールに適用されるものであり、ホステッド Foundry Toolbox エンドポイントには適用されません。このサンプルでは、そのエンドポイントがどの
MCPリビジョンを使用しているかは保証しません。利用する前に
[レッスン5.18](../README.md) 何らかの `2026-07-28` の動作を前提にし、
で進捗を追跡してください。 [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ここにあるもの

| プロジェクト | 目的 |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | 上で動作するホステッドエージェント `http://localhost:8088`。ツールは、次のツールボックスから取得します `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | エージェントに質問を送り、承認が必要なツールが実行される前に確認を求めます。 |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | 承認チェックです。パッケージ依存関係がないため、簡単にテストできます。 |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | 承認チェックのオフラインスモークテストです。Azure は不要です。 |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | 設定用のテンプレートです。これを `.env`にコピーしてください。絶対にコミットしないでください `.env`. |

`HostedAgent` を使用し、 `Microsoft.Agents.AI.Foundry` および
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`を使用します。これらは
プレリリースパッケージです。

## 前提条件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Azure サブスクリプション、Foundry プロジェクト、デプロイ済みのチャットモデル、および
  ツールボックス。承認デモでは、ツールボックスのツールを1つ
  `require_approval=always`に設定してください。詳細は
  [ツールボックスのエンドポイントを取得する](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- 次の条件を満たす [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  でサインインし、 `az login`プロジェクトへのアクセス権があること。

## セットアップ

次のコマンドをこの `dotnet` フォルダーから実行します：

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

編集して `.env` 次の値を設定します：

- `FOUNDRY_PROJECT_ENDPOINT`：プロジェクトのエンドポイント
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`：モデルのデプロイ名
- `TOOLBOX_NAME`：ツールボックス名

これらのいずれかが設定されていない場合、エージェントはエラーで停止します。 `AddFoundryToolboxes`
はツールボックスのコンシューマーエンドポイントに接続するため、このサンプルでは常に
ツールボックスの既定バージョンを使用します。新しいバージョンを使用するには、昇格させてください。詳細は
[ツールボックスのバージョンを固定する](../README.md#pin-a-toolbox-version).

## オフラインテストを実行する

```bash
dotnet run --project tests
```

実行時には `PASS` が各チェックについて出力され、いずれかの
チェックが失敗すると、ゼロ以外のコードで終了します。

## エージェントと呼び出し側を実行する

1. まず、1つ目のターミナルでホステッドエージェントを起動します：

   ```bash
   dotnet run --project HostedAgent
   ```

2. 2つ目のターミナルで、承認が必要なツールを使う質問をします：

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. エージェントが承認を必要とするツールを使おうとすると、呼び出し側はツールの
   名前と引数を表示し、 `Approve this MCP tool call? (y/N):`と入力するか `n`
   (Enter キーを押して) ツールが実行されないことを確認します。呼び出し側を
   もう一度実行して `y` 実行を許可します。

呼び出し側に入力をリダイレクトすると、承認要求はすべて確認なしで拒否されます。
呼び出し側は `"store": false`を送信しません。ホストが回答を要求と照合するために
保存された状態を必要とするためです。詳細は
[承認処理はあなたのコードの役割です](../README.md#approval-is-your-codes-job).

## クリーンアップ

1. エージェントを Ctrl+C で停止し、 `.env`.
2. 作成したツールボックスやその他のリソースを削除します。最後に、次の手順に従ってください：
   [クリーンアップ](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->