# Praktische Python-server en -client

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik CPython `3.13.17`, de officiële `mcp` SDK `2.3.0`en pytest `9.2.0`.
Dit is een optie in de [praktische implementatieles](../../README.md):
reken voor de les op 60–120 minuten, exclusief installatie en downloads. Je
moet vertrouwd zijn met het uitvoeren van Python en tools en resources begrijpen.
Je voert de client uit, volgt een toolaanroep en maakt onderscheid tussen een prompt en een
modelreactie.
Een SDK is een bibliotheek voor het bouwen van een MCP-applicatie. Een resourcetemplate
beschrijft een reeks resourceadressen, zoals `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) biedt deze functies:

| Type | Naam of URI | Doel |
| --- | --- | --- |
| Tool | `completion` | Geef een gesimuleerd antwoord terug van `demo-model` |
| Tool | `add` | Tel twee gehele getallen op |
| Resource | `models://` | Beschrijf het lokale demonstratiemodel |
| Resourcetemplate | `greeting://{name}` | Geef een persoonlijke begroeting terug |
| Prompt | `review_code` | Stel een prompt voor codebeoordeling samen |

Er wordt geen modelaanbieder benaderd. Temperatuur- en tokenparameters zijn
illustratieve invoer, geen bewijs van daadwerkelijke modelgeneratie of gebruik.
Tokens zijn tekstdelen die door een model worden gebruikt; temperatuur beïnvloedt doorgaans
hoe gevarieerd de reacties van een model zijn. Geen van beide instellingen verandert deze simulatie.

## Installeren en uitvoeren

Vanuit deze map, met de beoogde Python-interpreter:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) start en sluit een eigen server-subproces met dezelfde
Python-interpreter. Start geen andere server in een aparte terminal.
De uitvoer is JSON met de ontdekte versie, toolnamen, som, `12`,
gesimuleerde voltooiing, modelbeschrijving, begroeting en beoordelingsprompt.
Zoek bijvoorbeeld naar `"sum": "12"` en `"greeting": "Hello, MCP Explorer!"`.

Als activeren wordt geblokkeerd, voer dan
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
uit en `.\.venv\Scripts\python.exe client.py` zonder te activeren. Gebruik die
zelfde interpreter voor de onderstaande tests. Als een import mislukt, controleer dan of de
installatie is geslaagd voor de interpreter waarmee de client wordt uitgevoerd.

**Windows-beperking:** De ontdekking liep tijdens tests vast met Python
`3.13.14` en `mcp` `2.3.0`. De bovenstaande instelling zorgt ervoor dat de client geen uitvoer buffert, maar de
SDK geeft `PYTHONUNBUFFERED` niet door aan het server-subproces. Configureer expliciet
om dat proces `env={"PYTHONUNBUFFERED": "1"}` geen uitvoer te laten bufferen in
`StdioServerParameters` of voeg `-u` toe vóór het serverscript in de Python-
argumenten. Geen van beide wijzigingen is een geverifieerde oplossing voor de time-outs bij paginering.

Configureer `python server.py`.
zodat een andere stdio-client de server kan starten. Als je die opdracht rechtstreeks uitvoert, wacht deze op MCP-berichten via standaard
invoer/uitvoer (stdio). Serverlogboeken gaan naar standaardfout (stderr), nooit naar
standaarduitvoer (stdout), die protocolberichten bevat. Dit voorbeeld heeft geen externe
luisteraar of OAuth. OAuth is een framework voor het verlenen van toegang tot
services.

## Ontdekking met het huidige protocol begrijpen

Met ontdekking kan een client nagaan wat de server ondersteunt. De client selecteert
`mode="2026-07-28"` zodat deze niet stilzwijgend een oudere versie kan gebruiken. In SDK
wordt bij het selecteren van een versie ook een lokaal ontdekkingsresultaat vooraf ingevuld `2.3.0`. In SDK
kan aanroepen `session.discover()` op zichzelf dat opgeslagen resultaat teruggeven
zonder de server iets te vragen. Om de daadwerkelijke server te controleren, stuurt de client
`session.send_discover`, valideert deze het antwoord, controleert de aangeboden versie
en gebruikt vervolgens dat antwoord.

Volgende verzoeken bevatten de protocolversie en clientmetadata,
informatie waarmee de client wordt geïdentificeerd. Er is geen `initialize` /
`notifications/initialized` uitwisseling in deze moderne werkwijze.

## De tests uitvoeren

```powershell
python -m pytest -q tests
```

De vijf controles starten echte SDK-servers, testen alle functies, wijzen
niet-ondersteunde modellen en ongeldige argumenten af, voeren beide gedocumenteerde clients uit
en controleren de metagegevens van ruwe stdio-resultaten en fouten voor niet-ondersteunde versies.
De suite omvat ook de
[paginatieserver en -client](../../pagination/README.md), met daarin alle
pagina's, verouderde en ongeldige cursors en ontbrekende resources.

## De server inspecteren

Volg de [installatie van de Inspector CLI](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Houd de virtuele omgeving actief, zodat Inspector dezelfde interpreter
en geïnstalleerde SDK start.

## Controleren en verdergaan

Zoek `add` in [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) en de aanroep ervan in [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Waarom is `review_code` op zichzelf geen codebeoordeling? Deze geeft een prompt terug; er wordt geen
model aangeroepen.

De client ontdekt de server en gebruikt de tools, resources en prompt ervan.
Het voltooiingsantwoord is gesimuleerd en niet door een model gegenereerd. Ga terug naar
de [lesoefening](../../README.md#exercise) of probeer
[paginering](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->