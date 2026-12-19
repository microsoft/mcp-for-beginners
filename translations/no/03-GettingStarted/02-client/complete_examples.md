# Frittstående MCP-klienteksempler

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Disse frittstående eksemplene utfyller [klientveiledningen](./README.md).
Velg et språk for å se hvordan en klient oppdager en server og kaller verktøyene dens.
Eksemplene tilbyr ikke alle de samme operasjonene.

## Dette lærer du

Identifisere transporten, starte en klient og undersøke verktøyresultatene.

## Forutsetninger

Fullfør [den første serveren](../01-first-server/README.md) og
[den første klienten](./README.md) leksjonene. Installer språkkjøretiden og
avhengighetene som er oppført for eksemplet du velger. Java kobler til en server som allerede
kjører; de andre eksemplene starter serveren via standard inn- og
utdata (stdio).

## Tilgjengelige klienter

### 1. Java-klient (`client_example_java.java`)

- **Transport**: Streamable HTTP
- **Målserver**: `http://127.0.0.1:8080/mcp`
- **Funksjoner**:
  - Moderne oppdagelse og serverfunksjoner
  - Verktøyoppføring
  - Kalkulatoroperasjoner (add, subtract, multiply, divide, help)
  - Skriver ut verktøyresultatene

**Slik kjører du:**

Filen erklærer `SDKClient` og bruker det offisielle moderne Java SDK 2.2.0.
Start den første Java-serveren, og kompiler deretter denne frittstående kopien med Java 25
og Maven 3.9.16 fra denne katalogen. Dette PowerShell-eksemplet bruker en midlertidig
utdatakatalog uten å erstatte løsningskilden:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Fjern den aktuelle midlertidige katalogen når du er ferdig.
Utdataene inneholder de tilgjengelige verktøyene og resultatene for kalkulatorens
operasjoner og hjelpeverktøyet.

### 2. C# klient (`client_example_csharp.cs`)

- **Transport**: Stdio (Standard inn/Utdata)
- **Målserver**: Den kompilerte første .NET-serveren, startet med `dotnet`
- **Funksjoner**:
  - Automatisk serveroppstart via stdio-transport
  - Verktøyoppføring
  - Verktøyet `add` verktøyet (C# SDK-et publiserer metoden `Add` som `add`)
  - Uthenting av tekstresultat fra `CallToolResult`

**Slik kjører du:** bruk .NET SDK 10.0.404. Bygg serveren fra denne katalogen,
og opprett deretter et konsollprosjekt ved siden av eksemplet:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

Verktøylisten og `Add 5 + 3 = Sum 8` vises i utdataene.
Velg en ny `csharp-example` katalog, slik at du ikke overskriver eksisterende filer.

### 3. TypeScript-klient (`client_example_typescript.ts`)

- **Transport**: Stdio (Standard inn/Utdata)
- **Målserver**: TypeScript-serveren fra `01-first-server/solution/typescript`
- **Funksjoner**:
  - Verktøyoppføring og `add` verktøyet
  - Oppføring og lesing av ressursmaler `greeting://World`
  - Promptoppføring og `review-code` prompten
  - Lukker tilkoblingen slik at prosessen avsluttes

**Slik kjører du:** med Node.js 26.14.0 starter klienten serveren med
`node build/index.js`, så kjør den fra TypeScript-prosjektet for den første serveren.
Kontroller at `src/client_example_typescript.ts` ikke finnes før du kopierer:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

Utdataene inneholder `Add 5 + 3 = 8`, en hilsningsressurs og gjennomgangsprompten.
Kopien ligger fortsatt i `src` katalogen til prosjektet for den første serveren.

### 4. Python-klient (`client_example_python.py`)

- **Transport**: Stdio (Standard inn/Utdata)  
- **Målserver**: Python-serveren fra `01-first-server/solution/python`
- **Funksjoner**:
  - Asynkront/await-mønster for operasjoner
  - Verktøyoppdagelse og `add` og `subtract` verktøy
  - Oppføring og lesing av ressursmaler `greeting://World`

**Slik kjører du:** fra denne katalogen bruker du CPython 3.13.17 og et virtuelt miljø
med MCP Python SDK installert. Se
[veiledningen for den første Python-serveren](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

Utdataene viser verktøy, resultater for addisjon og subtraksjon samt en hilsen.
Den nøyaktige representasjonen av strukturerte resultater avhenger av SDK-et.

## Viktige forskjeller mellom implementeringene

| Språk | Transport | Serveroppstart | Kjøring | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | Ekstern | Synkron | Java MCP SDK |
| C# | Stdio | Automatisk | Asynkron/await | .NET MCP SDK |
| TypeScript | Stdio | Automatisk | Asynkron/await | Node MCP SDK |
| Python | Stdio | Automatisk | AsyncIO | Python MCP SDK |

## Sjekk forståelsen din

Hvilket eksempel krever at en server startes separat? Java-klienten; stdio-
klientene starter serverne sine.

## Sammendrag

Disse klientene demonstrerer oppdagelse og verktøykall via HTTP eller stdio.

## Hva skjer videre

Fortsett til [leksjonen om LLM-klienter](../03-llm-client/README.md).

## Feilsøking

### Vanlige problemer

1. **Tilkoblingen ble avvist**: For Java må du kontrollere serveren og endepunktet.
2. **Modul ikke funnet**: Installer den nødvendige MCP SDK-en for språket ditt
3. **Tillatelse nektet**: Kontroller filtillatelsene for stdio-transport
4. **Verktøy ikke funnet**: Kontroller at serveren implementerer de forventede verktøyene

### Feilsøkingstips

1. **Aktiver detaljert logging** i MCP SDK-en din
2. **Sjekk serverloggene** etter feilmeldinger
3. **Kontroller at verktøynavn og signaturer** stemmer overens mellom klient og server
4. **Test med MCP Inspector** først for å validere serverfunksjonaliteten

## Relatert dokumentasjon

- [Hovedveiledning for klienter](./README.md)
- [MCP-servereksempler](../01-first-server/README.md)
- [MCP med LLM-integrasjon](../03-llm-client/README.md)
- [Offisiell MCP-dokumentasjon](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->