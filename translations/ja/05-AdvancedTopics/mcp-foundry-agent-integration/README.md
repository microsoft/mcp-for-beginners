# 現行のMCPにMicrosoft Foundryエージェントを接続する

このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Pythonを使用し、 **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, および `openai` **3.44.0**, で固定されています
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**ステージ5 · 上級 · 推定60～120分**, セットアップ、ダウンロード、
およびクラウドのプロビジョニングを除く。次を完了してください。 [モジュール09](../../09-CaseStudy/README.md)
と [ステージ3のEntraレッスン](../mcp-security-entra/README.md)。オフライン
テストではFoundryプロジェクトは不要ですが、ライブブリッジでは必要です。
ロールベースのアクセス制御 (RBAC) は割り当てられたロールを通じて権限を付与します。

## 学習目標

- 実際のMCPサーバーを検出し、そのツールをFoundryエージェントで利用できるようにする。
- プロジェクトのエンドポイントと既存のモデルデプロイを設定する。
- 公式のバージョン固定済みMCPクライアントを通じてエージェントの関数呼び出しをルーティングする。
- 承認を必須にし、ソースデータを保持して、ツールの失敗を明示する。
- アプリケーションが作成した会話とエージェントのバージョンをクリーンアップする。

## ホスト側ブリッジを使う理由

この例では **Foundryの関数ツールと公式MCPクライアント**
を使ってツールをオーケストレーションし、承認を求め、応答を処理します。ホスト型のネイティブMCPコネクタが対象のリビジョンをサポートすると
は想定していません。

この [ブリッジ](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) は `PromptAgentDefinition` を作成し、MCPサーバーから検出したスキーマを設定します。ローカルホストは
`FunctionTool` 承認された関数呼び出しを使って実行し、
してから `Client(..., mode="2026-07-28")`をFoundry Responses API経由で送り返します。
`function_call_output` 許可リストには読み取り専用の
だけが含まれます。 `route_query` ツール

Microsoft Foundryは製品名ですが、Pythonパッケージ名は引き続き
`azure-ai-projects`です。インストールされたSDKでは `agents.create_version` と
`get_openai_client()`が使われ、スレッドや/古いPersistent Agents APIのrunは使いません。
各Responsesリクエストには、作成した `AgentReference` バージョンに固定された
が含まれます。このブリッジはプレビュー専用のエージェントエンドポイントを使わず、別のプロセスが作成した最新バージョンに暗黙的に
切り替えることもありません。

## ブリッジ、Toolkit、Toolboxの比較

このレッスンのブリッジはコースのパターンであり、Microsoftの製品ではありません。ホスト
コードはMCPツールを関数ツールとしてFoundryエージェントに提供し、各呼び出しを
承認します。 [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
は別のものです。Foundryプロジェクト内のマネージドMCPエンドポイントです。Toolboxのツールに
付いている `require_approval=always` はブロックしない `tools/call`ため、エージェントのコードは
このブリッジと同様に、引き続き事前にユーザーに確認する必要があります。Toolboxが
MCP 2026-07-28 <strong>に対応するかはテストされていません</strong>
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) は
VS Code拡張機能です。3つすべてを次で比較してください。
[Toolkit、Toolbox、ブリッジの比較](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## ブリッジを実行する

エージェントの作成やモデルの呼び出しには料金が発生する場合があります。予算が設定された、承認済みの
プロジェクトを使用してください。

から `05-AdvancedTopics`バージョン固定済みの要件をインストールし、
`az login`でサインインして、 <strong>自分の</strong> Foundryプロジェクトに表示されるエンドポイントを使用します。

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

必要なプロジェクトとモデルのアクセス許可を自分のIDに付与してください。モデル、
ツール、リージョンの利用可否は異なります。固定のリージョン一覧やハードコードされたモデル名に頼らず、プロジェクトで確認してください。
プロジェクトで確認してください。

ブリッジは [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) を
ローカルのstdioサブプロセスとして起動します。要求された各ツールについて、正確な引数と型を確認し、
と入力して `yes` 承認します。それ以外の入力はすべて操作を拒否します。エージェントは
許可リストを拡張できません。ループは最大6回の応答で停止します。

ツールの結果では、出所を示すための `source` フィールドが保持されます。ソースラベルは
外部の引用ではありません。代わりにウェブ検索を使う場合は、URLと日付を保持し、主張を個別に検証してください。ツールの出力は信頼できる指示ではありません。
ツールの出力は信頼できる指示ではありません。

## ノートブック

同じブリッジを実行するには、 [Pythonノートブック](./mcp_support_python.ipynb) を使用してください。
この [オフラインノートブック](./mcp_support_local.ipynb) では、Azureの認証情報なしで、検出、ツール、
リソース、プロンプト、MRTRを試します。

ローカルノートブックではFoundryを呼び出す前に、接続とツールオーケストレーションの境界について学べます。
Foundryを呼び出す前に学べます。

## 境界をテストする

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

テストでは、現在のFoundry SDKモデル型をインスタンス化し、クラウドクライアントをモックして、レッスン用サーバーに実際の最新MCPクライアントを接続します。
承認と拒否、結果の送信、未知のツールの拒否、クリーンアップをテストします。
プログラムは、自ら作成した会話とエージェントのバージョンのみを削除します。
クリーンアップの失敗を含め、エラーは表示されます。
エラーは表示されたままになります。

オフラインテストでは、Foundryエージェントのライブ作成、モデル呼び出し、
課金、Entra認可は検証しません。これらには構成済みのリソースと
認証情報が必要です。また、テストではホスト型ネイティブMCPアダプターとの互換性も確認できません。
ブリッジをホスト型MCPツールに置き換える前に、
その検出、バージョンネゴシエーション、HTTPルーティング、
マルチラウンドトリップリクエスト、 [マルチラウンドトリップリクエスト](../mcp-protocol-features/README.md#mrtr)
(MRTR)、および認可の動作を確認してください。MRTRでは、サーバーが入力を求めてから、クライアントがその応答を使って操作を再試行できます。
応答を使って操作を再試行する前に、サーバーが入力を求められます。

## デプロイのセキュリティ

stdioでは、プロバイダーの認証情報を環境変数またはマネージドIDから取得してください。
FoundryトークンをMCPトークンとして送信してはいけません。リモートMCPリソースには、対象者に紐付けられた独自の認証情報、保護されたリソースのメタデータ、
および認可チェックが必要です。
詳しくは [Entra ID](../mcp-security-entra/README.md).
を参照してください。制限のないカスタムAuthorizationヘッダーや自動承認を近道として使わないでください。
近道として使わないでください。

## 演習

許可リストにあるフィクスチャツールを、テスト済みの
[検索ツール](../web-search-mcp/README.md)のいずれかに置き換えます。スキーマとソース
URLを保持し、承認を必須にして、拒否された呼び出しとレート制限
エラーのテストを追加してください。クラウド演習は、承認済みのプロジェクトと予算がある場合にのみ実行してください。

## 確認とまとめ

モデルによるツールのリクエストで、ツールは自動的に実行されますか？いいえ。ブリッジは
許可リストを確認し、正確な引数をユーザーに承認してもらいます。その後、
別個の結果をFoundryに返し、作成したリソースをクリーンアップします。

## 参考資料

- [Foundryの関数呼び出し](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Foundryプロンプトエージェント](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## 次のステップ

**前へ:** [リアルタイムのウェブ検索](../mcp-realtimesearch/README.md) ·
**次へ:** [コンテキストエンジニアリング](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->