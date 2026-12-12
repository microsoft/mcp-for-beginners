# Căutare în documentație și planuri de studiu cu MCP

Utilizează SDK-ul oficial MCP pentru Python pentru a căuta documentația și a construi un
plan de studiu săptămână de săptămână. Ambele scenarii din linia de comandă rulează implicit cu un server
MCP local real, fără acreditări sau acces la rețea după instalare.
Aceiași clienți acceptă endpointuri HTTP Streamable la distanță.

Această lecție vizează [Specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Această soluție este destinată [cazului de documentare](../../README.md), un
exercițiu de nivel intermediar estimat la 45–90 de minute, fără a include configurarea. Parcurgeți
această [introducere pentru client](../../../../03-GettingStarted/02-client/README.md)
mai întâi. Clientul solicită o căutare; serverul local furnizează un set mic de
referințe atent selectate. Ghidul de mai jos se conectează la serverul local
prin Streamable HTTP, folosind `--server`. `--server` (sau cu
`--server demo`), clientul pornește serverul local și comunică prin
intrarea și ieșirea standard (stdio) în schimb.

## Cerințe preliminare și instalare

Folosiți Python 3.10 sau o versiune ulterioară. Acest exemplu a fost testat cu Python 3.13.17 și
`mcp==2.3.0`. Din acest director:

```shell
python -m venv .venv
```

Activați mediul:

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

Din acest director, porniți demonstrația pe loopback într-un terminal cu mediul activat:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Lăsați-l să ruleze pe durata exercițiilor și executați comenzile client de mai jos într-un
al doilea terminal activat în același director. Opriți serverul apăsând Ctrl+C
după ce ați terminat. Loopback acceptă conexiuni numai de la mașina dvs.; această demonstrație
nu are autentificare și nu este o implementare pentru producție.

## Scenariul 1: Căutarea documentației

Rulați o căutare interactivă:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Introduceți `Azure Functions`, `Key Vault`, sau `MCP`; introduceți `exit` sau `quit` pentru a opri.
Pentru o interogare unică reproductibilă:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Serverul `demo_server.py` oferă instrumentul `microsoft_docs_search` folosind
`MCPServer`. Caută un set restrâns de referințe selectate și etichetează
fiecare răspuns `OFFLINE DEMO`; nu pretinde că recuperează conținut Learn în timp real.
Un subiect fără potriviri produce mesajul explicit „Nu există referințe locale care să corespundă”.
Pentru comanda cu o singură interogare, așteptați `MCP 2026-07-28: server discovery verified.`
și un `OFFLINE DEMO` rezultat care conține adresa URL a prezentării generale Azure Functions.

## Scenariul 2: Generați un plan de studiu

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Omiteți argumentele pentru a introduce interactiv subiectul și durata. Durata este
limitată la 1-12 săptămâni pentru a restricționa solicitările la distanță. Clientul caută
noțiuni fundamentale în săptămâna 1, tutoriale în săptămânile intermediare și o evaluare a proiectului/în
ultima săptămână. Un plan de o săptămână începe cu noțiuni fundamentale.

Rezultatul include câte o secțiune pentru fiecare săptămână și conținutul documentației instrumentului,
inclusiv orice URL-uri sursă. Acesta este un plan determinist, bazat pe căutare, **nu**
un răspuns generat de un LLM sau o programă de certificare verificată. Rezultatele se pot suprapune
de la o săptămână la alta; demonstrația offline are în mod intenționat doar câteva referințe. Consultați
sursele și adaptați exercițiile la obiectivele dvs. de învățare.
Pentru comanda de mai sus, verificați dacă există `# Study plan: Azure Functions` și secțiuni
`## Week 1` până la `## Week 4`. O valoare de zero săptămâni este respinsă înainte de conectare.

## Depanare

- **`No module named mcp`:** Activați mediul virtual și rulați din nou
  comenzile de instalare de mai sus folosind același `python` executabil.
- **Activarea este blocată în PowerShell:** Rulați
  direct interpretorul mediului virtual cu `-m pip` pentru instalare și pentru ambele comenzi ale serverului
  și ale clientului de mai sus, înlocuind `python` cu `.\.venv\Scripts\python.exe`.
- **Nu există referințe locale potrivite:** Încercați `Azure Functions`, `Key Vault`sau `MCP`.
  Demonstrația offline nu caută subiecte arbitrare.
- **Descoperirea la distanță eșuează:** Verificați URL-ul și revizia acceptată de furnizor.
  Folosiți `--legacy-server` în mod deliberat doar pentru un endpoint mai vechi; acest lucru nu
  dovedește compatibilitatea cu protocolul actual.
- **Instrumentul de căutare lipsește:** Confirmați că serverul selectat expune
  `microsoft_docs_search`; nu toate serverele MCP oferă acest instrument.
- **Descoperirea locală prin stdio expiră:** Pe Windows cu Python 3.13.14 și
  `mcp==2.3.0`demonstrația implicită a expirat în timpul `server/discover` într-un
  mediu. Setarea `$env:PYTHONUNBUFFERED = "1"` în PowerShell a permis
  unor apeluri stdio să reușească în acel mediu, dar nu a eliminat toate
  expirările. Folosiți [serverul HTTP de buclă locală](#start-the-offline-server) în schimb
  dacă un apel tot eșuează. Rezultatele pot diferi în alte configurații.

## Servere la distanță moderne

Selectați propriul endpoint modern cu `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Serverul [offline](#start-the-offline-server) de mai sus este un exemplu. Păstrați-l
conectat la interfața loopback; nu are autentificare.

Clientul utilizează **MCP 2026-07-28** în mod explicit. Transmite `server/discover`,
validează `supportedVersions`serverului, adoptă acel rezultat, enumeră instrumentele și
apoi apelează `microsoft_docs_search`. Doar modul de dată al SDK-ului poate iniția descoperirea
local, așadar, antetul explicit `send_discover` este important la verificarea unui server.
Nu există un modern `initialize` handshake. SDK-ul furnizează metadate pentru fiecare solicitare
și antete de rutare HTTP, inclusiv `Mcp-Method` și `Mcp-Name` pentru apelurile de instrumente.

O descoperire respinsă eșuează cu un cod de ieșire nenul al procesului. Clientul nu
face automat downgrade. Conținutul text nu este considerat implicit JSON; rezultatele exclusiv structurate
sunt serializate, iar erorile instrumentelor, rezultatele goale și conținutul non-text nesuportat
eșuează în mod explicit în loc să devină un plan de studiu reușit.

## Microsoft Learn: Interoperabilitate explicită cu sisteme legacy

La **3 decembrie 2026**, o solicitare SDK reală către
`https://learn.microsoft.com/api/mcp` a returnat
`Method 'server/discover' is not available.` căutare live și un plan pe două săptămâni
a reușit doar cu interoperabilitate legacy explicită, negociind **2025-06-18**.
Acest lucru nu dovedește că serviciul extern acceptă MCP 2026-07-28.

Aceste [observații de pe fir din 5 decembrie](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
păstrează eroarea modernă de detectare și un handshake legacy separat/catalog
listare. Au observat din nou 2025-06-18, fără să apeleze la vreun instrument. Aceste observații datate
capturi completează, fără să înlocuiască, observația din 3 decembrie.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Acestea sunt apeluri de rețea doar pentru citire. `--legacy-server` afișează revizia negociată efectiv
la stderr și necesită un endpoint selectat explicit. Folosiți-l numai atunci când
intenționați să testați un server extern mai vechi, nu să certificați compatibilitatea modernă.
Când furnizorul face upgrade, eliminați indicatorul și reluați verificarea strictă a descoperirii.
Pentru aceste interogări Learn nu este necesară nicio cheie API sau niciun cont Azure.

## Validare offline reproductibilă

Din rădăcina depozitului, după instalarea dependențelor necesare pentru acest exemplu:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Testele pornesc `MCPServer` instanțe reale, folosesc versiunea instalată `Client`, și
Testele HTTP inspectează cererile efectiv
trimise prin loopback: descoperirea, listarea instrumentelor/apelarea, metadatele versiunii,
`Mcp-Method`, `Mcp-Name`și absența unui handshake de inițializare sau a unui antet de sesiune
antet. De asemenea, testează subprocesele CLI, valoarea implicită stdio, săptămânal
conținutul, limitele de intrare și propagarea erorilor. Nu contactează servicii cloud.

Testele offline nu demonstrează că VS Code, furnizorii autentificați sau
implementările cloud ale terților acceptă revizia țintă.

## Scenariul 3: Documentație în editor

Pentru configurarea nativă a Copilot, consultați `mcpServers` exemplul din
[turul ghidat în editor](../scenario3/README.md). Fișierul
[de configurare](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) utilizează `servers`
formatul gestionat de editor, doar pentru compatibilitatea cu harness-ul Local existent; nu-l utilizați ca format nativ de
rădăcină a spațiului de lucru `.mcp.json`.
configurația singură nu confirmă suportul pentru revizia țintă.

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