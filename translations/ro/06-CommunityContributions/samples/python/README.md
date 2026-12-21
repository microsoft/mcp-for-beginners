# Exemplu de contribuție CSV locală

Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Durată estimată:** 45–90 de minute, fără configurare și
descărcarea dependențelor.

Acest server creat pentru curriculum folosește SDK-ul oficial Python pentru a demonstra
o contribuție utilă fără bază de date, model, cheie API sau serviciu de rețea.
Folosește `mcp==2.3.0` și CPython `3.13.17`. Versiunea minimă de Python a SDK-ului
este 3.10; celelalte medii de execuție nu au fost validate pe deplin pentru acest exemplu.

## Ce vei face

Vei rula un client care pornește un server local, îi descoperă instrumentul și îi cere să
rezume, filtreze și convertească CSV (valori separate prin virgule) text. Apoi vei modifica filtrul clientului și vei anticipa rezultatul. Vei avea nevoie de cunoștințe de bază despre Python, JSON,
terminal și apelarea instrumentelor MCP, prezentate în
lecția comunității
[lecția comunității](../../README.md).

Vei avea nevoie de o copie locală a acestui depozit, de CPython `3.13.17`, de un terminal
și de acces la rețea pentru a instala pachetele fixate la anumite versiuni. Nu ai nevoie de cont sau de cheie API. Nu
introduce date CSV personale sau confidențiale în
codul exemplului, problemele publice sau jurnale.

## Configurare și rulare

Din rădăcina depozitului, intră în directorul exemplului și creează un mediu Python izolat. Instalarea pachetelor necesită acces la rețea; rularea
exemplului nu necesită.
Pe Windows PowerShell, cu versiunea CPython selectată, rulează

Pe Windows PowerShell, cu versiunea CPython selectată, rulează `PATH`:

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

Verifică rezultatul versiunii înainte de a continua. Testele și clientul au fost rulate pe
Linux cu CPython `3.13.17`. Pașii exacți pentru crearea unui mediu virtual nou și
CPython `3.13.17` pe macOS și Windows sunt **NEVERIFICAȚI** deoarece nu au fost
rulați. Pe Windows cu CPython `3.13.14`, au apărut intermitent expirări de timp la descoperire și
închidere; acestea nu indică neapărat o eroare de configurare.
Pentru utilizare exclusiv în timpul execuției, instalează `requirements.txt` în schimb; comanda de testare
necesită `requirements-test.txt`.

Clientul pornește `csv_server.py` cu același interpretor, trimite solicitări reale
`server/discover`, verifică și preia rezultatul, enumeră instrumentul și apelează toate
cele trei operații. Fixează o revizie modernă; nu revine la o negociere de inițializare veche. Erorile sunt propagate, nu afișate
ca și cum rezultatele ar fi valide. Serverul scrie mesajele de protocol doar în stdout;
diagnosticele SDK-ului sunt trimise la stderr.
diagnosticele SDK-ului sunt trimise la stderr.

Rezultatul JSON include `protocol: "2026-07-28"`, un instrument numit
`csv_processor`, un rezumat cu `rowCount: 2`, un filtru care returnează Grace în
New York și două înregistrări convertite. `supported_versions` este lista reală
anunțată de server, nu o presupunere codificată în program că acceptă
o singură revizie.

## Încearcă un alt filtru

1. Deschide `client.py` într-un editor de text. Găsește `filter_value="York"` și modifică
   `York` în `London`. Salvează fișierul.
2. Din directorul exemplului, rulează din nou clientul cu același interpretor:
   `.\.venv\Scripts\python.exe client.py` în PowerShell sau
   `.venv/bin/python client.py` pe macOS/și Linux.
3. În `results.filter`, așteaptă-te ca `filteredRowCount` să fie `1` și `data` să
   conțină Ada în Londra în loc de Grace în New York. Rezumatul și
   conversia vor conține în continuare ambele înregistrări.
4. Modifică `London` înapoi la `York` și salvează. Rulează din nou clientul și testele pentru a
   restabili și verifica exemplul inițial.

De ce s-a potrivit filtrul cu Londra? Verifică dacă valoarea filtrului apare
ca subșir literal, cu diferențiere între majuscule și minuscule, în câmpul `city` .

## Depanare

- **Versiunea Python este diferită sau comanda nu este găsită:** instalează CPython
  `3.13.17` și asigură-te că interpretorul cu versiune specificată este în calea terminalului.
  Creează din nou mediul virtual cu acel interpretor.
- **Instalarea pachetelor eșuează:** verifică accesul la rețea și rulează din nou comanda de instalare
  din acest director. Cerințele pentru teste instalează și SDK-ul.
- **`No module named mcp` sau `pytest`:** folosește Python-ul din mediul virtual
  indicat mai sus și instalează `requirements-test.txt` în acel mediu.
- **`server/discover` expiră:** confirmă că mediul virtual folosește versiunea Python și dependențele
  documentate, apoi încearcă din nou. Clientul așteaptă
  zece secunde pentru un răspuns; pornirea lentă a serverului poate depăși această limită.
- **Eroare legată de antetele CSV sau de lățimea rândurilor:** folosește antete unice și nevide
  și același număr de câmpuri în fiecare rând. Vezi limitele de mai jos.
- **Clientul sau testele eșuează după experimentul cu filtrul:** restabilește `York` în
  `client.py`; testul clientului documentat așteaptă exemplul inițial.

## Contractul instrumentului

Toate apelurile necesită `csv_data` (text CSV) și `operation`.

| Operație | Argumente suplimentare | Rezultat structurat |
| --- | --- | --- |
| `summary` | Niciunul | Coloane, numărători, primele cinci rânduri de eșantion |
| `filter` | `filter_column`, `filter_value` | Numărători și înregistrări care corespund |
| `convert` | Niciunul | `columns`, `rowCount`, toate rândurile din `data` |

Câmpurile rezumatului sunt `columns`, `columnCount`, `rowCount`, iar `sampleRows`.
Câmpurile filtrului sunt `originalRowCount`, `filteredRowCount`, iar `data`.

Filtrarea verifică potrivirea cu un **subșir literal** , cu diferențiere între majuscule și minuscule, nu o expresie regulată. O valoare de filtru goală corespunde tuturor rândurilor. Argumentele de filtrare pentru
o altă operație generează erori. Conversia păstrează valorile ca șiruri, inclusiv identificatori precum
. Un CSV care conține doar antetul este valid și returnează
niciun rând de date. `"001"`niciun rând de date.
niciun rând de date.

Serverul acceptă cel mult 16.384 de octeți UTF-8, 100 de rânduri de date și 32 de coloane.
Antetele trebuie să fie nevide și unice, iar fiecare înregistrare trebuie să aibă aceeași lățime ca antetul.
Virgulele și liniile noi între ghilimele sunt acceptate. Înregistrările goale, fără câmpuri, sunt
respinse ca nepotriviri de lățime. Intrările lipsă, operațiile nesuportate,
CSV-ul malformat și depășirea limitelor generează rezultate de eroare vizibile pentru instrument.

Serverul nu acceptă URL-uri, nu deschide fișiere, nu evaluează formule și nu deduce
tipuri de date numerice. Conversia returnează înregistrări compatibile cu JSON; nu
exportă o foaie de calcul. Acestea sunt limite la nivelul aplicației, nu limite la nivelul transportului
pentru dimensiunea mesajelor sau frecvența solicitărilor. O gazdă ar trebui totuși să limiteze mesajele primite,
concurența și resursele totale ale procesului. Acest exercițiu local nu
demonstrează implementarea HTTP la distanță, autentificarea, publicarea în registru
sau integrarea cu interfața gazdei.

## Teste

`python -m pytest -q` testează SDK-ul oficial instalat folosind procese secundare reale și
stdio, nu un transport simulat. Acoperă descoperirea, schema de intrare generată,
toate cele trei operații, filtrarea literală, câmpurile între ghilimele, valorile
șir păstrate, rezultatele goale, intrările malformate, limitele exacte și încălcările acestora,
precum și clientul documentat. Un test brut al protocolului verifică metadatele moderne,
plicurile complete ale rezultatelor și respingerea versiunilor nesuportate,
fără a trimite `initialize`.

Nu există niciun pas de compilare/sau de construire pentru aceste fișiere sursă Python. Instalarea,
importurile, testele și rularea clientului de la un capăt la altul sunt verificările executabile relevante;
aceasta nu este o construire a unei distribuții împachetate.

## Referințe

Comportamentul CSV este cod al curriculumului, nu o bibliotecă standard MCP încorporată.
Pentru a explora API-urile SDK folosite aici, consultă:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, schemele derivate din tipuri și numele oficial al pachetului.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  înregistrarea instrumentelor și servirea prin stdio.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` pentru erori vizibile la nivelul aplicației.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  modul client fixat la o anumită versiune și descoperirea tipizată/listarea/rezultatelor apelurilor.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` și `adopt`.

Referință de protocol:
[versiuni MCP și compatibilitate](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Idei esențiale

Clientul descoperă un instrument local și îl apelează cu text CSV. Serverul
returnează rezultate structurate, păstrează șirurile și respinge intrările nevalide.

## Ce urmează

Revino la [lecția comunității](../../README.md), sau continuă la
[Lecții din adoptarea timpurie](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->