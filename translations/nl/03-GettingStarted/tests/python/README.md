# Verifieer Python-voorbeelden van Module 03

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gebruik CPython **3.13.17** en MCP Python SDK **2.3.0**.

## Wat je leert

Gebruik deze optionele referentie op gemiddeld niveau samen met
[Testen en foutopsporing](../../08-testing/README.md).
Het maakt deel uit van de schatting van 45–90 minuten voor die les, exclusief installatie.
Je voert de controles van de Python-voorbeelden uit en maakt onderscheid tussen echt MCP-verkeer en
gesimuleerde providerantwoorden.

## Vereisten

Voltooi eerst de [Eerste Python-server](../../01-first-server/solution/python/README.md)
en lees [Module 02](../../../02-Security/README.md) voordat je de autorisatie-
voorbeelden bekijkt. Zie voor een opfrisser over clients, tools en transporten
[Kernbegrippen](../../../01-CoreConcepts/README.md). Begin in de hoofdmap van de repository
met de virtuele omgeving van de les over de eerste server actief. Voer
`python --version` uit om de interpreter te bevestigen.

## Hoe de controles werken

Een *testfixture* bereidt een test voor en ruimt achteraf alles op. Deze fixtures starten
servers op de lokale machine en genereren tijdelijke ondertekeningssleutels. De model-
provider is gesimuleerd; verzoeken aan de MCP-servers zijn echt. Je hebt geen
cloudaccount of toegangstoken nodig.

## Voer de testsuite uit

### Stap 1: Installeer de testpakketten

Voer in je actieve omgeving het volgende uit:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Stap 2: Voer beide sets tests uit

Geef beide mappen door aan pytest, zodat je de voorbeelden en de calculator controleert:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Een geslaagde uitvoering eindigt met pytest's `passed` aantal en geen fouten. Als
pytest een pakket niet kan importeren, gebruik dan `python -m pip --version` om de
omgeving te controleren voordat je stap 1 herhaalt. Als een test mislukt, voer stap 2 dan opnieuw uit met
`-x` om te stoppen bij de eerste fout en de naam ervan te zien.

## Dekking per voorbeeldmap

Alle onderstaande paden zijn relatief aan `03-GettingStarted`. Zie voor terminologie over tokens
(JWT en de openbare sleutels die worden gebruikt om een token te verifiëren), zie
[Eenvoudige verificatie](../../11-simple-auth/README.md).
MRTR betekent [verzoek met meerdere roundtrips][mrtr]: de
server kan zijn client om meer invoer vragen.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Voorbeeldmap | Dekking |
| --- | --- |
| `01-first-server/solution/python` | Detectie, beide tools en een sjabloon |
| `02-client/solution/python` | Client gestart buiten zijn eigen map; optionele codezoekactie via stdio |
| `03-llm-client/solution/python` | Toolresultaat teruggegeven aan een gesimuleerd model |
| `05-stdio-server/solution/python` | Vier tools en ongeldige argumenten |
| `06-http-streaming/solution/python` | Voortgang, routering en HTTP-headers |
| `10-advanced/code/python` | Tooldefinities, validatie en client |
| `11-simple-auth/code/basic/python` | Tokenverificatie en `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Tokenondertekening; geen MCP-server |
| `11-simple-auth/solution/python` | Tokenverificatie en `Admin.Write` |
| `16-foundry-toolbox/python` | Bearer-header, tooloverzicht en goedkeuringsmetadata tegen een lokale vervanger; geen Azure |
| `samples/python` | Calculator-tools, deling door nul en client |

Sommige voorbeelden delen helpers: de twee verificatievoorbeelden gebruiken dezelfde
tokencontroles.
Voer in stap 2 beide paden uit, zodat je zowel de gedeelde code als
de calculator test. De testsuite compileert ook geselecteerde Python-fragmenten uit lessen
en voert het testvoorbeeld en de Toolkit-calculator offline uit.

## Protocol- en beveiligingscontroles

Detectie vraagt een server wat die ondersteunt. Clients leggen `mode="2026-07-28"`,
een echte `server/discover` met
`client.session.send_discover("2026-07-28")`vast, valideren `DiscoverResult`en
nemen deze in gebruik. In deze SDK retourneert `session.discover()` alleen het synthetische
gecachete resultaat dat door de pinmodus is geïnstalleerd. Automatische terugval naar legacy en een
synthetisch resultaat bewijzen geen moderne ondersteuning.
Andere tests inspecteren de berichten rechtstreeks. Ze controleren het resultaattype,
of resultaten opnieuw kunnen worden gebruikt, of herhaalde tooloverzichten in dezelfde
volgorde blijven en of een niet-ondersteunde versie `-32022`.
retourneert. De tests oefenen de tools, resources en resourcesjablonen. Deze
servers bieden geen prompts.

HTTP-controles vereisen POST-verzoeken met overeenkomende versie-/methode-/naammetadata en geen
legacy-initialisatie, sessieheaders of zelfstandige GET-stream.
De autorisatietests maken onderscheid tussen ontbrekende of ongeldige inloggegevens (401)
en inloggegevens zonder toestemming voor de bewerking (403). Ze
controleren ook handtekeningen, verloopdatum en de uitgever en beoogde ontvanger van het token.
De MRTR-tests gebruiken [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), een uitsluitend voor tests bedoelde
elicitation-server, in plaats van de verwijderde Sampling-voorbeelden. Ze oefenen
echte stdio- en HTTP-aanroepen, goedkeuring,/afwijzing,/annulering, manipulatie, verloop,
gewijzigde argumenten, afwijzing van voortzetting tussen tools en tussen aanroepers, en
identieke herhaling. De test van het geauthenticeerde onderwerp gebruikt nog steeds de echte JWT-
verifier uit de verificatieoplossing.

## Beperkingen

De testsuite controleert geen echte modelprovider, aanmelding of implementatie.
De testfixture houdt records in het geheugen; een herstart wist die gegevens.
Verzegelde status voorkomt niet dat een identieke herhaling een nieuw
record aanmaakt. Productiewijzigingen vereisen duurzame idempotentie gekoppeld aan de aanroeper en
autorisatie per bewerking. De fixture is geen implementatievoorbeeld.

Meer informatie: [officiële SDK-tests](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
en [autorisatie](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Controleer je begrip

Als een test met een modelclient slaagt, welk pad heeft die dan gecontroleerd? Het gesimuleerde model
kan om een tool vragen en het resultaat ervan ontvangen via een echte MCP-client en
server. Je live provideraccount is niet getest.

## Samenvatting en volgende stap

Je kunt de lokale controles gebruiken om tools, transporten en autorisatie te testen
zonder gegevens naar een provider te sturen. Ga terug naar
[Testen en foutopsporing](../../08-testing/README.md) om je eigen controle te ontwerpen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->