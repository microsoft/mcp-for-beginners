# テストとデバッグ

このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 中級。 **所要時間の目安:** セットアップ時間を除き45～90分。
**前提条件:** [Inspector](../13-mcp-inspector/README.md) とセキュリティ
で説明したステージ [学習パス](../README.md#your-learning-path).

**学習の流れ:**
[前へ：Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[次へ：デプロイ](../09-deployment/README.md).

MCPサーバーのテストを始める前に、デバッグに利用できるツールとベストプラクティスを理解しておくことが重要です。効果的にテストすることで、サーバーが期待どおりに動作することを確認でき、問題をすばやく特定して解決できます。以下のセクションでは、MCP実装を検証するための推奨アプローチを説明します。

## 概要

このレッスンでは、適切なテスト方法と、最も効果的なテストツールの選び方を扱います。

ピン留めされた [上流のゲート](../../.github/conformance/README.md) では、
両方の役割が検証されます。必須のサーバーシナリオが37件、必須のPython SDKクライアントシナリオが32件あり、ネガティブコントロールと保持されたワイヤー証跡も含まれます。
合格した
ベースラインを考慮するサーバージョブでも、既知の失敗は報告されます。クリーンな
適合性テストの合格ではありません。クライアントゲートには失敗ベースラインがなく、文書化されている
レガシーモックの例外は、7月のワイヤー証跡ではありません。

## 学習目標

このレッスンを終えると、次のことができるようになります。

- さまざまなテスト方法を説明する。
- さまざまなツールを使って、コードを効果的にテストする。


## MCPサーバーのテスト

MCPには、サーバーのテストとデバッグに役立つツールが用意されています。

- **MCP Inspector**: CLIツールとしてもビジュアルツールとしても実行できるコマンドラインツールです。
- <strong>手動テスト</strong>: curlなどのツールでWebリクエストを実行できますが、HTTPを実行できるツールであれば何でもかまいません。
- <strong>単体テスト</strong>: 好みのテストフレームワークを使って、サーバーとクライアントの両方の機能をテストできます。

### MCP Inspectorの使用

InspectorはNode.jsで構築されています。 `npx` コマンドを実行すると、
ローカルに存在しない場合はパッケージがダウンロードされることがあります。npmがダウンロードしたパッケージをキャッシュする場合もあります。

MCP [Inspector](https://github.com/modelcontextprotocol/inspector) を使うと、次のことができます。

- <strong>サーバーの機能を検出</strong>: 利用可能なリソース、ツール、プロンプトを自動的に検出する
- <strong>ツールの実行をテスト</strong>: さまざまなパラメーターを試し、応答をリアルタイムで確認する
- <strong>サーバーメタデータを表示</strong>: サーバー情報、スキーマ、構成を調べる

次の [TypeScript first server](../01-first-server/solution/typescript/README.md)
をビルドし、そのディレクトリから次のコマンドを実行します。

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

このコマンドはInspectorと、選択したローカルサーバーを起動します。表示された
リンクからWebインターフェイスを開き、最新のプロトコル世代を選択して、
接続し、サーバーのツール、リソース、プロンプトを調べます。

次の画像は、ローカルサーバーに接続する前のInspector 0.10.2を示しています。
現在のインターフェイスとは異なる場合があります。

![切断状態のNode stdioサーバーを表示する、以前のInspector。](../../../../translated_images/ja/connect.141db0b2bd05f096.webp)

このツールはCLIモードでも実行できます。その場合は `--cli` 属性を追加します。以下は、サーバー上のすべてのツールを一覧表示するCLIモードでの実行例です。

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

npmレジストリでInspector 2.18.0が見つからない場合は、
[ソースからビルドする手順](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
を参照して、CLIのみの代替方法を使用してください。

### 手動テスト

Inspectorツールを実行してサーバーの機能をテストするほか、curlなどHTTPを利用できるクライアントを実行する方法もあります。

最新のHTTPリクエストは独立しています。初期化ハンドシェイクも
プロトコルセッションIDもありません。 [基本認証を使用するTypeScriptサーバー](../11-simple-auth/code/basic/typescript/README.md)
を `http://127.0.0.1:8000/mcp`で起動し、 `MCP_TOKEN` 両方のシェルでローカルに生成した
シークレットを設定します。以下のBashの例ではcurlを使用しています。PowerShellでは、
を使用し、 `curl.exe` 対応する環境変数の構文を使ってください。

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

成功したワイヤー応答には `resultType: "complete"`が含まれます。ディスカバリーと一覧にも、
などのキャッシュメタデータが含まれます。 `ttlMs` および `cacheScope`。InspectorやSDKの
便利なメソッドでは、これらのフィールドが正規化されて除去されることがあります。ワイヤー契約を検証する場合は、生の応答を
確認してください。サポート対象外のリビジョンではエラー
`-32022`が返されます。認証情報がない場合はHTTP 401が返され、拒否されたHostとOriginでは
403が返されます。このサンプルは、単独のGETストリームを公開しません。

クラウド認証情報なしでこれらの契約を再現可能な方法で [確認するには、自動化されたJS/TSプロトコルスイート](../tests/javascript/README.md) を
使用してください。

### 単体テスト

ツールとリソースが期待どおりに動作することを確認するため、単体テストを作成しましょう。以下にテストコードの例を示します。
共有Pythonテスト要件を [インストールし、](../tests/python/README.md),
この例を `test_example.py`として保存して、同じ環境で実行します。

```sh
python -m pytest -q test_example.py
```

実行に成功すると、テストが1件報告されます。

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

上記のコードでは、次の処理を行っています。

- pytestフレームワークを利用して、関数としてテストを作成し、assert文を使用できるようにする。
- 次の `add` ツールを持つMCPサーバーを作成する。
- を使用して、 `assert` 条件が満たされていることを確認する。

さらに例を見るには、 [Python SDKのlistメソッドのテスト](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

上記のファイルを使って、自分のサーバーをテストし、機能が想定どおりに作成されていることを確認できます。

主要なSDKには同様のテストセクションがあるため、選択したランタイムに合わせて調整できます。

### 3つのツール、3つの問い

あるツールで良好な結果が出ても、別のツールが答える問いまで解決するわけではありません。

| 証拠 | 答えられる問い | 証明できないこと |
| --- | --- | --- |
| Inspector 2.18.0での呼び出しが成功 | このクライアントはこのサーバーに接続し、1回でも結果を取得できるか？ | どのプロトコルリビジョンが実行されたか、またはサーバーが不正な入力をどう処理するか |
| パッケージの復元 | ピン留めされたSDKバージョンはインストールされたか？ | コードが最新APIを使用していることや、ネゴシエーションを行うこと `2026-07-28` |
| 上流の適合性シナリオに合格 | サーバーは、指定された仕様要件を満たしているか？ | ツールが正しいことや、実行していないシナリオに合格すること |

このリポジトリでは、CIで上流の適合性ゲートをピン留めして実行しています。
[適合性ゲートのガイド](../../.github/conformance/README.md) には、正確な
パッケージバージョン、コミット、シナリオが記載されており、ジョブを必ず失敗させる意図的に壊した
サーバーも含まれています。自分のCIを構築する際のモデルとして活用してください。スイートをピン留めし、
実行したシナリオを記録し、ネガティブフィクスチャを1つ用意しましょう。

## 理解度を確認する

無効なツール引数をテストするのはなぜですか？無効な入力が成功結果と誤認されず、
エラーになることを確認できるからです。

## まとめ

対話的な探索にはInspector、ワイヤーの詳細確認には生のHTTP、
再現可能なチェックには自動テストを使用します。

## サンプル 

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../samples/csharp/README.md)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../samples/python/README.md)

## 追加リソース

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## 次のステップ

- 次へ： [デプロイ](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->