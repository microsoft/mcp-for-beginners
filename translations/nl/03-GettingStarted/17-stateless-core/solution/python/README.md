# Statusloze kern in Python

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Leer discovery, metadata per aanroep, expliciete handles en autorisatie tussen
replica's. Lees de [les en waarschuwing over identiteiten die alleen lokaal gelden](../../README.md)
voordat je de HTTP-modus uitvoert.

## Vereisten en installatie

Gebruik Python 3.13.17. Maak in deze map een virtuele omgeving en activeer die,
installeer vervolgens exact deze vastgepinde versies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Op macOS//Linux activeer je met `source .venv/bin/activate` in plaats daarvan.
De vastgepinde versies zijn MCP SDK 2.3.0, Uvicorn 0.54.0 en httpx2 2.17.0.
De minimale ondersteunde SDK-versie is 2.0.0; 2.3.0 is de versie die deze repository gebruikt.

## Voer uit

```powershell
python -W error client.py
```

Verwacht de ontdekking van `2026-07-28`, de afwijzing van de opzettelijk niet-ondersteunde
versie (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`, en
`Documents: guide`. Beide STDIO-aanroepen melden replica `stdio`.

Laat voor HTTP deze server actief:

```powershell
python -W error server.py --http
```

Voer dit uit in een andere terminal met dezelfde omgeving:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Verwacht verschillende replica's bij het aanmaken en voortzetten, plus `Documents: guide`.
Stop de server met Ctrl+C.

De gateway stuurt antwoordchunks direct door, inclusief abonnements-
bevestigingen. Alleen `subscriptions/listen` heeft geen leestime-out; gewone
aanroepen behouden een upstream-time-out van vijf seconden. De gateway sluit de upstream-respons
wanneer de downstream-stream eindigt. Zie [les 3.19](../../../19-subscriptions/README.md)
voor wijzigingsgebeurtenissen en opnieuw luisteren; de catalogus van deze verzameling verandert niet.
De expliciet opgegeven serverversie levert de aanbevolen metadata voor de responsidentiteit.
Die identiteit vervangt nooit het onderwijsreferentiegegeven.

## Controleren

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Verwacht vijf geslaagde tests en twee vermelde tools. De tests starten en stoppen hun
eigen servers. De herkomst van de API en de beperkingen van het bewijsmateriaal staan in [de les](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->