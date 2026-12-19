# C# 移行ガイド

> このレッスンは [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このガイドを使って、C# MCP ピアを2025-11-25リビジョンから
公式C# SDK 2.4.1を使った2026-07-28へ移行します。2.4.0から2.4.1への
パッチ、ステートレスHTTP、ディスカバリー優先クライアント、非推奨API、および
Tasks拡張機能の場所を扱います。

## ライブラリを選ぶ

- **公式SDK.** C# SDK 2.4.1、.NET SDK 10.0.404上 (ランタイム10.0.15),
  を対象とします `net10.0`。C# は
  [SDKリスト](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1：ホスティング、依存性注入、stdio。
  - `ModelContextProtocol.AspNetCore` 2.4.1：Streamable HTTPサーバー
    (`WithHttpTransport` と `MapMcp`).
  - `ModelContextProtocol.Core` の両方のパッケージに含まれています。
- **1つのパッケージで両方のリビジョンに対応.** Javaとは異なり、個別の「モダン」
  パッケージはありません。リビジョンは `ProtocolVersion` サーバー側と
  クライアントオプションで選択します。

## 2.4.0から2.4.1への移行

[バージョン2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
は2026-12-04にリリースされました。これはシリアライズのパッチであり、プロトコルの変更ではありません。
[比較ビュー](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
では、クライアントのディスカバリーやネゴシエーションのコードに変更はありません。変更点は3つです。

- **注釈付きコンテンツ
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  2.4.0では、次を含むコンテンツは `annotations` を含むリソースリンクは `icons`
  シリアライズに失敗していました。クライアントには `-32603` 「エラーが発生しました。」と返されていました。2.4.1で
  修正されています。
- **nullプロパティ
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  既定のシリアライザーオプションで、 `null` ユーザー定義プロパティを
  で `structuredContent` 、クライアントが送信するツール引数でも書き込むようになりました。プロトコル
  型では引き続きnullメンバーは省略されます。Tasksサーバーは常に `ttlMs`
  (`null` は無制限を意味します)となるため、2.4.0のTasksクライアントでは読み取れません。
  `"ttlMs": null`。先にTasksクライアントをアップグレードするか、ストアに有限の値を指定してください
  `DefaultTimeToLive`.
- **サンプリングのメディアデータ
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  サンプリングの画像データと音声データが、二重にbase64エンコードされることはなくなりました。

これらの変更は、このレッスンのサンプルが行う呼び出しには影響しません。すべてのC# サンプルは
と `0 Warning(s)` および `0 Error(s)` でビルドされ、両方の
バージョンでテストスイートに合格しました。
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) のコントラクトチェックで、2つの
修正を確認できます。2.4.0では、想定どおりに失敗します。

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## サーバー：ステートレスHTTPが既定

`HttpServerTransportOptions.SessionMode` の既定値は
`HttpServerSessionMode.Stateless` 2026-07-28時点で (SEP-2567). `Stateless` は
の便利なプロパティです `SessionMode`: `Stateless = true` を選択します
`HttpServerSessionMode.Stateless`。レッスンのサンプルでは明示的に設定し、
意図が分かるようにしています。

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28のリクエスト | `initialize` クライアント |
| --- | --- | --- |
| `Stateless` (既定) | リクエストごとに処理します。 `Mcp-Session-Id`はありません。GET、DELETE、 `/sse` は無効です。 | セッションはなく、各リクエストは独立しています。 |
| `Stateful` | で拒否されるため `-32022`、両方の方式に対応するクライアントはダウングレードします。 | セッションを取得します。 |
| `StatefulForInitializeClients` | 同じエンドポイントでリクエストごとに処理します。 | セッションを取得します。これを使ってクライアントを段階的に移行してください。 |

ステートレスモードではサーバーからクライアントへのリクエストを送信できません。代わりに複数ラウンドトリップの
リクエストを使います (`input_required`) 。詳しくは
[レッスン18](../../18-multi-round-trip/README.md)を参照してください。セッションがある場合にのみ
意味を持つオプション（たとえば `IdleTimeout`, `MaxIdleSessionCount`や
`EventStreamStore`など）は、 `MCP9006`.

`McpServerOptions.ProtocolVersion` のもとでは廃止されています。サーバーが受け入れる内容は次で決まります。

- `null`：5つのリビジョンすべて。 `initialize` クライアントは要求したバージョンを取得します
  。そうでなければ `2025-11-25`。ディスカバリークライアントは `2026-07-28`.
- `"2026-07-28"`：サーバーは拒否します `initialize`.
- 以前の値：サーバーは、リクエストごとのメタデータで2026-07-28を拒否します。

## クライアント：まずディスカバリー、次にフォールバック

`McpClientOptions.ProtocolVersion` がネゴシエーションを制御します。

- **`null` (既定).** では、クライアントは2026-07-28を優先し、
  `server/discover`でプローブします。プローブがエラーになるかタイムアウトすると、
  `initialize` ハンドシェイクにフォールバックし、サーバーが提示するバージョンにダウングレードします。
- **`"2026-07-28"`.** これは要求するバージョンであり、同時に最小バージョンです。
  クライアントはフォールバックせず、代わりに `McpException` をスローします。すべての
  リクエストには `io.modelcontextprotocol/protocolVersion` が含まれます。 `_meta`.
- **たとえば、以前のバージョンでは `"2025-11-25"`.** クライアントはプローブを省略し、
  を使用します。 `initialize`.

プローブの待機時間は `DiscoverProbeTimeout`です。既定値は5秒です。起動直後の
stdio子プロセス（たとえば `dotnet` 負荷の高いビルドエージェントでDLLを読み込む場合）は、時間内に応答できないことがあります。
そのため、バージョンを固定したクライアントは「サーバーは要求された
プロトコルバージョン '2026-07-28' をサポートしていません」という例外をスローし、バージョンを固定していないクライアントは静かに
`initialize`へフォールバックします。起動に時間がかかるピアではタイムアウトを延ばしてください。

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

これは2.4.1の検証中に発生しました。複数のテストスイートを同時に実行すると、
レッスン17と18のstdio SDKクライアントテストでこのエラーが発生しました。単独で実行すると、
どちらのテストスイートも2回連続で合格しました。

## 非推奨APIはコンパイル時に警告される

Roots、sampling、loggingは診断用の `MCP9005`を共有しています。それぞれのメッセージには
「 <em>機能は</em> 仕様バージョン2026-07-28で非推奨となり、
将来のバージョンで削除される可能性があります。詳しくはSEP-2577を参照してください。」と記載されています。
影響を受けるメンバーは次のとおりです。

- Roots： `McpClientHandlers.RootsHandler` と `McpServer.RequestRootsAsync`.
- Sampling： `McpClientHandlers.SamplingHandler`。どちらも `McpServer.SampleAsync`
  オーバーロード、 `McpServer.AsSamplingChatClient`、および
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging： `McpServer.AsClientLoggerProvider`.

各警告を移行タスクとして扱ってください。警告を抑制するのではなく、サーバーからクライアントへのリクエストを
複数ラウンドトリップのリクエストに移行してください。古いピア向けに
呼び出しを残す必要がある場合は、その呼び出しの周辺だけで `MCP9005` を抑制してください。ほかにも
確認すべき非推奨API： `MCP9004` (従来のSSE), `MCP9006` (セッション専用
HTTPオプション)、および `MCP9007` (`AuthorizationRedirectDelegate`。代わりに
`AuthorizationCallbackHandler`)を使用してください。
[診断の一覧](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
このリポジトリのC# サンプルは警告なしでビルドされるため、これらのAPIは
呼び出していません。

## Tasksは別パッケージ

Tasks拡張機能は
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
として提供されます。そのパッケージが依存するのは、正確に `ModelContextProtocol [2.4.1]`のみなので、両方を一緒にアップグレードしてください。実験的機能としてはマークされていません。
。

- サーバー： `WithTasks(store)` を通知し、 `io.modelcontextprotocol/tasks` および
  を提供します `tasks/get`, `tasks/update`。 `tasks/cancel`.
- クライアント： `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`および
  `CallToolWithPollingAsync`.

自分で対処する必要がある点が2つあります。

- `InMemoryMcpTaskStore` では、タスクが呼び出し元に紐付けられません。
- の `tasks/cancel` ハンドラーは、ストアが
  リクエストを拒否しても確認応答を返します。キャンセルを拒否するには、ストア側で例外をスローする必要があります。

の [C# Tasksサンプル](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
では、オプトイン、ポーリング、キャンセル、および各タスクを呼び出し元に紐付けるストアを示します。

## 実行する

.NET SDK 10.0.404とPython 3.13.17を使用してください。Pythonのテストで使うのは
標準ライブラリだけです。各コードブロックはリポジトリのルートから実行します。

ステートレスなコア
([レッスン17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

複数ラウンドトリップ
([レッスン18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Module 03のスモークテストとSDKコントラクトチェック：
に記載された7つのプロジェクトをビルドし、 [.NETテストガイド](../../tests/dotnet/README.md)に従って、次を実行します。

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks：

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

2.4.1では、次の結果を確認してください。

- **各プロジェクトで:** `0 Warning(s)` と `0 Error(s)` が実行されます。
- **レッスン17のプロトコルテストは:** `Ran 5 tests` 、また `OK`.
- **レッスン17のトランスクリプトテストは:** `Ran 1 test` に合格します `OK`。このテストでは、共有ワイヤートランスクリプトの
  9つのステップすべてを、
  `first-request-without-discovery` から `missing-envelope`.
- **再生します。レッスン18のプロトコルテストは:** `Ran 5 tests` に合格し、 `OK`.
- **スモークテストは:** 3 `PASS contract` 行あります (。プロトコルの固定、null許容の
  構造化出力、および注釈付きコンテンツ)を確認した後、
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasksの:** 5つの `PASS` チェックを行います。
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

これらのチェックでは、ディスカバリー、リクエストごとのエンベロープとバージョンエラー、
キャッシュヒント、呼び出し元に紐付いたハンドル、複数ラウンドトリップのリクエスト、およびTasks
拡張機能を確認します。 `subscriptions/listen` や認可は対象外です。

## 古いピアでのテストを実行する

この [C# 移行セルフテスト](../solution/csharp/README.md) では、凍結された
内のPythonピアを [`solution/python`](../solution/python/README.md) SDK
2.4.1で動かします。ワイヤー通信を記録し、どのリビジョンが実行されたかを検証します。Python
3.10以降をお使いの `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

チェックが7つあることを確認し、その後 `PASS` を実行してください。
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

この実行で、上記のクライアント動作を確認できるほか、このガイドでほかに触れていない次の詳細も分かります。
次の点も確認できます。

- **プローブ中に発生したすべてのJSON-RPCエラーでフォールバックします,** 次を含みます。 `-32601`,
  `-32602`, `-32000`。権限エラーも `-32010`対象です。stdioでは、
  バージョンを固定していないクライアントは `initialize` の後に `-32010`を送信します。ラボの
  `ConnectAsync` ラッパーは、それが `initialize` ワイヤーに到達する前に停止させます。
- **HTTP 401と403ではフォールバックしない.** それらは
  `HttpRequestException`として通知され、送信されるのは `server/discover` のみです。空の
  HTTP 400ではフォールバックします。
- **プローブがタイムアウトすると `notifications/cancelled`,** を送信し、その後 `initialize`.
- **バージョンを固定したクライアントもプローブします,** 。その後、 `McpException` の前に例外をスローします。
  `initialize`の後でも、 `-32010`メッセージには「サーバーはinitializeハンドシェイクを要求しているようです」と表示されるため、
  実際の原因はトレースを確認してください。
- **空の `{}` discover結果では `JsonException`** フォールバックせず、例外がスローされます
  。
- **クライアントは `structuredContent` に対する検証を行いません `outputSchema`.**
  。自分で検証してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->