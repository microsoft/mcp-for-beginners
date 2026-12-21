# Streamable HTTP w Model Context Protocol (MCP)

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Początkujący. **Szacowany czas:** 45–90 minut, bez czasu na konfigurację.
**Wymagania wstępne:** [Transport stdio](../05-stdio-server/README.md) oraz
podstawowa znajomość HTTP.

**Ścieżka nauki:** [Poprzednia: transport stdio](../05-stdio-server/README.md) |
[Następna: MCP Inspector](../13-mcp-inspector/README.md).

W tej lekcji omówimy przesyłanie strumieniowe za pomocą Streamable HTTP. Lokalne przykłady wykorzystują
protokół HTTP w interfejsie loopback; wdrożenie zdalne wymaga HTTPS oraz odpowiedniej autoryzacji
i zabezpieczeń sieciowych. Poznasz transporty, powiadomienia o postępach oraz
migrację ze starszego transportu HTTP+SSE.

## Czego się nauczysz

- Wybierać między stdio a Streamable HTTP na potrzeby wdrożenia.
- Wyjaśniać powiadomienia o postępach w zakresie pojedynczego żądania.
- Uruchamiać lokalny przykład HTTP i wskazywać zabezpieczenia potrzebne przy wdrożeniu zdalnym.

> [!NOTE]
> Rozwiązania dołączone do repozytorium są zgodne z **specyfikacją MCP `2026-07-28`**.
> Bieżące żądania Streamable HTTP są samowystarczalne
> żądania POST z nagłówkami `MCP-Protocol-Version` oraz `Mcp-Method` a w razie potrzeby także
> `Mcp-Name` . Zobacz
> [Co się zmieniło w MCP: specyfikacja z 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> zanim użyjesz tych przykładów w nowej implementacji.

## Mechanizmy transportu i przesyłanie strumieniowe w MCP

W tej sekcji omówiono różne mechanizmy transportu dostępne w MCP oraz ich rolę w zapewnianiu możliwości przesyłania strumieniowego na potrzeby komunikacji w czasie rzeczywistym między klientami i serwerami.

### Czym jest mechanizm transportu?

Mechanizm transportu określa sposób wymiany danych między klientem a serwerem. MCP obsługuje wiele typów transportu, aby sprostać różnym środowiskom i wymaganiom:

- **stdio**: standardowe wejście/i wyjście, odpowiednie dla narzędzi lokalnych i opartych na CLI. Proste, ale nieodpowiednie do zastosowań internetowych ani chmurowych.
- **HTTP+SSE**: starszy transport zdalny, przestarzały w MCP `2025-03-26`
    i zastąpiony przez Streamable HTTP. Nie używaj go w nowych implementacjach.
- **Streamable HTTP**: nowoczesny transport strumieniowy oparty na HTTP, obsługujący powiadomienia i zapewniający lepszą skalowalność. Zalecany w większości scenariuszy produkcyjnych i chmurowych.

### Tabela porównawcza

Zapoznaj się z poniższą tabelą porównawczą, aby zrozumieć różnice między tymi mechanizmami transportu:

| Transport | Stan | Powiadomienia | Typowe zastosowanie |
|---|---|---|---|
| stdio | Bieżący | Tak | Lokalne podprocesy |
| HTTP+SSE | Przestarzały | Tak | Starsze implementacje zdalne |
| Streamable HTTP | Bieżący | Tak | Serwery zdalne i chmurowe |

> **Wskazówka:** Wybór odpowiedniego transportu wpływa na wydajność, skalowalność i wygodę użytkownika. **Streamable HTTP** jest zalecany w nowoczesnych, skalowalnych aplikacjach gotowych na wdrożenie w chmurze.

Standardowe transporty to stdio i Streamable HTTP. HTTP+SSE występuje tylko w
starszych przykładach.

## Przesyłanie strumieniowe: pojęcia i motywacja

Zrozumienie podstawowych pojęć i powodów stosowania przesyłania strumieniowego jest niezbędne do tworzenia skutecznych systemów komunikacji w czasie rzeczywistym.

**Przesyłanie strumieniowe** to technika programowania sieciowego, która umożliwia wysyłanie i odbieranie danych w małych, łatwych do obsłużenia fragmentach lub jako sekwencji zdarzeń, zamiast czekać na przygotowanie całej odpowiedzi. Jest to szczególnie przydatne w przypadku:

- Dużych plików lub zbiorów danych.
- Aktualizacji w czasie rzeczywistym (np. czatu, pasków postępu).
- Długotrwałych obliczeń, podczas których chcesz na bieżąco informować użytkownika.

Oto najważniejsze informacje o przesyłaniu strumieniowym:

- Dane są dostarczane stopniowo, a nie wszystkie naraz.
- Klient może przetwarzać dane w miarę ich napływania.
- Zmniejsza to odczuwalne opóźnienie i poprawia komfort użytkowania.

### Po co używać przesyłania strumieniowego?

Oto powody, dla których warto korzystać z przesyłania strumieniowego:

- Użytkownicy otrzymują informację zwrotną od razu, a nie dopiero na końcu
- Umożliwia tworzenie aplikacji działających w czasie rzeczywistym i responsywnych interfejsów użytkownika
- Efektywniejsze wykorzystanie sieci i zasobów obliczeniowych

### Przykład: bieżące MCP i ogólne przesyłanie strumieniowe HTTP

Przykład w Pythonie wykorzystuje bieżące MCP. Krótkie porównanie z Java WebFlux
poniżej przedstawia ogólne HTTP, **a nie implementację MCP**: jego punkt końcowy GET
nie implementuje mechanizmu wykrywania, narzędzi ani metadanych żądania. Pełne, bieżące
implementacje MCP w Javie znajdziesz w [przewodniku po serwerze i kliencie](solution/java/README.md),
który raportuje postępy podczas `calculate` wywołania narzędzia.

#### Python

**Serwer (Python z oficjalną aplikacją HTTP MCP):**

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

**Klient (Python z oficjalnym klientem MCP):**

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

Serwer wysyła trzy powiadomienia o postępach, a następnie zwraca jeden kompletny
wynik narzędzia. SDK obsługuje strumień odpowiedzi POST i kojarzy powiadomienia o postępach
z funkcją zwrotną wywołania. Nie jest potrzebna zależność od `requests` ani FastAPI.

#### Java

**Serwer (Java z Spring Boot i Server-Sent Events):**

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

**Klient (Java z WebClient z Spring WebFlux):**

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

**Uwagi dotyczące implementacji w Javie:**

- Wykorzystuje reaktywny stos Spring Boot z `Flux` do przesyłania strumieniowego
- `ServerSentEvent` zapewnia uporządkowane przesyłanie zdarzeń z typami zdarzeń
- `WebClient` z `bodyToFlux()` umożliwia reaktywne odbieranie strumienia
- `delayElements()` symuluje czas przetwarzania między zdarzeniami
- Zdarzenia mogą mieć typy (`info`, `result`) co ułatwia ich obsługę po stronie klienta

### Porównanie: klasyczne przesyłanie strumieniowe a przesyłanie strumieniowe MCP

Różnice między klasycznym sposobem przesyłania strumieniowego a jego działaniem w MCP można przedstawić następująco:

| Funkcja                | Klasyczne przesyłanie strumieniowe HTTP         | Przesyłanie strumieniowe MCP (Powiadomienia)      |
|------------------------|-------------------------------|-------------------------------------|
| Główna odpowiedź          | Fragmentowana                       | Pojedyncza, na końcu                      |
| Aktualizacje postępu       | Wysyłane jako fragmenty danych           | Wysyłane jako powiadomienia               |
| Wymagania wobec klienta    | Musi przetwarzać strumień           | Funkcja zwrotna postępu SDK dla danego wywołania      |
| Zastosowanie               | Duże pliki, strumienie tokenów AI | Postęp w zakresie pojedynczego żądania             |

### Zalecenia

Wybierz ogólny punkt końcowy HTTP, taki jak w `/calculate`
porównaniu w Javie, albo MCP — zależnie od kontraktu klienta. Ogólny punkt końcowy może sprawdzić się w przypadku
prostych strumieni danych; powiadomienia o postępach MCP pomagają raportować stan
długotrwałych wywołań narzędzi, zachowując oddzielny wynik końcowy.

## Przesyłanie strumieniowe w MCP

W MCP końcowa odpowiedź narzędzia pozostaje kompletnym wynikiem JSON-RPC.
Podczas wykonywania żądania jego strumień odpowiedzi może zawierać
`notifications/progress` komunikaty skorelowane z tokenem postępu tego żądania.

### Jak to działa

Główny wynik nadal jest wysyłany jako pojedyncza odpowiedź. W trakcie przetwarzania można jednak wysyłać oddzielne komunikaty z powiadomieniami, aktualizując klienta w czasie rzeczywistym. Klient musi umieć obsługiwać i wyświetlać te powiadomienia.

### Ćwiczenie: odbieranie postępu w zakresie pojedynczego żądania

Uruchom [lokalny serwer Python](./solution/python/README.md). Ten klient
korzysta z dołączonego do repozytorium `process_files` narzędzia, zamiast zakładać, że zewnętrzna
usługa hostowana obsługuje bieżącą specyfikację. Żadne dane nie opuszczają interfejsu loopback.

Po aktywowaniu środowiska wirtualnego z CPython 3.13.17 zainstaluj SDK:

```sh
python -m pip install "mcp==2.3.0"
```

Zapisz to jako `progress_client.py` i uruchom `python progress_client.py`:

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

Oczekuj trzech rosnących aktualizacji postępu, po których pojawi się kompletny wynik dotyczący pliku.
Skrypt sprawdza `is_error` ponieważ wywołanie narzędzia może zakończyć się niepowodzeniem nawet wtedy, gdy żądanie HTTP się powiedzie.
Postęp jest powiązany z odpowiedzią na to żądanie POST; nie jest potrzebna trwała sesja protokołu,
samodzielny strumień GET ani identyfikator sesji.

## Czym jest powiadomienie?

Użyliśmy terminu „powiadomienie”. Co oznacza on w kontekście MCP?

Powiadomienie to komunikat JSON-RPC, który nie zawiera `id` i nie
otrzymuje odpowiedzi. MCP używa powiadomień do przekazywania informacji o postępach, anulowaniu i
innych zdarzeniach jednokierunkowych.

MCP `2026-07-28` nie ma uzgadniania inicjalizacji ani
`notifications/initialized`. SDK wysyła metadane żądania niezależnie
przy każdej operacji.

Powiadomienie wygląda następująco jako komunikat JSON:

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

Klient przekazuje token postępu w metadanych żądania inicjującego.
Zamiast ręcznie tworzyć tokeny, korzystaj z funkcji zwrotnych postępu SDK.
Postęp nie jest kanałem poza pasmem: należy do aktywnego żądania.
Do diagnostyki używaj stderr w przypadku stdio albo uporządkowanej obserwowalności, takiej jak
OpenTelemetry, a nie przestarzałej funkcji protokołu Logging.

## Implementowanie powiadomień w MCP

Aby zaimplementować powiadomienia w MCP, musisz skonfigurować obsługę aktualizacji w czasie rzeczywistym zarówno po stronie serwera, jak i klienta. Dzięki temu aplikacja może natychmiast informować użytkowników o postępach podczas długotrwałych operacji.

### Strona serwera: wysyłanie powiadomień

Zacznijmy od strony serwera. W MCP definiujesz narzędzia, które mogą wysyłać powiadomienia podczas przetwarzania żądań. Serwer używa obiektu kontekstu (zwykle `ctx`) do wysyłania komunikatów do klienta.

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

Narzędzie `process_files` raportuje postępy podczas przetwarzania plików.
`ctx.report_progress(...)` wysyła `notifications/progress`; nie korzysta z
przestarzałej funkcji zwrotnej rejestrowania.

Pozostaw włączone strumieniowanie odpowiedzi HTTP, aby umożliwić raportowanie postępów, i przekaż
`progress_callback` podczas wywoływania narzędzia. Serwer dołączony do repozytorium działa następująco:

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

W tym przykładzie .NET narzędzie `ProcessFiles` ma oznaczenie `[McpServerTool]` i wysyła klientowi trzy powiadomienia o postępach podczas przetwarzania każdego pliku. SDK automatycznie wstrzykuje `IProgress<ProgressNotificationValue>` parametr (nie pojawia się on w schemacie wejściowym narzędzia), a każde wywołanie `progress.Report(...)` wysyła klientowi komunikat `notifications/progress` .

Aby włączyć powiadomienia na serwerze MCP .NET, upewnij się, że korzystasz z transportu Streamable HTTP z pakietu `ModelContextProtocol.AspNetCore` :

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

### Strona klienta: odbieranie powiadomień

Klient musi zaimplementować procedurę obsługi komunikatów, która będzie przetwarzać i wyświetlać powiadomienia w miarę ich napływania.

#### Python

W [kliencie z ćwiczenia](#exercise-consume-request-scoped-progress),
`show_progress` obsługuje postęp wywołania. Jawne wykrywanie za pośrednictwem protokołu instaluje
możliwości serwera przed `call_tool`; SDK kojarzy aktualizacje z
żądaniem inicjującym.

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

W tym przykładzie .NET klient przekazuje procedurę obsługi `IProgress<ProgressNotificationValue>`
do `CallToolAsync`. SDK dołącza token postępu do żądania
i kieruje pasujące komunikaty `notifications/progress` do tej procedury obsługi.
Planowanie wywołań zwrotnych może wpływać na to, kiedy pojawią się dane wyjściowe. W przypadku innych typów powiadomień
możesz zarejestrować procedurę obsługi za pomocą `client.RegisterNotificationHandler(...)`.

W przypadku Streamable HTTP pozostaw włączone strumieniowanie odpowiedzi i przekaż funkcję zwrotną postępu
w żądaniu. Stdio również obsługuje powiadomienia.

## Powiadomienia o postępach i scenariusze

W tej sekcji wyjaśniono pojęcie powiadomień o postępach w MCP, ich znaczenie oraz sposób ich implementacji za pomocą Streamable HTTP. Znajdziesz tu również praktyczne zadanie, które pomoże utrwalić zdobytą wiedzę.

Powiadomienia o postępach to komunikaty wysyłane w czasie rzeczywistym z serwera do klienta podczas długotrwałych operacji. Zamiast czekać na zakończenie całego procesu, serwer na bieżąco informuje klienta o aktualnym stanie. Zwiększa to przejrzystość i wygodę użytkowania oraz ułatwia debugowanie.

**Przykład:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Jak implementować powiadomienia o postępach

Oto jak możesz zaimplementować powiadomienia o postępach w MCP:

- **Po stronie serwera:** Użyj `ctx.report_progress(progress, total, message)` podczas przetwarzania każdego elementu, zanim zostanie zwrócony wynik końcowy.
  Każdy element jest przetwarzany przed zwróceniem wyniku końcowego.
- **Po stronie klienta:** Zaimplementuj procedurę obsługi komunikatów, która będzie nasłuchiwać powiadomień i wyświetlać je w miarę ich napływania. Procedura ta odróżnia powiadomienia od wyniku końcowego.

Ćwiczenie [zawiera](#exercise-consume-request-scoped-progress) kompletnego klienta w Pythonie i odsyła do jego serwera.
Klient w Pythonie i odnośnik do jego serwera.

## Zagadnienia bezpieczeństwa

Bezpieczeństwo powinno być najwyższym priorytetem przy implementacji każdego serwera, zwłaszcza gdy używa on transportów opartych na HTTP, takich jak Streamable HTTP w MCP.

Podczas implementowania serwerów MCP z transportami opartymi na HTTP bezpieczeństwo staje się sprawą kluczową i wymaga zwrócenia szczególnej uwagi na wiele wektorów ataku oraz mechanizmów ochrony.

### Omówienie

Bezpieczeństwo ma kluczowe znaczenie, gdy serwery MCP są udostępniane przez HTTP. Streamable HTTP wprowadza nowe obszary ataku i wymaga starannej konfiguracji.

Oto kilka kluczowych kwestii związanych z bezpieczeństwem:

- **Walidacja Host i Origin**: Zweryfikuj host HTTP oraz każdy nagłówek `Origin`
  wymagany przez transport, aby pomóc chronić przed atakami typu DNS rebinding.
  Kontrola Origin nie jest uwierzytelnianiem; klienci niebędący przeglądarkami mogą pominąć ten nagłówek.
- **Powiązanie z interfejsem loopback**: Na potrzeby lokalnego programowania powiąż serwer z adresem loopback,
  takim jak `127.0.0.1` a nie z interfejsem publicznym.
- **Uwierzytelnianie**: Zaimplementuj uwierzytelnianie (np. za pomocą kluczy API lub OAuth) w środowiskach produkcyjnych.
- **CORS**: Skonfiguruj mechanizm Cross-Origin Resource Sharing (CORS) tak, aby ograniczyć dostęp.
- **HTTPS**: W środowisku produkcyjnym używaj HTTPS, aby szyfrować ruch.

### Najlepsze praktyki

Oto również kilka dobrych praktyk, których należy przestrzegać podczas zabezpieczania serwera MCP obsługującego przesyłanie strumieniowe:

- Nigdy nie ufaj przychodzącym żądaniom bez ich walidacji.
- Monitoruj dostęp i błędy, nie zapisując poświadczeń ani poufnych danych wejściowych.
- Regularnie aktualizuj zależności, aby instalować poprawki usuwające luki w zabezpieczeniach.

### Wyzwania

Podczas zabezpieczania serwerów MCP obsługujących przesyłanie strumieniowe napotkasz kilka wyzwań:

- Znalezienie równowagi między bezpieczeństwem a łatwością programowania
- Zapewnienie zgodności z różnymi środowiskami klienckimi

## Migracja z SSE do Streamable HTTP

W przypadku aplikacji korzystających ze starszego transportu HTTP+SSE należy przejść na Streamable
HTTP. Zdarzenia wysyłane przez serwer (SSE) pozostają formatem odpowiedzi w ramach Streamable HTTP.

### Dlaczego warto przejść na nową wersję?

W przypadku zdalnych serwerów MCP używaj nowoczesnego transportu Streamable HTTP. SSE nadal może kodować
postęp w odpowiedzi POST; nie jest to powód, by zachowywać przestarzały
samodzielny transport HTTP+SSE ani sesję protokołu.

### Kroki migracji

Oto jak przeprowadzić migrację z HTTP+SSE do Streamable HTTP:

- **Zaktualizuj serwer** do bezstanowej aplikacji HTTP przedstawionej w dołączonym rozwiązaniu.
- **Przypnij wersję klienta** do `2026-07-28` i jawnie wykrywaj rzeczywiste możliwości.
- **Dodaj funkcję zwrotną obsługującą postęp** do każdego długotrwałego wywołania narzędzia.
- **Przetestuj kontrakt komunikacji**: metadane żądania, nagłówki routingu, kompletne wyniki,
  błędy nieobsługiwanej wersji oraz kontrole nagłówków Host i/Origin.

### Zachowanie zgodności

Te przykłady odrzucają negocjację ze starszymi wersjami zamiast po cichu przechodzić na starszy wariant.
Przeprowadź migrację klientów i serwerów jednocześnie. Jeśli potrzebujesz osobnego punktu końcowego zapewniającego zgodność
w środowisku produkcyjnym, odizoluj go i udokumentuj jego wycofanie; nie jest on częścią
przykładów zgodnych z aktualną specyfikacją.

### Wyzwania

Podczas migracji pamiętaj o rozwiązaniu następujących problemów:

- Zaktualizowanie wszystkich klientów
- Obsłużenie różnic w dostarczaniu powiadomień

### Zadanie: zbuduj własną aplikację MCP ze strumieniowaniem

**Scenariusz:**
Zbuduj serwer MCP i klienta, w których serwer przetwarza listę elementów, (np. plików lub dokumentów,) i wysyła powiadomienie o każdym przetworzonym elemencie. Klient powinien wyświetlać każde powiadomienie zaraz po jego otrzymaniu.

**Kroki:**

1. Zaimplementuj narzędzie serwera, które przetwarza listę i wysyła powiadomienia dotyczące każdego elementu.
2. Zaimplementuj klienta z funkcją zwrotną obsługującą postęp dla każdego wywołania, aby wyświetlać aktualizacje.
3. Przetestuj implementację, uruchamiając serwer i klienta oraz obserwując powiadomienia.

[Rozwiązanie](./solution/README.md)

## Podsumowanie

Streamable HTTP wysyła kompletne, samodzielne żądania i może zwracać powiadomienia o postępie
podczas przetwarzania żądania. Przykłady lokalnej komunikacji zwrotnej wymagają
dodatkowych zabezpieczeń przed wdrożeniem zdalnym.

## Sprawdź swoją wiedzę

Gdzie docierają powiadomienia o postępie przypisane do żądania? W strumieniu odpowiedzi
dla żądania, które je wygenerowało, przed jego końcową odpowiedzią.

## Dalsza lektura i kolejne kroki

Aby kontynuować naukę o strumieniowaniu MCP i poszerzać swoją wiedzę, w tej sekcji znajdziesz dodatkowe zasoby oraz sugerowane kolejne kroki, które pomogą Ci tworzyć bardziej zaawansowane aplikacje.

### Dalsza lektura

- [Microsoft: Odczytywanie strumieni odpowiedzi HTTP w .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Zdarzenia wysyłane przez serwer (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS w ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: żądania strumieniowe](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Co dalej?

- Wypróbuj tworzenie bardziej zaawansowanych narzędzi MCP wykorzystujących strumieniowanie do analityki w czasie rzeczywistym, czatu lub wspólnej edycji.
- Poznaj możliwości integracji strumieniowania MCP z frameworkami frontendowymi (takimi jak React, Vue itp.) w celu wyświetlania aktualizacji interfejsu na żywo.
- Dalej: [Debugowanie za pomocą MCP Inspector](../13-mcp-inspector/README.md).
- Opcjonalnie: [Użyj Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->