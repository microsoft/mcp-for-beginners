# MCP-serverimplementatie

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik CPython **3.13.17**, **mcp 2.3.0**, en de optionele Inspector **2.18.0**.
De [gedeelde broncode](../../../../11-MCPServerHandsOnLabs/solution/server.py) gebruikt de officiële SDK-klasse voor
hoog niveau `MCPServer` .
Trek 45–90 minuten uit, exclusief de installatie. Voltooi [lab 04](../04-Database/README.md)
en configureer de beperkte databaselogin om de echte client uit te voeren. Voor de
offlinetests van het protocol is alleen de [lokale installatie](../solution/README.md#run-without-external-services).

## Leerdoelen

- Bouw met de huidige officiële SDK een overzichtelijke MCP-server.
- Integreer verbindingspooling en expliciete foutafhandeling.
- Maak tools voor schemaverkenning en query-uitvoering.
- Beperk de RLS-context tot één bewerking.
- Voeg statuscontroles en observability toe.
- Test lokaal en maak verbinding met een compatibele VS Code-host.

## Bekijk de compositiewortels

De [serverfabriek](../../../../11-MCPServerHandsOnLabs/solution/server.py) accepteert een `Repository`, een
`Embedder`, en een vertrouwde `Principal`. De fabriek registreert vijf tools in een vaste volgorde.
De productiecode `main` maakt die afhankelijkheden aan binnen de levenscyclus van de SDK;
tests injecteren externe grenzen, maar gebruiken nog steeds de echte SDK-router.

De twee belangrijkste imports, overgenomen uit de geteste broncode, zijn:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` is gebonden aan een verzoek. Het biedt actuele protocolmetadata en MRTR
invoerreacties. Het is geen plek om een selectie van een gebruikers/store voor toekomstige
aanroepen te bewaren; bovendien zijn de helpers voor protocol-logmeldingen verouderd in
2026-07-28; log in plaats daarvan via de Python- `logging` module naar stderr.

`dependencies` in [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) opent en sluit de asyncpg-
pool, Entra-referentie en HTTP-client. Bij het opstarten worden superuser- en
`BYPASSRLS` runtime-rollen geweigerd. Volg [lab 04](../04-Database/README.md) om te controleren of
de rol ook geen eigenaar is en alleen de bedoelde machtigingen heeft.

## Ontdek de server voordat je tools aanroept

Voer [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py)uit, niet een verouderde initialisatiereeks.
De client gebruikt `Client(..., mode="2026-07-28")` en verstuurt expliciet
`client.session.send_discover("2026-07-28")` voordat `client.call_tool`.
De client valideert de reactie met `types.DiscoverResult.model_validate`, neemt dat resultaat over en
controleert of `client.session.protocol_version` is `2026-07-28`.
In SDK 2.3.0 laadt de vaste modus synthetische discovery vooraf: alleen
`client.session.discover()` aanroepen kan die cache retourneren zonder contact op te nemen met de
server. Door het verzoek expliciet te versturen, wordt daadwerkelijke ondersteuning door de server vastgesteld.

De SDK maakt gereserveerde metadata per verzoek aan en serialiseert Python-
snake_case velden naar protocolnamen. Succesvolle wire-responses bevatten
`resultType: "complete"`; MRTR-responses bevatten `resultType: "input_required"`.
Niet-ondersteunde versies mislukken met `-32022`, zoals de wire-test heeft vastgesteld.

Voeg geen verbindings-/sessie-initialisatieopties toe. Argumenten voor de store en de datum
horen bij elk verzoek. De app gebruikt bewust stdio voor een lokale oefening;
voor externe Streamable HTTP is een afzonderlijke
[autorisatiegrens](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Voer de applicatie uit

Voltooi eerst de [installatie](../solution/README.md) en richt een database in.
Voer vanuit `solution`deze map uit en lever vertrouwde omgevingswaarden aan:

```powershell
.\.venv\Scripts\python.exe client.py
```

Hiermee wordt de server als onderliggend proces gestart, wordt de server ontdekt en wordt het
Seattle-rapport opgevraagd voor `[2026-01-01, 2027-01-01)`. Met de synthetische seedgegevens
bevat het rapport een regenjas, twee stuks en een omzet van `"160.00"`. Bij fouten
faalt de client in plaats van een leeg "succesvol" resultaat af te drukken.

Als een andere host het proces moet starten, configureer die dan om `server.py`
met dezelfde virtuele omgeving uit te voeren. Druk niet handmatig banners of diagnostische
gegevens af naar stdout; het stdio-transport beheert stdout. Logging gebruikt stderr.

## Bekijk de status en fouten

`health(store_id)` autoriseert de store en controleert de database via hetzelfde pad met transactiescope als de datatools. Dit is geen openbaar, niet-geauthenticeerd
beheereindpunt.
retourneert tabel- `schema(store_id)` en/kolommetadata
die zichtbaar is voor de beperkte rol, niet de inhoud van klantgegevens.

Voer de offline protocoltests uit voordat je verbinding maakt met externe services:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

De tests voeren elke tool uit via de officiële SDK-routering en controleren onafhankelijk het onbewerkte
stdio-protocol. Ze bevestigen niet dat de live database gereed is.

## Oefenen

Volg de `sales_summary` decorator, het schema, de argumentvalidatie, de controle van de principal
en de repository-aanroep, en bekijk het geserialiseerde resultaat. Voer vanuit `solution`deze map de
bestaande test voor ongeldige verzoeken uit:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Bekijk de test voor het datumbereik en controleer of de test bevestigt dat er geen afhankelijkheden worden aangeroepen.
Vergelijk een toolfout met een protocolfout voor een niet-ondersteunde revisie.

Controleer je begrip: een ongeldig datumbereik is een toolfout; een niet-ondersteunde
protocolversie wordt bij de protocolgrens afgewezen met `-32022`.

## Wat je hebt geleerd

De SDK verzorgt de protocolmechanismen; applicatiecode verzorgt afgebakende
bewerkingen en autorisatie. [Vorige: databaseontwerp](../04-Database/README.md) |
[Volgende: toolontwikkeling](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->