# Eerste MCP-server in Python

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bouw een lokale server die rekenkundige tools en een begroetingsresource aanbiedt.
De server gebruikt standaardinvoer en -uitvoer (stdio) om gestructureerde
JSON-RPC-berichten met een client uit te wisselen.

## Wat je leert

Start een stdio-server en verbind een client met de tools en resource ervan.

## Vereisten

Gebruik CPython **3.13.17** en de officiële Python SDK **mcp==2.3.0**.

## Instellen en uitvoeren

Maak en activeer vanuit deze map een virtuele omgeving:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Activeer deze op macOS of Linux met `source .venv/bin/activate` in plaats daarvan.
De server wacht op JSON-RPC op stdin; een inactieve terminal is te verwachten.
Druk op Ctrl+C om de server te stoppen. Open een tweede terminal om de voorbeeldclient uit te proberen,
activeer dezelfde virtuele omgeving en voer het volgende uit vanuit deze map:

```sh
python ../../../02-client/client_example_python.py
```

De client start zijn eigen server, ontdekt deze en roept `add` en `subtract`,
en leest `greeting://World`. De uitvoer bevat resultaten `8` en `6` en de
begroeting `Hello, World!`. Het serverpad wordt onafhankelijk van je
huidige map bepaald. Stop de eerste server afzonderlijk wanneer je klaar bent.

## Wat je leert

`MCPServer` leidt toolschema's af uit typehints en registreert een dynamische
resourcetemplate. Een schema beschrijft de verwachte invoer van een tool; een resource
template bevat een variabele, zoals `{name}` in `greeting://{name}`Een type
zoals `a: int`hint, declareert het verwachte Python-waardetype. De SDK regelt
ontdekking, metagegevens van aanvragen (informatie die bij een aanvraag hoort), en fouten.
Er is geen aangepaste adapter voor protocolstreams of initialisatiehandshake nodig.

Volg vanuit de hoofdmap van de repository de
[gedeelde Python-testinstructies](../../../tests/python/README.md).
Deze testen de daadwerkelijke stdio-server, beide tools, de resourcetemplate,
ongeldige argumenten, deterministische lijsten, hints voor caching en niet-ondersteunde versies.

Bronpatroon: [eerste stappen met de officiële SDK](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Problemen oplossen

Als de client `mcp`niet kan importeren, activeer dan de omgeving waarin je
de vereisten hebt geïnstalleerd. Als de server niets lijkt te doen, is dat te verwachten totdat een client
een aanvraag via stdio verstuurt.

## Controleer of je het begrijpt

Heeft de voorbeeldclient de server nodig die je in de eerste terminal hebt gestart?
Nee. De client start zijn eigen serverproces.

## Samenvatting

De server biedt via stdio rekenkundige tools en een begroetingsresource aan.

## Volgende stap

Ga verder met [je eerste client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->