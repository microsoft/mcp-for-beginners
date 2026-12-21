# Mga Halimbawa ng Standalone MCP Client

Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Karagdagan sa [tutorial sa client](./README.md).
Pumili ng isang wika para makita kung paano tumutuklas ng server ang isang client at tumatawag sa mga tool nito.
Hindi lahat ng halimbawa ay nag-aalok ng magkakaparehong operasyon.

## Mga Matututuhan Mo

Tukuyin ang transport, magsimula ng client, at suriin ang mga resulta ng mga tool nito.

## Mga Kinakailangan

Kumpletuhin ang mga aralin tungkol sa [unang server](../01-first-server/README.md) at
[unang client](./README.md) I-install ang runtime ng wika at ang
mga dependency na nakalista para sa halimbawang pipiliin mo. Kumokonekta ang Java sa isang server na
tumatakbo na; sinisimulan ng iba pang mga halimbawa ang kanilang server sa pamamagitan ng standard input at
output (stdio).

## Mga Available na Client

### 1. Java Client (`client_example_java.java`)

- **Transport**: Streamable HTTP
- **Target na Server**: `http://127.0.0.1:8080/mcp`
- **Mga Feature**:
  - Makabagong pagtuklas at mga kakayahan ng server
  - Paglilista ng mga tool
  - Mga operasyon ng calculator (add, subtract, multiply, divide, help)
  - Ipinapakita ang mga resulta ng mga tool

**Para patakbuhin:**

Idinedeklara ng file ang `SDKClient` at ginagamit ang opisyal na makabagong Java SDK 2.2.0.
Simulan ang unang Java server, pagkatapos ay i-compile ang standalone na kopyang ito gamit ang Java 25
at Maven 3.9.16 mula sa direktoryong ito. Gumagamit ang halimbawang ito sa PowerShell ng pansamantalang
direktoryo ng output nang hindi pinapalitan ang source ng solution:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Alisin ang partikular na pansamantalang direktoryong iyon kapag tapos ka na.
Kasama sa output ang mga available na tool at ang mga resulta para sa mga operasyon
ng calculator at ng help tool.

### 2. C# Client (`client_example_csharp.cs`)

- **Transport**: Stdio (Standard Input/Output)
- **Target na Server**: Ang na-compile na .NET first server, na sinimulan gamit ang `dotnet`
- **Mga Feature**:
  - Awtomatikong pagsisimula ng server sa pamamagitan ng stdio transport
  - Paglilista ng mga tool
  - Ang `add` tool (ang C# SDK ang naglalabas sa method `Add` bilang `add`)
  - Pagkuha ng resulta ng text mula sa `CallToolResult`

**Para patakbuhin:** gamitin ang .NET SDK 10.0.404. Buuin ang server mula sa direktoryong ito,
pagkatapos ay gumawa ng console project sa tabi ng halimbawa:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

Lalabas sa output ang listahan ng mga tool at ang `Add 5 + 3 = Sum 8` mga resulta.
Pumili ng bagong `csharp-example` direktoryo para hindi mo mapatungan ang mga kasalukuyang file.

### 3. TypeScript Client (`client_example_typescript.ts`)

- **Transport**: Stdio (Standard Input/Output)
- **Target na Server**: Ang TypeScript server mula sa `01-first-server/solution/typescript`
- **Mga Feature**:
  - Paglilista ng mga tool at ng `add` tool
  - Paglilista at pagbasa ng template ng resource `greeting://World`
  - Paglilista ng mga prompt at ng `review-code` prompt
  - Isinasara ang koneksyon para matapos ang proseso

**Para patakbuhin:** gamit ang Node.js 26.14.0, sinisimulan ng client ang server gamit ang
`node build/index.js`, kaya patakbuhin ito mula sa TypeScript project ng first-server.
Tiyaking `src/client_example_typescript.ts` ay wala pa bago kopyahin:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

Kasama sa output ang `Add 5 + 3 = 8`, isang greeting resource at ang review prompt.
Mananatili ang kopya sa `src` direktoryo ng project ng first-server.

### 4. Python Client (`client_example_python.py`)

- **Transport**: Stdio (Standard Input/Output)  
- **Target na Server**: Ang Python server mula sa `01-first-server/solution/python`
- **Mga Feature**:
  - Async/await pattern para sa mga operasyon
  - Pagtuklas ng mga tool at ng `add` at `subtract` mga tool
  - Paglilista at pagbasa ng template ng resource `greeting://World`

**Para patakbuhin:** mula sa direktoryong ito, gamitin ang CPython 3.13.17 at isang virtual environment
na may naka-install na MCP Python SDK. Tingnan ang
[gabay sa unang Python server](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

Inililista sa output ang mga tool, ang mga resulta ng pagdaragdag at pagbabawas, at isang pagbati.
Nakadepende sa SDK ang eksaktong representasyon ng mga structured na resulta.

## Mahahalagang Pagkakaiba ng mga Implementasyon

| Wika | Transport | Pagsisimula ng server | Pagpapatakbo | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | Panlabas | Synchronous | Java MCP SDK |
| C# | Stdio | Awtomatiko | Async/await | .NET MCP SDK |
| TypeScript | Stdio | Awtomatiko | Async/await | Node MCP SDK |
| Python | Stdio | Awtomatiko | AsyncIO | Python MCP SDK |

## Suriin ang Iyong Pag-unawa

Aling halimbawa ang nangangailangan ng hiwalay na pagsisimula ng server? Ang Java client; sinisimulan ng mga
stdio client ang sarili nilang mga server.

## Buod

Ipinakikita ng mga client na ito ang pagtuklas at pagtawag sa mga tool gamit ang HTTP o stdio.

## Ano ang Susunod

Magpatuloy sa aralin tungkol sa [LLM client](../03-llm-client/README.md).

## Pag-troubleshoot

### Mga Karaniwang Isyu

1. **Tinanggihan ang koneksyon**: Para sa Java, tingnan ang server at endpoint.
2. **Hindi nakita ang module**: I-install ang kinakailangang MCP SDK para sa iyong wika
3. **Tinanggihan ang pahintulot**: Tingnan ang mga pahintulot ng file para sa stdio transport
4. **Hindi nakita ang tool**: Tiyaking ipinapatupad ng server ang mga inaasahang tool

### Mga Tip sa Pag-debug

1. **Paganahin ang detalyadong pag-log** sa iyong MCP SDK
2. **Tingnan ang mga log ng server** para sa mga mensahe ng error
3. **Tiyaking magkatugma ang mga pangalan at lagda ng tool** sa client at server
4. **Subukan muna gamit ang MCP Inspector** para mapatunayan ang paggana ng server

## Kaugnay na Dokumentasyon

- [Pangunahing Tutorial sa Client](./README.md)
- [Mga Halimbawa ng MCP Server](../01-first-server/README.md)
- [MCP na may Integrasyon ng LLM](../03-llm-client/README.md)
- [Opisyal na Dokumentasyon ng MCP](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->