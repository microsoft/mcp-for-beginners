# Python-esimerkki: Foundry Toolboxia käyttävä isännöity agentti

**Valinnainen – pilvi vaaditaan.** Tämä esimerkki kuuluu kurssin
[oppituntiin 5.18](../README.md), joka ei kuulu maksuttomaan aloittelijapolkuun.

> [!WARNING]
> **Edellyttää Azurea (maksullisia resursseja).** Tarvitset Azure-tilauksen,
> Microsoft Foundry -projektin, jossa on toolbox, sekä käyttöönotetun mallin. Nämä
> resurssit voivat maksaa niin kauan kuin ne ovat käytössä. Noudata ohjeita kohdassa
> [Siivoaminen](#clean-up) kun olet valmis.

<!-- Separate callouts. -->

> Tässä oppitunnissa käytetään määrityksen versiota [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Isännöidyn päätepisteen huomautus:** Tämä kohde koskee tämän kurssin paikallista koodia
ja työkaluja, ei isännöityä Foundry Toolbox -päätepistettä. Tämä esimerkki ei
vahvista, mitä MCP-versiota kyseinen päätepiste käyttää. Lue huomautus
[oppitunnissa 5.18](../README.md) ennen kuin luotat mihinkään `2026-07-28` toimintaan, ja
seuraa edistymistä kohdassa [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Sisältö

| Tiedosto | Tarkoitus |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Isännöity agentti, joka toimii tiedostossa `http://localhost:8088`. Hakee työkalunsa toolboxista, jossa on `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Lähettää agentille kysymyksen ja pyytää sinulta hyväksynnän ennen kuin hyväksyntää vaativa työkalu suoritetaan. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Hyväksynnän tarkistus: vain vakiokirjastoa, joten sitä on helppo testata. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Hyväksynnän tarkistuksen offline-testit. Azurea ei tarvita. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Asetustesi pohja. Kopioi se tiedostoon `.env`; älä koskaan lisää sitä versionhallintaan `.env`. |

## Vaatimukset

- Python 3.13 tai uudempi.
- Azure-tilaus, Foundry-projekti, käyttöönotettu keskustelumalli ja
  toolbox. Merkitse hyväksyntäesittelyä varten yksi toolboxin työkalu
  `require_approval=always`:ksi. Katso
  [Hae toolboxin päätepiste](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Käytössä on [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  kirjautuneena tunnuksella `az login`, jolla on pääsy projektiin.

## Määrittäminen

Suorita nämä komennot tästä `python` kansiosta:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Muokkaa tiedostoa `.env` ja määritä seuraavat:

- `FOUNDRY_PROJECT_ENDPOINT`: projektisi päätepiste,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: mallin käyttöönoton nimi.
- `TOOLBOX_NAME`: toolboxin nimi. Agentti käyttää toolboxin oletus
  versiota.
- Valinnainen `TOOLBOX_ENDPOINT`: aseta se versioituun päätepisteeseen
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) kiinnittääksesi yhden
  version. Se ohittaa asetuksen `TOOLBOX_NAME`.

## Offline-testien suorittaminen

Nämä testit tarkistavat hyväksyntäsäännöt ilman Azurea:

```bash
python -m pytest -q
```

## Agentin ja kutsujan suorittaminen

1. Käynnistä isännöity agentti yhdessä päätteessä:

   ```bash
   python main.py
   ```

2. Avaa toisessa päätteessä (sama virtuaaliympäristö aktiivisena), esitä
   kysymys, joka vaatii hyväksyntätyökalusi käyttöä:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Kun agentti haluaa käyttää hyväksyntää vaativaa työkalua, kutsuja näyttää työkalun
   nimen ja argumentit ja pyytää `Approve this MCP tool call? (y/N):`. Kirjoita `n`
   (tai paina Enter) ja varmista, ettei työkalu käynnisty. Suorita kutsuja
   uudelleen ja kirjoita `y` salliaksesi työkalun suorittamisen.

Jos ohjaat syötettä kutsujalle putkesta tai suoritat sen ilman päätettä, se hylkää kaikki
hyväksyntäpyynnöt kysymättä. Kutsuja ei koskaan lähetä `"store": false`,
sillä isäntä tarvitsee tallennetun tilan voidakseen yhdistää vastauksesi pyyntöönsä. Katso
[Hyväksynnästä vastaa koodisi](../README.md#approval-is-your-codes-job).

## Siivoaminen

1. Pysäytä agentti painamalla Ctrl+C, poista `.env`, ja
   poistu virtuaaliympäristöstä ja poista `.venv` jos et tarvitse sitä.
2. Poista toolbox ja muut luomasi resurssit. Noudata ohjeita kohdassa
   [Siivoa lopuksi](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->