# TypeScriptによるステートレスなコア

このレッスンは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

最新のネゴシエーション、呼び出しごとのメタデータ、明示的なハンドル、ラウンドロビン
ルーティングについて学びます。実行前に [レッスンとローカル専用IDに関する警告](../../README.md)
を読んでから、HTTPモードを実行してください。

## 前提条件とセットアップ

標準ライブラリのテストランナーには、Node.js 26.14.0とPython 3.13.17を使用してください。
このディレクトリでは、次のとおりです。

```powershell
npm ci
npm run build
```

モジュラークライアント/サーバー/コアパッケージのバージョンは2.4.0に固定され、Nodeアダプターは
2.1.2、Zodは4.6.7、TypeScriptは6.0.3に固定されています。モジュラーSDKのサポート下限
は2.0.0です。このサンプルでは、リポジトリのより新しい対象バージョンを使用しています。

この `cross-spawn` オーバーライドにより、上流の7.1.1リリースコミットに固定されます
`f408280b07671b1c24d22c7282259016da80403a`。これは、パッチ適用されたWindowsのプロセス起動依存関係に関するリポジトリの慣例に従っています
。npmはロックファイルのアーカイブ整合性を検証するため、TLSのバイパスは必要ありません。
。

## 実行

```powershell
npm run client
```

クライアントは、最新の機能のみを使った自動ネゴシエーションで、実際のSTDIOサーバーをプローブします。
ディスカバリー、2つのツール名、および結果に含まれる `guide`.

HTTPの場合は、このサーバーを起動したままにします。

```powershell
npm start -- --http
```

別のターミナルで実行します。

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

結果に `guide` が含まれることを確認します。テストでは、返されたレプリカが作成時のレプリカと異なることを検証します
。Ctrl+Cでサーバーを停止してください。

## 検証

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

から5つのテストが合格し `test_protocol.py`、続いて
共有の `test_transcript.py`から1つのテストが合格し、2つのツールが一覧表示されることを確認します。テストはそれぞれ独自のサーバーを起動して停止します。
APIの出典とエビデンスの限界については、 [レッスン](../../README.md#inspector-and-source-provenance).

## サーバーがstdioトランスポートをラップする理由

仕様では、サーバーは <strong>必ず</strong> 自身が実装していないプロトコルバージョンのリクエストに対して
で応答し、さらに `UnsupportedProtocolVersionError` (`-32022`)、
各リクエストを個別に受け入れるか拒否すると定められています
([プロトコルバージョンのネゴシエーション](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
SDK 2.4.0の `serveStdio` では、接続の開始時にしかバージョンを確認しません。
最初の最新バージョンのリクエスト以降は、後続のリクエストをチェックせずにそのまま渡します。

`server.ts` そのため、小さな `VersionCheckedStdio` トランスポートを
`serveStdio`に渡します。また、 `-32022` 未サポートのバージョンを指定するリクエストには
を返し、それ以外はすべて転送します。共有トランスクリプトの
`unsupported-version` ステップは、これがないと失敗します。HTTPハンドラーはすべての
リクエストをすでに確認するため、ラッパーは必要ありません。
[TypeScript移行カード](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
に詳細が記載されています。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->