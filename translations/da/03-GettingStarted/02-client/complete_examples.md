# Eksempler på selvstændige MCP-klienter

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Disse selvstændige eksempler supplerer [klientvejledningen](./README.md).
Vælg et sprog for at se, hvordan en klient finder en server og kalder dens værktøjer.
Eksemplerne tilbyder ikke alle de samme handlinger.

## Det lærer du

Find transporten, start en klient, og undersøg dens værktøjsresultater.

## Forudsætninger

Gennemfør lektionerne om [den første server](../01-first-server/README.md) og
[den første klient](./README.md) Installer sprogets runtime og
afhængighederne, der er angivet for det eksempel, du vælger. Java opretter forbindelse til en server, der allerede
kører; de andre eksempler starter deres server via standardinput og
-output (stdio).

## Tilgængelige klienter

### 1. Java-klient (`client_example_java.java`)

- **Transport**: Streamable HTTP
- **Målserver**: `http://127.0.0.1:8080/mcp`
- **Funktioner**:
  - Moderne registrering og serverfunktioner
  - Værktøjsliste
  - Lommeregnerhandlinger (add, subtract, multiply, divide, help)
  - Udskriver værktøjsresultaterne

**Sådan køres den:**

Filen erklærer `SDKClient` og bruger det officielle moderne Java-SDK 2.2.0.
Start den første Java-server, og kompilér derefter denne selvstændige kopi med Java 25
og Maven 3.9.16 fra denne mappe. Dette PowerShell-eksempel bruger en midlertidig
outputmappe uden at erstatte løsningskilden:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Fjern den specifikke midlertidige mappe, når du er færdig.
Outputtet indeholder de tilgængelige værktøjer og resultaterne for lommeregnerens
handlinger og hjælpeværktøjet.

### 2. C# -klient (`client_example_csharp.cs`)

- **Transport**: Stdio (Standardinput/-output)
- **Målserver**: Den kompilerede .NET-server fra den første lektion, startet med `dotnet`
- **Funktioner**:
  - Automatisk serverstart via stdio-transport
  - Værktøjsliste
  - Værktøjet `add` værktøj (C# SDK'et udgiver metoden `Add` som `add`)
  - Udtræk af tekstresultater fra `CallToolResult`

**Sådan køres den:** brug .NET SDK 10.0.404. Byg serveren fra denne mappe,
og opret derefter et konsolprojekt ved siden af eksemplet:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

Værktøjslisten og `Add 5 + 3 = Sum 8` vises i outputtet.
Vælg en ny `csharp-example` mappe, så du ikke overskriver eksisterende filer.

### 3. TypeScript-klient (`client_example_typescript.ts`)

- **Transport**: Stdio (Standardinput/-output)
- **Målserver**: TypeScript-serveren fra `01-first-server/solution/typescript`
- **Funktioner**:
  - Værktøjsliste og `add` værktøjet
  - Liste over og læsning af ressourcens skabelon `greeting://World`
  - Promptliste og `review-code` prompten
  - Lukker forbindelsen, så processen afsluttes

**Sådan køres den:** med Node.js 26.14.0 starter klienten serveren med
`node build/index.js`, så kør den fra TypeScript-projektet for den første server.
Kontrollér, at `src/client_example_typescript.ts` ikke findes, før du kopierer:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

Outputtet indeholder `Add 5 + 3 = 8`, en hilsneressource og reviewprompten.
Kopien forbliver i `src` mappen i projektet for den første server.

### 4. Python-klient (`client_example_python.py`)

- **Transport**: Stdio (Standardinput/-output)  
- **Målserver**: Python-serveren fra `01-first-server/solution/python`
- **Funktioner**:
  - Async/await-mønster for handlinger
  - Værktøjsregistrering og `add` og `subtract` værktøjerne
  - Liste over og læsning af ressourcens skabelon `greeting://World`

**Sådan køres den:** fra denne mappe skal du bruge CPython 3.13.17 og et virtuelt miljø
med MCP Python SDK installeret. Se vejledningen til
[den første Python-server](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

Outputtet viser værktøjer, resultater for addition og subtraktion samt en hilsen.
Den præcise repræsentation af strukturerede resultater afhænger af SDK'et.

## Vigtige forskelle mellem implementeringerne

| Sprog | Transport | Serverstart | Udførelse | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | Ekstern | Synkron | Java MCP SDK |
| C# | Stdio | Automatisk | Async/await | .NET MCP SDK |
| TypeScript | Stdio | Automatisk | Async/await | Node MCP SDK |
| Python | Stdio | Automatisk | AsyncIO | Python MCP SDK |

## Tjek din forståelse

Hvilket eksempel kræver, at en server startes separat? Java-klienten; stdio-
klienterne starter deres servere.

## Oversigt

Disse klienter demonstrerer registrering og værktøjskald via HTTP eller stdio.

## Næste skridt

Fortsæt til lektionen om [LLM-klienter](../03-llm-client/README.md).

## Fejlfinding

### Almindelige problemer

1. **Forbindelsen blev afvist**: For Java skal du kontrollere serveren og slutpunktet.
2. **Modulet blev ikke fundet**: Installér det påkrævede MCP-SDK til dit sprog
3. **Adgang nægtet**: Kontrollér filtilladelserne for stdio-transport
4. **Værktøjet blev ikke fundet**: Kontrollér, at serveren implementerer de forventede værktøjer

### Tip til fejlfinding

1. **Aktivér detaljeret logføring** i dit MCP-SDK
2. **Kontrollér serverloggene** for fejlmeddelelser
3. **Kontrollér, at værktøjsnavne og signaturer** stemmer overens mellem klient og server
4. **Test først med MCP Inspector** for at validere serverens funktionalitet

## Relateret dokumentation

- [Vejledning til hovedklienten](./README.md)
- [MCP-servereksempler](../01-first-server/README.md)
- [MCP med LLM-integration](../03-llm-client/README.md)
- [Officiel MCP-dokumentation](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->