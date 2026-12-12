# 実行可能な高度なMCPのサンプル

これらのサンプルは、 [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, および
`azure-ai-ml` **1.35.2**, 以下に示す完全なバージョン固定とともに使用します
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt)。テストでは `pytest` **9.2.0**.
複数ラウンドトリップのリクエスト (MRTR) サーバーがクライアントに入力を要求できるようにします
クライアントは応答を受け取ってから操作を再試行します。

以下の手順に従って [モジュールのセットアップ](../README.md#run-and-validate) を行い、仮想環境を作成して有効化します。
から `05-AdvancedTopics`次を実行します:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| ソース | レッスン | 外部サービス |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) および [クライアント](../../../../05-AdvancedTopics/samples/advanced_client.py) | コンテキストハンドル、ルーティング、メディア、進捗状況、リソース、プロンプト、MRTR | なし。公開されている合成フィクスチャ |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | ステートレスなStreamable HTTP、Host/Originチェック | なし。ローカルで認証なしの算術処理のみ |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | 上限付きストリームアダプターとクリーンアップ | なし。プロセス内のSDKキュー |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Sampling用のプロバイダーを直接置き換え | 構成済みのFoundryモデルデプロイ |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | レビュー済みのAzure MLジョブおよび登録済みモデルのツール | 構成済みのワークスペース、ジョブ、モデル |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | 共有MCPエビデンスを用いる、対立する2つのエージェントと判定役 | 注入されたプロバイダークライアント |
| [検索サーバー](../../../../05-AdvancedTopics/web-search-mcp/server.py) | 4つのSerpAPIツール | ライブ実行用のSerpAPIキー |
| [Foundryブリッジ](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | 最新のMCPを介した、承認済みエージェントの関数呼び出し | 構成済みのFoundryプロジェクト |

テストでは有料の/クラウドプロバイダーを境界でモックし、本番環境の
フォールバックとしては決して使用しません。ローカルテストでは、実際のAzure/Foundry、SerpAPI、または
分散ブローカーをテストしません。これらにはプロビジョニング済みのリソースと認証情報が必要です。
ローカルテストに合格しても、クラウドの認可や容量を保証するものではありません。

コンテキストサーバーのIDバインディングは起動時のOSユーザーであり、ローカルのstdioでのみ使用できます。
共有HTTPサービスとして公開しないでください。以下を使用してください:
[OAuthの例](../mcp-oauth2-demo/README.md) と
[セキュリティガイダンス](../mcp-security/README.md) 保護されたリモートリソース向けに。

基盤となるSDK APIについては、以下を参照してください:
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundryの関数呼び出し](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
および [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

次に戻って [モジュールインデックス](../README.md) レッスンとその演習を選択してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->