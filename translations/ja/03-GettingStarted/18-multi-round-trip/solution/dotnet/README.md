# .NETによる複数往復入力

このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

学習するのは `InputRequiredException`、時間制限付きの保護された状態、およびSDK
で、実際のユーザーの判断を求めるelicitationハンドラーです。
[IDと再生の境界](../../README.md#protect-continuation-state).

## 前提条件とセットアップ

標準ライブラリのテストランナーには、.NET SDK 10.0.404とPython 3.13.17を使用してください。
このディレクトリで、次を実行します。

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` と `ModelContextProtocol.AspNetCore` は2.4.1に固定されています。
2.4.1で、対象は `net10.0`です。SDKのサポート下限は2.0.0です。このサンプルでは
リポジトリのより新しいターゲットを使用しています。コンパイル時には警告をエラーとして扱います。

## 実行

```powershell
dotnet run --no-build -- --client
```

次のようになることを確認してください `input_required: original request has ended`。入力 `brief` を求められたら、
続いて次の結果を確認してください `complete: brief note about MCP`で繰り返してください `decline`
または `cancel`を指定しても注記は表示されません。SDKは状態をエコーし、次の場合にのみ再試行します。
ハンドラーがユーザーの判断を返した後。

HTTPの場合は、このサーバーを起動したままにします。

```powershell
dotnet run --no-build -- --http
```

別のターミナルで、次を実行します。

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

同じように操作できます。Ctrl+Cでサーバーを停止します。

## 検証

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

5つのテストがすべて成功し、 `preview_note` ツールが表示されることを確認してください。テストはそれぞれ独自のサーバーを起動して停止します。Inspectorでディスカバリーを確認し、SDKクライアントのテストで
完全なラウンドトリップを実行します。
こちらを参照してください： [APIソースと証拠](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->