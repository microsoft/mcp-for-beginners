# Creați fluxuri de lucru MCP cu Microsoft Foundry Toolkit

Lecția anterioară din parcurs: [Modulul 07: Lecții din primele implementări](../07-LessonsfromEarlyAdoption/README.md).
Aplică conceptele MCP într-un agent de browser, un server meteo și un
flux Git autorizat/în editor.
Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aceasta este o **extensie intermediară** a parcursului pentru începători. Parcurgeți mai întâi
lecțiile anterioare despre clienți, servere și instrumente MCP. Fiecare laborator durează
**45–90 de minute**, fără a include configurarea software-ului, descărcările și
furnizarea resurselor cloud. Laboratoarele se bazează unul pe altul; pagina Inspector este o
resursă opțională de referință pentru laboratoarele 2–4.

Un **agent** este o aplicație care folosește un model și instrumente pentru a îndeplini o
sarcină. Gazda **gazdă** rulează agentul, iar un client MCP **client** îl conectează la un
**server**, iar serverul expune funcționalități precum instrumentele. Un instrument efectuează
o operațiune; o resursă furnizează date; un prompt oferă un șablon de mesaj reutilizabil.
O **implementare** este instanța unui model, denumită de furnizorul tău.
De exemplu, agentul Python din laboratorul pentru browser este gazda, `mcp.Client` este clientul
iar adaptorul pentru browser este serverul.
**stdio** conectează un client și un server locale prin intrarea și ieșirea standard.
HTTP Streamable folosește în schimb solicitări HTTP; `127.0.0.1` este adresa de loopback a
calculatorului actual, nu o adresă de rețea publică.

## Parcursul de învățare

| Laborator | Ce vei învăța | Exemplu executabil |
| --- | --- | --- |
| [1: Explorează modelele și agenții](lab1/README.md) | Compară implementările, concepe prompturi și identifică limitele dintre gazdă,/client/și server | Nu există niciun server MCP în acest exercițiu exclusiv cu interfață utilizator |
| [2: Conectează un agent de browser](lab2/README.md) | Descoperă instrumente, automatizează Chromium și traduce apelurile instrumentelor pentru un furnizor de modele | [Adaptorul pentru browser și agentul](lab2/code/README.md) |
| [3: Creează un server meteo](lab3/README.md) | Publică instrumente tipizate, resurse și prompturi; depanează stdio și HTTP | [Exemplul meteo](lab3/code/weather_mcp/README.md) |
| [4: Automatizează un flux de lucru de dezvoltare](lab4/README.md) | Autorizează clonarea din GitHub și lansarea editorului; testează fără scrieri externe | [Exemplu de editor/Git](lab4/code/github_mcp_server/README.md) |

Videoclipul original al [atelierului](https://youtu.be/r34Csn3rkeQ) și capturile de ecran
sunt anterioare acestei migrări. Folosește codul și comenzile incluse în depozit în loc să
reconstitui fișierele vechi de șablon Toolkit.

## Versiuni și cerințe preliminare

Configurația de bază reproductibilă folosește CPython **3.13.17**, SDK-ul Python MCP **2.3.0**,
SDK-ul Python OpenAI **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, și Inspector, opțional, **2.18.0** cu Node.js **26.14.0 LTS**.
Versiunile fixate ale furnizorului de modele și bibliotecii pentru browser sunt versiuni disponibile testate,
nu afirmații că ar fi cele mai noi pachete publicate.

Instalează mai întâi Python și Git. Pentru exercițiile vizuale, instalează VS Code,
extensiile Python și Python Debugger, precum și
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot este opțional. Pentru fluxurile implicite cu browserul și
vremea/sau pentru testele automatizate, nu sunt necesare resurse sau acreditări Azure.

**Microsoft Foundry** este denumirea actuală a produsului. Etichetele din interfața Toolkit și
disponibilitatea furnizorilor depind de versiunea extensiei și de cont. Numele unei
implementări de model este specific resursei tale; nu îl înlocui cu un nume de model din
o captură de ecran veche. Agentul opțional folosește
[API-ul v1 Azure OpenAI din Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
la `/openai/v1/`, nu punctul final retras GitHub Models sau un API de previzualizare cu dată de expirare.

## Instalează și testează modulul complet

Rulează aceste comenzi PowerShell din acest director. O cale scurtă pentru mediul virtual
evită limita maximă de lungime a căii din versiunile vechi de Windows pentru `pywin32` dependență.
Folosește un mediu nou în loc să reutilizezi interpretorul unui alt proiect.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Așteaptă-te la un număr nenul de teste și la niciun eșec. Rularea implicită a agentului lansează
Chromium, navighează la o pagină inclusă în pachet și afișează `resultType: "complete"` cu
`structuredContent.title` egal cu `MCP browser lesson`. Nu apelează un model.
Pe macOS/și Linux, folosește `python3`, o cale scurtă precum `/tmp/mcp10-env`, precum și acel
mediu `bin/python`; cerințele de sistem Linux ale Playwright pot necesita
`python -m playwright install --with-deps chromium`.

Fișierele de blocare incluse în depozit înregistrează versiunile exacte și hashurile dependențelor. Ca
alternativă la pip, instalează uv **0.13.10** și rulează:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Acestea sunt lecții rulate din codul sursă, nu distribuții Python instalate. Dacă o gazdă de
pachete nu este disponibilă, folosește o oglindă aprobată sau rezolvă problema TLS;
nu dezactiva verificarea certificatelor. Consultă
[Configurarea Inspector](inspector/README.md) pentru opțiunea de compilare a codului sursă.

### Modificarea dependențelor

Păstrează `pyproject.toml`, `uv.lock`și `requirements.lock` sincronizate. După o
modificare intenționată a dependențelor, folosește versiunea uv documentată pentru a regenera
ambele fișiere de blocare din acest director:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

Actualizează configurația de bază a versiunilor de mai sus când este necesar. Fluxul de validare Sample
verifică dacă manifestul corespunde cu `uv.lock` și dacă cerințele cu hashuri verificate corespund unei exportări înghețate. Apoi testează ambele metode de instalare documentate
în medii curate separate, inclusiv testele clientului HTTP local
și ale serverului/și fluxul implicit al agentului pentru browser cu o pagină locală. Aceste verificări nu
validează accesul opțional la modele live, autentificarea Azure sau scrierile externe pe GitHub.
—

## Înțelegerea conexiunii

În aceste exemple, descoperirea permite unui client să afle identitatea serverului,
versiunile acceptate și capabilitățile. Clientul folosește
`Client(..., mode="2026-07-28")` urmat de
`client.session.send_discover("2026-07-28")`, validează răspunsul tipizat
și îl adoptă. Astfel se ocolește memoria cache sintetică pentru descoperire, populată de
modul cu versiune explicită. Se verifică versiunea anunțată și nu se revine niciodată
la `initialize`. SDK-ul 2.3.0 gestionează versiunea pentru fiecare solicitare, capabilitățile clientului,
și metadatele de identitate, anteturile `Mcp-Method`/`Mcp-Name` HTTP, identitatea serverului,
indicii pentru memoria cache și `resultType`. Fiecare solicitare HTTP este autonomă;
exemplele nu folosesc `Mcp-Session-Id`, SSE reluabil sau o stare implicită a conexiunii.

Testele acoperă rutele SDK pentru instrumente, resurse și prompturi. Folosesc
date meteo sintetice, un depozit Git local temporar, un apel de lansare a editorului capturat
și răspunsuri simulate de la furnizor. Nu creează depozite GitHub,
nu deschid un editor, nu implementează resurse în Azure și nu generează costuri pentru modele.

## Conectare și implementare în siguranță

Preferă stdio pentru instrumentele desktop. HTTP se leagă doar la `127.0.0.1`; lista sa de permise pentru antetul Host/și Origin
este activată. Un agent găzduit în cloud nu poate accesa adresa ta locală de loopback.
Serverele HTTP din laborator nu au autentificare și nu sunt servicii de producție.
Nu le expune prin tuneluri publice și nu modifica adresa de asociere
la `0.0.0.0` ca soluție rapidă.

Pentru producție, implementează TLS, autorizare MCP cu tokenuri legate de audiență,
permisiuni pentru instrumente per utilizator, o listă explicită de origini permise, cote, limite de timp
și procese de lucru izolate. Nu redirecționa acreditările furnizorului către serverele MCP și nu
accepta textul paginii serverului sau/ca autoritate pentru efectuarea de modificări. Consultă
[cele mai bune practici de securitate MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
înainte de implementare.

## Depanare

- Dacă `python --version` nu este 3.13.17, instalează acea versiune și recreează mediul
  înainte de a instala fișierul de blocare.
- Dacă Chromium nu este instalat, rulează din nou comanda `playwright install chromium` comanda
  cu același `$python` interpretor folosit pentru a rula agentul.
- Dacă portul 3001 este deja folosit, oprește celălalt server înainte de a porni
  următorul sau setează `PORT` și actualizează URL-ul clientului.
- Dacă `server/discover` expiră, verifică versiunea Python, mediul și
  erorile serverului. Rularea nu s-a încheiat cu succes până când descoperirea nu este completă.
- Un test care folosește un dispozitiv de testare nu demonstrează că un furnizor live, o clonare din GitHub
  sau o gazdă desktop funcționează. Urmează separat pașii opționali în timp real din fiecare laborator.

## Pașii următori

Începe cu [Laboratorul 1](lab1/README.md). După laboratorul 4, continuă cu
[Modulul 11: Laboratoare practice pentru servere MCP](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->