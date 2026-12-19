# MCP-palvelimien käyttö GitHub Copilot -sovelluksessa

Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Edellinen:** [Moduulin 12 yleiskatsaus](../README.md)

**Taso:** Keskitaso. **Aika:** 45–90 minuuttia, ilman asennusta,
riippuvuuksien lataamista ja pilviresurssien valmistelua.

Yhdistä dokumentaatiopalvelin ja paikallinen laskin
[GitHub Copilot -sovellukseen](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Sovellus on **isäntä**: sen MCP-asiakas muodostaa yhteyden kuhunkin palvelimeen ja antaa valitut
työkalut agentin käyttöön. **Työkalu** on palvelimen tarjoama toiminto,
kuten kahden luvun yhteenlasku. Pelkkä kehote ei todista työkalun suorittamista; tarkista
työkalukutsu ja sen tulos.

Harjoituksissa käytetään kahta tiedonsiirtotapaa eli **siirtotapaa**. HTTP muodostaa yhteyden
verkon päätepisteeseen eli URL-osoitteeseen. **stdio-siirtotavassa**, sovellus käynnistää paikallisen palvelinprosessin
ja vaihtaa viestejä sen vakiosyötteen ja -tulosteen kautta.

## Oppimistavoitteet

- Etsi ja hallitse MCP-palvelimia sovelluksessa.
- Yhdistä palveluntarjoajan ylläpitämä dokumentaatiopalvelin ja tarkista sen työkalujen tulokset.
- Rekisteröi paikallinen stdio-palvelin suoritettavan tiedoston ja argumenttien avulla.
- Erota siirtoasetukset, todennus ja protokollan yhteensopivuus toisistaan.

## Ennen aloittamista

Tarvitset [GitHub Copilot -sovelluksen](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
sisäänkirjautuneen tilin, jolla on lupa käyttää sitä, sekä luvan lisätä MCP-palvelimia.
Microsoft Learn -harjoitus edellyttää internetyhteyttä. Laskinharjoitus
edellyttää paikallista istuntoa, tämän repositorion kloonia ja CPython 3.13.17:ää.
Pilviresursseja ja API-avaimia ei tarvita.

Luo paikallista harjoitusta varten virtuaaliympäristö ja asenna
[laskinesimerkin riippuvuudet](../../03-GettingStarted/samples/python/README.md).
Sovellus ei välttämättä peri päätteessä aktivoitua ympäristöä tai työskentelyhakemistoa,
joten kirjaa muistiin sen suoritettavan Python-tiedoston ja seuraavan tiedoston absoluuttiset polut:
`mcp_calculator_server.py`.

Vaiheet noudattavat [sovelluksen mukautusohjeita](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Kuvakaappauksissa näkyy vanhempi käyttöliittymä. Nykyistä sovelluskäyttöliittymää ja sen yhteyttä
näihin palvelimiin ei ole testattu tässä, joten nimet ja kehotteet voivat poiketa kuvatuista.
Jos organisaation käytäntö estää etenemisen, kysy neuvoa järjestelmänvalvojalta.

## Vaihe 1: Etsi MCP-hallintatoiminnot

1. Valitse sovelluksen sivupalkissa **Customize**, ja sitten **MCP**.
2. Selaa käytettävissä olevia palvelimia tai valitse mukautetun palvelimen lisääminen.
3. Voit hallita jo asennettua palvelinta avaamalla kohdan **Installed**.

Virallisten ohjeiden mukaan myös repositorion ja komentoriviliittymän kautta määritetyt
MCP-palvelimet ovat sovelluksen käytettävissä. Tarkista määrityksen vaikutusalue ennen
sen muuttamista: henkilökohtainen asennus ja repositoriossa määritetty palvelin eivät ole
sama asetus. Älä kopioi VS Code -asetuksia sovellukseen tai oleta, että kaikki asiakkaat
käyttävät samaa määritysskeemaa.

Tarkista palvelimen julkaisija, lähde, pyytämät käyttöoikeudet ja käynnistyskomento
ennen asennusta. Paikallinen palvelin suorittaa koodia sen käynnistävässä koneessa.
Ota käyttöön vain harjoituksessa tarvittavat työkalut ja tarkista niiden käyttöoikeudet ennen
suorittamisen sallimista. Älä oleta, että palvelimen lisääminen antaa rajattoman käyttöoikeuden
tai että jokainen sovellusversio edellyttää uudelleenkäynnistystä; tarkista sen tila ja mahdolliset
uudelleenlatausohjeet.

## Vaihe 2: Yhdistä Microsoft Learn

Palvelin [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
hakee virallista dokumentaatiota sekä noutaa artikkeleita ja koodiesimerkkejä. Sen
julkaistu päätepiste käyttää Streamable HTTP:tä eikä edellytä todennusta.
Streamable HTTP voi palauttaa vastauksen tapahtumavirtana. Server-sent events
(SSE) on tällaisen virran muoto; vanhempi SSE-siirtotapa on
erillinen vaihtoehto.

1. Etsi kohdassa **Customize** > **MCP**, Microsoft Learn. Jos se on luettelossa, valitse
   se ja tarkista asennuskehotteet. Jos sitä ei ole luettelossa, lisää mukautettu
   palvelin seuraavilla arvoilla:

   | Asetus | Arvo |
   | --- | --- |
   | Nimi | `Microsoft Learn` |
   | Siirtotapa | HTTP (Streamable HTTP), ei vanha SSE-siirtotapa |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Todennus | Ei mitään; älä lisää tunnistetietoja |

2. Vahvista päätepiste ja viimeistele asennus. Tarkista kohdassa **Installed**, yhteyden tila
   ja mahdolliset ilmoitetut virheet.
3. Lähetä keskustelussa, jossa palvelin on käytettävissä, seuraava:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Tarkista työkalukutsu, sen argumentit ja palautetut dokumentaatiolinkit.
   Mallin vastaus ilman työkalun tulosta ei todista, että
   yhteys toimi. Jos työkalu ei ole käytettävissä, tarkista palvelimen tila,
   käytäntörajoitukset ja virheet sen sijaan, että pitäisit vastausta onnistumisena.

Päätepiste on palauttanut tuloksia vanhalla `2025-03-26` versiolla.
Sen tukea versiolle `2026-07-28` ei ole vahvistettu; onnistunut haku
ei osoita, mitä versiota sovellus käytti.

Päätepisteen avaaminen selaimessa ei ole MCP-testi. Learn-dokumentaatiossa
todetaan, että selainkäyttö voi palauttaa HTTP 405 -vastauksen. Epäonnistunut yhteys ei myöskään ole
syy poistaa TLS-varmennusta käytöstä tai lisätä tunnistetietoja tähän julkiseen päätepisteeseen.

## Vaihe 3: Yhdistä oma stdio-palvelin

Käytä [Python-laskinta](../../03-GettingStarted/samples/python/README.md).
Se tarjoaa työkalut `add`, `subtract`, `multiply`, ja `divide`, eikä tarvitse API-avainta
tai tietokantaa.

1. Siirry päätteessä kloonisi hakemistoon `03-GettingStarted/samples/python` ja
   aktivoi esimerkin README-tiedostossa kuvattu virtuaaliympäristö ja suorita:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Samat komennot toimivat macOS:ssä ja Linuxissa ympäristön aktivoinnin jälkeen.
   Odota tulosta `1 passed`. Testi käynnistää laskimen Pythonin `-u` valitsimella,
   joka poistaa tulosteen puskuroinnin. Se testaa laskimen stdio-yhteyttä, ei sen yhteyttä
   sovellukseen. Korjaa mahdolliset riippuvuus- tai testivirheet ennen jatkamista.
2. Lisää kohdassa **Customize** > **MCP**, mukautettu palvelin seuraavilla asetuksilla.
   Kenttien tarkat nimet riippuvat sovellusversiosta; alla olevassa vanhemmassa kuvakaappauksessa
   stdio-siirtotavan nimi on **Local**.

   | Asetus | Arvo |
   | --- | --- |
   | Nimi | `Calculator` |
   | Siirtotapa | stdio (Local), ei HTTP tai vanha SSE |
   | Komento | Virtuaaliympäristön suoritettavan Python-tiedoston absoluuttinen polku |
   | Argumentit | `-u`, sitten absoluuttinen polku tiedostoon `mcp_calculator_server.py`, kahtena argumenttina |
   | Ympäristömuuttujat | Tämä esimerkki ei vaadi niitä |

   Esimerkiksi Windowsissa komento voi olla
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   ja skriptiargumentti voi olla
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Korvaa molemmat todellisilla poluillasi. Jos polussa on välilyöntejä, pidä
   suoritettava tiedosto erillään sen argumenteista. Syötä `-u` ennen skriptin polkua
   ja säilytä skriptin polku yhtenä argumenttina lomakkeen argumenttien syöttösääntöjen
   mukaisesti. Näin sovelluksen palvelinprosessi määritetään erillään testistä.

   ![Kuvakaappaus vanhemmasta mukautetun palvelimen lomakkeesta, jossa näkyvät Local-siirtotapa, komento, argumentit ja ympäristömuuttujat.](../../../../translated_images/fi/config-stdio.7f605ca4d41a23a1.webp)

   Kuvakaappauksen tiedostojärjestelmäpalvelimen paikkamerkit eivät ole tämän
   laskinharjoituksen arvoja. Isäntä käynnistää stdio-prosessin; älä käynnistä
   erillistä HTTP-kuuntelijaa tai syötä URL-osoitetta. Muissa käyttöjärjestelmissä kuin Windowsissa valitse
   kyseisen käyttöjärjestelmän virtuaaliympäristön suoritettava Python-tiedosto.

3. Tallenna määritys ja tarkista palvelimen tila ja tarjotut työkalut.
4. Lähetä keskustelussa, jossa palvelin on käytettävissä, seuraava:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Varmista, että `add` -kutsu todella suoritettiin näillä argumenteilla ja
   palautti tuloksen `8`. Voit halutessasi toistaa kokeen työkalulla `divide`käyttäen arvoja `a=10` ja `b=0`, jotta voit
   tarkastella työkalun virhettä sen sijaan, että tulkitsisit sen kelvolliseksi tulokseksi.

Stdio-siirtotavassa stdout välittää MCP-viestit. Palvelimen diagnostiikkatiedot kuuluvat sen sijaan stderr-virtaan.
Prosessi, joka odottaa MCP-syötettä päätteessä, ei osoita epäonnistumista eikä
onnistumista; tarkista löytäminen, luettelointi ja kutsuminen MCP-asiakkaalla.

Sovelluksen ja laskimen välistä yhteyttä ja sen virheilmoitusten esitystapaa ei ole
testattu tässä. Erillinen testi ei osoita, mitä versiota
asennettu sovelluksesi käyttää.

## Vaihe 4: Määritä todennus ja ympäristömuuttujat

Jos HTTP-palvelin vaatii todennusta, noudata sen tarjoajan
ohjeita. Suosi isännän tukemaa OAuth-kirjautumista, kun tarjoaja
edellyttää OAuthia, joka on protokolla rajatun palvelun käyttöoikeuden myöntämiseen. OAuthin
asiakastunnus yksilöi asiakkaan; se ei ole käyttöoikeustunniste
eikä sen syöttäminen yksin viimeistele valtuutusta.

Jos tarjoaja nimenomaisesti edellyttää API-avainotsaketta, syötä se vain
tarkoitettuun palvelinmääritykseen ja varmista, miten isäntä tallentaa sen. Älä liitä
tunnisteita kehotteisiin, kuvakaappauksiin, lähdekoodiin tai jaettuihin määrityksiin. Käytä
etäpäätepisteissä HTTPS:ää; sido mahdollinen kehityskäytön HTTP-kuuntelija
asiakasta suorittavan koneen loopback-rajapintaan.

![Kuvakaappaus vanhemmasta HTTP-palvelimen lomakkeesta, jossa näkyvät URL, otsakkeet ja valinnainen OAuth-asiakastunnuksen kenttä.](../../../../translated_images/fi/config-http.b30537274d2c549a.webp)

Tämä vanhempi lomake havainnollistaa siirtotapakohtaisia kenttiä, ei vahvistettua tukea
kaikkien tarjoajien OAuth-työnkuluille. Tunnistetietojen tallennusta, OAuth-rekisteröintiä,
tunnisteiden uusimista ja todennettuja yhteyksiä ei ole testattu tässä.

Välitä stdio-siirtotavassa tarvittavat ympäristömuuttujat aliprosessille sen sijaan,
että sijoittaisit salaisuuksia sen komentoargumentteihin. Älä oleta, että mielivaltaiset
interaktiivisen komentotulkin muuttujat periytyvät. Laskin ei vaadi salaisuuksia.
Tarkista palvelimen käyttöoikeudet myös silloin, kun tunnistetietoja ei tarvita.

## Tarkista protokollan yhteensopivuus erikseen

Lähtökohtana on [MCP 2026-07-28 -määritys](https://modelcontextprotocol.io/specification/2026-07-28/)
eikä sen noudattamista väitetä kaikkien isäntien ja ulkoisten palveluiden osalta.

- [Versiointi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  jokainen nykyaikainen pyyntö sisältää protokollan metatiedot; erillistä `initialize`
  kättelyä ei ole. Palvelimet toteuttavat toiminnon `server/discover`, jonka avulla asiakkaat voivat
  selvittää tuetut versiot ja ominaisuudet.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  pyynnöt käyttävät POST-menetelmää, versio- ja menetelmäotsakkeita sekä niitä vastaavia pyynnön metatietoja.
  `tools/call` edellyttää myös arvoa `Mcp-Name`. Protokollaistunnot ja vanha GET SSE
  -virta on poistettu. Pyynnön vastaus voi silti olla SSE-virta.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  paikallinen aliprosessi viestii stdin- ja stdout-virtojen kautta. Stdio-siirtotavan valitseminen
  ei itsessään valitse nykyaikaista protokollaa.

Vanha **SSE** -siirtotapa ei ole sama asia kuin
Streamable HTTP -pyynnön SSE-vastaus. Käytä sitä vain, kun yhdistät tarkoituksellisesti vanhaan
palveluun yhteensopivalla asiakkaalla. Kirjaa vanha yhteys vanhaksi,
älä todisteeksi nykyaikaisesta yhteensopivuudesta.

Laskimen erillinen testi tarkistaa nykyaikaisen löytämisen ja kutsut; se ei
todista, minkä version sovellus valitsi. Kirjaa omasta yhteydestäsi isännän
koontiversio, palvelimen versio, siirtotapa, havaittu protokollaversio, työkalun argumentit
ja tulos tai virhe. SDK-versiot ja vihreä yhteysilmaisin eivät ole todisteita
tiedonsiirrossa käytetystä protokollasta.

## Vianmääritys

| Oire | Tarkistettavat asiat |
| --- | --- |
| Microsoft Learn ei ole luettelossa | Lisää se mukautettuna HTTP-palvelimena yllä olevalla URL-osoitteella; tarkista organisaation käytäntö ja verkkoyhteys. |
| Laskin ei käynnisty | Tarkista Pythonin ja skriptin absoluuttiset polut, valittu stdio-siirtotapa ja se, onko riippuvuudet asennettu kyseiseen Python-ympäristöön. Suorita pytest-komento uudelleen. |
| Laskimen testi aikakatkeaa kohdassa `server/discover` | Tarkista Pythonin ja SDK:n versiot ja toista testi. Testi käynnistää palvelimen valitsimella `-u`; jos se epäonnistuu edelleen, kirjaa virhe sen sijaan, että olettaisit yhteyden toimivan. |
| Sovelluksen laskinyhteys aikakatkeaa | Tarkista, että `-u` on sovelluksen palvelinargumenteissa ennen skriptin polkua. Jos yhteys epäonnistuu edelleen, tarkista palvelimen tila ja virhe. |
| Työkalu ei ole käytettävissä keskustelussa | Tarkista palvelimen tila ja käytössä olevat työkalut kohdassa **Installed**, ja tarkista sitten mahdolliset lupakehotteet tai virheet. Varmista, että keskustelu käyttää ympäristöä, jossa palvelin on käytettävissä. |
| Vastaus ei sisällä työkalukutsua | Pyydä nimettyä työkalua nimenomaisesti ja tarkista kutsu. Älä pidä ilman työkalua annettua vastausta onnistuneena yhteytenä. |
| Nollalla jakaminen palauttaa virheen | Tämä on odotettua: esimerkki hylkää nollajakajan. Kokeile nollasta poikkeavaa jakajaa saadaksesi onnistuneen tuloksen. |

Älä poista TLS-varmennusta käytöstä tai jaa tunnistetietoja virheen kiertämiseksi.

## Yhteenveto

Olet oppinut määrittämään palveluntarjoajan ylläpitämän HTTP-palvelimen ja paikallisen stdio-palvelimen
sekä erottamaan todellisen työkalukutsun vahvistamattomasta vastauksesta. Tarkista
todennus, työkalujen käyttöoikeudet ja protokollan yhteensopivuus erikseen
yhdistäessäsi omia palveluitasi.

Selitä lopuksi, miksi onnistunut `add` -tulos ei todista sovelluksen
käyttäneen versiota `2026-07-28`: yhteensopiva vanha yhteys voisi tuottaa saman tuloksen.
Kun olet valmis, poista laskinpalvelin käytöstä tai poista se kohdassa **Customize** >
**Installed** jos et enää tarvitse sitä.

Palaa [moduulin yleiskatsaukseen](../README.md#finish-the-journey) valitaksesi
seuraavan projektin tai jakaaksesi oppimasi.

## Lisäresurssit

- [GitHub Copilot -sovelluksen mukauttaminen](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Sovelluksen repositoriomääritysten viite](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Käyttää tiedostoa `.github/github-app.yml` sovelluksen repositorioasetuksiin; älä oleta sen olevan
  MCP-palvelimen määritysskeema.
- [Microsoft Learn MCP -palvelin](https://learn.microsoft.com/en-us/training/support/mcp)
- [MCP-yhteisön viestintäkanavat](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->