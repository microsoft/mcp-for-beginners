# Eșantion de agent pentru browser

Folosește CPython **3.13.17**, SDK-ul MCP **2.3.0**, Playwright **1.65.2**,
SDK-ul OpenAI **3.59.0**, și debugpy opțional **1.8.22**.
Această lecție vizează [Specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Serverul integrează direct Playwright în loc să pornească un server extern fără versiune fixată de tip
MCP.

Acesta este materialul însoțitor executabil pentru [Laboratorul 2](../README.md). Pornește un server MCP
pentru o pagină inclusă în pachet și un client care apelează singurul său instrument, doar pentru citire.
Instalează Python 3.13.17 înainte de a rula comenzile de mai jos.

## Instalare și rulare

Din acest director, în PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

În mod implicit, fără credențiale, se folosește stdio. Acesta descoperă explicit serverul,
afișează protocolul `2026-07-28`și returnează un rezumat al paginii cu titlul
`MCP browser lesson` și trei titluri. Chromium navighează
`https://lesson.invalid/`, dar Playwright îndeplinește acea solicitare folosind
`lesson.html`; toate celelalte solicitări de rețea sunt anulate.

Pentru uv, setează `UV_PROJECT_ENVIRONMENT` la calea scurtă dedicată
`$env:TEMP\mcp10-browser-uv` înainte de sincronizare. Rulează aceste comenzi:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Consultă
[notele de configurare și de platformă ale modulului](../../README.md#install-and-test-the-complete-module).

## Folosește Streamable HTTP

Într-un terminal, revino la directorul acestui eșantion și setează `$python` la
interpretorul pentru mediul creat. Pentru pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Pentru uv, setează mediul proiectului la aceeași cale folosită pentru `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Pornește serverul:

```powershell
& $python .\browser_server.py http
```

Într-un al doilea terminal, revino la directorul acestui eșantion și setează `$python` la
interpretorul pentru mediul creat. Pentru pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Pentru uv, setează mediul proiectului la aceeași cale folosită pentru `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Apoi pornește clientul folosind oricare dintre medii:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` modifică împreună ascultătorul și lista de gazde/și lista de origini permise. Actualizează și
URL-ul clientului. Serverul se leagă doar la loopback; nu expune public acest
server didactic fără autentificare. Oprește-l cu Ctrl+C când ai terminat.

## Inferență opțională cu Microsoft Foundry

Folosește o implementare existentă compatibilă cu instrumente. Endpointul trebuie să fie URL-ul de bază HTTPS al
resursei, nu un URL de proiect sau un URL care se termină deja în `/openai/v1/`.
Setează acreditările în terminalul tău sau într-un manager de secrete aprobat, niciodată în codul
sursă. De exemplu:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Aceasta optează pentru inferență contra cost. Clientul apelează API-ul
[v1 chat-completions](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
cu numele implementării tale, apeluri asincrone, fără reîncercări automate de inferență
și o buclă de instrumente cu limite. Nu folosește MCP Sampling sau un endpoint GitHub Models retras.
Raportează erorile furnizorului în loc să înlocuiești acreditările lipsă
sau implementările indisponibile cu un model hardcodat.

## Inspectare, depanare și testare

Folosește [instrucțiunile comune pentru Inspector](../../inspector/README.md) cu
`browser_server.py stdio` sau endpointul HTTP. Apelează `inspect_lesson_page`
cu `{}`. Dacă Chromium lipsește, instrumentul returnează o eroare: rulează comanda de instalare a browserului
în loc să presupui că un browser de sistem este compatibil.

Pentru puncte de întrerupere Python, selectează acest mediu virtual în VS Code și
lansează scriptul prin Python Debugger sau rulează:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Atașează depanatorul la portul 5678 și conectează separat clientul.
Nu este inclus niciun profil de depanare Toolkit preconfigurat.

Pentru toate testele, creează mediul [de validare din rădăcina modulului](../../README.md#install-and-test-the-complete-module),
apoi rulează din directorul modulului:

```powershell
& $python -m pytest -q tests
```

Aceasta acoperă execuția reală a browserului, descoperirea stdio modernă,/metadatele HTTP și ale protocolului wire,
mesajele tipizate ale instrumentelor furnizorului și apelurile nevalide ale furnizorului. Inferența Foundry live
și gazdele vizuale necesită validare interactivă separată.

## Depanare

- Dacă instrumentul browserului raportează că lipsește Chromium, rulează
  `& $python -m playwright install chromium` în același mediu.
- Dacă HTTP nu se conectează, pornește mai întâi serverul, verifică URL-ul și portul
  și oprește orice alt server care folosește portul respectiv.
- Dacă `server/discover` expiră, verifică versiunea Python selectată și
  mediul și caută erori ale serverului. Un timeout înseamnă că descoperirea nu s-a
  încheiat; nu îl considera o rulare reușită și nu folosi în tăcere un protocol
  mai vechi. Dacă stdio rămâne indisponibil, încearcă pașii locali pentru
  [Streamable HTTP](#use-streamable-http) în schimb.
- Dacă `--model` raportează variabile de mediu lipsă, setează cele trei
  `AZURE_OPENAI_...` valori descrise mai sus. Verifică accesul la implementare și
  detaliile erorii furnizorului, în loc să introduci acreditările în fișierele sursă.

Revino la [Laboratorul 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->