# 人気のMCPホストクライアントのセットアップ

このレッスンは [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 初級（任意）。 **所要時間の目安:** 45～90分（
セットアップ時間を除く）。 **前提条件:** [最初のサーバー](../01-first-server/README.md).

**任意の学習パス:** 次の項目から [最初のサーバー](../01-first-server/README.md);
に進み、その後 [学習パス](../README.md#your-learning-path).

> [!NOTE]
> このガイドのHTTP例では **Streamable HTTP** トランスポートを使用し、次の場所で提供します：
> サーバーの `/mcp` エンドポイント (たとえば `http://localhost:8080/mcp`)。
> 旧式のHTTP+SSEトランスポート (`/sse` エンドポイント) はMCP仕様で非推奨になりました
> `2025-03-26`。まだ移行していないレガシーサーバーでのみ使用してください。
> この `localhost` 例はローカル環境専用です。リモートサーバーにはHTTPSと
> 適切な認証および認可が必要です。

このガイドでは、一般的なAIホスト
アプリケーションでMCPサーバーを設定して使用する方法を説明します。各ホストには独自の設定方法があります。
サーバーのプロトコルリビジョンと機能がサポートされているか、ドキュメントで確認してください。

## 学習内容

ホストとそのMCPクライアントを特定し、ローカル接続とHTTP接続のどちらかを選び、
接続前にサーバーが必要とする権限を確認します。

## MCPホストとは？

は **MCPホスト** とは、接続するサーバーごとにMCPクライアントを作成するAIアプリケーションです。
ホストはユーザーが操作するインターフェースで、クライアントは
サーバーとメッセージを交換します。サーバーはツールやデータを提供します。

```mermaid
flowchart LR
    User[👤 User] --> Host[🖥️ MCP Host]
    Host --> C1[MCP Client A] --> S1[MCP Server A]
    Host --> C2[MCP Client B] --> S2[MCP Server B]
    Host --> C3[MCP Client C] --> S3[MCP Server C]
    
    subgraph "Popular Hosts"
        H1[Claude Desktop]
        H2[VS Code]
        H3[Cursor]
        H4[Cline]
        H5[Windsurf]
    end
```

## 前提条件

- 接続するMCPサーバー (参照： [モジュール3.1 - 最初のサーバー](../01-first-server/README.md))
- システムにインストール済みのホストアプリケーション
- JSON設定ファイルの基本的な知識

---

## 1. Claude Desktop

**Claude Desktop** は、MCPをネイティブにサポートするAnthropicの公式デスクトップアプリケーションです。

### Claude Desktopをインストールする

1. 次のページからClaude Desktopをダウンロードします： [claude.ai/ダウンロード](https://claude.ai/download)
2. インストールし、Anthropicアカウントでサインインします

### Claude Desktopを設定する

Claude Desktopでは、MCPサーバーを定義するためにJSON設定ファイルを使用します。
以下のパスとサーバー名の例は仮のものです。インストールしたサーバーの
コマンドに置き換えてください。実行前に各コマンドを確認してください。

**設定ファイルの場所:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**設定例:**

```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": ["-m", "mcp_calculator_server"],
      "env": {
        "PYTHONPATH": "/path/to/your/server"
      }
    },
    "weather": {
      "command": "node",
      "args": ["/path/to/weather-server/build/index.js"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

### 設定オプション

| フィールド | 説明 | 例 |
|-------|-------------|---------|
| `command` | 実行する実行可能ファイル | `"python"`, `"node"`, `"npx"` |
| `args` | コマンドライン引数 | `["-m", "my_server"]` |
| `env` | 環境変数 | `{"API_KEY": "xxx"}` |
| `cwd` | 作業ディレクトリ | `"/path/to/server"` |

> **リモートサーバー:** `claude_desktop_config.json` はローカルの (stdio)
> サーバーを起動します。Claude DesktopをリモートのStreamable HTTPサーバーに接続するには、
> **設定 → コネクタ → カスタムコネクタを追加** を開き、サーバーの
> `https://.../mcp` URLを入力します。詳細は次を参照してください： [リモートMCPサーバーへの接続](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### 設定をテストする

1. 設定ファイルを保存します
2. Claude Desktopを完全に再起動します (終了して再度開く)
3. 新しい会話を開きます
4. サーバーが接続されていることを示す🔌アイコンを確認します
5. Claudeにツールの1つを使うよう依頼してみます

### Claude Desktopのトラブルシューティング

**サーバーが表示されない:**
- JSONバリデーターで設定ファイルの構文を確認します
- コマンドのパスが正しいことを確認します
- Claude Desktopのログを確認します：ヘルプ → ログを表示

**起動時にサーバーがクラッシュする:**
- まずターミナルでサーバーを手動でテストします
- 環境変数が正しく設定されていることを確認します
- すべての依存関係がインストールされていることを確認します

---

## 2. GitHub Copilotを使用するVS Code

VS CodeはGitHub Copilot Chat拡張機能を通じてMCPをサポートします。

### VS Codeの前提条件

1. VS Code 1.99以降がインストール済み
2. GitHub Copilot拡張機能がインストール済み
3. GitHub Copilot Chat拡張機能がインストール済み

### VS Codeを設定する

新しいCopilotセッションについては、 [VS Codeのレッスン](../04-vscode/README.md)
に従い、ネイティブのCopilot設定を使用してください。以下の例では、非推奨のLocalハーネス向けの
旧形式のエディター管理フォーマットを使用します。対象となる既存の
エントリーはCopilotに転送できます。詳細は [設定リファレンス](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
で形式の違いと制限を確認してください。

<strong>レガシーのワークスペース設定</strong> (`.vscode/mcp.json`):

```json
{
  "servers": {
    "my-calculator": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_calculator_server"]
    },
    "my-remote-server": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

を使用してください。 `"type": "http"` Streamable HTTPトランスポートを使うサーバーには `"type": "sse"` 、レガシーのHTTP+SSEトランスポートをまだ使用しているサーバーにのみ使用してください。

**レガシーのユーザー設定:** エディター管理のユーザーエントリーでは、同じ
`servers` 形式を使用します。例：

```json
{
  "servers": {
    "memory": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

詳細は次を参照してください： [VS CodeでMCPサーバーを使用する](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) すべてのオプションについては、こちらを参照してください。

### VS CodeでMCPを使用する

1. チャットセッションを開き、 **Copilot** をセッションの対象として選択します。
2. チャット入力欄で <strong>ツールを設定</strong> を選択すると、MCPツールを確認して有効・無効にできます
3. 自然言語でツールを呼び出します：「電卓を使って25 * と48を計算して」

### VS Codeのトラブルシューティング

**MCPサーバーが読み込まれない:**
- 出力パネル →「MCP」でエラーログを確認します
- ウィンドウを再読み込みします：Ctrl+Shift+P →「Developer: Reload Window」
- まずサーバー単体で実行できることを確認します

---

## 3. Cursor

**Cursor** は、MCPを標準搭載したAIファーストのコードエディターです。

### Cursorをインストールする

1. 次のページからCursorをダウンロードします： [cursor.com](https://cursor.com)
2. インストールしてサインインします

### Cursorを設定する

Cursorの設定形式はClaude Desktopのものと似ています。

**設定ファイルの場所:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**設定例:**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${env:GITHUB_PAT}"
      }
    }
  }
}
```

の `github` エントリーは、GitHub公式のリモートMCPサーバーを使用します。 ([github/github-mcp-server](https://github.com/github/github-mcp-server))。旧式の `@modelcontextprotocol/server-github` npmパッケージはアーカイブ済みで、メンテナンスされていません。 `${env:GITHUB_PAT}` は環境変数からGitHubの個人用アクセストークンを読み込むため、トークンがファイルに保存されることはありません。

### CursorでMCPを使用する

1. CursorのAIチャットを開きます (Ctrl+L / Cmd+L)
2. MCPツールは候補に自動的に表示されます
3. 接続済みのサーバーを使ってタスクを実行するようAIに依頼します

---

## 4. Cline

**Cline** は、VS Code拡張機能、JetBrainsプラグイン、コマンドラインツールとして動作するオープンソースのコーディングエージェントです。いずれも同じMCPサポートを共有します。以下ではCLIを使用します。

### Clineをインストールする

```bash
npm install -g cline
```

### Clineを設定する

まずサインインするか、モデルプロバイダーを設定します：

```bash
cline auth
```

対話型ウィザードでMCPサーバーを追加します。stdioサーバーの場合、 `--` 以降がコマンドとその引数です。リモートサーバーの場合はトランスポートとURLを指定します：

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

ウィザードの使用には対話型ターミナルが必要です (TTY).

### Clineを使用する

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

詳細は `cline --help` および [cline.bot](https://cline.bot) を参照してください。

---

## 5. Windsurf

**Windsurf** も、MCPをサポートするAI搭載コードエディターです。

### Windsurfを設定する

Windsurfは現在Devin Desktopの一部であり、MCPの設定方法が変更されています。MCPサーバーは `mcp_config.json` ファイルで設定します。プロジェクト用の場合は (リポジトリにコミットする) ことができ、ユーザー用にも設定できます。ファイルの場所と形式については、 [MCPドキュメント](https://docs.windsurf.com/windsurf/cascade/mcp)で説明されています。stdio、Streamable HTTP、SSEの各トランスポートをサポートしています。

---

## トランスポートの種類の比較

サポートされているトランスポートとプロトコルの
バージョンについて、ホストの最新ドキュメントを確認してください。MCPで定義されている標準トランスポートは2種類です：

- **stdio** (標準入力/出力) を介して、ホストを起動するローカルプロセスに接続します。
- **Streamable HTTP** はローカルまたはリモートのサーバーに接続できます。 (エンドポイントは通常、
  `/mcp`).

レガシーのHTTP+SSE (`/sse`) は非推奨です。一部のホストは古い
サーバー向けに引き続き受け付けますが、新しいサーバーではStreamable HTTPを使用してください。

---

## よくあるトラブルシューティング

### サーバーが起動しない

1. **まずサーバーを手動でテストします:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **コマンドのパスを確認します:**
   - 可能な場合は絶対パスを使用します
   - 実行可能ファイルがPATHに含まれていることを確認します

3. **依存関係を確認します:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### サーバーには接続できるが、ツールが動作しない

1. <strong>サーバーのログを確認します</strong> - ほとんどのホストにはログ記録オプションがあります
2. <strong>ツールの登録を確認します</strong> - MCP Inspectorを使ってテストします
3. <strong>権限を確認します</strong> - ファイルや/ネットワークへのアクセスが必要なツールもあります

### 環境変数が渡されない

- 環境変数をサニタイズするホストもあります
- を `env` 設定フィールドで明示的に指定します
- 設定ファイルに機密情報を入れないでください (シークレット管理を使用します)

---

## セキュリティのベストプラクティス

1. **APIキーを設定ファイルに** 絶対にコミットしないでください
2. <strong>機密データには環境変数を</strong> 使用してください
3. <strong>サーバーの権限は</strong> 必要な範囲のみに制限してください
4. <strong>サーバーのコードを</strong> システムへのアクセスを許可する前に確認してください
5. <strong>許可リストを使用して</strong> ファイルシステムとネットワークへのアクセスを制限してください

## 理解度を確認する

ホストに追加する前にサーバーを確認するのはなぜですか？サーバーのツールは、
このマシンで付与された権限を使ってファイルやネットワークにアクセスする可能性があります。

## まとめ

MCPホストはクライアントを介して各サーバーに接続します。両者がサポートするトランスポートを選び、
接続前にサーバーの権限を確認してください。

---

## 次のステップ

次に戻る： [学習パス](../README.md#your-learning-path)。関連する
資料については、 [MCP Inspector](../13-mcp-inspector/README.md),
[最初のサーバー](../01-first-server/README.md)、または
[応用トピック](../../05-AdvancedTopics/README.md).

---

## その他のリソース

- [Claude Desktop MCPドキュメント](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [VS CodeでMCPサーバーを使用する](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP仕様 - トランスポート](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Cursor MCPドキュメント](https://cursor.com/docs/context/mcp)
- [公式MCPサーバーレジストリ](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->