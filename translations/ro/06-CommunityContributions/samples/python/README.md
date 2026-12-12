# Exemplu de contribuție locală cu CSV

Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Timp estimat:** 45–90 de minute, fără configurare și
descărcarea dependențelor.

Acest server creat pentru curriculum folosește SDK-ul oficial Python pentru a demonstra
o contribuție utilă fără bază de date, model, cheie API sau serviciu de rețea.
Folosește `mcp==2.3.0` și CPython `3.13.17`.
este 3.10; celelalte medii de execuție nu au fost validate complet pentru acest exemplu.

## Ce vei face

Rulează un client care pornește un server local, îi descoperă instrumentul și îi cere să
rezume, filtreze și convertească CSV (valori separate prin virgulă) text. Apoi modifică
filtrul clientului și prezice rezultatul. Vei avea nevoie de cunoștințe de bază despre Python, JSON,
terminal și apeluri de instrumente MCP, dobândite în
[lecția comunității](../../README.md).

Vei avea nevoie de o copie locală a acestui depozit, CPython `3.13.17`, un terminal,
și acces la rețea pentru a instala pachetele cu versiunile fixate. Nu este necesar
niciun cont sau nicio cheie API. Folosește date sintetice: nu introduce date CSV personale sau confidențiale în
codul exemplului, probleme publice sau jurnale.

## Configurează și rulează

Din rădăcina depozitului, accesează directorul exemplului și creează un mediu
Python izolat. Instalarea pachetelor necesită acces la rețea; rularea
exemplului nu.

În Windows PowerShell, cu versiunea selectată de CPython în `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

Pe macOS sau Linux:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Verifică versiunea afișată înainte de a continua. Testele și clientul au rulat pe
Linux cu CPython `3.13.17`. Pașii exacți pentru crearea unui mediu virtual nou și
CPython `3.13.17` pe macOS și Windows sunt **NEVERIFICATE** deoarece nu au fost
rulate. Pe Windows cu CPython `3.13.14`, au apărut intermitent expirări ale timpului de așteptare la descoperire și
închidere; acestea nu indică neapărat o greșeală de configurare.
Pentru utilizarea doar la execuție, instalează `requirements.txt` în schimb; comanda de testare
necesită `requirements-test.txt`.

Clientul lansează `csv_server.py` folosind același interpretor, trimite un
`server/discover`real, verifică și adoptă rezultatul, enumeră instrumentul și apelează toate
cele trei operații. Fixează revizia modernă; nu revine la o procedură veche de
inițializare. Erorile sunt propagate, nu afișate
ca rezultate reușite. Serverul scrie mesajele protocolului doar la stdout;
diagnosticările SDK-ului sunt trimise la stderr.

Ieșirea JSON include `protocol: "2026-07-28"`, un instrument numit
`csv_processor`, un rezumat cu `rowCount: 2`, un filtru care returnează Grace în
New York și două înregistrări convertite. `supported_versions` reprezintă lista efectivă
anunțată de server, nu o presupunere codificată în mod fix că acesta acceptă
doar o singură revizie.

## Încearcă un filtru diferit

1. Deschide `client.py` într-un editor de text. Găsește `filter_value="York"` și schimbă
   `York` în `London`. Salvează fișierul.
2. Din directorul exemplului, rulează din nou clientul folosind același interpretor:
   `.\.venv\Scripts\python.exe client.py` în PowerShell sau
   `.venv/bin/python client.py` pe macOS/și Linux.
3. În `results.filter`, așteaptă-te ca `filteredRowCount` să fie `1` și ca `data` să
   conțină Ada în Londra în loc de Grace în New York. Rezumatul și
   conversia vor conține în continuare ambele înregistrări.
4. Schimbă `London` înapoi la `York` și salvează. Rulează din nou clientul și testele pentru a
   restabili și verifica exemplul inițial.

De ce s-a potrivit filtrul cu Londra? Acesta verifică dacă valoarea filtrului apare
ca subșir literal care ține cont de majuscule și minuscule în câmpul `city` .

## Depanare

- **Versiunea Python diferă sau comanda nu este găsită:** instalează CPython
  `3.13.17` și asigură-te că interpretorul cu versiunea corespunzătoare se află în calea de căutare a terminalului.
  Recreează mediul virtual folosind acel interpretor.
- **Instalarea pachetelor eșuează:** verifică accesul la rețea și reia instalarea
  comenzii din acest director. Cerințele pentru teste instalează și SDK-ul.
- **`No module named mcp` sau `pytest`:** folosește Python-ul din mediul virtual
  indicat mai sus și instalează `requirements-test.txt` în acel mediu.
- **`server/discover` expiră:** confirmă că mediul virtual folosește
  versiunea Python și dependențele documentate, apoi încearcă din nou. Clientul așteaptă
  zece secunde pentru un răspuns; pornirea lentă a serverului poate depăși această limită.
- **Apare o eroare privind antetele CSV sau numărul de câmpuri:** furnizează antete unice și nevide
  și același număr de câmpuri în fiecare rând. Consultă limitele de mai jos.
- **Clientul sau testele eșuează după experimentul cu filtrul:** restabilește `York` în
  `client.py`; testul clientului documentat se așteaptă la exemplul inițial.

## Contractul instrumentului

Toate apelurile necesită `csv_data` (text CSV) și `operation`.

| Operație | Argumente suplimentare | Rezultat structurat |
| --- | --- | --- |
| `summary` | Niciunul | Coloane, numărători, primele cinci rânduri eșantion |
| `filter` | `filter_column`, `filter_value` | Numărători și înregistrări care corespund |
| `convert` | Niciunul | `columns`, `rowCount`, toate rândurile din `data` |

Câmpurile rezumatului sunt `columns`, `columnCount`, `rowCount`și `sampleRows`.
Câmpurile filtrului sunt `originalRowCount`, `filteredRowCount`și `data`.

Filtrarea este o potrivire de **subșir literal** care ține cont de majuscule și minuscule, nu o expresie
regulată. O valoare de filtru goală corespunde tuturor rândurilor. Argumentele de filtrare pentru
o altă operație sunt erori. Conversia păstrează valorile ca șiruri,
inclusiv identificatori precum `"001"`. Un CSV care conține doar un rând de antet este valid și returnează
zero rânduri de date.

Serverul acceptă cel mult 16.384 de octeți UTF-8, 100 de rânduri de date și 32 de coloane.
Antetele trebuie să fie nevide și unice, iar fiecare înregistrare trebuie să aibă același număr de câmpuri ca antetul
. Sunt acceptate virgulele și liniile noi între ghilimele. Înregistrările goale, fără câmpuri,
sunt respinse ca nepotriviri de lățime. Intrările lipsă, operațiile neacceptate,
CSV-ul malformat și depășirea limitelor generează rezultate vizibile de eroare ale instrumentului.

Serverul nu acceptă URL-uri, nu deschide fișiere, nu evaluează formule și nu deduce
tipuri de date numerice. Conversia returnează înregistrări compatibile cu JSON; nu
exportă o foaie de calcul. Acestea sunt limite la nivel de aplicație, nu limite de dimensiune a mesajelor sau de rată la nivel de transport. O gazdă ar trebui totuși să limiteze
mesajele primite, concurența și resursele totale ale procesului. Acest exercițiu local nu
demonstrează implementarea HTTP la distanță, autentificarea, publicarea în registru
sau integrarea cu interfața gazdei.
și

## Teste

`python -m pytest -q` testează SDK-ul oficial instalat folosind subprocese reale
prin stdio, nu un transport simulat. Acoperă descoperirea, schema de intrare generată,
toate cele trei operații, filtrarea literală, câmpurile între ghilimele, valorile
șir păstrate, rezultatele goale, intrarea malformată, limitele exacte și încălcările limitelor
și clientul documentat. Un test raw-wire verifică metadatele moderne,
anvelopele complete ale rezultatelor și respingerea versiunilor neacceptate
fără a trimite `initialize`.

Nu există un pas de compilare/sau de construire pentru aceste fișiere sursă Python. Instalarea,
importurile, testele și rularea clientului de la un capăt la altul sunt verificările executabile relevante; aceasta nu este o compilare
a unei distribuții împachetate.

## Referințe

Comportamentul CSV este cod al curriculumului, nu o bibliotecă standard MCP încorporată.
Pentru a explora API-urile SDK folosite aici, consultă:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, scheme derivate din tipuri și numele oficial al pachetului.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  înregistrarea instrumentelor și servirea prin stdio.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` pentru erori vizibile ale aplicației.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  modul clientului cu versiune fixată și descoperirea tipizată/listare/rezultate de apel.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` și `adopt`.

Referință de protocol:
[Versionarea MCP și compatibilitatea](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Idei principale

Clientul descoperă un instrument local și îl apelează cu text CSV. Serverul
returnează rezultate structurate, păstrează șirurile și respinge intrările invalide.

## Ce urmează

Revino la [lecția comunității](../../README.md), sau continuă cu
[Lecții din adoptarea timpurie](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->