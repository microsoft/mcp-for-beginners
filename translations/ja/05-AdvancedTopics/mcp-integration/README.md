# MCPをエンタープライズAIサービスと統合する

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Pythonを使用 **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, および
`azure-ai-ml` **1.35.2**, 固定された [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**ステージ5・上級・所要時間の目安：60～120分**, セットアップ、ダウンロード、
クラウドのプロビジョニングを除く。 [モジュール09](../../09-CaseStudy/README.md)
を完了してから、このレッスンに戻ってください。ローカルのテスト環境については、
[モジュールのセットアップ](../README.md#run-and-validate).
ロールベースのアクセス制御 (（RBAC）) では、割り当てられたロールを通じて権限を付与します。
Microsoft Foundryは、AIアプリケーションを構築するためのサービスを提供します。Azure
Machine Learning (（Azure ML）) は、MLジョブとモデルを管理するためのサービスを提供します。

## 学習目標

- 構成済みのAzure OpenAI/FoundryモデルをMCPツールから呼び出す。
- 公式MCPクライアントを通じて、Microsoft Foundryエージェントをツールに接続する。
- オペレーターが構成したAzure MLパイプラインを送信し、モデルのメタデータを公開する。
- クラウドの認証情報とリソースの選択を、モデルが制御する入力の外部に保つ。

## 例を選ぶ

これらのソースファイルは、現在のSDKを使用しています。テストではモックプロバイダーと
公式MCPクライアントを使用します。

| 統合 | ソース | 境界 |
| --- | --- | --- |
| モデルの直接生成 | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | MCPツールが、構成済みのResponses APIデプロイメントを呼び出す |
| Foundryエージェントのオーケストレーション | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | ホストが、承認済みの関数呼び出しを最新のMCPに割り当てる |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | ローカルサーバーが、レビュー済みのジョブと正確な登録済みモデルのバージョンを公開する |

MCPはリクエスト、スキーマ、結果を転送します。モデルの推論、エージェントの
会話状態、MLのコンピューティングは、プロトコル外のサービスにとどまります。
検出もツールの注釈も、それらを使用する許可を与えるものではありません。

## モデルとエージェントの直接セットアップ

「 [プロバイダーを直接指定した生成](../mcp-sampling/README.md) 」の手順に従って、
OpenAI互換エンドポイントと [Foundry統合](../mcp-foundry-agent-integration/README.md)
をプロジェクトのエンドポイントに使用してください。リソースに実際に設定されているデプロイメント名を使い、
チュートリアルに載っているモデル名をそのまま使わないでください。エンドポイントの種類は互換ではありません。

`DefaultAzureCredential` は、認証済みの開発者IDまたは
デプロイメントのマネージドIDを使用します。各サービスに必要なロールのみを付与してください。
モデルサービスのベアラートークンはMCPアクセストークンではありません。これを
別のリソースに渡さないでください。

## Azure MLの構成

MLの例では、ツール引数に任意のサブスクリプション、モデル、ファイルシステムパス、
または実行可能なジョブを指定できません。オペレーターが次の項目を設定します。

| 変数 | 値 |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | ワークスペースを含むサブスクリプション |
| `AZURE_RESOURCE_GROUP` | ワークスペースのリソースグループ |
| `AZURE_ML_WORKSPACE` | 既存のワークスペース |
| `AZURE_ML_JOB_FILE` | レビュー済みジョブへの絶対パス/パイプラインYAML |
| `AZURE_ML_MODEL_NAME` | 既存の登録済みモデル名 |
| `AZURE_ML_MODEL_VERSION` | 登録済みモデルの正確なバージョン |

以下から `05-AdvancedTopics`、固定された要件をインストールし、
認証済みのIDを用意したうえで実行します。

```powershell
python samples\ml_server.py
```

そのstdioコマンドを起動するようにMCPホストを構成します。 `model_metadata` は
構成済みモデルのIDとバージョンを読み取ります。 `submit_pipeline` は
`MLClient.jobs.create_or_update` から読み込まれたジョブを使って `load_job`を呼び出します。ツールは
完了したと断言するのではなく、送信したジョブの名前、ID、ステータスを返します。
レビュー済みのYAMLでは、認証済みのコンピューティング、環境、入力を参照する必要があります。

**パイプラインの送信は副作用を伴い、料金が発生することがあります。.** 実行前にホストでの
承認とAzure RBACを必須にしてください。破壊的で/冪等でない
注釈はヒントであり、強制機構ではありません。このローカル
プロセスを認証なしのリモートサービスとして公開したり、結果が不明な送信を
自動的に再試行したりしないでください。新しいオンラインモデルエンドポイントのデプロイは、意図的に
オペレーターの作業とし、モデルの検出に隠れた副作用として含めていません。

## 検証と演習

```powershell
python -m pytest tests\test_providers.py -q
```

テストでは、現在のSDKのモデル型と、有料の/クラウド操作のモックを使用します。
ライブのFoundry生成、エージェント作成、Azure MLへの
送信、モデルアクセス、デプロイはテストしません。これらは認証情報と
プロビジョニング済みのリソースを使ってテストしてください。モックの動作は、実際の権限やモデルの
可用性を証明するものではありません。

いずれかの統合を選び、ID、同意、データ保持、
コストの境界を図示してください。ライブ演習の前に、プロバイダーの障害と操作の拒否をテストします。
返されたジョブIDを保存しておけば、再送信せずにオペレーターがジョブを確認または
キャンセルできます。

## 確認とまとめ

もし `submit_pipeline` がジョブIDを返した場合、トレーニングは完了していますか？いいえ。IDは
送信を確認するものであり、完了を示すものではありません。ジョブのステータスは別途確認してください。
ホストは副作用を承認する必要があり、クラウドの認証情報は
MCPの認可とは別のままです。

## 参考資料

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Foundryの関数呼び出し](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Azure OpenAI SDKのサポート](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## 次のステップ

**前へ:** [モジュール09のケーススタディ](../../09-CaseStudy/README.md) ·
**次へ:** [マルチモーダルコンテンツ](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->