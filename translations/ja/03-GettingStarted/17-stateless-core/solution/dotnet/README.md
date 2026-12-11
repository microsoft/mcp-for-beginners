# .NETによるステートレスなコア

このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

実際のディスカバリー、リクエストごとのメタデータ、明示的なハンドル、レプリカ間の
認可を学びます。実行する前に、 [レッスンとローカル限定のIDに関する警告](../../README.md)
を読んでください。

## 前提条件とセットアップ

標準ライブラリのテストランナーには、.NET SDK 10.0.404 と Python 3.13.17 を使用します。
このディレクトリでは、

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` と `ModelContextProtocol.AspNetCore` が次のバージョンに固定されています
2.4.1で、ターゲットは `net10.0`です。.NET SDKのサポート下限は2.0.0です。このサンプルでは
より新しいリポジトリのターゲットを使用します。コンパイル時に警告をエラーとして扱います。

## 実行

```powershell
dotnet run --no-build -- --client
```

次の結果を確認してください： `Discovered 2026-07-28`、両方のツール名、および次を含む結果 `guide`.
クライアントはリビジョンを固定し、レガシーへのフォールバックなしで実際のディスカバリーを実行します。

HTTPの場合は、このサーバーを起動したままにしてください：

```powershell
dotnet run --no-build -- --http
```

別のターミナルで：

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

次を含むJSON結果を確認してください `guide`。テストでは、作成と
継続処理で異なるレプリカが使用されることを検証します。Ctrl+Cでサーバーを停止します。

## 検証

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

5つのテストが成功し、2つのツールが一覧表示されることを確認してください。テストはそれぞれ独自のサーバーを起動・停止します。
APIの出典と証拠の限界については、 [レッスンを参照してください](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->