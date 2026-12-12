# Microsoft Foundry ToolkitでMCPワークフローを構築する

前の学習レッスン： [モジュール07：早期導入から学んだこと](../07-LessonsfromEarlyAdoption/README.md).
MCPの概念をブラウザーエージェント、天気サーバー、および
認可されたGit/エディターのワークフローに応用します。
このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

これは <strong>中級者向け</strong> の拡張編です。まず、
MCPクライアント、サーバー、ツールに関する前のレッスンを完了してください。各ラボの所要時間は
**45～90分**, で、ソフトウェアのセットアップ、ダウンロード、クラウドの
プロビジョニングにかかる時間は含みません。各ラボは前の内容を踏まえて進みます。Inspectorのページは
ラボ2～4で使用する任意の参考資料です。

「 <strong>エージェント</strong> 」とは、モデルとツールを使用して
タスクを実行するアプリケーションです。 <strong>ホスト</strong> はエージェントを実行し、MCP <strong>クライアント</strong> がエージェントを
<strong>サーバー</strong>, に接続します。サーバーはツールなどの機能を公開します。ツールは
操作を実行し、リソースはデータを提供し、プロンプトは再利用可能なメッセージ
テンプレートを提供します。 <strong>デプロイメント</strong> とは、プロバイダーに登録されたモデルの名前付きインスタンスです。
たとえば、ブラウザーラボのPythonエージェントがホストで、 `mcp.Client` が
クライアント、ブラウザーアダプターがサーバーです。
**stdio** は標準入力と標準出力を介してローカルクライアントとサーバーを接続します。
Streamable HTTPでは代わりにHTTPリクエストを使用します。 `127.0.0.1` は現在の
コンピューターのループバックアドレスであり、パブリックネットワークアドレスではありません。

## 学習パス

| ラボ | 学習内容 | 実行可能なサンプル |
| --- | --- | --- |
| [1：モデルとエージェントを調べる](lab1/README.md) | デプロイメントを比較し、プロンプトを設計し、ホストと/クライアント、/サーバーの境界を特定する | UIのみを使用するこの演習ではMCPサーバーを使用しません |
| [2：ブラウザーエージェントを接続する](lab2/README.md) | ツールを見つけ、Chromiumを自動化し、ツール呼び出しをモデルプロバイダー向けに変換する | [ブラウザーアダプターとエージェント](lab2/code/README.md) |
| [3：天気サーバーを構築する](lab3/README.md) | 型付きツール、リソース、プロンプトを公開し、stdioとHTTPをデバッグする | [天気サンプル](lab3/code/weather_mcp/README.md) |
| [4：開発ワークフローを自動化する](lab4/README.md) | GitHubのクローンとエディターの起動を認可し、外部への書き込みなしでテストする | [Git/エディターのサンプル](lab4/code/github_mcp_server/README.md) |

元の [ワークショップ動画](https://youtu.be/r34Csn3rkeQ) とスクリーンショットは
この移行より前のものです。古いToolkitテンプレートファイルを再現するのではなく、
チェックイン済みのコードとコマンドを使用してください。

## バージョンと前提条件

再現可能なベースラインはCPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, および任意のInspector **2.18.0** （Node.js **26.14.0 LTS**.
を使用）です。モデルプロバイダーとブラウザーライブラリのバージョン固定は、
テストで利用できたバージョンであり、公開済みの最新パッケージであることを示すものではありません。

まずPythonとGitをインストールします。画面を使う演習では、VS Code、
PythonおよびPython Debugger拡張機能、さらに
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
をインストールしてください。GitHub Copilotは任意です。既定のブラウザー／
天気フロー/や自動テストには、Azureリソースも資格情報も必要ありません。

**Microsoft Foundry** が現在の製品名です。ToolkitのUIラベルや
プロバイダーの利用可否は、拡張機能のバージョンとアカウントによって異なります。モデル
デプロイメント名は自分のリソースに属するものです。古いスクリーンショットにあるモデル名で
置き換えないでください。任意のエージェントでは、
[Microsoft Foundry ModelsのAzure OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
を `/openai/v1/`使用します。廃止されたGitHub Modelsエンドポイントや古いプレビューAPIではありません。

## モジュール全体をインストールしてテストする

このディレクトリから次のPowerShellコマンドを実行します。仮想環境のパスは短くして、
Windowsの従来の最大パス長制限を回避します。 `pywin32` 依存関係。
他のプロジェクトのインタープリターを再利用せず、新しい環境を使用してください。

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

テストが1件以上実行され、失敗がないことを確認します。エージェントを既定の設定で実行すると、
Chromiumが起動し、同梱のページに移動して、 `resultType: "complete"` を
`structuredContent.title` と等しい `MCP browser lesson`と出力します。モデルは呼び出しません。
macOSや/Linuxでは、 `python3`を使用し、 `/tmp/mcp10-env`のような短いパスを指定して、
その環境の `bin/python`を使用してください。PlaywrightのLinuxシステム前提条件のインストールが必要になる場合があります。
`python -m playwright install --with-deps chromium`.

コミット済みのロックファイルには、依存関係の正確なバージョンとハッシュが記録されています。pipの
代わりにuvを **0.13.10** インストールして、次のコマンドを実行することもできます。

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

これらはインストール済みのPythonディストリビューションではなく、ソースから実行するレッスンです。
パッケージホストを利用できない場合は、承認済みのミラーを使用するか、TLSの
問題を解決してください。証明書検証を無効にしないでください。
[Inspectorのセットアップ](inspector/README.md) では、任意のソースビルド方法を説明しています。

### 依存関係の変更

次の項目を `pyproject.toml`, `uv.lock`および `requirements.lock` と同期させてください。依存関係を
意図的に変更した後は、ドキュメントに記載されたバージョンのuvを使い、このディレクトリから
両方のロックファイルを再生成します。

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

必要に応じて、上記のバージョンベースラインを更新してください。Sample検証ワークフローでは、
マニフェストが `uv.lock` と一致すること、およびハッシュ検証済みの
requirementsが固定されたエクスポートと一致することを確認します。次に、ドキュメントに記載された
両方のインストール方法を、それぞれ別のクリーンな環境でテストします。テストにはローカルHTTPクライアント／/サーバー
のテストと、ブラウザーエージェントの既定のローカルページフローが含まれます。これらのチェックでは、
任意のライブモデルへのアクセス、Azureへのサインイン、外部GitHubへの書き込みは検証しません。

## 接続の仕組みを理解する

これらの例では、クライアントはディスカバリーを通じて、サーバーの識別情報、
サポートされるバージョン、機能を確認します。クライアントは
`Client(..., mode="2026-07-28")` を使用してから
`client.session.send_discover("2026-07-28")`、型付きの応答を検証し、
それを採用します。これにより、明示的なバージョンモードで設定される合成ディスカバリーキャッシュを経由しません。
通知されたバージョンを確認し、
へのフォールバックは `initialize`行いません。SDK 2.3.0は、リクエストごとのバージョン、クライアント機能、
識別情報のメタデータ、HTTP `Mcp-Method`/`Mcp-Name` ヘッダー、サーバー識別情報、
キャッシュヒント、および `resultType`を処理します。各HTTPリクエストは自己完結しており、
この例では `Mcp-Session-Id`、再開可能なSSE、暗黙的な接続状態は使用しません。

テストでは、ツール、リソース、プロンプトに関するSDKのルートを実行します。
テストには、合成した天気情報、一時的なローカルGitリポジトリ、捕捉したエディター呼び出し、
およびシミュレートされたプロバイダー応答を使用します。GitHubリポジトリの作成、
エディターの起動、Azureへのデプロイ、モデル利用料の発生はありません。

## 安全に接続してデプロイする

デスクトップツールにはstdioを優先してください。HTTPは次のアドレスにのみバインドします： `127.0.0.1`。Hostと/Originの
許可リストが有効になっています。クラウドでホストされたエージェントは、ローカルのループバック
アドレスにアクセスできません。このラボのHTTPサーバーには認証機能がなく、本番用の
サービスではありません。パブリックトンネルを介して公開したり、バインドアドレスを
に `0.0.0.0` 変更して回避したりしないでください。

本番環境では、TLS、オーディエンス制約付きトークンを用いたMCP認可、ユーザーごとのツール権限、
明示的なオリジン許可リスト、クォータ、タイムアウト、
および分離されたワーカーを実装してください。プロバイダーの資格情報をMCPサーバーに転送したり、
サーバーの/ページテキストを変更操作の実行権限として受け入れたりしないでください。デプロイ前に
[MCPセキュリティのベストプラクティス](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
を確認してください。

## トラブルシューティング

- が `python --version` 3.13.17でない場合は、そのバージョンをインストールし、ロックファイルをインストールする前に
  環境を再作成してください。
- Chromiumがインストールされていない場合は、エージェントの実行に使ったものと同じ `playwright install chromium` インタープリターを使って
  コマンドを `$python` 再実行してください。
- ポート3001がすでに使用中の場合は、次のサーバーを起動する前に他のサーバーを停止するか、
  を設定して `PORT` クライアントURLを更新してください。
- が `server/discover` タイムアウトする場合は、Pythonのバージョン、環境、サーバーのエラーを確認してください。
  ディスカバリーが完了するまでは実行が成功したことになりません。
- フィクスチャを使うテストでは、ライブプロバイダー、GitHubのクローン、
  デスクトップホストが動作することは確認できません。各ラボの任意のライブ手順を個別に実施してください。

## 次のステップ

まずは [ラボ1](lab1/README.md)から始めてください。ラボ4の後は、
[モジュール11：MCPサーバー実践ラボ](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->