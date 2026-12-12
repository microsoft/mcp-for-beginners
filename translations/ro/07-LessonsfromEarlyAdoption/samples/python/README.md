# Rulați scenariile ilustrative

Această aplicație locală testează regăsirea referințelor pentru asistența clienților,
regăsirea cazurilor de instruire medicală și calculele financiare prin
SDK-ul oficial MCP pentru Python. Toate datele de test sunt inventate. Aplicația nu apelează un model,
trimite un tichet, accesează un dosar medical electronic (EHR), ia o decizie financiară
sau folosește un serviciu extern.

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Acesta este exercițiul local pentru [Lecții din adoptarea timpurie](../../README.md).
Rezervați 10–15 minute pentru a-l rula și a-l examina, fără a include instalarea Python și
descărcarea dependențelor.

Lecția părinte explică stdio, JSON-RPC, schemele și alți termeni MCP.
În Python, un decorator înregistrează o funcție pe server, iar un model Pydantic
descrie și validează date structurate.

## Obiective de învățare

- Rulați clientul și identificați rezultatele celor trei instrumente sintetice.
- Explicați de ce promptul regăsit nu impune, prin el însuși, o verificare umană.

## Cerințe

- Python 3.10 sau o versiune ulterioară; baza exemplului este CPython `3.13.17`.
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

Pe macOS sau Linux, accesați `07-LessonsfromEarlyAdoption/samples/python`,
folosiți `python3` pentru a crea mediul, rulați `export PYTHONUNBUFFERED=1`, apoi
înlocuiți `.\.venv\Scripts\python.exe` cu `./.venv/bin/python`.
Nu sunt necesare acreditări. Clientul lansează și închide un
subproces stdio; nu lasă în funcțiune un serviciu de rețea care ascultă conexiuni.

La o rulare reușită, clientul emite un JSON care conține următoarele valori, printre
alte câmpuri:

| Câmp | Valoare așteptată |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Comanda de testare ar trebui să se încheie cu un număr nenul de teste trecute și fără
eșecuri. Clientul apelează cele trei instrumente, citește resursa și regăsește
promptul de verificare într-o singură rulare; nu apelează un model.

Rulați `server.py` direct numai atunci când conectați un client MCP stdio. Așteaptă
mesaje JSON-RPC la stdin; nu este o aplicație de terminal interactivă. Nu afișați niciodată
mesaje de diagnostic la stdout, deoarece acel flux transportă mesajele protocolului.

## Depanare

- **Python nu este găsit:** Instalați Python și redeschideți terminalul; folosiți
  `python --version` (sau `python3 --version` pe macOS/Linux) pentru a verifica.
- **Nu se poate instala o dependență:** Verificați accesul la rețea și disponibilitatea
  pachetului, apoi rulați din nou comanda de instalare în directorul exemplului. Fișierele
  de cerințe fixează dependențele directe, dar nu toate dependențele tranzitive.
- **Un modul nu este găsit:** Rulați atât comenzile de instalare, cât și pe cele ale clientului cu
  Python-ul din mediul virtual, nu cu interpretorul sistemului.
- **Se pare că serverul așteaptă:** Opriți procesul lansat direct `server.py` cu
  Ctrl+C și rulați `client.py` în schimb. Serverul așteaptă mesaje de protocol la
  stdin, nu comenzi introduse de la tastatură.
- **`server/discover` expiră:** Confirmați că `PYTHONUNBUFFERED=1` este setată în
  terminal și reîncercați clientul. Nu se știe dacă acest lucru ajută: SDK-ul nu
  transmite acea variabilă subprocesului serverului, iar expirări au avut loc chiar și
  când aceasta era setată. Dacă problema persistă, notați eroarea completă, versiunea Python
  și versiunile pachetelor instalate. Dependențele tranzitive fără versiuni fixate pot diferi
  de la o instalare la alta.
- **Un test eșuează sau rezultatul diferă:** Verificați versiunile Python și ale SDK-ului
  instalat și citiți eroarea raportată.

## Consultați implementarea

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) înregistrează instrumente, o resursă și un prompt folosind
`MCPServer` decoratoare. Modelele Pydantic generează scheme structurate pentru rezultatele instrumentelor.
Tipurile `Literal` Python limitează datele de intrare pentru asistență și domeniul medical la anumite
valori; schemele cu șiruri zecimale limitează datele de intrare financiare. Serverul returnează
erori explicite ale instrumentelor pentru date de intrare nevalide. Adnotările instrumentelor descriu comportamentul,
dar nu acordă și nu impun permisiuni.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) folosește propriul mediu `sys.executable` pentru
subproces. În acest SDK, doar modul client fixat furnizează descoperirea sintetică,
așadar trimite explicit `server/discover`, validează versiunile returnate
și folosește rezultatul real. Nicio informație de descoperire memorată în cache nu este acceptată drept dovadă.

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) acoperă ambele subiecte de asistență,
cazul medical, toate primitivele anunțate, limitele exacte de pierdere și rotunjire,
argumentele nevalide, resursa lipsă `-32602`, clientul documentat
, metadatele brute ale rezultatelor moderne și versiunile nesuportate. `-32022`.

## Proveniență și limitări

Înregistrarea urmează sursa oficială de la
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Exemplu de instrument și resursă](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Exemplu de prompt](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Implementarea clientului](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Implementarea descoperirii și adoptării](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Datele de domeniu și exemplele de calcul sunt originale și au scop didactic; nu sunt copiate din
implementări pentru clienți sau modele clinice ori/financiare. A fost testată doar comunicarea locală prin stdio. HTTP, autentificarea, implementarea, rutarea modelelor, conformitatea, serverele externe
și execuția în afara Windows nu au fost testate. Compatibilitatea veche a SDK-ului
nu este dezactivată și nu este acoperită de aceste teste.
compatibilitatea nu este dezactivată și nu este acoperită de aceste teste.

## Rezumat și pașii următori

Reveniți la cele [trei scenarii](../../README.md#three-illustrative-scenarios)
și comparați descrierile lor cu rezultatul. Exemplul regăsește date sintetice
și un prompt de verificare; nu impune aprobarea și nu apelează un model. Apoi
încercați verificarea cunoștințelor din lecția părinte.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->