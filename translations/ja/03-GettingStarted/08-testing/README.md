# テストとデバッグ

このレッスンでは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 中級。 **所要時間の目安:** セットアップを除き45～90分。
**前提条件:** [Inspector](../13-mcp-inspector/README.md) および
学習パスで説明されている [セキュリティの段階](../README.md#your-learning-path).

**学習の流れ:**
[前へ：Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[次へ：デプロイ](../09-deployment/README.md).

MCPサーバーのテストを始める前に、デバッグに利用できるツールとベストプラクティスを理解しておくことが重要です。効果的なテストにより、サーバーが期待どおりに動作することを確認でき、問題をすばやく特定して解決できます。以下では、MCP実装を検証するための推奨方法を説明します。

## 概要

このレッスンでは、適切なテスト方法と最も効果的なテストツールの選び方を学びます。

ピン留めされた上流のゲートでは、 [上流のピン留め済みゲート](../../.github/conformance/README.md) 現在、両方の役割を対象にテストを実施しています。
必須のサーバーシナリオ37件と、Python SDKクライアントの必須シナリオ32件
を、ネガティブコントロールと保持されたワイヤー証跡とともに実行します。合格した
ベースライン対応のサーバージョブでも、既知の失敗は報告されます。これはクリーンな
適合性テストの合格を意味しません。クライアントゲートには失敗ベースラインがなく、文書化された
レガシーモックの例外は、7月のワイヤー証跡ではありません。

## 学習目標

このレッスンを終えると、次のことができるようになります。

- さまざまなテスト方法を説明する。
- さまざまなツールを使って、コードを効果的にテストする。


## MCPサーバーのテスト

MCPには、サーバーのテストとデバッグに役立つツールが用意されています。

- **MCP Inspector**: CLIツールとしてもビジュアルツールとしても実行できるコマンドラインツールです。
- <strong>手動テスト</strong>: curlなどを使ってWebリクエストを実行できますが、HTTPを実行できるツールであれば何でも使えます。
- <strong>単体テスト</strong>: お好みのテストフレームワークを使って、サーバーとクライアントの両方の機能をテストできます。

### MCP Inspectorを使う

InspectorはNode.jsで構築されています。 `npx` コマンドは、パッケージがローカルにない場合にダウンロードできます。
npmはダウンロードしたパッケージをキャッシュする場合があります。

この [MCP Inspector](https://github.com/modelcontextprotocol/inspector) を使うと、次のことができます。

- <strong>サーバー機能の検出</strong>: 利用可能なリソース、ツール、プロンプトを自動的に検出する
- <strong>ツール実行のテスト</strong>: さまざまなパラメーターを試し、応答をリアルタイムで確認する
- <strong>サーバーメタデータの表示</strong>: サーバー情報、スキーマ、構成を調べる

以下の [TypeScript first server](../01-first-server/solution/typescript/README.md)
をビルドし、そのディレクトリから次のコマンドを実行します。

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

このコマンドはInspectorと、選択したローカルサーバーを起動します。表示された
リンクを開いてWebインターフェースに移動し、最新のプロトコル世代を選択して、
接続すると、サーバーのツール、リソース、プロンプトを調べられます。

次の画像は、ローカルサーバーに接続する前のInspector 0.10.2を示しています。
現在のインターフェースは異なる場合があります。

![切断状態のNode stdioサーバーを表示する以前のInspector。](../../../../translated_images/ja/connect.141db0b2bd05f096.webp)

このツールはCLIモードでも実行できます。その場合は `--cli` 属性を追加します。サーバー上のすべてのツールを一覧表示する「CLI」モードでの実行例を示します。

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

npmレジストリでInspector 2.18.0が見つからない場合は、
[ソースからビルドする手順](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
を使って、CLIのみの代替手段を利用してください。

### 手動テスト

Inspectorツールを実行してサーバー機能をテストする以外に、curlなどのHTTPを利用できるクライアントを実行する方法もあります。

最新のHTTPリクエストはそれぞれ独立しています。初期化ハンドシェイクも
プロトコルセッションIDもありません。 [基本認証付きのTypeScriptサーバー](../11-simple-auth/code/basic/typescript/README.md)
を `http://127.0.0.1:8000/mcp`起動し、 `MCP_TOKEN` 両方のシェルでローカル生成した
シークレットを設定します。次のBashの例ではcurlを使います。PowerShellでは、
代わりに `curl.exe` と、それに対応する環境変数の構文を使用してください。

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

ワイヤー上で成功した結果には `resultType: "complete"`が含まれます。検出結果と一覧にも、
などのキャッシュメタデータが含まれ、 `ttlMs` および `cacheScope`のような情報もあります。InspectorやSDKの
便利なメソッドでは、これらのフィールドが正規化されて取り除かれることがあります。ワイヤー上の契約を検証する場合は、生の応答を
確認してください。サポートされていないリビジョンはエラー
`-32022`を返します。認証情報がない場合はHTTP 401、拒否されたHostやOriginは
403を返します。このサンプルでは、独立したGETストリームは公開していません。

以下を使って [自動化されたJS/TSプロトコルスイート](../tests/javascript/README.md) 、
クラウド認証情報なしで、これらの契約を再現可能な形で確認します。

### 単体テスト

ツールやリソースが期待どおりに動作することを確認するため、単体テストを作成します。テストコードの例を示します。
共有の [Pythonテスト要件](../tests/python/README.md),
をインストールし、この例を `test_example.py`として保存して、同じ環境で実行します。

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

上記のコードは次の処理を行います。

- pytestフレームワークを活用します。これにより、関数としてテストを作成し、assert文を使用できます。
- MCPサーバーを作成し、 `add` ツールを追加します。
- を使用して `assert` 文で、特定の条件が満たされていることを確認します。

その他の例については、 [Python SDKのリストメソッドのテスト](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

上記のファイルを使って独自のサーバーをテストし、機能が想定どおりに作成されることを確認できます。

主要なSDKには同様のテストセクションがあるため、選択したランタイムに合わせて調整できます。

### 3つのツール、3つの問い

あるツールで結果が成功しても、別のツールに関する問いの答えにはなりません。

| 証拠 | 答えられる問い | 証明できないこと |
| --- | --- | --- |
| Inspector 2.18.0での呼び出し成功 | このクライアントはこのサーバーに接続し、1回でも結果を取得できるか？ | どのプロトコルリビジョンが実行されたか、またはサーバーが不正な入力をどう処理するか |
| パッケージの復元 | ピン留めされたSDKのバージョンがインストールされたか？ | コードが最新のAPIを使用していること、またはネゴシエーションが行われること `2026-07-28` |
| 上流の適合性シナリオに合格 | サーバーは、指定された仕様要件を満たしているか？ | ツールが正しいこと、または実行していないシナリオにも合格すること |

このリポジトリでは、CIでピン留めされた上流の適合性ゲートを実行します。
[適合性ゲートのガイド](../../.github/conformance/README.md) には、正確な
パッケージバージョン、コミット、シナリオが記載され、ジョブを必ず失敗させる意図的に壊した
サーバーも含まれています。これを独自のCIの手本として、スイートをピン留めし、
実行したシナリオを記録し、ネガティブフィクスチャを1つ保持してください。

## 理解度を確認する

無効なツール引数をテストするのはなぜですか？無効な入力が成功結果と誤認されず、
エラーを生成することを確認できるためです。

## まとめ

対話的な探索にはInspector、ワイヤーの詳細確認には生のHTTP、
繰り返し可能なチェックには自動テストを使用します。

## サンプル 

- [Java計算機](../samples/java/calculator/README.md)
- [.NET計算機](../samples/csharp/README.md)
- [JavaScript計算機](../samples/javascript/README.md)
- [TypeScript計算機](../samples/typescript/README.md)
- [Python計算機](../samples/python/README.md)

## その他のリソース

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## 次のステップ

- 次へ： [デプロイ](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->