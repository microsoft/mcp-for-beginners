# Microsoft Foundry Toolkit で MCP ワークフローを構築する

前の学習レッスン： [モジュール 07：初期導入から得た教訓](../07-LessonsfromEarlyAdoption/README.md).
MCP の概念をブラウザーエージェント、天気サーバー、および
承認済みの Git/エディターワークフローに適用します。
このレッスンの対象は [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

これは <strong>中級者向け</strong> の拡張編です。まず、
MCP クライアント、サーバー、ツールに関する前のレッスンを完了してください。各ラボの所要時間は
**45～90 分**, で、ソフトウェアのセットアップ、ダウンロード、クラウドの
プロビジョニングは含みません。各ラボは前の内容を踏まえて進みます。Inspector ページは
ラボ 2～4 で使用する任意の参考資料です。

エージェント <strong>エージェント</strong> とは、モデルとツールを使って
タスクを実行するアプリケーションです。 <strong>ホスト</strong> はエージェントを実行し、MCP <strong>クライアント</strong> がエージェントを
<strong>サーバー</strong>, に接続します。サーバーはツールなどの機能を公開します。ツールは
操作を実行し、リソースはデータを提供し、プロンプトは再利用可能なメッセージ
テンプレートを提供します。 <strong>デプロイメント</strong> とは、プロバイダーがモデルに付けた名前付きインスタンスです。
たとえば、ブラウザーラボの Python エージェントはホストで、 `mcp.Client` が
クライアント、ブラウザーアダプターがサーバーです。
**stdio** は標準入力と標準出力を介してローカルのクライアントとサーバーを接続します。
Streamable HTTP は代わりに HTTP リクエストを使用します。 `127.0.0.1` は現在の
コンピューターのループバックアドレスであり、パブリックネットワークのアドレスではありません。

## 学習パス

| ラボ | 学習内容 | 実行可能なサンプル |
| --- | --- | --- |
| [1：モデルとエージェントを調べる](lab1/README.md) | デプロイメントを比較し、プロンプトを設計し、ホスト、/クライアント、/サーバーの境界を特定する | UI のみを使うこの演習では MCP サーバーを使用しません |
| [2：ブラウザーエージェントを接続する](lab2/README.md) | ツールを検出し、Chromium を自動操作して、ツール呼び出しをモデルプロバイダー向けに変換する | [ブラウザーアダプターとエージェント](lab2/code/README.md) |
| [3：天気サーバーを構築する](lab3/README.md) | 型付きツール、リソース、プロンプトを公開し、stdio と HTTP をデバッグする | [天気サンプル](lab3/code/weather_mcp/README.md) |
| [4：開発ワークフローを自動化する](lab4/README.md) | GitHub のクローンとエディターの起動を承認し、外部への書き込みなしでテストする | [Git/エディターのサンプル](lab4/code/github_mcp_server/README.md) |

元の [ワークショップ動画](https://youtu.be/r34Csn3rkeQ) とスクリーンショットは
この移行より前のものです。古い Toolkit テンプレートファイルを
再構築するのではなく、チェックイン済みのコードとコマンドを使用してください。

## バージョンと前提条件

再現可能なベースラインは CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, およびオプションの Inspector **2.18.0** と Node.js **26.14.0 LTS**.
モデルプロバイダーとブラウザーライブラリの固定バージョンは、テスト済みの利用可能なバージョンであり、
公開されている最新パッケージだという主張ではありません。

まず Python と Git をインストールします。画面を使う演習では、VS Code、
Python 拡張機能と Python Debugger 拡張機能、および
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot は任意です。既定のブラウザーや
天気フロー、または/自動テストには Azure リソースも認証情報も必要ありません。

**Microsoft Foundry** が現在の製品名です。Toolkit の UI ラベルや
プロバイダーの利用可否は、拡張機能のバージョンとアカウントによって異なります。モデルの
デプロイメント名はお使いのリソース固有のものです。古いスクリーンショットにあるモデル名で
代用しないでください。オプションのエージェントは、
[Microsoft Foundry Models の Azure OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
を `/openai/v1/`使用し、廃止された GitHub Models エンドポイントや古いプレビュー API は使用しません。

## モジュール全体をインストールしてテストする

このディレクトリから PowerShell コマンドを実行します。短い仮想環境の
パスにすると、Windows の従来の最大パス長制限を回避できます。 `pywin32` 依存関係で。
別のプロジェクトのインタープリターを再利用せず、新しい環境を使用してください。

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

失敗なしでテストが実行されることを確認してください。エージェントの既定の実行では
Chromium が起動し、同梱ページに移動して、 `resultType: "complete"` を
`structuredContent.title` に設定した状態で `MCP browser lesson`を出力します。モデルは呼び出しません。
macOS または/Linux では、 `python3`を使用します。短いパス（例： `/tmp/mcp10-env`）と、その
環境の `bin/python`を使用してください。Playwright の Linux システム要件には
`python -m playwright install --with-deps chromium`.

コミット済みのロックファイルには、依存関係の正確なバージョンとハッシュが記録されています。pip の代わりに、
uv をインストールして **0.13.10** 次を実行することもできます。

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

これらはソースから実行するレッスンであり、インストール済みの Python ディストリビューションではありません。パッケージ
ホストを利用できない場合は、承認済みのミラーを使うか、TLS の
問題を解決してください。証明書検証を無効にしないでください。
[Inspector のセットアップ](inspector/README.md) で、任意のソースビルド手順を確認してください。

### 依存関係を変更する

次を `pyproject.toml`, `uv.lock`と `requirements.lock` 同期させてください。依存関係を
意図的に変更した後は、ドキュメントに記載されたバージョンの uv を使用して、このディレクトリから
両方のロックファイルを再生成します。

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

必要に応じて、上記のバージョンベースラインを更新してください。Sample 検証ワークフローでは、マニフェストが
と一致すること、またハッシュ検証済みの `uv.lock` 要件が固定されたエクスポートと一致することを確認します。続いて、ドキュメントに記載された
2 つのインストール方法を、それぞれ別のクリーンな環境でテストします。テストにはローカル HTTP クライアントと
サーバーのテスト、およびブラウザーエージェントの既定のローカルページフローが含まれます。これらのチェックでは、/テスト
オプションのライブモデルアクセス、Azure サインイン、外部への GitHub 書き込みは検証しません。
これらのチェックでは、

## 接続の仕組みを理解する

この例では、検出によってクライアントはサーバーの識別情報、
サポートされるバージョン、機能を確認できます。クライアントは
`Client(..., mode="2026-07-28")` に続けて
`client.session.send_discover("2026-07-28")`を使用し、型付きレスポンスを検証して、
それを採用します。これにより、明示的なバージョン指定モードで設定される合成検出キャッシュを迂回します。
通知されたバージョンを確認し、
への `initialize`フォールバックは行いません。SDK 2.3.0 はリクエストごとのバージョン、クライアント機能、
識別情報メタデータ、HTTP `Mcp-Method`/`Mcp-Name` ヘッダー、サーバー識別情報、
キャッシュヒント、および `resultType`を処理します。各 HTTP リクエストは自己完結しており、
この例では `Mcp-Session-Id`、再開可能な SSE、または暗黙的な接続状態は使用しません。

テストでは、ツール、リソース、プロンプトに関する SDK のルートを検証します。
合成天気データ、一時的なローカル Git リポジトリ、記録されたエディターの呼び出し、
およびシミュレートされたプロバイダーの応答を使用します。GitHub
リポジトリの作成、エディターの起動、Azure へのデプロイ、モデル利用料金の発生はありません。

## 安全に接続してデプロイする

デスクトップツールには stdio を推奨します。HTTP のバインド先は `127.0.0.1`のみです。Host と/Origin の
許可リストが有効になっています。クラウドでホストされたエージェントから、ローカルのループバック
アドレスにはアクセスできません。ラボの HTTP サーバーには認証機能がなく、本番用
サービスではありません。パブリックトンネル経由で公開したり、バインドアドレスを
に変更したり `0.0.0.0` して、手っ取り早く済ませないでください。

本番環境では、TLS、オーディエンス制約付きトークンを使った MCP 認可、
ユーザーごとのツール権限、明示的な Origin 許可リスト、クォータ、タイムアウト、
および分離されたワーカーを実装してください。プロバイダーの認証情報を MCP サーバーに転送したり、
サーバーの/ページ上のテキストを、変更操作を実行する権限として受け入れたりしないでください。デプロイ前に
[MCP セキュリティのベストプラクティス](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
を確認してください。

## トラブルシューティング

- もし `python --version` が 3.13.17 でない場合は、そのバージョンをインストールし、ロックファイルをインストールする前に
  環境を作り直してください。
- Chromium がインストールされていない場合は、同じ `playwright install chromium` コマンドを、
  エージェントの実行に使用する `$python` インタープリターで再実行してください。
- ポート 3001 がすでに使用中の場合は、次のサーバーを起動する前に、別のサーバーを停止するか、
  を設定して `PORT` クライアントの URL を更新してください。
- もし `server/discover` がタイムアウトする場合は、Python のバージョン、環境、
  サーバーエラーを確認してください。検出が完了するまでは実行成功とはみなされません。
- フィクスチャを使ったテストでは、ライブプロバイダー、GitHub のクローン、
  デスクトップホストが動作することは確認できません。各ラボの任意のライブ手順は別途実行してください。

## 次のステップ

まずは [ラボ 1](lab1/README.md)から始めてください。ラボ 4 の後は、
[モジュール 11：MCP サーバー実践ラボに進みます](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->