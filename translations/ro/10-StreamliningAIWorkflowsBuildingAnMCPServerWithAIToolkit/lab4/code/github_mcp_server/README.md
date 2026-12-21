# Server MCP pentru fluxuri de lucru GitHub

Aflați cum să autorizați explicit clonarea Git și lansarea editorului.
Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți CPython **3.13.17**, MCP SDK **2.3.0**, debugpy opțional **1.8.22**,
și Inspector opțional **2.18.0**. Aceste instrumente locale de instruire nu sunt un
serviciu de producție autentificat.

Acesta este materialul însoțitor executabil pentru [Lab 4](../../README.md). Serverul expune
două instrumente, dar operatorul trebuie să autorizeze explicit efectele secundare ale acestora.
O listă de permisiuni este setul de URL-uri de depozite pe care operatorul le permite.

## Instalare și rulare

Din acest director, în PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Punctul final este `http://127.0.0.1:3001/mcp`. Pentru clienții stdio, folosiți același
interpretor cu `src\__init__.py stdio`. Ambele instrumente sunt listate imediat,
dar efectele secundare sunt refuzate până când operatorul configurează permisiunile.
Opriți serverul HTTP cu Ctrl+C când ați terminat.

Pentru uv, setați `UV_PROJECT_ENVIRONMENT` la o cale scurtă, dedicată, precum
`$env:TEMP\mcp10-github-uv`. Pentru rezoluția tranzitivă inclusă în commit, rulați
`uv sync --frozen --extra dev
--python 3.13.17`, apoi `uv run --frozen python src/__init__.py http`.
Consultați notele de configurare și de platformă ale modulului [modulului](../../../README.md#install-and-test-the-complete-module).

## Autorizați un anumit flux de lucru

Opriți ascultătorul înainte de a-i schimba mediul. În propriul terminal,
selectați un spațiu de lucru existent, dedicat, care nu este copia de lucru a programei.
Folosiți un depozit GitHub HTTPS pe care sunteți autorizat să îl citiți:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Creați mai întâi `C:\mcp-workshop` pe cont propriu; serverul nu va alege un spațiu de lucru
pentru dvs. Pe macOS/și Linux, folosiți o cale absolută nativă către executabilul VS Code, nu
un script wrapper de shell. Insiders folosește `MCP_VSCODE_INSIDERS_EXE` și
`use_insiders: true` argumentul instrumentului.

| Instrument | Argumente | Rezultatul structurat al succesului |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Dosar și URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Dosar și editor |

Folosiți un URL exact, inclus în lista de permisiuni, și un dosar-țintă relativ nou pentru clonare.
Lansarea editorului folosește un dosar relativ existent și un argument opțional `use_insiders`.
Puteți separa prin virgule mai multe URL-uri de depozite aprobate. Nu sunt acceptate metacaractere,
date de autentificare în URL-uri, URL-uri Git locale sau gazde arbitrare.
Submodulele nu sunt clonate recursiv. Argumentele pentru dosar trebuie să se rezolve strict
în interiorul spațiului de lucru. Nu acordați utilizatorilor locali de neîncredere acces de scriere la acest
spațiu de lucru: verificările căilor nu constituie o izolare împotriva modificărilor concurente ale sistemului de fișiere.

Testați mai întâi descoperirea instrumentelor și comportamentul de refuz folosind
[instrucțiunile Inspector comune](../../../inspector/README.md). O clonare reală
necesită aprobarea operatorului și acces la rețea. Un rezultat al instrumentului care confirmă
lansarea editorului nu dovedește că interfața sa grafică a fost afișată sau că proiectul este de încredere.
Examinați codul clonat și folosiți Workspace Trust din VS Code înainte de a activa extensii,
sarcini sau scripturi de proiect.

## Depanare și testare

Opriți ascultătorul și porniți-l sub debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

În VS Code, selectați mediul și conectați Python Debugger la portul 5678.
Conectați separat clientul MCP; nu există un profil automat de lansare Toolkit.

Pentru a testa instrumentele fără acțiuni externe GitHub sau de pe desktop, folosiți
[mediul de validare din rădăcina modulului](../../../README.md#install-and-test-the-complete-module).
Din directorul modulului:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Testele folosesc un depozit Git temporar, un proces de editor capturat și expedierea reală a
apelurilor către instrumentele MCP. Ele nu clonează din GitHub, nu modifică copia de lucru a programei
și nu lansează un editor real.

## Limitele implementării

HTTP se leagă la loopback, cu o listă exactă de permisiuni pentru Host/și Origin. Setați `PORT` pentru a schimba
acestea și actualizați toate URL-urile clientului. Nu publicați ascultătorul neautentificat.
Preferați stdio pentru aplicațiile desktop. Utilizarea în producție necesită controalele de
[autorizare și izolare](../../../README.md#connect-and-deploy-safely)
descrise în prezentarea generală a modulului.

## Depanare

- Dacă clonarea este refuzată, verificați dacă URL-ul corespunde exact unei intrări în
  `MCP_ALLOWED_REPOSITORIES`și dacă `MCP_WORKSPACE` există. Reporniți
  serverul după modificarea variabilelor de mediu.
- Dacă ținta există deja, alegeți un alt dosar relativ. După un
  timeout, verificați orice țintă parțială înainte de a încerca din nou.
- Dacă lansarea editorului este refuzată, confirmați aprobarea, `MCP_ALLOW_EDITOR`,
  calea nativă către executabil și dosarul existent. O încercare de lansare
  nu dovedește că s-a deschis o fereastră de editor.
- Dacă portul 3001 este ocupat, opriți celălalt ascultător sau setați `PORT` și actualizați URL-ul
  clientului.

Reveniți la [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->