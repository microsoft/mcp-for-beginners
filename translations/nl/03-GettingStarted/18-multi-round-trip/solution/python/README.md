# Invoer met meerdere roundtrips in Python

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Leer terug te geven `input_required`, de status te beschermen, een beslissing van de gebruiker te verkrijgen en
opnieuw te proberen met een exacte echo van de status. Lees de
[identiteit en grenzen voor opnieuw afspelen van de les](../../README.md#protect-continuation-state).

## Vereisten en installatie

Gebruik Python 3.13.17. In deze map:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Op macOS//Linux activeer je met `source .venv/bin/activate` in plaats daarvan.
De vastgezette versies zijn MCP SDK 2.3.0, Uvicorn 0.54.0 en httpx2 2.17.0.
De minimale ondersteunde SDK-versie is 2.0.0; dit voorbeeld gebruikt de nieuwere versie die de repository vereist.

## Voer uit

```powershell
python -W error client.py
```

Verwacht `input_required: original request has ended`. Typ `brief` wanneer daarom wordt gevraagd en verwacht vervolgens
Typ wanneer daarom wordt gevraagd en verwacht vervolgens `complete: brief note about MCP`. Herhaal met `decline`
of `cancel`; verwacht geen notitie. De client geeft nooit automatisch toestemming.

Laat voor HTTP deze server actief:

```powershell
python -W error server.py --http
```

Voer dit in een andere terminal met dezelfde omgeving uit:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

De interactie is hetzelfde. Stop de server met Ctrl+C.

## Voer het URL-moduslab uit

`url_server.py` biedt `demo_forecast`, waarmee op
een eigen loopbackpagina een verzonnen API-sleutel wordt verzameld. `url_client.py` toont de exacte URL, vraagt om toestemming voordat de browser wordt geopend, haalt de URL zelf nooit op en probeert de oorspronkelijke aanroep opnieuw
voor de uitkomst. Lees eerst de
voor de uitkomst. Lees eerst de
[stapsgewijze uitleg van de les](../../README.md#ask-in-the-browser-without-exposing-credentials)
eerst.

```powershell
python -W error url_client.py
```

Typ `open`, meld je op de pagina aan als `local-process`, voer een sleutel in, zoals
`demo-key-12345`, en druk vervolgens op Enter in de terminal. Verwacht
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Typ `decline` in plaats daarvan om
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Voeg `--no-browser` toe om de URL af te drukken in plaats van een browser te openen.

Laat voor HTTP `python -W error url_server.py --http` actief en voer vervolgens uit:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Meld je op de pagina aan als `local-alice`, de identiteit die deze client verstuurt.

Beide clients wijzen een `resultType` die ze niet herkennen af, in plaats van die als voltooid te beschouwen; zie
als voltooid te beschouwen; zie
[Controleer resultType voordat je handelt](../../README.md#check-resulttype-before-you-act).

## Controleren

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Verwacht vijf geslaagde protocoltests, `Ran 27 tests` waarvan `OK` voor de URL-modus
en `resultType` tests, en de `preview_note` tool. Tests starten en stoppen
hun eigen servers en wachten tot elke HTTP-server antwoordt voordat ze beginnen.
Inspector controleert de ontdekking; de SDK-clienttests oefenen de volledige roundtrip.
Zie [API-bronnen en onderbouwing](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->