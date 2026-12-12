# モジュール02の移行に関する証拠

確認日： **2026年12月3日 (UTC)**. このレポートの対象は、英語版の
モジュール02のレッスンと `samples/cimd-dcr-auth`であり、カリキュラム全体ではありません。
この移行は、別個の依存関係更新（
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
）を基礎としています。このプルリクエストを統合、変更、置き換えるものではありません。

## 対象と情報源

- プロトコル： [MCP `2026-07-28`][spec]検証日に確認された最新の公式安定版
  。
- ランタイム：Node.js **26.14.0**, npm **11.21.3**.
- 公式TypeScript SDK：server/client/core **2.4.0**, Nodeアダプター
  **2.1.2**, Expressアダプター **2.0.2**.
- Inspector： **2.17.0**, 公式リリースのソースからコミット
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  でビルド。ビルド済みCLIの `--version` は、 `2.17.0`.

サンプルは、検証済みのSDK宣言と以下の上流ソースに準拠しています。

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([最新のサービングファクトリー][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([プリミティブの登録とスコープチャレンジ][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuthのオーケストレーションとissuerの紐付け][oauth]).

これらはソースへの参照であり、コースのサンプルが上流サンプルからコピーされたという主張ではありません。
コースのテストは独自の統合コードです。

## ネイティブコマンドの結果

以下から実行： `02-Security/samples/cimd-dcr-auth` 上記のランタイムを使用：

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| チェック項目 | 確認結果 |
| --- | --- |
| クリーンなロックファイルからのインストール | 合格 |
| TypeScriptのstrictビルド | 合格 |
| ネイティブテスト | 21件合格（独自の12件のテストを含む） |
| 実際のInspector CLIとの統合 | 1件合格：ツール一覧の取得、両方のツールの呼び出し |
| 以前のネイティブnpm audit | 終了コード0、検出結果なし |
| 最終監査の更新 | 未検証：HTTP 429、レジストリへの直接接続でTLSエラー |

`test:inspector` には `INSPECTOR_CLI` インストール済みまたはソースからビルドした2.17.0 CLIのエントリーポイントを指定する必要があります。これはテストランナーと同じNode実行ファイルでそのファイルを実行します。Inspectorをグローバルにインストールしたり、ユーザーが保存したOAuth認証情報を使用したりすることはありません。
実行します。テストランナーと同じNode
実行ファイルでそのファイルを実行します。Inspectorをグローバルにインストールしたり、ユーザーが保存したOAuth認証情報を
使用したりすることはありません。

Inspectorのnpmアーティファクトは検証されていません。監査準備中、設定済みレジストリから
2.17.0のアーティファクトを取得できませんでした。ここで実行に成功したことは、公式の
ソースビルドを使った **実行の証拠であり、**, 証明ではありません。
その `npx` リリースがすべてのレジストリで解決されることの。

設定済みレジストリに対する最終的なアドバイザリ更新はHTTP
`429 Too Many Requests`。別のリクエストは `registry.npmjs.org` TLSハンドシェイクに失敗しました
。TLS検証は無効にしていません。以前に成功した監査では検出結果がゼロでしたが、失敗した2回の更新はいずれもクリーンな監査ではありません。
。ただし、失敗したどちらの更新もクリーンな監査ではありません。

## テスト対象

リソースサーバーは、テスト時と通常の起動時に、同じアプリケーションファクトリーとJWT検証器を使用します。
本番環境で認証をバイパスする仕組みはありません。
分離されたissuerは `test/` の環境でのみ存在し、フィクスチャごとに新しい署名用
鍵を生成します。

- 実際のHTTP `server/discover`, `tools/list`操作と、両方の `tools/call`
  操作、最新のリクエストメタデータ、およびミラーされたヘッダー。
- `resultType: "complete"`、非公開のディスカバリー/一覧のキャッシュヒント、未サポートの
  バージョン `-32022`、旧式の初期化の拒否、および `405` に対する
  セッション形式のGET/およびDELETE操作。
- JWT検証、認証情報の欠落や形式不正、有効期限、issuer、audience、クライアントID、スコープ、Host、Originの動作。
  。
- `403 insufficient_scope` 検出可能なスコープチャレンジを伴い、
  `greet` の実行前に `registration-info` 検証済みの呼び出し元には引き続き利用可能です。
- 公式SDKによる、リソースインジケーターを使用したS256認可コード交換。
  テスト用issuerは、コードをチャレンジ、クライアント、リダイレクトURI、
  およびリソースに紐付け、リソースサーバーが受け入れる実際のJWTを発行します。
- 交換前のRFC 9207 issuerチェック、issuerの完全一致、および
  別の認可サーバーを選択する際のissuerをキーとした登録。
- DCRリクエストと/レスポンスの互換性、CIMD識別子の/ドキュメント形式、および
  サービス障害を認証成功や無効なユーザートークンへのフォールバックではなく、エラーとして
  保持すること。

このサンプルでは、リソース、プロンプト、サブスクリプション、アプリケーション状態ハンドル、MRTRとの
やり取りを一切公開していません。それらのセキュリティ要件は
レッスンで説明しており、実装済みのテスト範囲としては示していません。

## ドキュメントとカバレッジの制限

英語版のセキュリティレッスン6件すべてとサンプルのREADMEには、対象の
リビジョンと最新の認可/セキュリティ情報源が記載されています。提供された参照
リンクの修正も含まれています。翻訳と翻訳済み画像は変更していません。
翻訳ワークフローでは、これらの英語の情報源から再生成する必要があります。

翻訳元のファイル（相対パスの基準： `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

標準の対象範囲限定Markdown lintは、既存の書式に関して <strong>失敗のままです</strong> ：
元の7文書全体で、変更のないセキュリティベースラインの666件に対し659件の指摘がありました。
行の長さを除外した別の比較では、278件に対し272件の指摘でした。
この移行は、lintの結果がクリーンであるとも、リポジトリ全体のlintルールを抑制するとも主張しません。
。

対象範囲を限定したMarkdownリンク監査では、ローカルファイルへのリンク37件すべてを解決し、新しいリクエストモデルのアンカーを確認しました。
外部URLは重複を除いて77件あり、そのうち75件は正常に応答しました。
ISO 27001のページはHTTP 403を返し、リンク先のMicrosoft
Tech CommunityのAPI Management記事はHTTP 400を返しました。いずれも
**未検証であり、**, リンク切れと確認されたわけではなく、成功として黙って数えられたわけでもありません。
生のHTMLリンク、コードブロック内のURL、無関係なアンカーは
この確認の対象外でした。

OAuthテストでは、ループバックissuerを使って同意画面とリダイレクトをシミュレートします。
実際のIDプロバイダーを使った/ブラウザテストではありません。公開HTTPSでのCIMDの
ホスティングと取得、実際のユーザー同意、プロバイダーダッシュボードの設定、
更新トークンのポリシー、クラウドへのデプロイ、本番環境でのSSRF/送信
制御は <strong>未検証です</strong>. 。保守されている認可プロバイダーを使用し、
デプロイ前に [最新の認可][auth] および [セキュリティガイダンス][security]
に従ってください。

依存関係の監査は特定時点でのパッケージマネージャーの結果であり、
セキュリティ上の保証、GitHubアラートの解決、またはすべての
ツールの動作の監査を意味するものではありません。生のアラート記録や非公開の監査データは、
この公開レポートには含まれていません。

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->