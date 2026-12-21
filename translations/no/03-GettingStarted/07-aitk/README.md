# Bruke en server med Microsoft Foundry Toolkit for Visual Studio Code

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Nybegynner; valgfritt. **Estimert tidsbruk:** 45–90 minutter, utenom
oppsett. **Forutsetning:** [Din første server](../01-first-server/README.md).

**Valgfri vei:** Gå fra [din første server](../01-first-server/README.md);
tilbake til [læringsløpet](../README.md#your-learning-path).

Når du bygger en AI-agent, handler det ikke bare om å generere smarte svar; det handler også om å gi agenten muligheten til å handle. Det er her Model Context Protocol (MCP) kommer inn. MCP gjør det enkelt for agenter å få tilgang til eksterne verktøy og tjenester på en konsekvent måte. Tenk på det som å koble agenten til en verktøykasse den faktisk kan *bruke* .
Dette er bare en analogi, ikke Microsoft Foundry Toolbox-produktet; se
[Toolkit kontra Toolbox kontra bro](#toolkit-vs-toolbox-vs-bridge).

La oss si at du kobler en agent til MCP-serveren for kalkulatoren din. Plutselig kan agenten utføre matematiske operasjoner bare ved å motta en ledetekst som «Hva er 47 ganger 89?» – uten at du trenger å hardkode logikk eller bygge egendefinerte API-er.

## Oversikt

Denne leksjonen viser hvordan du kobler en MCP-server for kalkulatoren til en agent med
[Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit),
slik at agenten kan utføre matematiske operasjoner ved hjelp av naturlig språk.

Microsoft Foundry Toolkit effektiviserer utvikling og testing av generative
AI-applikasjoner med lokale modeller og modeller som driftes i skyen.

*Merk*: Toolkit støtter for øyeblikket Python- og TypeScript-maler for MCP.

## Toolkit kontra Toolbox kontra bro

Tre lignende navn betyr forskjellige ting
([ordlisten](../../00-Introduction/glossary.md#foundry-toolkit)).

| Navn | Hva det er | Når det brukes | Les mer |
| --- | --- | --- | --- |
| **Foundry Toolkit** | En VS Code-utvidelse, brukt i denne leksjonen | Du utvikler agenter og MCP-servere i redigeringsprogrammet | [Oversikt over Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Et administrert MCP-endepunkt i et Foundry-prosjekt for mange verktøy: MCP-servere, OpenAPI, A2A, nettsøk med mer | Flere agenter trenger ett styrt endepunkt; krever Azure (betalte ressurser) | [Oversikt over Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP-bro** | Et kursmønster: vertskoden din tilbyr MCP-verktøy til en Foundry-agent som funksjonsverktøy | Du vil at koden din skal godkjenne og utføre hvert kall | [Leksjon 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) og [funksjonskall](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit kan opprette startkode for en toolbox. Et Toolbox-verktøy merket
`require_approval=always` blokkerer ikke `tools/call`, så agentens kode må
[spørre brukeren først](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Protokollmerknad:** Kompatibiliteten mellom Toolbox og MCP 2026-07-28 er ikke
> testet; dette kurset gir ingen påstand om kompatibilitet. Følg med på
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Læringsmål

Når leksjonen er fullført, skal du kunne:

- Bruke en MCP-server med Microsoft Foundry Toolkit.
- Konfigurere en agentkonfigurasjon slik at den kan oppdage og bruke verktøy som MCP-serveren tilbyr.
- Bruke MCP-verktøy med naturlig språk.

## Fremgangsmåte

Her er fremgangsmåten på et overordnet nivå:

- Opprett en agent og definer systeminstruksjonen dens.
- Opprett en MCP-server med kalkulatorverktøy.
- Koble Agent Builder til MCP-serveren.
- Test agentens verktøykall ved hjelp av naturlig språk.

Flott, nå som vi forstår flyten, skal vi konfigurere en AI-agent til å bruke eksterne verktøy via MCP og dermed utvide funksjonaliteten!

## Forutsetninger

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 og et Microsoft Foundry-prosjekt med en modelldistribusjon.
  Forespørsler til modeller kan medføre kostnader.

## Øvelse: Bruke en server

I denne øvelsen skal du bygge, kjøre og utvide en AI-agent med verktøy fra
en MCP-server i Visual Studio Code ved hjelp av Microsoft Foundry Toolkit.

### -0- Forberedelse: Legg til en Microsoft Foundry GPT-5.1-distribusjon

Opprett en Microsoft Foundry-ressurs, distribuer **GPT-5.1**, og legg distribusjonen til
i **Mine modeller**. Se gjennom
[planen for avvikling av modeller](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
når du velger en distribusjon.

1. Åpne **Microsoft Foundry Toolkit** fra **aktivitetsfeltet**.
1. I delen **Katalog** velger du **Modeller** for å åpne **modellkatalogen**. Når du velger **Modeller** åpnes **modellkatalogen** i en ny redigeringsfane.
1. Koble til Microsoft Foundry-prosjektet og velg **GPT-5.1** -distribusjonen.
1. Klikk på **+ Legg til** for å legge distribusjonen til i listen **Mine modeller** .
1. Bekreft i **aktivitetsfeltet**, at distribusjonen vises i listen.

### -1- Opprett en agent

Med **Agent (Prompt) Builder** kan du opprette og tilpasse dine egne AI-drevne agenter. I denne delen oppretter du en ny agent og tilordner en modell som skal drive samtalen.

1. Åpne **Microsoft Foundry Toolkit** fra **aktivitetsfeltet**.
1. I delen **Verktøy** velger du **Agent (Prompt) Builder**. Når du velger **Agent (Prompt) Builder** åpnes **Agent (Prompt) Builder** i en ny redigeringsfane.
1. Klikk på knappen **+ Ny agent** . Utvidelsen starter en konfigurasjonsveiviser via **kommandopaletten**.
1. Skriv inn navnet **Kalkulatoragent** og trykk på **Enter**.
1. Velg distribusjonen din i **Agent (Prompt) Builder**, . **GPT-5.1** fra Foundry.

### -2- Opprett en systeminstruksjon for agenten

Når agenten er opprettet, er det på tide å definere personligheten og formålet dens. I denne delen bruker du funksjonen **Generer systeminstruksjon** til å beskrive agentens ønskede atferd – i dette tilfellet en kalkulatoragent – og lar modellen skrive systeminstruksjonen for deg.

1. I delen **Ledetekster** klikker du på knappen **Generer systeminstruksjon** . Denne knappen åpner ledetekstbyggeren, som bruker AI til å generere en systeminstruksjon for agenten.
1. I vinduet **Generer en ledetekst** skriver du inn følgende: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Klikk på knappen **Generer** . Et varsel vises nederst til høyre for å bekrefte at systeminstruksjonen genereres. Når genereringen er fullført, vises instruksjonen i feltet **Systeminstruksjon** i **Agent (Prompt) Builder**.
1. Se gjennom **systeminstruksjonen** og endre den ved behov.

### -3- Opprett en MCP-server

Nå som du har definert agentens systeminstruksjon, som styrer atferden og svarene dens, er det på tide å utstyre agenten med praktiske funksjoner. I denne delen oppretter du en MCP-server for en kalkulator med verktøy for addisjon, subtraksjon, multiplikasjon og divisjon. Denne serveren gjør det mulig for agenten å utføre matematiske operasjoner i sanntid som svar på ledetekster i naturlig språk.

![Skjermbilde av den nedre delen av grensesnittet til Calculator Agent i Microsoft Foundry Toolkit for Visual Studio Code.](../../../../translated_images/no/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit inneholder maler for å opprette MCP-servere. Vi skal
bruke Python-malen for MCP-serveren til kalkulatoren.

La serveren være bundet til loopback for denne lokale øvelsen. Ikke send sensitive
data i ledetekster eller del legitimasjon; modelltilbyderen mottar ledetekstene.

*Merk*: Toolkit støtter for øyeblikket Python- og TypeScript-maler for MCP.

1. I delen **Verktøy** i **Agent (Prompt) Builder**, klikker du på knappen **+ MCP Server** . Utvidelsen starter en konfigurasjonsveiviser via **kommandopaletten**.
1. Velg **+ Legg til server**.
1. Velg **Opprett en ny MCP-server**.
1. Velg **python-weather** som mal.
1. Velg **Standardmappe** for å lagre MCP-servermalen.
1. Skriv inn følgende navn på serveren: **Calculator**
1. Et nytt Visual Studio Code-vindu åpnes. Velg **Ja, jeg stoler på utgiverne**.
1. Opprett et virtuelt miljø i terminalen: (**Terminal** > **Ny terminal**): `python -m venv .venv`
1. Aktiver det virtuelle miljøet i terminalen:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. Åpne **pyproject.toml** og kontroller at `mcp` avhengigheten er festet til Python SDK 2.x som brukes i denne leksjonen: `"mcp[cli]>=2.3.0,<3"`.
1. Installer avhengighetene i terminalen: `pip install -e .[dev]`
1. I **Utforsker** visningen i **aktivitetsfeltet**, utvider du **src** mappen og velger **server.py** for å åpne filen i redigeringsprogrammet.
1. Erstatt koden i **server.py** filen med følgende, og lagre:

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("calculator")

    @server.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together and return the result."""
        return a + b

    @server.tool()
    def subtract(a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    @server.tool()
    def multiply(a: float, b: float) -> float:
        """Multiply two numbers together and return the result."""
        return a * b

    @server.tool()
    def divide(a: float, b: float) -> float:
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. Åpne **src/\_\_init\_\_.py**. I mcp 2.x sendes `host` og `port` til `server.run()` i stedet for å settes på `server.settings`. Hvis malen inneholder `server.settings.port = port` og `server.settings.host = "127.0.0.1"`, fjerner du disse to linjene og endrer `server.run(...)` kallet i samme gren slik at serveren bruker Streamable HTTP-transportens (endepunkt `/mcp`) i stedet for den utdaterte SSE-transporten:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Åpne **.aitk/mcp.json**. Hvis serveroppføringen bruker `"type": "sse"` med en URL som slutter på `/sse`, endrer du den slik at Agent Builder kobler til Streamable HTTP-endepunktet (behold servernavnet og porten som malen genererte):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Kjør agenten med MCP-serveren for kalkulatoren

Nå som agenten har verktøy, er det på tide å bruke dem! I denne delen sender du ledetekster til agenten for å teste og kontrollere om den bruker det riktige verktøyet fra MCP-serveren for kalkulatoren.

![Skjermbilde av Calculator Agent som kaller MCP-kalkulatorverktøy i Microsoft Foundry Toolkit.](../../../../translated_images/no/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Du kjører MCP-serveren for kalkulatoren på din lokale maskin. « **Agent
Builder** » er vert for en MCP-klient som kobler til den.

1. Trykk på `F5` for å starte feilsøking av MCP-serveren. « **Agent (Prompt) Builder** » åpnes i en ny redigeringsfane. Serverstatusen vises i terminalen.
1. I feltet **Brukerledetekst** i **Agent (Prompt) Builder**, skriver du inn følgende ledetekst: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Klikk på knappen **Kjør** for å generere agentens svar.
1. Se gjennom agentens utdata. Det riktige aritmetiske resultatet er **$55**.
1. Kontroller detaljene om verktøykallet. Modellen kan velge andre verktøy eller svare
   uten å bruke noen. En verktøybasert kjøring kan følge disse trinnene:
    - Agenten velger verktøyene **multipliser** og **trekk fra** .
    - De respektive `a` og `b` verdiene tilordnes verktøyet **multipliser** .
    - De respektive `a` og `b` verdiene tilordnes verktøyet **trekk fra** .
    - Svaret fra hvert verktøy vises i den tilhørende **Verktøysvar**.
    - Modellens endelige utdata vises i det endelige **Modellsvar**.
1. Send flere ledetekster for å teste agenten videre. Du kan endre den eksisterende ledeteksten i feltet **Brukerledetekst** ved å klikke i feltet og erstatte den eksisterende ledeteksten.
1. Når du er ferdig med å teste agenten, kan du stoppe serveren i **terminalen** ved å skrive inn **CTRL/CMD+C** for å avslutte.

## Feilsøking

Hvis installasjonen av avhengigheter mislykkes, kontrollerer du Python-versjonen og terminalens
utdata. Prøv deretter på nytt etter at du har aktivert det virtuelle miljøet. Hvis agenten
ikke kan koble til, kontrollerer du den genererte porten og terminalens utdata fra serveren.

## Oppgave

Prøv å legge til en ekstra verktøyoppføring i **server.py** -filen (for eksempel: returner kvadratroten av et tall). Send flere ledetekster som krever at agenten bruker det nye verktøyet ditt (eller eksisterende verktøy). Husk å starte serveren på nytt for å laste inn nylig tillagte verktøy.

## Løsning

[Løsning](./solution/README.md)

## Viktige punkter

Dette er de viktigste punktene fra dette kapittelet:

- Microsoft Foundry Toolkit kan bruke MCP-servere og verktøyene deres.
- Du kan legge til nye verktøy i MCP-servere og utvide agentens funksjoner slik at de oppfyller endrede behov.
- Microsoft Foundry Toolkit inneholder MCP-servert maler for å opprette egendefinerte verktøy.

## Sjekk hva du har lært

Hva bør du gjøre når du har lagt til et verktøy på en server som kjører? Start
serveren på nytt, og kontroller deretter at verten oppdager og kaller det nye verktøyet.

## Flere ressurser

- [Dokumentasjon for Microsoft Foundry Toolkit](https://aka.ms/AIToolkit/doc)

## Hva nå?

Gå tilbake til [læringsløpet](../README.md#your-learning-path) for å fortsette
grunnleggende lærdommer og sikkerhetsfase.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->