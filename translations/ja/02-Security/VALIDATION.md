# Module 02 移行の証跡

観測日時： **2026年12月3日 (UTC)**. 本レポートは英語版の
Module 02 のレッスンおよび `samples/cimd-dcr-auth`を対象としており、カリキュラム全体を対象とするものではありません。
この移行は、別途行われた依存関係の更新を基盤としています。更新は
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
そのプルリクエストを統合、変更、置換するものではありません。

## 対象と出典

- プロトコル： [MCP `2026-07-28`][spec]検証日に確認された、最新の公式安定版リビジョン
  を検証日に確認しました。
- ランタイム：Node.js **26.14.0**, npm **11.21.3**.
- 公式TypeScript SDK：server/client/core **2.4.0**, Nodeアダプター
  **2.1.2**, Expressアダプター **2.0.2**.
- Inspector： **2.17.0**, 公式リリースソースのコミットからビルド：
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  ビルド済みCLIの `--version` は次を返します `2.17.0`.

サンプルは、検証済みのSDK宣言と次の上流ソースに準拠しています：

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([最新のサーバーファクトリー][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([プリミティブの登録とスコープチャレンジ][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuthのオーケストレーションとIssuerのバインド][oauth]).

これらはソースへの参照であり、コースのサンプルが上流のサンプルからコピーされたという主張ではありません。
コースのテストは独自の統合コードです。

## ネイティブコマンドの結果

次のランタイムを使って `02-Security/samples/cimd-dcr-auth` から実行：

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
| TypeScript strictビルド | 合格 |
| ネイティブテスト | 21件合格。独自の12件のテストを含む |
| 実際のInspector CLI統合テスト | 1件合格：ツール一覧の取得、両方のツールの呼び出し |
| 以前のネイティブnpm audit | 終了コード0。検出項目なし |
| 最終監査の更新 | 未検証：HTTP 429、レジストリへの直接接続でTLSエラー |

`test:inspector` インストール済みまたは `INSPECTOR_CLI` ソースからビルドした2.17.0 CLIのエントリーポイントを指定する必要があります。実行時には、テストランナーと同じNode実行ファイルでそのファイルを起動します。Inspectorをグローバルインストールしたり、ユーザーが保存したOAuth認証情報を使用したりすることはありません。
ソースからビルドした2.17.0 CLIのエントリーポイントを指定する必要があります。実行時には、テストランナーと同じNode
実行ファイルでそのファイルを起動します。Inspectorをグローバルインストールしたり、ユーザーが保存したOAuth認証情報を使用したりすることはありません。
ユーザーが保存したOAuth認証情報を使用することはありません。

Inspectorのnpm成果物は検証されていません。監査準備中、設定されたレジストリから2.17.0の成果物を取得できませんでした。
監査準備中、設定されたレジストリから2.17.0の成果物を取得できませんでした。ここで実行に成功したことは、公式の
ソースビルド **を実行できた証拠であり、**, 証明ではありません
すべてのレジストリで `npx` そのリリースを解決できることの。

設定されたレジストリに対する最終的なアドバイザリ更新は、HTTP
`429 Too Many Requests`を返しました。別途行った `registry.npmjs.org` リクエストは失敗し、
TLSハンドシェイクに失敗しました。TLS検証は無効にしていません。以前の監査は正常に完了し、検出項目はありませんでしたが、更新に失敗した2回の結果はいずれもクリーンな監査とは言えません。
検出項目はありませんでしたが、更新に失敗した2回の結果はいずれもクリーンな監査とは言えません。

## テストの対象範囲

リソースサーバーは、テスト時と通常起動時に同じアプリケーションファクトリーとJWT検証器を使用します。
本番環境の認証バイパスはありません。
分離されたIssuerは `test/` の下でのみ使用され、フィクスチャごとに新しい署名用
鍵を生成します。

- 実際のHTTP `server/discover`, `tools/list`リクエストと、両方の `tools/call`
  操作。最新のリクエストメタデータとミラーリングされたヘッダー。
- `resultType: "complete"`プライベートなディスカバリー/一覧のキャッシュヒント、未対応の
  バージョン `-32022`、レガシーな初期化の拒否、および `405` に対する
  セッション形式のGET/DELETE操作。
- JWT検証、Authorizationの欠落や不正な形式、有効期限、Issuer、
  Audience、クライアントID、スコープ、Host、Originの動作。
- `403 insufficient_scope` 実行前に検出可能なスコープチャレンジを伴う
  `greet` が実行されます。 `registration-info` 検証済みの呼び出し元は引き続き利用できます。
- 公式SDKによる、リソースインジケーターを使用したS256認可コード交換。
  テスト用Issuerは、コードをチャレンジ、クライアント、リダイレクトURI、
  リソースにバインドした後、リソースサーバーが受け入れる実際のJWTを発行します。
- RFC 9207に基づく交換前のIssuerチェック、Issuerの厳密な比較、および
  別の認可サーバーを選択する際の、Issuerをキーとした登録。
- DCRリクエストと/レスポンスの互換性、CIMD識別子の/ドキュメント形式、および
  サービス障害を認証成功や無効なユーザートークンへのフォールバックではなく、エラーとして
  保持すること。

このサンプルでは、リソース、プロンプト、サブスクリプション、アプリケーション状態ハンドル、またはMRTRとの
やり取りを提示していません。それらのセキュリティ要件はレッスンで説明しており、実装済みのテスト範囲として示してはいません。
実装済みのテスト範囲として示してはいません。

## ドキュメントと対象範囲の制限

6つの英語版セキュリティレッスンとサンプルのREADMEでは、対象
リビジョンと最新の認可に関する/セキュリティ情報を明記しています。付属の参照
リンクの修正も含まれています。翻訳と翻訳済み画像に変更はありません。
翻訳ワークフローでは、これらの英語ソースから再生成する必要があります。

翻訳ソース（基準ディレクトリ： `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

対象を絞った通常のMarkdown lintは引き続き **失敗しており、** 既存の書式に関する指摘が残っています：
変更のないセキュリティベースラインでは666件だったのに対し、元の7文書全体で659件です。
行の長さを除外した別の比較では、指摘数は278件に対して272件です。
この移行は、lintの結果が問題なしであるとは主張せず、
リポジトリ全体のlintルールを抑制するものでもありません。

対象を絞ったMarkdownリンク監査では、ローカルファイルへのリンク37件すべてを解決し、新しいリクエストモデルのアンカーも確認しました。
異なる外部URL 77件のうち、75件は正常に応答しました。
ISO 27001のページはHTTP 403を返し、リンク先のMicrosoft
Tech CommunityのAPI Management記事はHTTP 400を返しました。どちらも
**未検証であり、**, リンク切れと確認されたわけでも、黙って成功扱いされたわけでもありません。
生のHTMLリンク、コードブロック内のURL、無関係なアンカーは
この確認の対象外です。

OAuthテストでは、ループバックIssuerを使って同意とリダイレクトをシミュレートします。
実際のIdPを使った/ブラウザテストではありません。公開HTTPSによるCIMDの
ホスティングと取得、実際のユーザー同意、プロバイダーダッシュボードの設定、
リフレッシュトークンのポリシー、クラウドデプロイ、本番環境のSSRF/送信
の強制は引き続き <strong>未検証です</strong>. 保守されている認可プロバイダーを利用し、
デプロイ前に [最新の認可に関する][auth] および [セキュリティガイダンス][security]
を適用してください。

依存関係の監査結果は、特定時点におけるパッケージマネージャーの結果であり、
セキュリティ上の安全性を保証するものでも、GitHubアラートを解決するものでも、各
ツールの動作をすべて監査するものでもありません。アラートの生データと非公開の監査データは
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