# エンタープライズ認証ラボ：TypeScript ソリューション

> このレッスンの対象は [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

この移植版は、ラボの中核となる契約をプロセス内で実行し、同じローカル発行者、
オーディエンス、およびクライアント ID を、 [Python ソリューション](../python/README.md)と共有します。
トークンの発行と検証を扱うものであり、
MCP トランスポートは扱わないため、MCP SDK は必要ありません。実行ごとに署名鍵が生成されるため、リポジトリに
鍵は保存されません。

## 前提条件

- Node.js 26.14.0
- クラウドリソース、アカウント、ネットワークアクセスは不要

## 実行方法

このフォルダーから次を実行します：

```powershell
npm ci
npm run build
npm test
```

次の結果が表示されます `tests 13`, `pass 13`、および `fail 0`。各シナリオのトークンを含まない要約を表示するには、
次を実行します `npm start`.

## テストで検証されること

すべてのテストは監査で終了し、監査では `src/audit.ts`において、各トークンが
発行または受け入れられたことを検証し、いずれかのフローでアクセス範囲が広がっていればエラーをスローします。停止すべきフローでは、トークン応答もツールの結果も返されません。
停止すべきフローでは、トークン応答もツールの結果も返されません。

| 条件 | テスト |
| --- | --- |
| ID-JAG のやり取りにおける3つの異なるオーディエンスと、MCP サーバーによる ID-JAG トークンの拒否 | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| クライアント認証情報トークンにはユーザーの subject がなく、ユーザー委任ツールを呼び出せない | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| オーディエンスが誤ったトークンは拒否され、正しいオーディエンスの対照ケースは受け入れられる | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| EMA が通知されていない場合に、ユーザー委任へフォールバックする | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| EMA が必須の場合、またはフォールバック先がない場合に、正常に失敗する | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| RFC 9207 の `iss` 不一致により、トークンリクエストを行う前にクライアントが処理を停止する | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| 拒否されたリフレッシュトークンを受け取ると、同じスコープで再認可が行われる | `handles a declined refresh token by re-authorizing with the same scopes` |
| 行わない `offline_access` リクエスト（AS がそれを列挙していない場合） | `doesn't ask for offline_access when the AS doesn't list it` |
| リフレッシュによってスコープが追加されない | `never lets a refresh add scopes` |
| SEP-2351 の順序に従った、パスを含むメタデータ URL | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| 認証情報は発行者をキーとして管理される | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| PKCE を使ったユーザー委任、 `resource`、およびステップアップ認証 | `user delegation steps up to notes:write and acts for Alice` |

から `iss` の比較を `checkAuthorizationResponse` で削除すると、
`src/client.ts`2つの RFC 9207 テストが失敗します。

## この移植版で扱わないこと

Python 版のラボでは次の項目も扱いますが、この移植版では扱いません：

- フィクスチャに対する MCP Python SDK の認証プロバイダー
- サーバー移動後の CIMD および DCR 登録と、DCR の `application_type`
- ID-JAG クレーム違反および IdP グループポリシーの一覧表
- 不一致の `Mcp-Method` または `Mcp-Name` ヘッダーを送信するテスト。
  リソースサーバーはこれらを検証しますが、この移植版には不一致を送信するテストはありません。
- トランスクリプトと README の整合性チェック

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->