# URL režimo duomenų rinkimo klientas Java kalba

> Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tai Java prievadas `url_client.py`, pamokos
[URL režimo laboratorinio darbo](../../README.md#run-the-url-mode-lab). Jis naudoja tik šiuolaikinę
API (`io.modelcontextprotocol.modern`) oficialiojo
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ir kalbasi su Python `url_server.py`. Šiam laboratoriniam darbui Java serverio nėra.

Klientas parodo serverio pavadinimą, visą URL ir paskirties pagrindinį kompiuterį, tada
prieš ką nors atidarydamas paprašo leidimo. Jis niekada nesiunčia užklausos pačiu URL, o
rezultatą sužino tik pakartodamas pradinį `tools/call`.

## Būtinosios sąlygos

- Temurin JDK 25 (patikrinta su 25.0.5.1+2) ir Maven 3.9.x.
- Python [sprendimo](../python/README.md) aplinką, kurioje vykdomi
  `url_server.py` ir suderinamumo patikra.

## Sukūrimas ir testavimas

Vykdydami `solution/java`:

```powershell
mvn -B -ntp verify
```

Tikėkitės `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` ir
`BUILD SUCCESS`. Kompiliavimas įrašo `target/url-client.jar`.

## Vykdymas

Per STDIO klientas paleidžia `../python/url_server.py` su `python` iš
jūsų `PATH`. Aktyvinkite Python aplinką, tada `solution/java`:

```powershell
java -jar target/url-client.jar
```

Pridėkite `--python <path>` norėdami naudoti kitą interpretatorių, `--no-browser` kad būtų išspausdintas
URL, užuot atidarius naršyklę, arba `--city` miestui pakeisti.

Įveskite `open`. Atsidaro numatytoji naršyklė. Prisijunkite kaip `local-process`,
įveskite išgalvotą raktą, pavyzdžiui, `demo-key-12345`, ir pasirinkite **Prisijungti**. Grįžkite į
terminalą ir paspauskite Enter.

HTTP atveju paleiskite serverį `solution/python` su aktyvia aplinka:

```powershell
python -W error url_server.py --http
```

Tada kitame terminale, `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Klientas siunčia `Bearer local-alice`, todėl prisijunkite prie puslapio kaip `local-alice`.
Šiame paleidime naudota `--no-browser`, o Enter buvo paspaustas vieną kartą prieš baigiant naršyklės
žingsnį. Prievadas ir nuorodos ID kiekvieną kartą skiriasi:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

Paleiskite serverį iš naujo, vėl vykdykite klientą ir įveskite `decline` , kad pamatytumėte aiškų
nesėkmės atvejį:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Patikrinkite suderinamumą su Python klientu

Kai Python aplinka aktyvi, `solution/java`, po kompiliavimo:

```powershell
python -W error parity_check.py
```

Tikėkitės `Ran 6 tests` ir `OK`. Kiekvienas scenarijus paleidžia naują `url_server.py`,
, nes serveris įsimena prijungtą raktą. Scenarijus įveda asmens
atsakymus ir veikia kaip naršyklė: įkelia puslapį, tada pateikia formą su
paties puslapio `Origin`. Tikra naršyklė neatidaroma. Testai įrodo:

- `test_http_open_connect_and_retry`: užmaskavus prievadus ir nuorodų ID,
  Java ir Python transkriptai sutampa. Abiejuose rodomas sutikimas, ankstyvas
  pakartojimas, naršyklės veiksmas, tada `complete:`.
- `test_http_decline`: vienodi transkriptai, kurie baigiasi `error: decline:`.
- `test_http_unrecognized_answer_cancels`: vienodi transkriptai; neatpažintas
  atsakymas atšaukia veiksmą ir niekada neatidaro naršyklės.
- `test_stdio_open_connect_and_retry`: vienodi transkriptai per STDIO, su
  prisijungimu `local-process` prie sistemos.
- `test_unknown_result_type_is_invalid_not_complete`: tarpinis serveris pakeičia
  galutinį `resultType` į `mystery`, o Java klientas suklysta, užuot
  išspausdinęs rezultatą.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: tarpinis serveris pašalina
  galutinį `resultType`, o Java klientas priima rezultatą kaip užbaigtą.
  Žr. [Ką Java SDK čia daro ir ko nedaro](#what-the-java-sdk-does-and-doesnt-do-here).

Esantys JUnit testai `UrlClientTest` apima URL tikrinimą, valdymo simbolių
ir į juos panašių simbolių apsaugą, sutikimą bei neleidimą atidaryti nuorodos dukart.

## Pratimo žingsniai ir įrodymai

Tai šeši pamokos Java suderinamumo pratimo žingsniai.

1. **Skelbti `elicitation.url` kiekvienoje užklausoje.** Klientas užregistruoja tik
   URL apdorojimo priemonę su `ToolSpec.urlElicitation`, o SDK sukuria kiekvienos
   užklausos kliento galimybes pagal užregistruotas apdorojimo priemones. `url_server.py`
   atsisako užklausos be `elicitation.url` su `-32021` prieš sukurdamas
   nuorodą, todėl ir pirmasis iškvietimas, ir ankstyvas pakartojimas tai įrodo.
2. **Rodyti serverį, visą URL ir pagrindinį kompiuterį, tada prašyti leidimo.** Žr.
   `UrlModeUser.consent`; transkriptai sutampa su Python kliento transkriptais.
3. **Atidaryti tik po `open`.** Tik `open` iškvietimai `java.awt.Desktop.browse` (arba
   išspausdina URL su `--no-browser`). Kliente nėra kodo kelio, kuris siųstų
   užklausą URL adresu. `onlyOpenStartsTheBrowser` tikrina sutikimo taisyklę.
4. **Pakartoti pradinį iškvietimą.** Kiekvienas `callOnce()` siunčia naują JSON-RPC užklausą
   su nauju ID. Pakartojant paliekami tie patys argumentai, tikslus `requestState`,
   ir `inputResponses.connect`. Serveris priima užantspauduotą būseną, kurią jis
   susieja su iškvietėju ir argumentais, ir užbaigia veiksmą.
5. **Atmesti nežinomą `resultType`.** Tai atlieka SDK, kaip
   `test_unknown_result_type_is_invalid_not_complete` rodo. Trūkstamas
   `resultType` yra žinoma spraga, aprašyta toliau.
6. **Spausdinti tas pačias eilutes kaip Python klientas.** Keturi transkriptų testai
   lygina visą išvestį, įskaitant `complete:` ir `error: decline:` eilutes.

## Ką Java SDK čia daro ir ko nedaro

- **Ar:** `ToolSpec.callOnce()` pateikia arba `CallToolResult` , arba
  `InputRequiredResult`, todėl klientas pats vykdo iteracijas ir spausdina kiekvieną
  `input_required` eilutę, kaip Python klientas. `call()` vykdytų iteracijas
  už jus per užregistruotą apdorojimo priemonę; žr.
  [Pačiam vykdyti iteracijas](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Ar:** Kiekvienoje užklausoje nurodomi tik tie duomenų rinkimo režimai, kuriems yra
  apdorojimo priemonė. Šis klientas nurodo tik URL režimą. Python klientas nurodo formos
  ir URL režimus kartu, nes jo SDK vienai atgalinio iškvietimo funkcijai skelbia abu.
- **Ne:** Atmesti trūkstamą `resultType`. Nuo 2026-07-28 rezultato
  lauke yra `resultType`, o klientas trūkstamą reikšmę laiko `complete` netinkama tik
  ankstesnių versijų serveriams. Java SDK 2.2.0 iššifruoja trūkstamą reikšmę kaip
  `complete` visuose serveriuose, o iššifruotuose įrašuose nenurodoma, ar jos
  nebuvo, todėl šis klientas negali atlikti šio patikrinimo. `url_client.py` jį atmeta.
- **Sąmoningai skiriasi:** Terminalo įvesties pabaiga laikoma `cancel`.
  Python klientas sustoja su `EOFError`.
- **Sąmoningai skiriasi:** Klientas analizuoja URL naudodamas `java.net.URI`, kuris
  yra griežtesnis nei Python `urlsplit`. Jis atšaukia URL, kurio `URI` negalima išanalizuoti.
  Pagrindinį kompiuterį jis paima iš neapdorotos autoriteto dalies, todėl net ne ASCII pagrindiniams kompiuteriams pateikiamas
  įspėjimas apie Punycode.
- **NEPATVIRTINTA:** Tikros naršyklės atidarymas naudojant `Desktop.browse`. Automatizuoti
  patikrinimai naudoja `--no-browser`, todėl naršyklė nepaleidžiama.
- **Neaptarta:** Java URL režimo serveris, formos režimas, Tasks ir kiti
  plėtiniai.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->