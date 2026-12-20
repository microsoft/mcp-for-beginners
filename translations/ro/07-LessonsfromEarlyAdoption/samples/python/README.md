# Rulați scenariile ilustrative

Această aplicație locală testează recuperarea referințelor pentru asistența clienților,
recuperarea cazurilor de instruire medicală și calculele financiare prin intermediul
SDK-ului oficial MCP pentru Python. Toate datele de test sunt fictive. Aplicația nu apelează un model,
nu trimite un tichet, nu accesează un dosar electronic de sănătate (EHR)și nu ia o
decizie financiară și nu folosește servicii externe.

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Acesta este exercițiul local pentru lecția [Lecții din adoptarea timpurie](../../README.md).
Rezervați 10–15 minute pentru a-l rula și a-l examina, fără a include instalarea Python și
descărcarea dependențelor.

Lecția părinte explică stdio, JSON-RPC, schemele și alți termeni MCP.
În Python, un decorator înregistrează o funcție pe server, iar un model Pydantic
descrie și validează date structurate.

## Obiective de învățare

- Rulați clientul și identificați rezultatele celor trei instrumente sintetice.
- Explicați de ce solicitarea recuperată nu impune, prin ea însăși, verificarea de către o persoană.

## Cerințe

- Python 3.10 sau o versiune ulterioară; exemplul folosește versiunea de bază CPython `3.13.17`.
- `mcp==2.3.0`, fixată în `requirements.txt`.
- `pytest==9.2.0` pentru teste, fixată în `requirements-test.txt`.

Versiunile SDK-ului și ale protocolului sunt distincte.

## Instalare și rulare

Deschideți un terminal în rădăcina depozitului, apoi accesați directorul exemplului:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

În PowerShell pe Windows:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

Pe macOS sau Linux, schimbați directorul în `07-LessonsfromEarlyAdoption/samples/python`,
utilizați `python3` pentru a crea mediul, rulați `export PYTHONUNBUFFERED=1`, apoi
înlocuiți `.\.venv\Scripts\python.exe` cu `./.venv/bin/python`.
Nu sunt necesare acreditări. Clientul lansează și închide un proces secundar stdio;
nu lasă în funcțiune un serviciu de rețea care ascultă.

În cazul unei rulări reușite, clientul emite un JSON care conține valorile următoare, printre
alte câmpuri:

| Câmp | Valoare așteptată |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Comanda de testare ar trebui să se încheie cu un număr diferit de zero de teste reușite și fără
erori. Clientul apelează cele trei instrumente, citește resursa și recuperează
solicitarea de verificare într-o singură rulare; nu apelează un model.

Rulați `server.py` direct numai când atașați un client MCP stdio. Așteaptă
mesaje JSON-RPC la intrarea standard (stdin); nu este o aplicație interactivă de terminal. Nu afișați niciodată
mesaje de diagnostic la ieșirea standard (stdout), deoarece acel flux transportă mesajele protocolului.

## Depanare

- **Python nu este găsit:** Instalați Python și redeschideți terminalul; utilizați
  `python --version` (sau `python3 --version` pe macOS/Linux) pentru a verifica.
- **O dependență nu poate fi instalată:** Verificați accesul la rețea și disponibilitatea
  pachetului, apoi rulați din nou comanda de instalare din directorul exemplului. Fișierele
  requirements fixează dependențele directe, dar nu toate pachetele tranzitive.
- **Un modul nu este găsit:** Rulați atât comenzile de instalare, cât și pe cele ale clientului cu
  interpretorul Python din mediul virtual, nu cu cel al sistemului.
- **Serverul pare să aștepte:** Opriți o instanță lansată direct a `server.py` cu
  Ctrl+C și rulați `client.py` în schimb. Serverul așteaptă mesaje de protocol la
  intrarea standard (stdin), nu comenzi tastate.
- **`server/discover` depășește timpul limită:** Confirmați că `PYTHONUNBUFFERED=1` este setată în
  terminal și reîncercați clientul. Nu se știe dacă acest lucru ajută: SDK-ul nu
  transmite variabila respectivă procesului secundar al serverului, iar expirări au avut loc chiar și
  când aceasta era setată. Dacă problema persistă, înregistrați eroarea completă, versiunea Python
  și versiunile pachetelor instalate. Dependențele tranzitive care nu sunt fixate pot diferi
  de la o instalare la alta.
- **Un test eșuează sau rezultatul este diferit:** Verificați versiunile Python și ale SDK-ului
  instalat și consultați eroarea raportată.

## Citiți implementarea

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) înregistrează instrumente, o resursă și o solicitare folosind
`MCPServer` decoratori. Modelele Pydantic generează scheme structurate pentru rezultatele instrumentelor.
Tipurile Python `Literal` limitează intrările pentru asistență și cele medicale la anumite
valori; schemele cu șiruri zecimale limitează intrările financiare. Serverul returnează
erori explicite ale instrumentului pentru intrări nevalide. Adnotările instrumentelor descriu comportamentul,
dar nu acordă și nu impun permisiuni.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) utilizează propriul `sys.executable` al mediului pentru procesul
secundar. În acest SDK, doar modul de client cu versiuni fixate oferă descoperire sintetică,
așadar trimite explicit `server/discover`, validează versiunile returnate
și folosește rezultatul real. Descoperirea memorată în cache nu este acceptată ca dovadă.

[teste/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) acoperă ambele subiecte de asistență,
cazul medical, toate primitivele anunțate, limitele exacte ale pierderilor și rotunjirilor,
argumentele nevalide, resursa lipsă `-32602`, clientul documentat, metadatele brute ale rezultatului modern și versiunea neacceptată
a clientului `-32022`.

## Proveniență și limitări

Înregistrarea urmează sursa oficială de la
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Exemplu de instrument și resursă](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Exemplu de solicitare](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Implementarea clientului](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Implementarea descoperirii și adoptării](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Datele de domeniu și calculele sunt exemple originale în scop didactic, nu sunt copiate din
implementări pentru clienți sau modele clinice/și financiare. A fost testat doar stdio local. Nu au fost testate HTTP, autentificarea, implementarea, rutarea modelelor, conformitatea, serverele externe
și execuția în afara Windows. Compatibilitatea moștenită a SDK-ului
nu este dezactivată și nici acoperită de aceste teste.
Versiunile tranzitive care nu sunt fixate pot diferi de la o instalare la alta.

## Rezumat și pașii următori

Reveniți la [cele trei scenarii](../../README.md#three-illustrative-scenarios)
și comparați descrierile lor cu rezultatul. Exemplul recuperează date sintetice
și o solicitare de verificare; nu impune aprobarea și nu apelează un model. Apoi
încercați verificarea cunoștințelor din lecția părinte.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->