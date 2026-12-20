# Streamable HTTP са Model Context Protocol-ом (MCP)

Ова лекција прати [MCP спецификацију 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ниво:** Почетни. **Процењено време:** 45–90 минута, без времена за подешавање.
**Предуслов:** [stdio транспорт](../05-stdio-server/README.md) и
основно познавање HTTP-а.

**Путовање:** [Претходно: stdio транспорт](../05-stdio-server/README.md) |
[Следеће: MCP Inspector](../13-mcp-inspector/README.md).

Ова лекција представља стримовање помоћу Streamable HTTP-а. Локални примери користе
HTTP на loopback адреси; за удаљено постављање потребни су HTTPS и одговарајућа ауторизација
и мрежне контроле. Истражићете транспорте, обавештења о напретку и
прелазак са старијег HTTP+SSE транспорта.

## Шта ћете научити

- Изабрати између stdio и Streamable HTTP-а за постављање.
- Објаснити обавештења о напретку везана за захтев.
- Покренути локални HTTP пример и препознати контроле потребне за удаљено постављање.

> [!NOTE]
> Решења у репозиторијуму циљају **MCP спецификацију `2026-07-28`**.
> Тренутни захтеви преко Streamable HTTP-а су самостални
> POST захтеве са `MCP-Protocol-Version` и `Mcp-Method` заглављима, уз
> `Mcp-Name` када је потребно. Погледајте
> [Шта је промењено у MCP-у: спецификација од 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> пре употребе ових примера у новој имплементацији.

## Транспортни механизми и стримовање у MCP-у

Овај одељак истражује различите транспортне механизме доступне у MCP-у и њихову улогу у омогућавању стримовања за комуникацију у реалном времену између клијената и сервера.

### Шта је транспортни механизам?

Транспортни механизам одређује начин размене података између клијента и сервера. MCP подржава више врста транспорта за различита окружења и потребе:

- **stdio**: Стандардни улаз/и излаз, погодни за локалне алате и алате засноване на CLI-ју. Једноставни су, али нису погодни за веб или облак.
- **HTTP+SSE**: Застарели удаљени транспорт, застарео у MCP-у `2025-03-26`
    и замењен са Streamable HTTP. Не користите га у новим имплементацијама.
- **Streamable HTTP**: Савремени транспорт за стримовање заснован на HTTP-у, који подржава обавештења и омогућава бољу скалабилност. Препоручује се за већину продукционих сценарија и сценарија у облаку.

### Табела поређења

Погледајте табелу у наставку да бисте разумели разлике између ових транспортних механизама:

| Транспорт | Статус | Обавештења | Типична употреба |
|---|---|---|---|
| stdio | Тренутни | Да | Локални подпроцеси |
| HTTP+SSE | Застарео | Да | Застареле удаљене имплементације |
| Streamable HTTP | Тренутни | Да | Удаљени и сервери у облаку |

> **Савет:** Избор одговарајућег транспорта утиче на перформансе, скалабилност и корисничко искуство. **Streamable HTTP** се препоручује за савремене, скалабилне апликације спремне за облак.

Стандардни транспорти су stdio и Streamable HTTP. HTTP+SSE се појављује само у
старијим примерима.

## Стримовање: концепти и мотивација

Разумевање основних концепата и мотивације за стримовање неопходно је за имплементацију ефикасних система за комуникацију у реалном времену.

**Стримовање** је техника мрежног програмирања која омогућава слање и примање података у малим деловима којима се лако управља, или као низ догађаја, уместо чекања да цео одговор буде спреман. Посебно је корисно за:

- Велике датотеке или скупове података.
- Ажурирања у реалном времену (нпр. ћаскање, траке напретка).
- Дуготрајна израчунавања током којих желите да обавештавате корисника.

Ево шта треба да знате о стримовању на високом нивоу:

- Подаци се испоручују постепено, а не одједном.
- Клијент може да обрађује податке док пристижу.
- Смањује перципирано кашњење и побољшава корисничко искуство.

### Зашто користити стримовање?

Ево разлога за коришћење стримовања:

- Корисници одмах добијају повратне информације, а не тек на крају
- Омогућава апликације у реалном времену и прилагодљиве корисничке интерфејсе
- Ефикасније коришћење мрежних и рачунарских ресурса

### Пример: тренутно MCP и опште HTTP стримовање

Python пример користи тренутни MCP. Кратко поређење са Java WebFlux-ом
у наставку приказује општи HTTP, **а не MCP имплементацију**: његова GET крајња тачка
не имплементира откривање, алате нити метаподатке захтева. За потпуне тренутне
Java MCP имплементације користите [водич за сервер и клијент](solution/java/README.md),
који пријављује напредак током `calculate` позива алата.

#### Python

**Сервер (Python, уз званичну MCP HTTP апликацију):**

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

**Клијент (Python, уз званични MCP клијент):**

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

Сервер шаље три обавештења о напретку пре него што врати један потпун
резултат алата. SDK управља POST током одговора и повезује обавештења о напретку
са повратним позивом тог позива. Није потребна зависност од `requests` или FastAPI-ја.

#### Java

**Сервер (Java, уз Spring Boot и Server-Sent Events):**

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

**Клијент (Java, уз Spring WebFlux WebClient):**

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

**Напомене о Java имплементацији:**

- Користи реактивни стек Spring Boot-а са `Flux` за стримовање
- `ServerSentEvent` омогућава структурисано стримовање догађаја са типовима догађаја
- `WebClient` са `bodyToFlux()` омогућава реактивно преузимање тока
- `delayElements()` симулира време обраде између догађаја
- Догађаји могу имати типове (`info`, `result`) ради лакше обраде на клијенту

### Поређење: класично стримовање и MCP стримовање

Разлике између класичног начина стримовања и начина на који оно функционише у MCP-у могу се приказати овако:

| Функција                | Класично HTTP стримовање         | MCP стримовање (Обавештења)      |
|------------------------|-------------------------------|-------------------------------------|
| Главни одговор          | У деловима                       | Један, на крају                      |
| Ажурирања напретка       | Шаљу се као делови података           | Шаљу се као обавештења               |
| Захтеви за клијента    | Мора да обрађује ток           | Повратни позив напретка у SDK-у за сваки позив      |
| Случај употребе               | Велике датотеке, токови AI токена | Напредак везан за захтев             |

### Препоруке

Изаберите између опште HTTP крајње тачке, као што је Java `/calculate`
поређење, и MCP-а на основу уговора са клијентом. Општа крајња тачка може бити погодна за
једноставне токове података; обавештења о напретку у MCP-у помажу у приказивању статуса
дуготрајних позива алата, уз одвајање коначног резултата.

## Стримовање у MCP-у

У MCP-у, коначни одговор алата остаје потпун JSON-RPC резултат.
Док је захтев у току, његов ток одговора може да преноси
`notifications/progress` поруке повезане са токеном напретка тог захтева.

### Како функционише

Главни резултат се и даље шаље као један одговор. Међутим, током обраде могу да се шаљу обавештења као засебне поруке и тако ажурирају клијента у реалном времену. Клијент мора бити у стању да обради и прикаже ова обавештења.

### Вежба: примање напретка везаног за захтев

Покрените [локални Python сервер](./solution/python/README.md). Овај клијент
користи приложени `process_files` алат уместо да претпостави да спољна
хостована услуга подржава тренутну спецификацију. Подаци не напуштају loopback адресу.

Када је CPython 3.13.17 и виртуелно окружење активирано, инсталирајте SDK:

```sh
python -m pip install "mcp==2.3.0"
```

Сачувајте ово као `progress_client.py` и покрените `python progress_client.py`:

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

Очекујте три прогресивна ажурирања напретка, а затим потпун резултат датотеке.
Скрипта проверава `is_error` јер позив алата може да не успе чак и када HTTP успе.
Напредак припада овом POST одговору; није потребна трајна протоколска сесија,
самостални GET ток нити идентификатор сесије.

## Шта је обавештење?

Рекли смо „обавештење“ — шта то значи у контексту MCP-а?

Обавештење је JSON-RPC порука која нема `id` и не
добија одговор. MCP користи обавештења за напредак, отказивање и
друге једносмерне догађаје.

MCP `2026-07-28` нема руковање за почетну иницијализацију нити
`notifications/initialized`. SDK независно шаље метаподатке захтева
за сваку операцију.

Обавештење изгледа овако као JSON порука:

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

Клијент задаје токен напретка у метаподацима почетног захтева.
Користите повратне позиве за напредак у SDK-у уместо да ручно правите токене.
Напредак није канал ван опсега: он припада активном захтеву.
За дијагностику користите stderr са stdio транспортом или структурисану опсервабилност као што је
OpenTelemetry, а не застарелу функцију евидентирања протокола.

## Имплементација обавештења у MCP-у

Да бисте имплементирали обавештења у MCP-у, потребно је да подесите и серверску и клијентску страну тако да обрађују ажурирања у реалном времену. Тако апликација може да пружи корисницима тренутне повратне информације током дуготрајних операција.

### Серверска страна: слање обавештења

Почнимо од серверске стране. У MCP-у дефинишете алате који могу да шаљу обавештења током обраде захтева. Сервер користи објекат контекста (обично `ctx`) за слање порука клијенту.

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

Алат `process_files` пријављује напредак током обраде датотека.
`ctx.report_progress(...)` шаље `notifications/progress`; не користи
застарели повратни позив за евидентирање.

Оставите стримовање HTTP одговора укљученим да би напредак функционисао и проследите
`progress_callback` приликом позивања алата. Приложени сервер се покреће овако:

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

У овом .NET примеру, алат `ProcessFiles` је означен атрибутом `[McpServerTool]` и шаље три обавештења о напретку клијенту док обрађује сваку датотеку. SDK аутоматски убацује параметар `IProgress<ProgressNotificationValue>` у параметре (он се не појављује у шеми улаза алата), а сваки `progress.Report(...)` позив шаље клијенту поруку `notifications/progress` .

Да бисте омогућили обавештења у свом .NET MCP серверу, проверите да ли користите Streamable HTTP транспорт из пакета `ModelContextProtocol.AspNetCore` :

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

### Клијентска страна: примање обавештења

Клијент мора да имплементира обрађивач порука који обрађује и приказује обавештења чим пристигну.

#### Python

У [клијенту за вежбу](#exercise-consume-request-scoped-progress),
`show_progress` обрађује напредак позива. Изричито откривање путем протокола поставља могућности сервера пре
; SDK повезује ажурирања са `call_tool`почетним захтевом.
Клијентска страна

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

У овом .NET примеру, клијент прослеђује обрађивач `IProgress<ProgressNotificationValue>`
за `CallToolAsync`. SDK придружује токен напретка захтеву
и усмерава одговарајуће поруке `notifications/progress` том обрађивачу.
Распоређивање повратних позива може утицати на то када се излаз прикаже. За друге врсте обавештења
можете да региструјете обрађивач помоћу `client.RegisterNotificationHandler(...)`.

За Streamable HTTP оставите стримовање одговора укљученим и обезбедите повратни позив за напредак
у захтеву. stdio такође подржава обавештења.

## Обавештења о напретку и сценарији

Овај одељак објашњава концепт обавештења о напретку у MCP-у, зашто су важна и како да их имплементирате помоћу Streamable HTTP-а. Пронаћи ћете и практичан задатак који ће учврстити ваше разумевање.

Обавештења о напретку су поруке у реалном времену које сервер шаље клијенту током дуготрајних операција. Уместо да чека да се цео процес заврши, сервер обавештава клијента о тренутном статусу. То повећава транспарентност и побољшава корисничко искуство, а олакшава и отклањање грешака.

**Пример:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Како имплементирати обавештења о напретку

Ево како можете да имплементирате обавештења о напретку у MCP-у:

- **На серверу:** Користите `ctx.report_progress(progress, total, message)` док се
  свака ставка обрађује, пре враћања коначног резултата.
- **На клијенту:** Имплементирајте обрађивач порука који ослушкује обавештења и приказује их чим пристигну. Тај обрађивач разликује обавештења од коначног резултата.

Вежба [обухвата](#exercise-consume-request-scoped-progress) потпуног
Python клијента и везу до његовог сервера.

## Безбедносна разматрања

Безбедност треба да буде главни приоритет при имплементацији било ког сервера, нарочито када се користе транспорти засновани на HTTP-у као што је Streamable HTTP у MCP-у.

При имплементацији MCP сервера са транспортима заснованим на HTTP-у, безбедност постаје приоритетно питање које захтева пажљиво разматрање више вектора напада и механизама заштите.

### Преглед

Безбедност је кључна када су MCP сервери изложени преко HTTP-а. Streamable HTTP отвара нове површине за напад и захтева пажљиву конфигурацију.

Ево неколико кључних безбедносних разматрања:

- **Валидација Host-а и Origin-а**: Проверите HTTP Host и свако заглавље `Origin`
  према захтевима транспорта како бисте помогли у одбрани од DNS rebinding напада.
  Провере Origin-а нису аутентификација; клијенти који нису прегледачи могу да изоставе заглавље.
- **Везивање за loopback адресу**: За локални развој, вежите сервер за loopback адресу
  као што је `127.0.0.1` уместо за јавни интерфејс.
- **Аутентификација**: Имплементирајте аутентификацију (нпр. API кључеви, OAuth) за продукциона постављања.
- **CORS**: Подесите дељење ресурса између различитих извора (CORS) правила за ограничавање приступа.
- **HTTPS**: У продукцији користите HTTPS за шифровање саобраћаја.

### Најбоље праксе

Поред тога, ево неколико најбољих пракси које треба пратити при обезбеђивању вашег MCP сервера за стримовање:

- Никада не верујте долазним захтевима без провере.
- Пратите приступ и грешке без евидентирања акредитива или осетљивих улазних података.
- Редовно ажурирајте зависности како бисте отклонили безбедносне рањивости.

### Изазови

При имплементацији безбедности у MCP серверима за стримовање суочићете се са неколико изазова:

- Усклађивање безбедности са лакоћом развоја
- Обезбеђивање компатибилности са различитим клијентским окружењима

## Прелазак са SSE-а на Streamable HTTP

За апликације које користе застарели HTTP+SSE транспорт, пређите на Streamable
HTTP. Догађаји послати са сервера (SSE) остају формат одговора у оквиру Streamable HTTP-а.

### Зашто прећи на ново?

Користите савремени Streamable HTTP за удаљене MCP сервере. SSE и даље може да кодира
напредак у одговору на POST захтев; то није разлог да задржите застарели
самостални HTTP+SSE транспорт или протоколску сесију.

### Кораци миграције

Ево како да пређете са HTTP+SSE на Streamable HTTP:

- **Ажурирајте сервер** на бездржавну HTTP апликацију приказану у решењу које је смештено у репозиторијуму.
- **Фиксирајте верзију клијента** на `2026-07-28` и експлицитно откријте стварне могућности.
- **Додајте повратни позив за напредак** сваком дуготрајном позиву алата.
- **Тестирајте уговор протокола на нивоу преноса**: метаподатке захтева, заглавља за усмеравање, потпуне резултате,
  грешке због неподржане верзије и провере заглавља Host/Origin.

### Одржавање компатибилности

Ови примери одбијају застарело преговарање уместо да неприметно пређу на старију верзију.
Мигрирајте клијенте и сервере заједно. Ако је потребна засебна продукциона крајња тачка за компатибилност,
изолујте је и документујте њено повлачење; она није део
ових примера у складу са тренутном спецификацијом.

### Изазови

Током миграције обавезно решите следеће изазове:

- Обезбеђивање ажурирања свих клијената
- Решавање разлика у испоруци обавештења

### Задатак: Направите сопствену MCP апликацију са стримингом

**Сценарио:**
Направите MCP сервер и клијент у којима сервер обрађује листу ставки (нпр. датотека или докумената) и шаље обавештење за сваку обрађену ставку. Клијент треба да прикаже свако обавештење чим стигне.

**Кораци:**

1. Примените алатку сервера која обрађује листу и шаље обавештења за сваку ставку.
2. Примените клијент са повратним позивом за напредак за сваки позив како би приказивао ажурирања.
3. Тестирајте имплементацију покретањем сервера и клијента и пратите обавештења.

[Решење](./solution/README.md)

## Резиме

Streamable HTTP шаље самосталне захтеве и може да враћа обавештења о напретку
док је захтев у току. Примерима са локалном повратном петљом потребне су
додатне мере безбедности пре примене на удаљеним системима.

## Проверите своје разумевање

Где стижу обавештења о напретку везана за захтев? У току одговора
на захтев који их је произвео, пре његовог коначног одговора.

## Додатна литература и следећи кораци

Да бисте наставили да истражујете MCP стриминг и проширили своје знање, овај одељак нуди додатне ресурсе и предлоге за следеће кораке у изради напреднијих апликација.

### Додатна литература

- [Microsoft: Читање токова HTTP одговора у .NET-у](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Догађаји послати са сервера (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS у ASP.NET Core-у](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Стриминг захтеви](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Шта даље?

- Испробајте израду напреднијих MCP алата који користе стриминг за аналитику у реалном времену, ћаскање или заједничко уређивање.
- Истражите интеграцију MCP стриминга са фронтенд оквирима (React, Vue итд.) за ажурирања корисничког интерфејса уживо.
- Следеће: [Отклањање грешака помоћу MCP Inspector-а](../13-mcp-inspector/README.md).
- Опционо: [Користите Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->