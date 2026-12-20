# Korištenje poslužitelja uz Microsoft Foundry Toolkit za Visual Studio Code

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Početna; neobavezno. **Procijenjeno trajanje:** 45–90 minuta, bez
postavljanja. **Preduvjet:** [Vaš prvi poslužitelj](../01-first-server/README.md).

**Neobavezni put:** Od [vašeg prvog poslužitelja](../01-first-server/README.md);
zatim se vratite na [put učenja](../README.md#your-learning-path).

Pri izradi agenta za AI nije riječ samo o generiranju pametnih odgovora; važno je i omogućiti agentu da poduzima radnje. Tu na scenu stupa Model Context Protocol (MCP) MCP agentima olakšava dosljedan pristup vanjskim alatima i uslugama. Zamislite ga kao priključivanje agenta na kutiju s alatima koju može *doista* upotrebljavati.
To je samo analogija, a ne proizvod Microsoft Foundry Toolbox; pogledajte
[Toolkit, Toolbox i most](#toolkit-vs-toolbox-vs-bridge).

Recimo da agenta povežete sa svojim MCP poslužiteljem kalkulatora. Odjednom agent može izvoditi matematičke operacije samo na temelju upita poput „Koliko je 47 puta 89?” — bez potrebe za kodiranjem logike ili izradom prilagođenih API-ja.

## Pregled

U ovoj ćete lekciji naučiti povezati MCP poslužitelj kalkulatora s agentom pomoću alata
[Microsoft Foundry Toolkit za Visual Studio Code](https://aka.ms/AIToolkit),
čime ćete agentu omogućiti izvođenje matematičkih operacija putem prirodnog jezika.

Microsoft Foundry Toolkit pojednostavljuje razvoj i testiranje generativnih
aplikacija umjetne inteligencije s lokalnim modelima i modelima u oblaku.

*Napomena*: Toolkit trenutačno podržava Python i TypeScript predloške za MCP.

## Toolkit, Toolbox i most

Tri slična naziva imaju različita značenja
([pojmovnik](../../00-Introduction/glossary.md#foundry-toolkit)).

| Naziv | Što je to | Kada ga upotrijebiti | Saznajte više |
| --- | --- | --- | --- |
| **Foundry Toolkit** | Proširenje za VS Code, koje se upotrebljava u ovoj lekciji | Razvijate agente i MCP poslužitelje u uređivaču | [Pregled Toolkita](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Upravljana MCP krajnja točka u projektu Foundry za brojne alate: MCP poslužitelje, OpenAPI, A2A, pretraživanje weba i drugo | Nekoliko agenata treba jednu upravljanu krajnju točku; potreban je Azure (plaćeni resursi) | [Pregled Toolboxa](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP most** | Obrazac iz tečaja: kod domaćina nudi MCP alate agentu Foundry kao funkcijske alate | Želite da vaš kod odobrava i izvršava svaki poziv | [Lekcija 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) i [pozivanje funkcija](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit može generirati početni kod za toolbox. Alat Toolboxa označen kao
`require_approval=always` ne blokira `tools/call`, pa kod vašeg agenta mora
[najprije pitati korisnika](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Napomena o protokolu:** Kompatibilnost Toolboxa s MCP-om 2026-07-28 nije
> testirana; ovaj tečaj ne iznosi tvrdnje o kompatibilnosti. Pratite to u
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Ciljevi učenja

Na kraju ove lekcije moći ćete:

- Koristiti MCP poslužitelj uz Microsoft Foundry Toolkit.
- Konfigurirati agenta tako da može otkrivati i upotrebljavati alate MCP poslužitelja.
- Upotrebljavati MCP alate putem prirodnog jezika.

## Pristup

Evo kako trebamo pristupiti ovom zadatku na visokoj razini:

- Izraditi agenta i definirati njegov sistemski upit.
- Izraditi MCP poslužitelj s alatima kalkulatora.
- Povezati Agent Builder s MCP poslužiteljem.
- Testirati pozivanje alata agenta putem prirodnog jezika.

Odlično, sada kada razumijemo tijek rada, konfigurirajmo agenta za AI koji će koristiti vanjske alate putem MCP-a i tako proširiti svoje mogućnosti!

## Preduvjeti

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit za Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 i projekt Microsoft Foundry s implementiranim modelom.
  Zahtjevi prema modelu mogu uzrokovati troškove.

## Vježba: Korištenje poslužitelja

U ovoj ćete vježbi izraditi, pokrenuti i poboljšati agenta za AI s alatima iz
MCP poslužitelja unutar Visual Studio Codea pomoću Microsoft Foundry Toolkita.

### -0- Pripremni korak: dodajte implementaciju Microsoft Foundry GPT-5.1

Izradite resurs Microsoft Foundry, implementirajte **GPT-5.1**, i dodajte implementaciju
u **Moji modeli**. Pri odabiru implementacije proučite
[raspored povlačenja modela iz upotrebe](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
.

1. Otvorite **Microsoft Foundry Toolkit** na **traci aktivnosti**.
1. U odjeljku **Katalog** odaberite **Modeli** da biste otvorili **Katalog modela**. Odabirom stavke **Modeli** otvara se **Katalog modela** na novoj kartici uređivača.
1. Povežite svoj projekt Microsoft Foundry i odaberite svoju implementaciju **GPT-5.1** .
1. Kliknite **+ Dodaj** da biste dodali implementaciju na popis **Moji modeli** .
1. Na **traci aktivnosti**, provjerite pojavljuje li se implementacija na popisu.

### -1- Izradite agenta

Agent **Agent (Prompt) Builder** omogućuje vam izradu i prilagodbu vlastitih agenata koji se temelje na umjetnoj inteligenciji. U ovom ćete odjeljku izraditi novog agenta i dodijeliti mu model koji će pokretati razgovor.

1. Otvorite **Microsoft Foundry Toolkit** na **traci aktivnosti**.
1. U odjeljku **Alati** odaberite **Agent (Prompt) Builder**. Odabirom stavke **Agent (Prompt) Builder** otvara se **Agent (Prompt) Builder** na novoj kartici uređivača.
1. Kliknite gumb **+ Novi agent** . Proširenje će pokrenuti čarobnjak za postavljanje putem **palete naredbi**.
1. Unesite naziv **Kalkulatorski agent** i pritisnite **Enter**.
1. U odjeljku **Agent (Prompt) Builder**, odaberite svoju implementaciju Foundryja **GPT-5.1** .

### -2- Izradite sistemski upit za agenta

Nakon izrade kostura agenta vrijeme je da definirate njegovu osobnost i svrhu. U ovom ćete odjeljku upotrijebiti značajku **Generiraj sistemski upit** da biste opisali željeno ponašanje agenta — u ovom slučaju kalkulatorskog agenta — i zatražili od modela da za vas napiše sistemski upit.

1. U odjeljku **Upiti** kliknite gumb **Generiraj sistemski upit** . Taj se gumb otvara u sastavljaču upita koji koristi umjetnu inteligenciju za generiranje sistemskog upita za agenta.
1. U prozoru **Generiraj upit** unesite sljedeće: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Kliknite gumb **Generiraj** . U donjem desnom kutu pojavit će se obavijest koja potvrđuje da se sistemski upit generira. Kada generiranje upita završi, upit će se pojaviti u polju **Sistemski upit** u sučelju **Agent (Prompt) Builder**.
1. Pregledajte **sistemski upit** i po potrebi ga izmijenite.

### -3- Izradite MCP poslužitelj

Sada kada ste definirali sistemski upit agenta — koji usmjerava njegovo ponašanje i odgovore — vrijeme je da agentu omogućite praktične funkcije. U ovom ćete odjeljku izraditi MCP poslužitelj kalkulatora s alatima za zbrajanje, oduzimanje, množenje i dijeljenje. Taj će poslužitelj agentu omogućiti izvođenje matematičkih operacija u stvarnom vremenu kao odgovor na upite na prirodnom jeziku.

![Snimka zaslona donjeg dijela sučelja kalkulatorskog agenta u Microsoft Foundry Toolkitu za Visual Studio Code.](../../../../translated_images/hr/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit sadrži predloške za izradu MCP poslužitelja. Upotrijebit ćemo
Python predložak za MCP poslužitelj kalkulatora.

Za ovu lokalnu vježbu poslužitelj ograničite na loopback. Nemojte slati osjetljive
podatke u upitima ni dijeliti vjerodajnice; davatelj modela prima upite.

*Napomena*: Toolkit trenutačno podržava Python i TypeScript predloške za MCP.

1. U odjeljku **Alati** u sučelju **Agent (Prompt) Builder**, kliknite gumb **+ MCP poslužitelj** . Proširenje će pokrenuti čarobnjak za postavljanje putem **palete naredbi**.
1. Odaberite **+ Dodaj poslužitelj**.
1. Odaberite **Izradi novi MCP poslužitelj**.
1. Odaberite **python-weather** kao predložak.
1. Odaberite **Zadana mapa** za spremanje predloška MCP poslužitelja.
1. Unesite sljedeći naziv poslužitelja: **Kalkulator**
1. Otvorit će se novi prozor Visual Studio Codea. Odaberite **Da, vjerujem autorima**.
1. U terminalu (**Terminal** > **Novi terminal**)izradite virtualno okruženje: `python -m venv .venv`
1. U terminalu aktivirajte virtualno okruženje:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. Otvorite **pyproject.toml** i provjerite je li `mcp` ovisnost vezana uz Python SDK verzije 2.x koji se upotrebljava u ovoj lekciji: `"mcp[cli]>=2.3.0,<3"`.
1. U terminalu instalirajte ovisnosti: `pip install -e .[dev]`
1. U prikazu **Eksplorer** na **traci aktivnosti**, proširite direktorij **src** i odaberite **server.py** da biste otvorili datoteku u uređivaču.
1. Zamijenite kod u datoteci **server.py** sljedećim kodom i spremite je:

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

1. Otvorite **src/\_\_init\_\_.py**. U mcp 2.x, `host` i `port` prosljeđuju se funkciji `server.run()` umjesto da se postavljaju na `server.settings`. Ako predložak sadrži `server.settings.port = port` i `server.settings.host = "127.0.0.1"`, uklonite ta dva retka i promijenite poziv `server.run(...)` u istoj grani tako da poslužitelj koristi Streamable HTTP transport (krajnju točku `/mcp`) umjesto zastarjelog SSE transporta:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Otvorite **.aitk/mcp.json**. Ako unos poslužitelja koristi `"type": "sse"` s URL-om koji završava na `/sse`, promijenite ga tako da se Agent Builder poveže s krajnjom točkom Streamable HTTP (zadržite naziv poslužitelja i priključak koje je generirao predložak):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Pokrenite agenta s MCP poslužiteljem kalkulatora

Sada kada agent ima alate, vrijeme je da ih upotrijebite! U ovom ćete odjeljku slati upite agentu da biste testirali i provjerili koristi li agent odgovarajući alat iz MCP poslužitelja kalkulatora.

![Snimka zaslona kalkulatorskog agenta koji poziva MCP alate kalkulatora u Microsoft Foundry Toolkitu.](../../../../translated_images/hr/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Pokrenut ćete MCP poslužitelj kalkulatora na lokalnom računalu. Sučelje **Agent
Builder** sadrži MCP klijent koji se povezuje s njim.

1. Pritisnite `F5` da biste pokrenuli ispravljanje pogrešaka u MCP poslužitelju. Sučelje **Agent (Prompt) Builder** otvorit će se na novoj kartici uređivača. Status poslužitelja vidljiv je u terminalu.
1. U polje **Korisnički upit** u sučelju **Agent (Prompt) Builder**, unesite sljedeći upit: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Kliknite gumb **Pokreni** da biste generirali odgovor agenta.
1. Pregledajte izlaz agenta. Točan aritmetički rezultat je **$55**.
1. Provjerite pojedinosti poziva alata. Model može odabrati druge alate ili odgovoriti
   bez upotrebe alata. Pokretanje koje se oslanja na alate moglo bi izgledati ovako:
    - Agent odabire alate **množenja** i **oduzimanja** .
    - Odgovarajuće vrijednosti `a` i `b` dodjeljuju se alatu za **množenje** .
    - Odgovarajuće vrijednosti `a` i `b` dodjeljuju se alatu za **oduzimanje** .
    - Odgovor svakog alata naveden je u odgovarajućem odjeljku **Odgovor alata**.
    - Konačni izlaz modela naveden je u završnom odjeljku **Odgovor modela**.
1. Pošaljite dodatne upite da biste dodatno testirali agenta. Postojeći upit možete izmijeniti u polju **Korisnički upit** tako da kliknete polje i zamijenite postojeći upit.
1. Kada završite s testiranjem agenta, poslužitelj možete zaustaviti putem **terminala** tako da unesete **CTRL/CMD+C** za izlaz.

## Otklanjanje poteškoća

Ako instalacija ovisnosti ne uspije, provjerite verziju Pythona i izlaz
terminala, a zatim pokušajte ponovno nakon aktivacije virtualnog okruženja. Ako se agent
ne može povezati, provjerite generirani priključak i izlaz poslužitelja u terminalu.

## Zadatak

Pokušajte dodati još jedan unos alata u datoteku **server.py** datoteku (npr. vratiti kvadratni korijen broja). Pošaljite dodatne upite zbog kojih bi agent morao upotrijebiti vaš novi alat (ili postojeće alate). Ne zaboravite ponovno pokrenuti poslužitelj da bi se učitali novododani alati.

## Rješenje

[Rješenje](./solution/README.md)

## Ključne zaključne napomene

Ključne zaključne napomene iz ovog poglavlja:

- Microsoft Foundry Toolkit može koristiti MCP poslužitelje i njihove alate.
- MCP poslužiteljima možete dodavati nove alate i tako proširiti mogućnosti agenta u skladu s promjenjivim zahtjevima.
- Microsoft Foundry Toolkit sadrži predloške MCP poslužitelja za izradu prilagođenih alata.

## Provjerite svoje razumijevanje

Što trebate učiniti nakon dodavanja alata pokrenutom poslužitelju? Ponovno pokrenite
poslužitelj, a zatim provjerite otkriva li domaćin novi alat i poziva li ga.

## Dodatni resursi

- [Dokumentacija za Microsoft Foundry Toolkit](https://aka.ms/AIToolkit/doc)

## Što slijedi

Vratite se na [put učenja](../README.md#your-learning-path) da biste nastavili
ključne lekcije i sigurnosna faza.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->