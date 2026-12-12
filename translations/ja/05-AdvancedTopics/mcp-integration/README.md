# エンタープライズAIサービスにMCPを統合する

このレッスンでは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Pythonを使用します **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, および
`azure-ai-ml` **1.35.2**, 固定した [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**ステージ5 · 上級 · 所要時間の目安：60～120分**, セットアップ、ダウンロード、
クラウドのプロビジョニングは除きます。このレッスンに取り組む前に [モジュール09](../../09-CaseStudy/README.md)
を完了してから、このレッスンに戻ってください。ローカルのテスト環境については、次の手順に従ってください：
[モジュールのセットアップ](../README.md#run-and-validate).
ロールベースのアクセス制御 (RBAC) では、割り当てられたロールを通じて権限を付与します。
Microsoft FoundryはAIアプリケーションの構築用サービスを提供します。Azure
Machine Learning (Azure ML) は、MLジョブとモデルを管理するためのサービスを提供します。

## 学習目標

- 構成済みのAzure OpenAI/FoundryモデルをMCPツールから呼び出す。
- 公式MCPクライアントを介して、Microsoft Foundryエージェントをツールに接続する。
- オペレーターが構成したAzure MLパイプラインを送信し、モデルのメタデータを公開する。
- クラウドの認証情報とリソースの選択を、モデルが制御する入力の外部に保つ。

## 例を選ぶ

これらのソースファイルは現行のSDKを使用しています。テストでは、モックプロバイダーと
公式MCPクライアントを使用します：

| 統合 | ソース | 境界 |
| --- | --- | --- |
| 直接モデル生成 | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | MCPツールが構成済みのResponses APIデプロイを呼び出す |
| Foundryエージェントのオーケストレーション | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | ホストが承認済みの関数呼び出しを最新のMCPに対応付ける |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | ローカルサーバーがレビュー済みのジョブと、登録済みモデルの正確なバージョンを公開する |

MCPはリクエスト、スキーマ、結果をやり取りします。モデル推論、エージェントの
会話状態、MLコンピューティングは、いずれもプロトコルの外部にあるサービスです。
ディスカバリーもツールのアノテーションも、それらの使用許可を与えるものではありません。

## モデルとエージェントの直接セットアップ

次の手順に従ってください： [プロバイダーへの直接生成](../mcp-sampling/README.md) については、
OpenAI互換エンドポイントと、 [Foundry統合](../mcp-foundry-agent-integration/README.md)
についてはプロジェクトのエンドポイントを使用してください。リソースに実際に設定されているデプロイ名を使用し、
チュートリアルに記載されたモデル名をそのまま使わないでください。エンドポイントの種類は互換性がありません。

`DefaultAzureCredential` は、認証済みの開発者IDまたは
デプロイのマネージドIDを使用します。各サービスに必要なロールのみを付与してください。
モデルサービスのベアラートークンはMCPアクセストークンではありません。これを
別のリソースに渡さないでください。

## Azure MLの構成

MLの例では、ツール引数として任意のサブスクリプション、モデル、ファイルシステムパス、
または実行可能なジョブを受け付けません。オペレーターが次の項目を設定します：

| 変数 | 値 |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | ワークスペースを含むサブスクリプション |
| `AZURE_RESOURCE_GROUP` | ワークスペースのリソースグループ |
| `AZURE_ML_WORKSPACE` | 既存のワークスペース |
| `AZURE_ML_JOB_FILE` | レビュー済みジョブへの絶対パス/パイプラインYAML |
| `AZURE_ML_MODEL_NAME` | 既存の登録済みモデル名 |
| `AZURE_ML_MODEL_VERSION` | 登録済みモデルの正確なバージョン |

次のコマンドから `05-AdvancedTopics`、固定した要件をインストールした状態で
認証済みIDを使用して実行します：

```powershell
python samples\ml_server.py
```

このstdioコマンドを起動するようにMCPホストを構成してください。 `model_metadata` は
構成済みモデルのIDとバージョンを読み取ります。 `submit_pipeline` は
`MLClient.jobs.create_or_update` によって読み込まれたジョブで `load_job`を呼び出します。ツールは
送信完了を主張するのではなく、送信されたジョブの名前、ID、ステータスを返します。
レビュー済みのYAMLでは、承認済みのコンピューティング、環境、入力を参照する必要があります。

**パイプラインの送信は副作用を伴い、料金が発生する場合があります.** 実行前にホストの
承認とAzure RBACを必須にしてください。破壊的で/冪等性のない
アノテーションはヒントであり、強制手段ではありません。このローカル
プロセスを認証なしのリモートサービスとして公開したり、結果が不確かな送信を
自動再試行したりしないでください。新しいオンラインモデルエンドポイントのデプロイは、意図的に
オペレーターの作業としており、モデルのディスカバリーに隠れた副作用ではありません。

## 検証と演習

```powershell
python -m pytest tests\test_providers.py -q
```

テストでは、現行のSDKモデル型と、有料の/クラウド操作用のモックを使用します。
ライブのFoundry生成、エージェント作成、Azure MLの
送信、モデルアクセス、デプロイはテストしません。認証情報と
プロビジョニング済みリソースを使用してテストしてください。モックの動作は、ライブ環境での権限やモデルの
可用性を証明するものではありません。

いずれかの統合を選び、ID、同意、データ保持、
コストの境界を図示してください。ライブ演習を実行する前に、プロバイダーの障害と操作の拒否をテストしてください。
返されたジョブIDを保存し、再送信せずにオペレーターがジョブを確認または
キャンセルできるようにしてください。

## 確認とまとめ

もし `submit_pipeline` がジョブIDを返した場合、トレーニングは完了していますか？いいえ。IDが
示すのは送信されたことだけで、完了ではありません。ジョブのステータスは別途確認してください。
ホストは副作用を承認する必要があり、クラウドの認証情報は
MCP認証とは別に保たれます。

## 参考資料

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Foundryの関数呼び出し](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Azure OpenAI SDKのサポート](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## 次の内容

**前へ:** [モジュール09のケーススタディ](../../09-CaseStudy/README.md) ·
**次へ:** [マルチモーダルコンテンツ](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->