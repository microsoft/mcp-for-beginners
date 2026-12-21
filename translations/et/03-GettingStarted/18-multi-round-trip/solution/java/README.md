# URL-režiimi sisendipäringu klient Javas

> See õppetund põhineb [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

See on Java port `url_client.py`, õppetunni kliendist, mis asub
[URL-režiimi laboris](../../README.md#run-the-url-mode-lab). See kasutab ainult tänapäevast
API-t (`io.modelcontextprotocol.modern`) ametliku
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ja suhtleb Pythoni `url_server.py`-ga. Selle labori jaoks pole Java serverit.

Klient kuvab serveri nime, täieliku URL-i ja sihthosti ning seejärel
küsib enne millegi avamist luba. See ei saada kunagi päringut URL-ile endale, vaid
saab tulemuse teada ainult algset päringut uuesti proovides `tools/call`.

## Eeltingimused

- Temurini JDK 25 (kontrollitud versiooniga 25.0.5.1+2) ja Maven 3.9.x.
- Pythoni [lahendus](../python/README.md) keskkond, kus käivitatakse
  `url_server.py` ja vastavuskontroll.

## Koosta ja testi

Käsus `solution/java`:

```powershell
mvn -B -ntp verify
```

Eeldatakse `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` ja
`BUILD SUCCESS`. Järk kirjutab väljundi `target/url-client.jar`.

## Käivitamine

STDIO kaudu käivitab klient `../python/url_server.py` käsuga `python` failist
oma `PATH`. Aktiveeri Pythoni keskkond, seejärel käsureal `solution/java`:

```powershell
java -jar target/url-client.jar
```

Lisa `--python <path>` teise interpretaatori kasutamiseks, `--no-browser` URL-i väljastamiseks
brauseri avamise asemel või `--city` linna muutmiseks.

Sisesta `open`. Avaneb sinu vaikebrauser. Logi sisse kasutajana `local-process`,
sisesta väljamõeldud võti, näiteks `demo-key-12345`, ja vali **Ühenda**. Naase
terminali ja vajuta Enter.

HTTP puhul käivita server kaustas `solution/python` koos aktiveeritud keskkonnaga:

```powershell
python -W error url_server.py --http
```

Seejärel käivita teises terminalis kaustas `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Klient saadab `Bearer local-alice`, seega logi lehele sisse kasutajana `local-alice`.
Selles käivituses kasutati `--no-browser`ja enne brauseri
sammu lõpulejõudmist vajutati Enterit üks kord. Port ja lingi ID erinevad igal käivitamisel:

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

Taaskäivita server, käivita klient uuesti ja sisesta `decline` , et näha selget
ebaõnnestumist:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Kontrolli Pythoni kliendiga vastavust

Kui Pythoni keskkond on aktiivne, siis käsus `solution/java`pärast järku:

```powershell
python -W error parity_check.py
```

Eeldatakse `Ran 6 tests` ja `OK`. Iga stsenaarium käivitab uue `url_server.py`,
sest server jätab ühendatud võtme meelde. Skript sisestab inimese
vastused ja tegutseb brauserina: laadib lehe ning saadab seejärel vormi koos
lehe enda `Origin`ga. Päris brauserit ei avata. Testid tõestavad:

- `test_http_open_connect_and_retry`: kui pordid ja lingi ID-d on maskeeritud, on
  Java ja Pythoni transkriptsioonid identsed. Mõlemas kuvatakse nõusolek, varajane
  korduskatse, brauseri etapp ja seejärel `complete:`.
- `test_http_decline`: identsed transkriptsioonid, mis lõpevad `error: decline:`.
- `test_http_unrecognized_answer_cancels`: identsed transkriptsioonid; tundmatu
  vastus tühistab toimingu ega ava brauserit.
- `test_stdio_open_connect_and_retry`: identsed transkriptsioonid STDIO kaudu, koos
  sisse `local-process` logimisega.
- `test_unknown_result_type_is_invalid_not_complete`: puhverserver muudab
  lõpliku `resultType` väärtuseks `mystery`, ning Java klient ebaõnnestub selle asemel, et
  tulemust väljastada.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: puhverserver eemaldab
  lõpliku `resultType`ning Java klient aktsepteerib tulemust lõpetatuna.
  Vaata [Mida Java SDK siin teeb ja mida mitte](#what-the-java-sdk-does-and-doesnt-do-here).

JUnit-testid failis `UrlClientTest` hõlmavad URL-i kontrollimist, juhtmärkide
ja sarnase välimusega märkide eest põgenemist, nõusolekut ning lingi kahekordse avamise vältimist.

## Harjutuse etapid ja tõendid

Need on õppetunni Java vastavusharjutuse kuus etappi.

1. **Deklareeri `elicitation.url` igas päringus.** Klient registreerib ainult
   URL-i töötleja koos `ToolSpec.urlElicitation`ja SDK loob iga
   päringu kliendivõimalused registreeritud töötlejate põhjal. `url_server.py`
   keeldub päringust ilma `elicitation.url` koos `-32021` enne kui loob
   lingi, nii et nii esimene kutse kui ka varajane korduskatse tõestavad seda.
2. **Kuva server, täielik URL ja host ning küsi luba.** Vaata
   `UrlModeUser.consent`; transkriptsioonid vastavad Pythoni kliendi omadele.
3. **Ava ainult pärast `open`.** Ainult `open` kutsub `java.awt.Desktop.browse` (või
   väljastab URL-i koos `--no-browser`)-ga. Kliendil pole kooditeed, mis saadaks
   päringu URL-ile. `onlyOpenStartsTheBrowser` kontrollib nõusolekureeglit.
4. **Proovi algset kutset uuesti.** Iga `callOnce()` saadab uue JSON-RPC-päringu
   uue ID-ga. Korduskatse säilitab samad argumendid, täpse `requestState`,
   ja `inputResponses.connect`. Server aktsepteerib pitseeritud oleku, mille ta
   seob helistaja ja argumentidega, ning lõpetab päringu.
5. **Keeldu tundmatust `resultType`.** SDK teeb seda, nagu
   `test_unknown_result_type_is_invalid_not_complete` näitab. Puuduv
   `resultType` on teadaolev lünk, mida kirjeldatakse järgmisena.
6. **Väljasta samad read nagu Pythoni klient.** Neli transkriptsioonitesti
   võrdlevad kogu väljundit, sealhulgas `complete:` ja `error: decline:` ridu.

## Mida Java SDK siin teeb ja mida mitte

- **Kas:** `ToolSpec.callOnce()` tagastab kas `CallToolResult` või
  `InputRequiredResult`, seega käivitab klient voorud ise ja väljastab iga
  `input_required` rea nagu Pythoni klient. `call()` käivitaks voorud
  sinu eest registreeritud töötleja kaudu; vt
  [Voorude ise käivitamine](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Kas:** Iga päring deklareerib ainult need sisendipäringu režiimid, millel on
  töötleja. See klient deklareerib ainult URL-režiimi. Pythoni klient deklareerib vormi
  ja URL-i koos, sest selle SDK reklaamib mõlemat ühe tagasihelistamise jaoks.
- **Ei:** Puuduvast `resultType`keelduda. Alates 2026-07-28 sisaldab tulemus
  välja `resultType`ning klient käsitleb puuduva väärtusena `complete` ainult
  varasemate versioonidega serverite puhul. Java SDK 2.2.0 dekodeerib puuduva väärtuse kujul
  `complete` kõigi serverite puhul ning dekodeeritud kirjed ei ütle, kas see
  puudus, seega ei saa klient seda kontrolli lisada. `url_client.py` keeldub sellest.
- **Kavandatult erinev:** Terminali sisendi lõpp loetakse väärtuseks `cancel`.
  Pythoni klient peatub koos veaga `EOFError`.
- **Kavandatult erinev:** Klient parsib URL-e teegi abil `java.net.URI`, mis
  on rangem kui Pythoni oma `urlsplit`. See tühistab URL-i, mida `URI` ei saa parsida.
  See loeb hosti toorauthority'st, nii et ka mitte-ASCII hostid saavad
  Punycode'i hoiatuse.
- **KINNITAMATA:** päris brauseri avamisega `Desktop.browse`. Automatiseeritud
  kontrollid kasutavad `--no-browser`, seega brauser ei käivitu.
- **Ei käsitleta:** Java URL-režiimi server, vormirežiim, Tasks ja muud
  laiendused.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->