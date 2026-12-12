# Dovezi de validare

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Data validării: **2026-12-03 UTC**. Mediu: Windows x64, izolat
**CPython 3.13.17** mediu virtual, oficial **mcp 2.3.0**.

## Reproduceți verificările

Din `11-MCPServerHandsOnLabs/solution`, utilizați:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

Mediul virtual a fost creat folosind interpretorul CPython 3.13.17 selectat.
Dependențele s-au instalat cu succes folosind pip obișnuit și
verificarea certificatelor, după ce handshake-ul TLS de descărcare a pachetelor al uv a eșuat.
Nu s-au folosit pachete globale sau opțiuni de ocolire TLS.

## Dovezi observate

| Verificare | Rezultat și limitări |
| --- | --- |
| Restaurarea dependențelor | REUȘITĂ într-un mediu izolat nou, folosind cerințele fixate |
| Suita pytest implicită | REUȘITĂ: **39 au trecut, 1 omis**, cu avertismentele tratate ca erori (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); nu mai există avertismente de depreciere ale SDK-ului |
| Consistența dependențelor | REUȘITĂ: `python -m pip check` nu raportează cerințe neîndeplinite |
| Compilarea Python | REUȘITĂ: codul sursă și testele se compilează |
| Lint pentru Markdown | REUȘIT: markdownlint-cli2 0.24.2, 17 fișiere Markdown, zero probleme; linii lungi din tabele/cu cod sunt exceptate prin configurația cu domeniu de aplicare limitat a modulului |
| Exemple PowerShell | REUȘIT: toate blocurile PowerShell au fost analizate cu analizatorul PowerShell nativ; comenzile externe nu au fost executate doar pentru că au putut fi analizate |
| Rutarea instrumentelor SDK-ului oficial | REUȘITĂ pentru toate cele cinci instrumente, ambele moduri de căutare, validare, magazine refuzate, anulare și cazuri de eroare ale dependențelor; descoperirea explicită prin wire validează/adoptarea răspunsului serverului și confirmă versiunea selectată |
| JSON-RPC prin stdio | REUȘIT: descoperire, tipuri de rezultate obligatorii, eroare de versiune neacceptată `-32022`, eroare de resursă lipsă `-32602`, MRTR, înregistrarea operatorului pe stderr și nicio notificare de jurnal de protocol, chiar și atunci când `logLevel` este furnizat |
| Limită a bazei de date | REUȘITĂ cu pool injectat: context de tenant local tranzacției, valori SQL parametrizate, rollback/eliberare în caz de erori și anulare |
| Limită a furnizorului | REUȘITĂ cu un client HTTP real și un transport injectat: implementare, domeniu de aplicare, corpul cererii, validarea vectorilor și erori cu detalii sensibile redactate |
| Exemple din documentație | Fragmente de cod Python și SQL/verificări de structură a sintaxei de configurare rulate în suita pytest implicită; acestea nu reprezintă executarea unor servicii externe/sintaxă de configurare |
| Inspector 2.17.0 | REUȘIT: versiunile moderne `tools/list` și `tools/call` pentru toate cele cinci instrumente, folosind aplicația stdio reală/router cu dependențe externe dedicate testelor |

Inspector a fost construit din codul sursă oficial al versiunii 2.17.0, disponibil la
`2069a1a4d8c777360621f4c90c04017012bd5fae`, folosind Node.js **26.14.0**.
Acestea sunt **dovezi de interoperabilitate pentru o compilare din sursă**, nu o afirmație că
pachetul npm publicat a fost instalat. Invocarea CLI a folosit interpretorul Python al aplicației și
interpretorul și
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, și
`--connect-timeout 15000`. Fiecare instrument a fost apoi apelat cu `--method tools/call`,
propriul său `--tool-name`și explicit `--tool-args-json`.

SDK-ul marchează ca depreciat helperul său pentru notificările de jurnalizare (SEP-2577). Aplicația
nu îl mai apelează: instrumentul de raportare înregistrează numărul de rânduri, cu datele sensibile sanitizate,
prin modulul `logging` Python, pe stderr. Înainte de această modificare, suita
emitea patru `MCPDeprecationWarning` mesaje de la apelul helperului; acum, cu
avertismentele tratate ca erori, trece fără probleme. Testul wire stdio confirmă
că nu se trimite niciun `notifications/message` chiar și atunci când o cerere furnizează
`io.modelcontextprotocol/logLevel`, că linia de pe stderr apare și că nu există nicio
modificare persistentă a nivelului de jurnalizare.

### Revalidarea din 2026-12-04 a modificării de jurnalizare

Suita a fost rulată din nou la 2026-12-04 UTC cu CPython 3.13.17, iar versiunea fixată
`mcp 2.3.0`. `httpx2` s-a rezolvat la **2.16.2** în locul versiunii fixate
**2.17.0**: indexul de pachete accesibil s-a oprit la 2.16.2, iar gazda fișierului PyPI
a eșuat la handshake-ul TLS de pe acel calculator. `mcp 2.3.0` necesită doar
`httpx2>=2.10.0`, dar versiunea fixată exactă **2.17.0 este NEVERIFICATĂ** aici. Nu s-au folosit
opțiuni de ocolire TLS sau instalări globale. Inspector nu a fost **nici** rulat din nou pentru
această modificare de jurnalizare; dovezile despre Inspector de mai sus sunt anterioare acesteia.

## Regresie la descoperirea în modul fix

SDK-ul 2.3.0 preîncarcă descoperirea sintetică pentru `Client(mode="2026-07-28")`;
`session.discover()` o poate returna fără a trimite o cerere. Exemplul și
testele de protocol apelează acum `send_discover("2026-07-28")`validează răspunsul brut
ca `DiscoverResult`îl adoptă și verifică `session.protocol_version`.

Noua regresie pentru punctul de intrare al exemplului a eșuat cu clientul original:
nu a observat nicio cerere de descoperire. Cu clientul corectat, trece prin
rutarea reală a SDK-ului. Verificările punctuale de protocol, stdio și documentație au dat
**24 au trecut** (la acel moment, cu patru avertismente de la helperul de jurnalizare al SDK-ului, eliminate între timp):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

Suita completă a fost rulată din nou, cu rezultatul de mai sus. Dovezile Inspector anterioare
rămân independente; Inspector nu a fost rulat din nou pentru această corecție a clientului Python.

## Neverificat în mod explicit

- **PostgreSQL activ/pgvector/RLS:** nu există o bază de date de testare configurată și populată.
  `test_live_database.py` omite explicit fără `TEST_DATABASE_URL`.
  Mock-urile și analizatorul SQL nu sunt considerate dovezi pentru RLS.
- **Foundry:** nu există un endpoint activ, o implementare sau acreditări Azure; ingestia reală,
  autorizarea furnizorului, calitatea similitudinii, latența și comportamentul cotelor nu au fost verificate.
- **VS Code:** nu s-au testat interacțiunea cu aplicația desktop sau interoperabilitatea exactă cu versiunea gazdă.
- **Containere:** nu s-a rulat o compilare Docker/sau validarea imaginii de bază/pentru platformă.
- **Cloud:** nu s-au testat implementarea Azure sau gateway-ul/serverului de autorizare HTTP,
  failover-ul PostgreSQL HA/recepția în Application Insights sau măsurarea costurilor cloud.
- **Încărcare/backup:** nu s-au efectuat benchmark-uri la scară de producție sau teste active de/restaurare a backupului.

Acestea sunt exerciții de acceptanță externe, cu condiții prealabile clare, nu motive
pentru a menține aplicația MCP executabilă pe un protocol mai vechi. Harta sursei a
[lecției/distinge](../README.md) implementarea de activitatea ghidată a
operatorului.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->