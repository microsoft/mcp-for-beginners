# MCP Inspector を使ったデバッグ

このレッスンの対象は [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 初級。 **所要時間の目安:** セットアップを除き30～45分。
**前提条件:** [最初のサーバー](../01-first-server/README.md) および
[Streamable HTTP](../06-http-streaming/README.md).

**学習の流れ:** [前へ：Streamable HTTP](../06-http-streaming/README.md) |
[次へ：MCP のセキュリティ](../../02-Security/README.md).

> [!NOTE]
> このガイドのネットワークの例では、 **Streamable HTTP** トランスポート
> (`--transport http`) およびサーバーの `/mcp` エンドポイントを使用します。旧式の HTTP+SSE
> トランスポート (`/sse` エンドポイントは) MCP 仕様で非推奨になりました `2025-03-26`。使用するのは、
> `--transport sse` まだ移行していないレガシーサーバーのテストに限ってください。

この **MCP Inspector** は、完全な AI ホストアプリケーションを必要とせずに、MCP サーバーを対話的にテストしてトラブルシューティングできる、不可欠なデバッグツールです。「MCP 用 Postman」のようなものと考えてください。リクエストの送信、レスポンスの表示、サーバーの動作の把握に役立つビジュアルインターフェースを提供します。

## 学習内容

Inspector をサーバーに接続し、そのツールとレスポンスを調べ、エラーの
詳細を使ってリクエストをトラブルシューティングする方法。

## MCP Inspector を使う理由

MCP サーバーの構築中には、次のような課題によく直面します。

- **"サーバーはそもそも起動しているか?"** — Inspector に接続状況が表示される
- **"ツールは正しく登録されているか?"** — Inspector に利用可能なツールがすべて表示される
- **"レスポンスの形式はどうなっているか?"** — Inspector に完全な JSON レスポンスが表示される
- **"このツールが動作しないのはなぜか?"** — Inspector に詳細なエラーメッセージが表示される

## 前提条件

- Node.js 26.14.0 LTS (コマンドラインでの確認に使用)
- npm (Node.js に付属)
- テスト対象の MCP サーバー (参照先： [モジュール 3.1 — 最初のサーバー](../01-first-server/README.md))

## インストール

Inspector 2.17.0 には、上流で公開された [セキュリティ勧告の影響があります](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
代わりに、修正済みの 2.18.0 リリースを使用してください。

これらのコマンドを実行するには、npm レジストリから Inspector 2.18.0 を利用できる必要があります。
レジストリでそのバージョンが見つからない場合は、
[ソースからビルドする手順](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
を使ってください。古いバージョンで代用せず、CLI のみの代替手段として利用できます。

### 方法 1：npx で実行 (すばやく試す場合におすすめ)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### 方法 2：グローバルにインストール

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### 方法 3：プロジェクトに追加

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

次を追加： `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## サーバーへの接続

UI でプロトコル世代を <strong>最新</strong> に設定してください。CLI コマンドには
`--protocol-era modern`を含める必要があります。アドホックな対象の既定値はレガシーの場合があります。
上記のソースビルドによる代替手段は CLI 用であり、Web UI 用ではありません。

ローカル環境での一連の例については、
[TypeScript の最初のサーバーのガイド](../01-first-server/solution/typescript/README.md):
に従ってインストールしてビルドし、Inspector CLI コマンドを使って `add`
ツールを一覧表示してください。以下のコマンドではサーバーのパスを仮の値にしています。実際のサーバーのパスに
置き換えてください。

### stdio サーバー (ローカルプロセス)

標準入力と/標準出力で通信するサーバーの場合：

Inspector は最小限の環境でサーバーを起動するため、シェル変数は
自動的には引き継がれません。 `-e` 機密情報ではない値に限って使用してください。
認証情報が必要なサーバーには、引数に秘密情報を含めるのではなく、
環境に適した安全な認証情報の仕組みを使用してください。

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

コマンドの引数はプロセス一覧やシェルの履歴に表示される場合があります。実際の認証情報を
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

入力スキーマは、ツールが受け付けるパラメーターを記述します。

1. 「 <strong>ツール</strong> 」タブをクリックします
2. Inspector が自動的に呼び出します `tools/list`
3. 登録済みのすべてのツールについて、次の情報が表示されます。
   - ツール名
   - 説明
   - 入力スキーマ (パラメーター)

### ツールの呼び出し

1. 一覧からツールを選択します
2. フォームに必須パラメーターを入力します
3. 「 <strong>ツールを実行</strong>
4. 」をクリックします

<strong>結果パネルでレスポンスを確認します</strong>

これは説明用の結果です。実際のテキストはサーバーによって異なります。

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

### ツールエラーのデバッグ

ツールが失敗すると、Inspector に次の情報が表示されます。

以下は説明用のプロトコルエラーです。ツールの失敗によっては、代わりに
ツールの結果が返される場合があります。 `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

一般的なエラーコード：
| コード | 意味 |
|------|---------|
| -32700 | 解析エラー (無効な JSON) |
| -32600 | 無効なリクエスト |
| -32601 | メソッドが見つかりません |
| -32602 | 無効なパラメーター |
| -32603 | 内部エラー |

---

## リソースのテスト

### リソースの一覧表示

URI はリソースを識別します。MIME タイプは、返されるコンテンツの
種類を示します（例： `application/json`.

1. 「 <strong>リソース</strong> 」タブをクリックします
2. Inspector が呼び出します `resources/list`
3. 次の情報が表示されます。
   - リソース URI
   - 名前と説明
   - MIME タイプ

### リソースの読み取り

1. リソースを選択します
2. 「 <strong>リソースを読み取る</strong>
3. 」をクリックします

**返されたコンテンツを確認します:** 説明用の出力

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

## プロンプトのテスト

### プロンプトの一覧表示

1. 「 <strong>プロンプト</strong> 」タブをクリックします
2. Inspector が呼び出します `prompts/list`
3. 利用可能なプロンプトテンプレートを確認します

### プロンプトの取得

1. プロンプトを選択します
2. 必要な引数を入力します
3. 「 <strong>プロンプトを取得</strong>
4. 」をクリックします

---

## メッセージログの分析

メッセージログには MCP プロトコルのメッセージが表示されます。 `2026-07-28` には
`initialize` ハンドシェイクがなく、リクエストが先に必要というわけでもありません。すべてのサーバーは必ず
実装します `server/discover`。クライアントはこれを呼び出してもよく、通常の
リクエストを先に送信してもかまいません。各リクエストにはそれぞれ独自のバージョンと機能が含まれているためです。
において `_meta`.

以下の2つのトランスクリプトは、 **有効な順序の例を2つ示したものであり、**, 規則ではありません
。Inspector やその他のクライアントが従うべき規則ではありません。読みやすさのため、必須のリクエストメタデータや内容を省略した
簡略版です。生のリクエストについては、完全な
[手動 HTTP の例](../08-testing/README.md#manual-testing) を参照してください。

**例 A：このクライアントは最初に機能を確認する.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**例 B：このクライアントは機能確認を省略する.** `tools/list` が最初の最新プロトコルの
リクエストであり、成功します：

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

共通の `first-request-without-discovery` ステップは、共有されている
[3.17 のワイヤートランスクリプト](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) で
実サーバーに対する例 B を確認します。次のコマンドで実行してください：
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### 確認するポイント

- **リクエスト/とレスポンスの組み合わせ**: それぞれの `→` に対応するものがあるはずです `←`
- <strong>エラーメッセージ</strong>: レスポンス内の `"error"` を確認します
- <strong>タイミング</strong>: 大きな遅延がある場合、パフォーマンスの問題が考えられます
- <strong>プロトコルバージョン</strong>: 各リクエストの `_meta` では、サーバーの `supportedVersions`からバージョンが宣言されます。未対応のバージョンの場合はエラーが返されます `-32022`

---

## VS Code との連携

VS Code から直接 Inspector を実行できます。

### launch.json を使う

ビルド済みの [TypeScript の最初のサーバーのサンプル](../01-first-server/solution/typescript/README.md)
を VS Code のワークスペースとして開きます。以下の設定では、その
`build/index.js`を使用します。最初にサンプルをビルドしてください。

まず、新しいランダムな `MCP_INSPECTOR_API_TOKEN` 値を環境変数に設定します
。たとえば、Node.js が利用できるシェルで次のようにします：

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

その環境から VS Code を起動し、タスクと起動設定に
同じ値を引き継がせます。トークンを共有しないでください。

次を `.vscode/launch.json`:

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

### に追加する

タスクを使う `.vscode/tasks.json`:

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

タスクとブラウザーは、環境変数から渡された同じトークンを使用します。タスクでは Inspector 独自のブラウザーウィンドウを
無効にします。その `endsPattern` は Web
サービスの準備完了メッセージを待ちます。トークンとローカル URL は公開しないでください。

---

## よくあるデバッグのシナリオ

### シナリオ 1：サーバーに接続できない

**症状:** Inspector に「切断」または「接続中...」のまま表示される

**確認項目:**
1. ✅ サーバーのコマンドは正しいですか？
2. ✅ すべての依存関係がインストールされていますか？
3. ✅ サーバーのパスは絶対パスですか？それとも現在のディレクトリからの相対パスですか？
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

**症状:** 「ツール」タブに何も表示されない

**考えられる原因:**
1. サーバーの初期化中にツールが登録されていない
2. 起動後にサーバーがクラッシュした
3. `tools/list` ハンドラーが空の配列を返している

**デバッグ手順:**
1. メッセージログで `tools/list` レスポンスを確認します
2. ツールの登録コードにログ出力を追加します
3. 次を確認します： `@mcp.tool()` デコレーターが記述されていること (Python)

### シナリオ 3：ツールがエラーを返す

**症状:** ツール呼び出しがエラーレスポンスを返す

**デバッグ方法:**
1. エラーメッセージを注意深く読みます
2. パラメーターの型がスキーマと一致しているか確認します
3. try/catch を追加し、詳細なエラーメッセージを表示します
4. サーバーログでスタックトレースを確認します

**エラー処理を改善する例:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### シナリオ 4：リソースの内容が空

**症状:** リソースは返されるが、内容が空または null

**確認項目:**
1. ✅ ファイルパスまたは URI が正しい
2. ✅ サーバーにリソースの読み取り権限がある
3. ✅ リソースの内容が正しく返されている

---

## Inspector の高度な機能

### カスタムヘッダー (HTTP および SSE)

これらのコマンドでは仮のトークンを使用しています。実際の認証情報を
コマンドラインに渡さないでください。他のプロセスやシェル履歴から漏れる可能性があります。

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

### Inspector のエラーのスタックトレース

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (または `DEBUG`) を指定すると、Inspector は失敗時に完全なスタックトレースを出力します。サーバーの動作を確認するには、Inspector が Web UI に表示する stderr の出力と、履歴パネルのメッセージを確認してください。

### セッションの記録

Inspector では、後で分析できるようにメッセージログをエクスポートできます。
1. メッセージパネルで「 <strong>ログをエクスポート</strong> 」をクリックします
2. JSON ファイルを保存します
3. 共有する前に、ログから認証情報、トークン、個人データなどの
   機密情報を削除してください。

---

## ベストプラクティス

1. <strong>早い段階から頻繁にテストする</strong> — 問題が起きたときだけでなく、開発中も Inspector を使用する
2. <strong>シンプルに始める</strong> — 複雑なツール呼び出しの前に、基本的な接続をテストする
3. <strong>スキーマを確認する</strong> — 多くのエラーはパラメーターの型の不一致が原因
4. <strong>エラーメッセージを読む</strong> — MCP のエラーは通常、内容が具体的
5. **Inspector を開いたままにする** — 開発中に問題を見つけるのに役立つ

---

## まとめ

Inspector を使うと、サーバーの機能を見つけて呼び出し、
レスポンスを調査できます。このレッスンの例では最新のプロトコルモードを使用してください。

## 理解度を確認する

1. ツールを一覧表示すると、Inspector には何が表示されますか？
2. ローカルでのツール呼び出しが成功すれば、リモートへのデプロイが安全だと証明できますか？

ツール一覧には、サーバーで利用可能なツールが記載されています。呼び出しが成功すれば動作の
確認には役立ちますが、リモートへのデプロイの安全性を証明するものではありません。

## 次のステップ

次は [MCP のセキュリティ](../../02-Security/README.md)に進みます。その後、
[シンプルな認証](../11-simple-auth/README.md),
[と](../../05-AdvancedTopics/mcp-oauth2-demo/README.md)OAuth
[および Microsoft Entra のセキュリティ](../../05-AdvancedTopics/mcp-security-entra/README.md).
に取り組みます。その後、 [テスト](../08-testing/README.md) と
[デプロイ](../09-deployment/README.md).

---

## に戻ります。

- [その他のリソース](https://github.com/modelcontextprotocol/inspector)
- [MCP Inspector の GitHub リポジトリ](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP 仕様 — プロトコルメッセージと JSON-RPC 2.0 仕様](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->