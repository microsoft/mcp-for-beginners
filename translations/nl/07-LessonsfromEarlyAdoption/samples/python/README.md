# Voer de illustratieve scenario's uit

Deze lokale toepassing demonstreert het ophalen van referenties voor klantenondersteuning,
het ophalen van trainingscasussen in de gezondheidszorg en financiële berekeningen via de
officiële MCP Python SDK. Alle fixtures zijn verzonnen. Er wordt geen model aangeroepen,
geen ticket verstuurd, geen elektronisch patiëntendossier geopend (EPD), geen financiële
beslissing genomen en geen externe service gebruikt.

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dit is de lokale oefening bij [Lessen uit vroege adoptie](../../README.md).
Trek 10–15 minuten uit om deze uit te voeren en te bekijken, exclusief de installatie van Python en
het downloaden van afhankelijkheden.

De bovenliggende les legt stdio, JSON-RPC, schema's en andere MCP-termen uit.
In Python registreert een decorator een functie bij de server, en een Pydantic-
model beschrijft en valideert gestructureerde gegevens.

## Leerdoelen

- Voer de client uit en identificeer de resultaten van de drie synthetische tools.
- Leg uit waarom de opgehaalde prompt op zichzelf geen menselijke beoordeling afdwingt.

## Vereisten

- Python 3.10 of hoger; de voorbeeldbasis is CPython `3.13.17`.
- `mcp==2.3.0`, vastgezet in `requirements.txt`.
- `pytest==9.2.0` voor tests, vastgezet in `requirements-test.txt`.

SDK- en protocolversies zijn afzonderlijk.

## Installeren en uitvoeren

Open een terminal in de hoofdmap van de repository en ga vervolgens naar de voorbeeldmap:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

In PowerShell op Windows:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

Op macOS of Linux, ga naar `07-LessonsfromEarlyAdoption/samples/python`,
gebruik `python3` om de omgeving aan te maken, voer uit `export PYTHONUNBUFFERED=1`, en
vervang `.\.venv\Scripts\python.exe` door `./.venv/bin/python`.
Er zijn geen inloggegevens vereist. De client start en sluit een stdio-
subproces; er blijft geen netwerkservice luisteren.

Bij een geslaagde uitvoering geeft de client JSON met onder meer deze waarden
terug:

| Veld | Verwachte waarde |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

De testopdracht moet eindigen met een niet-nul aantal geslaagde tests en zonder
fouten. De client roept de drie tools aan, leest de resource en haalt
de beoordelingsprompt op in één uitvoering; er wordt geen model aangeroepen.

Voer `server.py` rechtstreeks alleen uit wanneer je een stdio-MCP-client koppelt. Het wacht op
JSON-RPC via stdin; het is geen interactieve terminaltoepassing. Druk nooit
diagnostische informatie af naar stdout, want die stream bevat protocolberichten.

## Problemen oplossen

- **Python wordt niet gevonden:** Installeer Python en open de terminal opnieuw; gebruik
  `python --version` (of `python3 --version` op macOS/Linux) om dit te controleren.
- **Een afhankelijkheid kan niet worden geïnstalleerd:** Controleer de netwerkverbinding en de beschikbaarheid van het
  pakket en voer de installatieopdracht vervolgens opnieuw uit in de voorbeeldmap. De
  requirements-bestanden leggen directe afhankelijkheden vast, maar niet alle transitieve pakketten.
- **Een module wordt niet gevonden:** Voer zowel de installatie- als de clientopdracht uit met de Python-interpreter van de
  virtuele omgeving, niet met de systeeminterpreter.
- **Het lijkt alsof de server wacht:** Stop een rechtstreeks gestarte `server.py` met
  Ctrl+C en voer `client.py` in plaats daarvan uit. De server verwacht protocolberichten via
  stdin, niet getypte opdrachten.
- **`server/discover` loopt vast:** Controleer of `PYTHONUNBUFFERED=1` is ingesteld in de
  terminal en probeer de client opnieuw. Het is niet bekend of dit helpt: de SDK geeft
  die variabele niet door aan het server-subproces en er zijn ook time-outs opgetreden
  terwijl de variabele was ingesteld. Blijft het probleem bestaan, noteer dan de volledige foutmelding, de Python-versie
  en de geïnstalleerde pakketversies. Niet vastgezette transitieve afhankelijkheden kunnen
  per installatie verschillen.
- **Een test mislukt of de uitvoer wijkt af:** Controleer de Python- en geïnstalleerde SDK-
  versies en lees de gemelde foutmelding.

## De implementatie bekijken

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) registreert tools, een resource en een prompt met
`MCPServer` decorators. Pydantic-modellen genereren gestructureerde schema's voor tooluitvoer.
Python- `Literal` typen beperken de invoer voor ondersteuning en gezondheidszorg tot specifieke
waarden; schema's met decimale tekenreeksen begrenzen financiële invoer. De server retourneert
expliciete toolfouten bij ongeldige invoer. Toolannotaties beschrijven gedrag,
maar verlenen geen machtigingen en dwingen deze niet af.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) gebruikt de eigen `sys.executable` van de omgeving voor het
subproces. Alleen de vastgezette clientmodus levert in deze SDK synthetische detectie,
en verzendt daarom expliciet `server/discover`, valideert de geretourneerde versies
en neemt het werkelijke resultaat over. Opgeslagen detectie wordt niet als bewijs geaccepteerd.

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) behandelt beide ondersteuningsthema's,
de casus in de gezondheidszorg, alle geadverteerde primitieven, exacte grenzen voor verlies en afronding
ongeldige argumenten, ontbrekende resources `-32602`, de gedocumenteerde
client, ruwe metadata van moderne resultaten en niet-ondersteunde versies `-32022`.

## Herkomst en beperkingen

De registratie volgt de officiële bron op
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Voorbeeld van tools en resources](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Voorbeeld van een prompt](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Clientimplementatie](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Implementatie van detectie en overname](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

De domeinfixtures en berekeningen zijn originele lesvoorbeelden en zijn niet overgenomen uit
klantimplementaties of klinische/financiële modellen. Alleen lokale stdio is
getest. HTTP, authenticatie, implementatie, modelroutering, compliance, externe
servers en uitvoering op andere systemen dan Windows zijn niet getest. De verouderde
compatibiliteit van de SDK is niet uitgeschakeld en wordt niet door deze tests gedekt.

## Samenvatting en vervolgstappen

Ga terug naar de [drie scenario's](../../README.md#three-illustrative-scenarios)
en vergelijk de beschrijvingen met de uitvoer. Het voorbeeld haalt synthetische
gegevens en een beoordelingsprompt op; het dwingt geen goedkeuring af en roept geen model aan. Probeer vervolgens
de kenniscontrole in de bovenliggende les.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->