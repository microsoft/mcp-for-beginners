# Conectarea unui model la instrumentele MCP

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Conectați un model la un calculator MCP local printr-un client Python.

## Ce veți învăța

Lăsați modelul să selecteze un instrument și să returneze rezultatul pentru răspunsul final.

## Cerințe preliminare

Folosiți CPython **3.13.17**, **mcp==2.3.0**, și **openai==3.44.0**.
Aveți nevoie de un furnizor compatibil cu OpenAI și de un model configurat.
Consultați [exemplul de client Python](../../../02-client/solution/python/README.md)
pentru descoperire și stdio (intrare și ieșire standard).

## Configurare și rulare

Din acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Pe macOS sau Linux, folosiți `source .venv/bin/activate` și
`[ -e .env ] || cp .env.example .env`. Pasul de copiere păstrează un fișier
`.env` existent.
Completați `OPENAI_BASE_URL`, `OPENAI_API_KEY`și `OPENAI_MODEL` în `.env`.
Utilizați un endpoint compatibil cu OpenAI, cum ar fi cel al resursei Azure OpenAI
`https://<resource>.openai.azure.com/openai/v1/`, și numele modelului implementat.
Nu trimiteți niciodată în commit `.env` și nu trimiteți datele de autentificare ale furnizorului către serverul MCP.
Păstrați fișierul privat; solicitările către furnizor pot genera costuri.
Furnizorul primește promptul, descrierile instrumentelor și rezultatele acestora. Folosiți
exemple fără date sensibile și consultați politicile furnizorului privind gestionarea datelor.

```powershell
python client.py
```

Examinați numele și argumentele instrumentului propus, apoi introduceți `y` pentru a aproba
apelul. O respingere sau o intrare non-interactivă eșuează în mod implicit fără a apela instrumentul. Clientul afișează răspunsul final al modelului în
Instrumentului. Clientul afișează răspunsul final al modelului în `Add 2 to 20`Rezultatul corect
al operației aritmetice este `22`, dar formularea și comportamentul modelului pot varia.

Clientul pornește `server.py` prin stdio, descoperă explicit serverul modern
își anunță schemele instrumentelor modelului, solicită aprobarea înainte de a executa instrumentul MCP selectat
și returnează rezultatul instrumentului furnizorului pentru un răspuns final.
Numele necunoscute ale instrumentelor și argumentele JSON malformate generează erori explicite.

## Depanare

Dacă lipsește o `OPENAI_` variabilă obligatorie, verificați dacă `.env` se află în acest
director și conține endpointul, cheia API și numele modelului implementat. Dacă
furnizorul respinge o solicitare, verificați aceste valori și disponibilitatea implementării
fără a vă divulga cheia.

## Ce învățați și verificați

Modelul selectează instrumentul; clientul MCP îl execută. O schemă de instrument descrie
parametrii săi de intrare. Păstrarea apelului original al instrumentului de către asistent și a
`tool_call_id` (identificatorului care leagă un rezultat de apel) în conversația cu furnizorul
îi permite modelului să utilizeze rezultatul în loc să-l ghicească.

Rulați [testele Python comune](../../../tests/python/README.md) din
rădăcina depozitului. Simularea offline a furnizorului solicită `add(2, 20)` printr-un
client SDK real și verifică dacă `22` revine la furnizor.
Executarea live în cloud necesită acreditări ale furnizorului și un model implementat.

Model sursă: [clientul SDK oficial](https://py.sdk.modelcontextprotocol.io/client/).

## Verificați-vă înțelegerea

Cine execută instrumentul selectat de model? Clientul MCP apelează serverul MCP,
apoi returnează rezultatul modelului.

## Rezumat

Clientul execută instrumentul selectat de model și îi returnează rezultatul.

## Ce urmează

Continuați cu [folosind un server în VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->