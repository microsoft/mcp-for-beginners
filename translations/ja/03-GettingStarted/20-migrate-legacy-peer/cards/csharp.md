# C# 移行ガイド

> このレッスンは [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このガイドは、C# MCPピアを2025-11-25改訂版から
公式Cを使って2026-07-28へ移行するためのものです。# SDK 2.4.1では、2.4.0から2.4.1への
パッチ、ステートレスHTTP、検出優先クライアント、非推奨API、および
Tasks拡張機能の所在を扱います。

## ライブラリを選ぶ

- **公式SDK.** C# SDK 2.4.1を.NET SDK 10.0.404で使用 (ランタイム10.0.15),
  を対象とします `net10.0`。C# は
  [SDK一覧](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1：ホスティング、依存性注入、stdio。
  - `ModelContextProtocol.AspNetCore` 2.4.1：Streamable HTTPサーバー
    (`WithHttpTransport` と `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1は両方のパッケージ経由で提供されます。
- **1つのパッケージで両方のリビジョン.** Javaとは異なり、「modern」用の別
  パッケージはありません。リビジョンは `ProtocolVersion` サーバー側の
  クライアントオプションで選択します。

## 2.4.0から2.4.1への変更

[バージョン2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
は2026-12-04にリリースされました。これはプロトコル変更ではなく、シリアル化のパッチです。
[比較ビュー](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
ではクライアントの検出やネゴシエーションのコードに変更はありません。変更点は次の3つです。

- **注釈付きコンテンツ
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  2.4.0では、次を含むコンテンツ `annotations` や、次を含むリソースリンクは `icons`
  シリアル化に失敗しました。クライアントには `-32603` 「エラーが発生しました。」と返されていました。2.4.1で
  修正されています。
- **Nullプロパティ
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  既定のシリアライザーオプションでは、 `null` ユーザー定義プロパティを
  で `structuredContent` 、クライアントが送信するツール引数でも書き込むようになりました。プロトコル
  型では引き続きnullメンバーは省略されます。Tasksサーバーは常に `ttlMs`
  (`null` は無制限を意味する)を書き込むようになり、2.4.0のTasksクライアントでは
  `"ttlMs": null`を読み取れません。先にTasksクライアントをアップグレードするか、ストアに有限の値を設定してください。
  `DefaultTimeToLive`.
- **サンプリングのメディア
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  サンプリングの画像データと音声データが、base64で二重にエンコードされることはなくなりました。

これらの変更は、レッスンのサンプルが行う呼び出しには影響しません。すべてのC# サンプルは
を使ってビルドされ、 `0 Warning(s)` と `0 Error(s)` の両方の
バージョンでテストに合格しました。
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) のコントラクトチェックで
2つの修正を確認できます。2.4.0では、想定どおり失敗します。

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## サーバー：ステートレスHTTPが既定

`HttpServerTransportOptions.SessionMode` は既定で
`HttpServerSessionMode.Stateless` 2026-07-28時点では (SEP-2567). `Stateless` は
に対する便利なプロパティです。 `SessionMode`: `Stateless = true` を選択すると
`HttpServerSessionMode.Stateless`。サンプルでは意図を明確にするため、明示的に設定しています。
意図がわかるようにしています。

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28のリクエストを処理する | `initialize` クライアントは |
| --- | --- | --- |
| `Stateless` (既定で) | リクエストごとに処理します。 `Mcp-Session-Id`はなく、GET、DELETE、および `/sse` は無効です。 | セッションはなく、各リクエストが単独で完結します。 |
| `Stateful` | で拒否されるため `-32022`、二重経路のクライアントはダウングレードします。 | セッションを取得します。 |
| `StatefulForInitializeClients` | 同じエンドポイントでリクエストごとに処理します。 | セッションを取得します。クライアントを段階的に移行するには、これを使用してください。 |

ステートレスモードではサーバーからクライアントへのリクエストを送信できません。代わりにマルチラウンドトリップ
リクエストを (`input_required`) 使用してください。
[レッスン18](../../18-multi-round-trip/README.md)を参照してください。
セッションでのみ意味を持つ `IdleTimeout`, `MaxIdleSessionCount`などのオプションや
`EventStreamStore`は、 `MCP9006`.

`McpServerOptions.ProtocolVersion` では非推奨です。

- `null`は、サーバーが受け入れるリビジョンを決定します。 `initialize` クライアントは要求したバージョンを取得し、
  そうでなければ `2025-11-25`となります。検出クライアントは `2026-07-28`.
- `"2026-07-28"`を取得します。サーバーは `initialize`.
- より古い値を指定すると、サーバーは2026-07-28のリクエスト単位のメタデータを拒否します。

## クライアント：まず検出し、その後フォールバック

`McpClientOptions.ProtocolVersion` がネゴシエーションを制御します。

- **`null` (既定では).** クライアントは2026-07-28を優先し、次を使って確認します。
  `server/discover`。確認にエラーが発生するかタイムアウトすると、
  `initialize` ハンドシェイクにフォールバックし、サーバーが提示するバージョンにダウングレードします。
- **`"2026-07-28"`.** これは要求されるバージョンであり、同時に最小バージョンです。
  クライアントはフォールバックせず、代わりに `McpException` をスローします。すべての
  リクエストには `io.modelcontextprotocol/protocolVersion` が含まれます。 `_meta`.
- **たとえば、それより古いバージョンでは `"2025-11-25"`.** クライアントは確認処理をスキップして
  を使用します。 `initialize`.

確認処理の待機時間は `DiscoverProbeTimeout`です。既定では5秒です。コールドスタートした
stdio子プロセス、たとえば `dotnet` 負荷の高いビルドエージェントでDLLを読み込む場合は、
間に合わないことがあります。すると、バージョンを固定したクライアントは「サーバーは要求された
プロトコルバージョン '2026-07-28' をサポートしていません」というエラーをスローし、バージョンを固定していないクライアントは気付かれないまま
`initialize`にフォールバックします。コールドスタートするピアではタイムアウトを延長してください。

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

これは2.4.1の検証中に発生しました。複数のテストスイートを同時に実行すると、
レッスン17と18のstdio SDKクライアントテストがこのエラーで失敗しました。単独で実行すると、
両方のスイートが2回連続で合格しました。

## 非推奨APIはコンパイル時に警告を出す

Roots、sampling、loggingは診断用の `MCP9005`を共有します。各メッセージには
「 <em>機能は</em> 仕様バージョン2026-07-28で非推奨となり、
将来のバージョンで削除される可能性があります。詳細についてはSEP-2577を参照してください。」と記載されています。
影響を受けるメンバー：

- Roots： `McpClientHandlers.RootsHandler` と `McpServer.RequestRootsAsync`.
- Sampling： `McpClientHandlers.SamplingHandler`。どちらも `McpServer.SampleAsync`
  オーバーロード、 `McpServer.AsSamplingChatClient`および
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging： `McpServer.AsClientLoggerProvider`.

各警告を移行タスクとして扱ってください。警告を抑制するのではなく、サーバーからクライアントへのリクエストを
マルチラウンドトリップリクエストに移行してください。どうしても
古いピア向けの呼び出しを残す必要がある場合は、その呼び出しの周囲だけ `MCP9005` を抑制してください。ほかにも
次の非推奨APIを確認してください。 `MCP9004` (レガシーSSE), `MCP9006` (セッション専用の
HTTPオプション)および `MCP9007` (`AuthorizationRedirectDelegate`。代わりに
`AuthorizationCallbackHandler`)を使用してください。
[診断一覧](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
このリポジトリのC# サンプルは警告なしでビルドできるため、これらのAPIを
呼び出していません。

## Tasksは別パッケージ

Tasks拡張機能は
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
に依存しており、そのパッケージが依存するのは厳密に `ModelContextProtocol [2.4.1]`だけです。そのため、両方をまとめてアップグレードしてください。実験的機能としてはマークされていません。
一緒にアップグレードしてください。

- サーバー： `WithTasks(store)` を通知し、 `io.modelcontextprotocol/tasks` と
  を提供します。 `tasks/get`, `tasks/update`および `tasks/cancel`.
- クライアント： `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`および
  `CallToolWithPollingAsync`.

自分で対処する必要がある点が2つあります。

- `InMemoryMcpTaskStore` はタスクを呼び出し元に関連付けません。
- リクエストを `tasks/cancel` 拒否する場合でも、ハンドラーはリクエストを受け付けたと応答します。
  キャンセルを拒否するには、ストアが例外をスローする必要があります。

この [C# Tasksサンプル](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
では、オプトイン、ポーリング、キャンセル、および各タスクを呼び出し元に関連付けるストアを紹介します。

## 実行する

.NET SDK 10.0.404とPython 3.13.17を使用してください。Pythonテストでは
標準ライブラリのみを使用します。各ブロックはリポジトリのルートから実行します。

ステートレスコア
([レッスン17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

マルチラウンドトリップ
([レッスン18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Module 03のスモークテストとSDKコントラクトチェック：
に記載されている7つのプロジェクトをビルドし、 [.NETテストガイド](../../tests/dotnet/README.md)次のコマンドを実行します。

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks：

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

2.4.1で次の結果を確認してください。

- **各プロジェクトで:** `0 Warning(s)` と `0 Error(s)` がビルドされます。
- **レッスン17のプロトコルテストは:** `Ran 5 tests` 、 `OK`.
- **レッスン17のトランスクリプトテストは:** `Ran 1 test` に合格します。 `OK`。このテストでは、共有ワイヤートランスクリプトの
  9つの手順すべてを、
  `first-request-without-discovery` から `missing-envelope`.
- **まで再生します。:** `Ran 5 tests` レッスン18のプロトコルテストは `OK`.
- **、スモークテストは:** 3 `PASS contract` 行に合格します。 (プロトコルの固定、null許容の
  構造化出力、注釈付きコンテンツ)を確認し、
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasksでは:** 5つの `PASS` チェックに合格します。
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

これらのチェックでは、検出、リクエスト単位のエンベロープとバージョンエラー、
キャッシュヒント、呼び出し元に関連付けられたハンドル、マルチラウンドトリップリクエスト、およびTasks
拡張機能を対象としています。 `subscriptions/listen` や認証は対象外です。

## 旧バージョンのピアを使ったテストを実行する

この [C# 移行セルフテスト](../solution/csharp/README.md) では、固定された
Pythonピアを [`solution/python`](../solution/python/README.md) 内でSDK
2.4.1とともに実行します。ワイヤー上の通信を記録し、どのリビジョンが実行されたかを証明します。Pythonが必要です。
環境には3.10以降をインストールしてください。 `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

7つの `PASS` チェックに合格することを確認してください。
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

この実行では、上記のクライアント動作を確認できるほか、このガイドで
ほかに取り上げていない詳細も確認できます。

- **確認処理で発生したすべてのJSON-RPCエラーはフォールバックします。,** 次のエラーも含みます。 `-32601`,
  `-32602`, `-32000`と、権限エラーの `-32010`です。stdioでは、
  バージョンを固定していないクライアントは `initialize` の後に `-32010`を送信します。ラボの
  `ConnectAsync` ラッパーはそれを止めるため、 `initialize` ワイヤーには送信されません。
- **HTTP 401と403ではフォールバックしません。.** そのまま
  `HttpRequestException`として通知され、送信されるのは `server/discover` だけです。空の
  HTTP 400ではフォールバックします。
- **確認処理がタイムアウトすると、 `notifications/cancelled`,** を送信し、その後 `initialize`.
- **バージョンを固定したクライアントも確認処理を行い、,** をスローします。 `McpException` の前に
  `initialize`が発生しても `-32010`、メッセージには引き続きサーバーが「
  initializeハンドシェイクを要求しているようです」と表示されるため、実際の原因はトレースで確認してください。
- **空の `{}` 検出結果では `JsonException`** フォールバックする代わりに
  例外がスローされます。
- **クライアントは `structuredContent` に対する検証を行いません。 `outputSchema`.**
  自分で検証してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->