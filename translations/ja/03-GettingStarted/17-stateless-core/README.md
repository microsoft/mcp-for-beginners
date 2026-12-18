# ステートレスなリクエストと明示的なハンドル

このレッスンでは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

サーバーAでバスケットを作成し、次にサーバーBでドキュメントを追加します。単純な
ラウンドロビン方式のゲートウェイは、スティッキールーティングなしでリクエストを交互に振り分けます。バスケットは
プロトコルセッションではなく、アプリケーションデータです。

## 学習目標

- STDIO経由でサーバーを検出し、サポートされているプロトコルリビジョンを選択する。
- 独立したリクエストメタデータと、それに対応するHTTPルーティングヘッダーを送信する。
- サーバーが発行したハンドルを呼び出し間で渡し、その使用を毎回認可する。
- Rootsを許可リストに登録されたドキュメント引数に置き換える。
- ワイヤー上で `resultType`、プライベートなキャッシュヒント、バージョンエラーを確認する。

## 前提条件

まず [最初のサーバー](../01-first-server/README.md) と
[最初のクライアント](../02-client/README.md)を完了してください。次のいずれか1つのローカル実装を選択します。

| 言語 | ランタイム | 固定するSDK | 手順 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Pythonの解答](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | モジュラーパッケージ 2.4.0、Nodeアダプター 2.1.2 | [TypeScriptの解答](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404、 `net10.0` | `ModelContextProtocol` およびASP.NET Core統合 2.4.1 | [C# の解答](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2、Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (モダンAPI) | [Javaの解答](solution/java/README.md) |
| Rust | Rust 1.100.1、edition 2024 | `rmcp` 3.12.1 | [Rustの解答](solution/rust/README.md) |

クラウドリソース、モデルAPI、非公開の認証情報は必要ありません。サポート対象となる最初の
安定版SDKリリースについては、
[サポート下限表](../../working/mcp-2026-07-28-migration.md#sdk-support).
に記載されています。これらのサンプルでは、サポート下限までバージョンを下げず、リポジトリで指定されたより新しい対象バージョンを固定しています。5つすべてのサーバーが同じ
および `test_protocol.py` ワイヤーチェックに合格します。JavaとRustの移植版では、コアとなる
`test_transcript.py` 交換のみを扱います。つまり、検出、リクエストごとの
、順序付き `_meta`, `-32022`、そしてバスケットハンドルです。対象外の内容は各READMEに記載されています。 `tools/list`,
それらのREADMEには、対象外の内容が記載されています。

## 演習を実行する

選択したソリューションフォルダーで、セットアップ手順に従ってください。まずクライアントを実行します。
クライアントは実際のSTDIOサーバーを起動して検出を試し、パッケージのバージョン固定だけで互換性が証明されたとは見なしません。HTTPモードでは、1つのターミナルでサーバーを起動し、
別のターミナルでクライアントを実行します。
別のターミナルで `--url http://127.0.0.1:8017/mcp` を実行します。

HTTPプログラムは、1つのプロセス内で独立した2つのMCPリスナーとゲートウェイを起動します。
両方のリスナーは、上限付きのアプリケーションストアを共有します。次の内容が出力されます。

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

クライアントはバスケットを作成し、予測不能な `basket_id` を
`add_document` に渡します。出力には `document: "guide"`が含まれます。Pythonではさらに `guide`も
出力されます。 `Created on A; continued on B` (順序は逆でもかまいません).
プロトコルテストでは、すべての言語で作成リクエストと継続リクエストが異なるレプリカに到達することを検証します。
。

各HTTPリクエストには `Mcp-Method`, `MCP-Protocol-Version`が含まれ、さらに
`tools/call`, `Mcp-Name`の場合は
も含まれます。ゲートウェイはこれらのヘッダーを保持し、SDKはJSON-RPCエンベロープと照合します。メタデータには、プロトコルのバージョン、クライアントの機能、クライアント情報が含まれ、
すべての <strong>呼び出しに</strong> 付与されます。

## 重要な境界

> [!WARNING]
> 公開されている文字列 `Bearer local-alice` と `Bearer local-bob` は、説明用の
> IDであり、本番環境の認証情報ではありません。これらを知っているローカルユーザーなら誰でも、どちらのIDにもなりすませます。すべてのリスナーはループバックにバインドされ、Hostを制限し、
> 許可された
> Originヘッダーのみを受け入れます。 `http` または `localhost` のものに限ります。 `127.0.0.1`.
> 空のOrigin、不正な形式のOrigin、その他のOriginは拒否されます。これらのエンドポイントを公開したり、トンネル経由で公開したりしないでください。
> 。

STDIOプロセス境界によって、固定IDが与えられます。 `local-process`.
ツール引数も `clientInfo` もIDを確立しません。不明な
HTTP用の説明上の認証情報は、SDKハンドラーより前に拒否されます。

バスケットは作成者に属し、5分後に有効期限が切れ、許可リストにあるドキュメントキーのみを含みます。別のIDでは使用できません。
は
`basket_id` クレームチケットのようなものだと考えてください。誰かのバスケットの鍵ではありません。どのバスケットを指しているかをサーバーに伝えますが、それを使用できる証明にはなりません。
サーバーは呼び出しのたびに、呼び出し元のIDがバスケットの所有者と一致するかを確認します。
。
`../private.txt`
は開くためのパスではなく、不明なキーです。追加を繰り返しても重複は作成されません。
ストアには有効なバスケットを最大100個まで保持でき、再起動すると消去されます。

これは <strong>では</strong> ありません。分散永続化の例です。別々のプロセスを使う場合は、認可と更新をアトミックに行える共有データベースが必要になります。ハンドルの作成は
冪等ではありません。不確かな応答の後に、安易に再試行しないでください。
。

## 互換性、キャッシュ、エラーを確認する

通常の結果には `resultType: "complete"`が含まれます。検出の/一覧結果では
SDKキャッシュヒントが確認できます。この演習ではツール一覧を `ttlMs: 0`,
`cacheScope: "private"`に保ちます。キャッシュも実装せず、キャッシュヒット時の
分離も保証しません。メソッド名が同じというだけで、呼び出し元ごとのキャッシュデータを共有しないでください。
。

テストでは、新しいSTDIOプロセスで未サポートのリビジョンを送信し、
`-32022`を期待した後、バージョン拒否後の有効なHTTPリクエストを実演します。
Pythonクライアントでは、さらにこの読み取り専用の復旧を直接実演します。
TypeScriptの自動ネゴシエーションでは `2026-07-28`のみが許可されます。Cでは# そのリビジョンを固定します。
いずれもレガシーなハンドシェイクに黙ってフォールバックすることはありません。

同じテストで、ツールの安定した順序、メタデータの欠落、 (`-32602`),
名前付きヘッダーの不一致 (`-32020`)、プライベートな所有権、許可されていないドキュメント
キー、追加の繰り返し、および実際のSDKクライアントのHTTPメタデータも確認します。透明なテストレコーダーは実際のSDKサーバーに転送するものであり、
モックMCPサーバーで代用するものではありません。チャンク化された別のリクエストは、レコーダーを介さずにゲートウェイを直接通過します。リクエストをバッファリングする際、TypeScriptの
ゲートウェイは、次のホップを
でフレーミングするために、受信時のフレーミングヘッダーを削除します。
。 `fetch` 。

## Inspectorとソースの由来

各言語のREADMEにあるInspector 2.18.0のコマンドを使用してください。Inspectorのデフォルトはレガシーモードなので、モダンモードを
明示的に選択してください。 `tools/list` には
`create_basket` と `add_document`; `tools/call create_basket` が表示され、ハンドルが返されます。
Inspectorのコマンドは新しいSTDIOプロセスを起動するため、別々のCLI呼び出しの間でハンドルは維持されません。
このフローにはSDKクライアントまたはテストを使用してください。

APIの根拠となる情報源：

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` および
  `src/mcp/server/mcpserver/server.py`
  ([リリース](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([ソース](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([ソース](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

については、 [バージョニング規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
および [非推奨機能レジストリ](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
を参照してください。実行記録と制限事項は、 [移行レポート](../../working/mcp-2026-07-28-migration.md).

## に記載されています。

次のステップ [複数回の往復を伴うユーザー入力](../18-multi-round-trip/README.md),
に進むか、 [モジュールの学習パス](../README.md#your-learning-path)に戻るか、
[プロバイダーを直接利用するクライアント](../03-llm-client/README.md) を調べてモデルを統合してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->