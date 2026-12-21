# ステートレスな .NET コア

このレッスンは [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

実際のディスカバリー、リクエストごとのメタデータ、明示的なハンドル、レプリカ間の
認可。HTTP モードを実行する前に [レッスンとローカル限定のIDに関する警告](../../README.md)
を読んでください。

## 前提条件とセットアップ

標準ライブラリのテストランナーには、.NET SDK 10.0.404 と Python 3.13.17 を使用します。
このディレクトリで実行します：

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` と `ModelContextProtocol.AspNetCore` はバージョン
2.4.1 に固定され、対象は `net10.0`です。SDK のサポート下限は 2.0.0 です。このサンプルでは
リポジトリで採用されている、より新しいターゲットを使用しています。コンパイル時には警告をエラーとして扱います。

## 実行

```powershell
dotnet run --no-build -- --client
```

次の内容を確認してください： `Discovered 2026-07-28`、両方のツール名、および次を含む結果が表示されます `guide`.
クライアントはリビジョンを固定し、レガシーへのフォールバックなしで実際のディスカバリーを実行します。

HTTP モードでは、このサーバーを起動したままにします：

```powershell
dotnet run --no-build -- --http
```

別のターミナルで実行します：

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

次を含む JSON の結果を確認してください `guide`。テストでは、作成と
継続処理に異なるレプリカが使われることを検証します。Ctrl+C でサーバーを停止してください。

## 動作確認

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

5 件のテストが成功し、2 つのツールが一覧表示されることを確認してください。テストは独自のサーバーを起動して停止します。
API の出典とエビデンスの制限については、 [レッスン](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->