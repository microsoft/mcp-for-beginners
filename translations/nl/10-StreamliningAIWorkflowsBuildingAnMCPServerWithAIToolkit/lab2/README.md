# Lab 2: Een browseragent verbinden met moderne MCP-tools

Bouw een browserautomatiseringsagent die tools ontdekt, een pagina navigeert met
Playwright en optioneel toolresultaten naar een Microsoft Foundry-model stuurt.
Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Niveau:** Gemiddeld. **Duur:** 45–90 minuten, exclusief installatie, downloads
en het inrichten van clouddiensten.

## Leerdoelen

- Maak onderscheid tussen de agenthost, MCP-client, server en API van de modelprovider.
- Ontdek servermogelijkheden zonder de verouderde initialisatiehandshake.
- Navigeer door een pagina en haal zichtbare inhoud op met een echte headless browser.
- Zet getypeerde MCP-tool-schema's en resultaten om in berichten voor de modelprovider.
- Beperk machtigingen, kosten en toolaanroeplussen.

## Vereisten

Voltooi [Lab 1](../lab1/README.md), installeer daarna CPython **3.13.17**.
In het voorbeeld zijn de volgende versies vastgezet: MCP SDK **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
en optioneel debugpy **1.8.22**. Installatieopdrachten, beide transporten en tests
staan in het [uitvoerbare voorbeeld](code/README.md).

## Hoe de browserttool werkt

De [browserserver](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) gebruikt de Python SDK en verpakt de
Chromium-API van Playwright. Playwright bestuurt een browser vanuit Python. De
enige tool van de server, `inspect_lesson_page`, laadt een meegeleverde pagina
via onderschepping van Playwright-verzoeken; alle andere browserverzoeken worden
afgebroken. Er is geen account, website-scraping, bestandsupload of wijziging van een echte website
nodig. Dit is bewust een afgebakende browseradapter, geen vervanging
voor elke tool in het externe Playwright MCP-project.

## De agent uitvoeren en inspecteren

1. Volg de [installatie van het voorbeeld](code/README.md#install-and-run) en voer uit `agent.py`
   zonder `--model`.
2. Zoek `MCP 2026-07-28` en `"resultType": "complete"` in de uitvoer.
   Het gestructureerde resultaat heeft de titel `MCP browser lesson` en drie
   koppen: `Browser automation with MCP`, `Discover`, en `Inspect`.
3. Vergelijk de geretourneerde tekst met [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Wijzig de
   tekst in je lokale kopie, voer de agent opnieuw uit en bekijk de gewijzigde uitvoer.
   Herstel daarna de oorspronkelijke tekst.

Open [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). De verbinding zet
`mode="2026-07-28"` vast en verstuurt `client.session.send_discover("2026-07-28")`
expliciet, en valideert en gebruikt vervolgens het antwoord. Een gecachet of synthetisch
ontdekkingsresultaat is geen voldoende bewijs van een serverantwoord.
De SDK voorziet elk verzoek van de protocolversie en clientmogelijkheden;
er is geen initialisatiehandshake of impliciete protocolsessie.

De modelintegratie somt de tools op, geeft elke tool `input_schema` door aan de provider,
registreert de toolaanroep-ID's van de assistent, roept de gekozen tool aan en geeft vervolgens het
volledige gestructureerde resultaat terug in een bijpassend toolbericht. Onbekende tools en
ongeldige argumenten leiden expliciet tot een fout. Acht modelrondes begrenzen de lus.

## Een model of visuele host verbinden

Het [optionele modelpad](code/README.md#optional-microsoft-foundry-inference)
gebruikt Azure OpenAI in Microsoft Foundry Models' `/openai/v1/` API. Geef je
eigen implementatienaam op via `AZURE_OPENAI_DEPLOYMENT`. Uitvoeren met `--model`
geeft toestemming voor inferentiekosten; de standaarduitvoering doet dat niet.

Start voor een visuele desktophost `browser_server.py http` en voeg een aangepaste
Streamable HTTP-server toe op `http://127.0.0.1:3001/mcp`. Gebruik
[Inspector 2.18.0](../inspector/README.md) of een Toolkit-versie die het
huidige protocol ondersteunt. Selecteer niet zomaar alle tools uit een externe catalogus
om een verbinding tot stand te brengen. Controleer de ontdekking en schakel alleen de tool in die nodig is
voor deze oefening.

Als de host nog steeds `initialize`verstuurt, bewijst dat niet dat deze lab de huidige
protocolroute gebruikt. Gebruik de vastgezette Python-client in plaats van ongemerkt terug te schakelen naar een oudere versie.
Agents die op afstand in Foundry worden gehost, hebben geen toegang tot dit loopback-eindpunt.

## Testen en reflecteren

Gebruik vanuit de modulemap de [volledige testopdracht](../README.md#install-and-test-the-complete-module).
De browsertest voert echte Chromium uit op de meegeleverde fixture; de providertests
gebruiken de echte OpenAI SDK met getypeerde HTTP-antwoorden en echte MCP-toolroutering.
Er worden geen cloudreferenties gebruikt.

Leg uit welke grens voorkomt dat pagina-inhoud instructies wordt,
waarom deze tool geen willekeurige URL-parameter heeft en hoe de
`resultType`/`structuredContent` velden verschillen van chatberichten van de provider.

**Controle:** Het model ontvangt pagin tekst als niet-vertrouwde toolgegevens, terwijl de
server de navigatie beperkt tot de meegeleverde pagina. Het MCP-resultaat beschrijft de
toolaanroep; de providerberichten bevatten het gesprek en het toolantwoord.
Modelinstructies alleen vormen geen handhavingsgrens.

Als Chromium ontbreekt, voer de browserinstallatieopdracht opnieuw uit in de
voorbeeldomgeving. Raadpleeg voor verbindings- of providerfouten de
[probleemoplossing van het voorbeeld](code/README.md#troubleshooting).

Je hebt een server ontdekt en een afgebakende pagina geïnspecteerd. Ga terug naar
de [vorige les: Lab 1](../lab1/README.md), of ga verder met
[Lab 3: Een weerserver bouwen en debuggen](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->