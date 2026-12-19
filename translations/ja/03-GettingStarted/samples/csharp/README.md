# 基本的な計算機 MCP サービス

このレッスンでは [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 公式の C# SDK 2.4.1。

このサービスは、Model Context Protocol を通じて基本的な計算機操作を提供します (MCP)。MCP の実装を学ぶ初心者向けの、シンプルな例として設計されています。

詳細については、 [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## 学習内容

ホストをローカルの計算機に接続し、ツールの結果を確認します。

## 前提条件と自動テスト

次を使用します: [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (ランタイム 10.0.15)。リポジトリ全体をクローンした場合は、 [.NET のテスト手順](../../tests/dotnet/README.md) に従ってサンプルをビルドし、算術演算の単体テストと厳格な `2026-07-28` stdio スモークテストを実行してください。
次を確認してください: [最初のサーバーのレッスン](../../01-first-server/README.md).

SDK は、検出、リクエストごとのメタデータ、結果のエンベロープを処理します。スモークテストではすべてのツールを呼び出し、ゼロ除算でツールエラーが返ることを確認します。

## 機能

この計算機サービスでは、次の機能を利用できます:

1. <strong>基本的な算術演算</strong>:
   - 2つの数値の加算
   - ある数値から別の数値を減算
   - 2つの数値の乗算
   - ある数値を別の数値で除算 (ゼロ除算チェック付き)

## 構成

新しい Copilot セッションでは、次の手順に従ってください: [VS Code のレッスン](../../04-vscode/README.md)
を参照して、 **Command (stdio)** サーバーを追加します。次を使用します: `dotnet run --project` 続けて
チェックアウト内の `03-GettingStarted/samples/csharp/src/calculator.csproj`
の絶対パスを指定します。パスにスペースが含まれる場合は、引用符で囲んでください。

以下のエディター管理構成は、非推奨の Local
ハーネス用です。入力プロンプトを Copilot に転送できません。再利用する前に
[構成リファレンス](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
を確認してください。

1. **レガシー MCP サーバーを構成する**:
   - VS Code でワークスペースを開きます。
   - ワークスペースフォルダーに `.vscode/mcp.json` ファイルを作成して、MCP サーバーを構成します。構成例:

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

   - GitHub リポジトリのルートを入力するよう求められます。ルートはコマンドから取得できます。 `git rev-parse --show-toplevel`.

## サービスの使用

このサービスは、MCP プロトコルを通じて次の API エンドポイントを公開します:

- `add(numberA, numberB)`：2つの数値を加算
- `subtract(numberA, numberB)`：2番目の数値を1番目の数値から減算
- `multiply(numberA, numberB)`：2つの数値を乗算
- `divide(numberA, numberB)`：1番目の数値を2番目の数値で除算 (ゼロチェック付き)
- `is_prime(number)`：数値が素数かどうかを確認

## VS Code の Github Copilot Chat でテストする

1. MCP プロトコルを使ってサービスにリクエストしてみましょう。たとえば、次のように尋ねることができます:
   - 「5 と 3 を足して」
   - 「10 から 4 を引いて」
   - 「6 と 7 を掛けて」
   - 「8 を 2 で割って」
   - 「37854 は素数ですか？」
2. Copilot で、構成済みの計算機サーバーのツールを選択します。
   ツール呼び出しの詳細と結果を確認して、ツールが実行されたことを確かめます。


## コンテナー版

.NET SDK がインストールされ、すべての依存関係がそろっている場合は、前述の方法が適しています。ただし、ソリューションを共有したい場合や別の環境で実行したい場合は、コンテナー版を使用できます。

1. Docker を起動し、実行中であることを確認します。
1. ターミナルでフォルダーに移動します `03-GettingStarted\samples\csharp\src` 
1. 計算機サービスのローカル Docker イメージをビルドするには、次を実行します:
   ```bash
   docker build -t mcp-calculator .
   ``` 

イメージの公開は任意ですが、レジストリと適切なアクセス権が必要です。
このローカルの例では、アップロードは必要ありません。

## レガシー構成で Docker 版を使用する

以下の `servers` および `envFile` の例はエディター管理のもので、
ネイティブな Copilot 構成ではありません。新しい Copilot セッションでは、コマンドを追加します:
`docker run --rm -i mcp-calculator` 次を使用して **MCP: サーバーの追加** 代わりに使用してください。

1. 次の `.vscode/mcp.json` ファイルで、サーバー構成を以下の内容に置き換えます:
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
   この `--rm` フラグは、コンテナーの停止後に削除します。また、 `-i` は
   MCP メッセージ用に標準入力を開いたままにします。最後の引数はローカルイメージです。

## Docker 版をテストする

レガシーのエディター管理構成では、サーバーの
**Start** アクションを使って起動します。Copilot セッションでは、代わりに構成済みのコマンドを使用してください。
次に、計算機に演算を依頼し、ツールの結果を確認します。

## トラブルシューティング

サーバーが起動しない場合は、プロジェクトのパスと選択中の .NET SDK を確認してください。
コンテナーを使用する場合は、Docker が実行中で、ローカルイメージが
正常にビルドされたことを確認してください。

## 理解度を確認する

Docker コマンドで `-i`を使用するのはなぜですか？これにより、MCP の
メッセージ用に標準入力が開いたままになります。

## まとめ

ローカルの計算機は、stdio 経由で算術演算と素数判定のツールを公開します。

## 次のステップ

次に進みましょう: [最初のクライアント](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->