# Conectarea unui model la instrumentele MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Conectați un model la un calculator MCP local printr-un client Python.

## Ce veți învăța

Lăsați modelul să selecteze un instrument și să returneze rezultatul acestuia pentru răspunsul final.

## Cerințe preliminare

Utilizați CPython **3.13.17**, **mcp==2.3.0**, și **openai==3.44.0**.
Aveți nevoie de un furnizor compatibil cu OpenAI și de un model configurat.
Consultați [exemplul de client Python](../../../02-client/solution/python/README.md)
pentru descoperire și stdio (intrare și ieșire standard).

## Configurați și rulați

Din acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Pe macOS sau Linux, utilizați `source .venv/bin/activate` și
`[ -e .env ] || cp .env.example .env`. Pasul de copiere păstrează un fișier existent
`.env` fișier.
Completați `OPENAI_BASE_URL`, `OPENAI_API_KEY`și `OPENAI_MODEL` în `.env`.
Utilizați un endpoint compatibil cu OpenAI, cum ar fi endpointul resursei Azure OpenAI
`https://<resource>.openai.azure.com/openai/v1/`, și numele modelului implementat.
Nu comiteți niciodată `.env` și nu trimiteți acreditările furnizorului către serverul MCP.
Păstrați fișierul privat; solicitările către furnizor pot genera costuri.
Furnizorul primește solicitarea, descrierile instrumentelor și rezultatele instrumentelor. Utilizați
exemple nesensibile și consultați politicile furnizorului privind gestionarea datelor.

```powershell
python client.py
```

Examinați numele și argumentele instrumentului propus, apoi introduceți `y` pentru a aproba
apelul. O respingere sau o intrare non-interactivă duce la refuz în mod implicit, fără a apela
instrumentul. Clientul afișează răspunsul final al modelului la `Add 2 to 20`. Răspunsul
Corect `22`este rezultatul aritmetic

Clientul pornește `server.py` prin stdio, descoperă explicit serverul modern
serverul, prezintă modelului schemele instrumentelor și cere confirmarea înainte de a executa instrumentul MCP selectat
instrumentul și returnează rezultatul acestuia furnizorului pentru un răspuns final.
Numele necunoscute ale instrumentelor și argumentele JSON malformate produc erori explicite.

## Depanarea problemelor

Dacă lipsește o variabilă `OPENAI_` verificați dacă `.env` se află în acest
director și conține endpointul, cheia API și numele modelului implementat. Dacă
furnizorul respinge o solicitare, verificați aceste valori și disponibilitatea
implementării fără a vă divulga cheia.

## Ce învățați și verificați

Modelul selectează instrumentul; clientul MCP îl execută. O schemă de instrument descrie
parametrii săi de intrare. Păstrarea apelului original al instrumentului din partea asistentului și a
`tool_call_id` (identificatorul care leagă un rezultat de apel) în conversația cu furnizorul
permite modelului să utilizeze rezultatul în loc să-l ghicească.

Rulați [testele Python partajate](../../../tests/python/README.md) din
rădăcina depozitului. Mock-ul offline al furnizorului solicită `add(2, 20)` prin intermediul unui
client SDK real și verifică faptul că `22` revine la furnizor.
Executarea live în cloud necesită acreditări de furnizor și un model implementat.

Model-sursă: [clientul SDK oficial](https://py.sdk.modelcontextprotocol.io/client/).

## Verificați-vă înțelegerea

Cine execută instrumentul selectat de model? Clientul MCP apelează serverul MCP,
apoi returnează rezultatul modelului.

## Rezumat

Clientul execută instrumentul selectat de model și îi returnează rezultatul acestuia.

## Ce urmează

Continuați cu [folosind un server în VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->