# Dovezi de validare

Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Data validării: **2026-12-03 UTC**. Mediu: Windows x64, izolat
**CPython 3.13.17** virtual **mcp 2.3.0**.

## Reproducerea verificărilor

Din `11-MCPServerHandsOnLabs/solution`, utilizați:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

Mediul virtual a fost creat folosind interpretorul selectat CPython 3.13.17
Dependențele au fost instalate cu succes folosind pip obișnuit și
verificarea certificatelor, după ce negocierea TLS pentru descărcarea pachetelor de către uv a eșuat.
Nu au fost folosite pachete globale sau opțiuni de ocolire TLS.

## Dovezi observate

| Verificare | Rezultat și limite |
| --- | --- |
| Restaurarea dependențelor | REUȘIT într-un mediu nou, izolat, folosind cerințele fixate |
| Suita pytest implicită | REUȘIT: **39 au trecut, 1 a fost omis**, cu avertismentele tratate ca erori (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); nu mai există avertismente de depreciere SDK |
| Consistența dependențelor | REUȘIT: `python -m pip check` nu raportează cerințe nesatisfăcute |
| Compilarea Python | REUȘIT: codul sursă de execuție și testele se compilează |
| Verificarea lint pentru Markdown | REUȘIT: markdownlint-cli2 0.24.2, 17 fișiere Markdown, zero probleme; liniile lungi din tabelele/de cod sunt exceptate prin configurația aplicată la nivelul modulului |
| Exemple PowerShell | REUȘIT: toate blocurile PowerShell au fost analizate cu parserul PowerShell nativ; comenzile externe nu au fost executate doar pentru că trec analiza |
| Rutarea instrumentelor SDK-ului oficial | REUȘIT pentru toate cele cinci instrumente, ambele moduri de căutare, validare, depozite refuzate, anulare și cazuri de eroare ale dependențelor; descoperirea explicită prin protocol validează/adoptarea răspunsului serverului și confirmă versiunea selectată |
| JSON-RPC prin stdio | REUȘIT: descoperire, tipurile de rezultat obligatorii, eroare pentru versiune nesuportată `-32022`, eroare pentru resursă lipsă `-32602`, MRTR, înregistrarea operatorului pe stderr și nicio notificare de protocol pentru jurnal, chiar și atunci când este `logLevel` furnizată |
| Limita bazei de date | REUȘIT cu un pool injectat: contextul de locatar la nivel de tranzacție, valorile SQL asociate/eliberarea după erori și anulare |
| Limita furnizorului | REUȘIT cu un client HTTP real și un transport injectat: implementare, domeniu de aplicare, corpul cererii, validarea vectorilor și erori cu informații sensibile redactate |
| Exemple de documente | Fragmente de cod sursă Python și sintaxa de configurare/SQL/verificările de structură rulează în suita pytest implicită; acestea nu reprezintă execuția unor servicii externe |
| Inspector 2.17.0 | REUȘIT: modern `tools/list` și `tools/call` pentru toate cele cinci instrumente, folosind aplicația stdio reală/cu rutare și dependențe externe doar pentru teste |

Inspector a fost compilat din codul sursă oficial al versiunii 2.17.0, aflat la
`2069a1a4d8c777360621f4c90c04017012bd5fae`, folosind Node.js **26.14.0**.
Acestea sunt **dovezi de interoperabilitate obținute prin compilarea codului sursă**, și nu o afirmație că
artefactul npm publicat a fost instalat. Invocarea CLI a folosit interpretorul Python al aplicației și
interpretorul aplicației și
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, precum și
`--connect-timeout 15000`. Fiecare instrument a fost apoi apelat cu `--method tools/call`,
parametrii săi `--tool-name`, precum și cu parametri expliciți `--tool-args-json`.

SDK-ul marchează ca depreciat instrumentul auxiliar pentru notificările de jurnal (SEP-2577). Aplicația
nu îl mai apelează: instrumentul de raportare înregistrează un număr de rânduri sanitizat
folosind modulul `logging` Python pentru stderr. Înainte de această modificare, suita
emitea patru `MCPDeprecationWarning` mesaje la apelul instrumentului auxiliar; cu
avertismentele tratate ca erori, acum trece fără probleme. Testul firului stdio confirmă
că nu este trimis `notifications/message` niciunul, chiar și atunci când o cerere furnizează
`io.modelcontextprotocol/logLevel`, că linia stderr apare și că nu există nicio
modificare persistentă a nivelului de jurnalizare.

### Revalidarea din 2026-12-04 a modificării de jurnalizare

Suita a fost rerulată la 2026-12-04 UTC cu CPython 3.13.17, iar versiunea fixată
`mcp 2.3.0`. `httpx2` s-a rezolvat la **2.16.2** în locul versiunii fixate
**2.17.0**: indexul de pachete accesibil s-a oprit la 2.16.2, iar gazda fișierului PyPI
nu a reușit negocierea TLS de pe acea mașină. `mcp 2.3.0` necesită doar
`httpx2>=2.10.0`, însă versiunea fixată exactă **2.17.0 este NEVERIFICATĂ** aici. Nu au fost folosite
opțiuni de ocolire TLS sau instalări globale. Inspector nu a fost **rerulat** pentru
această modificare de jurnalizare; dovezile Inspector de mai sus sunt anterioare acesteia.

## Regresie în descoperirea în modul fix

SDK 2.3.0 preîncarcă date sintetice de descoperire pentru `Client(mode="2026-07-28")`;
`session.discover()` și le poate returna fără a trimite o cerere. Exemplul și
testele de protocol apelează acum `send_discover("2026-07-28")`, validează răspunsul brut
ca fiind `DiscoverResult`, îl adoptă și verifică `session.protocol_version`.

Testul nou de regresie pentru punctul de intrare al exemplului a eșuat cu clientul original:
nu a observat nicio cerere de descoperire. Cu clientul corectat, trece prin
rutarea SDK reală. Verificările specifice de protocol, stdio și documentație au dat
**24 au trecut** (la acel moment, cu patru avertismente de la instrumentul auxiliar de jurnalizare al SDK-ului, eliminate între timp):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

Suita completă a fost rerulată cu rezultatul de mai sus. Dovezile Inspector anterioare
rămân independente; Inspector nu a fost rerulat pentru această corectare a clientului Python.

## Neverificat în mod explicit

- **PostgreSQL live/pgvector/RLS:** nu există o bază de date de test configurată și populată.
  `test_live_database.py` este omis explicit fără `TEST_DATABASE_URL`.
  Mock-urile și parserul SQL nu sunt considerate dovezi pentru RLS.
- **Foundry:** nu există un endpoint live, o implementare sau acreditări Azure; ingestia reală,
  autorizarea furnizorului, calitatea similarității, latența și comportamentul cotelor rămân neverificate.
- **VS Code:** nu există interacțiune cu aplicația desktop sau test exact de interoperabilitate cu versiunea gazdă.
- **Containere:** nu există compilare Docker/sau validare a imaginii de bază pentru/platformă.
- **Cloud:** nu există implementare Azure sau test al gateway-ului serverului de autorizare HTTP,/al
  failover-ului PostgreSQL HA/, al recepționării în Application Insights sau al costurilor cloud.
- **Încărcare/backup:** nu există test de performanță la scară de producție sau test live de restaurare/a backupului.

Acestea sunt exerciții externe de acceptanță, cu condiții prealabile clare, nu motive
pentru a menține aplicația MCP executabilă pe un protocol mai vechi. Harta
[lecției/codului sursă](../README.md) face distincția între implementare și activitatea ghidată a
operatorului.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->