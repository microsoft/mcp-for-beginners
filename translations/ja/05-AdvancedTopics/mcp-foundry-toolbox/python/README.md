# Pythonサンプル：Foundry Toolboxを使用したホステッドエージェント

**任意 — クラウドが必要.** このサンプルは
[レッスン5.18](../README.md)に属しており、無料の初心者向けトラックの対象外です。

> [!WARNING]
> **Azureが必要 (有料リソース).** Azureサブスクリプション、
> ツールボックスを備えたMicrosoft Foundryプロジェクト、およびデプロイ済みモデルが必要です。これらの
> リソースは、存在している間は料金が発生する場合があります。作業が終わったら
> [クリーンアップ](#clean-up) してください。

<!-- Separate callouts. -->

> このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ホステッドエンドポイントに関する注意:** この対象は、このコースのローカルコード
とツールに適用されるもので、ホステッドFoundry Toolboxエンドポイントには適用されません。このサンプルでは、そのエンドポイントがどのMCPリビジョンに対応しているかを
保証しません。依存する前に、
[レッスン5.18](../README.md) の注意事項を確認してください。また、動作の `2026-07-28` 進捗を
で確認してください。 [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 内容

| ファイル | 用途 |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | ホステッドエージェント。 `http://localhost:8088`ツールボックスからツールを取得します。 `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | エージェントに質問を送り、承認が必要なツールを実行する前に確認を求めます。 |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | 承認チェック：標準ライブラリのみを使用しているため、簡単にテストできます。 |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | 承認チェックのオフラインテスト。Azureは不要です。 |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | 設定用テンプレートです。コピー先は `.env`。決してコミットしないでください。 `.env`. |

## 前提条件

- Python 3.13以降。
- Azureサブスクリプション、Foundryプロジェクト、デプロイ済みのチャットモデル、および
  ツールボックス。承認のデモでは、ツールボックスのツールを1つ
  `require_approval=always`に設定します。
  [ツールボックスのエンドポイントを取得](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- サインイン済みの [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  と、 `az login`プロジェクトへのアクセス権が必要です。

## セットアップ

これらのコマンドを次の `python` フォルダーから実行します：

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

編集して、 `.env` 以下を設定します：

- `FOUNDRY_PROJECT_ENDPOINT`：プロジェクトのエンドポイント、
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`：モデルのデプロイ名。
- `TOOLBOX_NAME`：ツールボックス名。エージェントはツールボックスの既定の
  バージョンに従います。
- 任意 `TOOLBOX_ENDPOINT`：バージョン付きエンドポイントに設定すると、
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) 特定の
  バージョンを固定できます。こちらが `TOOLBOX_NAME`.

## オフラインテストを実行する

これらのテストでは、Azureを使わずに承認ルールを確認します：

```bash
python -m pytest -q
```

## エージェントと呼び出し元を実行する

1. 1つ目のターミナルでホステッドエージェントを起動します：

   ```bash
   python main.py
   ```

2. 2つ目のターミナルで (同じ仮想環境を有効にした状態で)、次のような
   承認を必要とする質問をします：

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. エージェントが承認を必要とするツールを要求すると、呼び出し元はツールの
   名前と引数を表示して、 `Approve this MCP tool call? (y/N):`と尋ねます。 `n`
   (またはEnterキーを押して) 、ツールが実行されないことを確認します。呼び出し元を
   もう一度実行し、 `y` と入力すると実行されます。

入力をパイプで呼び出し元に渡す場合や、ターミナルなしで実行する場合、すべての
承認要求を確認なしで拒否します。呼び出し元は `"store": false`,
を送信しません。ホストは、保存された状態を使って、あなたの回答と要求を照合する必要があるためです。詳しくは
[承認はあなたのコードの役割](../README.md#approval-is-your-codes-job).

## クリーンアップ

1. Ctrl+Cでエージェントを停止し、 `.env`を削除して、
   を無効化して削除します。 `.venv` 不要な場合は実行してください。
2. 作成したツールボックスやその他のリソースを削除します。作業が終わったら
   [クリーンアップしてください](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->