# MCP Inspector によるデバッグ

このレッスンの対象は [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 初級。 **所要時間の目安:** セットアップを除き30～45分。
**前提条件:** [最初のサーバー](../01-first-server/README.md) および
[Streamable HTTP](../06-http-streaming/README.md).

**学習の流れ:** [前へ：Streamable HTTP](../06-http-streaming/README.md) |
[次へ：MCP セキュリティ](../../02-Security/README.md).

> [!NOTE]
> このガイドのネットワーク例では、 **Streamable HTTP** トランスポート
> (`--transport http`) とサーバーの `/mcp` エンドポイントを使用します。旧式の HTTP+SSE
> トランスポート (`/sse` エンドポイントは) MCP 仕様で非推奨となりました `2025-03-26`。
> `--transport sse` まだ移行していない旧式サーバーのテストにのみ使用してください。

MCP **Inspector** は、完全な AI ホストアプリケーションがなくても、MCP サーバーを対話的にテストして問題を調査できる重要なデバッグツールです。「MCP 用 Postman」のようなものと考えてください。リクエストの送信、レスポンスの表示、サーバーの動作の把握に使える視覚的なインターフェースを提供します。

## 学習内容

Inspector をサーバーに接続し、そのツールとレスポンスを調べ、エラー
の詳細を使ってリクエストの問題を調査する方法。

## MCP Inspector を使う理由

MCP サーバーを構築していると、次のような課題に直面することがよくあります。

- **"サーバーは本当に起動しているか?"** - Inspector に接続状態が表示される
- **"ツールは正しく登録されているか?"** - Inspector に利用可能なツールがすべて表示される
- **"レスポンスの形式は何か?"** - Inspector に完全な JSON レスポンスが表示される
- **"このツールが動作しないのはなぜか?"** - Inspector に詳細なエラーメッセージが表示される

## 前提条件

- Node.js 26.14.0 LTS (コマンドラインでの確認に使用)
- npm (Node.js に同梱)
- テスト対象の MCP サーバー (参照： [モジュール 3.1 - 最初のサーバー](../01-first-server/README.md))

## インストール

Inspector 2.17.0 は、 [上流のセキュリティ勧告](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
の影響を受けます。代わりに、修正済みのリリース 2.18.0 を使用してください。

以下のコマンドを実行するには、npm レジストリから Inspector 2.18.0 を利用できる必要があります。
レジストリでそのバージョンが見つからない場合は、
[ソースからビルドする手順](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
を使って CLI のみで代替してください。古いバージョンで代用しないでください。

### オプション 1：npx で実行 (手早いテストにおすすめ)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### オプション 2：グローバルにインストール

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### オプション 3：プロジェクトに追加

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

追加先： `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## サーバーへの接続

プロトコルの世代を選択する <strong>モダン</strong> を UI で選択します。CLI コマンドには
`--protocol-era modern`を含める必要があります。アドホックなターゲットの既定値はレガシーの場合があります。
上記のソースビルドによる代替方法は CLI 用であり、Web UI 用ではありません。

ローカル環境で一通り試すには、
[TypeScript の最初のサーバーのガイド](../01-first-server/solution/typescript/README.md):
に従ってインストールとビルドを行い、Inspector CLI コマンドを使って `add`
ツールを一覧表示します。以下のコマンドではサーバーのパスをプレースホルダーとしているため、
自分のサーバーのパスに置き換えてください。

### stdio サーバー (ローカルプロセス)

標準入力/／出力を介して通信するサーバーの場合：

Inspector は最小限の環境でサーバーを起動するため、シェル変数は
自動的には引き継がれません。 `-e` 機密情報ではない値にのみ使用してください。
認証情報が必要なサーバーでは、引数に秘密情報を含めるのではなく、
環境に適した安全な認証情報管理の仕組みを使用してください。

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

コマンド引数はプロセス一覧やシェル履歴に表示される場合があります。実際の認証情報を
コマンドラインに含めないでください。

### Streamable HTTP サーバー (ネットワーク)

HTTP サービスとして実行されているサーバーの場合：

1. まずサーバーを起動します：
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Inspector を起動して接続します：
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Inspector インターフェースの概要

次の概念図は Inspector のセッションを示しています。現在の UI の
正確なスクリーンショットではありません。

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## ツールのテスト

### 利用可能なツールの一覧表示

入力スキーマは、ツールが受け取るパラメーターを記述します。

1. 「 **Tools** 」タブをクリックします
2. Inspector が自動的に呼び出します `tools/list`
3. 登録済みのツールと次の情報が表示されます：
   - ツール名
   - 説明
   - 入力スキーマ (パラメーター)

### ツールの呼び出し

1. 一覧からツールを選択します
2. フォームに必須パラメーターを入力します
3. 「 **Run Tool**
4. 」をクリックします

<strong>結果パネルでレスポンスを確認します</strong>

例：計算ツールのテスト

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### これは説明用の結果です。正確なテキストはサーバーによって異なります。

ツールエラーのデバッグ

ツールが失敗すると、Inspector に次の情報が表示されます：
以下は説明用のプロトコルエラーです。ツールによっては、代わりに `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

を含むツール結果を返すことがあります。
| 一般的なエラーコード： | コード |
|------|---------|
| -32700 | 意味 (解析エラー) |
| -32600 | （無効な JSON） |
| -32601 | 無効なリクエスト |
| -32602 | メソッドが見つからない |
| -32603 | 無効なパラメーター |

---

## 内部エラー

### リソースのテスト

リソースの一覧表示
URI はリソースを識別し、MIME タイプはそのリソースが返すコンテンツの種類を示します。たとえば `application/json`.

1. 「 **Resources** 」タブをクリックします
2. Inspector が呼び出します `resources/list`
3. 次の情報が表示されます：
   - リソース URI
   - 名前と説明
   - MIME タイプ

### リソースの読み取り

1. リソースを選択します
2. 「 **Read Resource**
3. 」をクリックします

**返されたコンテンツを表示します:** 説明用の出力

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## サーバーのリソースとコンテンツは異なります。

### プロンプトのテスト

1. プロンプトの一覧表示 **「** Prompts
2. 」タブをクリックします `prompts/list`
3. Inspector が呼び出します

### 利用可能なプロンプトテンプレートを表示します

1. プロンプトの取得
2. プロンプトを選択します
3. 必要な引数を入力します **「**
4. Get Prompt

---

## 」をクリックします

レンダリングされたプロンプトメッセージを確認します `2026-07-28` メッセージログの分析
`initialize` メッセージログには MCP プロトコルのメッセージが表示されます。
には `server/discover`ハンドシェイクはなく、最初にリクエストを送る必要もありません。すべてのサーバーは必ず
を実装する必要があります。クライアントはそれを呼び出してもよく、通常の
を先に送信してもかまいません。各リクエストにはバージョンと機能が含まれるためです。 `_meta`.

において **以下の2つのトランスクリプトは、**, 有効な順序の例
であり、
Inspector や他のクライアントが従うべきルールではありません。読みやすくするため、必須のリクエストメタデータとコンテンツを省略した
[略式のものです。生のリクエストには、完全な](../08-testing/README.md#manual-testing) 手動 HTTP の例

**を使用してください。.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**例 A：このクライアントは最初に機能を検出する.** `tools/list` 例 B：このクライアントは機能検出を省略する
最初のモダンな

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

リクエストであり、成功します： `first-request-without-discovery` 共通の
[手順では、](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 3.17 のワイヤートランスクリプト
を使って、実際のサーバーに対する例 B の動作を確認します。
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### 次のコマンドで実行してください：

- **確認するポイント/リクエスト**: レスポンスのペア `→` 各 `←`
- <strong>には対応するものがあるはずです</strong>: エラーメッセージ `"error"` レスポンス内の
- <strong>を確認します</strong>: タイミング
- **大きな間隔があれば、パフォーマンスの問題を示している可能性があります**: プロトコルバージョン `_meta` 各リクエストの `supportedVersions`にはサーバーのバージョンが宣言されています。 `-32022`

---

## 未対応のバージョンではエラーが返されます

VS Code との統合

### Inspector は VS Code から直接実行できます：

launch.json を使う [ビルド済みの](../01-first-server/solution/typescript/README.md)
TypeScript の最初のサーバーのサンプル
`build/index.js`を VS Code のワークスペースとして開きます。以下の設定では、その

を使用します。まずサンプルをビルドしてください。 `MCP_INSPECTOR_API_TOKEN` 最初に、新しいランダムな
トークンを環境変数に設定します。たとえば、Node.js が使えるシェルで次のようにします：

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

その環境から VS Code を起動して、タスクと起動設定に同じ値が
引き継がれるようにします。トークンを共有しないでください。

に追加 `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### タスクを使う

に追加 `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

タスクとブラウザーは、環境変数から取得した同じトークンを使用します。タスクでは
Inspector 独自のブラウザーウィンドウを無効にし、その `endsPattern` が Web
サービスの準備完了メッセージを待ちます。トークンとローカル URL は非公開にしてください。

---

## よくあるデバッグのシナリオ

### シナリオ 1：サーバーに接続できない

**症状:** Inspector に「切断」と表示される、または「接続中...」のまま応答しない

**確認事項:**
1. ✅ サーバーのコマンドは正しいですか？
2. ✅ すべての依存関係がインストールされていますか？
3. ✅ サーバーのパスは絶対パスですか、それとも現在のディレクトリからの相対パスですか？
4. ✅ 必要な環境変数は設定されていますか？

**デバッグ手順:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### シナリオ 2：ツールが表示されない

**症状:** Tools タブに何も表示されない

**考えられる原因:**
1. サーバーの初期化中にツールが登録されていない
2. 起動後にサーバーがクラッシュした
3. `tools/list` ハンドラーが空の配列を返している

**デバッグ手順:**
1. メッセージログで `tools/list` レスポンスを確認します
2. ツール登録コードにログ出力を追加します
3. Python の `@mcp.tool()` デコレーターが存在することを確認します (（Python）)

### シナリオ 3：ツールがエラーを返す

**症状:** ツール呼び出しがエラーレスポンスを返す

**デバッグ方法:**
1. エラーメッセージを注意深く読みます
2. パラメーターの型がスキーマと一致しているか確認します
3. try/／catch を追加して、詳細なエラーメッセージを出力します
4. サーバーログでスタックトレースを確認します

**改善したエラー処理の例:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### シナリオ 4：リソースのコンテンツが空

**症状:** リソースは返されるが、コンテンツが空または null

**確認事項:**
1. ✅ ファイルパスまたは URI が正しい
2. ✅ サーバーにリソースを読み取る権限がある
3. ✅ リソースのコンテンツが正しく返されている

---

## Inspector の高度な機能

### カスタムヘッダー (HTTP と SSE)

以下のコマンドではプレースホルダートークンを使用しています。実際の認証情報をコマンドラインに渡すのは避けてください。
他のプロセスやシェル履歴から漏れるおそれがあります。

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Inspector エラーのスタックトレース

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (または `DEBUG`) を指定すると、失敗時に Inspector が完全なスタックトレースを出力します。サーバーの動作を確認するには、Inspector が Web UI に表示する stderr の出力と、履歴パネルのメッセージを確認してください。

### セッションの記録

Inspector では、後で分析できるようにメッセージログをエクスポートできます：
1. メッセージパネルで「 **Export Log** 」をクリックします
2. JSON ファイルを保存します
3. 共有する前に、認証情報、トークン、個人データ、その他の
   機密情報をログから削除してください。

---

## ベストプラクティス

1. <strong>早い段階から頻繁にテストする</strong> - 問題が起きたときだけでなく、開発中に Inspector を使う
2. <strong>シンプルに始める</strong> - 複雑なツール呼び出しの前に、基本的な接続をテストする
3. <strong>スキーマを確認する</strong> - エラーの多くはパラメーター型の不一致が原因
4. <strong>エラーメッセージを読む</strong> - MCP のエラーは通常、内容が詳しく説明されている
5. **Inspector を開いたままにする** - 開発中の問題発見に役立つ

---

## まとめ

Inspector を使うと、サーバーの機能を見つけて呼び出し、
レスポンスを調査できます。このレッスンの例では、モダンなプロトコルモードを使用してください。

## 理解度チェック

1. ツールを一覧表示すると、Inspector には何が表示されますか？
2. ローカルでのツール呼び出しが成功すれば、リモートデプロイの安全性が証明されますか？

ツール一覧には、サーバーで利用可能なツールが示されます。呼び出しに成功すれば
動作の確認には役立ちますが、リモートデプロイの安全性を証明するものではありません。

## 次のステップ

続けて [MCP セキュリティ](../../02-Security/README.md)に進みます。その後、
[シンプルな認証](../11-simple-auth/README.md),
[と](../../05-AdvancedTopics/mcp-oauth2-demo/README.md)OAuth
[、](../../05-AdvancedTopics/mcp-security-entra/README.md).
Microsoft Entra のセキュリティ [を学習します。続いて](../08-testing/README.md) テスト
[と](../09-deployment/README.md).

---

## デプロイ

- [に戻ります。](https://github.com/modelcontextprotocol/inspector)
- [追加リソース](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP Inspector GitHub リポジトリ](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->