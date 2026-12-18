# HTTP ដែលអាចស្ទ្រីមបានជាមួយ Model Context Protocol (MCP)

មេរៀននេះផ្អែកលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**កម្រិត:** អ្នកចាប់ផ្តើម។ **ការប៉ាន់ប្រមាណពេលវេលារៀបចំ:** 45–90 នាទី ដោយមិនរាប់បញ្ចូលការដំឡើង។
**តម្រូវការជាមុន:** [ការដឹកជញ្ជូន stdio](../05-stdio-server/README.md) និង
ការស្គាល់ HTTP ជាមូលដ្ឋាន។

**លំដាប់មេរៀន:** [មុន៖ ការដឹកជញ្ជូន stdio](../05-stdio-server/README.md) |
[បន្ទាប់៖ MCP Inspector](../13-mcp-inspector/README.md).

មេរៀននេះណែនាំអំពីការស្ទ្រីមដោយប្រើ Streamable HTTP។ ឧទាហរណ៍ក្នុងម៉ាស៊ីនមូលដ្ឋានប្រើ
HTTP លើ loopback; ការដាក់ឱ្យប្រើពីចម្ងាយត្រូវការ HTTPS និងការអនុញ្ញាតសមស្រប
និងការគ្រប់គ្រងបណ្តាញ។ អ្នកនឹងស្វែងយល់អំពីការដឹកជញ្ជូន ការជូនដំណឹងអំពីវឌ្ឍនភាព និង
ការផ្ទេរពី HTTP+SSE ជំនាន់ចាស់។

## អ្វីដែលអ្នកនឹងរៀន

- ជ្រើសរើសរវាង stdio និង Streamable HTTP សម្រាប់ការដាក់ឱ្យប្រើ។
- ពន្យល់អំពីការជូនដំណឹងវឌ្ឍនភាពតាមវិសាលភាពសំណើ។
- ដំណើរការឧទាហរណ៍ HTTP ក្នុងម៉ាស៊ីនមូលដ្ឋាន និងកំណត់អត្តសញ្ញាណវិធានការត្រួតពិនិត្យដែលត្រូវការសម្រាប់ការដាក់ឱ្យប្រើពីចម្ងាយ។

> [!NOTE]
> ដំណោះស្រាយដែលបានបញ្ចូលក្នុងឃ្លាំងកូដនេះផ្អែកលើ **លក្ខណៈបច្ចេកទេស MCP `2026-07-28`**.
> សំណើ Streamable HTTP បច្ចុប្បន្នមានព័ត៌មានគ្រប់គ្រាន់ដោយខ្លួនឯង
> សំណើ POST ជាមួយ `MCP-Protocol-Version` និង `Mcp-Method` បឋមកថា ព្រមទាំង
> `Mcp-Name` នៅកន្លែងដែលត្រូវការ។ សូមមើល
> [អ្វីដែលបានផ្លាស់ប្តូរក្នុង MCP៖ លក្ខណៈបច្ចេកទេស 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> មុនពេលប្រើឧទាហរណ៍ទាំងនេះក្នុងការអនុវត្តថ្មី។

## យន្តការដឹកជញ្ជូន និងការស្ទ្រីមក្នុង MCP

ផ្នែកនេះស្វែងយល់អំពីយន្តការដឹកជញ្ជូនផ្សេងៗដែលមានក្នុង MCP និងតួនាទីរបស់វាក្នុងការបើកសមត្ថភាពស្ទ្រីម សម្រាប់ការទំនាក់ទំនងពេលវេលាជាក់ស្តែងរវាងម៉ាស៊ីនភ្ញៀវនិងម៉ាស៊ីនបម្រើ។

### តើយន្តការដឹកជញ្ជូនជាអ្វី?

យន្តការដឹកជញ្ជូនកំណត់ពីរបៀបផ្លាស់ប្តូរទិន្នន័យរវាងម៉ាស៊ីនភ្ញៀវនិងម៉ាស៊ីនបម្រើ។ MCP គាំទ្រប្រភេទដឹកជញ្ជូនច្រើន ដើម្បីសមស្របនឹងបរិស្ថាននិងតម្រូវការផ្សេងៗ៖

- **stdio**: ការបញ្ចូលស្តង់ដារ/និងលទ្ធផលស្តង់ដារ សមស្របសម្រាប់ឧបករណ៍ក្នុងម៉ាស៊ីនមូលដ្ឋាន និងផ្អែកលើ CLI។ សាមញ្ញ ប៉ុន្តែមិនសមស្របសម្រាប់គេហទំព័រ ឬក្លោដទេ។
- **HTTP+SSE**: ការដឹកជញ្ជូនពីចម្ងាយជំនាន់ចាស់ ដែលត្រូវបានលែងណែនាំក្នុង MCP `2025-03-26`
    ហើយត្រូវបានជំនួសដោយ Streamable HTTP។ កុំប្រើវាសម្រាប់ការអនុវត្តថ្មី។
- **Streamable HTTP**: ការដឹកជញ្ជូនស្ទ្រីមផ្អែកលើ HTTP ទំនើប ដែលគាំទ្រការជូនដំណឹង និងអាចពង្រីកបានល្អជាងមុន។ ណែនាំសម្រាប់សេណារីយ៉ូផលិតកម្មនិងក្លោដភាគច្រើន។

### តារាងប្រៀបធៀប

សូមមើលតារាងប្រៀបធៀបខាងក្រោម ដើម្បីយល់ពីភាពខុសគ្នារវាងយន្តការដឹកជញ្ជូនទាំងនេះ៖

| ការដឹកជញ្ជូន | ស្ថានភាព | ការជូនដំណឹង | ការប្រើប្រាស់ទូទៅ |
|---|---|---|---|
| stdio | បច្ចុប្បន្ន | បាទ/ចាស | ដំណើរការរងក្នុងម៉ាស៊ីនមូលដ្ឋាន |
| HTTP+SSE | លែងណែនាំ | បាទ/ចាស | ការអនុវត្តពីចម្ងាយជំនាន់ចាស់ |
| Streamable HTTP | បច្ចុប្បន្ន | បាទ/ចាស | ម៉ាស៊ីនបម្រើពីចម្ងាយនិងក្លោដ |

> **គន្លឹះ:** ការជ្រើសរើសការដឹកជញ្ជូនត្រឹមត្រូវមានឥទ្ធិពលលើដំណើរការ សមត្ថភាពពង្រីក និងបទពិសោធន៍អ្នកប្រើ។ **Streamable HTTP** ត្រូវបានណែនាំសម្រាប់កម្មវិធីទំនើប ដែលអាចពង្រីកបាន និងរួចរាល់សម្រាប់ក្លោដ។

ការដឹកជញ្ជូនស្តង់ដារគឺ stdio និង Streamable HTTP។ HTTP+SSE មាននៅក្នុង
ឧទាហរណ៍ចាស់ៗប៉ុណ្ណោះ។

## ការស្ទ្រីម៖ គោលគំនិត និងមូលហេតុ

ការយល់ដឹងអំពីគោលគំនិតមូលដ្ឋាន និងមូលហេតុនៅពីក្រោយការស្ទ្រីម គឺសំខាន់ណាស់សម្រាប់ការអនុវត្តប្រព័ន្ធទំនាក់ទំនងពេលវេលាជាក់ស្តែងប្រកបដោយប្រសិទ្ធភាព។

**ការស្ទ្រីម** គឺជាបច្ចេកទេសក្នុងការសរសេរកម្មវិធីបណ្តាញ ដែលអនុញ្ញាតឱ្យផ្ញើនិងទទួលទិន្នន័យជាបំណែកតូចៗដែលងាយគ្រប់គ្រង ឬជាលំដាប់នៃព្រឹត្តិការណ៍ ជាជាងរង់ចាំឱ្យការឆ្លើយតបទាំងមូលរួចរាល់។ វាមានប្រយោជន៍ជាពិសេសសម្រាប់៖

- ឯកសារ ឬសំណុំទិន្នន័យធំៗ។
- បច្ចុប្បន្នភាពពេលវេលាជាក់ស្តែង (ឧ. ការជជែក បារវឌ្ឍនភាព).
- ការគណនាដែលចំណាយពេលយូរ ដែលអ្នកចង់ជូនដំណឹងអំពីវឌ្ឍនភាពដល់អ្នកប្រើ។

នេះជាអ្វីដែលអ្នកត្រូវដឹងអំពីការស្ទ្រីមជាទូទៅ៖

- ទិន្នន័យត្រូវបានផ្តល់ជាបន្តបន្ទាប់ មិនមែនក្នុងពេលតែមួយទេ។
- ម៉ាស៊ីនភ្ញៀវអាចដំណើរការទិន្នន័យនៅពេលវាមកដល់។
- កាត់បន្ថយភាពយឺតយ៉ាវដែលអ្នកប្រើយល់ឃើញ និងធ្វើឱ្យបទពិសោធន៍អ្នកប្រើប្រសើរឡើង។

### ហេតុអ្វីប្រើការស្ទ្រីម?

មូលហេតុនៃការប្រើការស្ទ្រីមមានដូចខាងក្រោម៖

- អ្នកប្រើទទួលបានមតិត្រឡប់ភ្លាមៗ មិនមែនត្រឹមតែនៅចុងបញ្ចប់ទេ
- អាចបង្កើតកម្មវិធីពេលវេលាជាក់ស្តែង និងចំណុចប្រទាក់អ្នកប្រើដែលឆ្លើយតបរហ័ស
- ប្រើប្រាស់ធនធានបណ្តាញនិងគណនាបានមានប្រសិទ្ធភាពជាងមុន

### ឧទាហរណ៍៖ ការស្ទ្រីម HTTP ទូទៅ និង MCP បច្ចុប្បន្ន

ឧទាហរណ៍ Python ប្រើ MCP បច្ចុប្បន្ន។ ឧទាហរណ៍ប្រៀបធៀប Java WebFlux ខ្លី
ខាងក្រោមនេះជាការប្រើ HTTP ទូទៅ **មិនមែនជាការអនុវត្ត MCP ទេ**: ចំណុចបញ្ចប់ GET របស់វា
មិនអនុវត្តការស្វែងរក ក្បួនប្រើប្រាស់ ឬទិន្នន័យមេតាសំណើទេ។ សម្រាប់ការអនុវត្ត MCP Java បច្ចុប្បន្នពេញលេញ
សូមប្រើមគ្គុទ្ទេសក៍ [ម៉ាស៊ីនបម្រើ និងម៉ាស៊ីនភ្ញៀវ](solution/java/README.md),
ដែលរាយការណ៍វឌ្ឍនភាពក្នុងអំឡុងពេល `calculate` ហៅក្បួនប្រើប្រាស់។

#### Python

**ម៉ាស៊ីនបម្រើ (Python ដោយប្រើកម្មវិធី HTTP ផ្លូវការរបស់ MCP):**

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

**ម៉ាស៊ីនភ្ញៀវ (Python ដោយប្រើម៉ាស៊ីនភ្ញៀវ MCP ផ្លូវការ):**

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

ម៉ាស៊ីនបម្រើរាយការណ៍ការជូនដំណឹងវឌ្ឍនភាពចំនួនបី មុនពេលត្រឡប់លទ្ធផលឧបករណ៍ពេញលេញមួយ។
SDK គ្រប់គ្រងស្ទ្រីមនៃការឆ្លើយតប POST និងភ្ជាប់វឌ្ឍនភាពទៅនឹង callback នៃការហៅ។
មិនចាំបាច់មាន `requests` ឬការពឹងផ្អែកលើ FastAPI ទេ។

#### Java

**ម៉ាស៊ីនបម្រើ (Java ដោយប្រើ Spring Boot និង Server-Sent Events):**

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

**ម៉ាស៊ីនភ្ញៀវ (Java ដោយប្រើ Spring WebFlux WebClient):**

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

**កំណត់សម្គាល់អំពីការអនុវត្ត Java:**

- ប្រើបណ្ដុំបច្ចេកវិទ្យាប្រតិកម្មរបស់ Spring Boot ជាមួយ `Flux` សម្រាប់ការស្ទ្រីម
- `ServerSentEvent` ផ្តល់ការស្ទ្រីមព្រឹត្តិការណ៍ដែលមានរចនាសម្ព័ន្ធ ជាមួយប្រភេទព្រឹត្តិការណ៍
- `WebClient` ជាមួយ `bodyToFlux()` អនុញ្ញាតឱ្យប្រើប្រាស់ការស្ទ្រីមបែបប្រតិកម្ម
- `delayElements()` ក្លែងធ្វើរយៈពេលដំណើរការរវាងព្រឹត្តិការណ៍
- ព្រឹត្តិការណ៍អាចមានប្រភេទ (`info`, `result`) ដើម្បីឱ្យម៉ាស៊ីនភ្ញៀវគ្រប់គ្រងបានកាន់តែងាយស្រួល

### ការប្រៀបធៀប៖ ការស្ទ្រីមបែបបុរាណ និងការស្ទ្រីម MCP

ភាពខុសគ្នារវាងរបៀបដែលការស្ទ្រីមដំណើរការតាមបែប «បុរាណ» និងរបៀបដែលវាដំណើរការក្នុង MCP អាចបង្ហាញបានដូចខាងក្រោម៖

| លក្ខណៈ                | ការស្ទ្រីម HTTP បែបបុរាណ         | ការស្ទ្រីម MCP (ការជូនដំណឹង)      |
|------------------------|-------------------------------|-------------------------------------|
| ការឆ្លើយតបចម្បង          | ជាបំណែកៗ                       | តែមួយ នៅចុងបញ្ចប់                      |
| បច្ចុប្បន្នភាពវឌ្ឍនភាព       | ផ្ញើជាបំណែកទិន្នន័យ           | ផ្ញើជាការជូនដំណឹង               |
| តម្រូវការរបស់ម៉ាស៊ីនភ្ញៀវ    | ត្រូវដំណើរការស្ទ្រីម           | callback វឌ្ឍនភាព SDK តាមការហៅនីមួយៗ      |
| ករណីប្រើប្រាស់               | ឯកសារធំៗ ស្ទ្រីមតូខិន AI | វឌ្ឍនភាពតាមវិសាលភាពសំណើ             |

### អនុសាសន៍

ជ្រើសរើសរវាងចំណុចបញ្ចប់ HTTP ទូទៅ ដូចជាការប្រៀបធៀប Java `/calculate`
និង MCP ដោយផ្អែកលើកិច្ចសន្យារបស់ម៉ាស៊ីនភ្ញៀវ។ ចំណុចបញ្ចប់ទូទៅអាចសមស្រប
សម្រាប់ស្ទ្រីមទិន្នន័យសាមញ្ញ; ការជូនដំណឹងវឌ្ឍនភាព MCP ជួយរាយការណ៍ស្ថានភាពនៃ
ការហៅឧបករណ៍ដែលចំណាយពេលយូរ ខណៈដែលរក្សាលទ្ធផលចុងក្រោយដាច់ដោយឡែក។

## ការស្ទ្រីមក្នុង MCP

ក្នុង MCP ការឆ្លើយតបឧបករណ៍ចុងក្រោយនៅតែជាលទ្ធផល JSON-RPC ពេញលេញ។
ខណៈពេលសំណើកំពុងដំណើរការ ស្ទ្រីមឆ្លើយតបរបស់វាអាចផ្ទុក
`notifications/progress` សារដែលភ្ជាប់នឹងសញ្ញាសម្គាល់វឌ្ឍនភាពរបស់សំណើនោះ។

### របៀបដំណើរការ

លទ្ធផលចម្បងនៅតែត្រូវបានផ្ញើជាការឆ្លើយតបតែមួយ។ ប៉ុន្តែអាចផ្ញើការជូនដំណឹងជាសារដាច់ដោយឡែកក្នុងអំឡុងពេលដំណើរការ ដើម្បីធ្វើបច្ចុប្បន្នភាពដល់ម៉ាស៊ីនភ្ញៀវភ្លាមៗ។ ម៉ាស៊ីនភ្ញៀវត្រូវអាចគ្រប់គ្រង និងបង្ហាញការជូនដំណឹងទាំងនេះបាន។

### លំហាត់៖ ប្រើប្រាស់វឌ្ឍនភាពតាមវិសាលភាពសំណើ

ចាប់ផ្ដើម [ម៉ាស៊ីនបម្រើ Python ក្នុងម៉ាស៊ីនមូលដ្ឋាន](./solution/python/README.md)។ ម៉ាស៊ីនភ្ញៀវនេះ
ប្រើ `process_files` ឧបករណ៍ដែលបានបញ្ចូលជាមួយកូដ ជាជាងសន្មតថាសេវា
បង្ហោះពីខាងក្រៅគាំទ្រលក្ខណៈបច្ចេកទេសបច្ចុប្បន្ន។ គ្មានទិន្នន័យចាកចេញពី loopback ទេ។

នៅពេលបានបើកដំណើរការបរិស្ថាននិម្មិតជាមួយ CPython 3.13.17 សូមដំឡើង SDK៖

```sh
python -m pip install "mcp==2.3.0"
```

រក្សាទុកវាជា `progress_client.py` ហើយដំណើរការ `python progress_client.py`:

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

រំពឹងថានឹងទទួលបានបច្ចុប្បន្នភាពវឌ្ឍនភាពកើនឡើងបីដង ហើយបន្ទាប់មកទទួលបានលទ្ធផលឯកសារពេញលេញ។
ស្គ្រីបពិនិត្យ `is_error` ព្រោះឧបករណ៍អាចបរាជ័យ ទោះបី HTTP ដំណើរការជោគជ័យក៏ដោយ។
វឌ្ឍនភាពជាកម្មសិទ្ធិរបស់ការឆ្លើយតប POST នេះ; មិនត្រូវការ protocol session ជាប់លាប់
ស្ទ្រីម GET ដាច់ដោយឡែក ឬសញ្ញាសម្គាល់ session ទេ។

## តើការជូនដំណឹងជាអ្វី?

យើងបាននិយាយថា «ការជូនដំណឹង» តើវាមានន័យដូចម្តេចក្នុងបរិបទ MCP?

ការជូនដំណឹងគឺជាសារ JSON-RPC ដែលមិនមាន `id` ហើយមិន
ទទួលការឆ្លើយតប។ MCP ប្រើការជូនដំណឹងសម្រាប់វឌ្ឍនភាព ការលុបចោល និង
ព្រឹត្តិការណ៍ផ្លូវតែមួយផ្សេងទៀត។

MCP `2026-07-28` មិនមានការចាប់ដៃដើម្បីចាប់ផ្ដើម ឬ
`notifications/initialized`ទេ។ SDK ផ្ញើទិន្នន័យមេតាសំណើដោយឡែកៗ
ក្នុងប្រតិបត្តិការនីមួយៗ។

ការជូនដំណឹងមានរូបរាងដូចនេះ ជាសារ JSON៖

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

ម៉ាស៊ីនភ្ញៀវផ្ដល់សញ្ញាសម្គាល់វឌ្ឍនភាពក្នុងទិន្នន័យមេតានៃសំណើចាប់ផ្ដើម។
ប្រើ callback វឌ្ឍនភាពរបស់ SDK ជំនួសឱ្យការបង្កើតសញ្ញាសម្គាល់ដោយដៃ។
វឌ្ឍនភាពមិនមែនជាបណ្ដាញទំនាក់ទំនងក្រៅប្រព័ន្ធទេ៖ វាជាផ្នែកនៃសំណើដែលកំពុងដំណើរការ។
សម្រាប់ការធ្វើរោគវិនិច្ឆ័យ សូមប្រើ stderr ជាមួយ stdio ឬការសង្កេតប្រព័ន្ធដែលមានរចនាសម្ព័ន្ធ ដូចជា
OpenTelemetry មិនមែនមុខងារ Logging របស់ protocol ដែលលែងណែនាំនោះទេ។

## ការអនុវត្តការជូនដំណឹងក្នុង MCP

ដើម្បីអនុវត្តការជូនដំណឹងក្នុង MCP អ្នកត្រូវរៀបចំទាំងផ្នែកម៉ាស៊ីនបម្រើនិងម៉ាស៊ីនភ្ញៀវឱ្យគ្រប់គ្រងបច្ចុប្បន្នភាពពេលវេលាជាក់ស្តែង។ វាអនុញ្ញាតឱ្យកម្មវិធីរបស់អ្នកផ្ដល់មតិត្រឡប់ភ្លាមៗដល់អ្នកប្រើ ក្នុងអំឡុងប្រតិបត្តិការដែលចំណាយពេលយូរ។

### ផ្នែកម៉ាស៊ីនបម្រើ៖ ការផ្ញើការជូនដំណឹង

ចូរចាប់ផ្ដើមពីផ្នែកម៉ាស៊ីនបម្រើ។ ក្នុង MCP អ្នកកំណត់ឧបករណ៍ដែលអាចផ្ញើការជូនដំណឹងនៅពេលកំពុងដំណើរការសំណើ។ ម៉ាស៊ីនបម្រើប្រើវត្ថុ context (ជាទូទៅ `ctx`) ដើម្បីផ្ញើសារទៅម៉ាស៊ីនភ្ញៀវ។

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

ឧបករណ៍ `process_files` រាយការណ៍វឌ្ឍនភាពនៅពេលដំណើរការឯកសារ។
`ctx.report_progress(...)` ផ្ញើ `notifications/progress`; វាមិនប្រើ
callback កំណត់ហេតុដែលលែងណែនាំទៀតទេ។

បើកការស្ទ្រីមការឆ្លើយតប HTTP សម្រាប់វឌ្ឍនភាព ហើយផ្ដល់
`progress_callback` នៅពេលហៅឧបករណ៍។ ម៉ាស៊ីនបម្រើដែលបានបញ្ចូលជាមួយកូដដំណើរការដូចខាងក្រោម៖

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

ក្នុងឧទាហរណ៍ .NET នេះ ឧបករណ៍ `ProcessFiles` ត្រូវបានសម្គាល់ដោយគុណលក្ខណៈ `[McpServerTool]` ហើយផ្ញើការជូនដំណឹងវឌ្ឍនភាពចំនួនបីទៅម៉ាស៊ីនភ្ញៀវ នៅពេលដំណើរការឯកសារនីមួយៗ។ SDK បញ្ចូលប៉ារ៉ាម៉ែត្រ `IProgress<ProgressNotificationValue>` ដោយស្វ័យប្រវត្តិ (វាមិនបង្ហាញក្នុងស្គីម៉ាធាតុបញ្ចូលរបស់ឧបករណ៍ទេ)ហើយការហៅនីមួយៗ `progress.Report(...)` ផ្ញើសារ `notifications/progress` ទៅម៉ាស៊ីនភ្ញៀវ។

ដើម្បីបើកការជូនដំណឹងក្នុងម៉ាស៊ីនបម្រើ MCP .NET របស់អ្នក សូមប្រាកដថាអ្នកកំពុងប្រើការដឹកជញ្ជូន Streamable HTTP ពីកញ្ចប់ `ModelContextProtocol.AspNetCore` ៖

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

### ផ្នែកម៉ាស៊ីនភ្ញៀវ៖ ការទទួលការជូនដំណឹង

ម៉ាស៊ីនភ្ញៀវត្រូវអនុវត្តកម្មវិធីដោះស្រាយសារ ដើម្បីដំណើរការ និងបង្ហាញការជូនដំណឹងនៅពេលវាមកដល់។

#### Python

ក្នុង [ម៉ាស៊ីនភ្ញៀវលំហាត់](#exercise-consume-request-scoped-progress),
`show_progress` គ្រប់គ្រងវឌ្ឍនភាពនៃការហៅ។ ការស្វែងរកតាមខ្សែទំនាក់ទំនងយ៉ាងច្បាស់លាស់នឹងដំឡើងសមត្ថភាពរបស់ម៉ាស៊ីនបម្រើ
មុនពេល `call_tool`; SDK ភ្ជាប់បច្ចុប្បន្នភាពទៅនឹង
សំណើចាប់ផ្ដើម។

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

ក្នុងឧទាហរណ៍ .NET នេះ ម៉ាស៊ីនភ្ញៀវផ្ដល់ `IProgress<ProgressNotificationValue>`
កម្មវិធីដោះស្រាយទៅ `CallToolAsync`។ SDK ភ្ជាប់សញ្ញាសម្គាល់វឌ្ឍនភាពទៅនឹងសំណើ
ហើយបញ្ជូនសារ `notifications/progress` ដែលត្រូវគ្នាទៅកម្មវិធីដោះស្រាយនោះ។
ការកំណត់ពេល callback អាចប៉ះពាល់ដល់ពេលដែលលទ្ធផលបង្ហាញ។ សម្រាប់ប្រភេទការជូនដំណឹងផ្សេងទៀត
អ្នកអាចចុះឈ្មោះកម្មវិធីដោះស្រាយដោយប្រើ `client.RegisterNotificationHandler(...)`.

សម្រាប់ Streamable HTTP សូមបើកការស្ទ្រីមការឆ្លើយតប និងផ្ដល់ callback វឌ្ឍនភាព
នៅលើសំណើ។ stdio ក៏គាំទ្រការជូនដំណឹងដែរ។

## ការជូនដំណឹងវឌ្ឍនភាព និងសេណារីយ៉ូ

ផ្នែកនេះពន្យល់អំពីគោលគំនិតនៃការជូនដំណឹងវឌ្ឍនភាពក្នុង MCP មូលហេតុដែលវាសំខាន់ និងរបៀបអនុវត្តវាដោយប្រើ Streamable HTTP។ អ្នកក៏នឹងឃើញកិច្ចការអនុវត្ត ដើម្បីពង្រឹងការយល់ដឹងរបស់អ្នកផងដែរ។

ការជូនដំណឹងវឌ្ឍនភាពគឺជាសារពេលវេលាជាក់ស្តែងដែលផ្ញើពីម៉ាស៊ីនបម្រើទៅម៉ាស៊ីនភ្ញៀវក្នុងអំឡុងប្រតិបត្តិការដែលចំណាយពេលយូរ។ ជំនួសឱ្យការរង់ចាំរហូតដល់ដំណើរការទាំងមូលចប់ ម៉ាស៊ីនបម្រើធ្វើបច្ចុប្បន្នភាពដល់ម៉ាស៊ីនភ្ញៀវអំពីស្ថានភាពបច្ចុប្បន្ន។ វាជួយបង្កើនតម្លាភាព បទពិសោធន៍អ្នកប្រើ និងធ្វើឱ្យការបំបាត់កំហុសកាន់តែងាយស្រួល។

**ឧទាហរណ៍:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### របៀបអនុវត្តការជូនដំណឹងវឌ្ឍនភាព

នេះជារបៀបដែលអ្នកអាចអនុវត្តការជូនដំណឹងវឌ្ឍនភាពក្នុង MCP៖

- **នៅលើម៉ាស៊ីនបម្រើ:** ប្រើ `ctx.report_progress(progress, total, message)` នៅពេល
  ដំណើរការធាតុនីមួយៗ មុនពេលត្រឡប់លទ្ធផលចុងក្រោយ។
- **នៅលើម៉ាស៊ីនភ្ញៀវ:** អនុវត្តកម្មវិធីដោះស្រាយសារ ដែលស្ដាប់និងបង្ហាញការជូនដំណឹងនៅពេលវាមកដល់។ កម្មវិធីដោះស្រាយនេះបែងចែកការជូនដំណឹងចេញពីលទ្ធផលចុងក្រោយ។

លំហាត់ [លំហាត់](#exercise-consume-request-scoped-progress) រួមបញ្ចូល
ម៉ាស៊ីនភ្ញៀវ Python ពេញលេញ និងតំណភ្ជាប់ទៅម៉ាស៊ីនបម្រើរបស់វា។

## ការពិចារណាអំពីសុវត្ថិភាព

សុវត្ថិភាពគួរតែជាអាទិភាពកំពូលនៅពេលអនុវត្តម៉ាស៊ីនបម្រើណាមួយ ជាពិសេសនៅពេលប្រើការដឹកជញ្ជូនផ្អែកលើ HTTP ដូចជា Streamable HTTP ក្នុង MCP។

នៅពេលអនុវត្តម៉ាស៊ីនបម្រើ MCP ជាមួយការដឹកជញ្ជូនផ្អែកលើ HTTP សុវត្ថិភាពក្លាយជាកង្វល់សំខាន់បំផុត ដែលត្រូវយកចិត្តទុកដាក់លើចំណុចវាយប្រហារ និងយន្តការការពារជាច្រើន។

### ទិដ្ឋភាពទូទៅ

សុវត្ថិភាពមានសារៈសំខាន់ខ្លាំង នៅពេលបើកឱ្យប្រើម៉ាស៊ីនបម្រើ MCP តាម HTTP។ Streamable HTTP បង្កើតផ្ទៃវាយប្រហារថ្មីៗ និងតម្រូវឱ្យកំណត់រចនាសម្ព័ន្ធដោយប្រុងប្រយ័ត្ន។

នេះជាចំណុចសំខាន់ៗមួយចំនួនដែលត្រូវពិចារណាអំពីសុវត្ថិភាព៖

- **ការផ្ទៀងផ្ទាត់ Host និង Origin**: ផ្ទៀងផ្ទាត់ host របស់ HTTP និង `Origin`
  បឋមកថាណាមួយដែលការដឹកជញ្ជូនតម្រូវ ដើម្បីជួយការពារការប្ដូរ DNS rebinding។
  ការត្រួតពិនិត្យ Origin មិនមែនជាការផ្ទៀងផ្ទាត់អត្តសញ្ញាណទេ; ម៉ាស៊ីនភ្ញៀវដែលមិនមែនជាកម្មវិធីរុករកអាចមិនផ្ញើបឋមកថានេះ។
- **ការចងភ្ជាប់ទៅ Loopback**: សម្រាប់ការអភិវឌ្ឍក្នុងម៉ាស៊ីនមូលដ្ឋាន សូមចងភ្ជាប់ទៅអាសយដ្ឋាន loopback
  ដូចជា `127.0.0.1` ជាជាងចំណុចប្រទាក់សាធារណៈ។
- **ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ**: អនុវត្តការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ (ឧ. សោ API, OAuth) សម្រាប់ការដាក់ឱ្យប្រើក្នុងផលិតកម្ម។
- **CORS**: កំណត់រចនាសម្ព័ន្ធការចែករំលែកធនធានឆ្លងប្រភព (CORS) ដើម្បីដាក់កំហិតការចូលប្រើ។
- **HTTPS**: ប្រើ HTTPS ក្នុងផលិតកម្ម ដើម្បីអ៊ិនគ្រីបចរាចរណ៍។

### ការអនុវត្តល្អបំផុត

បន្ថែមពីនេះ នេះជាការអនុវត្តល្អបំផុតមួយចំនួន ដែលគួរអនុវត្តតាមនៅពេលដាក់សុវត្ថិភាពក្នុងម៉ាស៊ីនបម្រើស្ទ្រីម MCP របស់អ្នក៖

- កុំទុកចិត្តសំណើចូលមក ដោយមិនផ្ទៀងផ្ទាត់វាជាមុន។
- ត្រួតពិនិត្យការចូលប្រើ និងកំហុស ដោយមិនកត់ត្រាព័ត៌មានសម្ងាត់ ឬធាតុបញ្ចូលរសើប។
- ធ្វើបច្ចុប្បន្នភាពភាពអាស្រ័យជាប្រចាំ ដើម្បីបិទចន្លោះខ្សោយសុវត្ថិភាព។

### បញ្ហាប្រឈម

អ្នកនឹងជួបប្រទះបញ្ហាប្រឈមមួយចំនួន នៅពេលអនុវត្តសុវត្ថិភាពក្នុងម៉ាស៊ីនបម្រើស្ទ្រីម MCP៖

- ការរកតុល្យភាពរវាងសុវត្ថិភាពនិងភាពងាយស្រួលក្នុងការអភិវឌ្ឍ
- ការធានាភាពឆបគ្នាជាមួយបរិស្ថានម៉ាស៊ីនភ្ញៀវផ្សេងៗ

## ការធ្វើបច្ចុប្បន្នភាពពី SSE ទៅ Streamable HTTP

សម្រាប់កម្មវិធីដែលប្រើការដឹកជញ្ជូន HTTP+SSE ចាស់ សូមផ្លាស់ប្តូរទៅ Streamable
HTTP។ Server-Sent Events (SSE) នៅតែជាទម្រង់ឆ្លើយតបមួយក្នុង Streamable HTTP។

### ហេតុអ្វីត្រូវដំឡើងកំណែ?

ប្រើ Streamable HTTP ទំនើបសម្រាប់ម៉ាស៊ីនមេ MCP ពីចម្ងាយ។ SSE នៅតែអាចបញ្ជូន
វឌ្ឍនភាពក្នុងការឆ្លើយតប POST បាន ប៉ុន្តែវាមិនមែនជាហេតុផលដើម្បីបន្តប្រើការដឹកជញ្ជូន HTTP+SSE ដាច់ដោយឡែកដែលត្រូវបានលែងប្រើ
ឬសម័យពិធីការនោះទេ។

### ជំហានផ្លាស់ប្តូរ

នេះជារបៀបផ្លាស់ប្តូរពី HTTP+SSE ទៅ Streamable HTTP៖

- **ធ្វើបច្ចុប្បន្នភាពម៉ាស៊ីនមេ** ទៅជាកម្មវិធី HTTP គ្មានស្ថានភាពដែលបង្ហាញក្នុងដំណោះស្រាយដែលបានដាក់បញ្ចូលក្នុងឃ្លាំងកូដ។
- **កំណត់កំណែអតិថិជន** ទៅ `2026-07-28` ហើយស្វែងរកសមត្ថភាពពិតប្រាកដដោយច្បាស់លាស់។
- **ភ្ជាប់មុខងារហៅត្រឡប់សម្រាប់វឌ្ឍនភាព** ទៅនឹងការហៅឧបករណ៍នីមួយៗដែលដំណើរការយូរ។
- **សាកល្បងកិច្ចសន្យាទំនាក់ទំនង**: ទិន្នន័យមេតារបស់សំណើ បឋមកថាសម្រាប់ការបញ្ជូនលំហូរ លទ្ធផលពេញលេញ
  Host/Origin និងការត្រួតពិនិត្យ។

### ការថែរក្សាភាពឆបគ្នា

ឧទាហរណ៍ទាំងនេះបដិសេធការចរចាបែបចាស់ ជាជាងបន្ថយកំណែដោយស្ងៀមស្ងាត់។
សូមផ្លាស់ប្តូរអតិថិជន និងម៉ាស៊ីនមេក្នុងពេលតែមួយ។ ប្រសិនបើត្រូវការចំណុចបញ្ចប់សម្រាប់ភាពឆបគ្នាក្នុងប្រព័ន្ធផលិតកម្មដាច់ដោយឡែក
សូមញែកវាឱ្យដាច់ និងកត់ត្រាអំពីការបញ្ឈប់ប្រើវា។ វាមិនមែនជាផ្នែក
នៃឧទាហរណ៍ដែលអនុលោមតាមការកំណត់ជាក់លាក់បច្ចុប្បន្នទាំងនេះទេ។

### បញ្ហាប្រឈម

សូមប្រាកដថាអ្នកដោះស្រាយបញ្ហាប្រឈមខាងក្រោមក្នុងអំឡុងពេលផ្លាស់ប្តូរ៖

- ធានាថាអតិថិជនទាំងអស់ត្រូវបានធ្វើបច្ចុប្បន្នភាព
- ដោះស្រាយភាពខុសគ្នាក្នុងការបញ្ជូនការជូនដំណឹង

### កិច្ចការ៖ បង្កើតកម្មវិធី MCP សម្រាប់ការផ្សាយទិន្នន័យដោយខ្លួនឯង

**សេណារីយ៉ូ:**
បង្កើតម៉ាស៊ីនមេ និងអតិថិជន MCP ដែលម៉ាស៊ីនមេដំណើរការបញ្ជីធាតុ (ឧ. ឯកសារ ឬឯកសារអត្ថបទ) ហើយផ្ញើការជូនដំណឹងមួយសម្រាប់ធាតុនីមួយៗដែលបានដំណើរការ។ អតិថិជនគួរបង្ហាញការជូនដំណឹងនីមួយៗនៅពេលវាមកដល់។

**ជំហាន:**

1. អនុវត្តឧបករណ៍ម៉ាស៊ីនមេដែលដំណើរការបញ្ជី និងផ្ញើការជូនដំណឹងសម្រាប់ធាតុនីមួយៗ។
2. អនុវត្តអតិថិជនដែលមានមុខងារហៅត្រឡប់សម្រាប់វឌ្ឍនភាពនៃការហៅនីមួយៗ ដើម្បីបង្ហាញបច្ចុប្បន្នភាព។
3. សាកល្បងការអនុវត្តរបស់អ្នកដោយដំណើរការទាំងម៉ាស៊ីនមេ និងអតិថិជន ហើយសង្កេតមើលការជូនដំណឹង។

[ដំណោះស្រាយ](./solution/README.md)

## សេចក្តីសង្ខេប

Streamable HTTP ផ្ញើសំណើដែលមានលក្ខណៈឯករាជ្យ ហើយអាចត្រឡប់ការជូនដំណឹងអំពីវឌ្ឍនភាព
ខណៈពេលសំណើកំពុងដំណើរការ។ ឧទាហរណ៍ការតភ្ជាប់ត្រឡប់ទៅម៉ាស៊ីនក្នុងតំបន់វិញ ត្រូវការ
វិធានការគ្រប់គ្រងសុវត្ថិភាពបន្ថែម មុននឹងដាក់ឱ្យប្រើពីចម្ងាយ។

## ពិនិត្យការយល់ដឹងរបស់អ្នក

តើការជូនដំណឹងអំពីវឌ្ឍនភាពដែលកំណត់តាមសំណើមកដល់នៅឯណា? នៅលើស្ទ្រីមឆ្លើយតប
សម្រាប់សំណើដែលបានបង្កើតវា មុនពេលការឆ្លើយតបចុងក្រោយរបស់វា។

## ការអានបន្ថែម និងជំហានបន្ទាប់

ដើម្បីបន្តដំណើររបស់អ្នកជាមួយការផ្សាយទិន្នន័យ MCP និងពង្រីកចំណេះដឹងរបស់អ្នក ផ្នែកនេះផ្តល់ធនធានបន្ថែម និងជំហានបន្ទាប់ដែលបានណែនាំ សម្រាប់ការបង្កើតកម្មវិធីកម្រិតខ្ពស់ជាងនេះ។

### ការអានបន្ថែម

- [Microsoft៖ អានស្ទ្រីមការឆ្លើយតប HTTP ក្នុង .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft៖ ព្រឹត្តិការណ៍ដែលផ្ញើពីម៉ាស៊ីនមេ (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft៖ CORS ក្នុង ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests៖ សំណើដែលប្រើការផ្សាយទិន្នន័យ](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### ជំហានបន្ទាប់

- សាកល្បងបង្កើតឧបករណ៍ MCP កម្រិតខ្ពស់ជាងនេះ ដែលប្រើការផ្សាយទិន្នន័យសម្រាប់ការវិភាគតាមពេលវេលាជាក់ស្តែង ការជជែក ឬការកែសម្រួលរួមគ្នា។
- ស្វែងយល់ពីការរួមបញ្ចូលការផ្សាយទិន្នន័យ MCP ជាមួយក្របខណ្ឌផ្នែកខាងមុខ (React, Vue ជាដើម) សម្រាប់ការធ្វើបច្ចុប្បន្នភាព UI ផ្ទាល់។
- បន្ទាប់៖ [ការកែកំហុសដោយប្រើ MCP Inspector](../13-mcp-inspector/README.md).
- ជាជម្រើស៖ [ប្រើ Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->