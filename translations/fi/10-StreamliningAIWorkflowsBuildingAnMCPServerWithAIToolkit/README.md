# MCP-työnkulkujen rakentaminen Microsoft Foundry Toolkitilla

Edellisen oppimispolun oppitunti: [Moduuli 07: Varhaisen käyttöönoton opit](../07-LessonsfromEarlyAdoption/README.md).
Sovella MCP-konsepteja selainagenttiin, sääpalvelimeen ja
valtuutettuun Git-/editorityönkulkuun.
Tässä oppitunnissa käytetään [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tämä on **keskitason** laajennus aloituspolkuun. Suorita ensin
aiemmat MCP-asiakkaita, palvelimia ja työkaluja käsittelevät oppitunnit. Kuhunkin harjoitukseen kuluu
**45–90 minuuttia**, ohjelmistojen asennus, lataukset ja mahdollinen pilvipalveluiden
käyttöönotto pois lukien. Harjoitukset perustuvat toisiinsa; Inspector-sivu on
valinnainen viite, jota käytetään harjoituksissa 2–4.

Agentti **agentti** on sovellus, joka käyttää mallia ja työkaluja suorittaakseen
tehtävän. MCP:n **isäntä** suorittaa agentin, MCP- **asiakas** yhdistää sen
**palvelimeen**, ja palvelin tarjoaa ominaisuuksia, kuten työkaluja. Työkalu suorittaa
toiminnon, resurssi tarjoaa tietoja ja kehote antaa uudelleenkäytettävän viestin
mallin. Käyttöönotto **käyttöönotto** on palveluntarjoajasi mallille antama nimetty instanssi.
Esimerkiksi selainharjoituksen Python-agentti on isäntä, `mcp.Client` on
asiakas ja selainadapteri palvelin.
**stdio** yhdistää paikallisen asiakkaan ja palvelimen vakiosyötteen ja -tulosteen kautta.
Streamable HTTP käyttää sen sijaan HTTP-pyyntöjä; `127.0.0.1` on nykyisen
tietokoneen loopback-osoite, ei julkinen verkko-osoite.

## Oppimispolku

| Harjoitus | Mitä opit | Suoritettava esimerkki |
| --- | --- | --- |
| [1: Mallien ja agenttien tarkastelu](lab1/README.md) | Vertaa käyttöönottoja, suunnittele kehotteita ja tunnista isännän/asiakkaan/ja palvelimen välinen raja | Tässä vain käyttöliittymää käyttävässä harjoituksessa ei ole MCP-palvelinta |
| [2: Selainagentin yhdistäminen](lab2/README.md) | Etsi työkaluja, automatisoi Chromium ja muunna työkalukutsut mallipalveluntarjoajan kutsuiksi | [Selainadapteri ja agentti](lab2/code/README.md) |
| [3: Sääpalvelimen rakentaminen](lab3/README.md) | Julkaise tyypitettyjä työkaluja, resursseja ja kehotteita; selvitä stdio- ja HTTP-yhteyksien ongelmia | [Sääesimerkki](lab3/code/weather_mcp/README.md) |
| [4: Kehitystyönkulun automatisointi](lab4/README.md) | Valtuuta GitHub-kloonaus ja editorin käynnistys; testaa ilman ulkoisia kirjoitustoimintoja | [Git-/editoriesimerkki](lab4/code/github_mcp_server/README.md) |

Alkuperäinen [työpajavideo](https://youtu.be/r34Csn3rkeQ) ja kuvakaappaukset
ovat ajalta ennen tätä siirtymää. Käytä versionhallintaan tallennettua koodia ja komentoja sen sijaan, että
yrittäisit rekonstruoida Toolkitin vanhoja mallipohjatiedostoja.

## Versiot ja esitiedot

Toistettavan ympäristön perustana ovat CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, ja valinnainen Inspector **2.18.0** sekä Node.js **26.14.0 LTS**.
Mallipalveluntarjoajan ja selainkirjaston kiinnitetyt versiot ovat testattuja ja saatavilla olevia versioita,
eivät väitteitä siitä, että ne olisivat uusimmat julkaistut paketit.

Asenna ensin Python ja Git. Visuaalisia harjoituksia varten asenna VS Code,
Python- ja Python Debugger -laajennukset sekä
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot on valinnainen. Oletusarvoiset selain- ja
säätyönkulut/tai automaattiset testit eivät edellytä Azure-resurssia tai tunnistetietoja.

**Microsoft Foundry** on nykyinen tuotenimi. Toolkitin käyttöliittymän tekstit ja
palveluntarjoajan saatavuus riippuvat laajennuksen versiosta ja tilistä. Mallin
käyttöönoton nimi määräytyy resurssisi mukaan; älä korvaa sitä vanhassa kuvakaappauksessa näkyvällä mallin nimellä. Valinnainen agentti käyttää
Azure OpenAI in Microsoft Foundry Modelsin v1-rajapintaa
[osoitteessa](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
osoitteessa `/openai/v1/`, ei käytöstä poistettua GitHub Models -päätepistettä tai vanhentunutta esiversion rajapintaa.

## Koko moduulin asentaminen ja testaaminen

Suorita nämä PowerShell-komennot tästä hakemistosta. Lyhyt virtuaaliympäristön
polku auttaa välttämään Windowsin vanhan enimmäispituusrajoituksen `pywin32` riippuvuudelle.
Luo uusi ympäristö sen sijaan, että käyttäisit uudelleen toisen projektin tulkkiympäristöä.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Testien odotetaan palauttavan jokin muu kuin nolla testimäärä ilman virheitä. Agentin oletusajo käynnistää
Chromiumin, siirtyy mukana toimitetulle sivulle ja tulostaa `resultType: "complete"` arvolla
`structuredContent.title` arvoksi `MCP browser lesson`. Se ei kutsu mallia.
macOS:ssä/ja Linuxissa käytä `python3`-asetusta, lyhyttä polkua kuten `/tmp/mcp10-env`ja kyseisen
ympäristön `bin/python`-arvoa; Playwrightin Linux-järjestelmävaatimusten asentaminen saattaa edellyttää
`python -m playwright install --with-deps chromium`.

Tallennetut lukitustiedostot kirjaavat riippuvuuksien tarkat versiot ja tiivisteet. Vaihtoehtona
pipille voit asentaa uv:n **0.13.10** ja suorittaa:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Nämä oppitunnit suoritetaan lähdekoodista, eivätkä ne ole asennettuja Python-jakelupaketteja. Jos
pakettien isäntäpalvelu ei ole käytettävissä, käytä hyväksyttyä peilipalvelinta tai selvitä TLS-
ongelma; älä poista varmenteen tarkistusta käytöstä. Katso
[Inspectorin asennusohjeet](inspector/README.md) valinnaista lähdekoodista kääntämistä varten.

### Riippuvuuksien muuttaminen

Pidä `pyproject.toml`, `uv.lock`, ja `requirements.lock` synkronoituina. Kun olet tehnyt
tarkoituksellisen riippuvuusmuutoksen, luo molemmat lukitustiedostot uudelleen tästä hakemistosta dokumentoidulla uv-versiolla:
dokumentoidulla uv-versiolla:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

Päivitä yllä oleva versioperusta tarvittaessa. Esimerkin validointityönkulku
tarkistaa, että luettelo vastaa tiedostoa `uv.lock` ja että tiivisteillä tarkistetut
vaatimukset vastaavat lukittua vientitiedostoa. Sen jälkeen se testaa molemmat dokumentoidut asennustavat erillisissä puhtaissa ympäristöissä, mukaan lukien paikallisen HTTP-asiakkaan ja
palvelimen/testit sekä selainagentin oletusarvoisen paikallisen sivun työnkulun. Nämä tarkistukset eivät
varmista valinnaisen reaaliaikaisen mallikäytön, Azureen kirjautumisen tai ulkoisten GitHub-kirjoitusten toimivuutta.
varmista valinnaisen reaaliaikaisen mallikäytön, Azureen kirjautumisen tai ulkoisten GitHub-kirjoitusten toimivuutta.

## Yhteyden ymmärtäminen

Näissä esimerkeissä asiakas voi löytää palvelimen tunnistetiedot,
tuetut versiot ja ominaisuudet. Asiakas käyttää
`Client(..., mode="2026-07-28")` ja sen jälkeen
`client.session.send_discover("2026-07-28")`, tarkistaa tyypitetyn vastauksen
ja ottaa sen käyttöön. Näin ohitetaan synteettinen löytövälimuisti, jonka
nimenomaisen version tila täyttää. Menettely tarkistaa mainostetun version eikä koskaan
siirry käyttämään `initialize`SDK 2.3.0 käsittelee pyyntökohtaisen version, asiakkaan ominaisuudet
ja tunnistetietojen metatiedot, HTTP- `Mcp-Method`/`Mcp-Name` otsakkeet sekä palvelimen tunnistetiedot,
välimuistivihjeet ja `resultType`. Kukin HTTP-pyyntö on itsenäinen;
esimerkeissä ei käytetä `Mcp-Session-Id`, jatkettavaa SSE:tä eikä implisiittistä yhteystilaa.

Testit käyttävät SDK-reittejä työkaluille, resursseille ja kehotteille. Niissä käytetään
synteettistä säätietoa, väliaikaista paikallista Git-tietovarastoa, tallennettua editorin
käynnistyskutsua ja simuloituja palveluntarjoajan vastauksia. Ne eivät luo GitHub-
tietovarastoja, avaa editoria, ota käyttöön Azureen tai aiheuta mallikustannuksia.

## Yhdistä ja ota käyttöön turvallisesti

Suosi stdio-yhteyttä työpöytätyökaluissa. HTTP sidotaan vain osoitteeseen `127.0.0.1`; sen Host-/Origin-sallittujen luettelo
on käytössä. Pilvipalvelussa toimiva agentti ei voi käyttää paikallista loopback-
osoitettasi. Harjoitusten HTTP-palvelimissa ei ole todennusta, eivätkä ne ole tuotantopalveluita.
Älä altista niitä julkisten tunnelien kautta tai muuta sidontaosoitetta
-arvoksi `0.0.0.0` oikotienä.

Toteuta tuotantokäyttöä varten TLS, MCP-valtuutus yleisöön sidotuilla tunnuksilla,
käyttäjäkohtaiset työkalujen käyttöoikeudet, eksplisiittinen alkuperän sallittujen luettelo, kiintiöt, aikakatkaisut
ja eristetyt työntekijäprosessit. Älä välitä palveluntarjoajan tunnistetietoja MCP-palvelimille tai
hyväksy palvelimen/sivutekstiä valtuutukseksi muutosten tekemiseen. Tutustu
[MCP:n tietoturvan parhaisiin käytäntöihin](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
ennen käyttöönottoa.

## Vianmääritys

- Jos `python --version` ei ole 3.13.17, asenna kyseinen versio ja luo
  ympäristö uudelleen ennen lukitustiedoston asentamista.
- Jos Chromiumia ei ole asennettu, suorita komento `playwright install chromium` uudelleen
  käyttäen samaa `$python` tulkkia kuin agentin suorittamisessa.
- Jos portti 3001 on jo käytössä, pysäytä toinen palvelin ennen seuraavan käynnistämistä
  tai määritä `PORT` ja päivitä asiakkaan URL-osoite.
- Jos `server/discover` aikakatkaistaan, tarkista Python-versio, ympäristö ja
  palvelimen virheet. Ajo ei ole onnistunut ennen kuin etsintä on valmis.
- Testi, jossa käytetään testifixturea, ei osoita, että reaaliaikainen palveluntarjoaja, GitHub-kloonaus
  tai työpöytäisäntä toimii. Suorita kunkin harjoituksen valinnaiset reaaliaikaiset vaiheet erikseen.

## Seuraavat vaiheet

Aloita [harjoituksesta 1](lab1/README.md). Jatka harjoituksen 4 jälkeen
[moduuliin 11: MCP-palvelimen käytännön harjoitukset](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->