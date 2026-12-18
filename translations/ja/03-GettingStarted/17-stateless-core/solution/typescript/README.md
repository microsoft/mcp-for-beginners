# TypeScriptのステートレスコア

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

最新のネゴシエーション、呼び出しごとのメタデータ、明示的なハンドル、ラウンドロビン
ルーティングを学びます。実行する前に [レッスンとローカル専用IDに関する警告を](../../README.md)
確認してから、HTTPモードを実行してください。

## 前提条件とセットアップ

標準ライブラリのテストランナーには、Node.js 26.14.0とPython 3.13.17を使用してください。
このディレクトリでは、次のとおりです。

```powershell
npm ci
npm run build
```

モジュラークライアント/サーバー/コアパッケージは2.4.0に、Nodeアダプターは
2.1.2に、Zodは4.6.7に、TypeScriptは6.0.3に固定されています。モジュラーSDKのサポート下限
は2.0.0です。このサンプルでは、リポジトリのより新しいターゲットを使用しています。

この `cross-spawn` overrideは、上流の7.1.1リリースコミットを固定します
`f408280b07671b1c24d22c7282259016da80403a`。これは、リポジトリの規約に従ったもので、
パッチ適用済みのWindowsプロセス起動依存関係に対するものです。npmは
ロックファイルのアーカイブ整合性を検証するため、TLSのバイパスは必要ありません。

## 実行

```powershell
npm run client
```

クライアントは、最新仕様のみを使った自動ネゴシエーションで、実際のSTDIOサーバーをプローブします。
ディスカバリー、2つのツール名、および次を含む結果が表示されます。 `guide`.

HTTPを使う場合は、このサーバーを起動したままにしてください。

```powershell
npm start -- --http
```

別のターミナルで次を実行します。

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

結果に `guide` が含まれていることを確認してください。テストでは、返されたレプリカが作成時のレプリカと異なることを検証します。
Ctrl+Cでサーバーを停止してください。

## 検証

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

次のテストが5件成功することを確認してください。 `test_protocol.py`続いて、次のテストが1件成功し、
共有 `test_transcript.py`と、一覧に2つのツールが表示されます。テストでは
それぞれ独自のサーバーを起動して停止します。APIの出所と証拠の限界については、次の [レッスン](../../README.md#inspector-and-source-provenance).

## サーバーがSTDIOトランスポートをラップする理由

仕様では、サーバーは <strong>必ず</strong> プロトコルバージョンを
実装していないリクエストには `UnsupportedProtocolVersionError` (`-32022`)と応答し、さらに
各リクエストを個別に受理または拒否すると定めています
([プロトコルバージョンのネゴシエーション](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
SDK 2.4.0の `serveStdio` では、接続を開くときにしかバージョンを確認しません。
最初の最新仕様のリクエスト以降は、後続のリクエストを検証せずに通します。

`server.ts` そのため、小さな `VersionCheckedStdio` トランスポートを
`serveStdio`に渡します。これは、 `-32022` 未対応のバージョンを指定する
あらゆるリクエストに対して応答し、それ以外はすべて転送します。共有トランスクリプトの
`unsupported-version` ステップは、これがないと失敗します。HTTPハンドラーはすでに
各リクエストをチェックするため、ラッパーは不要です。
[TypeScript移行カード](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
に詳細が記載されています。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->