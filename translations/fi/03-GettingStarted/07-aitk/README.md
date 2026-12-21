# Microsoft Foundry Toolkit for Visual Studio Code -palvelimen käyttäminen

Tämä oppitunti perustuu versioon [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Aloittelija; valinnainen. **Arvioitu kesto:** 45–90 minuuttia, pois lukien
käyttöönotto. **Edellytys:** [Ensimmäinen palvelimesi](../01-first-server/README.md).

**Valinnainen polku:** Aloita oppaasta [ensimmäinen palvelimesi](../01-first-server/README.md);
ja palaa sen jälkeen [oppimispolulle](../README.md#your-learning-path).

Kun rakennat tekoälyagenttia, kyse ei ole vain älykkäiden vastausten tuottamisesta, vaan myös siitä, että agentti pystyy toimimaan. Tässä tulee avuksi Model Context Protocol (MCP) MCP:n avulla agentit voivat helposti käyttää ulkoisia työkaluja ja palveluita yhdenmukaisella tavalla. Ajattele sitä agentin liittämisenä työkalupakkiin, jota se voi *todella* käyttää.
Tämä on vain vertauskuva, ei Microsoft Foundry Toolbox -tuote; katso
[Toolkitin, Toolboxin ja sillan erot](#toolkit-vs-toolbox-vs-bridge).

Oletetaan, että yhdistät agentin laskin-MCP-palvelimeesi. Yhtäkkiä agentti voi suorittaa matemaattisia laskutoimituksia pelkän kehotteen, kuten ”Paljonko on 47 kertaa 89?”, perusteella – logiikkaa ei tarvitse kovakoodata eikä mukautettuja ohjelmointirajapintoja rakentaa.

## Yleiskatsaus

Tässä oppitunnissa käsitellään laskin-MCP-palvelimen yhdistämistä agenttiin käyttämällä
[Microsoft Foundry Toolkit for Visual Studio Codea](https://aka.ms/AIToolkit),
jotta agentti voi suorittaa matemaattisia laskutoimituksia luonnollisella kielellä.

Microsoft Foundry Toolkit sujuvoittaa generatiivisten
tekoälysovellusten kehittämistä ja testaamista paikallisilla ja pilvipalvelimissa isännöidyillä malleilla.

*Huomautus*: Toolkit tukee tällä hetkellä Python- ja TypeScript-MCP-malleja.

## Toolkitin, Toolboxin ja sillan erot

Kolmella samankaltaisella nimellä tarkoitetaan eri asioita
([sanastosta](../../00-Introduction/glossary.md#foundry-toolkit)).

| Nimi | Mikä se on | Milloin sitä käytetään | Lisätietoja |
| --- | --- | --- | --- |
| **Foundry Toolkit** | Visual Studio Code -laajennus, jota käytetään tässä oppitunnissa | Kehität agentteja ja MCP-palvelimia editorissasi | [Toolkitin yleiskatsaus](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Hallittu MCP-päätepiste Foundry-projektissa monille työkaluille: MCP-palvelimille, OpenAPI:lle, A2A:lle, verkkohakuihin ja muuhun | Useat agentit tarvitsevat yhden hallitun päätepisteen; edellyttää Azurea (maksullisia resursseja) | [Toolboxin yleiskatsaus](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP-silta** | Kurssin toimintamalli: isäntäkoodisi tarjoaa MCP-työkaluja Foundry-agentille funktiotyökaluina | Haluat, että koodisi hyväksyy ja suorittaa jokaisen kutsun | [Oppitunti 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) ja [funktiokutsut](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit voi luoda aloituskoodin työkalupakkia varten. Työkalu, jonka kohdalla on merkintä
`require_approval=always` ei estä `tools/call`, joten agenttisi koodin on
[kysyttävä käyttäjältä ensin](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Protokollaa koskeva huomautus:** Toolboxin yhteensopivuutta MCP 2026-07-28:n kanssa ei ole
> testattu; tämä kurssi ei esitä yhteensopivuutta koskevia väitteitä. Seuraa asiaa kohdassa
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Oppimistavoitteet

Tämän oppitunnin jälkeen osaat:

- Käyttää MCP-palvelinta Microsoft Foundry Toolkitillä.
- Määrittää agentin asetukset niin, että se löytää ja käyttää MCP-palvelimen tarjoamia työkaluja.
- Käyttää MCP-työkaluja luonnollisella kielellä.

## Lähestymistapa

Näin etenemme yleisellä tasolla:

- Luodaan agentti ja määritetään sen järjestelmäkehote.
- Luodaan laskintyökaluja sisältävä MCP-palvelin.
- Yhdistetään Agent Builder MCP-palvelimeen.
- Testataan agentin työkalukutsuja luonnollisella kielellä.

Nyt kun ymmärrämme työnkulun, määritetään tekoälyagentti hyödyntämään ulkoisia työkaluja MCP:n kautta ja laajentamaan sen ominaisuuksia!

## Edellytykset

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 ja Microsoft Foundry -projekti, jossa on mallin käyttöönotto.
  Mallipyyntöjen käytöstä voi aiheutua kuluja.

## Harjoitus: Palvelimen käyttäminen

Tässä harjoituksessa rakennat, suoritat ja laajennat työkaluja sisältävää tekoälyagenttia, joka käyttää
Visual Studio Coden sisäistä MCP-palvelinta Microsoft Foundry Toolkitillä.

### -0- Alkuvaihe: ota käyttöön Microsoft Foundry GPT-5.1

Luo Microsoft Foundry -resurssi, ota käyttöön **GPT-5.1**, ja lisää käyttöönotto
kohtaan **My Models**. Tarkista
[mallien poistumisaikataulu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
kun valitset käyttöönottoa.

1. Avaa **Microsoft Foundry Toolkit** toimintopalkista **Toimintopalkki**.
1. Valitse osion **Luettelo** kohdasta **Mallit** avataksesi **malliluettelon**. Valitsemalla **Mallit** avaat **malliluettelon** uudella editorivälilehdellä.
1. Yhdistä Microsoft Foundry -projekti ja valitse **GPT-5.1** käyttöönotto.
1. Valitse **+ Lisää** lisätäksesi käyttöönoton **My Models** luetteloon.
1. Varmista **toimintopalkista**, että käyttöönotto näkyy luettelossa.

### -1- Agentin luominen

Agent **Agent (Prompt) Builder** -toiminnolla voit luoda ja mukauttaa omia tekoälypohjaisia agenttejasi. Tässä osiossa luot uuden agentin ja määrität sille keskustelua ohjaavan mallin.

1. Avaa **Microsoft Foundry Toolkit** toimintopalkista **Toimintopalkki**.
1. Valitse osion **Työkalut** kohdasta **Agent (Prompt) Builder**. Valitsemalla **Agent (Prompt) Builder** avaat **Agent (Prompt) Builder** -toiminnon uudella editorivälilehdellä.
1. Valitse painike **+ New Agent** . Laajennus käynnistää ohjatun määrityksen komentopaletin kautta **Komentopaletti**.
1. Anna nimeksi **Calculator Agent** ja paina **Enter**.
1. Valitse osiossa **Agent (Prompt) Builder**, käyttöönotettu **GPT-5.1** Foundry-malli.

### -2- Agentin järjestelmäkehotteen luominen

Kun agentin perusrakenne on luotu, on aika määrittää sen persoonallisuus ja tarkoitus. Tässä osiossa käytät toimintoa **Luo järjestelmäkehote** kuvaamaan agentin aiottua toimintaa – tässä tapauksessa laskinagentin – ja annat mallin kirjoittaa järjestelmäkehotteen puolestasi.

1. Valitse osion **Kehotteet** kohdasta painike **Luo järjestelmäkehote** . Painike avaa kehotetyökalun, joka hyödyntää tekoälyä agentin järjestelmäkehotteen luomiseen.
1. Kirjoita ikkunaan **Luo kehote** seuraava: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Valitse painike **Luo** . Oikeaan alakulmaan ilmestyy ilmoitus, joka vahvistaa järjestelmäkehotteen luonnin olevan käynnissä. Kun kehote on luotu, se näkyy kentässä **Järjestelmäkehote** toiminnossa **Agent (Prompt) Builder**.
1. Tarkista **järjestelmäkehote** ja muokkaa sitä tarvittaessa.

### -3- MCP-palvelimen luominen

Nyt kun olet määrittänyt agentin toimintaa ja vastauksia ohjaavan järjestelmäkehotteen, on aika varustaa agentti käytännöllisillä ominaisuuksilla. Tässä osiossa luot laskin-MCP-palvelimen, jonka työkaluilla suoritetaan yhteen-, vähennys-, kerto- ja jakolaskuja. Palvelimen avulla agentti voi suorittaa matemaattisia laskutoimituksia reaaliaikaisesti luonnollisen kielen kehotteiden perusteella.

![Kuvakaappaus Microsoft Foundry Toolkit for Visual Studio Coden Calculator Agent -käyttöliittymän alaosasta.](../../../../translated_images/fi/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit sisältää MCP-palvelimien luontiin tarkoitettuja malleja. Käytämme
Python-mallia laskin-MCP-palvelimen luomiseen.

Pidä palvelin sidottuna loopback-osoitteeseen tätä paikallista harjoitusta varten. Älä lähetä arkaluonteisia
tietoja kehotteissa tai jaa tunnistetietoja; mallin tarjoaja vastaanottaa kehotteet.

*Huomautus*: Toolkit tukee tällä hetkellä Python- ja TypeScript-MCP-malleja.

1. Valitse osion **Työkalut** kohdassa **Agent (Prompt) Builder**, painike **+ MCP Server** . Laajennus käynnistää ohjatun määrityksen komentopaletin kautta **Komentopaletti**.
1. Valitse **+ Lisää palvelin**.
1. Valitse **Luo uusi MCP-palvelin**.
1. Valitse **python-weather** malliksi.
1. Valitse **Oletuskansio** MCP-palvelinmallin tallennusta varten.
1. Anna palvelimelle seuraava nimi: **Calculator**
1. Uusi Visual Studio Code -ikkuna avautuu. Valitse **Kyllä, luotan tekijöihin**.
1. Luo virtuaaliympäristö päätteessä komennolla (**Pääte** > **Uusi pääte**): `python -m venv .venv`
1. Aktivoi virtuaaliympäristö päätteessä:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. Avaa **pyproject.toml** ja varmista, että `mcp` riippuvuus on kiinnitetty tässä oppitunnissa käytettyyn Python SDK:n 2.x-versioon: `"mcp[cli]>=2.3.0,<3"`.
1. Asenna riippuvuudet päätteessä: `pip install -e .[dev]`
1. Laajenna **Resurssienhallinta** näkymässä **toimintopalkin**, kansio **src** ja valitse **server.py** avataksesi tiedoston editorissa.
1. Korvaa tiedoston **server.py** koodi seuraavalla ja tallenna tiedosto:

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

1. Avaa **src/\_\_init\_\_.py**. MCP:n 2.x-versiossa `host` ja `port` välitetään funktiolle `server.run()` sen sijaan, että ne asetettaisiin funktiossa `server.settings`. Jos malli sisältää kohdat `server.settings.port = port` ja `server.settings.host = "127.0.0.1"`, poista nämä kaksi riviä ja muuta saman haaran `server.run(...)` kutsua, jotta palvelin käyttää Streamable HTTP -siirtotapaa (päätepisteessä `/mcp`) vanhentuneen SSE-siirtotavan sijaan:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Avaa **.aitk/mcp.json**. Jos palvelinmääritys käyttää asetusta `"type": "sse"` URL-osoitteen lopussa, jonka pääte on `/sse`, muuta määritystä niin, että Agent Builder muodostaa yhteyden Streamable HTTP -päätepisteeseen (säilytä palvelimen nimi ja portti, jotka malli loi):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Agentin suorittaminen laskin-MCP-palvelimen kanssa

Nyt kun agentillasi on työkaluja, on aika käyttää niitä! Tässä osiossa lähetät agentille kehotteita testataksesi ja varmistaaksesi, käyttääkö agentti laskin-MCP-palvelimen sopivaa työkalua.

![Kuvakaappaus Calculator Agentista, joka kutsuu MCP-laskintyökaluja Microsoft Foundry Toolkitissä.](../../../../translated_images/fi/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Suoritat laskin-MCP-palvelimen paikallisella tietokoneellasi. Agentin **Agent
Builder** sisältää siihen yhdistävän MCP-asiakasohjelman.

1. Aloita MCP-palvelimen virheenjäljitys painamalla `F5` . **Agent (Prompt) Builder** avautuu uudella editorivälilehdellä. Palvelimen tila näkyy päätteessä.
1. Kirjoita toiminnon **Käyttäjän kehote** kenttään **Agent (Prompt) Builder**, seuraava kehote: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Valitse painike **Suorita** luodaksesi agentin vastauksen.
1. Tarkista agentin tuloste. Oikea laskutoimituksen tulos on **$55**.
1. Tarkista työkalukutsujen tiedot. Malli voi valita eri työkaluja tai vastata
   käyttämättä työkalua. Työkaluja käyttävä suoritus voi edetä seuraavasti:
    - Agentti valitsee työkalut **kertoa** ja **vähentää** .
    - Vastaavat `a` ja `b` arvot määritetään työkalulle **kertoa** .
    - Vastaavat `a` ja `b` arvot määritetään työkalulle **vähentää** .
    - Kunkin työkalun vastaus annetaan vastaavassa **Työkalun vastaus**.
    - Mallin lopullinen tuloste annetaan lopullisessa **Mallin vastauksessa**.
1. Lähetä lisää kehotteita agentin testaamiseksi. Voit muokata nykyistä kehotetta kentässä **Käyttäjän kehote** napsauttamalla kenttää ja korvaamalla nykyisen kehotteen.
1. Kun olet testannut agentin, voit pysäyttää palvelimen **päätteessä** kirjoittamalla **CTRL/CMD+C** lopettaaksesi.

## Vianmääritys

Jos riippuvuuksien asennus epäonnistuu, tarkista Python-versio ja päätteen
tuloste ja yritä sitten uudelleen virtuaaliympäristön aktivoinnin jälkeen. Jos agentti
ei saa yhteyttä, tarkista luotu portti ja palvelimen päätetuloste.

## Tehtävä

Kokeile lisätä työkalu palvelimen **server.py** tiedostoon (esimerkiksi toiminto, joka palauttaa luvun neliöjuuren). Lähetä lisää kehotteita, jotka edellyttävät agentin käyttävän uutta työkalua (tai olemassa olevia työkaluja). Käynnistä palvelin uudelleen, jotta uudet työkalut latautuvat.

## Ratkaisu

[Ratkaisu](./solution/README.md)

## Keskeiset asiat

Tämän luvun keskeiset asiat ovat seuraavat:

- Microsoft Foundry Toolkitillä voi käyttää MCP-palvelimia ja niiden työkaluja.
- Voit lisätä MCP-palvelimiin uusia työkaluja ja laajentaa agentin ominaisuuksia muuttuvien tarpeiden mukaan.
- Microsoft Foundry Toolkit sisältää MCP-palvelinmalleja mukautettujen työkalujen luomiseen.

## Testaa ymmärrystäsi

Mitä sinun pitäisi tehdä, kun olet lisännyt työkalun käynnissä olevaan palvelimeen? Käynnistä
palvelin uudelleen ja tarkista sitten, että isäntä löytää uuden työkalun ja kutsuu sitä.

## Lisäresurssit

- [Microsoft Foundry Toolkitin dokumentaatio](https://aka.ms/AIToolkit/doc)

## Seuraavaksi

Palaa kohtaan [oppimispolku](../README.md#your-learning-path) jatkaaksesi
keskeiset opit ja turvallisuusvaihe

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->