# TypeScriptでの複数ラウンドトリップ入力

このレッスンは [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

型付きのelicitationヘルパー、署名付き状態、明示的なユーザー入力、新しいIDでの再試行を学びます。
を使います。 [IDとリプレイの境界](../../README.md#protect-continuation-state).

## 前提条件とセットアップ

標準ライブラリのテストランナーにはNode.js 26.14.0とPython 3.13.17を使用します。
このディレクトリでは、次のようになっています。

```powershell
npm ci
npm run build
```

モジュラークライアント/サーバー/コアパッケージは2.4.0に固定されており、Nodeアダプターは
2.1.2、Zodは4.6.7、TypeScriptは6.0.3に固定されています。モジュラーSDKのサポート下限
は2.0.0です。このサンプルでは、リポジトリのより新しいターゲットを使用しています。

この `cross-spawn` 上流の7.1.1リリースコミットを固定し
`f408280b07671b1c24d22c7282259016da80403a`、リポジトリの慣例に従って
パッチ適用済みのWindowsプロセス起動依存関係を指定しています。npmはロックファイルのアーカイブ整合性を検証するため、TLSのバイパスは不要です。
ロックファイルのアーカイブ整合性を検証するため、TLSのバイパスは不要です。

## 実行

```powershell
npm run client
```

次の結果を確認してください `input_required: original request has ended`。 `brief` を入力します
入力を求められたら、 `complete:` content配列には次の内容が含まれます `brief note about MCP`.
次を使って繰り返します `decline` または `cancel`。注記のないエラー結果になることを確認してください。

HTTPの場合は、このサーバーを起動したままにします。

```powershell
npm start -- --http
```

別のターミナルで次を実行します。

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

操作は同じです。Ctrl+Cでサーバーを停止します。

## 検証

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

5つのテストがすべて成功し、 `preview_note` ツールが表示されることを確認してください。テストはそれぞれ独自のサーバーを起動・停止します。
Inspectorで検出を確認し、SDKクライアントのテストでラウンドトリップ全体を検証します。
詳しくは、 [APIのソースとエビデンス](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->