# Labra 4: GitHub- ja VS Code -työnkulun automatisointi

Rakenna MCP-työkalut, jotka kloonaavat nimenomaisesti valtuutetun GitHub-tietovaraston ja avaavat
tuloksena olevan kansion VS Codessa MCP SDK:n versiolla 2.3.0 **2.3.0**.
Tämä oppitunti perustuu määritykseen [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Taso:** Keskitaso. **Kesto:** 45–90 minuuttia, asennusta, latauksia
ja pilviresurssien käyttöönottoa lukuun ottamatta.

## Oppimistavoitteet

- Erota mallin aikomus käyttäjän valtuutuksesta.
- Rajoita tiedostojärjestelmän ja prosessien käyttöä ennen työkalujen lisäämistä agenttiin.
- Palauta tyypitettyjä tuloksia ja selkeitä suoritusvirheitä.
- Testaa sivuvaikutuksia aiheuttavia työkaluja todellisten MCP-reittien kautta eristetyillä testiaineistoilla.
- Erota paikallinen opetuskoodi todennetusta tuotantopalvelusta.

## Esitiedot

Suorita [Labrat 1–3](../README.md#learning-path). Asenna CPython **3.13.17**
ja Git. Editorin käynnistäminen edellyttää lisäksi VS Codea tai VS Code
Insidersiä sekä käyttäjän nimenomaista hyväksyntää. Virheenkorjauksessa käytetään valinnaista debugpy:tä
**1.8.22** ja [Inspectoria **2.18.0**](../inspector/README.md).
Testeissä ei tarvita mallipalvelun tilausta.

## Suunnittele työkalut

Lue [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Se tarjoaa
`git_clone_repo` ja `open_in_vscode`; kopioitu säätyökalu on poistettu.
Työkalut palauttavat Pydantic-malleja, jotta asiakkaat saavat koneellisesti luettavaa tulostetta.

Operaattori (palvelinta käyttävä henkilö) määrittää erillisen, olemassa olevan
`MCP_WORKSPACE`. Sallittujen arvojen luettelo on nimenomainen luettelo sallituista arvoista.
Jokaisen pyydetyn kansion on sijaittava ratkaistuna sen sisällä. Kloonaaminen edellyttää lisäksi
täsmällistä HTTPS-muotoista GitHub-URL-osoitetta tiedostossa `MCP_ALLOWED_REPOSITORIES`.
Olemassa olevat kohteet hylätään. Git-prosessi ei hae aliprojekteja rekursiivisesti,
ja sen aikakatkaisu on rajattu. Shelliä ei käytetä.

Projektin avaaminen on erillinen sivuvaikutus. Edellytä `MCP_ALLOW_EDITOR=1`
ja luotettua natiivisuoritettavaa tiedostoa hakemistossa `MCP_VSCODE_EXE` tai
`MCP_VSCODE_INSIDERS_EXE`. Työkalut eivät muunna mallin antamaa polkua
shell-komennoksi eivätkä nojaa Windowsin tiedostokytköksiin.

Esimerkiksi huomautus `destructiveHint: false` on kuvailevaa metatietoa, ei
valtuutus. Todennettu käyttöönotto edellyttää silti käyttäjäkohtaisia
käyttöoikeuksia ja vahvistusvaihetta ennen kloonaamista tai editorin käynnistämistä.

## Suorita esimerkki

Noudata [esimerkin täsmällisiä asennusohjeita ja komentoja](code/github_mcp_server/README.md).
Oletusarvoisesti työkalujen etsiminen toimii, mutta molemmat työkalut estävät sivuvaikutukset. Pidä tämä
oletusasetus voimassa, kun tutustut Inspectorissa skeemoihin ja virhetuloksiin.
Kokeile `git_clone_repo` HTTPS-muotoisella GitHub-URL-osoitteella ja uudella suhteellisella kansiolla
ilman sallittujen arvojen luettelon määrittämistä. Odota virheilmoitusta, jonka mukaan tietovarasto ei ole
luettelossa `MCP_ALLOWED_REPOSITORIES`; kloonausta ei pitäisi aloittaa.

Lisää työpöydän Agent Builderiin tai Copilotin agenttitilaan paikallinen
Streamable HTTP -päätepiste manuaalisesti tai määritä stdio-prosessi. Käytä vain
kohdeprotokollaa tukevaa isäntäversiota ja hyväksy vain aiotut työkalut.
Valitse tililläsi käytettävissä oleva malli; älä nojaa mallin nimeen
vanhasta työpajasta.

Kun operaattori on määrittänyt työtilan, tietovarastojen sallittujen luettelon ja editorin,
esimerkkikehote voisi olla:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Työkalukehotteet eivät korvaa isännän pakottamaa vahvistusta. Älä anna
tunnistetietoja äläkä suorita tätä kehotetta oikeaa tietovarastoa vasten automaattisen
validoinnin aikana.

## Testaa ilman ulkoisia muutoksia

Suorita [moduulin juuren validointiympäristöstä](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Git-testi luo ja kloonaa väliaikaisen paikallisen tietovaraston. Se korvaa vain
GitHubin etäpalvelimen lähteen, joten Git ja tiedostojärjestelmä toimivat oikeasti
testiaineiston sisällä. Editoritesti tallentaa natiiviprosessin täsmällisen käynnistyskutsun
avaamatta sovellusta. Toistuva kohde, virheellinen URL-osoite, polun poistuminen sallitulta alueelta,
käyttöoikeus- ja aikakatkaisutapaukset palauttavat selkeät virheet MCP:n kautta.

Nämä testit eivät todista, että GitHubista voi kloonata tai että työpöydän graafinen käyttöliittymä toimii. Suorita tällaiset
tarkistukset vain erillisellä luvalla omassa hakemistossa. Katso
[tuotantorajan](../README.md#connect-and-deploy-safely) ohjeet ennen
minkä tahansa prosesseja käynnistävän palvelun käyttöönottoa.

## Tarkista ja selvitä ongelmat

Miksi esimerkkikehote ei riitä valtuutukseksi? Malli voi pyytää
työkalua, mutta palvelin valvoo työtilaa, URL-osoitteiden sallittujen arvojen luetteloa ja editorin
valintaa; tuotantoisäntä tarvitsee lisäksi käyttäjäkohtaisen vahvistuksen. Jos kutsu
hylätään hyväksynnän jälkeen, tarkista täsmällinen URL-osoite, olemassa oleva työtila ja
suhteellinen kansio [esimerkin ohjeiden mukaan](code/github_mcp_server/README.md#troubleshooting).

## Työpajan tulokset

Olet harjoitellut mallin valintaa, nykyaikaista työkalujen löytämistä, selainautomaatiota,
tyypitettyjä säätoimintoja ja valtuutuksen huomioivia työnkulkutyökaluja.
Edellinen: [Labra 3: Sääpalvelimen rakentaminen ja virheenkorjaus](../lab3/README.md).
Jatka kohtaan
[Moduuli 11](../../11-MCPServerHandsOnLabs/README.md), tai palaa katsomaan
[Moduulin 10 yleiskatsausta](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->