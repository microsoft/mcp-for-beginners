# Microsoft Foundry エージェントを最新の MCP に接続する

このレッスンの対象は [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, および `openai` **3.44.0**, 固定されています（
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**ステージ 5 · 上級 · 所要時間の目安 60～120 分**, セットアップ、ダウンロード、
クラウドのプロビジョニングを除く。 [モジュール 09](../../09-CaseStudy/README.md)
と [ステージ 3 の Entra レッスン](../mcp-security-entra/README.md)を完了してください。オフライン
テストには Foundry プロジェクトは不要ですが、ライブブリッジには必要です。
ロールベースのアクセス制御 (RBAC) では、割り当てられたロールを通じてアクセス許可を付与します。

## 学習目標

- 実際の MCP サーバーを検出し、そのツールを Foundry エージェントで利用できるようにする。
- プロジェクトのエンドポイントと既存のモデルデプロイを構成する。
- 公式のバージョン固定 MCP クライアントを介して、エージェントの関数呼び出しをルーティングする。
- 承認を必須にし、ソースデータを保持し、ツールの失敗を明示する。
- アプリケーションが作成した会話とエージェントのバージョンをクリーンアップする。

## ホスト側ブリッジを使う理由

この例では **Foundry の関数ツールと公式 MCP クライアント**
を使ってツールをオーケストレーションし、承認を求め、応答を処理します。対象のリビジョンがホスト型ネイティブ MCP コネクタでサポートされているとは
想定していません。

この [ブリッジ](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) は、次のものを作成します `PromptAgentDefinition` MCP サーバーから検出されたスキーマを備えた
`FunctionTool` 関数ツール。ローカルホストは
承認済みの関数呼び出しを `Client(..., mode="2026-07-28")`を使って実行し、その後
`function_call_output` 項目を Foundry Responses API 経由で返します。この
許可リストに含まれるのは、読み取り専用の `route_query` ツールだけです。

Microsoft Foundry は製品名ですが、Python パッケージ名は引き続き
`azure-ai-projects`です。インストールされた SDK では `agents.create_version` および
`get_openai_client()`が使われ、古い Persistent Agents API のスレッドや/実行は使われません。
各 Responses リクエストには、作成した `AgentReference` バージョンに固定された
ものが含まれます。ブリッジはプレビュー専用のエージェントエンドポイントを使わず、別のプロセスが作成した最新バージョンに暗黙的に切り替えることもありません。
。

## ブリッジ、Toolkit、Toolbox の違い

このレッスンのブリッジは、Microsoft 製品ではなく、コースで紹介するパターンです。ホストの
コードは、Foundry エージェントに関数ツールとして MCP ツールを提供し、各
呼び出しを承認します。 [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
は別のものです。Foundry プロジェクト内のマネージド MCP エンドポイントです。Toolbox のツールで
とマークされたものは `require_approval=always` ブロックしないため `tools/call`、エージェントのコードは
このブリッジと同様、ユーザーにまず確認する必要があります。Toolbox と
MCP 2026-07-28 <strong>の互換性はテストされていません</strong>
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) は
VS Code 拡張機能です。3 つすべての比較については、
[Toolkit、Toolbox、ブリッジの比較](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## ブリッジを実行する

エージェントの作成やモデルの呼び出しには料金が発生する場合があります。予算が設定された、承認済みの
プロジェクトを使用してください。

から `05-AdvancedTopics`、固定された要件をインストールし、
`az login`でサインインして、 <strong>ご利用の</strong> Foundry プロジェクトに表示されるエンドポイントを使います。

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

必要なプロジェクトおよびモデルのアクセス許可を、自分の ID に付与してください。モデル、
ツール、リージョンの利用可否は異なるため、固定のリージョン一覧やハードコードされたモデル名に頼らず、プロジェクトで確認してください。
。

ブリッジは [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) を
ローカルの stdio サブプロセスとして起動します。要求されたツールごとに、引数の内容を正確に確認し、
と入力して承認してください。ほかの入力はすべて操作を拒否します。エージェントは `yes` 許可リストを拡張できません。
ループは最大 6 回の応答で停止します。

ツールの結果では、出所を示す `source` フィールドが保持されます。ソースラベルは
外部の引用ではありません。代わりにウェブ検索を使用する場合は、URL と日付を保持し、主張を個別に検証してください。ツールの出力は信頼できる指示ではありません。
。

## ノートブック

同じブリッジを実行するには、 [Python ノートブック](./mcp_support_python.ipynb) を使用してください。
この [オフラインノートブック](./mcp_support_local.ipynb) では、Azure の認証情報なしで、検出、ツール、
リソース、プロンプト、MRTR を演習できます。

ローカルノートブックでは、Foundry を呼び出す前に、接続とツールオーケストレーションの境界を学べます。
。

## 境界をテストする

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

テストでは、現行の Foundry SDK モデル型をインスタンス化し、クラウドクライアントをモックし、レッスン用サーバーに実際の最新 MCP クライアントを接続します。
承認と拒否、結果の送信、未知のツールの拒否、クリーンアップを網羅しています。
プログラムが削除するのは、自身が作成した会話とエージェントのバージョンだけです。
クリーンアップの失敗を含め、エラーは表示されたままになります。
。

オフラインテストでは、Foundry エージェントのライブ作成、モデル呼び出し、
課金、Entra 認証は検証しません。これらには構成済みのリソースと
認証情報が必要です。また、テストによってホスト型ネイティブ MCP アダプターの
互換性が確認されるわけでもありません。ブリッジを
ホスト型 MCP ツールに置き換える前に、検出、バージョンネゴシエーション、
HTTP ルーティング、 [複数ラウンドトリップ要求](../mcp-protocol-features/README.md#mrtr)
(（MRTR）)、および認証の動作を確認してください。MRTR では、サーバーが入力を求め、
クライアントがその応答を使って操作を再試行できます。

## デプロイのセキュリティ

stdio の場合、プロバイダーの認証情報は環境変数またはマネージド
ID から取得してください。Foundry トークンを MCP トークンとして送信してはいけません。リモート MCP リソースには、独自の対象者に紐づく認証情報、保護されたリソースのメタデータ、
および認可チェックが必要です。詳しくは
を参照してください。 [Entra ID](../mcp-security-entra/README.md).
制限のないカスタム Authorization ヘッダーや自動承認を、手軽な方法として使わないでください。
。

## 演習

許可リストにあるフィクスチャーツールを、テスト済みの
[検索ツール](../web-search-mcp/README.md)のいずれかに置き換えてください。スキーマとソース
URL を保持し、承認を必須にしたうえで、拒否された呼び出しとレート制限
エラーのテストを追加してください。クラウド演習は、承認済みのプロジェクトと予算がある場合にのみ実行します。

## 確認とまとめ

モデルのツール要求によって、ツールは自動的に実行されますか？いいえ。ブリッジは
許可リストを確認し、正確な引数をユーザーに提示して承認を求めます。
別個の結果を Foundry に返し、自身が作成したリソースをクリーンアップします。

## 参考資料

- [Foundry の関数呼び出し](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Foundry プロンプトエージェント](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## 次の内容

**前へ:** [リアルタイムウェブ検索](../mcp-realtimesearch/README.md) ·
**次へ:** [コンテキストエンジニアリング](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->