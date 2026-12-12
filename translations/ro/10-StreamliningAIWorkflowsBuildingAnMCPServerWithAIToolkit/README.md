# Creați fluxuri de lucru MCP cu Microsoft Foundry Toolkit

Lecția anterioară din parcurs: [Modulul 07: Lecții din primele implementări](../07-LessonsfromEarlyAdoption/README.md).
Aplică conceptele MCP unui agent de browser, unui server meteo și unui flux de lucru pentru editorul
Git autorizat/.
Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aceasta este o extensie **intermediară** a parcursului pentru începători. Parcurgeți mai întâi
lecțiile anterioare despre clienți, servere și instrumente MCP. Fiecare laborator durează
**45–90 de minute**, fără a include configurarea software-ului, descărcările și orice
provisionare în cloud. Laboratoarele se bazează unele pe altele; pagina Inspector este o
referință opțională folosită în laboratoarele 2–4.

Un **agent** este o aplicație care utilizează un model și instrumente pentru a îndeplini o
sarcină. Gazda **rulează** agentul, un client MCP **îl conectează** la un
**server,**, iar serverul expune capabilități precum instrumentele. Un instrument efectuează
o operațiune; o resursă furnizează date; un prompt oferă un mesaj reutilizabil
șablon. O **implementare** este instanța unui model, denumită de furnizorul dvs.
De exemplu, agentul Python din laboratorul de browser este gazda, `mcp.Client` este
clientul, iar adaptorul de browser este serverul.
**stdio** conectează un client local și un server prin intrarea și ieșirea standard.
Streamable HTTP folosește în schimb solicitări HTTP; `127.0.0.1` este adresa de loopback a computerului
actual, nu o adresă de rețea publică.

## Parcurs de învățare

| Laborator | Ce veți învăța | Exemplu executabil |
| --- | --- | --- |
| [1: Explorați modele și agenți](lab1/README.md) | Comparați implementările, concepeți prompturi și identificați gazda/clientul/și limita serverului | În acest exercițiu exclusiv cu interfața utilizatorului nu există niciun server MCP |
| [2: Conectați un agent de browser](lab2/README.md) | Descoperiți instrumente, automatizați Chromium și transformați apelurile de instrumente pentru un furnizor de modele | [Adaptorul și agentul de browser](lab2/code/README.md) |
| [3: Creați un server meteo](lab3/README.md) | Publicați instrumente tipizate, resurse și prompturi; depanați stdio și HTTP | [Exemplul meteo](lab3/code/weather_mcp/README.md) |
| [4: Automatizați un flux de lucru de dezvoltare](lab4/README.md) | Autorizați clonarea din GitHub și lansarea editorului; testați fără scrieri externe | [Exemplul/de editor Git](lab4/code/github_mcp_server/README.md) |

Videoclipul original al [atelierului](https://youtu.be/r34Csn3rkeQ) și capturile de ecran
sunt anterioare acestei migrări. Folosiți codul și comenzile incluse în depozit în loc să
reconstituiți fișierele vechi de șablon Toolkit.

## Versiuni și cerințe preliminare

Versiunea de bază reproductibilă este CPython **3.13.17**, SDK-ul MCP pentru Python **2.3.0**,
SDK-ul OpenAI pentru Python **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, și Inspector, opțional, **2.18.0** cu Node.js **26.14.0 LTS**.
Versiunile fixe ale furnizorului modelului și ale bibliotecii de browser sunt versiuni disponibile testate,
nu afirmații că ar fi cele mai noi pachete publicate.

Instalați mai întâi Python și Git. Pentru exercițiile vizuale, instalați VS Code,
extensiile Python și Python Debugger, precum și
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot este opțional. Pentru fluxurile de lucru implicite cu browserul și meteo sau pentru testele automatizate,
nu este necesară nicio resursă Azure și nicio acreditare./Pentru fluxurile implicite cu browserul și meteo sau pentru testele automatizate, nu este necesară nicio resursă Azure și nicio acreditare.

**Microsoft Foundry** este denumirea actuală a produsului. Etichetele interfeței Toolkit și
disponibilitatea furnizorului depind de versiunea extensiei și de cont. Numele unei
implementări aparține resursei dvs.; nu îl înlocuiți cu numele unui model din
o captură de ecran veche. Agentul opțional folosește
[API-ul v1 Azure OpenAI din Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
la `/openai/v1/`, nu endpointul retras GitHub Models sau un API de previzualizare învechit.

## Instalați și testați întregul modul

Rulați aceste comenzi PowerShell din acest director. O cale scurtă pentru mediul virtual
evită limita maximă de lungime a căii din versiunile vechi de Windows în `pywin32` dependență.
Folosiți un mediu nou, nu interpretorul unui alt proiect.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Așteptați-vă la un număr nenul de teste și la zero eșecuri. Rularea implicită a agentului lansează
Chromium, navighează la o pagină inclusă și afișează `resultType: "complete"` cu
`structuredContent.title` egal cu `MCP browser lesson`. Nu apelează un model.
Pe macOS/și Linux, folosiți `python3`, o cale scurtă precum `/tmp/mcp10-env`, și acel
mediu `bin/python`; cerințele preliminare de sistem ale Playwright pentru Linux pot necesita
`python -m playwright install --with-deps chromium`.

Fișierele de blocare incluse în depozit înregistrează versiunile exacte și hashurile dependențelor. Ca
alternativă la pip, instalați uv **0.13.10** și rulați:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Acestea sunt lecții rulate din sursă, nu distribuții Python instalate. Dacă o
gazdă de pachete nu este disponibilă, folosiți o oglindă aprobată sau rezolvați problema
TLS; nu dezactivați verificarea certificatelor. Consultați
[Configurarea Inspector](inspector/README.md) pentru calea opțională de compilare din sursă.

### Modificarea dependențelor

Păstrați `pyproject.toml`, `uv.lock`, și `requirements.lock` sincronizate. După o
modificare intenționată a dependențelor, folosiți versiunea uv documentată pentru a regenera
ambele fișiere de blocare din acest director:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

Actualizați versiunea de bază de mai sus atunci când este necesar. Fluxul de lucru de validare Sample
verifică dacă manifestul corespunde cu `uv.lock` și dacă fișierul requirements cu hashuri verificate corespunde unei exportări înghețate. Apoi testează ambele metode de instalare documentate
în medii curate separate, inclusiv testele clientului
HTTP local/server
și fluxul implicit al agentului de browser pentru pagini locale. Aceste verificări nu
validează accesul opțional la modele live, autentificarea Azure sau scrierile externe în GitHub.

## Înțelegeți conexiunea

În aceste exemple, descoperirea permite clientului să afle identitatea serverului,
versiunile acceptate și capabilitățile. Clientul folosește
`Client(..., mode="2026-07-28")` urmat de
`client.session.send_discover("2026-07-28")`, validează răspunsul tipizat,
și îl adoptă. Astfel se ocolește memoria cache sintetică de descoperire, populată în
modul explicit cu versiunea. Se verifică versiunea anunțată și nu se revine niciodată
la `initialize`. SDK-ul 2.3.0 gestionează versiunea pentru fiecare solicitare, capabilitățile clientului,
metadatele de identitate, antetele HTTP, `Mcp-Method`/`Mcp-Name` identitatea serverului,
indicii pentru memoria cache și `resultType`. Fiecare solicitare HTTP este autonomă;
exemplele nu folosesc `Mcp-Session-Id`, SSE cu reluare sau stare de conexiune implicită.

Testele exercită rutele SDK pentru instrumente, resurse și prompturi. Ele folosesc
date meteo sintetice, un depozit Git local temporar, o
invocare capturată a editorului și răspunsuri simulate ale furnizorului. Nu creează depozite GitHub,
nu deschid un editor, nu implementează în Azure și nu generează costuri pentru modele.

## Conectați-vă și implementați în siguranță

Preferați stdio pentru instrumentele desktop. HTTP ascultă numai pe `127.0.0.1`; lista de/Origin
permise este activată. Un agent găzduit în cloud nu poate accesa adresa locală de loopback.
Serverele HTTP de laborator nu au autentificare și nu sunt servicii de producție.
Nu le expuneți prin tuneluri publice și nu modificați adresa de legare
ca `0.0.0.0` soluție rapidă.

Pentru producție, implementați TLS, autorizarea MCP cu tokenuri legate de public,
permisiuni explicite pentru instrumente per utilizator, o listă explicită de origini permise, cote, limite de timp
și procese izolate. Nu transmiteți acreditările furnizorului către serverele MCP și nu
considerați textul paginii serverului/drept o autoritate care să permită efectuarea de modificări. Consultați
[Cele mai bune practici de securitate MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
înainte de implementare.

## Depanare

- Dacă `python --version` nu este 3.13.17, instalați acea versiune și recreați mediul
  înainte de instalarea fișierului de blocare.
- Dacă Chromium nu este instalat, rulați din nou comanda `playwright install chromium` Playwright
  cu același `$python` interpretor folosit pentru a rula agentul.
- Dacă portul 3001 este deja utilizat, opriți celălalt server înainte de a porni
  următorul sau setați `PORT` și actualizați URL-ul clientului.
- Dacă `server/discover` expiră, verificați versiunea Python, mediul și
  erorile serverului. Rularea nu a reușit până când descoperirea nu se încheie.
- Un test care folosește un dispozitiv de testare nu demonstrează că funcționează un furnizor live, o clonare GitHub
  sau o gazdă desktop. Urmați separat pașii opționali pentru utilizare live din fiecare laborator.

## Pașii următori

Începeți cu [Laboratorul 1](lab1/README.md). După laboratorul 4, continuați cu
[Modulul 11: Laboratoare practice pentru servere MCP](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->