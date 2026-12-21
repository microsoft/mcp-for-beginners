# Lab 2: Yhdistä selainagentti nykyaikaisiin MCP-työkaluihin

Rakenna selainautomaation agentti, joka löytää työkaluja ja navigoi sivulla käyttäen
Playwrightia ja lähettää halutessaan työkalutulokset Microsoft Foundry -mallille.
Tämä oppitunti on suunniteltu versiolle [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Taso:** Keskitaso. **Aika:** 45–90 minuuttia, asetusaikaa, latauksia
ja pilvipalveluiden käyttöönottoa lukuun ottamatta.

## Oppimistavoitteet

- Erota toisistaan agentin isäntä, MCP-asiakas, palvelin ja mallintarjoajan API.
- Selvitä palvelimen ominaisuudet ilman vanhaa alustuskättelyä.
- Navigoi sivulla ja poimi näkyvää sisältöä aidolla headless-selaimella.
- Muunna tyypitetyt MCP-työkalumääritykset ja tulokset mallintarjoajan viesteiksi.
- Rajoita käyttöoikeuksia, kustannuksia ja työkalukutsusilmukoita.

## Edellytykset

Suorita [Lab 1](../lab1/README.md)ja asenna sitten CPython **3.13.17**.
Esimerkissä on kiinnitetty MCP SDK:n versio **2.3.0**, Playwrightin **1.65.2**, OpenAI SDK:n **3.59.0**,
ja valinnaisen debugpyn versiot **1.8.22**. Asennuskomennot, molemmat siirtotavat ja testit
löytyvät [suoritettavasta esimerkistä](code/README.md).

## Selain työkaluna

Selain [selainpalvelin](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) käyttää Python SDK:ta ja käärii
Playwrightin Chromium-API:n. Playwright ohjaa selainta Pythonista käsin. Palvelimen
ainoa työkalu, `inspect_lesson_page`, lataa pakettiin sisältyvän sivun
Playwright-pyyntöjen sieppauksen avulla; kaikki muut selainpyynnöt
keskeytetään. Tiliä, verkkosivujen haravointia, tiedostojen lataamista tai oikean sivuston muuttamista
ei tarvita. Tämä on tarkoituksella rajattu selainadapteri, ei
korvaaja kaikille ulkoisen Playwright MCP -projektin työkaluille.

## Agentin suorittaminen ja tarkastelu

1. Noudata [esimerkin asennusohjeita](code/README.md#install-and-run) ja suorita `agent.py`
   ilman `--model`.
2. Etsi tulosteesta `MCP 2026-07-28` ja `"resultType": "complete"` .
   Rakenteisessa tuloksessa on otsikko `MCP browser lesson` ja kolme
   otsikkoa: `Browser automation with MCP`, `Discover`, ja `Inspect`.
3. Vertaa palautettua tekstiä tiedoston [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html)kanssa. Muuta
   tekstiä paikallisessa kopiossasi, suorita agentti uudelleen ja tarkkaile, miten tuloste muuttuu.
   Palauta alkuperäinen teksti sen jälkeen.

Avaa [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). Yhteydessä määritellään tarkasti
`mode="2026-07-28"` ja lähetetään `client.session.send_discover("2026-07-28")`
eksplisiittisesti, minkä jälkeen vastaus validoidaan ja otetaan käyttöön. Välimuistissa oleva tai synteettinen
löytötulos ei riitä todisteeksi palvelimen vastauksesta.
SDK leimaa jokaisen pyynnön protokollaversiolla ja asiakkaan ominaisuuksilla;
alustuskättelyä tai implisiittistä protokollaistuntoa ei ole.

Malli-integraatio luettelee työkalut ja välittää kunkin `input_schema` tarjoajalle,
kirjaa avustajan työkalukutsujen tunnisteet, kutsuu valittua työkalua ja palauttaa sitten
koko rakenteisen tuloksen vastaavassa työkalun viestissä. Tuntemattomat työkalut ja
virheelliset argumentit aiheuttavat nimenomaisen virheen. Silmukka rajataan kahdeksaan mallikierrokseen.

## Yhdistä malli tai visuaalinen isäntäsovellus

Valinnainen [mallipolku](code/README.md#optional-microsoft-foundry-inference)
käyttää Azure OpenAIta Microsoft Foundry Modelsin `/openai/v1/` API:a. Anna
oma käyttöönoton nimi parametrilla `AZURE_OPENAI_DEPLOYMENT`. Suorittaminen `--model`
ottaa käyttöön päättelykustannukset; oletussuoritus ei.

Jos käytät työpöydän visuaalista isäntäsovellusta, käynnistä `browser_server.py http` ja lisää mukautettu
Streamable HTTP -palvelin osoitteeseen `http://127.0.0.1:3001/mcp`. Käytä
[Inspector 2.18.0:aa](../inspector/README.md) tai Toolkit-versiota, joka tukee
nykyistä protokollaa. Älä valitse kaikkia ulkoisen luettelon työkaluja vain
saadaksesi yhteyden toimimaan. Varmista työkalujen löytyminen ja ota käyttöön vain tässä
harjoituksessa tarvittava työkalu.

Jos isäntä lähettää edelleen `initialize`, se ei todista tämän harjoituksen nykyistä
protokollapolkua. Käytä kiinnitettyä Python-asiakasohjelmaa hiljaisen vanhempaan versioon siirtymisen sijaan.
Etäkäytössä olevat Foundry-isännöidyt agentit eivät pääse tähän loopback-päätepisteeseen.

## Testaa ja pohdi

Käytä moduulihakemistossa [täydellistä testikomentoa](../README.md#install-and-test-the-complete-module).
Selain testi suorittaa oikean Chromiumin pakettiin sisältyvällä testisivulla; tarjoajatestit
käyttävät todellista OpenAI SDK:ta tyypitetyillä HTTP-vastauksilla ja aidolla MCP-työkalureitityksellä.
Pilvitunnistetietoja ei käytetä.

Selitä, mikä rajaus estää sivun sisältöä muuttumasta ohjeiksi,
miksi tällä työkalulla ei ole mielivaltaista URL-parametria ja miten
`resultType`/`structuredContent` kentät eroavat tarjoajan chat-viesteistä.

**Tarkistus:** Malli saa sivun tekstin epäluotettavana työkaludatana, kun taas
palvelin rajoittaa navigoinnin pakettiin sisältyvään sivuunsa. MCP-tulos kuvaa
työkalukutsua; tarjoajan viestit kuljettavat keskustelua ja työkalun vastausta.
Pelkät mallille annetut ohjeet eivät muodosta valvontarajaa.

Jos Chromium puuttuu, suorita selaimen asennuskomento uudelleen esimerkkiympäristössä.
Yhteys- tai tarjoajavirheissä katso
[esimerkin vianmääritysohjeet](code/README.md#troubleshooting).

Löysit palvelimen ja tarkastelit rajattua sivua. Palaa
oppituntiin [Lab 1: edellinen oppitunti](../lab1/README.md), tai jatka kohtaan
[Lab 3: Rakenna ja debuggaa sääpalvelin](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->