# MCP-servers gebruiken in de GitHub Copilot-app

Deze les is bedoeld voor [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Vorige:** [Overzicht van module 12](../README.md)

**Niveau:** Gemiddeld. **Tijd:** 45–90 minuten, exclusief installatie,
het downloaden van afhankelijkheden en het inrichten van de cloud.

Verbind een documentatieserver en een lokale rekenmachine met de
[GitHub Copilot-app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
De app is de **host**: de MCP-client ervan maakt verbinding met elke server en stelt geselecteerde
tools beschikbaar voor de agent. Een **tool** is een bewerking die een server aanbiedt, zoals
het optellen van twee getallen. Een prompt alleen bewijst niet dat een tool is uitgevoerd; bekijk de
toolaanroep en het resultaat ervan.

De oefeningen gebruiken twee manieren om te communiceren, genaamd **transporten**. HTTP maakt verbinding
met een netwerkeindpunt of URL. Met **stdio**, start de app een lokaal server-
proces en wisselt berichten uit via de standaardinvoer en -uitvoer.

## Leerdoelen

- MCP-servers in de app vinden en beheren.
- Verbind een gehoste documentatieserver en controleer de resultaten van de tools.
- Registreer een lokale stdio-server met een uitvoerbaar bestand en argumenten.
- Maak onderscheid tussen transportinstellingen, authenticatie en protocolcompatibiliteit.

## Voordat je begint

Je hebt de [GitHub Copilot-app](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
een aangemeld account dat deze mag gebruiken, en toestemming om MCP-servers toe te voegen.
De Microsoft Learn-oefening vereist internettoegang. De calculatoroefening
vereist een lokale sessie, een kloon van deze repository en CPython 3.13.17.
Cloudresources en API-sleutels zijn niet nodig.

Maak voor de lokale oefening een virtuele omgeving aan en installeer de
[afhankelijkheden van het calculator-voorbeeld](../../03-GettingStarted/samples/python/README.md).
De app neemt mogelijk de geactiveerde omgeving van uw terminal of de werk-
map niet over, dus noteer de absolute paden naar het Python-uitvoerbare bestand en naar
`mcp_calculator_server.py`.

De stappen volgen de [instructies voor het aanpassen van de app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Schermafbeeldingen tonen een oudere indeling. De huidige app-interface en de verbinding
met deze servers zijn hier niet getest, dus labels en prompts kunnen verschillen.
Als u door het beleid van uw organisatie wordt geblokkeerd, vraag dan uw beheerder om hulp.

## Stap 1: Zoek de MCP-bedieningselementen

1. Selecteer in de zijbalk van de app **Aanpassen**, en vervolgens **MCP**.
2. Blader door de beschikbare servers of kies de optie om een aangepaste server toe te voegen.
3. Als je een al geïnstalleerde server wilt beheren, open je **Geïnstalleerd**.

MCP-servers die via de repository en CLI zijn geconfigureerd, zijn ook beschikbaar voor de app,
volgens de officiële instructies. Controleer het bereik van de configuratie voordat
je die wijzigt: een persoonlijke installatie en een server die in de repository is gedefinieerd, zijn niet dezelfde instelling. Kopieer geen VS Code-instellingen naar de app en ga er niet van uit dat elke client
hetzelfde configuratieschema gebruikt.
hetzelfde configuratieschema gebruikt.

Controleer de uitgever, bron, aangevraagde toegang en startopdracht van de server
vóór de installatie. Een lokale server voert code uit op de machine waarop deze wordt gestart.
Schakel alleen de voor de oefening benodigde tools in en controleer de machtigingen van tools voordat
uitvoering wordt toegestaan. Ga er niet van uit dat het toevoegen van een server onbeperkte toegang verleent
of dat voor elke app-versie een herstart nodig is; controleer de status en eventuele herlaad-
instructies.

## Stap 2: Verbinding maken met Microsoft Learn

De [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
doorzoekt officiële documentatie en haalt artikelen en codevoorbeelden op. Het
gepubliceerde eindpunt maakt gebruik van Streamable HTTP en vereist geen verificatie.
Streamable HTTP kan een antwoord als een stroom gebeurtenissen retourneren. Server-sent events
(SSE) is de indeling die voor zo'n stream wordt gebruikt; het oudere SSE-transport is een
afzonderlijke optie.

1. Ga naar **Aanpassen** > **MCP**, en zoek naar Microsoft Learn. Als het in de lijst staat, selecteer je het en bekijk je de installatieprompts. Als het er niet bij staat, voeg je een aangepaste
   server toe met de volgende waarden:
   Gebruik deze waarden:

   | Instelling | Waarde |
   | --- | --- |
   | Naam | `Microsoft Learn` |
   | Transport | HTTP (Streamable HTTP), niet het verouderde SSE-transport |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Verificatie | Geen; voeg geen inloggegevens toe |

2. Selecteer **Geïnstalleerd**, en controleer
   de verbindingsstatus en eventuele gemelde fouten.
3. Dien in een chat waarin de server beschikbaar is het volgende in:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Bekijk de aanroep van de tool, de argumenten en de geretourneerde documentatie
   links. Een antwoord van het model zonder toolresultaat is geen bewijs dat
   deze verbinding heeft gewerkt. Als de tool niet beschikbaar is, controleer dan de serverstatus,
   beleidsbeperkingen en fouten, in plaats van het antwoord als succes te beschouwen.

Het eindpunt heeft resultaten geretourneerd met behulp van de verouderde `2025-03-26` revisie.
De ondersteuning voor `2026-07-28` is niet vastgesteld; een geslaagde zoekopdracht
stelt niet vast welke revisie je app heeft gebruikt.

Het endpoint openen in een browser is geen MCP-test. De Learn-documentatie
vermeldt dat toegang via de browser HTTP 405 kan opleveren. Een mislukte verbinding is ook geen
reden om TLS-verificatie uit te schakelen of inloggegevens aan dit openbare endpoint toe te voegen.

## Stap 3: Verbind je eigen stdio-server

Gebruik de [Python-calculator](../../03-GettingStarted/samples/python/README.md).
Deze biedt `add`, `subtract`, `multiply`, en `divide`, en heeft geen API-sleutel nodig
of database.

1. Ga in een terminal naar `03-GettingStarted/samples/python` in je kloon,
   activeer de virtuele omgeving die in de voorbeeld-README wordt beschreven en voer het volgende uit:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Dezelfde opdrachten werken op macOS en Linux nadat je de omgeving hebt geactiveerd.
   Verwacht `1 passed`. De test start de calculator met Python's `-u` optie
   voor uitvoer zonder buffering. De test controleert de calculator via stdio, niet de verbinding
   met de app. Los eventuele problemen met afhankelijkheden of tests op voordat je verdergaat.
2. Ga in **Aanpassen** > **MCP**, en voeg een aangepaste server toe met de volgende instellingen.
   De exacte veldnamen zijn afhankelijk van de appversie; op de oudere schermafbeelding hieronder
   wordt het stdio-transport **Local**.

   | Instelling | Waarde |
   | --- | --- |
   | Naam | `Calculator` |
   | Transport | stdio (Local), niet HTTP of verouderde SSE |
   | Opdracht | Absoluut pad naar het Python-uitvoerbare bestand van je virtuele omgeving |
   | Argumenten | `-u`, gevolgd door het absolute pad naar `mcp_calculator_server.py`, als twee argumenten |
   | Omgevingsvariabelen | Voor dit voorbeeld zijn er geen nodig |

   Op Windows kan de opdracht bijvoorbeeld
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   zijn, en het scriptargument kan
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Vervang beide door de daadwerkelijke paden. Als een pad spaties bevat, houd dan het
   uitvoerbare bestand gescheiden van de argumenten. Voer `-u` in vóór het scriptpad,
   en houd het scriptpad als één argument aan volgens de regels voor het invoeren van argumenten in het formulier
   regels. Hiermee configureer je het serverproces van de app los van de test.

   ![Schermafbeelding van een ouder formulier voor een aangepaste server met het transport Local, de opdracht, argumenten en omgevingsvariabelen.](../../../../translated_images/nl/config-stdio.7f605ca4d41a23a1.webp)

   De tijdelijke aanduidingen voor de bestandssysteemserver op de schermafbeelding zijn geen waarden voor deze
   calculatoroefening. De host start het stdio-proces; start geen afzonderlijke HTTP-listener en voer geen URL in. Gebruik buiten Windows de
   virtuele omgeving van je besturingssysteem en selecteer het Python-uitvoerbare bestand ervan.
   omgeving voor dat besturingssysteem.

3. Sla de configuratie op en controleer de serverstatus en de beschikbare tools.
4. Dien in een chat waarin de server beschikbaar is het volgende in:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Controleer of de `add` aanroep daadwerkelijk met die argumenten is uitgevoerd en
   heeft geretourneerd `8`. Herhaal dit eventueel met `divide`, met `a=10` en `b=0`, om
   de toolfout te bekijken in plaats van die als een geldig resultaat te interpreteren.

Bij stdio voert stdout MCP-berichten. Serverdiagnostiek hoort op stderr
in plaats daarvan. Een proces dat in een terminal op MCP-invoer wacht, bewijst geen mislukking of
succes; gebruik een MCP-client om discovery, listing en aanroepen te controleren.

De verbinding tussen de app en de calculator en de foutweergave ervan zijn hier niet
getest. De zelfstandige test stelt niet vast welke revisie je geïnstalleerde app
zal gebruiken.

## Stap 4: Authenticatie en omgevingsvariabelen configureren

Voor een HTTP-server waarvoor authenticatie vereist is, volgt u de
instructies van de provider. Geef de voorkeur aan de door de host ondersteunde OAuth-aanmeldingsstroom wanneer de provider
OAuth vereist, een protocol voor het verlenen van beperkte toegang tot een service. Een OAuth
client-ID identificeert een client; het is geen toegangs
token en alleen door deze in te voeren, wordt de autorisatie niet voltooid.

Als een provider expliciet een API-sleutelheader vereist, voer deze dan alleen in de
bedoelde serverconfiguratie in en controleer hoe de host deze opslaat. Plak geen
tokens in prompts, schermafbeeldingen, broncode of gedeelde configuratie. Gebruik
HTTPS voor externe eindpunten; bind eventuele HTTP-listener voor ontwikkeling aan
loopback op de machine waarop de client wordt uitgevoerd.

![Screenshot van een ouder HTTP-serverformulier met URL, headers en een optioneel veld voor de OAuth-client-ID.](../../../../translated_images/nl/config-http.b30537274d2c549a.webp)

Deze oudere vorm illustreert transport-specifieke velden, geen geverifieerde ondersteuning
voor de OAuth-flow van elke provider. Opslag van inloggegevens, OAuth-registratie,
tokenvernieuwing en geauthenticeerde verbindingen zijn hier niet getest.

Voor stdio geeft u vereiste omgevingsvariabelen mee aan het onderliggende proces in plaats van geheimen in de opdrachtregelargumenten te plaatsen.
Ga er niet van uit dat willekeurige variabelen
uit een interactieve shell worden overgenomen. Voor de calculator zijn geen geheimen nodig.
Controleer de machtigingen van een server, zelfs wanneer er geen inloggegevens vereist zijn.

## Controleer de protocolcompatibiliteit afzonderlijk

De [MCP 2026-07-28-specificatie](https://modelcontextprotocol.io/specification/2026-07-28/)
is de basis, geen algemene bewering over elke host en externe dienst.

- [Versiebeheer](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  elk modern verzoek bevat protocolmetadata; er is geen `initialize`
  handshake. Servers implementeren `server/discover`, die clients kunnen gebruiken om
  ondersteunde versies en mogelijkheden te ontdekken.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  verzoeken gebruiken POST, versie- en methodeheaders en bijbehorende verzoekmetadata.
  `tools/call` vereist ook `Mcp-Name`.
  Protocolsessies en de oude GET SSE-stream zijn verwijderd. De respons op een verzoek kan nog steeds een SSE-stream zijn.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  een lokaal onderliggend proces communiceert via stdin en stdout. Door stdio te selecteren
  selecteer je niet automatisch het moderne protocol.

De legacy **SSE** transportoptie is niet hetzelfde als een SSE-respons op een
Streamable HTTP-verzoek. Gebruik deze alleen wanneer u bewust verbinding maakt met een legacy
service met een compatibele client. Noteer elke legacyverbinding als legacy,
niet als bewijs van moderne compatibiliteit.

De zelfstandige test van de calculator controleert moderne ontdekking en aanroepen, maar
bewijst niet welke revisie de app heeft geselecteerd. Noteer voor je eigen verbinding de host-
build, serverversie, transport, waargenomen protocolrevisie, toolargumenten,
en resultaat of foutmelding. SDK-versies en een groen verbindingslampje zijn geen bewijs van wat er over de lijn
gaat.

## Problemen oplossen

| Symptoom | Wat je moet controleren |
| --- | --- |
| Microsoft Learn staat er niet bij | Voeg deze als aangepaste HTTP-server toe met de bovenstaande URL; controleer het beleid van je organisatie en de netwerktoegang. |
| De rekenmachine start niet | Controleer de absolute paden naar Python en het script, het geselecteerde stdio-transport en of de afhankelijkheden in die Python-omgeving zijn geïnstalleerd. Voer de pytest-opdracht opnieuw uit. |
| De rekentest loopt vast bij `server/discover` | Controleer je Python- en SDK-versies en herhaal de test. De test start de server met `-u`; als het probleem zich blijft voordoen, noteer dan de fout in plaats van aan te nemen dat de verbinding werkt. |
| Er treedt een time-out op bij de verbinding van de app met de rekenmachine | Controleer of `-u` voor het scriptpad staat in de serverargumenten van de app. Als de verbinding nog steeds mislukt, controleer dan de serverstatus en de foutmelding. |
| De tool is niet beschikbaar in de chat | Controleer de serverstatus en de ingeschakelde tools in **Geïnstalleerd**, bekijk vervolgens eventuele toestemmingsvragen of foutmeldingen. Controleer of de chat de omgeving gebruikt waarin de server beschikbaar is. |
| Er wordt geen tool aangeroepen in een antwoord | Vraag expliciet om de genoemde tool en controleer de aanroep. Beschouw een antwoord zonder toolaanroep niet als een geslaagde verbinding. |
| Delen door nul geeft een foutmelding | Dit is verwacht gedrag: het voorbeeld weigert een deler van nul. Probeer een deler die niet nul is voor een geslaagd resultaat. |

Schakel TLS-verificatie niet uit en deel geen inloggegevens om een fout te omzeilen.

## Samenvatting

Je hebt geleerd hoe je een gehoste HTTP-server en een lokale stdio-server configureert,
en vervolgens een echte toolaanroep onderscheidt van een niet-geverifieerd antwoord. Houd
authenticatie, toolmachtigingen en protocolcompatibiliteit als afzonderlijke controles
wanneer je je eigen services verbindt.

Leg als laatste controle uit waarom een geslaagd `add` resultaat niet bewijst dat de app
heeft gebruikt `2026-07-28`: een compatibele legacyverbinding had hetzelfde resultaat kunnen opleveren.
Schakel de calculatorserver uit of verwijder deze in **Aanpassen** >
**Geïnstalleerd** als u deze niet meer nodig hebt.

Terug naar het [overzicht van de module](../README.md#finish-the-journey) om een
volgend project te kiezen of te delen wat je hebt geleerd.

## Aanvullende bronnen

- [De GitHub Copilot-app aanpassen](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Referentie voor app-repositoryconfiguratie](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Gebruikt `.github/github-app.yml` voor instellingen van de app-repository; ga er niet van uit dat dit
  een configuratieschema voor een MCP-server is.
- [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
- [Communicatiekanalen van de MCP-community](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->