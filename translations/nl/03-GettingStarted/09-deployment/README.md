# MCP-servers uitrollen

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Gemiddeld. **Geschatte planning:** 60–120 minuten, exclusief installatie
en provisioning. **Voorwaarde:** [Testen](../08-testing/README.md) en de
beveiligingsfase die wordt beschreven in [het leertraject](../README.md#your-learning-path).

**Reis:** [Vorige: Testen](../08-testing/README.md) |
[Volgende: Praktische implementatie](../../04-PracticalImplementation/README.md).

Verpak een actuele MCP-server voordat je een hostingplatform kiest. Een pakket
upgrade alleen is niet genoeg: geïmplementeerde clients moeten moderne discovery gebruiken en
bij elke aanroep requestmetadata en HTTP-routeringsheaders verzenden.

## Leerdoelen

- Kies tussen een lokaal subprocess en een netwerkservice.
- Verpak een ingecheckte, actuele server in een container.
- Bepaal welke autorisatie- en netwerkbeveiligingsmaatregelen nodig zijn voordat je deze in de cloud implementeert.

## Lokale subprocessen

Een stdio-host start de server zelf. Bouw de
[eerste server in TypeScript](../01-first-server/solution/typescript/README.md)
met Node.js 26.14.0 LTS:
Voer deze opdrachten uit vanuit `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Configureer de host om te starten `node` met het absolute pad naar `build/index.js`.
Gebruik een host die ondersteuning biedt voor `2026-07-28`; aangepaste clients moeten die revisie vastpinnen.
Zet opstartdiagnostiek niet op stdout.

## Lokale HTTP-containers

Gebruik de in de repository opgenomen [Java-rekenmachine](../samples/java/calculator/README.md),
die moderne MCP implementeert in plaats van een niet-gerelateerde verouderde weerserver.
De Dockerfile bouwt met Java 25 en Maven 3.9.16.

Van `03-GettingStarted/samples/java/calculator`, voer uit:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

Met de adresoverride kan de service verkeer ontvangen **binnen de container**.
De hostpoort blijft uitsluitend toegankelijk via loopback. Wijzig de binding van de hostpoort niet naar
`0.0.0.0` of publiceer deze niet op internet: deze lokale calculator is geen
geauthenticeerde externe service.

Connect Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

Modern Streamable HTTP gebruikt zelfstandige POST-verzoeken, niet `/sse`,
`initialize`, sessie-ID's of een zelfstandige GET-notificatiestroom. De SDK
stelt in `MCP-Protocol-Version`, `Mcp-Method`, en, voor benoemde bewerkingen,
`Mcp-Name`, in overeenstemming met de JSON-RPC-body.

## Cloudimplementatie

Containerservices, Kubernetes en geschikte serverlessplatforms kunnen hetzelfde protocol hosten
Voordat u dit lokale voorbeeld beschikbaar stelt, implementeert en verifieert u:

1. HTTPS en autorisatie volgens de
   [huidige autorisatievereisten](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Exacte beleidsregels voor vertrouwde Host- en Origin-waarden voor het geïmplementeerde endpoint.
1. Geheime opslag, validatie van de tokenaudience en autorisatie bij elke bewerking.
1. Aanvraaglimieten, annulering, time-outs, healthchecks en logging naar stderr of telemetrie.
1. Gedeelde duurzame opslag voor expliciete applicatiehandles wanneer dat nodig is, met
   binding aan de aanroeper, vervaldatum en autorisatie per bewerking.

Gebruik protocolsessies niet als identiteit of autorisatie. Configureer de
client voor het uitgerolde `/mcp` endpoint en controleer discovery, elke aangeboden
tool, afwijzing van routingheaders en de fout voor een niet-ondersteunde versie `-32022`.

**Validatielimieten:** lokale Java-protocoltests worden uitgevoerd zonder cloudresources.
Het bouwen van Docker-images, platforminrichting, openbare ingress en live-
cloudauthorisatie moeten nog in uw omgeving worden gecontroleerd.
Geen cloudimplementatie of het aanmaken van factureerbare resources maakt deel uit van deze oefening.

## Probleemoplossing

Als de lokale container niet kan starten, controleer dan de uitvoer van Docker en of poort
8080 al in gebruik is. Als Inspector geen verbinding kan maken, controleer dan of de container
actief is en of de hostpoort aan loopback is gebonden.

## Controleer je begrip

1. Waarom koppelt het container­voorbeeld de hostpoort aan `127.0.0.1`?
2. Is een MCP-protocolsessie een authenticatiemechanisme?

De loopbackbinding beperkt de toegang vanaf andere hosts. Protocollsessies zijn geen
authenticatiemechanisme; pas in plaats daarvan autorisatie toe op elke bewerking.

## Samenvatting

Voer lokale servers uit met beperkte blootstelling en verifieer transport- en autorisatie
controles voordat u een server implementeert voor externe toegang.

## Aanvullende bronnen

- [Overzicht van Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)
- [Transportvereisten voor MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Aanbevolen beveiligingsprocedures voor MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Wat nu?

Ga verder naar [praktische implementatie](../../04-PracticalImplementation/README.md).
Verken voor een optionele verdieping [geavanceerde serveronderwerpen](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->