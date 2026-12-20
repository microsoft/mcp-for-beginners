# Eșantion de agent pentru browser

Folosește CPython **3.13.17**, SDK-ul MCP **2.3.0**, Playwright **1.65.2**,
SDK-ul OpenAI **3.59.0**, și debugpy, opțional **1.8.22**.
Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Serverul integrează direct Playwright, în loc să pornească un server extern
MCP fără versiune fixată.

Acesta este materialul practic executabil asociat cu [Lab 2](../README.md). Pornește un server MCP
pentru o pagină inclusă în pachet și un client care apelează singurul său instrument cu acces doar pentru citire.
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

Configurația implicită, fără acreditări, folosește stdio. Descoperă explicit serverul,
afișează protocolul `2026-07-28`și returnează un rezumat al paginii cu titlul
`MCP browser lesson` și trei titluri. Chromium navighează
`https://lesson.invalid/`, dar Playwright îndeplinește acea solicitare din
`lesson.html`; toate celelalte solicitări de rețea sunt întrerupte.

Pentru uv, setează `UV_PROJECT_ENVIRONMENT` la calea dedicată mai scurtă
`$env:TEMP\mcp10-browser-uv` înainte de sincronizare. Rulează aceste comenzi:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Consultă notele despre configurare și platforme ale
[modulului](../../README.md#install-and-test-the-complete-module).

## Folosește Streamable HTTP

Într-un terminal, revino la directorul acestui exemplu și setează `$python` la
interpretorul pentru mediul pe care l-ai creat. Pentru pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Pentru uv, setează mediul proiectului la aceeași cale pe care ai folosit-o pentru `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Pornește serverul:

```powershell
& $python .\browser_server.py http
```

Într-un al doilea terminal, revino la directorul acestui exemplu și setează `$python` la
interpretorul pentru mediul pe care l-ai creat. Pentru pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Pentru uv, setează mediul proiectului la aceeași cale pe care ai folosit-o pentru `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Apoi pornește clientul folosind oricare dintre medii:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` modifică împreună listenerul și lista de permisiuni pentru Host/și Origin. Actualizează și URL-ul
clientului. Serverul se leagă doar la interfața loopback; nu expune public acest
server didactic fără autentificare. Oprește-l cu Ctrl+C când ai terminat.

## Inferență opțională cu Microsoft Foundry

Folosește o implementare existentă care acceptă instrumente. Endpointul trebuie să fie URL-ul de bază HTTPS al
resursei, nu un URL de proiect sau un URL care se termină deja în `/openai/v1/`.
Setează acreditările în terminalul tău sau într-un manager de secrete aprobat, niciodată în codul sursă
sau în sistemul de control al versiunilor. De exemplu:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Această opțiune activează inferența contra cost. Clientul apelează API-ul
[v1 chat-completions API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
cu numele implementării tale, apeluri asincrone, fără reîncercări automate pentru inferență
și cu o buclă limitată pentru instrumente. Nu folosește MCP Sampling și nici un endpoint GitHub Models retras.
Raportează erorile furnizorului în loc să înlocuiești acreditările lipsă
sau implementările indisponibile cu un model fixat în cod.

## Inspectare, depanare și testare

Folosește [instrucțiunile comune pentru Inspector](../../inspector/README.md) cu
`browser_server.py stdio` sau endpointul HTTP. Apelează `inspect_lesson_page`
cu `{}`. Dacă Chromium lipsește, instrumentul returnează o eroare: rulează comanda de instalare a browserului
în loc să presupui că un browser instalat în sistem este compatibil.

Pentru puncte de întrerupere Python, selectează acest mediu virtual în VS Code și
lansează scriptul prin Python Debugger sau rulează:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Atașează depanatorul la portul 5678 și conectează clientul separat.
Nu este inclus niciun profil de depanare Toolkit preconfigurat.

Pentru toate testele, creează mediul de validare din rădăcina [modulului](../../README.md#install-and-test-the-complete-module),
apoi rulează din directorul modulului:

```powershell
& $python -m pytest -q tests
```

Aceasta acoperă executarea într-un browser real, stdio modern,/descoperirea HTTP și metadatele protocolului
, mesajele tipizate ale instrumentelor furnizorului și apelurile invalide ale furnizorului. Inferența live
cu Foundry și gazdele vizuale necesită validare interactivă separată.

## Depanare

- Dacă instrumentul browserului raportează că lipsește Chromium, rulează
  `& $python -m playwright install chromium` în același mediu.
- Dacă conexiunea HTTP eșuează, pornește mai întâi serverul, verifică URL-ul și portul
  și oprește orice alt server care folosește acel port.
- Dacă `server/discover` depășește timpul de așteptare, verifică versiunea Python selectată și mediul
  și caută erori ale serverului. O expirare a timpului de așteptare înseamnă că descoperirea nu s-a
  încheiat; nu o considera o rulare reușită și nu folosi în tăcere un protocol
  mai vechi. Dacă stdio rămâne indisponibil, încearcă pașii locali pentru
  [Streamable HTTP](#use-streamable-http) în schimb.
- Dacă `--model` raportează că lipsesc variabilele de mediu, setează cele trei
  `AZURE_OPENAI_...` valori descrise mai sus. Verifică accesul la implementare și
  detaliile erorilor furnizorului, în loc să introduci acreditările în fișierele sursă.

Revino la [Lab 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->