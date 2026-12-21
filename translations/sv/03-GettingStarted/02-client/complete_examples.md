# Fristående MCP-klientexempel

Den här lektionen riktar sig till [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dessa fristående exempel kompletterar [klienthandledningen](./README.md).
Välj ett språk för att se hur en klient hittar en server och anropar dess verktyg.
Exemplen erbjuder inte alla samma funktioner.

## Det här får du lära dig

Identifiera transporten, starta en klient och granska resultatet från dess verktyg.

## Förkunskaper

Slutför lektionerna om [den första servern](../01-first-server/README.md) och
[den första klienten](./README.md) Installera språkets körmiljö och
beroendena som anges för exemplet du väljer. Java ansluter till en server som redan
körs; de andra exemplen startar servern via standardindata och
utdata (stdio).

## Tillgängliga klienter

### 1. Java-klient (`client_example_java.java`)

- **Transport**: Streamable HTTP
- **Målserver**: `http://127.0.0.1:8080/mcp`
- **Funktioner**:
  - Modern identifiering och serverfunktioner
  - Verktygslistning
  - Kalkylatorfunktioner (addera, subtrahera, multiplicera, dividera, hjälp)
  - Skriver ut verktygsresultaten

**Så här kör du:**

Filen deklarerar `SDKClient` och använder det officiella moderna Java SDK 2.2.0.
Starta den första Java-servern och kompilera sedan den här fristående kopian med Java 25
och Maven 3.9.16 från den här katalogen. Det här PowerShell-exemplet använder en tillfällig
utdatakatalog utan att ersätta lösningens källkod:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Ta bort just den tillfälliga katalogen när du är klar.
Utdata innehåller tillgängliga verktyg och resultat för kalkylatorns
funktioner och hjälpverktyget.

### 2. C# -klient (`client_example_csharp.cs`)

- **Transport**: Stdio (Standardindata/Utdata)
- **Målserver**: Den kompilerade första .NET-servern, startad med `dotnet`
- **Funktioner**:
  - Automatisk serverstart via stdio-transport
  - Verktygslistning
  - Det `add` verktyg (C# SDK:t publicerar metoden `Add` som `add`)
  - Extrahering av textresultat från `CallToolResult`

**Så här kör du:** använd .NET SDK 10.0.404. Bygg servern från den här katalogen
och skapa sedan ett konsolprojekt bredvid exemplet:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

Verktygslistan och `Add 5 + 3 = Sum 8` visas i utdata.
Välj en ny `csharp-example` katalog så att du inte skriver över befintliga filer.

### 3. TypeScript-klient (`client_example_typescript.ts`)

- **Transport**: Stdio (Standardindata/Utdata)
- **Målserver**: TypeScript-servern från `01-first-server/solution/typescript`
- **Funktioner**:
  - Verktygslistning och `add` verktyget
  - Listning och läsning av resursmallar `greeting://World`
  - Promptlistning och `review-code` prompten
  - Stänger anslutningen så att processen avslutas

**Så här kör du:** med Node.js 26.14.0 startar klienten servern med
`node build/index.js`, så kör den från TypeScript-projektet för den första servern.
Kontrollera att `src/client_example_typescript.ts` inte finns innan du kopierar:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

Utdata innehåller `Add 5 + 3 = 8`, en hälsningsresurs och granskningsprompten.
Kopian finns kvar i katalogen `src` för projektet med den första servern.

### 4. Python-klient (`client_example_python.py`)

- **Transport**: Stdio (Standardindata/Utdata)  
- **Målserver**: Python-servern från `01-first-server/solution/python`
- **Funktioner**:
  - Async/await-mönster för åtgärder
  - Verktygsidentifiering och `add` och `subtract` verktyg
  - Listning och läsning av resursmallar `greeting://World`

**Så här kör du:** från den här katalogen: använd CPython 3.13.17 och en virtuell miljö
med MCP Python SDK installerat. Se
[Python-guiden för den första servern](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

Utdata listar verktyg, resultat för addition och subtraktion samt en hälsning.
Den exakta representationen av strukturerade resultat beror på SDK:t.

## Viktiga skillnader mellan implementationerna

| Språk | Transport | Serverstart | Körning | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | Extern | Synkron | Java MCP SDK |
| C# | Stdio | Automatisk | Async/await | .NET MCP SDK |
| TypeScript | Stdio | Automatisk | Async/await | Node MCP SDK |
| Python | Stdio | Automatisk | AsyncIO | Python MCP SDK |

## Kontrollera dina kunskaper

Vilket exempel kräver att en server startas separat? Java-klienten; stdio-
klienterna startar sina servrar.

## Sammanfattning

De här klienterna visar hur man hittar verktyg och anropar dem via HTTP eller stdio.

## Nästa steg

Fortsätt till lektionen om [LLM-klienter](../03-llm-client/README.md).

## Felsökning

### Vanliga problem

1. **Anslutningen nekades**: För Java kontrollerar du servern och slutpunkten.
2. **Modulen hittades inte**: Installera det MCP SDK som krävs för ditt språk
3. **Åtkomst nekas**: Kontrollera filbehörigheterna för stdio-transport
4. **Verktyget hittades inte**: Kontrollera att servern implementerar de förväntade verktygen

### Felsökningstips

1. **Aktivera utförlig loggning** i ditt MCP SDK
2. **Kontrollera serverloggarna** efter felmeddelanden
3. **Kontrollera att verktygsnamn och signaturer** stämmer överens mellan klient och server
4. **Testa först med MCP Inspector** för att verifiera serverns funktionalitet

## Relaterad dokumentation

- [Huvudhandledning för klienter](./README.md)
- [MCP-serverexempel](../01-first-server/README.md)
- [MCP med LLM-integrering](../03-llm-client/README.md)
- [Officiell MCP-dokumentation](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->