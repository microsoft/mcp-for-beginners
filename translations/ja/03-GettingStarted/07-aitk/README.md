# Visual Studio Code 用 Microsoft Foundry Toolkit でサーバーを利用する

このレッスンの対象は [MCP 仕様 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 初級（任意）。 **所要時間の目安:** 45～90 分（
セットアップ時間を除く）。 **前提条件:** [最初のサーバー](../01-first-server/README.md).

**任意の学習パス:** まず [最初のサーバー](../01-first-server/README.md);
から始めて、 [学習パス](../README.md#your-learning-path).

AI エージェントを構築するときは、賢い応答を生成するだけではなく、エージェントがアクションを実行できるようにすることも重要です。そこで役立つのが Model Context Protocol（ (MCP) ）です。MCP を使うと、エージェントは一貫した方法で外部のツールやサービスに簡単にアクセスできます。エージェントを、実際に <em>実際に</em> 使えるツールボックスにつなぐようなものだと考えてください。
これはあくまでたとえであり、Microsoft Foundry Toolbox 製品のことではありません。詳しくは
[Toolkit、Toolbox、ブリッジの違い](#toolkit-vs-toolbox-vs-bridge).

エージェントを電卓 MCP サーバーに接続したとしましょう。すると、「47 かける 89 は？」のようなプロンプトを受け取るだけで、エージェントは計算を実行できるようになります。ロジックをハードコードしたり、カスタム API を作成したりする必要はありません。

## 概要

このレッスンでは、電卓 MCP サーバーをエージェントに接続する方法を説明します。
[Visual Studio Code 用 Microsoft Foundry Toolkit](https://aka.ms/AIToolkit),
を使うことで、エージェントは自然言語で計算を実行できます。

Microsoft Foundry Toolkit を使うと、生成
AI アプリケーションを、ローカルモデルやクラウドでホストされたモデルを使って効率的に開発、テストできます。

<em>注</em>: Toolkit は現在、Python と TypeScript の MCP テンプレートをサポートしています。

## Toolkit、Toolbox、ブリッジの違い

よく似た 3 つの名前ですが、それぞれ意味が異なります
([用語集](../../00-Introduction/glossary.md#foundry-toolkit)).

| 名称 | 概要 | 使用する場面 | 詳細 |
| --- | --- | --- | --- |
| **Foundry Toolkit** | このレッスンで使用する VS Code 拡張機能 | エディターでエージェントや MCP サーバーを開発する場合 | [Toolkit の概要](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Foundry プロジェクト内のマネージド MCP エンドポイント。MCP サーバー、OpenAPI、A2A、Web 検索など、多数のツールを利用できます | 複数のエージェントが、統制された 1 つのエンドポイントを必要とする場合。Azure が必要 (有料リソース) | [Toolbox の概要](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP ブリッジ** | コースで扱うパターン。ホストコードが、関数ツールとして Foundry エージェントに MCP ツールを提供する | コードで各呼び出しを承認して実行する場合 | [レッスン 5&#46;13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) および [関数呼び出し](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit では、Toolbox 用のひな形コードを生成できます。Toolbox のツールに付けられた
`require_approval=always` ブロックしない `tools/call`というマークがあるため、エージェントのコードでは必ず
[最初にユーザーに確認する](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **プロトコルに関する注記:** Toolbox と MCP 2026&#45;07&#45;28 の互換性は
> テストされていません。このコースでは互換性について何も保証しません。進捗は
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 学習目標

このレッスンを終えると、次のことができるようになります。

- Microsoft Foundry Toolkit を使用して MCP サーバーを利用する。
- MCP サーバーが提供するツールを検出して使用できるように、エージェントの構成を設定する。
- 自然言語を使って MCP ツールを利用する。

## 進め方

全体的な進め方は次のとおりです。

- エージェントを作成し、システムプロンプトを定義します。
- 電卓ツールを備えた MCP サーバーを作成します。
- Agent Builder を MCP サーバーに接続します。
- 自然言語を使って、エージェントによるツール呼び出しをテストします。

流れを確認できたところで、MCP を通じて外部ツールを利用する AI エージェントを構成し、その機能を強化しましょう!

## 前提条件

- [Visual Studio Code](https://code.visualstudio.com/)
- [Visual Studio Code 用 Microsoft Foundry Toolkit](https://aka.ms/AIToolkit)
- Python 3&#46;13&#46;17、およびモデルのデプロイがある Microsoft Foundry プロジェクト。
  モデルへのリクエストには料金が発生する場合があります。

## 演習：サーバーの利用

この演習では、次のツールを使って AI エージェントを構築、実行し、機能を強化します。
Visual Studio Code 内の MCP サーバーと Microsoft Foundry Toolkit を使用します。

### &#45;0&#45; 事前準備：Microsoft Foundry GPT&#45;5&#46;1 のデプロイを追加する

Microsoft Foundry リソースを作成し、 **GPT-5.1**, をデプロイして、そのデプロイを
に **My Models**. デプロイを選択する際は、
[モデルの廃止スケジュール](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
を確認してください。

1. 開く **Microsoft Foundry Toolkit** を **アクティビティ バー**.
1. の **Catalog** セクションで **Models** を選択し、 **Model Catalog**. を開きます。 **Models** を選択すると、 **Model Catalog** が新しいエディタータブで開きます。
1. Microsoft Foundry プロジェクトに接続し、 **GPT-5.1** のデプロイを選択します。
1. クリック **+ Add** をクリックして、デプロイを **My Models** リストに追加します。
1. アクティビティ バー <strong>の</strong>, リストにデプロイが表示されることを確認します。

### &#45;1&#45; エージェントを作成する

「 **Agent (Prompt) Builder** 」を使うと、独自の AI エージェントを作成、カスタマイズできます。このセクションでは、新しいエージェントを作成し、会話を動かすモデルを割り当てます。

1. 開く **Microsoft Foundry Toolkit** を **アクティビティ バー**.
1. の **Tools** セクションで **Agent (Prompt) Builder**. を選択します。 **Agent (Prompt) Builder** を選択すると、 **Agent (Prompt) Builder** が新しいエディタータブで開きます。
1. クリック **+ New Agent** ボタンをクリックします。拡張機能によって、 **コマンド パレット**.
1. エージェントの名前として **Calculator Agent** を入力し、 **Enter**.
1. キーを押します。 **Agent (Prompt) Builder**, で、 **GPT-5.1** の Foundry デプロイを選択します。

### &#45;2&#45; エージェントのシステムプロンプトを作成する

エージェントのひな形ができたので、次はその個性と目的を定義します。このセクションでは、 <strong>システムプロンプトの生成</strong> 機能を使ってエージェントに期待する動作（今回は電卓エージェント）を説明し、モデルにシステムプロンプトを作成させます。

1. 「 **Prompts** 」セクションで、 **Generate system prompt** ボタンをクリックします。このボタンをクリックすると、AI を活用してエージェントのシステムプロンプトを生成するプロンプト ビルダーが開きます。
1. 「 **Generate a prompt** 」ウィンドウで、次の内容を入力します。 `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. クリック **Generate** ボタンをクリックします。右下隅に通知が表示され、システムプロンプトの生成中であることが示されます。生成が完了すると、プロンプトは「 **System prompt** 」フィールドに表示されます。「 **Agent (Prompt) Builder**.
1. 」の **System prompt** を確認し、必要に応じて修正します。

### &#45;3&#45; MCP サーバーを作成する

エージェントの動作や応答を導くシステムプロンプトを定義できたので、次は実用的な機能を追加しましょう。このセクションでは、加算、減算、乗算、除算を実行するツールを備えた電卓 MCP サーバーを作成します。このサーバーを使うと、自然言語のプロンプトに応じてエージェントがリアルタイムで計算できるようになります。

![Visual Studio Code 用 Microsoft Foundry Toolkit の Calculator Agent インターフェイス下部のスクリーンショット。](../../../../translated_images/ja/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit には MCP サーバーを作成するためのテンプレートが含まれています。ここでは
電卓 MCP サーバーに Python テンプレートを使用します。

このローカル演習では、サーバーをループバックにバインドしたままにしてください。機密
データをプロンプトに含めたり、資格情報を共有したりしないでください。モデルプロバイダーにはプロンプトが送信されます。

<em>注</em>: Toolkit は現在、Python と TypeScript の MCP テンプレートをサポートしています。

1. 「 **Tools** 」セクションの **Agent (Prompt) Builder**, で、 **+ MCP Server** ボタンをクリックします。拡張機能によって、 **コマンド パレット**.
1. でセットアップ ウィザードが起動します。 **+ Add Server**.
1. を選択します。 **Create a New MCP Server**.
1. を選択します。 **python-weather** をテンプレートとして選択します。
1. Select **Default folder** を選択して、MCP サーバーのテンプレートを保存します。
1. サーバー名として次の名前を入力します。 **Calculator**
1. 新しい Visual Studio Code ウィンドウが開きます。 **Yes, I trust the authors**.
1. を選択します。ターミナルを使って (<strong>ターミナル</strong> > <strong>新しいターミナル</strong>)を開き、仮想環境を作成します。 `python -m venv .venv`
1. ターミナルを使って、仮想環境を有効にします。
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. 開く **pyproject.toml** を開き、 `mcp` 依存関係が、このレッスンで使用する 2&#46;x Python SDK に固定されていることを確認します。 `"mcp[cli]>=2.3.0,<3"`.
1. ターミナルを使って依存関係をインストールします。 `pip install -e .[dev]`
1. 「 **Explorer** 」ビューの **アクティビティ バー**, で **src** ディレクトリを展開し、 **server.py** を選択して、エディターでファイルを開きます。
1. 「 **server.py** 」ファイルのコードを次の内容に置き換えて保存します。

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

1. 開く **src/\_\_&#95;&#95;init&#95;&#95;\_\_.py**. mcp 2&#46;x では、 `host` と `port` は `server.run()` ではなく、 `server.settings`に渡します。テンプレートに `server.settings.port = port` と `server.settings.host = "127.0.0.1"`が含まれている場合は、この 2 行を削除し、 `server.run(...)` 同じ分岐にある呼び出しを変更して、サーバーが Streamable HTTP トランスポートの (エンドポイント `/mcp`) を使用するようにします。非推奨の SSE トランスポートではなく、こちらを使います。

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. 開く **.aitk/mcp.json**. サーバーのエントリで `"type": "sse"` を使用し、URL が `/sse`で終わっている場合は、Agent Builder が Streamable HTTP エンドポイントに接続するように変更します。 (テンプレートで生成されたサーバー名とポートはそのままにします):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### &#45;4&#45; 電卓 MCP サーバーを使ってエージェントを実行する

エージェントにツールを追加できたので、実際に使ってみましょう! このセクションでは、エージェントにプロンプトを送信し、電卓 MCP サーバーから適切なツールを利用するかどうかをテスト、検証します。

![Microsoft Foundry Toolkit で MCP 電卓ツールを呼び出す Calculator Agent のスクリーンショット。](../../../../translated_images/ja/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

電卓 MCP サーバーをローカルマシンで実行します。「 **Agent
Builder** 」は、サーバーに接続する MCP クライアントをホストします。

1. 押す `F5` を押して MCP サーバーのデバッグを開始します。「 **Agent (Prompt) Builder** 」が新しいエディタータブで開きます。サーバーの状態はターミナルで確認できます。
1. 「 **User prompt** 」フィールドに、 **Agent (Prompt) Builder**, 次のプロンプトを入力します。 `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. クリック **Run** ボタンをクリックして、エージェントの応答を生成します。
1. エージェントの出力を確認します。正しい計算結果は **$55**.
1. ツール呼び出しの詳細を確認します。モデルは別のツールを選んだり、ツールを
   使わずに回答したりする場合があります。ツールを使う場合、次のような手順になります。
    - エージェントが **multiply** ツールと **subtract** ツールを選択します。
    - 対応する `a` と `b` の値が **multiply** ツールに割り当てられます。
    - 対応する `a` と `b` の値が **subtract** ツールに割り当てられます。
    - 各ツールの応答は、それぞれの **Tool Response**.
    - モデルの最終出力は、最後の **Model Response**.
1. に表示されます。エージェントをさらにテストするには、追加のプロンプトを送信します。「 **User prompt** 」フィールドをクリックし、既存のプロンプトを置き換えると、内容を変更できます。
1. エージェントのテストが終わったら、サーバーは「 <strong>ターミナル</strong> 」から停止できます。 **CTRL/CMD+C** を入力して終了します。

## トラブルシューティング

依存関係のインストールに失敗した場合は、Python のバージョンとターミナルの
出力を確認してから、仮想環境を有効にして再試行してください。エージェントが
接続できない場合は、生成されたポートとサーバーのターミナル出力を確認してください。

## 課題

「 **server.py** 」ファイルにツールをもう 1 つ追加してみましょう。 (例：数値の平方根を返す)エージェントが新しいツール (または既存のツール)を利用する必要があるプロンプトを追加で送信します。追加したツールを読み込むため、必ずサーバーを再起動してください。

## 解答

[解答](./solution/README.md)

## 重要なポイント

この章の重要なポイントは次のとおりです。

- Microsoft Foundry Toolkit を使うと、MCP サーバーとそのツールを利用できます。
- MCP サーバーに新しいツールを追加し、変化する要件に対応できるようにエージェントの機能を拡張できます。
- Microsoft Foundry Toolkit には、カスタム ツールを作成するための MCP サーバー テンプレートが含まれています。

## 理解度チェック

実行中のサーバーにツールを追加した後、何をする必要がありますか？
サーバーを再起動し、ホストが新しいツールを検出して呼び出すことを確認します。

## その他のリソース

- [Microsoft Foundry Toolkit のドキュメント](https://aka.ms/AIToolkit/doc)

## 次のステップ

戻る [学習パス](../README.md#your-learning-path) を続けるには
主要な教訓とセキュリティ段階。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->