# Käytännön toteutus

[![Rakenna, testaa ja ota käyttöön MCP-sovelluksia](../../../translated_images/fi/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Käytä alla olevaa versioitua lähdekoodia, jos videossa näytetään SDK:n vanhempaa syntaksia.

Tässä luvussa MCP-käsitteistä tehdään toimivia työkaluja, resursseja, kehotteita ja
asiakkaita. Aloita paikallisella esimerkillä, testaa sen protokollatoimintaa ja
tarkastele sitten etäkäyttöönoton edellyttämiä lisäsuojauksia.

Tämä oppitunti perustuu versioon [MCP:n määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Keskitaso. **Arvioitu harjoitteluaika:** 60–120 minuuttia,
ilman asennukseen, latauksiin ja pilviresurssien käyttöönottoon kuluvaa aikaa.

## Ennen aloittamista

Suorita ensin [testaus-](../03-GettingStarted/08-testing/README.md) ja
[käyttöönotto-](../03-GettingStarted/09-deployment/README.md) oppitunnit.
Sinun tulisi osata käynnistää paikallinen palvelin, kutsua työkalua asiakkaan avulla ja
selittää, miksi etäkäyttö edellyttää todennusta ja valtuutusta. Valitse
yksi kieli, jota osaat lukea; sinun ei tarvitse asentaa jokaista ajonaikaista ympäristöä.

SDK eli **ohjelmistokehityspaketti** ((software development kit)) on kirjastoista koostuva kokonaisuus ohjelmistojen rakentamiseen.
Tavallinen syöte ja tuloste eli **stdio** ((standard input/output)) mahdollistaa sen, että asiakas vaihtaa viestejä
käynnistämänsä prosessin kanssa. Välimuisti **välimuisti** tallentaa tuloksen mahdollista uudelleenkäyttöä varten;
välimuistin metatiedot kertovat asiakkaalle, voiko tuloksen käyttää uudelleen ja kuinka kauan. Yhdyskäytävä
**Yhdyskäytävä** sijaitsee asiakkaan ja palvelimen välissä ja voi tarkistaa tai reitittää verkkopyyntöjä
.

## Oppimistavoitteet

Tämän oppitunnin jälkeen osaat:

- Toteuttaa MCP-ominaisuuksia virallisella SDK:lla.
- Selvittää todellisten asiakas–palvelinvuorovaikutusten virheitä ja testata niitä.
- Rakentaa uudelleenkäytettäviä työkaluja, resursseja ja kehotteita.
- Suunnitella työnkulun, jossa useita työkaluja yhdistetään.
- Selittää sivutuksen, virhetilanteiden käsittelyn ja etäkäyttöönoton rajat.

## Harjoitus: valitse yksi esimerkki

1. Valitse yksi rivi ja noudata sen asennus- ja testausohjeita. Python on
   hyvä lähtökohta, jos haluat nähdä palvelimen ja asiakkaan yhdessä.
2. Etsi yksi rekisteröity työkalu ja seuraa sen syötteitä asiakkaan kutsussa
   ja tuloksessa. Etsi sitten resurssi tai kehote, jos esimerkki tarjoaa sellaisen.
3. Suorita esimerkin testeissä virheellisen syötteen tarkistus. Selvitä, onko
   virhe validointivirhe, työkalun virhe vai yhteysongelma.
4. Palaa sitten alla olevaan harjoitukseen ja tietotestiin.

Esimerkkien README-tiedostoissa käytetään PowerShell-komentoja; suorita ne niissä
hakemistoissa, jotka ohjeissa mainitaan. Asennus ja riippuvuudet vaihtelevat kielen mukaan.

| Esimerkki | SDK-kohde | Ajonaikainen ympäristö | Painopiste |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | .NET SDK `10.0.404` | HTTP-palvelin ja paikallinen Aspire-orkestrointi |
| [Java](samples/java/containerapp/README.md) | Java SDK `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Spring-integraatio ja tarjoajien rajapinnat |
| [JavaScript](samples/javascript/README.md) | Modulaarinen palvelin/asiakas `2.4.0` | Node.js `26.14.0` | Täydennystyökalu, resurssimalli ja tapahtumat |
| [TypeScript](samples/typescript/README.md) | Modulaarinen palvelin/asiakas `2.4.0` | Node.js `26.14.0` | Tyypitetty vastine ja jaetut protokollatestit |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Työkalut, resurssit, kehotteet ja kokonainen asiakas |
| [Sivutus](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Rajatut luettelosivut ja validoidut kohdistimet |
| [Välimuisti](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` ja `cacheScope` vihjeet, välimuistitilat ja jaetut tallennuspaikat |

Nämä ovat validointikohteita, eivät lupaus siitä, että kaikki ulkoiset isännät tai
palvelut tukevat tätä versiota. SDK-julkaisuilla ja protokollaversioilla on
eri versionumerot. Noudata kunkin esimerkin omia asennus- ja todentamisohjeita.

Node- ja Python-esimerkkien täydennystyökalut käyttävät `demo-model` ja simuloituja vastauksia.
Ne eivät kutsu palveluntarjoajaa eivätkä osoita todellista mallin laatua, viivettä tai tunnusten
käyttöä. Testeissä syötetään palveluntarjoajien rajapintoihin testitietoja soveltuvin osin; suorat pilvikutsut
testataan erikseen.

Viralliset viitteet:

- [SDK-yleiskatsaus](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Nykyinen määritys](https://modelcontextprotocol.io/specification/2026-07-28/)

## Toteuta palvelimen perustoiminnot

**Resurssit** tarjoavat kontekstia URI-osoitteiden kautta. Luettele resurssit tai resurssimallit,
ja lue sitten tietty URI-osoite. Python-esimerkki tarjoaa `models://` ja
`greeting://{name}` mallin. Resurssien käyttö edellyttää silti valtuutusta, jos
tiedot eivät ole julkisia.

**Kehotteet** tarjoavat uudelleenkäytettäviä viestejä, jotka sovellus voi näyttää
mallille. Pythonin `review_code` kehote lisää annetun koodin koodikatselmointipyyntöön
; se ei suorita koodia eikä tee koodikatselmointia itse.

**Työkalut** tarjoavat kutsuttavia toimintoja syöteskeemojen avulla. Malli voi ehdottaa
kutsua, mutta isäntä hallitsee suoritusta, käyttäjän hyväksyntää ja käyttöoikeuksia. Validoi
argumentit, valtuuta pyydetty toiminto ja palauta näkyvä virheilmoitus
virhetilanteessa. Pelkkä skeeman validointi ei valtuuta toimintoa.

Lue linkitettyä lähdekoodia sen sijaan, että kopioisit vanhempia `.tool(...)`- tai alustus-
tai palvelimelta asiakkaalle suuntautuvien takaisinkutsujen katkelmia. Node-esimerkeissä käytetään SDK:n modulaarista
rekisteröintiä ja modernia `serveStdio` sisäänmenopistettä. Python-asiakas kiinnittää
version ja lähettää etsintäpyynnön nimenomaisesti välttäen SDK:n synteettisen
kiinnitetyn etsinnän välimuistin.

## Testaa protokollan toimintaa

Modernissa protokollassa ei käytetä `initialize`,
`notifications/initialized`- tai `Mcp-Session-Id`-elementtejä. Jokainen pyyntö sisältää oman
versio- ja asiakasmetatietonsa. Palvelimet toteuttavat `server/discover`-ominaisuuden, palauttavat
palvelimen metatiedot ja hylkäävät versiot, joita ne eivät tue.

Testeissä käynnistetään oikeita asiakkaita ja palvelimia. Osa vaihtaa viestejä
prosessien välillä stdio-yhteyden kautta; muut testit lähettävät HTTP-pyyntöjä loopback-osoitteeseen, joka
pysyy omalla koneellasi. Joissakin testeissä tarkastellaan myös alkuperäisiä viestejä,
mukaan lukien tuloksen tyyppiä ja välimuistin metatietoja, eikä pelkästään Inspectorin
muotoilemaa näyttöä.

Noden jaettu testisarja asentaa molemmat kieliversiot, kääntää TypeScriptin
ja suoritetaan kerran JavaScriptistä. Pythonin testisarja käynnistää myös sivutus-
ja välimuistiohjelmat. Tarkat komennot löytyvät niiden README-tiedostoista.

Pidä lokitiedot pois stdio-palvelimien stdout-tulosteesta. Selvitä virhe ennen uutta yritystä;
kirjoitusoperaation uudelleen yrittäminen ilman sovellustason operaatiotunnusta ja täsmäytystä voi
toistaa sen sivuvaikutuksen. Operaatiotunnus on sovelluksen käyttämä tunniste, jonka avulla
se tunnistaa saman kirjoitusoperaation uusintayritykset; palvelimen on tarkistettava ja tallennettava
tunnus, jotta suojaus toimii. Täsmäytys tarkoittaa sen tarkistamista, onko
kirjoitus jo toteutunut, ennen kuin päätetään, mitä tehdään seuraavaksi. Suurempia
luetteloita varten tutustu [sivutusharjoitukseen](pagination/README.md).

## Inspector CLI:n määritys

Inspector on valinnainen työkalu MCP-palvelimelle pyyntöjen lähettämiseen;
esimerkkitestit eivät tarvitse sitä. Noudata [lähdekoodista kääntämisen ohjeita](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
Inspectorin kääntämiseen `2.18.0`ja määritä sitten CLI-polku PowerShellissä:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Palaa valitsemasi esimerkin hakemistoon ja suorita sen dokumentoidut CLI-komennot.
Määritä aina `--protocol-era modern`: muuten tilapäiset komennot käyttävät oletusarvoisesti versiota
legacy. `--connect-timeout 15000` käyttää millisekunteja. Käytä yhtä moniarvoista
`--tool-arg` valitsinta useille `key=value` argumenteille.

Tämä kääntää CLI:n, ei vuorovaikutteista verkkosovellusta. Käytä vain
ei-arkaluonteisia esimerkkitietoja ja tarkista riippuvuudet ennen yksityisten tietojen käyttöä.

## Suojaa etäkäyttöönotto

Paikalliset stdio-esimerkit perustuvat luotettuun prosessin käynnistykseen. Jos sellainen siirretään
verkkokuuntelijan taakse, todennus tai valtuutus ei tule automaattisesti käyttöön.
Streamable HTTP -yhteydessä jokaisessa pyynnössä on oltava oikea `Mcp-Method` ja tarvittaessa
-otsakkeet. Yhdyskäytävän on säilytettävä runko ja vaaditut `Mcp-Name` metatiedot, validoitava tai välitettävä oikea todennushaaste eikä
otettava uudelleen käyttöön poistettua istuntotunnusta tai vanhaa
-virtaa. `/sse` Azure API Management on yksi esimerkki yhdyskäytävästä. Se voi soveltaa käytäntöjä ja

rajoittaa pyyntötaajuutta, mutta palvelimen on silti tarkistettava, että tunniste on myönnetty
sille ja että kutsujalla on oikeus suorittaa pyydetty toiminto. Älä välitä toiselle resurssille
tarkoitettua tunnistetta suoraan jatkopalveluun.
Poista tunnistetiedot ja arkaluonteiset pyyntörungot lokeista.
Tee tämä käyttöönottotehtävä, kun paikallinen esimerkki toimii:

Valitse HTTP-esimerkki ja dokumentoi sen todellinen portti, päätepiste ja ajonaikainen ympäristö.

1. Paketoi nykyinen lähdekoodi, älä vanhaa ulkoista mallia, jonka oletetaan olevan
2. yhteensopiva protokollan kanssa. Säilytä salaisuudet alustan salaisuuksien hallintapalvelussa.
   Määritä HTTPS ja valtuutus ennen julkisen käytön avaamista. Tarkista, että
3. tunniste on tarkoitettu tälle palvelimelle ja antaa vain ne oikeudet, joita
   kutsuja tarvitsee.
   Määritä yhdyskäytävän pyynnön
4. otsakkeiden käsittely ja pyyntöjen kokorajat,/suoritusaika ja pyyntötaajuudet.
   Varmista oikealla SDK-asiakasohjelmalla etsintä ja sallitun toiminnon suoritus yhdyskäytävän kautta.
5. Varmista myös, että puuttuvat tunnisteet, väärät kohdeyleisöt, riittämättömät
   käyttöoikeudet ja ristiriitaiset menetelmän
   nimien otsakkeet aiheuttavat virheen./Testaa siivous, tunnistetietojen kierto ja havainnoitavuus kirjaamatta
6. tunnisteita tai yksityisten tietojen raakasisältöä.
   Paikallisissa esimerkeissä ei määritetä etäkäyttöönottoa, identiteetintarjoajaa

eikä yhdyskäytävän käytäntöjä. Varmista kukin erikseen ennen palvelun avaamista.
Resurssien käyttöönotosta voi aiheutua kustannuksia; käytä testitilausta ja poista
resurssit käytön jälkeen.
Tutustu

valtuutusmääritykseen [ja](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
tietoturvaoppitunteihin [ennen käyttöönottoa.](../02-Security/README.md) Harjoitus

## Suunnittele työnkulku oman alasi ongelmaa varten:

Tunnista kolme tai neljä hyödyllistä toimintoa ja niiden edellyttämät käyttöoikeudet.

1. Piirrä, miten isäntä, mallipalveluntarjoaja, MCP-asiakas ja palvelin toimivat yhdessä.
2. Toteuta yksi toiminto suoritettavassa esimerkissä käytetyn SDK-mallin mukaisesti.
3. Lisää kehote, joka kuvaa toiminnon käyttöä myöntämättä ylimääräisiä oikeuksia.
4. Testaa onnistunut suoritus, virheellinen syöte, käyttöoikeuden epääminen ja toistettu pyyntö.
5. Päätä, mikä tila tarvitsee nimenomaisen tunnisteen, vanhenemisajan tai operaatiotunnuksen.
6. Testaa ymmärryksesi

## Mitä eroa on työkalulla, resurssilla ja kehotteella?

1. Miksi pelkkä skeeman validointi ei valtuuta työkalukutsua?
2. Mitä asiakkaan on tehtävä sivutuskohdistimella?
3. Vastaukset

**Työkalu suorittaa toiminnon, resurssi tarjoaa kontekstia ja:** kehote tarjoaa uudelleenkäytettäviä viestejä. Valtuutus ratkaisee erikseen, saako
kutsuja suorittaa toiminnon. Lähetä kohdistin takaisin muuttamattomana, kunnes
palvelin ei palauta seuraavaa kohdistinta.
Yhteenveto ja seuraavat vaiheet

## Olet käynyt läpi paikallisen MCP-toiminnon ja pohtinut, mikä muuttuu verkkorajalla.

Jatka tutustumalla
sivutukseen [ja](pagination/README.md) välimuistiin
[valinnaisten täsmäharjoitusten avulla ja sovella sitten oppimaasi](caching/README.md) parhaita käytäntöjä käsittelevässä osiossa
ja
[tapaustutkimuksissa](../08-BestPractices/README.md) . Syventäväksi valinnaiseksi aiheeksi sopivat
[edistyneet aiheet](../09-CaseStudy/README.md).
[Edellinen oppitunti](../05-AdvancedTopics/README.md).

**MCP-palvelimien käyttöönotto:** [MCP-palvelimien käyttöönotto](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->