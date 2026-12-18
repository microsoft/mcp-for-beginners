# 実行可能な高度なMCPのサンプル

これらのサンプルは次を対象としています [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Pythonを使用します **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, および
`azure-ai-ml` **1.35.2**, 完全なバージョン固定を含む
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt)。テストでは `pytest` **9.2.0**.
複数回の往復リクエスト (MRTR) サーバーがクライアントに入力を求めると
クライアントは応答を使って操作を再試行します。

に従ってください [モジュールのセットアップ](../README.md#run-and-validate) を行い
仮想環境を有効にしてください。次の場所から `05-AdvancedTopics`、以下を実行します:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| ソース | レッスン | 外部サービス |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) および [クライアント](../../../../05-AdvancedTopics/samples/advanced_client.py) | コンテキストハンドル、ルーティング、メディア、進捗、リソース、プロンプト、MRTR | なし。公開されている合成フィクスチャ |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | ステートレスなStreamable HTTP、Host/Originのチェック | なし。算術処理のみ、ローカルで認証なし |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | 上限付きストリームアダプターとクリーンアップ | なし。プロセス内のSDKキュー |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Sampling向けのプロバイダーを直接置き換え | 構成済みのFoundryモデルデプロイ |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | レビュー済みのAzure MLジョブおよび登録済みモデルのツール | 構成済みのワークスペース、ジョブ、モデル |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | 共有MCPエビデンスを使う、対立する2つのエージェントと判定役 | 注入されたプロバイダークライアント |
| [検索サーバー](../../../../05-AdvancedTopics/web-search-mcp/server.py) | 4つのSerpAPIツール | ライブ実行用のSerpAPIキー |
| [Foundryブリッジ](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | 最新のMCPを介した、承認済みエージェントの関数呼び出し | 構成済みのFoundryプロジェクト |

テストでは有料の/クラウドプロバイダーを境界部分でモックし、本番の
フォールバックとしては決して使いません。ローカルテストではAzure/Foundry、SerpAPI、または
分散ブローカーの実環境での利用は検証しません。これらにはプロビジョニング済みのリソースと認証情報が必要です。ローカルテストに合格しても、
クラウドの認可や容量が保証されるわけではありません。

コンテキストサーバーのID紐付けには、起動したOSユーザーを使用します。これは
ローカルのstdio専用です。共有HTTPサービスとして公開しないでください。保護されたリモートリソースには、
[OAuthの例](../mcp-oauth2-demo/README.md) と
[セキュリティガイダンス](../mcp-security/README.md) を使用してください。

基盤となるSDK APIについては、次を参照してください:
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundryの関数呼び出し](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
および [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

に戻る [モジュール一覧](../README.md) レッスンと演習を選択してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->