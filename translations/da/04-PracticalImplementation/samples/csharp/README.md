# C# lommeregner via HTTP

Denne lektion tager udgangspunkt i [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med det officielle C# SDK 2.4.1.

Brug [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) og en fuld klon af repositoriet. Et SDK er et sæt værktøjer og
biblioteker til at bygge software. Den automatiserede test deler en hjælper med
Modul 03, så det er ikke tilstrækkeligt kun at kopiere denne mappe.

Dette er én mulighed i den [praktiske implementeringslektion](../../README.md),
der anslås at tage 60–120 minutter, eksklusive opsætning og downloads. Gennemfør først
[den første server](../../../03-GettingStarted/01-first-server/README.md) lektion
og lær, hvordan du kører et .NET-projekt.
Du kører lommeregneren via HTTP, kalder dens værktøjer og identificerer de
yderligere kontroller, der kræves for fjernadgang.

I modsætning til en server, der startes via standard input/output (`stdio`), lytter dette eksempel
lokalt via HTTP. En netværkstransport gør ikke i sig selv en server
sikker at eksponere eksternt.

Projektet `src/Calculator` genbruger den tidligere eksempels aritmetiske værktøjer
og tilføjer `next_five_prime_numbers`. Det bruger `ModelContextProtocol.AspNetCore`
til at håndtere HTTP-anmodninger. Hjælperen til primtalstjek er privat i stedet for
at være eksponeret som et værktøj. Primtalsværktøjet accepterer starttal op til 1.000.000;
større værdier returnerer en værktøjsfejl. Negative input starter søgningen ved 2.
Hver anmodning kontrollerer højst 1.000 kandidater og understøtter annullering, så
ekstreme input ikke kan føre til en ubegrænset søgning.

Aspire [Aspire](https://aspire.dev/get-started/what-is-aspire/) projekterne
orkestrerer den lokale server og leverer et dashboard. Aspire er ikke påkrævet
for at køre lommeregneren direkte.

Opdagelse giver en klient mulighed for at finde ud af, hvad serveren understøtter. SDK'et håndterer
opdagelse og uafhængige anmodninger: hver anmodning indeholder protokoloplysninger og
de påkrævede HTTP `Mcp-Method`/`Mcp-Name` headere. En header er information
tilknyttet en HTTP-anmodning. Den aktuelle protokol etablerer ikke en
session på forbindelsesniveau.

## Byg og test uden Azure

Fra roden af repositoriet:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Testene kontrollerer aritmetik og bruger en officiel SDK-klient via loopback-HTTP,
som forbliver på din maskine. De opdager serveren, viser og kalder hvert
værktøj og kontrollerer fejl og HTTP-headere. De kontrollerer også cachefelter, som
beskriver, om en klient må genbruge et resultat. Serveren eksponerer ikke
ressourcer eller prompts.

Testpakken starter `Calculator` direkte og starter derefter Aspire AppHost og
gentager kontrollerne via den tildelte HTTP-adresse.

Hvis du bruger et portabelt SDK, skal du angive `DOTNET_HOST_PATH` dets eksekverbare fil som `DOTNET_ROOT` dets installationsmappe som `PATH`og føje den mappe forrest i den aktuelle proces' `dotnet`; `DOTNET_ROOT` miljøvariabel. Aspire's underprocesser starter `PATH`.

alene vælger ikke den eksekverbare SDK-fil. Du må ikke ændre den maskindækkende

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Forventet oversigt:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Kør kun lommeregneren uden Aspire med denne kommando fra denne mappe: `http://127.0.0.1:5058/mcp`Standardadressen er
. Serveren accepterer kun `Origin` konfigurerede lokale værtsnavne og adresser. En
header identificerer
skemaet, værten og porten for den side, der startede en browseranmodning. En anmodning `Origin`kan udelade
; hvis den angiver en værdi, skal den stemme overens med anmodningens skema og
adresse. Dette er en lokal demo uden godkendelse. Før fjernudrulning skal du tilføje
godkendelse og `AllowedHosts` en passende oprindelsespolitik. Angiv
som værtsnavnet for din udrulning `*`.

i stedet for
Hold terminalen åben under testen, og tryk på Ctrl+C for at stoppe serveren. Hvis
porten er optaget, skal du stoppe den anden proces eller konfigurere en anden
loopback-port og derefter bruge den samme port i klienten. Hvis bygningen rapporterer `dotnet --list-sdks` en SDK-fejl, skal du kontrollere

## for det krævede SDK.

1. Start serveren lokalt `04-PracticalImplementation/samples/csharp` Gå til mappen
1. i en terminal.

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Kør følgende kommando for at starte serveren: `http` Profilen `https` kræver ikke et HTTPS-certifikat. Hvis du i stedet vil bruge standard `dotnet dev-certs https --trust`.

1. profilen, skal du først have tillid til .NET-udviklingscertifikatet med
   Åbn Aspire-dashboardet ved hjælp af loginlinket, der vises i terminalen. **Find endpoint-URL'en for** på listen `calc-mcp`Ressourcer
   . Porten

   ![kan afvige fra den selvstændige servers port.](../../../../../translated_images/da/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Skærmbillede af Aspire-dashboardet, der viser den kørende lommeregner og dens endpoint.

Test Streamable HTTP med MCP Inspector [Brug](https://nodejs.org/) Node.js 26.14.0
[og den](../../README.md#inspector-cli-setup)kildebyggede Inspector CLI
. Mens den
`INSPECTOR_CLI` selvstændige lommeregner kører, skal du åbne en anden PowerShell-terminal, angive

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

som beskrevet i opsætningen og køre: `[11,13,17,19,23]`.
Listen indeholder fem værktøjer; kaldet af primtalsværktøjet returnerer `/mcp` Brug det faktiske dashboard-endpoint, og tilføj
i stedet, hvis du tester Aspire
. Hvis forbindelsen mislykkes, skal du kontrollere, at serveren kører, og at

## porten stemmer.

Test med GitHub Copilot Chat i VS Code
Mens den selvstændige server kører, skal du vælge Copilot-harnessen i VS Code. **Kør**, Chat: Åbn tilpasninger **vælg**, MCP-servere **og vælg derefter**.
Tilføj server `http://127.0.0.1:5058/mcp`Vælg en HTTP-server, og angiv
. Vælg `.mcp.json` arbejdsområdets rod **som destination, hvis du bliver spurgt, eller** >
**Global** Copilot Global

for din personlige konfiguration. `mcpServers` Du kan også føje denne post til
`.mcp.json` objektet i arbejdsområdets rod
eller i din Copilot-brugerkonfiguration. Bevar eventuelle eksisterende poster; [se](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
konfigurationsreferencen

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

for filplaceringer og opsætning: `.vscode/mcp.json` Den ældre `servers` bruger den editoradministrerede
format til
Lokal kompatibilitet; kvalificerede definitioner kan videresendes til Copilot, men

Copilot-harnessen læser ikke filen direkte.
Bed i chatten om "3 primtal efter 6780", og godkend værktøjskaldet, hvis du
bliver bedt om det. Kontrollér de returnerede værdier: værktøjet returnerer fem primtal, så
assistenten skal vælge de første tre. Hvis værktøjet ikke er tilgængeligt, skal du kontrollere, **at serveren kører, og undersøge serverens status under**.
MCP-servere
At tilføje en konfiguration bekræfter ikke i sig selv, at et værktøjskald fungerer.
Du kan også bede om syv primtal efter 111 eller spørge, hvordan 24 slikkepinde

## kan deles ligeligt mellem tre børn, og undersøge, hvilke værktøjer assistenten bruger.

Overvej Azure-udrulning
De lokale tests udruller ikke til Azure og afprøver ikke aktive cloudkald. Udrulning
kan medføre omkostninger. Konfigurér godkendelse, før du gør denne demo offentligt

tilgængelig, og verificér cloudadfærd separat. `azure.yaml` Den medfølgende
beskriver en Azure Container Apps-udrulning, men
det lokale eksempel indeholder ikke fjernbaseret autentificering eller godkendelse.
Udgiv det ikke, som det er, og brug ikke en eksempel-URL til udrulning som din egen. Følg [tjeklisten for](../../README.md#secure-a-remote-deployment),
fjernudrulning
for at konfigurere og verificere adgangskontroller og planlægge oprydning af ressourcer, før du

## klargør dem.

**Hvad nu?:** Kontrollér
Giver en HTTP-adresse en kalder tilladelse til at bruge disse værktøjer? Nej.
HTTP transporterer anmodningerne; en server, der er tilgængelig eksternt, skal også

autentificere kaldere og godkende deres handlinger.
HTTP-serveren eksponerer aritmetiske værktøjer lokalt; HTTP alene sikrer dem ikke [for eksterne brugere. Vend tilbage til](../../README.md#exercise)
lektionsøvelsen [eller fortsæt til bedste praksis](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->