# Client Java de elicitation în modul URL

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aceasta este o versiune Java a `url_client.py`, clientul din lecția
[laboratorului în modul URL](../../README.md#run-the-url-mode-lab). Folosește doar
API-ul (`io.modelcontextprotocol.modern`) modern al
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
oficial și comunică cu `url_server.py`. Pentru acest laborator nu există un server Java.

Clientul afișează numele serverului, URL-ul complet și gazda destinație, apoi
solicită confirmarea înainte de a deschide ceva. Nu trimite niciodată o cerere către URL-ul în sine și
află rezultatul doar reîncercând apelul original `tools/call`.

## Cerințe preliminare

- Temurin JDK 25 (verificat cu 25.0.5.1+2) și Maven 3.9.x.
- Mediul [soluției Python](../python/README.md) care rulează
  `url_server.py` și verificarea de paritate.

## Compilare și testare

În `solution/java`:

```powershell
mvn -B -ntp verify
```

așteptați-vă la `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` și
`BUILD SUCCESS`. Compilarea scrie `target/url-client.jar`.

## Rulare

Prin STDIO, clientul pornește `../python/url_server.py` cu `python` din
propriul `PATH`. Activați mediul Python, apoi, în `solution/java`:

```powershell
java -jar target/url-client.jar
```

Adăugați `--python <path>` pentru a folosi un alt interpretor, `--no-browser` pentru a afișa
URL-ul în loc să deschidă un browser sau `--city` pentru a schimba orașul.

Tastați `open`. Se deschide pagina în browserul implicit. Autentificați-vă ca `local-process`,
introduceți o cheie fictivă, cum ar fi `demo-key-12345`, apoi selectați **Conectare**. Reveniți la
terminal și apăsați Enter.

Pentru HTTP, porniți serverul în `solution/python` cu mediul activat:

```powershell
python -W error url_server.py --http
```

Apoi, într-un alt terminal, în `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Clientul trimite `Bearer local-alice`, așa că autentificați-vă pe pagină ca `local-alice`.
Această rulare a folosit `--no-browser`, iar Enter a fost apăsat o dată înainte ca pasul din browser
să se fi încheiat. Portul și ID-ul linkului diferă la fiecare rulare:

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

Reporniți serverul, rulați din nou clientul și tastați `decline` pentru a vedea clar un rezultat
care nu este de succes:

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
propriul `Origin`al paginii. Nu se deschide niciun browser real. Testele demonstrează:

- `test_http_open_connect_and_retry`: după mascarea porturilor și a ID-urilor linkurilor,
  transcrierile Java și Python sunt identice. Ambele afișează consimțământul, o
  reîncercare timpurie, pasul din browser, apoi `complete:`.
- `test_http_decline`: transcrieri identice care se termină cu `error: decline:`.
- `test_http_unrecognized_answer_cancels`: transcrieri identice; un răspuns
  nerecunoscut anulează operația și nu deschide niciodată browserul.
- `test_stdio_open_connect_and_retry`: transcrieri identice prin STDIO, cu
  autentificarea `local-process` de
- `test_unknown_result_type_is_invalid_not_complete`: un proxy schimbă
  finalul `resultType` în `mystery`, iar clientul Java eșuează în loc să
  afișeze un rezultat.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: un proxy elimină
  finalul `resultType`, iar clientul Java acceptă rezultatul ca fiind complet.
  Consultați [Ce face și ce nu face Java SDK aici](#what-the-java-sdk-does-and-doesnt-do-here).

Testele JUnit din `UrlClientTest` acoperă inspectarea URL-urilor, escaparea caracterelor de control
și a caracterelor asemănătoare, consimțământul și evitarea deschiderii de două ori a unui link.

## Pașii exercițiului și dovezile

Aceștia sunt cei șase pași ai exercițiului de paritate Java din lecție.

1. **Anunțați `elicitation.url` la fiecare cerere.** Clientul înregistrează doar
   un handler URL cu `ToolSpec.urlElicitation`, iar SDK-ul construiește capabilitățile clientului pentru fiecare cerere
   pe baza handlerelor înregistrate. `url_server.py`
   refuză o cerere fără `elicitation.url` cu `-32021` înainte de a crea
   un link, astfel încât atât primul apel, cât și reîncercarea timpurie demonstrează acest lucru.
2. **Afișați serverul, URL-ul complet și gazda, apoi solicitați consimțământul.** Consultați
   `UrlModeUser.consent`; transcrierile corespund celor ale clientului Python.
3. **Deschideți doar după `open`.** Doar `open` apelează `java.awt.Desktop.browse` (sau
   afișează URL-ul cu `--no-browser`). Clientul nu are nicio cale de cod care să trimită
   o cerere către URL. `onlyOpenStartsTheBrowser` verifică regula consimțământului.
4. **Reîncercați apelul original.** Fiecare `callOnce()` trimite o nouă cerere JSON-RPC
   cu un ID nou. Reîncercarea păstrează aceleași argumente, exact `requestState`,
   și `inputResponses.connect`. Serverul acceptă starea sigilată, pe care o
   asociază apelantului și argumentelor, apoi finalizează.
5. **Respingeți un `resultType`.** necunoscut
   `test_unknown_result_type_is_invalid_not_complete` SDK-ul face acest lucru, după cum
   `resultType` arată. Absența unui
6. **este o lacună cunoscută, descrisă în continuare..** Afișați aceleași linii ca în clientul Python
   Cele patru teste de transcriere `complete:` compară rezultatul complet, inclusiv liniile `error: decline:` și

## .

- **Ce face și ce nu face Java SDK aici:** `ToolSpec.callOnce()` Face `CallToolResult` returnează fie un
  `InputRequiredResult`fie un
  `input_required` , așadar clientul execută singur rundele și afișează fiecare linie `call()` , la fel ca clientul Python.
  ar executa rundele
  [pentru dvs. prin handlerul înregistrat; consultați](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Executarea rundelor pe cont propriu:** Face
  Fiecare cerere declară doar modurile de elicitation pentru care există un
  handler. Acest client declară doar modul URL. Clientul Python declară împreună modul formular și modul URL, deoarece SDK-ul său le anunță pe ambele pentru un singur callback.
- **Nu face:** Respinge `resultType`absența unui
  . Începând cu 2026-07-28, un rezultat `resultType`include `complete` , iar clientul tratează o valoare absentă ca
  doar
  `complete` pentru serverele cu revizii anterioare. Java SDK 2.2.0 decodifică o valoare absentă ca
  pentru orice server, iar înregistrările decodificate nu indică dacă valoarea `url_client.py` lipsea, așa că acest client nu poate adăuga verificarea. O valoare absentă
- **este respinsă.:** Diferit în mod intenționat `cancel`.
  Sfârșitul intrării în terminal este considerat `EOFError`.
- **Clientul Python se oprește cu un:** Diferit în mod intenționat `java.net.URI`Clientul analizează URL-urile cu
  , care este `urlsplit`mai strict decât `URI` al Python. Anulează un URL care
  nu poate fi analizat.
  Citește gazda din autoritatea brută, astfel încât și gazdele non-ASCII primesc avertismentul privind
- **Punycode.:** NEVERIFICAT `Desktop.browse`Deschiderea unui browser real cu
  . Verificările automate `--no-browser`folosesc
- **, așadar nu pornește niciun browser.:** Nu este acoperit
  Un server Java în modul URL, modul formular, Tasks și alte extensii.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->