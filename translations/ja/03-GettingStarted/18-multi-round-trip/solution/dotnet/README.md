# .NET での複数回のラウンドトリップ入力

このレッスンでは [MCP 仕様 2026-07-28 を対象としています](https://modelcontextprotocol.io/specification/2026-07-28).

学ぶ内容： `InputRequiredException`、時間制限付きの保護状態、および SDK の
エリシテーションハンドラー（ユーザーに実際の判断を求めるもの）。次の
[ID とリプレイの境界](../../README.md#protect-continuation-state).

## 前提条件とセットアップ

標準ライブラリのテストランナーには .NET SDK 10.0.404 と Python 3.13.17 を使用します。
このディレクトリで：

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` と `ModelContextProtocol.AspNetCore` は次のバージョンに固定されています：
2.4.1 で、ターゲットは `net10.0`です。SDK のサポート下限は 2.0.0 です。このサンプルでは
リポジトリのより新しいターゲットを使用します。コンパイルでは警告をエラーとして扱います。

## 実行

```powershell
dotnet run --no-build -- --client
```

次の結果になることを確認します： `input_required: original request has ended`。入力します `brief` ときに
入力を求められたら、次の結果を確認します： `complete: brief note about MCP`。次を指定して繰り返します： `decline`
または `cancel`を指定すると、注記は表示されないはずです。SDK は状態をエコーし、次の場合にのみ再試行します：
ハンドラーがユーザーの判断を返した後。

HTTP の場合は、このサーバーを起動したままにします：

```powershell
dotnet run --no-build -- --http
```

別のターミナルで：

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

やり取りは同じです。Ctrl+C でサーバーを停止します。

## 確認

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

5 件のテストが成功し、次の `preview_note` ツールが表示されることを確認します。テストはそれぞれ独自のサーバーを起動・停止します。
Inspector は検出を確認し、SDK クライアントのテストでは
一連のラウンドトリップ全体を実行します。 [API のソースと検証資料](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->