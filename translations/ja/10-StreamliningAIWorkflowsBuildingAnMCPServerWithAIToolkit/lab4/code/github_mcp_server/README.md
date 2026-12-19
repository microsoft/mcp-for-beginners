# GitHub ワークフロー MCP サーバー

Git クローンとエディター起動に対する明示的な承認について学びます。
このレッスンの対象は [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
CPython **3.13.17**, MCP SDK **2.3.0**, 任意の debugpy **1.8.22**,
および任意の Inspector **2.18.0**. これらのローカル学習用ツールは
認証済みの本番サービスではありません。

これは [Lab 4](../../README.md)の実行可能な補足資料です。サーバーは
2つのツールを公開しますが、その副作用を実行するにはオペレーターの明示的な承認が必要です。
許可リストとは、オペレーターが許可するリポジトリ URL の集合です。

## インストールと実行

PowerShell でこのディレクトリから実行します：

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

エンドポイントは `http://127.0.0.1:3001/mcp`です。stdio クライアントでは、同じ
インタープリターを使って `src\__init__.py stdio`実行します。両方のツールはすぐに一覧表示されますが、
オペレーターが権限を設定するまでは副作用が拒否されます。
完了したら、Ctrl+C で HTTP サーバーを停止します。

uv では、 `UV_PROJECT_ENVIRONMENT` 短い専用パス（たとえば
`$env:TEMP\mcp10-github-uv`）に設定します。コミット済みの推移的依存関係の解決を使うには、
`uv sync --frozen --extra dev
--python 3.13.17`を実行し、その後 `uv run --frozen python src/__init__.py http`.
を参照してください。 [モジュールのセットアップとプラットフォームに関する注意事項](../../../README.md#install-and-test-the-complete-module).

## 特定のワークフローを承認する

環境を変更する前にリスナーを停止します。自分のターミナルで、
カリキュラムのチェックアウト先とは別の、既存の専用ワークスペースを選択します。
読み取り権限のある HTTPS GitHub リポジトリを使用します：

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

まず `C:\mcp-workshop` を自分で作成してください。サーバーはワークスペースを選択しません
および/では、シェルラッパーではなく絶対パスのネイティブ VS Code 実行ファイルを使用します。
Insiders では `MCP_VSCODE_INSIDERS_EXE` と
`use_insiders: true` ツール引数を指定します。

| ツール | 引数 | 成功時の構造化された結果 |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | フォルダーと URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | フォルダーとエディター |

クローン作成には、許可リストに完全一致する URL と、新しい相対ターゲットフォルダーを指定します。
エディターの起動には既存の相対フォルダーと、任意の `use_insiders`.
承認済みのリポジトリ URL は複数指定でき、カンマで区切ります。ワイルドカード、
URL 内の認証情報、ローカル Git URL、任意のホストは受け付けません。
サブモジュールは再帰的にクローンされません。フォルダーのパスは厳密に
ワークスペース内に収まる必要があります。パスのチェックは、同時進行するファイルシステムの変更に対するサンドボックスではありません。
そのワークスペースへの書き込みアクセスを、信頼できないローカルユーザーに許可しないでください。

まず、ツールの検出と拒否動作を
[共通の Inspector 手順](../../../inspector/README.md)でテストしてください。実際のクローン作成には、
オペレーターの承認とネットワークアクセスが必要です。ツールの結果でエディターの起動が確認されても、
GUI が表示されたことや、プロジェクトが信頼できることの証明にはなりません。
クローンしたコードを確認し、拡張機能、
タスク、プロジェクトスクリプトを有効にする前に VS Code Workspace Trust を使用してください。

## デバッグとテスト

リスナーを停止し、debugpy の下で起動します：

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

VS Code で環境を選択し、Python Debugger を使ってポート 5678 に接続します。
MCP クライアントは別途接続してください。Toolkit の自動起動プロファイルはありません。

外部の GitHub 操作やデスクトップ操作を行わずにツールを実行するには、
[モジュールルートの検証環境](../../../README.md#install-and-test-the-complete-module).
を使います。モジュールのディレクトリから実行します：

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

テストでは一時的な Git リポジトリ、捕捉したエディタープロセス、実際の MCP
ツールディスパッチを使用します。GitHub からクローンしたり、カリキュラムのチェックアウト先を変更したり、
実際のエディターを起動したりすることはありません。

## デプロイの境界

HTTP はループバックにバインドし、厳密な Host/Origin 許可リストを適用します。変更するには、 `PORT` を設定し、
すべてのクライアント URL も更新してください。認証されていないリスナーを公開しないでください。
デスクトップアプリケーションでは stdio を優先してください。本番環境での使用には、
[モジュールの概要で説明されている承認と分離の](../../../README.md#connect-and-deploy-safely)
制御が必要です。

## トラブルシューティング

- クローン作成が拒否された場合は、URL が
  `MCP_ALLOWED_REPOSITORIES`内のエントリと完全に一致し、 `MCP_WORKSPACE` が存在することを確認してください。サーバーを
  環境変数を変更した後に再起動してください。
- ターゲットがすでに存在する場合は、別の相対フォルダーを選択してください。タイムアウト後は、
  再試行する前に、途中まで作成されたターゲットがあれば確認してください。
- エディターの起動が拒否された場合は、承認、 `MCP_ALLOW_EDITOR`,
  ネイティブ実行ファイルのパス、既存のフォルダーを確認してください。起動を試みても、
  エディターのウィンドウが開いた証明にはなりません。
- ポート 3001 が使用中の場合は、別のリスナーを停止するか、 `PORT` を設定し、
  クライアント URL を更新してください。

次に戻る： [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->