# ステートレスなリクエストと明示的なハンドル

このレッスンの対象は [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

サーバーAでバスケットを作成し、次にサーバーBでドキュメントを追加します。単純な
ラウンドロビン方式のゲートウェイは、スティッキールーティングなしでリクエストを交互に振り分けます。バスケットは
プロトコルセッションではなく、アプリケーションデータです。

## 学習目標

- STDIO経由でサーバーを検出し、サポートされているプロトコルリビジョンを選択する。
- リクエストごとのメタデータと、それに対応するHTTPルーティングヘッダーを送信する。
- サーバーが発行したハンドルを呼び出し間で渡し、使用するたびに認可する。
- Rootsを、許可リストに登録されたドキュメント引数に置き換える。
- ワイヤ上で `resultType`やプライベートなキャッシュヒント、バージョンエラーを確認する。

## 前提条件

まず [最初のサーバー](../01-first-server/README.md) と
[最初のクライアント](../02-client/README.md)を完了してください。次のローカル実装から1つ選びます。

| 言語 | ランタイム | 固定するSDKバージョン | 手順 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Pythonソリューション](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | モジュラーパッケージ 2.4.0、Nodeアダプター 2.1.2 | [TypeScriptソリューション](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404、 `net10.0` | `ModelContextProtocol` およびASP.NET Core統合 2.4.1 | [C# ソリューション](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2、Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (モダンAPI) | [Javaソリューション](solution/java/README.md) |
| Rust | Rust 1.100.1、edition 2024 | `rmcp` 3.12.1 | [Rustソリューション](solution/rust/README.md) |

クラウドリソース、モデルAPI、プライベート認証情報は必要ありません。最初の
安定版の対応SDKリリースについては、
[サポート下限の表](../../working/mcp-2026-07-28-migration.md#sdk-support).
に記載されています。これらのサンプルは、サポート下限までダウングレードせず、リポジトリのより新しい対象バージョンを固定しています。5つのサーバーすべてが同じ
プロトコル `test_protocol.py` と
`test_transcript.py` ワイヤ上の検証に合格します。Java版とRust版では、検出、リクエストごとの
メタデータ `_meta`, `-32022`、順序付け `tools/list`,
、およびバスケットハンドルという中核的なやり取りのみを扱います。対象外の内容は各READMEに記載されています。

## 演習を実行する

選択したソリューションのフォルダーで、セットアップ手順に従ってください。まずクライアントを実行します。
クライアントは実際のSTDIOサーバーを起動して検出を調査するため、パッケージのバージョンを固定しただけで互換性があるとは見なしません。HTTPモードでは、サーバーを1つのターミナルで起動し、
別のターミナルでクライアントを実行します。
もう一方のターミナルで `--url http://127.0.0.1:8017/mcp` を実行します。

HTTPプログラムは、1つのプロセス内で、独立した2つのMCPリスナーとゲートウェイを起動します。
2つのリスナーは、上限付きのアプリケーションストアを共有します。次のように出力されます。

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

クライアントはバスケットを作成し、予測できない `basket_id` を
`add_document` に渡します。出力には `document: "guide"`が含まれます `guide`。Python版ではさらに
を出力し、 `Created on A; continued on B` (順序は逆にしてもかまいません).
プロトコルテストでは、すべての言語で作成と継続のリクエストが異なるレプリカに到達することを検証します。
。

各HTTPリクエストには `Mcp-Method`, `MCP-Protocol-Version`が含まれ、
`tools/call`, `Mcp-Name`の場合はさらに
が含まれます。ゲートウェイはこれらのヘッダーを保持し、SDKはそれらをJSON-RPCエンベロープと照合します。メタデータにはプロトコルのバージョン、クライアントの機能、およびクライアント情報が含まれます。
すべての呼び出しで <strong>各</strong> に含まれます。

## 重要な境界条件

> [!WARNING]
> 公開されている文字列 `Bearer local-alice` と `Bearer local-bob` は、学習用の識別情報であり、本番環境での認証情報ではありません。
> これらを知っているローカルユーザーなら誰でも、どちらのIDにもなりすませます。すべてのリスナーはループバックにバインドされ、Hostを制限し、
> 受け入れるのは
> Originヘッダーのみです。 `http` または `localhost` に対する `127.0.0.1`.
> 空のOrigin、不正なOrigin、およびその他のOriginは拒否されます。これらのエンドポイントを公開したり、トンネル経由で公開したりしないでください。
> 。

STDIOのプロセス境界によって、固定のIDが与えられます。 `local-process`.
は、 `clientInfo` もツール引数もIDを確立するものではありません。不明な
HTTP学習用認証情報は、SDKハンドラーに到達する前に拒否されます。

バスケットは作成者に属し、5分後に期限切れとなり、許可リストに登録されたドキュメントキーのみを含みます。別のIDでは使用できません。
は
`basket_id` 他人のバスケットの鍵ではなく、受け取り票のようなものだと考えてください。どのバスケットを指すかをサーバーに伝えますが、それを使用する権限の証明にはなりません。
サーバーは呼び出しのたびに、呼び出し元のIDとバスケットの所有者を照合します。
。
`../private.txt`
は開くためのパスではなく、不明なキーです。追加を繰り返しても重複は作成されません。ストアに保持できる有効なバスケットは最大100個で、再起動すると消去されます。
。

これは <strong>では</strong> ありません。別々のプロセスで実行する場合は、認可と更新をアトミックに行える共有データベースが必要です。ハンドルの作成
は冪等ではありません。不確かな応答の後に、考えなしに再試行しないでください。
。

## 互換性、キャッシュ、エラーを確認する

通常の結果には `resultType: "complete"`が含まれます。検出/の一覧結果では
SDKのキャッシュヒントが公開されます。この演習では、ツール一覧を `ttlMs: 0`,
`cacheScope: "private"`に保ちます。キャッシュを実装したり、キャッシュヒットの
分離性を保証したりするものではありません。メソッド
名が一致するだけで、呼び出し元固有のキャッシュデータを共有してはいけません。

テストでは、新しいSTDIOプロセスで未サポートのリビジョンを送信し、
`-32022`が返ることを確認した後、バージョン拒否の後に有効なHTTPリクエストを実演します。
Pythonクライアントではさらに、この読み取り専用の復旧を直接実演します。
TypeScriptの自動ネゴシエーションで許可されるのは `2026-07-28`のみです。Cでは# このリビジョンを固定します。
どの実装も、レガシーなハンドシェイクに暗黙的にフォールバックすることはありません。

同じテストで、ツールの安定した順序、メタデータの欠落、 (`-32602`),
名前付きヘッダーの不一致 (`-32020`)、非公開の所有権、許可されていないドキュメント
キー、追加の繰り返し、および実際のSDKクライアントのHTTPメタデータも検証します。
透過的なテストレコーダーは実際のSDKサーバーに転送するもので、モックのMCPサーバーで代用するものではありません。
別途送信するチャンク化リクエストは、レコーダーを介さずにゲートウェイを直接通過します。リクエストをバッファリングする際、TypeScript
ゲートウェイは受信したフレーミングヘッダーを取り除き、
次のホップをフレーム化します。 `fetch` 。

## Inspectorとソースの出典

各言語のREADMEにあるInspector 2.18.0のコマンドを使用してください。Inspectorのデフォルトはレガシーモードなので、モダンモードを
明示的に選択します。 `tools/list` には
`create_basket` と `add_document`; `tools/call create_basket` が表示され、ハンドルが返されます。
Inspectorのコマンドを実行すると新しいSTDIOプロセスが起動するため、ハンドルは別々のCLI呼び出しをまたいで保持されません。
このフローにはSDKクライアントまたはテストを使用してください。

根拠としたAPIの情報源：

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` および
  `src/mcp/server/mcpserver/server.py`
  ([リリース](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([ソース](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([ソース](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

については、 [バージョニングのルール](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
と [非推奨機能のレジストリ](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
をご覧ください。記録された実行内容と制限事項は、 [移行レポート](../../working/mcp-2026-07-28-migration.md).

## 次のステップ

続けて [複数回の往復を伴うユーザー入力](../18-multi-round-trip/README.md),
を学ぶか、 [モジュールの学習パス](../README.md#your-learning-path)に戻るか、
[直接プロバイダーを利用するクライアント](../03-llm-client/README.md) を学んでモデルを統合してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->