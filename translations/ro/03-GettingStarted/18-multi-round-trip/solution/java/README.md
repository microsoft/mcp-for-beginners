# Client de elicitare în modul URL în Java

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aceasta este o portare în Java a `url_client.py`, clientul din lecția despre
[laboratorul în modul URL](../../README.md#run-the-url-mode-lab). Folosește doar
API-ul (`io.modelcontextprotocol.modern`) SDK-ului oficial
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
și comunică cu serverul Python `url_server.py`. Pentru acest laborator nu există un server Java.

Clientul afișează numele serverului, URL-ul complet și gazda de destinație, apoi
cere permisiunea înainte de a deschide ceva. Nu trimite niciodată o solicitare către URL-ul propriu-zis și
află rezultatul doar reîncercând apelul original `tools/call`.

## Cerințe preliminare

- Temurin JDK 25 (verificat cu 25.0.5.1+2) și Maven 3.9.x.
- Mediul [soluției Python](../python/README.md) care rulează
  `url_server.py` și verificarea parității.

## Compilare și testare

În `solution/java`:

```powershell
mvn -B -ntp verify
```

Așteptați-vă la `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` și
`BUILD SUCCESS`. Compilarea generează `target/url-client.jar`.

## Rulare

Prin STDIO, clientul pornește `../python/url_server.py` cu `python` din
directorul `PATH`. Activați mediul Python, apoi, în `solution/java`:

```powershell
java -jar target/url-client.jar
```

Adăugați `--python <path>` pentru a folosi un alt interpretor, `--no-browser` pentru a afișa
URL-ul în loc să deschidă un browser sau `--city` pentru a schimba orașul.

Tastați `open`. Browserul implicit deschide pagina. Autentificați-vă ca `local-process`,
introduceți o cheie fictivă, de exemplu `demo-key-12345`și selectați **Conectare**. Reveniți la
terminal și apăsați Enter.

Pentru HTTP, porniți serverul în `solution/python` cu mediul său activ:

```powershell
python -W error url_server.py --http
```

Apoi, într-un alt terminal din `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Clientul trimite `Bearer local-alice`, așa că autentificați-vă pe pagină ca `local-alice`.
Această rulare a folosit `--no-browser`, iar Enter a fost apăsat o dată înainte ca pasul din browser
să fie încheiat. Portul și ID-ul linkului diferă la fiecare rulare:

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

Reporniți serverul, rulați din nou clientul și tastați `decline` pentru a vedea un rezultat clar
de eșec:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Verificarea parității cu clientul Python

Cu mediul Python activat, în `solution/java`, după compilare:

```powershell
python -W error parity_check.py
```

Așteptați-vă la `Ran 6 tests` și `OK`. Fiecare scenariu pornește un `url_server.py`,
nou, deoarece serverul reține o cheie conectată. Scriptul introduce
răspunsurile persoanei și acționează ca browserul: încarcă pagina, apoi trimite formularul cu
propriul `Origin`al paginii. Nu se deschide niciun browser real. Testele demonstrează că:

- `test_http_open_connect_and_retry`: odată mascate porturile și ID-urile linkurilor, transcrierile
  Java și Python sunt identice. Ambele afișează consimțământul, o
  reîncercare timpurie, pasul din browser, apoi `complete:`.
- `test_http_decline`: transcrieri identice care se încheie cu `error: decline:`.
- `test_http_unrecognized_answer_cancels`: transcrieri identice; un răspuns
  nerecunoscut anulează operația și nu deschide niciodată browserul.
- `test_stdio_open_connect_and_retry`: transcrieri identice prin STDIO, cu
  autentificarea `local-process` realizată.
- `test_unknown_result_type_is_invalid_not_complete`: un proxy modifică valoarea
  finală `resultType` în `mystery`, iar clientul Java eșuează în loc să
  afișeze un rezultat.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: un proxy elimină valoarea
  finală `resultType`, iar clientul Java acceptă rezultatul ca fiind complet.
  Consultați [Ce face și ce nu face Java SDK aici](#what-the-java-sdk-does-and-doesnt-do-here).

Testele JUnit din `UrlClientTest` acoperă inspectarea URL-urilor, escape-ul caracterelor de control
și al caracterelor asemănătoare, consimțământul și evitarea deschiderii de două ori a unui link.

## Pașii exercițiului și dovezile

Aceștia sunt cei șase pași ai exercițiului de paritate Java din lecție.

1. **Anunțarea `elicitation.url` la fiecare solicitare.** Clientul înregistrează doar
   un handler URL cu `ToolSpec.urlElicitation`, iar SDK-ul construiește capacitățile clientului pentru fiecare
   solicitare pe baza handlerelor înregistrate. `url_server.py`
   refuză o solicitare fără `elicitation.url` cu `-32021` înainte să creeze
   un link, astfel încât atât primul apel, cât și reîncercarea timpurie demonstrează acest lucru.
2. **Afișarea serverului, a URL-ului complet și a gazdei, apoi solicitarea consimțământului.** Consultați
   `UrlModeUser.consent`; transcrierile corespund celor ale clientului Python.
3. **Deschiderea numai după `open`.** Doar `open` apelează `java.awt.Desktop.browse` (sau
   afișează URL-ul cu `--no-browser`). Clientul nu are nicio cale de cod care să trimită
   o solicitare către URL. `onlyOpenStartsTheBrowser` verifică regula de consimțământ.
4. **Reîncercarea apelului original.** Fiecare `callOnce()` trimite o nouă solicitare JSON-RPC
   cu un ID nou. Reîncercarea păstrează aceleași argumente, exact `requestState`,
   și `inputResponses.connect`. Serverul acceptă starea sigilată, pe care o
   asociază apelantului și argumentelor, apoi finalizează.
5. **Respingerea unui `resultType`.** necunoscut. SDK-ul face acest lucru, după cum
   `test_unknown_result_type_is_invalid_not_complete` arată. Un
   `resultType` absent este o lacună cunoscută, descrisă în continuare.
6. **Afișarea acelorași linii ca în clientul Python.** Cele patru teste ale transcrierilor
   compară întregul rezultat, inclusiv liniile `complete:` și `error: decline:` .

## Ce face și ce nu face Java SDK aici

- **Face:** `ToolSpec.callOnce()` returnează fie un `CallToolResult` fie un
  `InputRequiredResult`, astfel încât clientul execută singur rundele și afișează fiecare
  `input_required` linie, la fel ca clientul Python. `call()` ar executa rundele
  pentru dvs. prin handlerul înregistrat; consultați
  [Executarea rundelor de unul singur](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Face:** Fiecare solicitare declară doar modurile de elicitare pentru care are un
  handler. Acest client declară doar modul URL. Clientul Python declară modul formular
  și modul URL împreună, deoarece SDK-ul său le anunță pe ambele pentru un singur callback.
- **Nu face:** respingerea unui `resultType`absent. Începând cu 2026-07-28, un rezultat
  include `resultType`, iar un client tratează o valoare absentă doar ca `complete` pentru
  serverele cu revizii anterioare. Java SDK 2.2.0 decodează o valoare absentă ca
  `complete` pentru orice server, iar înregistrările decodate nu indică dacă valoarea
  lipsea, așa că acest client nu poate adăuga verificarea. `url_client.py` o respinge.
- **Diferit în mod intenționat:** Sfârșitul intrării în terminal este considerat `cancel`.
  Clientul Python se oprește cu un `EOFError`.
- **Diferit în mod intenționat:** Clientul analizează URL-urile cu `java.net.URI`, care
  este mai strict decât `urlsplit`cel din Python. Anulează un URL care `URI` nu poate fi analizat.
  Gazda este citită din autoritatea brută, astfel încât gazdele non-ASCII afișează în continuare avertismentul
  Punycode.
- **NEVERIFICAT:** Deschiderea unui browser real cu `Desktop.browse`. Verificările automate
  folosesc `--no-browser`, deci nu pornește niciun browser.
- **Nu sunt acoperite:** Un server Java în modul URL, modul formular, Tasks și alte
  extensii.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->