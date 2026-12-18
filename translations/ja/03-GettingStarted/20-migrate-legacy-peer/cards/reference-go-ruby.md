# GoとRubyの参考ノート

> このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

これはトラックではなく、参考ノートです。このコースにはGoやRubyの
解答がないため、共有トランスクリプトに対して実行するものはありません。各
ノートでは、移行チームがよく尋ねる質問に1つずつ答え、それに答える
リリースへのリンクを示します。

> [!NOTE]
> **未検証:** このラボではGoもRubyもインストールも実行もしていません。以下の
> 記述はすべて、リンク先のタグ付きソースとリリース
> ノートからの引用または要約です。

## Go 1.9.0：状態保持型HTTPでは気付かないうちにネゴシエーションでバージョンが下がる

Go SDK 1.9.0は、修正と堅牢化を中心とするリリースです。その
[リリースノート](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
には「新しいプロトコルリビジョンは追加されず、 `2026-07-28` 引き続き最新のバージョンである
とSDKはネゴシエーションする」とあります。2026-07-28への対応は
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
で追加され、このリリースには確認すべき設定も記されています：

> ストリーマブルHTTPトランスポートは、次のプロトコルバージョンでリクエストを受け付けます。
> `2026-07-28` ただし、次の場合に限られます `StreamableHTTPOptions.Stateless = true`。次のプロトコルをHTTP経由で
> 公開するには、次を設定します `Stateless = true`。状態保持型セッションを
> 維持したい場合、クライアントは次のバージョンまでネゴシエーションで下がります `2025-11-25`.

このフィールドは `Stateless bool` で `StreamableHTTPOptions`
([`mcp/streamable.go` v1.9.0のL146-163](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
そのコメントでは、これをセッションレスMCPに関連付けています
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp))。
ステートレスモードでは、ハンドラーは次のものだけを受け付けます `POST`。また、 `GET` と `DELETE` は
`405 Method Not Allowed` (L157、L414-423).

**このラボにとって重要な理由.** 状態保持型のGoサーバーが最新の
クライアントに失敗を返すわけではありません。応答は返し、クライアントは2025-11-25を使うことになります。Python SDK 2.3.0にも、このケースについてのコメントがあります。サーバーが
応答するものの `server/discover` しかし
最新のバージョンを通知しない場合についてです (「go-sdkの状態保持型ストリーマブルのデフォルト設定では
こうなる」) と、 `initialize` フォールバック (`mcp/client/_probe.py` L104-111)が使われます。これが
このラボの `require_modern()` ガードが検出する、気付かれにくいダウングレードです。Goの
HTTPサーバーを移行する場合は、次を設定し、 `Stateless = true` ビルドだけでなくトレースも確認してください。
。

## Ruby 1.13.0：複数プロセスに対応するサブスクリプションバス

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
では、プラグイン可能なサブスクリプションバスが追加されます
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744))。これはスケーリングに関する問題を解決します。
ストリームは `subscriptions/listen` それを受け付けたプロセス内に存在するため、別のワーカーや
レプリカから公開された変更はストリームに届きません。このPRではこれを「
最新のライフサイクルに残された、プロセス間で共有される最後の状態」と
呼んでいます。

- 次のものを使って、ストリーマブルHTTPトランスポートにバスを渡します。 `subscription_bus:`
  キーワード引数
  ([`streamable_http_transport.rb` v1.13.0のL262](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  次に応答する必要があります： `publish` および `subscribe`。そうでない場合、トランスポートは次のエラーを発生させます
  `ArgumentError` (L380-382).
- デフォルトでは `MCP::Server::SubscriptionBus` プロセス内で動作します
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- 「 [サブスクリプションガイド](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  ではRedisをバックエンドにしたバスの例が示されています。SDKにはブローカーアダプターは同梱されていません。

**Pythonとの比較.** 「
[サブスクリプションのレッスン](../../19-subscriptions/README.md) ではPythonの
`InMemorySubscriptionBus` を使い、ロードバランサー配下のレプリカには、次のものが必要だと説明しています
共有の `SubscriptionBus` パブリッシュ・サブスクライブサービスをバックエンドとするものです。RubyのPRでは、Pythonの
とTypeScriptの `SubscriptionBus` と同じ拡張点を移植したと述べています
`ServerEventBus`。設計上の問いは3つのSDKすべてで同じです。ストリームを保持するのはどの
プロセスで、別の場所で行われた変更をどうやってそこに届けるのでしょうか？

## ティアは機能を保証するものではない

「 [SDK一覧](https://modelcontextprotocol.io/docs/sdk)では、GoとRubyは
どちらもTier 1です。「 [SDKティアのページ](https://modelcontextprotocol.io/community/sdk-tiers)
には、Tasksなどのプロトコル拡張は「どのティアでも必須ではない」とあります。必要な機能については、
各リリースのノートを確認してください。

「 [レッスンの概要に戻る](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->