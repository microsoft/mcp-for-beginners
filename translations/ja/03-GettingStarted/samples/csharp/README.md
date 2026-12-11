# 基本的な電卓 MCP サービス

このレッスンは [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) および公式の C# SDK 2.4.1。

このサービスは、Model Context Protocol を通じて基本的な電卓操作を提供します (MCP)。MCP の実装を学ぶ初心者向けのシンプルな例として設計されています。

詳細については、 [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## 学べること

ホストをローカルの電卓に接続し、ツールの結果を確認する。

## 前提条件と自動テスト

を使用してください [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (ランタイム 10.0.15)。リポジトリ全体をクローンしたら、 [.NET のテスト手順](../../tests/dotnet/README.md) に従ってサンプルをビルドし、算術演算の単体テストと厳密な `2026-07-28` stdio スモークテストを実行します。
を確認してください [最初のサーバーのレッスン](../../01-first-server/README.md).

SDK は、検出、リクエストごとのメタデータ、および結果のエンベロープを処理します。スモークテストではすべてのツールを呼び出し、ゼロ除算がツールエラーを返すことを検証します。

## 機能

この電卓サービスでは、次の機能を利用できます。

1. <strong>基本的な算術演算</strong>:
   - 2つの数値の加算
   - ある数値から別の数値を減算
   - 2つの数値の乗算
   - ある数値を別の数値で除算 (ゼロ除算チェック付き)

## 構成

新しい Copilot セッションでは、 [VS Code のレッスン](../../04-vscode/README.md)
に従って **Command (stdio)** サーバーを追加します。 `dotnet run --project` 次のコマンドの後に
チェックアウト内の `03-GettingStarted/samples/csharp/src/calculator.csproj`
への絶対パスを指定します。パスにスペースが含まれる場合は、パスを引用符で囲んでください。

以下のエディター管理構成は、非推奨の Local
ハーネス用です。入力プロンプトを Copilot に転送することはできません。再利用する前に、
[構成リファレンス](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
を確認してください。

1. **レガシー MCP サーバーを構成する**:
   - VS Code でワークスペースを開きます。
   - ワークスペースフォルダーに `.vscode/mcp.json` ファイルを作成し、MCP サーバーを構成します。構成例：

     ```jsonc
     {
       "inputs": [
         {
           "type": "promptString",
           "id": "repository-root",
           "description": "The absolute path to the repository root"
         }
       ],
       "servers": {
         "calculator-mcp-dotnet": {
           "type": "stdio",
           "command": "dotnet",
           "args": [
             "run",
             "--project",
             "${input:repository-root}/03-GettingStarted/samples/csharp/src/calculator.csproj"
           ]
         }
       }
     }
     ```

   - コマンドから取得できる GitHub リポジトリのルートを入力するよう求められます。 `git rev-parse --show-toplevel`.

## サービスの使用

このサービスは、MCP プロトコルを通じて次の API エンドポイントを公開します。

- `add(numberA, numberB)`：2つの数値を加算
- `subtract(numberA, numberB)`：最初の数値から2番目の数値を減算
- `multiply(numberA, numberB)`：2つの数値を乗算
- `divide(numberA, numberB)`：最初の数値を2番目の数値で除算 (ゼロチェック付き)
- `is_prime(number)`：数値が素数かどうかを確認

## VS Code の Github Copilot Chat でテストする

1. MCP プロトコルを使用してサービスにリクエストを送ってみましょう。たとえば、次のように尋ねることができます。
   - 「5 と 3 を足して」
   - 「10 から 4 を引いて」
   - 「6 と 7 を掛けて」
   - 「8 を 2 で割って」
   - 「37854 は素数ですか？」
2. Copilot で、構成済みの電卓サーバーのツールを選択します。
   ツール呼び出しの詳細と結果を確認し、ツールが実行されたことを確かめます。


## コンテナー版

前述のソリューションは、.NET SDK がインストールされ、すべての依存関係がそろっている場合に最適です。ただし、ソリューションを共有したり、別の環境で実行したりする場合は、コンテナー版を使用できます。

1. Docker を起動し、実行中であることを確認します。
1. ターミナルでフォルダーに移動します `03-GettingStarted\samples\csharp\src` 
1. 電卓サービスのローカル Docker イメージをビルドするには、次を実行します。
   ```bash
   docker build -t mcp-calculator .
   ``` 

イメージの公開は任意ですが、レジストリと適切なアクセス権が必要です。
ローカルの例ではアップロードは必要ありません。

## レガシー構成で Docker 版を使用する

以下の `servers` と `envFile` 例はエディター管理のものであり、
ネイティブな Copilot 構成ではありません。新しい Copilot セッションでは、コマンドを追加します
`docker run --rm -i mcp-calculator` 以下を使用して **MCP: Add Server** ください。

1. ファイルで、 `.vscode/mcp.json` サーバー構成を次の内容に置き換えます。
   ```json
    {
      "servers": {
        "mcp-calculator": {
          "command": "docker",
          "args": [
            "run",
            "--rm",
            "-i",
            "mcp-calculator"
          ],
          "envFile": "",
          "env": {}
        }
      }
    }
   ```
   この `--rm` フラグは停止後にコンテナーを削除し、 `-i` は
   MCP メッセージ用に標準入力を開いたままにします。最後の引数はローカルイメージです。

## Docker 版をテストする

レガシーのエディター管理構成では、サーバーをその
<strong>開始</strong> アクションで起動します。Copilot セッションでは、代わりに構成済みのコマンドを使用します。
次に、電卓に演算を依頼し、ツールの結果を確認します。

## トラブルシューティング

サーバーが起動しない場合は、プロジェクトのパスと選択されている .NET SDK を確認してください。
コンテナーを使用する場合は、Docker が実行中で、ローカルイメージが
正常にビルドされたことを確認してください。

## 理解度チェック

Docker コマンドで `-i`を使用するのはなぜですか？標準入力を開いたままにして、MCP の
メッセージを受信できるようにするためです。

## まとめ

ローカルの電卓は、stdio 経由で算術演算と素数判定のツールを公開します。

## 次のステップ

次に進みましょう： [最初のクライアント](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->