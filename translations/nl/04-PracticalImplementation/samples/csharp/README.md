# C# rekenmachine via HTTP

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) met de officiële C# SDK 2.4.1.

Gebruik de [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) en een volledige kloon van de repository. Een SDK is een verzameling tools en
bibliotheken voor het bouwen van software. De geautomatiseerde test deelt een helper met
Module 03, dus alleen deze map kopiëren is niet voldoende.

Dit is één optie in de [praktijkles over implementatie](../../README.md),
geschat op 60–120 minuten, exclusief installatie en downloads. Voltooi eerst de
[eerste server](../../../03-GettingStarted/01-first-server/README.md) les
en leer hoe je een .NET-project uitvoert.
Je voert de calculator uit via HTTP, roept de tools aan en bepaalt welke
aanvullende controles nodig zijn voor toegang op afstand.

In tegenstelling tot een server die via standaardinvoer/standaarduitvoer (`stdio`), luistert dit voorbeeld
lokaal via HTTP. Een netwerktransport maakt een server op zichzelf niet
veilig om op afstand toegankelijk te maken.

Het `src/Calculator` project hergebruikt de rekenhulpmiddelen van het eerdere voorbeeld
en voegt `next_five_prime_numbers`. Het gebruikt `ModelContextProtocol.AspNetCore`
om HTTP-verzoeken af te handelen. De helper voor priemgetalcontrole is privé in plaats van
als tool beschikbaar te zijn. De priemgetaltool accepteert startgetallen tot 1.000.000;
grotere waarden leveren een toolfout op. Bij negatieve invoer begint de zoekopdracht bij 2.
Elke aanvraag controleert maximaal 1.000 kandidaten en ondersteunt annulering, zodat
extreme invoer geen onbegrensde zoekopdracht kan veroorzaken.

De [Aspire](https://aspire.dev/get-started/what-is-aspire/) projecten
coördineren de lokale server en bieden een dashboard. Aspire is niet vereist
om de calculator rechtstreeks uit te voeren.

Met ontdekking kan een client ontdekken wat de server ondersteunt. De SDK verzorgt
de ontdekking en onafhankelijke verzoeken: elk verzoek bevat protocolgegevens en
de vereiste HTTP `Mcp-Method`/`Mcp-Name` headers. Een header is informatie
die aan een HTTP-verzoek is gekoppeld. Het huidige protocol brengt geen
sessie op verbindingsniveau tot stand.

## Bouwen en testen zonder Azure

Vanuit de hoofdmap van de repository:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

De tests controleren rekenkundige bewerkingen en gebruiken een officiële SDK-client via loopback-HTTP,
die op je computer blijft. Ze ontdekken de server, tonen alle
tools en roepen ze allemaal aan, en controleren fouten en HTTP-headers. Ze controleren ook cachevelden, die
beschrijven of een client een resultaat opnieuw mag gebruiken. De server biedt geen
resources of prompts.

De suite start `Calculator` rechtstreeks, start vervolgens de Aspire AppHost en
herhaalt de controles via het toegewezen HTTP-adres.

Als je een draagbare SDK gebruikt, stel je `DOTNET_HOST_PATH` in op het uitvoerbare bestand, `DOTNET_ROOT` in op de installatiemap en voeg je die map vooraan toe aan de omgevingsvariabele van het huidige proces: `PATH`. De onderliggende processen van Aspire roepen `dotnet`; `DOTNET_ROOT` op zichzelf selecteert niet het uitvoerbare SDK-bestand. Wijzig de systeembrede `PATH`.

Verwachte samenvatting:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Gebruik deze opdracht vanuit deze map om alleen de calculator uit te voeren, zonder Aspire:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Het standaardadres is `http://127.0.0.1:5058/mcp`. De server accepteert alleen
geconfigureerde lokale Host-namen en -adressen. Een `Origin` header identificeert het
schema, de host en de poort van de pagina die een browserverzoek heeft gestart. Een verzoek
kan `Origin`weglaten; als het verzoek deze opgeeft, moet die overeenkomen met het schema en
adres van het verzoek. Dit is een onbeveiligde lokale demo. Voeg voordat u deze op afstand implementeert
autorisatie en
een passend beleid voor toegestane origins toe. Stel `AllowedHosts` in op de hostnaam van uw implementatie
in plaats van `*`.

Houd de terminal open tijdens het testen en druk op Ctrl+C om de server te stoppen. Als
de poort bezet is, stop dan het andere proces of configureer een andere
loopbackpoort en gebruik diezelfde poort vervolgens in je client. Als de build meldt
dat er een SDK-fout is, controleer `dotnet --list-sdks` op de vereiste SDK.

## Start de server lokaal

1. Ga in een terminal naar de `04-PracticalImplementation/samples/csharp` map.
1. Voer de volgende opdracht uit om de server te starten:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Het `http` profiel heeft geen HTTPS-certificaat nodig. Als je in plaats daarvan het standaard `https` profiel wilt gebruiken, vertrouw dan eerst het .NET-ontwikkelcertificaat met `dotnet dev-certs https --trust`.

1. Open het Aspire-dashboard via de aanmeldlink die in de terminal wordt weergegeven.
   In de **Resources** lijst noteer je de URL van het eindpunt van `calc-mcp`. De poort
   kan afwijken van de poort van de zelfstandige server.

   ![Schermafbeelding van het Aspire-dashboard met de draaiende rekenmachine en het bijbehorende eindpunt.](../../../../../translated_images/nl/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Test Streamable HTTP met de MCP Inspector

Gebruik [Node.js 26.14.0](https://nodejs.org/) en de
[zelfgebouwde Inspector CLI](../../README.md#inspector-cli-setup). Met de
zelfstandige calculator actief, open een tweede PowerShell-terminal en configureer
`INSPECTOR_CLI` zoals beschreven in die installatie, en voer uit:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

De lijst bevat vijf tools; de primaire aanroep retourneert `[11,13,17,19,23]`.
Gebruik het daadwerkelijke dashboard-eindpunt en voeg `/mcp` toe als je Aspire test
in plaats daarvan. Als de verbinding mislukt, controleer dan of de server actief is en of de
poort overeenkomt.

## Test met GitHub Copilot Chat in VS Code

Terwijl de standalone server actief is, selecteer je de Copilot-harnas in VS Code.
Voer **Chat: Aangepaste instellingen openen**, selecteer **MCP-servers**, en **Server toevoegen**.
Kies een HTTP-server en voer `http://127.0.0.1:5058/mcp`. Kies de
workspace-root `.mcp.json` bestemming wanneer daarom wordt gevraagd, of **Globaal** >
**Copilot Globaal** voor je persoonlijke configuratie.

Je kunt deze vermelding ook toevoegen aan het `mcpServers` object in de hoofdmap van de werkruimte
`.mcp.json` of aan je Copilot-gebruikersconfiguratie. Behoud eventuele bestaande vermeldingen;
raadpleeg de [configuratiereferentie](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
voor bestandslocaties en configuratie-instructies:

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

De oudere `.vscode/mcp.json` maakt gebruik van het door de editor beheerde `servers` formaat voor
Lokale compatibiliteit; geschikte definities kunnen worden doorgestuurd naar Copilot, maar
de Copilot-harness leest dat bestand niet rechtstreeks.

Vraag in de chat om "3 priemgetallen na 6780" en keur de toolaanroep goed als
daarom wordt gevraagd. Controleer de geretourneerde waarden: de tool geeft vijf priemgetallen terug, dus
de assistent moet de eerste drie selecteren. Als de tool niet beschikbaar is, controleer
of de server actief is en bekijk de status van de server in **MCP-servers**.
Alleen een configuratie toevoegen bevestigt niet dat een toolaanroep werkt.
Je kunt ook om zeven priemgetallen na 111 vragen, of vragen hoe je 24 lolly's
gelijk kunt verdelen over drie kinderen, en bekijken welke tools de assistent gebruikt.

## Overweeg een Azure-implementatie

De lokale tests implementeren niets naar Azure en voeren geen live cloud-aanroepen uit. Implementatie
kan kosten met zich meebrengen. Configureer autorisatie voordat u deze demo openbaar
toegankelijk maakt en controleer het cloudgedrag afzonderlijk.

De meegeleverde `azure.yaml` beschrijft een Azure Container Apps-implementatie, maar
het lokale voorbeeld biedt geen authenticatie of autorisatie op afstand.
Publiceer het niet ongewijzigd en gebruik geen URL van een voorbeeldimplementatie als je eigen URL. Volg
de [checklist voor implementatie op afstand](../../README.md#secure-a-remote-deployment),
configureer en verifieer de toegangsbeperkingen en regel het opruimen van resources voordat je
resources inricht.

## Wat nu?

**Controle:** Geeft een HTTP-adres een aanroeper toestemming om deze tools te gebruiken? Nee.
HTTP vervoert de verzoeken; een server die op afstand toegankelijk is, moet ook
de aanroepers authenticeren en hun bewerkingen autoriseren.

De HTTP-server stelt rekenhulpmiddelen lokaal beschikbaar; HTTP alleen beveiligt
ze niet voor externe gebruikers. Keer terug naar de [lesoefening](../../README.md#exercise)
of ga verder naar [beste praktijken](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->