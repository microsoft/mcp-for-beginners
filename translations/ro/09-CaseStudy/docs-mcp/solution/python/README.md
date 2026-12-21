# Căutare în documentație și planuri de studiu cu MCP

Folosește SDK-ul Python oficial pentru MCP pentru a căuta în documentație și a crea un
plan de studiu săptămână cu săptămână. Ambele scenarii din linia de comandă rulează implicit folosind un server MCP local real
fără acreditări sau acces la rețea după instalare.
Aceiași clienți acceptă și endpointuri Streamable HTTP la distanță.

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Această soluție acceptă [scenariul de documentare](../../README.md), un
exercițiu intermediar estimat la 45–90 de minute, fără a include configurarea. Parcurgeți
introducerea [clientului](../../../../03-GettingStarted/02-client/README.md)
mai întâi. Clientul solicită o căutare; serverul local furnizează un set mic,
de referințe selectate cu grijă. Parcurgerea de mai jos se conectează la serverul local
prin Streamable HTTP folosind `--server`. Fără `--server` (sau cu
`--server demo`), clientul pornește serverul local și comunică prin
intrare și ieșire standard (stdio) în schimb.

## Cerințe preliminare și instalare

Folosiți Python 3.10 sau o versiune ulterioară. Acest exemplu a fost testat cu Python 3.13.17 și
`mcp==2.3.0`. Din acest director:

```shell
python -m venv .venv
```

Activează mediul:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Nu este necesar niciun model Azure OpenAI, nicio acreditare Azure și nicio implementare plătită.

## Porniți serverul offline

Din acest director, porniți demonstrația pe interfața loopback într-un terminal activat:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Lăsați-l să ruleze pe durata exercițiilor și rulați comenzile client de mai jos într-un
al doilea terminal cu mediul activat, în același director. Opriți serverul cu Ctrl+C
după ce terminați. Interfața loopback acceptă conexiuni numai de la mașina dvs.; această demonstrație
nu are autentificare și nu este destinată utilizării în producție.

## Scenariul 1: Căutarea documentației

Rulați o căutare interactivă:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Introduceți `Azure Functions`, `Key Vault`, sau `MCP`; introduceți `exit` sau `quit` pentru a opri.
Pentru o singură interogare reproductibilă:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Serverul `demo_server.py` expune instrumentul `microsoft_docs_search` folosind
`MCPServer`. Caută un set restrâns de referințe selectate și etichetează
fiecare răspuns `OFFLINE DEMO`; nu pretinde că preia conținut Learn în timp real.
Un subiect fără potriviri generează mesajul explicit „Nu există referințe locale care să corespundă”.
Pentru comanda cu o singură interogare, așteptați `MCP 2026-07-28: server discovery verified.`
și un `OFFLINE DEMO` rezultat care conține URL-ul paginii de prezentare generală Azure Functions.

## Scenariul 2: Generați un plan de studiu

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Omiteți argumentele pentru a introduce interactiv subiectul și durata. Durata este
limitată la 1-12 săptămâni pentru a limita solicitările la distanță. Clientul caută
noțiuni fundamentale în săptămâna 1, tutoriale în săptămânile intermediare și o evaluare a proiectului/în
săptămâna finală. Un plan de o săptămână începe cu noțiunile fundamentale.

Rezultatul include câte o secțiune pentru fiecare săptămână și conținutul documentației instrumentului,
inclusiv eventualele URL-uri sursă. Acesta este un plan determinist, bazat pe căutare, **nu**
un răspuns generat de un LLM sau o programă de certificare verificată. Rezultatele se pot suprapune
între săptămâni; demonstrația offline are în mod deliberat doar câteva referințe. Revizuiți
sursele și adaptați exercițiile la obiectivele dvs. de învățare.
Pentru comanda de mai sus, verificați dacă există `# Study plan: Azure Functions` și secțiunile
`## Week 1` până la `## Week 4`. O valoare de zero săptămâni este respinsă înainte de conectare.

## Depanare

- **`No module named mcp`:** Activați mediul virtual și relansați comenzile de
  instalare de mai sus folosind același `python` executabil.
- **Activarea este blocată în PowerShell:** Rulați
  direct ca interpretor al mediului virtual, folosind `-m pip` pentru instalare și pentru ambele comenzi ale serverului
  și ale clientului de mai sus, înlocuind `python` cu `.\.venv\Scripts\python.exe`.
- **Nicio referință locală nu se potrivește:** Încercați `Azure Functions`, `Key Vault`, sau `MCP`.
  Demonstrația offline nu caută subiecte arbitrare.
- **Descoperirea la distanță eșuează:** Verificați adresa URL și revizia acceptată de furnizor.
  Folosiți `--legacy-server` în mod deliberat numai pentru un endpoint mai vechi; aceasta nu
  dovedește compatibilitatea cu protocolul actual.
- **Lipsește instrumentul de căutare:** Confirmați că serverul selectat expune
  `microsoft_docs_search`; nu toate serverele MCP oferă acest instrument.
- **Descoperirea locală prin stdio expiră:** Pe Windows, cu Python 3.13.14 și
  `mcp==2.3.0`, demonstrația implicită a expirat în timpul `server/discover` într-un singur
  mediu. Setarea `$env:PYTHONUNBUFFERED = "1"` în PowerShell a permis
  unor apeluri stdio să reușească în acel mediu, dar nu a eliminat toate
  expirările. Folosiți [serverul HTTP loopback](#start-the-offline-server) în schimb
  dacă un apel eșuează în continuare. Rezultatele pot varia în funcție de alte configurații.

## Servere moderne la distanță

Selectați propriul endpoint modern cu `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Acest [server offline](#start-the-offline-server) de mai sus este un exemplu. Păstrați-l
legat de loopback; nu are autentificare.

Clientul folosește **MCP 2026-07-28** în mod explicit. Transmite `server/discover`,
validează răspunsul serverului `supportedVersions`, adoptă rezultatul respectiv, enumeră instrumentele și
apoi apelează `microsoft_docs_search`. Modul de dată al SDK-ului poate iniția singur descoperirea
la nivel local, așadar parametrul explicit `send_discover` este important când verificați un server.
Nu există un `initialize` handshake modern. SDK-ul furnizează metadate pentru fiecare solicitare
și antete HTTP de rutare, inclusiv `Mcp-Method` și `Mcp-Name` pentru apelurile de instrumente.

O descoperire respinsă se încheie cu un cod de ieșire al procesului diferit de zero. Clientul nu face
niciodată downgrade automat. Nu se presupune că textul este JSON; numai rezultatele structurate
sunt serializate, iar erorile instrumentelor, rezultatele goale și conținutul non-text neacceptat
eșuează explicit, în loc să se transforme într-un plan de studiu reușit.

## Microsoft Learn: Interoperabilitate explicită cu sistemele vechi

La **3 decembrie 2026**, o solicitare SDK reală către
`https://learn.microsoft.com/api/mcp` a returnat
`Method 'server/discover' is not available.` Căutarea live și un plan pe două săptămâni
au reușit doar cu interoperabilitate explicită cu versiunile vechi, negociind **2025-06-18**.
Acest lucru nu dovedește că serviciul extern acceptă MCP 2026-07-28.

Observațiile [de pe fir din 5 decembrie](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
păstrează eroarea modernă de descoperire și o listare separată pentru handshake-ul legacy/catalog
listare. Au observat din nou la data de 2025-06-18, fără să folosească vreun instrument. Aceste capturi datate
completează, fără să înlocuiască, observația din 3 decembrie.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Acestea sunt apeluri de rețea doar în citire. `--legacy-server` afișează revizia negociată efectiv
și necesită un endpoint selectat explicit. Folosiți-l numai atunci când
intenționați să testați un server extern mai vechi, nu să certificați compatibilitatea modernă.
Când furnizorul face upgrade, eliminați opțiunea și rulați din nou verificarea strictă de descoperire.
Nu este necesară nicio cheie API sau niciun cont Azure pentru aceste interogări Learn.

## Validare offline reproductibilă

Din directorul rădăcină al depozitului, după instalarea dependențelor necesare pentru acest exemplu:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Testele pornesc efectiv `MCPServer` instanțe, folosesc pachetul instalat `Client`, și
Testele HTTP inspectează cererile trimise efectiv
prin loopback: descoperirea, listarea instrumentelor/apelarea, metadatele versiunii,
`Mcp-Method`, `Mcp-Name`, și absența unei negocieri de inițializare sau a unei sesiuni cu
antet. De asemenea, testează subprocesele CLI, valoarea implicită stdio, conținutul săptămânal
limitele de intrare și propagarea erorilor. Nu contactează servicii cloud.

Testele offline nu demonstrează că VS Code, furnizorii autentificați sau
implementările cloud ale terților acceptă revizia țintă.

## Scenariul 3: Documentație în editor

Pentru configurarea nativă a Copilot, consultați `mcpServers` exemplul din
[tutorialul interactiv din editor](../scenario3/README.md). Fișierul de configurare aferent
[fișierul de configurare](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) utilizează formatul `servers`
gestionat de editor doar pentru compatibilitatea cu harness-urile Local existente; nu îl utilizați ca format nativ pentru
rădăcina spațiului de lucru `.mcp.json`. VS Code gestionează propria compatibilitate cu protocolul, așadar
configurația singură nu confirmă compatibilitatea cu revizia țintă.

## Surse

- [SDK-ul oficial Python la v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Implementarea clientului](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Implementarea descoperirii sesiunilor](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [Versionarea MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Serverul MCP Microsoft Learn](https://github.com/MicrosoftDocs/mcp)

## Ce urmează

Reveniți la [studiul de caz](../../README.md#check-your-understanding) pentru a compara
căutările locale și la distanță sau încercați opționala [ramură VS Code](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->