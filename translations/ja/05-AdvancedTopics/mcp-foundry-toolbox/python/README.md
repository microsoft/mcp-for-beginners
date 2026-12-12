# Pythonサンプル：Foundry Toolboxを使うホステッドエージェント

**任意 – クラウドが必要.** このサンプルは
[レッスン5.18](../README.md)に属しており、無料の初心者向けトラックの対象外です。

> [!WARNING]
> **Azureの (有料リソースが必要).** Azureサブスクリプション、
> toolboxを備えたMicrosoft Foundryプロジェクト、およびデプロイ済みモデルが必要です。これらの
> リソースが存在している間は費用がかかる場合があります。完了したら
> [クリーンアップ](#clean-up) してください。

<!-- Separate callouts. -->

> このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ホステッドエンドポイントに関する注意:** この対象仕様が適用されるのは、このコースのローカルコード
とツールであり、ホステッドFoundry Toolboxエンドポイントには適用されません。このサンプルでは、そのエンドポイントがどのMCPリビジョンを話すかは
保証しません。依存する前に、
[レッスン5.18](../README.md) で注意事項を確認し、あらゆる `2026-07-28` 動作について
進捗を記録してください。 [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 内容

| ファイル | 目的 |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | を使ったホステッドエージェント `http://localhost:8088`。ツールは、次のものを備えたtoolboxから取得します： `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | エージェントに質問を送り、承認が必要なツールを実行する前に確認を求めます。 |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | 承認チェック：標準ライブラリのみを使うため、簡単にテストできます。 |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | 承認チェックのオフラインテスト。Azureは不要です。 |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | 設定用テンプレート。これを `.env`にコピーしてください。コミットは絶対にしないでください。 `.env`. |

## 前提条件

- Python 3.13以降。
- Azureサブスクリプション、Foundryプロジェクト、デプロイ済みチャットモデル、および
  toolboxが必要です。承認デモでは、toolboxのツールを1つ
  `require_approval=always`に設定します。
  [toolboxエンドポイントの取得](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- お使いの [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  にサインイン済みで、 `az login`プロジェクトへのアクセス権があること。

## セットアップ

次のコマンドをこの `python` フォルダーから実行します：

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

を編集 `.env` し、次の値を設定します：

- `FOUNDRY_PROJECT_ENDPOINT`：プロジェクトのエンドポイント、
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`：モデルのデプロイ名。
- `TOOLBOX_NAME`：toolbox名。エージェントはtoolboxの既定の
  バージョンに従います。
- 任意 `TOOLBOX_ENDPOINT`：バージョン指定エンドポイントに設定して
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) 特定の
  バージョンに固定できます。こちらが `TOOLBOX_NAME`.

## より優先されます。

これらのテストでは、Azureを使わずに承認ルールを確認します：

```bash
python -m pytest -q
```

## エージェントと呼び出し元を実行する

1. 1つ目のターミナルでホステッドエージェントを起動します：

   ```bash
   python main.py
   ```

2. 2つ目のターミナルで (同じ仮想環境を有効にした状態で)、
   承認ツールが必要な質問をしてください：

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. エージェントが承認を必要とするツールを使おうとすると、呼び出し元はツール名と
   引数を表示して、確認を求めます `Approve this MCP tool call? (y/N):`。 `n`
   (と入力するか、Enterキーを押して) ツールが実行されないことを確認します。呼び出し元を
   もう一度実行し、 `y` と入力すると、ツールが実行されます。

呼び出し元に入力をパイプで渡すか、ターミナルなしで実行すると、すべての
承認リクエストを確認なしで拒否します。呼び出し元は `"store": false`,
を送信しません。ホストが保存された状態を使って、回答をリクエストに対応付ける必要があるためです。詳細は
[承認はあなたのコードの役割](../README.md#approval-is-your-codes-job).

## クリーンアップ

1. Ctrl+Cでエージェントを停止し、 `.env`を削除して、
   不要であれば `.venv` 仮想環境を無効化して削除してください。
2. toolboxおよび作成したその他のリソースを削除します。完了したら、
   [クリーンアップしてください。](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->