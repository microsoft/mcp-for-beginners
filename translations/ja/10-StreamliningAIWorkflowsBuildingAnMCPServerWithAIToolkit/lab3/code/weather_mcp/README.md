# Weather MCP サーバー

型付きツール、リソース、プロンプトについて学びます。
このレッスンの対象は [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
CPython を使用します **3.13.17**, MCP SDK **2.3.0**, 任意の debugpy **1.8.22**,
および任意の Inspector **2.18.0**. 天気データは決定論的なフィクスチャであり、
ライブ予報ではありません。外部の天気アカウントは必要ありません。

これは [Lab 3](../../README.md)の実行可能な補助教材です。ツールが
天気を検索し、リソースがフィクスチャについて説明し、プロンプトがモデルへの
再利用可能なリクエストを提供します。

## インストールと実行

PowerShell でこのディレクトリから実行します：

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

サーバーを起動したままにしてください。エンドポイントは `http://127.0.0.1:3001/mcp`.
代わりに stdio を使う場合は、 `& $python .\src\__init__.py stdio` を MCP
クライアント経由で実行します。stdout はプロトコルメッセージ専用です。終了したら HTTP サーバーを Ctrl+C で停止してください。
完了したら Ctrl+C を押します。

uv の場合は、 `UV_PROJECT_ENVIRONMENT` などの短い専用パスに設定します
`$env:TEMP\mcp10-weather-uv`。コミット済みの推移的依存関係の解決結果を使うには、
`uv sync --frozen --extra dev
--python 3.13.17`を実行し、その後 `uv run --frozen python src/__init__.py http`.
モジュールの [セットアップとプラットフォームに関する注意事項](../../../README.md#install-and-test-the-complete-module).

## すべての機能を試す

古い Inspector 2.0 の依存関係バンドルを [共通の Inspector セットアップ](../../../inspector/README.md) に従って
インストールしないでください。任意のものであり、
サーバーの実行時依存関係には含まれません。

| 操作 | 入力 | 期待される結果 |
| --- | --- | --- |
| `server/discover` | 引数なし | 次を含む `2026-07-28` およびサーバーの識別情報 |
| `tools/list` | 引数なし | `get_weather` 入力スキーマと出力スキーマを含む |
| `tools/call` | `get_weather`、シアトル | `temperature_c: 21`, `condition: Sunny`、および合成データのソース |
| `resources/read` | `weather://guide` | フィクスチャデータについて説明 |
| `prompts/get` | `weather_report`、シアトル | 合成データに関する注意 |

リソースとプロンプトは、読み取る前に一覧表示してください。場所が空の場合は、
次を含むツール結果が返されます `isError: true`。リソースが見つからない場合は、JSON-RPC エラー
`-32602`となります。SDK は必須の `resultType`、識別情報メタデータ、および
キャッシュヒントを、独自のプロトコルシリアライゼーションなしで提供します。

Agent Builder では、ローカルの Streamable HTTP エンドポイントを手動で追加し、
利用可能な任意のデプロイメントを選択してください。 `.aitk` 設定や自動
接続は提供されません。クラウドでホストされたエージェントは、ループバックサーバーにアクセスできません。

## デバッグとテスト

既存のリスナーを停止し、VS Code でこの環境を選択して、次を起動します：

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Python Debugger を `127.0.0.1:5678`にアタッチし、 `get_weather`,
にブレークポイントを設定して、Inspector を別途接続します。事前設定済みの複合起動
プロファイルはありません。自動検証を行う場合は、
[モジュールルートのテスト環境](../../../README.md#install-and-test-the-complete-module),
をインストールしてから、モジュールディレクトリで次を実行します：

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

テストでは、実際の SDK を介して天気ツール、リソース、プロンプトを検証します。
ビジュアルデバッグと Agent Builder への接続には、対話形式での確認が必要です。

## HTTP を安全に設定する

起動前に `PORT` を設定して別のポートを選択し、クライアント URL を更新します。
サーバーが受け入れるのは、対応するループバックの Host/と Origin のみです。
認証機能はありません。トンネル経由で公開したり、パブリックアドレスにバインドしたりしないでください。
本番環境での認可、TLS、分離、ユーザーごとの権限については、
を参照してください： [デプロイ境界](../../../README.md#connect-and-deploy-safely).

## トラブルシューティング

- ポート 3001 が使用中でリスナーを起動できない場合は、別の
  サーバーを停止するか、 `PORT` を設定してクライアント URL を更新してください。
- Inspector が接続できない場合は、サーバーが起動していること、および
  ループバック URL には HTTP を、Python コマンドには stdio を選択したことを確認してください。
- ツールで場所が無効と報告された場合は、空白ではない 120 文字以下の
  文字列を指定してください。リソースが見つからない場合はプロトコルエラーであり、天気データではありません。

戻る： [Lab 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->