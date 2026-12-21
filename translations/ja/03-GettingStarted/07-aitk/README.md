# Visual Studio Code 用 Microsoft Foundry Toolkit でサーバーを利用する

このレッスンの対象は [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 初級。任意。 **所要時間の目安:** 45～90 分（
セットアップ時間を除く）。 **前提条件:** [最初のサーバー](../01-first-server/README.md).

**任意の学習パス:** から [最初のサーバー](../01-first-server/README.md);
に進んでから、 [学習パス](../README.md#your-learning-path).

AI エージェントを構築する際に重要なのは、賢い応答を生成することだけではありません。エージェントが行動を起こせるようにすることも重要です。そこで登場するのが Model Context Protocol（ (MCP) ）です。MCP を使うと、エージェントは一貫した方法で外部のツールやサービスに簡単にアクセスできます。エージェントを、実際に <em>活用</em> できるツールボックスに接続するようなものだと考えてください。
これはあくまで比喩であり、Microsoft Foundry Toolbox 製品のことではありません。詳しくは「
[Toolkit と Toolbox と bridge の違い](#toolkit-vs-toolbox-vs-bridge).

エージェントを calculator MCP サーバーに接続するとします。すると、「47 × 89 は？」のようなプロンプトを受け取るだけで、エージェントが計算できるようになります。ロジックをハードコードしたり、カスタム API を構築したりする必要はありません。

## 概要

このレッスンでは、
[Visual Studio Code 用 Microsoft Foundry Toolkit](https://aka.ms/AIToolkit),
を使って calculator MCP サーバーをエージェントに接続し、自然言語で計算できるようにする方法を説明します。

Microsoft Foundry Toolkit を使うと、ローカルおよびクラウドでホストされるモデルを使った生成
AI アプリケーションの開発とテストを効率化できます。

<em>注</em>: Toolkit が現在サポートしている MCP テンプレートは、Python と TypeScript です。

## Toolkit と Toolbox と bridge の違い

似た名前の 3 つの用語は、それぞれ意味が異なります
([用語集](../../00-Introduction/glossary.md#foundry-toolkit)).

| 名称 | 内容 | 使用する場面 | 詳細 |
| --- | --- | --- | --- |
| **Foundry Toolkit** | このレッスンで使う VS Code 拡張機能 | エディターでエージェントと MCP サーバーを開発する場合 | [Toolkit の概要](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Foundry プロジェクト内で、MCP サーバー、OpenAPI、A2A、Web 検索などの多数のツールに対応するマネージド MCP エンドポイント | 複数のエージェントで、ガバナンスが適用された 1 つのエンドポイントを共有する場合。Azure が必要 (有料リソース) | [Toolbox の概要](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | このコースで使うパターン。ホストコードが MCP ツールを関数ツールとして Foundry エージェントに提供する | 各呼び出しを自分のコードで承認して実行したい場合 | [レッスン 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) および [関数呼び出し](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit では、Toolbox のひな形コードを生成できます。Toolbox のツールに
`require_approval=always` doesn't block `tools/call`と指定されている場合、エージェントのコードで
[先にユーザーに確認する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **プロトコルに関する注記:** Toolbox と MCP 2026-07-28 の互換性は
> テストされていません。このコースでは互換性について何も主張しません。状況は
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 学習目標

このレッスンを終えると、次のことができるようになります。

- Microsoft Foundry Toolkit を使って MCP サーバーを利用する。
- エージェント構成を設定し、MCP サーバーが提供するツールを検出して利用できるようにする。
- 自然言語で MCP ツールを利用する。

## 進め方

全体的な流れは次のとおりです。

- エージェントを作成し、システムプロンプトを定義する。
- 計算ツールを備えた MCP サーバーを作成する。
- Agent Builder を MCP サーバーに接続する。
- 自然言語でエージェントのツール呼び出しをテストする。

流れが分かったところで、MCP を通じて外部ツールを利用するように AI エージェントを構成し、その機能を強化しましょう。!

## 前提条件

- [Visual Studio Code](https://code.visualstudio.com/)
- [Visual Studio Code 用 Microsoft Foundry Toolkit](https://aka.ms/AIToolkit)
- Python 3.13.17 と、モデルがデプロイされた Microsoft Foundry プロジェクト。
  モデルのリクエストには料金が発生する場合があります。

## 演習：サーバーを利用する

この演習では、Visual Studio Code 内で
Microsoft Foundry Toolkit を使って MCP サーバーのツールを備えた AI エージェントを構築、実行し、機能を拡張します。

### -0- 事前準備：Microsoft Foundry GPT-5.1 のデプロイを追加する

Microsoft Foundry リソースを作成し、 **GPT-5.1**, をデプロイして、そのデプロイを
に **My Models**. デプロイを選ぶ際は、
[モデルの廃止スケジュール](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
を確認してください。

1. を開きます **Microsoft Foundry Toolkit** を **アクティビティ バー**.
1. の <strong>カタログ</strong> セクションで、 <strong>モデル</strong> を選択して **モデル カタログ**. を選択すると、 <strong>モデル</strong> が新しいエディター タブで **モデル カタログ** を開きます。
1. Microsoft Foundry プロジェクトに接続し、 **GPT-5.1** のデプロイを選択します。
1. をクリックします **+ 追加** をクリックして、デプロイを **My Models** の一覧に追加します。
1. アクティビティ バー <strong>の</strong>, 一覧にデプロイが表示されていることを確認します。

### -1- エージェントを作成する

の **Agent (Prompt) Builder** を使うと、独自の AI エージェントを作成し、カスタマイズできます。このセクションでは、新しいエージェントを作成し、会話を動かすモデルを割り当てます。

1. を開きます **Microsoft Foundry Toolkit** を **アクティビティ バー**.
1. の <strong>ツール</strong> セクションで、 **Agent (Prompt) Builder**. を選択すると、 **Agent (Prompt) Builder** が新しいエディター タブで **Agent (Prompt) Builder** を開きます。
1. ボタンをクリックします **+ 新しいエージェント** 拡張機能によって、 **コマンド パレット**.
1. 名前として **Calculator Agent** と入力し、 **Enter**.
1. Agent **Prompt (Builder) で、**, GPT-5.1 **Foundry デプロイ** を選択します。

### -2- エージェントのシステム プロンプトを作成する

エージェントのひな形を作成したら、次はその性格と目的を定義します。このセクションでは、 **システム プロンプトの生成** 機能を使って、エージェントに期待する動作（ここでは計算エージェント）を説明し、モデルにシステム プロンプトを作成させます。

1. プロンプト **セクションで、** システム プロンプトの生成 **ボタンをクリックします。このボタンをクリックすると、AI を活用してエージェントのシステム プロンプトを生成するプロンプト ビルダーが開きます。** の
1. プロンプトを生成 **ウィンドウで、次の内容を入力します。** ボタンをクリックします `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. 生成 **をクリックすると、システム プロンプトの生成中であることを示す通知が右下に表示されます。生成が完了すると、プロンプトが** システム プロンプト **フィールドに表示されます。** の **Agent (Prompt) Builder**.
1. を確認し、 **システム プロンプト** 必要に応じて修正します。

### -3- MCP サーバーを作成する

エージェントの動作と応答を導くシステム プロンプトを定義したので、次は実用的な機能を追加します。このセクションでは、加算、減算、乗算、除算を実行するツールを備えた calculator MCP サーバーを作成します。このサーバーにより、自然言語のプロンプトに応じてエージェントがリアルタイムで計算できるようになります。

![Visual Studio Code 用 Microsoft Foundry Toolkit の Calculator Agent インターフェイス下部のスクリーンショット。](../../../../translated_images/ja/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit には、MCP サーバーを作成するためのテンプレートが含まれています。ここでは
calculator MCP サーバーに Python テンプレートを使用します。

このローカル演習では、サーバーをループバックにバインドしたままにしてください。機密
データをプロンプトに含めたり、資格情報を共有したりしないでください。モデル プロバイダーはプロンプトを受け取ります。

<em>注</em>: Toolkit が現在サポートしている MCP テンプレートは、Python と TypeScript です。

1. の <strong>ツール</strong> セクションで、 **Agent (Prompt) Builder**, をクリックします **+ MCP サーバー** 拡張機能によって、 **コマンド パレット**.
1. サーバーの追加 **+ を選択します**.
1. 新しい MCP サーバーの作成 <strong>を選択します</strong>.
1. python-weather **をテンプレートとして選択します。** を選択します
1. 既定のフォルダー **を選択して、MCP サーバーのテンプレートを保存します。** サーバー名として次を入力します。
1. Calculator **新しい Visual Studio Code ウィンドウが開きます。**
1. はい、作成者を信頼します <strong>を選択します</strong>.
1. ターミナルを使って (<strong>ターミナル</strong> > <strong>新しいターミナル</strong>)を作成し、仮想環境を作成します。 `python -m venv .venv`
1. ターミナルを使って、仮想環境を有効にします。
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. を開きます **pyproject.toml** を開き、 `mcp` 依存関係がこのレッスンで使用する 2.x Python SDK に固定されていることを確認します。 `"mcp[cli]>=2.3.0,<3"`.
1. ターミナルを使って、依存関係をインストールします。 `pip install -e .[dev]`
1. アクティビティ バー <strong>の</strong> エクスプローラー **ビューで、**, src **ディレクトリを展開し、** server.py **を選択してエディターでファイルを開きます。** のコードを
1. server.py **ファイルで次の内容に置き換えて保存します。** を開きます

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("calculator")

    @server.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together and return the result."""
        return a + b

    @server.tool()
    def subtract(a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    @server.tool()
    def multiply(a: float, b: float) -> float:
        """Multiply two numbers together and return the result."""
        return a * b

    @server.tool()
    def divide(a: float, b: float) -> float:
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. src **init/\_\_py\_\_.mcp 2.x では、**. と `host` は `port` に渡され、 `server.run()` に設定するのではありません。テンプレートに `server.settings`が含まれている場合は、 `server.settings.port = port` と `server.settings.host = "127.0.0.1"`の 2 行を削除し、同じ分岐内の `server.run(...)` 呼び出しを変更して、サーバーが非推奨の SSE トランスポートではなく、Streamable HTTP トランスポート (エンドポイント `/mcp`) を使用するようにします。

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. を開きます **.aitk/mcp.json**. サーバー エントリで `"type": "sse"` を使用し、URL の末尾が `/sse`になっている場合は、Agent Builder が Streamable HTTP エンドポイントに接続するように変更します (テンプレートで生成されたサーバー名とポートはそのままにします):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- calculator MCP サーバーを使ってエージェントを実行する

エージェントにツールを追加したら、それらを使ってみましょう! このセクションでは、エージェントにプロンプトを送信し、calculator MCP サーバーから適切なツールを利用するかテストして確認します。

![Microsoft Foundry Toolkit で Calculator Agent が MCP 計算ツールを呼び出しているスクリーンショット。](../../../../translated_images/ja/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

calculator MCP サーバーをローカル マシンで実行します。 **Agent
Builder** は、サーバーに接続する MCP クライアントをホストします。

1. を押して `F5` MCP サーバーのデバッグを開始します。 **Agent (Prompt) Builder** が新しいエディター タブで開きます。サーバーの状態はターミナルで確認できます。
1. の **ユーザー プロンプト** フィールドに、 **Agent (Prompt) Builder**, 次のプロンプトを入力します。 `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. ボタンをクリックします <strong>実行</strong> をクリックして、エージェントの応答を生成します。
1. エージェントの出力を確認します。正しい計算結果は **$55**.
1. ツール呼び出しの詳細を確認します。モデルが異なるツールを選択したり、ツールを使わずに
   回答したりする場合があります。ツールを使った場合、次のような手順になります。
    - エージェントが <strong>乗算</strong> と <strong>減算</strong> のツールを選択します。
    - それぞれの `a` と `b` の値が <strong>乗算</strong> ツールに割り当てられます。
    - それぞれの `a` と `b` の値が <strong>減算</strong> ツールに割り当てられます。
    - 各ツールの応答は、それぞれの <strong>ツールの応答</strong>.
    - モデルの最終出力は、最後の <strong>モデル応答</strong>.
1. に表示されます。エージェントをさらにテストするには、追加のプロンプトを送信します。既存のプロンプトを変更するには、 **ユーザー プロンプト** フィールドをクリックし、既存のプロンプトを置き換えます。
1. エージェントのテストが終わったら、 <strong>ターミナル</strong> で **CTRL/または CMD+C** と入力してサーバーを終了できます。

## トラブルシューティング

依存関係のインストールに失敗した場合は、Python のバージョンとターミナルの
出力を確認し、仮想環境を有効にしてから再試行してください。エージェントが
接続できない場合は、生成されたポートとサーバーのターミナル出力を確認してください。

## 課題

にツール エントリを追加してみましょう。 **server.py** ファイル (例：数値の平方根を返す)エージェントに新しいツール (または既存のツール)を使わせる追加のプロンプトを送信します。追加したツールを読み込むには、忘れずにサーバーを再起動してください。

## 解答

[解答](./solution/README.md)

## 重要なポイント

この章の重要なポイントは次のとおりです。

- Microsoft Foundry Toolkit では、MCP サーバーとそのツールを利用できます。
- MCP サーバーに新しいツールを追加し、変化する要件に応じてエージェントの機能を拡張できます。
- Microsoft Foundry Toolkit には、カスタム ツールを作成するための MCP サーバー テンプレートが含まれています。

## 理解度チェック

実行中のサーバーにツールを追加した後、何をする必要がありますか？
サーバーを再起動してから、ホストが新しいツールを検出して呼び出すことを確認します。

## その他のリソース

- [Microsoft Foundry Toolkit のドキュメント](https://aka.ms/AIToolkit/doc)

## 次のステップ

に戻り、 [学習パス](../README.md#your-learning-path) を続けます。
中核的な教訓とセキュリティ段階。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->