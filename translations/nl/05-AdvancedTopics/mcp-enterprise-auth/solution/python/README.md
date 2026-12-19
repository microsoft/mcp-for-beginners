# Enterprise-authenticatie in Python

> Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Voer gebruikersdelegatie, de uitbreiding voor clientreferenties en Enterprise-Managed
Authorization uit met een lokale IdP, een lokale MCP-autorisatieserver en twee
lokale MCP-servers. Lees eerst het [overzicht van de les](../../README.md) .

> [!CAUTION]
> Dit zijn lesfixtures, geen productiecode. Ze ondertekenen tokens met
> tijdelijke ES256-sleutels die in het geheugen worden gegenereerd, gebruiken een vaste klok en leiden
> ‘HTTP’-verzoeken om via functieaanroepen. Ze publiceren geen JWKS, roteren geen
> sleutels, slaan geheimen niet veilig op en openen geen socket. Gebruik bij echte implementaties je identiteitsprovider en
> de OAuth-ondersteuning van de MCP SDK.

## Vereisten en installatie

Gebruik Python 3.13.17. Voer in deze map het volgende uit:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Activeer op macOS/op Linux met `source .venv/bin/activate` in plaats daarvan.
De enige vastgezette versie is MCP SDK 2.3.0. Deze installeert ook PyJWT en `cryptography`, die
de fixtures gebruiken om tokens te ondertekenen. Installeer ook
`"pytest>=9.2.0,<10"`om de tests met pytest uit te voeren. De `unittest` runner uit de standaardbibliotheek werkt ook.

## Uitvoeren

```powershell
python -W error demo.py
```

De demo voert acht scenario's uit en drukt één JSON-rapport af. Het rapport
bevat nooit een token. Vergelijk het met de
[verwachte uitvoer](../../README.md#expected-output).

Voer het volgende uit om de HTTP-transcripten in `../../transcripts`opnieuw te genereren:

```powershell
python -W error demo.py --write-transcripts
```

Een test vergelijkt de vastgelegde transcripten met nieuwe uitvoer. Genereer ze dus opnieuw
wanneer je een fixture wijzigt.

## Verifiëren

```powershell
python -W error -m pytest -q
```

Of, zonder pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Verwacht 33 geslaagde tests. Ze hebben geen netwerk nodig: één test schakelt sockets uit en
voert elk scenario uit. Elke test eindigt met een audit die elk uitgegeven of
geaccepteerd token controleert aan de hand van limieten uit de configuratie. Daardoor faalt
de test die een flow uitvoert als die de toegang verruimt. Zie
[Het gedrag verifiëren](../../README.md#verify-the-behavior) voor de tests die aan
elk criterium zijn gekoppeld.

## Inhoud van deze map

| Bestand | Functie |
| --- | --- |
| `idp.py` | Enterprise IdP. Meldt gebruikers aan en wisselt vervolgens een ID-token in voor een ID-JAG (RFC 8693) onder groepsbeleid. |
| `authorization_server.py` | MCP-autorisatieserver met een issuer die een pad bevat. Ondersteunt `authorization_code` met PKCE, `refresh_token`, `client_credentials`, en de JWT-bearergrant voor ID-JAG's. Geeft standaard geen refresh-tokens uit, tenzij dit is geconfigureerd. |
| `resource_server.py` | HTTP-laag van de MCP-server. Controleert `typ`, `iss`, `aud`, de scope en de `Mcp-Method` en `Mcp-Name` headers, en levert metadata voor beschermde resources. |
| `discovery.py` | Bouwt metadata-URL's in de SEP-2351-volgorde op en controleert de metadata `issuer`. |
| `client.py` | De drie clients: gebruikersdelegatie, service en EMA-agent. Ook de RFC 9207-controle, onderhandelingsuitbreiding, fallback en referenties die aan een issuer zijn gekoppeld. |
| `world.py` | Verbindt de partijen in één wereld in het geheugen, leidt verzoeken om op basis van host en pad en weigert elke host die niet van deze toepassing is. |
| `tokens.py` | Hulpfuncties voor het ondertekenen en verifiëren van JWT's, uitsluitend voor educatieve doeleinden. |
| `wire.py` | Kleine HTTP-achtige aanvraag- en antwoordtypen. |
| `asgi.py` | Een ASGI-adapter waarmee de OAuth-providers van de MCP SDK de fixtures in-process kunnen aanroepen. |
| `demo.py` | Voert de scenario's uit, drukt het rapport af en maakt de transcripten. |
| `test_enterprise_auth.py` | De tests. |

## Een andere fixture-instelling uitproberen

`world.build_world()` accepteert keywordargumenten waarmee je telkens één ding kunt wijzigen.
Schakel bijvoorbeeld het ID-JAG-profiel uit in de metadata van de autorisatieserver
en geef de EMA-agent een fallback-client. Voer dit uit vanuit deze map:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Verwachte uitvoer:

```text
200 ['fallback:authorization_code']
```

Zonder `fallback=`gooit de agent een fout `ExtensionUnavailable` voordat deze een tokenverzoek verstuurt. Lees
in `build_world` voor de andere instellingen, zoals `world.py` zoals
en `metadata_location`, `issue_refresh_tokens`, `include_iss`, en
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->