# Voorbeelden van zelfstandige MCP-clients

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Deze zelfstandige voorbeelden zijn een aanvulling op de [clienttutorial](./README.md).
Kies een taal om te zien hoe een client een server ontdekt en diens tools aanroept.
De voorbeelden bieden niet allemaal dezelfde bewerkingen.

## Wat je leert

De transportmethode herkennen, een client starten en de resultaten van diens tools bekijken.

## Vereisten

Voltooi de lessen over de [eerste server](../01-first-server/README.md) en de
[eerste client](./README.md) Installeer de runtime voor de taal en de
afhankelijkheden die voor het gekozen voorbeeld worden vermeld. Java maakt verbinding met een
reeds actieve server; de andere voorbeelden starten hun server via standaardinvoer en
-uitvoer (stdio).

## Beschikbare clients

### 1. Java-client (`client_example_java.java`)

- **Transport**: Streamable HTTP
- **Doelserver**: `http://127.0.0.1:8080/mcp`
- **Functies**:
  - Moderne ontdekking en servermogelijkheden
  - Tools weergeven
  - Rekenmachinebewerkingen (optellen, aftrekken, vermenigvuldigen, delen, help)
  - Drukt de resultaten van de tools af

**Uitvoeren:**

Het bestand declareert `SDKClient` en gebruikt de officiële moderne Java-SDK 2.2.0.
Start de eerste Java-server en compileer vervolgens vanuit deze map deze zelfstandige kopie met Java 25
en Maven 3.9.16. Dit PowerShell-voorbeeld gebruikt een tijdelijke
uitvoermap zonder de broncode van de oplossing te vervangen:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Verwijder die specifieke tijdelijke map wanneer je klaar bent.
De uitvoer bevat de beschikbare tools en resultaten voor de bewerkingen
van de rekenmachine en de helptool.

### 2. C# Client (`client_example_csharp.cs`)

- **Transport**: Stdio (Standaardinvoer/Uitvoer)
- **Doelserver**: De gecompileerde eerste .NET-server, gestart met `dotnet`
- **Functies**:
  - Server automatisch starten via stdio-transport
  - Tools weergeven
  - De `add` tool (de C# SDK publiceert de methode `Add` als `add`)
  - Tekstresultaat ophalen uit `CallToolResult`

**Uitvoeren:** gebruik .NET SDK 10.0.404. Bouw vanuit deze map de server
en maak vervolgens naast het voorbeeld een consoleproject aan:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

De lijst met tools en `Add 5 + 3 = Sum 8` verschijnen in de uitvoer.
Kies een nieuwe `csharp-example` map zodat je geen bestaande bestanden overschrijft.

### 3. TypeScript-client (`client_example_typescript.ts`)

- **Transport**: Stdio (Standaardinvoer/Uitvoer)
- **Doelserver**: De TypeScript-server uit `01-first-server/solution/typescript`
- **Functies**:
  - Tools weergeven en de `add` tool
  - Resourcesjablonen weergeven en uitlezen `greeting://World`
  - Prompts weergeven en de `review-code` prompt
  - Sluit de verbinding zodat het proces wordt beëindigd

**Uitvoeren:** met Node.js 26.14.0 start de client de server met
`node build/index.js`, dus voer de client uit vanuit het TypeScript-project van de eerste server.
Controleer of `src/client_example_typescript.ts` niet bestaat voordat je de bestanden kopieert:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

De uitvoer bevat `Add 5 + 3 = 8`, een begroetingsresource en de beoordelingsprompt.
De kopie blijft in de `src` map van het project van de eerste server.

### 4. Python-client (`client_example_python.py`)

- **Transport**: Stdio (Standaardinvoer/Uitvoer)  
- **Doelserver**: De Python-server uit `01-first-server/solution/python`
- **Functies**:
  - Async/await-patroon voor bewerkingen
  - Tools ontdekken en de `add` en `subtract` tools
  - Resourcesjablonen weergeven en uitlezen `greeting://World`

**Uitvoeren:** gebruik vanuit deze map CPython 3.13.17 en een virtuele omgeving
waarin de MCP Python-SDK is geïnstalleerd. Raadpleeg de
[handleiding voor de eerste Python-server](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

De uitvoer bevat een lijst met tools, resultaten voor optellen en aftrekken en een begroeting.
De exacte weergave van gestructureerde resultaten is afhankelijk van de SDK.

## Belangrijkste verschillen tussen implementaties

| Taal | Transport | Serverstart | Uitvoering | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | Extern | Synchroon | Java MCP-SDK |
| C# | Stdio | Automatisch | Async/await | .NET MCP-SDK |
| TypeScript | Stdio | Automatisch | Async/await | Node MCP-SDK |
| Python | Stdio | Automatisch | AsyncIO | Python MCP-SDK |

## Controleer je begrip

Welk voorbeeld vereist dat een server afzonderlijk wordt gestart? De Java-client; de stdio-
clients starten hun servers zelf.

## Samenvatting

Deze clients laten zien hoe je via HTTP of stdio tools ontdekt en aanroept.

## Wat nu?

Ga verder met de [les over LLM-clients](../03-llm-client/README.md).

## Problemen oplossen

### Veelvoorkomende problemen

1. **Verbinding geweigerd**: Controleer bij Java de server en het eindpunt.
2. **Module niet gevonden**: Installeer de vereiste MCP-SDK voor je taal
3. **Toegang geweigerd**: Controleer de bestandsmachtigingen voor stdio-transport
4. **Tool niet gevonden**: Controleer of de server de verwachte tools implementeert

### Tips voor foutopsporing

1. **Schakel uitgebreide logboekregistratie in** in je MCP-SDK
2. **Controleer de serverlogboeken** op foutmeldingen
3. **Controleer of de namen en handtekeningen van de tools** overeenkomen tussen client en server
4. **Test eerst met MCP Inspector** om de werking van de server te valideren

## Gerelateerde documentatie

- [Hoofdtutorial voor clients](./README.md)
- [Voorbeelden van MCP-servers](../01-first-server/README.md)
- [MCP-integratie met LLM](../03-llm-client/README.md)
- [Officiële MCP-documentatie](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->