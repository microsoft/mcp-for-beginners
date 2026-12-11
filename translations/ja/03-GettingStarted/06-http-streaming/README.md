# Model Context Protocol における Streamable HTTP (MCP)

このレッスンの対象は [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 初級。 **所要時間の目安:** 45～90 分（セットアップ時間を除く）。
**前提条件:** [stdio トランスポート](../05-stdio-server/README.md) および
HTTP の基本的な知識。

**学習の流れ:** [前へ：stdio トランスポート](../05-stdio-server/README.md) |
[次へ：MCP Inspector](../13-mcp-inspector/README.md).

このレッスンでは、Streamable HTTP によるストリーミングを紹介します。ローカルの例では
ループバック上の HTTP を使用します。リモートにデプロイする場合は HTTPS と適切な認可
およびネットワーク制御が必要です。トランスポート、進捗通知、古い HTTP+SSE トランスポートからの
移行について学びます。

## 学習内容

- デプロイに応じて stdio と Streamable HTTP を選択する。
- リクエスト単位の進捗通知について説明する。
- ローカルの HTTP の例を実行し、リモートデプロイに必要な制御を特定する。

> [!NOTE]
> リポジトリに含まれるソリューションは **MCP 仕様 `2026-07-28`**.
> 現在の Streamable HTTP リクエストは自己完結型で、
> 次の内容を含む POST リクエストです。 `MCP-Protocol-Version` および `Mcp-Method` ヘッダー、さらに必要に応じて
> `Mcp-Name` を指定します。
> [MCP の変更点：2026-07-28 仕様](../../01-CoreConcepts/mcp-2026-07-28.md)
> 新しい実装でこれらの例を使用する前に確認してください。

## MCP のトランスポート機構とストリーミング

このセクションでは、MCP で利用できるさまざまなトランスポート機構と、クライアントとサーバー間のリアルタイム通信でストリーミングを実現する役割について説明します。

### トランスポート機構とは

トランスポート機構は、クライアントとサーバー間でデータを交換する方法を定義します。MCP は、さまざまな環境や要件に対応する複数のトランスポート形式をサポートしています。

- **stdio**: 標準入力/標準出力。ローカルツールや CLI ベースのツールに適しています。シンプルですが、Web やクラウドには適していません。
- **HTTP+SSE**: MCP では非推奨となった従来のリモートトランスポートで、 `2025-03-26`
    Streamable HTTP に置き換えられています。新しい実装では使用しないでください。
- **Streamable HTTP**: 通知をサポートし、スケーラビリティに優れた、最新の HTTP ベースのストリーミングトランスポートです。ほとんどの本番環境やクラウドのシナリオで推奨されます。

### 比較表

以下の比較表で、これらのトランスポート機構の違いを確認してください。

| トランスポート | ステータス | 通知 | 一般的な用途 |
|---|---|---|---|
| stdio | 現行 | はい | ローカルサブプロセス |
| HTTP+SSE | 非推奨 | はい | 従来のリモート実装 |
| Streamable HTTP | 現行 | はい | リモートサーバーおよびクラウドサーバー |

> **ヒント:** 適切なトランスポートを選ぶことは、パフォーマンス、スケーラビリティ、ユーザー体験に影響します。 **Streamable HTTP** は、最新のスケーラブルでクラウド対応のアプリケーションに推奨されます。

標準のトランスポートは stdio と Streamable HTTP です。HTTP+SSE は
古い例でのみ取り上げられています。

## ストリーミング：概念と動機

効果的なリアルタイム通信システムを実装するには、ストリーミングの基本概念とその動機を理解することが不可欠です。

<strong>ストリーミング</strong> とは、応答全体の準備ができるまで待つのではなく、データを小さく扱いやすいチャンクに分けたり、一連のイベントとして送受信したりするネットワークプログラミングの手法です。特に次のような場合に役立ちます。

- 大容量のファイルやデータセット。
- リアルタイム更新 (例：チャット、進捗バー).
- ユーザーに状況を知らせながら実行したい、時間のかかる計算。

ストリーミングについて、概要として知っておくべきことは次のとおりです。

- データは一度にまとめてではなく、順次配信されます。
- クライアントはデータの到着に合わせて処理できます。
- 体感レイテンシーを減らし、ユーザー体験を向上させます。

### ストリーミングを使う理由

ストリーミングを使う理由は次のとおりです。

- ユーザーは最後まで待つのではなく、すぐにフィードバックを得られる
- リアルタイムアプリケーションと応答性の高い UI を実現できる
- ネットワークとコンピューティングリソースをより効率的に利用できる

### 例：現行 MCP と一般的な HTTP ストリーミング

Python の例では現行の MCP を使用しています。以下の短い Java WebFlux の比較例は、
一般的な HTTP の例であり、 **MCP 実装ではありません。**: その GET エンドポイントは、
ディスカバリー、ツール、リクエストメタデータを実装していません。現行の Java MCP 実装については、
次のガイドを参照してください。 [サーバーとクライアントのガイド](solution/java/README.md),
このガイドでは、 `calculate` ツール呼び出し中の進捗を報告します。

#### Python

**サーバー (公式 MCP HTTP アプリを使用した Python):**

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

**クライアント (公式 MCP クライアントを使用した Python):**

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

サーバーは、完全なツール結果を返す前に、3 件の進捗通知を報告します。
SDK は POST 応答ストリームを管理し、進捗を関連するコールに結び付けます。
コールバックには `requests` や FastAPI の依存関係は必要ありません。

#### Java

**サーバー (Spring Boot と Server-Sent Events を使用した Java):**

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

**クライアント (Spring WebFlux WebClient を使用した Java):**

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

**Java の実装に関する注意事項:**

- Spring Boot のリアクティブスタックと `Flux` をストリーミングに使用します
- `ServerSentEvent` イベントタイプを使った構造化イベントストリーミングを提供します
- `WebClient` を使用すると `bodyToFlux()` リアクティブなストリーミングの消費が可能になります
- `delayElements()` イベント間の処理時間をシミュレートします
- イベントには、 (`info`, `result`) クライアントがより適切に処理できるよう、タイプを設定できます

### 比較：従来のストリーミングと MCP ストリーミング

「従来型」のストリーミングと MCP におけるストリーミングの違いを、次のように示します。

| 機能                | 従来の HTTP ストリーミング         | MCP ストリーミング (通知)      |
|------------------------|-------------------------------|-------------------------------------|
| 主な応答          | チャンク化                       | 最後に 1 回                      |
| 進捗更新       | データチャンクとして送信           | 通知として送信               |
| クライアントの要件    | ストリームを処理する必要がある           | コール単位の SDK 進捗コールバック      |
| 用途               | 大容量ファイル、AI トークンストリーム | リクエスト単位の進捗             |

### 推奨事項

Java の比較例のような一般的な HTTP エンドポイントと MCP のどちらを使うかは、 `/calculate`
クライアントとの契約に基づいて選択してください。一般的なエンドポイントは、
単純なデータストリームに適している場合があります。MCP の進捗通知を使えば、
最終結果を分けたまま、時間のかかるツール呼び出しの状況を報告できます。

## MCP におけるストリーミング

MCP では、最終的なツール応答は完全な JSON-RPC 結果のままです。
リクエストの実行中、その応答ストリームには、
`notifications/progress` そのリクエストの進捗トークンに関連付けられたメッセージを含めることができます。

### 仕組み

主な結果は引き続き単一の応答として送信されます。ただし、処理中に別個のメッセージとして通知を送信し、クライアントをリアルタイムで更新できます。クライアントはこれらの通知を処理して表示できる必要があります。

### 演習：リクエスト単位の進捗を受け取る

次を起動します。 [ローカルの Python サーバー](./solution/python/README.md)このクライアントは
リポジトリに含まれる `process_files` ツールを使用します。外部の
ホスト型サービスが現行の仕様をサポートしていることを前提としません。データがループバックの外に出ることはありません。

CPython 3.13.17 と有効化済みの仮想環境を使って、SDK をインストールします。

```sh
python -m pip install "mcp==2.3.0"
```

これを次の名前で保存し、 `progress_client.py` 実行します。 `python progress_client.py`:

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

増加していく進捗更新が 3 回表示された後、完全なファイル結果が返されます。
スクリプトは `is_error` を確認します。HTTP が成功しても、ツールが失敗する可能性があるためです。
進捗はこの POST 応答に属します。永続的なプロトコルセッション、
単独の GET ストリーム、セッション識別子は必要ありません。

## 通知とは

「通知」と述べましたが、MCP ではこれは何を意味するのでしょうか。

通知は、 `id` を持たず、
応答を受け取らない JSON-RPC メッセージです。MCP では進捗、キャンセル、
その他の一方向イベントに通知を使用します。

MCP `2026-07-28` には初期化ハンドシェイクも
`notifications/initialized`もありません。SDK はリクエストメタデータを操作ごとに独立して送信します。
。

JSON メッセージの通知は次のようになります。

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

クライアントは、処理を開始するリクエストのメタデータに進捗トークンを指定します。
トークンを手動で作成するのではなく、SDK の進捗コールバックを使用してください。
進捗は帯域外のチャネルではなく、実行中のリクエストに属します。
診断には、stdio の場合は stderr を使用するか、
OpenTelemetry などの構造化オブザーバビリティを使用してください。非推奨のプロトコル Logging 機能は使用しないでください。

## MCP での通知の実装

MCP で通知を実装するには、リアルタイム更新を処理できるよう、サーバー側とクライアント側の両方を設定する必要があります。これにより、時間のかかる処理中にユーザーへすぐにフィードバックを提供できます。

### サーバー側：通知の送信

まずサーバー側から始めましょう。MCP では、リクエストの処理中に通知を送信できるツールを定義します。サーバーはコンテキストオブジェクトを使って、 (通常は `ctx`) クライアントにメッセージを送信します。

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

この `process_files` ツールは、ファイルの処理中に進捗を報告します。
`ctx.report_progress(...)` は `notifications/progress`を送信します。非推奨のロギングコールバックは使用しません。
。

進捗を受け取るには、HTTP 応答ストリーミングを有効にしたままにし、
`progress_callback` ツールの呼び出し時に指定します。リポジトリに含まれるサーバーは次のように実行します。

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

この .NET の例では、 `ProcessFiles` ツールに `[McpServerTool]` 属性を付け、各ファイルの処理時に 3 件の進捗通知をクライアントへ送信します。SDK は `IProgress<ProgressNotificationValue>` パラメーターを自動的に挿入します。 (これはツールの入力スキーマには表示されません)。各 `progress.Report(...)` 呼び出しでは、 `notifications/progress` メッセージがクライアントに送信されます。

.NET MCP サーバーで通知を有効にするには、次のパッケージの Streamable HTTP トランスポートを使用していることを確認してください。 `ModelContextProtocol.AspNetCore` ：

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

### クライアント側：通知の受信

クライアントは、通知が届いたときに処理して表示するメッセージハンドラーを実装する必要があります。

#### Python

この [演習用クライアント](#exercise-consume-request-scoped-progress),
`show_progress` は、コールの進捗を処理します。明示的なワイヤーディスカバリーによって、
呼び出し前にサーバーの機能を登録します。 `call_tool`。SDK は更新を
処理を開始したリクエストに関連付けます。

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

この .NET の例では、クライアントは `IProgress<ProgressNotificationValue>`
ハンドラーを `CallToolAsync`に渡します。SDK はリクエストに進捗トークンを付加し、
一致する `notifications/progress` メッセージをそのハンドラーに振り分けます。
コールバックのスケジューリングによって、出力が表示されるタイミングが変わることがあります。その他の通知
タイプについては、次の関数でハンドラーを登録できます。 `client.RegisterNotificationHandler(...)`.

Streamable HTTP では、応答ストリーミングを有効にし、リクエストに進捗
コールバックを指定してください。stdio も通知をサポートします。

## 進捗通知とシナリオ

このセクションでは、MCP における進捗通知の概念と重要性、および Streamable HTTP を使った実装方法について説明します。理解を深めるための実践課題も用意されています。

進捗通知は、時間のかかる処理中にサーバーからクライアントへ送信されるリアルタイムメッセージです。処理全体の完了を待たせるのではなく、サーバーが現在の状況をクライアントに知らせ続けます。これにより透明性とユーザー体験が向上し、デバッグも容易になります。

**例:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### 進捗通知の実装方法

MCP で進捗通知を実装する方法は次のとおりです。

- **サーバー側では:** を使用して、 `ctx.report_progress(progress, total, message)` 各項目の処理時に進捗を報告し、最終結果を返す前に通知します。
  。
- **クライアント側では:** 通知が届いたときに監視して表示するメッセージハンドラーを実装します。このハンドラーは、通知と最終結果を区別します。

この [演習](#exercise-consume-request-scoped-progress) には、完成した
Python クライアントと、そのサーバーへのリンクが含まれています。

## セキュリティに関する考慮事項

サーバーを実装する際は常にセキュリティを最優先にする必要があります。特に MCP の Streamable HTTP のような HTTP ベースのトランスポートを使用する場合は重要です。

HTTP ベースのトランスポートを使用して MCP サーバーを実装する場合、セキュリティは極めて重要な課題となります。複数の攻撃経路と保護策に注意を払う必要があります。

### 概要

HTTP 経由で MCP サーバーを公開する場合、セキュリティは不可欠です。Streamable HTTP は新たな攻撃対象領域をもたらすため、慎重な設定が必要です。

セキュリティに関する主な考慮事項は次のとおりです。

- **Host と Origin の検証**: DNS リバインディングへの対策として、HTTP の Host と、トランスポートで必要とされる `Origin`
  ヘッダーを検証してください。
  Origin のチェックは認証ではありません。ブラウザー以外のクライアントはこのヘッダーを省略できます。
- <strong>ループバックへのバインド</strong>: ローカル開発では、
  などの `127.0.0.1` ループバックアドレスにバインドし、パブリックインターフェースにはバインドしないでください。
- <strong>認証</strong>: 本番環境へのデプロイでは、 (（API キー、OAuth など）) を使った認証を実装してください。
- **CORS**: クロスオリジンリソース共有を設定して、 (CORS) ポリシーでアクセスを制限してください。
- **HTTPS**: 本番環境では HTTPS を使用して通信を暗号化してください。

### ベストプラクティス

さらに、MCP ストリーミングサーバーでセキュリティを実装する際は、次のベストプラクティスに従ってください。

- 検証せずに受信リクエストを信頼しないでください。
- 認証情報や機密性の高い入力を記録せずに、アクセスとエラーを監視してください。
- セキュリティの脆弱性を修正するため、依存関係を定期的に更新してください。

### 課題

MCP ストリーミングサーバーでセキュリティを実装する際には、次のような課題があります。

- セキュリティと開発のしやすさの両立
- さまざまなクライアント環境との互換性の確保

## SSE から Streamable HTTP への移行

レガシー HTTP+SSE トランスポートを使用するアプリケーションは、Streamable
HTTP に移行してください。Server-Sent Events (SSE) は、Streamable HTTP 内でも引き続きレスポンス形式として使用されます。

### アップグレードする理由

リモート MCP サーバーには最新の Streamable HTTP を使用してください。SSE は
POST レスポンスで進行状況をエンコードできますが、それは非推奨の
スタンドアロン HTTP+SSE トランスポートやプロトコルセッションを維持する理由にはなりません。

### 移行手順

HTTP+SSE から Streamable HTTP に移行する方法は次のとおりです。

- <strong>サーバーを更新する</strong> チェックイン済みのソリューションに示されているステートレス HTTP アプリを使用します。
- <strong>クライアントのバージョンを固定する</strong> を `2026-07-28` 指定し、実際の機能を明示的に検出します。
- <strong>進行状況コールバックを設定する</strong> 時間のかかる各ツール呼び出しに設定します。
- <strong>ワイヤーコントラクトをテストする</strong>: リクエストメタデータ、ルーティングヘッダー、完了した結果、
  未対応バージョンのエラー、および Host と/Origin のチェックをテストします。

### 互換性の維持

これらのサンプルでは、レガシーなネゴシエーションを黙ってダウングレードするのではなく、拒否します。
クライアントとサーバーを一緒に移行してください。別個の本番環境向け互換性
エンドポイントが必要な場合は、それを分離して廃止時期を文書化してください。これは
現行仕様に準拠したサンプルには含まれていません。

### 課題

移行中に、以下の課題に対処してください。

- すべてのクライアントが更新されていることの確認
- 通知配信の違いへの対処

### 課題：独自のストリーミング MCP アプリを構築する

**シナリオ:**
サーバーが項目のリスト (（ファイルやドキュメントなど）) を処理し、各項目の処理ごとに通知を送信する MCP サーバーとクライアントを構築します。クライアントは、届いた通知をそれぞれ表示する必要があります。

**手順:**

1. リストを処理し、項目ごとに通知を送信するサーバーツールを実装します。
2. 呼び出しごとの進行状況コールバックを備え、更新を表示するクライアントを実装します。
3. サーバーとクライアントの両方を実行して実装をテストし、通知を確認します。

[解決策](./solution/README.md)

## まとめ

Streamable HTTP は自己完結型のリクエストを送信し、リクエストの実行中に進行状況
通知を返すことができます。ローカルループバックの例をリモート環境にデプロイする前に、
追加のセキュリティ対策が必要です。

## 理解度チェック

リクエストスコープの進行状況通知はどこに届きますか？通知を生成したリクエストの
レスポンスストリームに、最終レスポンスより前に届きます。

## 参考資料と次のステップ

MCP ストリーミングの学習を続け、知識を深められるよう、このセクションでは、より高度なアプリケーションを構築するための追加リソースと次のステップを紹介します。

### 参考資料

- [Microsoft：.NET で HTTP レスポンスストリームを読み取る](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft：Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft：ASP.NET Core の CORS](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests：ストリーミングリクエスト](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### 次のステップ

- リアルタイム分析、チャット、共同編集にストリーミングを活用する、より高度な MCP ツールの構築を試してみましょう。
- MCP ストリーミングとフロントエンドフレームワーク（ (React、Vue など) ）を連携させて、UI をリアルタイムに更新する方法を探ってみましょう。
- 次へ： [MCP Inspector によるデバッグ](../13-mcp-inspector/README.md).
- 任意： [Microsoft Foundry Toolkit を使用する](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->