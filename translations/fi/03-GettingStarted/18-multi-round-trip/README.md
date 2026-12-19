# Monikierroksinen käyttäjän syöte

Tämä oppitunti perustuu määritykseen [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pyydä käyttäjää valitsemaan muistiinpanotyyli pitämättä alkuperäistä työkalupyyntöä
avoimena. Palvelin palauttaa `input_required`; asiakas saa päätöksen ja
yrittää uudelleen uudella pyynnön tunnisteella. Työkalu vain esikatselee tekstiä: se ei kutsu
mallia, tallenna tiedostoa eikä suorita todellisia toimia.

## Oppimistavoitteet

- Ilmoita lomakepyynnön tuesta kunkin pyynnön asiakasominaisuuksissa.
- Tunnista `input_required`, `inputRequests`, ja suojattu `requestState`.
- Palauta tila muuttumattomana käyttämällä `inputResponses` ja uutta JSON-RPC-tunnistetta.
- Käsittele hyväksyminen, hylkääminen, peruutus, virheelliset vastaukset ja vanhentunut tila.
- Sido jatko-osa sen kutsujaan ja argumentteihin väittämättä, että tämä estäisi
  toiston, tai käsittelemättä käyttäjän syötettä valtuutuksena.
- Hylkää `resultType` arvo, jota asiakkaasi ei tunnista, äläkä käsittele sitä
  valmiina.
- Kerää salaisuus URL-tilan pyynnöllä: näytä tarkka kohde, pyydä
  suostumus, älä koskaan esilataa URL-osoitetta ja yritä alkuperäistä pyyntöä uudelleen tuloksen saamiseksi.

## Edellytykset

Suorita ensin [asiakasoppitunti](../02-client/README.md) ja
[tilattomat pyynnöt](../17-stateless-core/README.md). Valitse toteutus:

| Kieli | Ajoympäristö | Lukittu SDK-versio | Ohjeet |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-ratkaisu](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modulaariset paketit 2.4.0; Node-sovitin 2.1.2 | [TypeScript-ratkaisu](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` ja ASP.NET Core -integraatio 2.4.1 | [C# ratkaisu](solution/dotnet/README.md) |

Pilviresursseja tai mallin tunnistetietoja ei tarvita. Nämä ovat repositorion
kohdeversioita, eivät varhaisimpia tuettuja julkaisuja; katso
[tuen vähimmäisversioiden taulukko](../../working/mcp-2026-07-28-migration.md#sdk-support).
Javassa on vain URL-tilan asiakas; katso
[vastaavuusharjoitus (Java)](#parity-exercise-java). Rustia ei ole toteutettu tässä;
sen puuttuminen ei osoita SDK:n ominaisuuksien rajoitusta.

## Suorita ja tarkkaile vaihtoa

Noudata oman kielesi README-tiedostoa. Asiakas käynnistää oletusarvoisesti oikean STDIO-palvelimen.
HTTP:tä varten käynnistä palvelin komennolla `--http`, ja välitä sitten
`--url http://127.0.0.1:8018/mcp` asiakkaalle.

| Vaihe | Todellinen toiminta |
| --- | --- |
| Ennen syötettä | Asiakas kutsuu `preview_note` arvolla `topic: "MCP"` ja lomakepyynnön ominaisuustiedoilla. |
| Syöte vaaditaan | Palvelin päättää kyseisen pyynnön vastaamalla `resultType: "input_required"`arvolla, joka sisältää `style` syötepyynnön, jonka metodi on `elicitation/create`sekä suojatun jatkotilan. |
| Käyttäjän päätös | Asiakas kysyy käyttäjältä `brief`, `detailed`, `decline`, tai `cancel`. Tuntematon syöte ei ole hyväksyntä. Palvelin ei lähetä asiakkaalle pyyntöä. |
| Uudelleenyritys | Asiakas kutsuu samaa työkalua samoilla argumenteilla ja uudella JSON-RPC-tunnisteella sekä lähettää täsmälleen `requestState`, ja `inputResponses.style`. Kaikki vaaditut metatiedot lähetetään uudelleen. |
| Valmistuminen | Palvelin vahvistaa tilan ja vastauksen ja palauttaa `resultType: "complete"`. Hyväksyminen `brief` tuottaa `brief note about MCP`. Hylkääminen/tai peruuttaminen tuottaa virhevastauksen ilman muistiinpanoa. |

Python ja TypeScript näyttävät molemmat kutsut suoraan. C# käyttää SDK:n
pyynnönkäsittelijää ja automaattista uudelleenyritystä; verkkotason testit varmistavat uuden tunnisteen,
muuttumattoman tilan, argumentit ja syötepyynnön sen sijaan, että niiden oletettaisiin säilyvän.

Lomakesyötteen pyytäminen ilman tätä ominaisuutta palauttaa `-32021`. Python ja C#
tarkistavat tuen erikseen jokaisessa työkalukutsussa. TypeScriptin syöteaputoiminto tarkistaa tuen
palauttaessaan syötepyynnön, myös puuttuvan vastauksen jälkeen tehtävässä uudessa kyselyssä.
Se ei vaadi syötepyyntöä, jos palautetaan jo valmis esikatselu. Kaikki kolme
SDK-asiakasta ilmoittavat lomaketuen myös uudelleenyrityksissään.

### Tarkista `resultType` ennen toimimista

Perus- [protokolla](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
asettaa tuloksille kolme sääntöä:

- Tuloksen **ON** sisällettävä `resultType`. Protokollaversiota 2026-07-28 käyttävä palvelin,
  joka jättää sen pois, on lähettänyt virheellisen tuloksen.
- Arvo, `resultType` jota asiakas ei tunnista, **ON** käsiteltävä
  virheellisenä. Tuettu joukko sisältää keskeiset arvot, `complete` ja
  `input_required`, sekä niiden laajennusten arvot, joista ilmoitetaan
  ominaisuuksissa. Tämä asiakas ei ilmoita laajennuksia.
- Asiakkaiden **ON** käsiteltävä puuttuvaa `resultType` arvoa `complete` ainoastaan
  taaksepäinyhteensopivuuden vuoksi sellaisten palvelimien kanssa, jotka käyttävät aiempia protokollaversioita ja
  jotka eivät lähetä tätä kenttää.

Python-SDK hylkää työkalutuloksen, josta puuttuu `resultType` yhteyden protokollaversiossa 2026-07-28,
mutta hyväksyy tuntemattoman merkkijonon, kuten `"mystery"`. Python-
asiakkaat paikkaavat tämän puutteen pienellä `known()` tarkistuksella, joka antaa virheen
tuloksen tulostamisen sijaan. `test_result_type.py` todistaa molemmat tapaukset oikeaa palvelinta vasten.
käyttämällä

## Suojaa jatkotila

> [!WARNING]
> HTTP-tilassa käytetään opetustarkoituksiin tarkoitettuja julkisia tunnisteita `Bearer local-alice` ja
> `Bearer local-bob`. Ne eivät ole tuotantotason todennusta: toinen paikallinen
> käyttäjä voi esiintyä kumpana tahansa. Kuuntelijat sidotaan loopback-osoitteeseen, Host-otsaketta rajoitetaan
> ja selaimen Origin-otsakkeet hylätään. Älä tuo niitä julkiseen verkkoon tai tunneloi niitä.

Palvelin johtaa käyttäjän tunnisteen tästä paikallisesta rajasta, ei arvosta `clientInfo`
tai työkalun argumentista. STDIO käyttää prosessirajaa, ja `local-process`.
tuotantoympäristöissä tarvitaan itsenäisesti vahvistetut tunnistetiedot sekä jokaiselle kutsulle
tehtävä valtuutustarkistus.

| Toteutus | Tilan suojaus |
| --- | --- |
| Python | `RequestStateSecurity` satunnaisella prosessikohtaisella avaimella, vanhenemisajalla, SDK:n pyyntösidonnalla ja kutsujan sidontakutsufunktiolla. |
| TypeScript | `createRequestStateCodec` satunnaisella avaimella ja vanhenemisajalla; allekirjoitetut metodi-/ja kutsujasidonnat sekä suojatut työkalun/aihearvot tarkistetaan uudelleenyrityksen yhteydessä. Tunniste allekirjoitetaan, **mutta sitä ei salata**. |
| C# | ASP.NET Coren väliaikainen, aikarajattu tietosuoja; suojattu kutsuja, metodi, työkalu ja aihe tarkistetaan uudelleenyrityksen yhteydessä. Avaimia ei tallenneta käyttäjän profiiliin. |

Tila vanhenee kymmenen minuutin kuluttua. Testeissä asetetaan `SAMPLE_STATE_TTL_SECONDS=1` arvoksi
vanhenemisen testaamiseksi ilman pitkää odotusta. Kaikki toteutukset menettävät avaimensa
uudelleenkäynnistyksessä. Todellinen usean esiintymän käyttöönotto vaatii turvallisesti jaetut avaimet ja
yhdenmukaisen tunnisterajauksen.

Pidä tunnisteet asiakkaalle läpinäkymättöminä äläkä lisää niihin salaisuuksia. Eheys ja
vanheneminen eivät tee tunnisteesta kertakäyttöistä. Testissä toistetaan tarkoituksella kelvollinen
jatkopyyntö, ja tuloksena saadaan sama harmiton esikatselu. Muuttava työkalu
tarvitsisi pysyvän, kutsujaan sidotun idempotenssin tai atomisen nonce-arvon kulutuksen.
Syötteen tarkistus ja käyttäjän suostumus eivät korvaa valtuutusta.

## Varmista toiminta

Kullakin kielellä suoritetaan samat viisi testiä oikeaa SDK-palvelinta vasten. Testit kattavat
molemmat siirtotavat, oikeat SDK-asiakkaat, ilmoitetut ominaisuudet, hyväksymisen,/hylkäämisen,/
peruuttamisen, virheelliset tyylit, puuttuvat vastaukset, muuntelun, kutsujan/aiheen muuttumisen,
vanhenemisen ja turvallisen toiston. HTTP-välittäjän tallennin tarkistaa SDK-asiakkaan
uuden uudelleenyritystunnisteen ja tarkan tilan palautuksen. Testit antavat ennustettavia vastauksia vain
testien käynnistämälle asiakkaalle; tavallinen asiakas odottaa käyttäjän valintaa.

Käytä Inspectoria 2.18.0 modernissa tilassa kunkin palvelimen löytämiseen ja listaa `preview_note`.
Tallennettu Inspector 2.17.0 -tarkistus kattoi **työkalujen löytämisen,**, ei vuorovaikutteista MRTR-
vaihetta; käytä koko syötevaihtoon SDK-asiakasta tai testejä.

HTTP-testit käynnistyvät vasta, kun palvelin vastaa oikeaan `server/discover`
pyyntöön. Jaettu `readiness.py` aputoiminto yrittää uudelleen viiveellä enintään 20
sekunnin ajan ja epäonnistuu sitten viimeisimmällä virheellä, joten hidas kone ei aiheuta
virheellistä epäonnistumista. Palvelimet aloittavat myös kuuntelun ennen URL-osoitteensa tulostamista.

## Kysy selaimessa paljastamatta tunnistetietoja

Lomake on kuin vastaanottovirkailijalle ääneen vastaaminen: virkailija
kuulee vastauksesi ja välittää sen eteenpäin. URL-tila on kuin virkailija ohjaisi
sinut pankille kuuluvaan yksityiseen koppiin. Näppäilet PIN-koodisi
kopissa, eikä virkailija koskaan kuule sitä. Kun palaat,
virkailija kysyy pankilta uudelleen, ja pankki kertoo, saitko asian valmiiksi.

Tässä laboratoriossa vastaanottovirkailija on MCP-asiakas, koppi on pieni sivu, jota
palvelin isännöi osoitteessa `127.0.0.1`, ja uudelleen kysyminen tarkoittaa alkuperäisen työkalukutsun
uudelleenyritystä. Työkalu `demo_forecast` tarvitsee keksityn API-avaimen ennen kuin se palauttaa
keksityn sääennusteen. Avain ei koskaan päädy asiakkaalle, sen lokeihin eikä mallille.
Tämä osa on toteutettu vain Pythonilla.

### Valitse lomaketila tai URL-tila

| | Lomaketila (`preview_note`) | URL-tila (`demo_forecast`) |
| --- | --- | --- |
| Palvelin lähettää | `mode: "form"`, `message`, ja `requestedSchema` | `mode: "url"`, `message`, ja `url`; ei kenttiä |
| Henkilö vastaa | Asiakkaan omassa käyttöliittymässä | Palvelimen sivulla selaimessa |
| Asiakas palauttaa | `accept` arvolla `content`, `decline`, tai `cancel` | `accept` (vain suostumuksen), `decline`, tai `cancel`; ei sisältöä |
| Kuka näkee vastauksen | Asiakas ja sen jälkeen palvelin | Vain palvelin |
| Käyttötarkoitus | Ei-arkaluonteiset valinnat, kuten muistiinpanotyyli | Salasanat, API-avaimet, käyttöoikeustunnukset ja maksutiedot |
| Asiakkaan valinnainen tuki | `elicitation.form` (tyhjä `elicitation` objekti tarkoittaa myös lomaketta) | `elicitation.url` |

> [!IMPORTANT]
> Palvelimet **EIVÄT SAA** käyttää lomaketilaa salasanojen, API-avainten, käyttöoikeus-
> tunnusten tai maksutietojen pyytämiseen, vaan niiden **ON** käytettävä URL-tilaa
> ([Syötepyyntö: käyttäjän vuorovaikutusmalli](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Älä koskaan lisää salasanakenttää lomakkeeseen edes demossa.

### Seuraa vaihtoa

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **Ilmoita tuesta.** Asiakas ilmoittaa
   `{"elicitation": {"form": {}, "url": {}}}` kunkin pyynnön
   `_meta["io.modelcontextprotocol/clientCapabilities"]`ominaisuuksissa. Palvelimet **EIVÄT SAA**
   lähettää tilaa, jota asiakas ei tue
   ([ominaisuudet](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Ilman `url`palvelin palauttaa virheen `-32021` arvolla
   `data.requiredCapabilities` eikä luo linkkiä. Lomakkeeseen ei siirrytä varavaihtoehtona,
   koska salaisuutta ei voi pyytää lomaketilassa. Python-SDK ilmoittaa molemmat tilat
   aina, kun sille välitetään jokin `elicitation_callback`, joten se `url_client.py` peruuttaa
   lomakepyynnöt, joita se ei näytä.
2. **Korreloi läpinäkymättömästi.** Linkki päättyy satunnaiseen 32 merkin tunnisteeseen. Se ei sisällä
   käyttäjän nimeä, kaupunkia tai avainta. Palvelin säilyttää omassa
   muistissaan omistajan ja vanhenemisajan sekä lisää saman tunnisteen kenttään `requestState`, jonka `MCPServer` sinetöi, jotta
   asiakas ei voi lukea tai muuttaa sitä.
3. **Pyydä suostumus.** Asiakas näyttää, mikä palvelin pyytää suostumusta ja miksi,
   koko URL-osoitteen ja korostetun isäntänimen sekä varoitukset Punycode-osoitteista, välilyönneistä
   ennen `@`, ja sivuista, jotka eivät käytä HTTPS-yhteyttä. Vain `open` avaa selaimen; mikä tahansa muu
   vastaus peruuttaa pyynnön. Asiakas ei koskaan hae URL-osoitetta tai sen metatietoja.
4. **Viimeistele sivuston ulkopuolella.** Sivu hyväksyy avaimen vain samalta henkilöltä,
   joka aloitti pyynnön, vain omasta alkuperästään ja vain kerran.
5. **Yritä uudelleen saadaksesi tuloksen.** `accept` tarkoittaa ”suostuin”, ei ”sain valmiiksi”.
   Asiakas yrittää alkuperäistä pyyntöä uudelleen `tools/call` uudella JSON-RPC-tunnisteella ja
   samoilla argumenteilla sekä palauttaa täsmälleen `requestState`, ja `inputResponses.connect`.
   Palvelin tarkistaa oman tietovarastonsa. Jos sivua ei ole viimeistelty, palvelin
   palauttaa uuden `input_required` samalla linkillä, eikä asiakas
   pyydä suostumusta uudelleen
   ([URL-tilan pyynnöt](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Versiosta 2026-07-28 poistettiin `notifications/elicitation/complete` ja
`elicitationId` kenttä. Asiakas saa tuloksen selville yrittämällä alkuperäistä
pyyntöä uudelleen, ja uudelleenyritysten korrelointia tarvitsevat palvelimet lisäävät oman tunnisteensa
`requestState` ([muutoslokin kohtaan 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Älä odota valmistumisilmoitusta.

### Suorita URL-tilan harjoitus

Suorita `solution/python`, kun ympäristö
[Python-ratkaisun](solution/python/README.md) on aktiivisena:

```powershell
python -W error url_client.py
```

Kirjoita `open`. Oletusselaimesi avaa sivun. Kirjaudu sisään käyttäjänä `local-process`,
kirjoita keksitty avain, kuten `demo-key-12345` (8–64 kirjainta, numeroa, yhdysmerkkiä tai
alaviivaa), ja valitse **Yhdistä**. Palaa päätteeseen ja paina Enter-näppäintä.
Portti ja linkin tunnus ovat eri kullakin suorituskerralla:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

Jos painat Enter-näppäintä ennen kuin olet valmis, näet toisen
`input_required` rivin ja `The server says the browser step isn't finished yet.`
Suorita uudelleen ja kirjoita `decline` nähdäksesi selkeän epäonnistumistuloksen:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Käytä `--no-browser` tulostaaksesi URL-osoitteen selaimen avaamisen sijaan. HTTP:tä varten
suorita `python -W error url_server.py --http` yhdessä päätteessä ja
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` toisessa.
Asiakas lähettää `Bearer local-alice`, joten kirjaudu sivulle käyttäjänä `local-alice`.
Nämä harjoituskirjautumiset ovat julkisia; oikealla sivulla käytetään sen omaa kirjautumista, kuten
OpenID Connect -istuntoa.

### Miten harjoitus täyttää tietoturvasäännöt

Kaikki säännöt ovat peräisin
[elicitation-sivulta](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
ellei toisin mainita.

| Sääntö | Vaatimustaso | Tässä harjoituksessa |
| --- | --- | --- |
| Näytä, mikä palvelin pyytää tietoja | Asiakas **MUST** | Kehote nimeää palvelimen ja sen siirtotavan. |
| Tarjoa selkeät kieltäytymis- ja peruutusvaihtoehdot | Asiakas **MUST** | `decline` ja `cancel` kehotteessa; `cancel` odotuksen aikana. |
| Älä esilataa URL-osoitetta tai sen metatietoja | Asiakas **MUST NOT** | Asiakas ei koskaan muodosta yhteyttä sivuun; testit laskevat jokaisen sivupyynnön. |
| Älä avaa URL-osoitetta ilman nimenomaista suostumusta | Asiakas **MUST NOT** | Vain `open` avaa selaimen. |
| Näytä koko URL-osoite ennen suostumusta | Asiakas **MUST** | `Full URL:` rivi, jossa muut kuin ASCII-merkit on escapetettu. |
| Korosta verkkotunnus; varoita Punycode-osoitteista | Asiakas **SHOULD** | `Destination: >>> host <<<` ja varoitukset. |
| Avaa URL-osoite niin, etteivät asiakas ja malli näe sisältöä tai syötettä | Asiakas **MUST** | Järjestelmän selain avaa sen; asiakas ei koskaan lue sivua. |
| Ei loppukäyttäjän tietoja eikä valmiiksi todennettua pääsyä URL-osoitteessa | Palvelin **MUST NOT** | Linkissä on vain satunnainen tunnus; sivu edellyttää silti kirjautumista. |
| Vaiheen suorittava käyttäjä on sama, joka aloitti sen | Palvelin **MUST** | Sivun kirjautumisen on vastattava linkin luonutta kutsujaa. |
| Sido elicitation asiakkaan ja käyttäjän identiteettiin | Palvelin **MUST** | Linkki ja sinetöity `requestState` on sidottu kutsujaan. |
| Tunnistetiedot eivät kulje asiakkaan kautta; palvelin ei lähetä niitä asiakkaalle | **MUST** ([OAuth-virrat-osio](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Työkalun tulos kertoo vain, että avain pysyi palvelimella. |
| Käsittele kieltäytyminen ja peruutus | Palvelin **MUST** | Palvelin hylkää linkin ja palauttaa virhetuloksen. |
| Käytä HTTPS-yhteyttä kehitysympäristön ulkopuolella | Palvelin **SHOULD** | Loopback-HTTP on tarkoitettu vain tähän harjoitukseen. |

Nämä valinnat ovat harjoittelua, eivät protokollasääntöjä: kukin linkki toimii kerran ja
vanhenee pyyntötilan mukana kymmenen minuutin kuluttua, ja sivu tarkistaa `Host`
ja `Origin` sekä lähettää `no-store` ja rajoittavan Content Security Policy -käytännön.
URL-tila muodostaa yhteyden kolmannen osapuolen palveluun; sillä ei kirjauduta MCP-palvelimeen.
Palvelimet **MUST NOT** luottaa URL-tilaan käyttäjien valtuuttamisessa.

### URL-tilan varmistaminen

Suorita `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Odota tulokseksi `Ran 27 tests` ja `OK`. Testit vastaavat käyttäjän puolesta injektoitujen
takaisinkutsujen avulla ja toimivat selaimena paikallisen HTTP-asiakkaan kanssa, joten oikeaa selainta ei
avata.

| Mitä on todistettu | Testit kohteessa `test_url_mode.py` ellei toisin mainita |
| --- | --- |
| Paikallinen käyttöönotto suostumuksella | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Tarkka kohde ja suostumus | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Ei esilatausta | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Läpinäkymätön korrelaatio | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Salaisuus pysyy poissa asiakkaalta | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Uusi yritys tuloksen saamiseksi; ei `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Lomake vai URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Kieltäytyminen tuottaa selkeän epäonnistumistuloksen | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Sama käyttäjä aloittaa ja viimeistelee | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Tuntematon `resultType` ei kelpaa | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Vastaavuusharjoitus (Java)

Siirrä URL-tilan asiakas Java SDK:n moderniin rajapintaan
(`io.modelcontextprotocol.modern`). Valmis ratkaisu on tiedostossa
[Java URL-tilan asiakas](solution/java/README.md). Se on vain asiakas; se viestii
Pythonin kanssa `url_server.py`.

1. Ilmoita `elicitation.url` kunkin pyynnön asiakkaan ominaisuuksissa.
2. Kun työkalu palauttaa `input_required` URL-tilan pyynnön yhteydessä, tulosta
   palvelimen nimi, koko URL-osoite ja isäntä ja lue sitten `open`, `decline`, tai
   `cancel`.
3. Avaa URL-osoite vasta, kun `open`, joko `java.awt.Desktop.browse` tai
   tulostamalla se. Älä lähetä asiakkaasta siihen HTTP-pyyntöjä.
4. Yritä alkuperäistä `tools/call` uudelleen uudella pyyntötunnuksella, samoilla
   argumenteilla, täsmälleen samalla `requestState`, ja `inputResponses.connect`.
5. Hylkää kaikki `resultType` muut kuin `complete` tai `input_required`.
6. Osoita se kohteeseen `url_server.py --http` ja tarkista, että se tulostaa samat
   `complete:` ja `error: decline:` rivit kuin Python-asiakas.

Valmiissa ratkaisussa on 4 JUnit-testiä, ja `parity_check.py` se suorittaa 6 skenaariota
joissa Java- ja Python-tulosteita verrataan rivi riviltä. Yksi puute jää:
Java SDK 2.2.0 hyväksyy tuloksen, josta puuttuu `resultType` arvona `complete`, jopa
2026-07-28-palvelimelta, ja vastaavuustesti kirjaa tämän. Oikean selaimen avaaminen on
**VARMENTAMATON**; automaattiset tarkistukset käyttävät `--no-browser`.

## Mitä tämä korvaa

Elicitation käyttää nykyistä
[MRTR-mallia](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Se ei muuta vanhentuneita Sampling- tai Roots-hyötykuormia suositelluiksi rajapinnoiksi.
Mallin luomiseen käytä olemassa olevia
[suorien palveluntarjoajien asiakkaita](../03-llm-client/README.md) tai
[kutsu mallia suoraan (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Kontekstia varten käytä [sallittujen listalla olevia asiakirja-argumentteja](../17-stateless-core/README.md).
Katso [jossa oppitunti 3.14 siirsi](../14-sampling/README.md) ja
[vanhentuneen rekisterin](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Lähteiden alkuperä

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  ja `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR-opas](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  ja `packages/server/src/server/requestStateCodec.ts`
  ([lähde](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  ja `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([lähde](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URL-tila käyttää asennettuja `mcp==2.3.0` tyyppejä `ElicitRequestURLParams` ja
  `InputRequiredResult` (`mcp_types/_types.py`). Asiakkaan ominaisuus tulee lähteestä
  joka `ClientSession` (`mcp/client/session.py`), jossa lomake- ja URL-tilat ilmoitetaan yhdessä aina, kun
  on asetettu. `elicitation_callback` on määritetty.
- Määritys: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [monen edestakaisen viestin pyynnöt (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` säännöt](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  ja [muutosloki](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Tallennetut suoritukset ja rajoitukset ovat tiedostossa [siirtoraportti](../../working/mcp-2026-07-28-migration.md).
Palaa [moduulin oppimispolkuun](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->