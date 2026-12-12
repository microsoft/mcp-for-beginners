# GitHubワークフローMCPサーバー

Gitのクローン作成とエディターの起動を明示的に許可する方法を学びます。
このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
CPython **3.13.17**, MCP SDK **2.3.0**, オプションのdebugpy **1.8.22**,
およびオプションのInspector **2.18.0**. これらのローカル学習用ツールは、
認証された本番サービスではありません。

これは、 [Lab 4](../../README.md)の実行可能な補助資料です。サーバーは
2つのツールを公開しますが、その副作用を実行するには、オペレーターが明示的に許可する必要があります。
許可リストとは、オペレーターが許可したリポジトリURLの一覧です。

## インストールと実行

PowerShellでこのディレクトリから実行します。

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

エンドポイントは `http://127.0.0.1:3001/mcp`です。stdioクライアントでは、同じ
インタープリターを `src\__init__.py stdio`で使用します。どちらのツールもすぐに一覧表示されますが、
オペレーターが権限を設定するまで、副作用を伴う処理は拒否されます。
終了したら、Ctrl+CでHTTPサーバーを停止します。

uvの場合は、 `UV_PROJECT_ENVIRONMENT` を、次のような短く専用のパスに設定します。
`$env:TEMP\mcp10-github-uv`。コミット済みの推移的依存関係の解決を使用するには、
`uv sync --frozen --extra dev
--python 3.13.17`を実行してから、 `uv run --frozen python src/__init__.py http`.
については [モジュールのセットアップとプラットフォームに関する注意事項](../../../README.md#install-and-test-the-complete-module).

## 特定のワークフローを許可する

環境を変更する前に、リスナーを停止します。自分のターミナルで、
カリキュラムのチェックアウトとは別の、既存の専用ワークスペースを選択します。
読み取り権限のあるHTTPSのGitHubリポジトリを使用します。

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

まず `C:\mcp-workshop` を自分で作成してください。サーバーはワークスペースを選択しません。
macOS/Linuxでは、シェルラッパーではなく、ネイティブのVS Code実行ファイルへの絶対パスを使用します。
Insidersでは `MCP_VSCODE_INSIDERS_EXE` を使用し、
`use_insiders: true` ツール引数を指定します。

| ツール | 引数 | 成功時の構造化された結果 |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | フォルダーとURL |
| `open_in_vscode` | `folder_path`, `use_insiders` | フォルダーとエディター |

クローン作成には、許可リストに完全一致するURLと、新しい相対パスのターゲットフォルダーを指定します。
エディターの起動には、既存の相対パスのフォルダーと、オプションの `use_insiders`.
複数の承認済みリポジトリURLは、カンマ区切りで指定できます。ワイルドカード、
URL内の認証情報、ローカルGit URL、任意のホストは受け付けません。
サブモジュールは再帰的にクローンされません。フォルダーの引数は厳密に
ワークスペース内に解決される必要があります。信頼できないローカルユーザーに、その
ワークスペースへの書き込みアクセスを許可しないでください。パスの検査は、同時進行するファイルシステムの変更に対するサンドボックスではありません。

まず、
[共通のInspector手順](../../../inspector/README.md)を使って、ツールの検出と拒否の動作をテストしてください。実際のクローン作成には、
オペレーターの承認とネットワークアクセスが必要です。エディターの
起動を確認するツール結果が返っても、GUIが表示されたことや、プロジェクトが信頼できることの証明にはなりません。
クローンしたコードを確認し、拡張機能、タスク、またはプロジェクトスクリプトを有効にする前に、VS Codeのワークスペースの信頼を使用してください。
。

## デバッグとテスト

リスナーを停止し、debugpyの下で起動します。

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

VS Codeで環境を選択し、Python Debuggerを使ってポート5678にアタッチします。
MCPクライアントは別途接続してください。Toolkitの自動起動プロファイルはありません。

外部のGitHubやデスクトップでの操作を行わずにツールを実行するには、
[モジュールルートの検証環境](../../../README.md#install-and-test-the-complete-module).
を使用します。モジュールディレクトリから実行します。

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

テストでは、一時的なGitリポジトリ、出力を捕捉するエディタープロセス、および実際のMCP
ツールディスパッチを使用します。GitHubからクローンしたり、カリキュラムのチェックアウトを変更したり、実際のエディターを起動したりすることはありません。
。

## デプロイ上の境界

HTTPはループバックにバインドされ、Hostと/Originが完全一致する許可リストを使用します。 `PORT` を設定すると
変更できます。認証されていないリスナーを公開しないでください。
デスクトップアプリケーションではstdioを優先してください。本番環境での使用には、
[承認と分離の制御](../../../README.md#connect-and-deploy-safely)
が必要です。詳細はモジュールの概要を参照してください。

## トラブルシューティング

- クローン作成が拒否された場合は、URLが
  `MCP_ALLOWED_REPOSITORIES`にあるエントリと完全に一致し、 `MCP_WORKSPACE` が存在することを確認してください。環境変数を変更した後は、サーバーを再起動してください。
  。
- ターゲットがすでに存在する場合は、別の相対パスのフォルダーを選択してください。
  タイムアウトした場合は、再試行する前に、不完全なターゲットがないか確認してください。
- エディターの起動が拒否された場合は、承認内容、 `MCP_ALLOW_EDITOR`,
  ネイティブ実行ファイルのパス、および既存のフォルダーを確認してください。起動を試みても、
  エディターのウィンドウが開いた証明にはなりません。
- ポート3001が使用中の場合は、他のリスナーを停止するか、 `PORT` を設定して、
  クライアントのURLを更新してください。

戻る [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->