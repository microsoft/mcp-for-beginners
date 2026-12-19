# Model Context Protocol における Streamable HTTP (MCP)

このレッスンは以下を対象とします [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 初級。 **所要時間の目安:** 45～90 分（セットアップ時間を除く）。
**前提条件:** [stdio トランスポート](../05-stdio-server/README.md) および
HTTP の基本的な知識。

**学習の流れ:** [前へ: stdio トランスポート](../05-stdio-server/README.md) |
[次へ: MCP Inspector](../13-mcp-inspector/README.md).

このレッスンでは、Streamable HTTP によるストリーミングを紹介します。ローカルの例では
ループバック上の HTTP を使用します。リモート環境にデプロイする場合は、HTTPS と適切な認証が必要です。
またネットワーク制御も必要です。トランスポート、進捗通知、旧 HTTP+SSE トランスポートからの
移行について学びます。

## 学習内容

- デプロイ環境に応じて stdio と Streamable HTTP を選択する。
- リクエスト単位の進捗通知について説明する。
- ローカルの HTTP の例を実行し、リモート環境へのデプロイに必要な制御を確認する。

> [!NOTE]
> リポジトリに含まれるソリューションは **MCP 仕様 `2026-07-28`**.
> に準拠しています。現在の Streamable HTTP リクエストは自己完結型です。
> POST リクエストは `MCP-Protocol-Version` および `Mcp-Method` ヘッダーとともに送信され、
> `Mcp-Name` 必要に応じて使用します。以下を参照してください:
> [MCP の変更点: 2026-07-28 仕様](../../01-CoreConcepts/mcp-2026-07-28.md)
> これらの例を新しい実装で使用する前に確認してください。

## MCP におけるトランスポート機構とストリーミング

このセクションでは、MCP で利用できるさまざまなトランスポート機構と、クライアントとサーバー間のリアルタイム通信でストリーミングを実現する役割について説明します。

### トランスポート機構とは

トランスポート機構は、クライアントとサーバー間でデータをやり取りする方法を定義します。MCP は、さまざまな環境や要件に対応する複数のトランスポートタイプをサポートしています。

- **stdio**: 標準入力/と標準出力。ローカルツールや CLI ベースのツールに適しています。シンプルですが、Web やクラウドには適していません。
- **HTTP+SSE**: MCP では非推奨となった旧式のリモートトランスポートです。 `2025-03-26`
    Streamable HTTP に置き換えられています。新しい実装では使用しないでください。
- **Streamable HTTP**: 通知に対応し、拡張性にも優れた最新の HTTP ベースのストリーミングトランスポートです。ほとんどの本番環境やクラウド環境に推奨されます。

### 比較表

以下の比較表で、これらのトランスポート機構の違いを確認してください。

| トランスポート | ステータス | 通知 | 一般的な用途 |
|---|---|---|---|
| stdio | 現行 | あり | ローカルのサブプロセス |
| HTTP+SSE | 非推奨 | あり | 旧式のリモート実装 |
| Streamable HTTP | 現行 | あり | リモートサーバーおよびクラウドサーバー |

> **ヒント:** 適切なトランスポートの選択は、パフォーマンス、拡張性、ユーザー体験に影響します。 **Streamable HTTP** は、最新の拡張性に優れたクラウド対応アプリケーションに推奨されます。

標準のトランスポートは stdio と Streamable HTTP です。HTTP+SSE は
古い例にのみ登場します。

## ストリーミング: 概念と動機

効果的なリアルタイム通信システムを実装するには、ストリーミングの基本概念とその動機を理解することが重要です。

<strong>ストリーミング</strong> とは、応答全体が準備できるまで待つのではなく、データを小さく扱いやすいチャンクに分けて送受信したり、一連のイベントとして送受信したりするネットワークプログラミングの手法です。特に次の用途に役立ちます。

- 大容量のファイルやデータセット。
- リアルタイムの更新 (例: チャット、進捗バー).
- ユーザーに状況を伝えたい、時間のかかる計算。

ストリーミングの概要は次のとおりです。

- データは一度にまとめてではなく、順次配信されます。
- クライアントは、データの到着に合わせて処理できます。
- 体感遅延が軽減され、ユーザー体験が向上します。

### ストリーミングを使う理由

ストリーミングを使用する理由は次のとおりです。

- ユーザーは最後まで待たずに、すぐにフィードバックを得られる
- リアルタイムアプリケーションと応答性の高い UI を実現できる
- ネットワークとコンピューティングリソースをより効率的に利用できる

### 例: 現行の MCP と一般的な HTTP ストリーミング

Python の例では現行の MCP を使用します。以下の短い Java WebFlux の比較例は、
MCP ではない一般的な HTTP の例です。 **MCP 実装ではありません**: その GET エンドポイントは
ディスカバリー、ツール、リクエストメタデータを実装していません。現行の Java MCP 実装については、
以下を参照してください。 [サーバーとクライアントのガイド](solution/java/README.md),
これは、 `calculate` ツール呼び出し中に進捗を報告します。

#### Python

**サーバー (公式 MCP HTTP アプリを使用する Python):**

```python
"""Stateless MCP Streamable HTTP with request-scoped progress."""

import asyncio

from mcp.server import MCPServer
from mcp.server.mcpserver import Context
from mcp.server.transport_security import TransportSecuritySettings

mcp = MCPServer("File processing")
security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)


@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}


app = mcp.streamable_http_app(
    stateless_http=True, transport_security=security, host="127.0.0.1",
)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
```

**クライアント (公式 MCP クライアントを使用する Python):**

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

サーバーは、完全なツール結果を返す前に、3 件の進捗通知を送信します。
SDK が POST 応答ストリームを管理し、進捗を
呼び出しのコールバックに関連付けます。 `requests` や FastAPI の依存関係は不要です。

#### Java

**サーバー (Spring Boot と Server-Sent Events を使用する Java):**

```java
@RestController
public class CalculatorController {

    @GetMapping(value = "/calculate", produces = MediaType.TEXT_EVENT_STREAM_VALUE)
    public Flux<ServerSentEvent<String>> calculate(@RequestParam double a,
                                                   @RequestParam double b,
                                                   @RequestParam String op) {
        
        double result;
        switch (op) {
            case "add": result = a + b; break;
            case "sub": result = a - b; break;
            case "mul": result = a * b; break;
            case "div": result = b != 0 ? a / b : Double.NaN; break;
            default: result = Double.NaN;
        }

        return Flux.<ServerSentEvent<String>>just(
                    ServerSentEvent.<String>builder()
                        .event("info")
                        .data("Calculating: " + a + " " + op + " " + b)
                        .build(),
                    ServerSentEvent.<String>builder()
                        .event("result")
                        .data(String.valueOf(result))
                        .build()
                )
                .delayElements(Duration.ofSeconds(1));
    }
}
```

**クライアント (Spring WebFlux WebClient を使用する Java):**

```java
@SpringBootApplication
public class CalculatorClientApplication implements CommandLineRunner {

    private final WebClient client = WebClient.builder()
            .baseUrl("http://localhost:8080")
            .build();

    @Override
    public void run(String... args) {
        client.get()
                .uri(uriBuilder -> uriBuilder
                        .path("/calculate")
                        .queryParam("a", 7)
                        .queryParam("b", 5)
                        .queryParam("op", "mul")
                        .build())
                .accept(MediaType.TEXT_EVENT_STREAM)
                .retrieve()
                .bodyToFlux(String.class)
                .doOnNext(System.out::println)
                .blockLast();
    }
}
```

**Java 実装に関する注意:**

- Spring Boot のリアクティブスタックを使用し、 `Flux` ストリーミングを実現
- `ServerSentEvent` はイベントタイプを使った構造化イベントストリーミングを提供
- `WebClient` し、 `bodyToFlux()` はリアクティブなストリーミングの受信を可能にする
- `delayElements()` イベント間の処理時間をシミュレート
- イベントには次のようなタイプを設定できます。 (`info`, `result`) クライアント側での処理を容易にするため

### 比較: 従来型のストリーミングと MCP のストリーミング

従来型のストリーミングと MCP におけるストリーミングの違いを、次のように示します。

| 機能                | 従来型 HTTP ストリーミング         | MCP ストリーミング (通知)      |
|------------------------|-------------------------------|-------------------------------------|
| 主な応答          | チャンク形式                       | 最後に 1 回                      |
| 進捗更新       | データチャンクとして送信           | 通知として送信               |
| クライアントの要件    | ストリームの処理が必要           | リクエスト単位の SDK 進捗コールバック      |
| 用途               | 大容量ファイル、AI トークンストリーム | リクエスト単位の進捗             |

### 推奨事項

Java の `/calculate`
比較例のような一般的な HTTP エンドポイントと MCP のどちらを選ぶかは、クライアントとの契約に基づいて判断してください。一般的なエンドポイントは
単純なデータストリームに適しています。MCP の進捗通知を使えば、最終結果を分けたまま、
時間のかかるツール呼び出しの状態を報告できます。

## MCP におけるストリーミング

MCP では、最終的なツール応答は完全な JSON-RPC 結果のままです。
リクエストの実行中、応答ストリームには
`notifications/progress` そのリクエストの進捗トークンに関連付けられたメッセージを含めることができます。

### 仕組み

主な結果は引き続き単一の応答として送信されます。ただし、処理中に別メッセージとして通知を送信し、クライアントをリアルタイムで更新できます。クライアントは、これらの通知を処理して表示できなければなりません。

### 演習: リクエスト単位の進捗を受信する

を起動します。 [ローカルの Python サーバー](./solution/python/README.md)このクライアントは
リポジトリに含まれる `process_files` ツールを使用します。外部のホストされたサービスが現行仕様に対応していると仮定しません。データがループバックの外に送信されることはありません。
データはループバックの外に出ません。

CPython 3.13.17 を使用し、仮想環境を有効にした状態で SDK をインストールします。

```sh
python -m pip install "mcp==2.3.0"
```

これを次の名前で保存します。 `progress_client.py` そして実行します。 `python progress_client.py`:

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

3 件の進捗更新が順に増加し、その後、完全なファイル結果が返されることを確認してください。
このスクリプトは `is_error` を確認します。HTTP が成功しても、ツールが失敗する場合があるためです。
進捗はこの POST 応答に属します。永続的なプロトコルセッション、
独立した GET ストリーム、セッション識別子は必要ありません。

## 通知とは

「通知」とは何か、MCP の文脈で説明します。

通知は、 `id` を持たず、
応答も受け取りません。MCP では、進捗、キャンセル、
その他の一方向イベントに通知を使用します。

MCP `2026-07-28` には初期化ハンドシェイクも
`notifications/initialized`もありません。SDK はリクエストメタデータを各操作で個別に送信します。
操作ごとに個別に送信します。

通知は、JSON メッセージとして次のように表されます。

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/progress",
  "params": {
    "progressToken": "request-42",
    "progress": 1,
    "total": 3,
    "message": "Processed file 1"
  }
}
```

クライアントは、開始リクエストのメタデータに進捗トークンを指定します。
トークンを手動で作成するのではなく、SDK の進捗コールバックを使用してください。
進捗は帯域外のチャネルではなく、アクティブなリクエストに属します。
診断には、stdio の場合は stderr を、または
非推奨のプロトコル Logging 機能ではなく、OpenTelemetry などの構造化された可観測性を使用してください。

## MCP における通知の実装

MCP で通知を実装するには、リアルタイム更新を処理できるよう、サーバー側とクライアント側の両方を設定する必要があります。これにより、時間のかかる処理の間も、アプリケーションからユーザーにすぐにフィードバックを提供できます。

### サーバー側: 通知の送信

まずサーバー側から始めましょう。MCP では、リクエストの処理中に通知を送信できるツールを定義します。サーバーはコンテキストオブジェクトを使用し、 (通常は `ctx`) これを使ってクライアントにメッセージを送信します。

#### Python

```python
from mcp.server.mcpserver import Context

@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}
```

この `process_files` ツールはファイルの処理中に進捗を報告します。
`ctx.report_progress(...)` は `notifications/progress`を送信します。
非推奨のロギングコールバックは使用しません。

進捗を送信できるよう HTTP 応答のストリーミングを有効にし、
`progress_callback` ツール呼び出し時に指定します。リポジトリに含まれるサーバーは次のように実行します。

```python
# app was built with stateless_http=True and Host/Origin checks.
import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8000)
```

#### .NET

```csharp
using System.ComponentModel;
using ModelContextProtocol;
using ModelContextProtocol.Server;

[McpServerToolType]
public sealed class FileTools
{
    [McpServerTool, Description("A tool that sends progress notifications")]
    public static async Task<string> ProcessFiles(
        string message,
        IProgress<ProgressNotificationValue> progress,
        CancellationToken cancellationToken)
    {
        for (int i = 1; i <= 3; i++)
        {
            progress.Report(new ProgressNotificationValue
            {
                Progress = i,
                Total = 3,
                Message = $"Processing file {i}/3..."
            });
            await Task.Delay(500, cancellationToken);
        }

        return $"Done: {message}";
    }
}
```

この .NET の例では、 `ProcessFiles` ツールに `[McpServerTool]` 属性を付け、各ファイルの処理中にクライアントへ 3 件の進捗通知を送信します。SDK は `IProgress<ProgressNotificationValue>` パラメーターを自動的に注入します。 (これはツールの入力スキーマには現れません。)また、各 `progress.Report(...)` 呼び出しはクライアントに `notifications/progress` メッセージを送信します。

.NET MCP サーバーで通知を有効にするには、 `ModelContextProtocol.AspNetCore` パッケージの Streamable HTTP トランスポートを使用してください。

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Configuration["AllowedHosts"] = "localhost;127.0.0.1;[::1]";
builder.WebHost.UseUrls("http://127.0.0.1:5000");

builder.Services
    .AddMcpServer()
    .WithHttpTransport(options => options.Stateless = true)
    .WithTools<FileTools>();

var app = builder.Build();
app.Use(async (context, next) =>
{
    var origin = context.Request.Headers.Origin;
    if (origin.Count > 0 &&
        (origin.Count != 1 || !string.Equals(origin[0],
            $"{context.Request.Scheme}://{context.Request.Host}", StringComparison.OrdinalIgnoreCase)))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    await next(context);
});
app.MapMcp("/mcp");
app.Run();
```

### クライアント側: 通知の受信

クライアントは、通知が届いたときに処理して表示するメッセージハンドラーを実装する必要があります。

#### Python

の [演習用クライアント](#exercise-consume-request-scoped-progress),
`show_progress` は、呼び出しの進捗を処理します。明示的なワイヤーディスカバリーによって、
サーバーの機能を `call_tool`前に登録します。SDK は更新を
開始リクエストに関連付けます。

#### .NET

```csharp
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var transport = new HttpClientTransport(new()
{
    Endpoint = new Uri("http://127.0.0.1:5000/mcp")
});

await using var client = await McpClient.CreateAsync(transport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

// Handle progress notifications as they arrive
var progress = new Progress<ProgressNotificationValue>(p =>
    Console.WriteLine($"NOTIFICATION: {p.Progress}/{p.Total} {p.Message}"));

var result = await client.CallToolAsync(
    "process_files",
    new Dictionary<string, object?> { ["message"] = "hello" },
    progress);

Console.WriteLine(result.Content.OfType<TextContentBlock>().First().Text);
```

この .NET の例では、クライアントが `IProgress<ProgressNotificationValue>`
ハンドラーを `CallToolAsync`に渡します。SDK はリクエストに進捗トークンを付加し、
一致する `notifications/progress` メッセージをそのハンドラーに振り分けます。
コールバックのスケジューリングによって、出力の表示タイミングが変わることがあります。その他の通知
タイプについては、ハンドラーを登録できます。 `client.RegisterNotificationHandler(...)`.

Streamable HTTP では、応答ストリーミングを有効にし、リクエストに進捗
コールバックを指定してください。stdio も通知に対応しています。

## 進捗通知と利用シナリオ

このセクションでは、MCP における進捗通知の概念と重要性、および Streamable HTTP を使った実装方法を説明します。理解を深めるための実践課題もあります。

進捗通知は、時間のかかる処理中にサーバーからクライアントへ送信されるリアルタイムメッセージです。処理がすべて終わるまで待つ代わりに、サーバーは現在の状況をクライアントに伝え続けます。これにより透明性とユーザー体験が向上し、デバッグも容易になります。

**例:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### 進捗通知の実装方法

MCP で進捗通知を実装する方法は次のとおりです。

- **サーバー側:** を使用して `ctx.report_progress(progress, total, message)` 各項目の処理中に進捗を通知し、最終結果を返す前に送信します。
  各項目を処理するたびに、最終結果を返す前に通知します。
- **クライアント側:** 通知を受信時に表示するメッセージハンドラーを実装します。このハンドラーは、通知と最終結果を区別します。

この [演習](#exercise-consume-request-scoped-progress) には、完全な
Python クライアントとサーバーへのリンクが含まれています。

## セキュリティに関する考慮事項

サーバーを実装する際は常にセキュリティを最優先する必要があります。特に、MCP の Streamable HTTP のような HTTP ベースのトランスポートを使用する場合は重要です。

HTTP ベースのトランスポートで MCP サーバーを実装する際は、セキュリティが最重要事項となります。複数の攻撃経路と保護策に注意して対処する必要があります。

### 概要

HTTP 経由で MCP サーバーを公開する場合、セキュリティは非常に重要です。Streamable HTTP では新たな攻撃対象領域が生じるため、慎重な設定が必要です。

主なセキュリティ上の考慮事項は次のとおりです。

- **Host と Origin の検証**: HTTP の Host と、トランスポートの要件に応じて `Origin`
  ヘッダーを検証し、DNS リバインディング対策に役立ててください。
  Origin の検査は認証ではありません。ブラウザー以外のクライアントはこのヘッダーを省略できます。
- <strong>ループバックへのバインド</strong>: ローカル開発では、
  などの `127.0.0.1` 公開インターフェースではなく、ループバックアドレスにバインドしてください。
- <strong>認証</strong>: 認証を実装し、 (例: API キー、OAuth) 本番環境へのデプロイに適用してください。
- **CORS**: Cross-Origin Resource Sharing を設定し、 (CORS) ポリシーでアクセスを制限してください。
- **HTTPS**: 本番環境では HTTPS を使用して通信を暗号化してください。

### ベストプラクティス

さらに、MCP ストリーミングサーバーのセキュリティを実装する際は、次のベストプラクティスに従ってください。

- 検証せずに受信リクエストを信頼しないでください。
- 認証情報や機密入力をログに記録せずに、アクセスとエラーを監視してください。
- セキュリティ脆弱性を修正するため、依存関係を定期的に更新してください。

### 課題

MCP ストリーミングサーバーでセキュリティを実装する際には、次のような課題があります。

- セキュリティと開発の容易さの両立
- さまざまなクライアント環境との互換性の確保

## SSE から Streamable HTTP へのアップグレード

従来のHTTP+SSEトランスポートを使用するアプリケーションは、Streamable
HTTP。サーバー送信イベント (SSE) はStreamable HTTP内のレスポンス形式として引き続き使用できます。

### アップグレードする理由

リモートMCPサーバーには最新のStreamable HTTPを使用してください。SSEは
POSTレスポンス上で進行状況をエンコードできますが、非推奨のスタンドアロン
HTTP+SSEトランスポートやプロトコルセッションを使い続ける理由にはなりません。

### 移行手順

HTTP+SSEからStreamable HTTPに移行する方法は次のとおりです。

- <strong>サーバーを更新する</strong> チェックイン済みのソリューションにあるステートレスHTTPアプリを使用します。
- <strong>クライアントを</strong> 次のバージョン `2026-07-28` に固定し、実際の機能を明示的に検出します。
- <strong>進行状況コールバックを設定する</strong> 実行時間の長い各ツール呼び出しに設定します。
- <strong>ワイヤーコントラクトをテストする</strong>: リクエストメタデータ、ルーティングヘッダー、完全な結果、
  未サポートのバージョンエラー、およびHost/Originのチェック。

### 互換性の維持

これらのサンプルは、レガシーなネゴシエーションを拒否し、暗黙的なダウングレードは行いません。
クライアントとサーバーを同時に移行してください。別途、本番環境向けの互換性
エンドポイントが必要な場合は、それを分離して廃止時期を明記してください。これは
現行仕様に準拠したこれらのサンプルには含まれません。

### 課題

移行中は、次の課題に必ず対応してください。

- すべてのクライアントが更新されていることを確認する
- 通知配信の違いに対処する

### 課題：独自のストリーミングMCPアプリを構築する

**シナリオ:**
サーバーが項目のリスト (（ファイルやドキュメントなど）) を処理し、各項目の処理が完了するたびに通知を送信するMCPサーバーとクライアントを構築します。クライアントには、通知が届くたびに表示させます。

**手順:**

1. リストを処理し、項目ごとに通知を送信するサーバーツールを実装します。
2. 呼び出しごとの進行状況コールバックを使って更新を表示するクライアントを実装します。
3. サーバーとクライアントの両方を実行して実装をテストし、通知を確認します。

[解決策](./solution/README.md)

## まとめ

Streamable HTTPは自己完結型のリクエストを送信し、リクエストの実行中に進行状況
通知を返すことができます。ローカルのループバック例をリモート環境にデプロイする前に、
追加のセキュリティ対策が必要です。

## 理解度を確認する

リクエストスコープの進行状況通知はどこに届きますか？通知を生成したリクエストのレスポンスストリームに、
最終レスポンスより前に届きます。

## 参考資料と次のステップ

MCPストリーミングについてさらに学び、知識を深めるために、このセクションでは、より高度なアプリケーションの構築に役立つ追加のリソースと次のステップを紹介します。

### 参考資料

- [Microsoft：.NETでHTTPレスポンスストリームを読み取る](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft：サーバー送信イベント (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft：ASP.NET CoreのCORS](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests：ストリーミングリクエスト](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### 次のステップ

- リアルタイム分析、チャット、共同編集にストリーミングを活用する、より高度なMCPツールを構築してみましょう。
- MCPストリーミングとフロントエンドフレームワークの統合を試してみましょう (（React、Vueなど）) ライブUI更新に利用できます。
- 次へ： [MCP Inspectorを使ったデバッグ](../13-mcp-inspector/README.md).
- 任意： [Microsoft Foundry Toolkitを使用する](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->