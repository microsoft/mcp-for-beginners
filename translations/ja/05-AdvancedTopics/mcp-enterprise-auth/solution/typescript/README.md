# エンタープライズ認証ラボ：TypeScript版

> このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

この移植版では、ラボの中核となる契約をプロセス内で実行します。同じローカル発行者、
オーディエンス、クライアントIDを使用します。 [Python版](../python/README.md)と同じです。
トークンの発行と検証を扱うものであり、
MCPトランスポートは扱わないため、MCP SDKは必要ありません。実行のたびに署名鍵が生成されるため、リポジトリに鍵は保存されません。
鍵。

## 前提条件

- Node.js 26.14.0
- クラウドリソース、アカウント、ネットワークアクセスは不要

## 実行方法

このフォルダーから、次を実行します：

```powershell
npm ci
npm run build
npm test
```

次のように表示されます `tests 13`, `pass 13`、および `fail 0`。各シナリオの
トークンを含まない要約を表示するには、次を実行します `npm start`.

## テストで確認できること

すべてのテストは監査で終了し、 `src/audit.ts`では、各トークンが
発行または受け入れられたことを検証します。また、いずれかのフローでアクセス範囲が広がっていれば例外を発生させます。停止すべきフローでは、トークン応答もツールの結果も返されません。
停止すべきフローでは、トークン応答もツールの結果も返されません。

| 基準 | テスト |
| --- | --- |
| ID-JAGのやり取りにおける3つの異なるオーディエンスと、MCPサーバーがID-JAGを拒否すること | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| クライアント認証情報トークンにユーザーのサブジェクトがなく、ユーザー委任ツールを呼び出せないこと | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| 誤ったオーディエンスのトークンが拒否され、正しいオーディエンスを持つ対照ケースは受け入れられること | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| EMAが通知されていない場合にユーザー委任へフォールバックすること | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| EMAが必須の場合、またはフォールバック先がない場合に正常に失敗すること | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| RFC 9207の `iss` 不一致があると、トークン要求を行う前にクライアントが停止すること | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| 更新トークンが拒否された場合、同じスコープで再認可すること | `handles a declined refresh token by re-authorizing with the same scopes` |
| 認可サーバーがそれを列挙していない場合は `offline_access` を要求しないこと | `doesn't ask for offline_access when the AS doesn't list it` |
| 更新によってスコープが追加されないこと | `never lets a refresh add scopes` |
| SEP-2351の順序に従った、パスを含むメタデータURL | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| 発行者をキーにして認証情報を管理すること | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| PKCEを使ったユーザー委任、 `resource`、およびステップアップ認証 | `user delegation steps up to notes:write and acts for Alice` |

もし `iss` の比較を `checkAuthorizationResponse` の
`src/client.ts`から取り除くと、2つのRFC 9207テストが失敗します。

## この移植版で再現していないこと

Python版のラボでは、次の項目も扱いますが、この移植版では扱いません：

- フィクスチャに対するMCP Python SDKの認証プロバイダー
- サーバー移行後のCIMDおよびDCR登録と、DCR `application_type`
- ID-JAGクレーム違反とIdPグループポリシーの一覧
- 不一致の `Mcp-Method` または `Mcp-Name` ヘッダーを送信するテスト。リソースサーバーは
  それらを検証しますが、この移植版のテストでは不一致を送信しません。
- トランスクリプトとREADMEの整合性チェック

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->