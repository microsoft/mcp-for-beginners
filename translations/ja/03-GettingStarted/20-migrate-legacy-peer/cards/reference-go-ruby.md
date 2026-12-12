# GoおよびRubyの参考ノート

> このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

これはトラックではなく参考ノートです。このコースにはGoまたはRubyの
解答がないため、共有トランスクリプトに対して実行するものはありません。それぞれの
ノートでは、移行チームがよく尋ねる1つの質問に答え、その答えを示す
リリースへのリンクを掲載しています。

> [!NOTE]
> **未検証:** このラボではGoもRubyもインストールも実行もしていません。以下の
> 記述はすべて、リンク先のタグ付きソースおよびリリース
> ノートからの引用または要約です。

## Go 1.9.0：ステートフルHTTPは気づかれないままネゴシエーションで古い版に移行する

Go SDK 1.9.0は、修正と堅牢化を目的としたリリースです。その
[リリースノート](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
には「新しいプロトコルリビジョンは追加されていない。 `2026-07-28` が最新バージョンのまま
SDKはネゴシエーションを行う」とあります。2026-07-28のサポートは
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
で追加され、そのリリースには確認すべき設定が記されています。

> ストリーム可能なHTTPトランスポートが、プロトコルバージョン
> `2026-07-28` の場合にのみリクエストを受け付けます `StreamableHTTPOptions.Stateless = true`。もし
> HTTP上で新しいプロトコルを公開するには、 `Stateless = true`を設定してください。ステートフルなセッションを
> 維持する場合、クライアントは `2025-11-25`.

フィールドは `Stateless bool` の `StreamableHTTPOptions`
([`mcp/streamable.go` v1.9.0のL146-163](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
コメントでは、これをセッションレスMCPに結び付けています
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp))。
ステートレスモードでは、ハンドラーが受け付けるのは `POST`のみで、 `GET` と `DELETE` は
`405 Method Not Allowed` (L157、L414-423).

**このラボで重要な理由.** ステートフルなGoサーバーが、最新の
クライアントに対して失敗するわけではありません。応答は返されますが、クライアントが使用するのは2025-11-25です。Python SDK 2.3.0にも、このケースについてのコメントがあります。つまり、応答するものの、
最新のプロトコルバージョンを `server/discover` 一切
提示しないサーバーについてのコメントです。 (「go-sdkのステートフルなストリーム可能方式のデフォルト設定は
このように動作する」) 場合、 `initialize` フォールバック (`mcp/client/_probe.py` L104-111)が使用されます。これは
このラボの `require_modern()` ガードが検出する、気づかれないダウングレードです。GoのHTTPサーバーを
移行する場合は、 `Stateless = true` を設定し、ビルドだけでなくトレースも
確認してください。

## Ruby 1.13.0：複数プロセスに対応するサブスクリプションバス

Ruby SDKの
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
リリースでは、プラグイン可能なサブスクリプションバスが追加されます
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744))です。これは
スケーリングに関する問題を解決します。 `subscriptions/listen` ストリームは、それを受け付けたプロセス内に存在するため、
別のワーカーやレプリカが発行した変更は、そのストリームに届きません。PRではこれを「
最新のライフサイクルに残された、プロセス間状態の最後の要素」と
呼んでいます。

- ストリーム可能なHTTPトランスポートにバスを渡すには、 `subscription_bus:`
  キーワード引数を
  ([`streamable_http_transport.rb` v1.13.0のL262](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  実装している必要があります。 `publish` と `subscribe`の両方に応答しない場合、トランスポートは
  `ArgumentError` (L380-382).
- デフォルトは `MCP::Server::SubscriptionBus` プロセス内
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- です。 [サブスクリプションガイド](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  では、Redisを使ったバスの例を紹介しています。SDKにはブローカー用アダプターは付属していません。

**Pythonと比較してみましょう.** この
[サブスクリプションのレッスン](../../19-subscriptions/README.md) では、Pythonの
`InMemorySubscriptionBus` を使用し、ロードバランサーの背後にあるレプリカには、
共有パブリッシュ／サブスクライブサービスをバックエンドとする `SubscriptionBus` が必要だと説明しています。RubyのPRでは、Pythonの
とTypeScriptの `SubscriptionBus` と同じ拡張ポイントを移植したと
`ServerEventBus`述べています。3つすべてで設計上の問いは同じです。どの
プロセスがストリームを保持し、別の場所で行われた変更をどうやってそこに届けるのでしょうか。

## ティアは機能を保証するものではありません

SDKの [一覧](https://modelcontextprotocol.io/docs/sdk)では、GoとRubyは
どちらもTier 1です。 [SDKティアのページ](https://modelcontextprotocol.io/community/sdk-tiers)
によると、Tasksなどのプロトコル拡張は「どのティアでも必須ではありません」。必要な機能については、
各リリースのノートを確認してください。

レッスンの [概要に戻る](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->