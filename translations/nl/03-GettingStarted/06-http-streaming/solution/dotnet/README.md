# .NET Streamable HTTP-server

Deze les is gericht op [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) met de officiële C# SDK 2.4.1.

Voer een lokale calculatorserver uit via Streamable HTTP.

## Wat je leert

Ontdek en roep de opteltool van een HTTP-server aan.

## Vereisten

Gebruik de [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) en [Node.js 26.14.0 LTS](https://nodejs.org/) (voor Inspector 2.18.0).
Voer de onderstaande opdrachten uit vanuit deze map.
Bekijk de [les over Streamable HTTP](../../README.md).

De SDK verwerkt staatloze verzoeken met `server/discover`, versie- en capabilitymetadata per verzoek en `resultType` velden. Huidige HTTP-clients sturen `Mcp-Method` en, voor toolaanroepen, `Mcp-Name`; er is geen initialisatiehandshake of protocolsessie.

## -1- Installeer de afhankelijkheden

```bash
dotnet restore
```

## -2- Voer het voorbeeld uit

```bash
dotnet run
```

De server luistert standaard op `127.0.0.1:3001` en biedt MCP via Streamable
HTTP op `/mcp`. De standaard-Host-allowlist staat alleen loopbacknamen en
adressen toe. Verzoeken zonder een `Origin` header worden geaccepteerd; een opgegeven
`Origin` moet exact overeenkomen met het schema en de autoriteit van het verzoek. Deze lokale
demo heeft geen authenticatie. Voeg HTTPS en autorisatie toe en configureer
`AllowedHosts` voor de hostnaam van uw implementatie voordat u deze extern beschikbaar maakt.

## -3- Test het voorbeeld

Start een aparte terminal voordat u onderstaande opdracht uitvoert ((controleer of de server nog actief is)).

Open, terwijl de server in één terminal actief is, een andere terminal en voer de volgende opdracht uit:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Hiermee wordt een webserver gestart met een visuele interface waarmee u het voorbeeld kunt testen.

> Selecteer **Streamable HTTP** als transporttype en stel de URL in op `http://127.0.0.1:3001/mcp`.

Zodra de server is verbonden: 

- probeer de tools op te sommen en voer `add_numbers`uit; met argumenten 2 en 4 moet het resultaat 6 zijn.

> [!NOTE]
> De C# methode heet `AddNumbers`; de MCP C# SDK publiceert deze in snake_case als `add_numbers`.

### Testen in CLI-modus

U kunt deze rechtstreeks in CLI-modus starten door de volgende opdracht uit te voeren:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

De lijst moet `add_numbers` met gehele getallen als invoer bevatten `a` en `b`. Volledige
antwoorden bevatten ook `resultType`, `ttlMs`, en `cacheScope`.

Typ het volgende om een tool aan te roepen:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Het toolresultaat moet `3`.

> [!TIP]
> Lees meer over de [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Geautomatiseerde protocoltest

Volg vanuit een volledige kloon van de repository [de .NET-testinstructies](../../../tests/dotnet/README.md). De testsuite controleert de ontdekking, het opsommen van tools, `add_numbers`, fouten bij niet-ondersteunde versies, HTTP-metagegevensheaders, het ontbreken van protocolsessies en het afwijzen van niet-vertrouwde origins, niet-vermelde hosts en zelfstandige GET-streams.

Als uw npm-register de vastgepinde Inspector-release niet bevat, leggen de gekoppelde
testinstructies uit hoe u deze vanuit de broncode bouwt. Behoud
`--protocol-era modern` om de verouderde standaardinstelling van de CLI te vermijden.

## Probleemoplossing

Als Inspector geen verbinding kan maken, controleer dan of de server op poort 3001 actief is en
of u Streamable HTTP hebt geselecteerd met het hierboven weergegeven eindpunt.

## Test je kennis

Verifieert deze loopbackdemo de identiteit van aanroepers? Nee. Voeg passende autorisatie
en implementatiecontroles toe voordat u deze extern beschikbaar maakt.

## Samenvatting

De lokale server verwerkt calculator-toolaanroepen via Streamable HTTP.

## Wat nu

Ga verder met [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->