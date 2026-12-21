# Voorbeeld: Basis Host

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Een lokale referentiehost die verbinding maakt met actuele MCP-servers en
tool-UI's weergeeft via een iframe-sandbox met een afzonderlijke origin. Het is geen beveiligingsgrens in productie
voor willekeurige niet-vertrouwde applicaties.

Deze basis host kan ook worden gebruikt om MCP Apps te testen tijdens lokale ontwikkeling.

## Wat je leert

Verbind de host met een lokale appserver en onderzoek hoe deze een toolinterface weergeeft.

## Vereisten

Gebruik Node.js 26.14.0 LTS en een browser. Begin met een volledige kloon van de repository en
bekijk de [MCP Apps-les](../../../README.md).

## Belangrijke Bestanden

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - React-host
  voor toolselectie, parameters en iframebeheer.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Buitenste
  iframeproxy met validatie en bidirectionele berichtdoorgifte.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Serververbinding,
  toolaanroepen en AppBridge-configuratie.

## Aan de Slag

Voer `npm test` uit voor de regressiecontrole van het thema met Vitest 4, en
`npm run build` om beide hostpagina's te typechecken en te bundelen.
Bouw en start eerst de [App-server](../../../code/typescript/README.md).
Start vervolgens vanuit deze map de host:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Standaard maakt de host verbinding met `http://127.0.0.1:3001/mcp` met vastgezette
`2026-07-28` ontdekking, zonder SSE of legacy-terugval. Beide hostpoorten
8080 en 8081 moeten vrij zijn. De servers binden uitsluitend aan `127.0.0.1` en weigeren
niet-vermelde Hosts en Origins. Configureer andere MCP-eindpunten met een JSON
array in `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

Selecteer in de browser de server en `get-time` tool, selecteer vervolgens **Aanroepen
tool**. Controleer de geretourneerde tijdstempel en de gerenderde interface; de tijdstempel
varieert.

## Architectuur

Dit voorbeeld gebruikt een sandboxpatroon met twee iframes om de UI te isoleren:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Waarom twee iframes?**

- De buitenste iframe draait op een afzonderlijke origin (port 8081), waardoor directe
  toegang tot de host wordt voorkomen.
- De binnenste iframe ontvangt HTML via `srcdoc` en wordt beperkt door sandbox-
  attributen.
- Berichten lopen via de buitenste iframe, die ze valideert en doorstuurt.

Scheiding van origins en sandboxbeperkingen beperken de toegang tot de DOM van de host.
Controleer berichtvalidatie, CSP, toegestane brondomeinen en autorisatie,
en de implementatieconfiguratie voordat je externe app-inhoud vertrouwt.

## Probleemoplossing

Als de host geen verbinding kan maken, controleer dan of de applicatieserver actief is op
`http://127.0.0.1:3001/mcp` en of poort 8080 en 8081 vrij zijn.
Als de interface niet verschijnt, inspecteer dan het resultaat van de tool en bouw de app
serverinterface opnieuw op.

## Controleer je begrip

Vervangen iframe-beperkingen de beoordeling van de beveiligingsmaatregelen van een app? Nee.
Controleer ook de berichtvalidatie, machtigingen en implementatie-instellingen.

## Samenvatting

De host maakt verbinding met een MCP-server en geeft de gekoppelde app-resource weer.

## Wat nu

Terug naar de [les over MCP Apps](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->