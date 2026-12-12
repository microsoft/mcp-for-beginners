# 人気のMCPホストクライアントのセットアップ

このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 初級（任意）。 **所要時間の目安:** 45～90分（
セットアップ時間を除く）。 **前提条件:** [最初のサーバー](../01-first-server/README.md).

**任意の学習経路:** から [最初のサーバー](../01-first-server/README.md);
に戻り、 [学習経路](../README.md#your-learning-path).

> [!NOTE]
> このガイドのHTTP例では、 **Streamable HTTP** トランスポートを使用し、サーバーは
> サーバーの `/mcp` エンドポイント (（例： `http://localhost:8080/mcp`)）を提供します。
> 旧式のHTTP+SSEトランスポートの (`/sse` エンドポイント) はMCP仕様で非推奨になりました
> `2025-03-26`。移行が済んでいないレガシーサーバーでのみ使用してください。
> この `localhost` 例はローカル環境専用です。リモートサーバーにはHTTPSと
> 適切な認証・認可が必要です。

このガイドでは、一般的なAIホスト
アプリケーションでMCPサーバーを設定して使用する方法を説明します。ホストごとに設定方法が異なります。
サーバーのプロトコルリビジョンと機能がサポートされているか、ドキュメントで確認してください。

## 学習内容

ホストとそのMCPクライアントを特定し、ローカル接続とHTTP接続のどちらかを選び、
接続前にサーバーが必要とする権限を確認します。

## MCPホストとは？

「 **MCPホスト** 」とは、接続先の各サーバーに対してMCPクライアントを作成するAIアプリケーションです。
ホストはユーザーが操作するインターフェースであり、クライアントは
ツールやデータを提供するサーバーとメッセージをやり取りします。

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
- システムにインストールされたホストアプリケーション
- JSON設定ファイルの基本的な知識

---

## 1. Claude Desktop

**Claude Desktop** は、MCPをネイティブにサポートするAnthropic公式のデスクトップアプリケーションです。

### Claude Desktopのインストール

1. Claude Desktopを次のサイトからダウンロードします： [claude.ai/ダウンロード](https://claude.ai/download)
2. インストールし、Anthropicアカウントでサインインします

### Claude Desktopの設定

Claude Desktopでは、JSON設定ファイルでMCPサーバーを定義します。
以下のパスとサーバー名の例はプレースホルダーです。インストール済みサーバーの
コマンドに置き換えてください。実行する前に各コマンドを確認してください。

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
> **「設定」→「コネクタ」→「カスタムコネクタを追加」を開き、** サーバーの
> `https://.../mcp` URLを入力します。詳しくは [リモートMCPサーバーへの接続](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### セットアップのテスト

1. 設定ファイルを保存します
2. Claude Desktopを完全に再起動します (終了してから再度開く)
3. 新しい会話を開きます
4. 接続済みサーバーを示す🔌アイコンがあるか確認します
5. Claudeにツールの1つを使うよう依頼します

### Claude Desktopのトラブルシューティング

**サーバーが表示されない:**
- JSONバリデーターで設定ファイルの構文を確認します
- コマンドのパスが正しいことを確認します
- Claude Desktopのログを確認します：「ヘルプ」→「ログを表示」

**起動時にサーバーがクラッシュする:**
- まずターミナルでサーバーを手動でテストします
- 環境変数が正しく設定されていることを確認します
- すべての依存関係がインストールされていることを確認します

---

## 2. GitHub Copilotを使ったVS Code

VS Codeは、GitHub Copilot Chat拡張機能を通じてMCPをサポートします。

### VS Codeの前提条件

1. VS Code 1.99以降がインストールされている
2. GitHub Copilot拡張機能がインストールされている
3. GitHub Copilot Chat拡張機能がインストールされている

### VS Codeの設定

新しいCopilotセッションでは、 [VS Codeのレッスン](../04-vscode/README.md)
に従い、Copilotのネイティブ設定を使用してください。以下の例は、非推奨のLocalハーネス向けの
旧式のエディター管理形式を使用しています。条件を満たす既存の
エントリーはCopilotに転送できます。形式と制限の違いについては、 [設定リファレンス](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
を参照してください。

<strong>レガシーなワークスペース設定</strong> (`.vscode/mcp.json`):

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

を使用してください。 `"type": "http"` Streamable HTTPトランスポートを使用するサーバーには `"type": "sse"` 、レガシーのHTTP+SSEトランスポートをまだ使用しているサーバーにのみ使用してください。

**レガシーなユーザー設定:** エディター管理のユーザーエントリーも同じ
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

詳しくは [VS CodeでMCPサーバーを使用する](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) を参照してください。すべてのオプションが記載されています。

### VS CodeでMCPを使用する

1. チャットセッションを開き、 **Copilot** をセッションの対象として選択します。
2. チャット入力欄で **「ツールを設定」** を選択すると、MCPツールが表示され、有効・無効を切り替えられます
3. 自然言語でツールを呼び出します：「電卓で25 * 48を計算して」

### VS Codeのトラブルシューティング

**MCPサーバーが読み込まれない:**
- 「出力」パネルの「MCP」でエラーログを確認します
- ウィンドウを再読み込みします：Ctrl+Shift+P →「Developer: Reload Window」
- まずサーバー単体で動作することを確認します

---

## 3. Cursor

**Cursor** は、MCPを組み込みでサポートするAIファーストのコードエディターです。

### Cursorのインストール

1. Cursorを次のサイトからダウンロードします： [cursor.com](https://cursor.com)
2. インストールしてサインインします

### Cursorの設定

Cursorの設定形式はClaude Desktopとよく似ています。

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

この `github` エントリーは、GitHub公式のリモートMCPサーバーを使用します ([github/github-mcp-server](https://github.com/github/github-mcp-server))。旧式の `@modelcontextprotocol/server-github` npmパッケージはアーカイブされており、保守されていません。 `${env:GITHUB_PAT}` GitHubの個人用アクセストークンは環境変数から読み込まれるため、ファイル内に保存されません。

### CursorでMCPを使用する

1. CursorのAIチャットを開きます (Ctrl+L / Cmd+L)
2. MCPツールは候補に自動的に表示されます
3. 接続済みサーバーを使ってタスクを実行するようAIに依頼します

---

## 4. Cline

**Cline** は、VS Code拡張機能、JetBrainsプラグイン、コマンドラインツールとして実行できるオープンソースのコーディングエージェントです。どれも同じMCPサポートを共有しています。以下のセクションではCLIを使用します。

### Clineのインストール

```bash
npm install -g cline
```

### Clineの設定

まずサインインするか、モデルプロバイダーを設定します：

```bash
cline auth
```

対話型ウィザードでMCPサーバーを追加します。stdioサーバーでは、 `--` の後に続く部分がコマンドと引数です。リモートサーバーではトランスポートとURLを指定します：

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

ウィザードの使用には対話型ターミナルが必要です (TTY).

### Clineの使用

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

詳しくは `cline --help` と [cline.bot](https://cline.bot) を参照してください。すべてのオプションが記載されています。

---

## 5. Windsurf

**Windsurf** も、MCPをサポートするAI搭載コードエディターです。

### Windsurfの設定

Windsurfは現在Devin Desktopの一部であり、MCPのセットアップ方法が変更されました。MCPサーバーは `mcp_config.json` ファイルで設定します。プロジェクト用の場合は (リポジトリにチェックインされ、) ユーザー用の場合もあります。ファイルの場所と形式については、 [MCPドキュメント](https://docs.windsurf.com/windsurf/cascade/mcp)で説明されています。stdio、Streamable HTTP、SSEの各トランスポートをサポートしています。

---

## トランスポートの種類の比較

サポートされているトランスポートとプロトコルの
バージョンは、ホストの最新ドキュメントで確認してください。MCPでは2つの標準トランスポートが定義されています：

- **stdio** (標準入力/標準出力) は、ホストをホストが起動するローカルプロセスに接続します。
- **Streamable HTTP** は、ローカルサーバーにもリモートサーバーにも接続できます (。通常、エンドポイントは
  `/mcp`).

レガシーHTTP+SSE (`/sse`) は非推奨です。一部のホストでは旧式
サーバー向けに引き続き利用できますが、新しいサーバーではStreamable HTTPを使用してください。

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
3. <strong>権限を確認します</strong> - ファイルへのアクセスや/ネットワークアクセスが必要なツールもあります

### 環境変数が渡されない

- ホストによっては環境変数が除去されます
- 設定の `env` フィールドを明示的に使用します
- 設定ファイルに機密情報を含めないでください (シークレット管理を利用します)

---

## セキュリティのベストプラクティス

1. **APIキーを設定ファイルに** 絶対にコミットしないでください
2. <strong>機密データには環境変数を</strong> 使用します
3. <strong>サーバーの権限は</strong> 必要なものだけに制限します
4. <strong>サーバーのコードを確認してから</strong> システムへのアクセスを許可します
5. <strong>許可リストを使用して</strong> ファイルシステムとネットワークへのアクセスを制限します

## 理解度を確認する

ホストに追加する前にサーバーを確認するのはなぜですか？サーバーのツールは、
マシン上で付与された権限を使ってファイルやネットワークにアクセスする可能性があります。

## まとめ

MCPホストはクライアントを介して各サーバーに接続します。両側でサポートされているトランスポートを選び、
接続前にサーバーの権限を確認してください。

---

## 次のステップ

次のページに戻ります： [学習経路](../README.md#your-learning-path)。関連する
資料として、次を参照してください： [MCP Inspector](../13-mcp-inspector/README.md),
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