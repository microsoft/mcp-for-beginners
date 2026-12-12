# Server MCP pentru fluxul de lucru GitHub

Aflați despre autorizarea explicită pentru clonarea Git și lansarea editorului.
Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți CPython **3.13.17**, MCP SDK **2.3.0**, debugpy opțional **1.8.22**,
și Inspector opțional **2.18.0**. Aceste instrumente locale de instruire nu sunt un
serviciu de producție autentificat.

Acesta este materialul practic asociat pentru [Lab 4](../../README.md). Serverul expune
două instrumente, dar operatorul trebuie să autorizeze explicit efectele secundare ale acestora.
O listă de adrese permise este setul de URL-uri ale depozitelor pe care operatorul le permite.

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

Pentru uv, setați `UV_PROJECT_ENVIRONMENT` la o cale dedicată, scurtă, precum
`$env:TEMP\mcp10-github-uv`. Pentru rezoluția tranzitivă inclusă în commit, rulați
`uv sync --frozen --extra dev
--python 3.13.17`, apoi `uv run --frozen python src/__init__.py http`.
Consultați notele de configurare și compatibilitate cu platformele ale [modulului](../../../README.md#install-and-test-the-complete-module).

## Autorizați un flux de lucru specific

Opriți ascultătorul înainte de a-i schimba mediul. În propriul terminal,
selectați un spațiu de lucru dedicat existent, care nu este copia locală a curriculumului.
Folosiți un depozit GitHub HTTPS la care aveți dreptul de citire:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Creați `C:\mcp-workshop` mai întâi, pe cont propriu; serverul nu va alege un spațiu de lucru
în locul dvs. Pe macOS/și Linux, folosiți o cale absolută către executabilul VS Code nativ, nu
un înveliș de shell. Insiders folosește `MCP_VSCODE_INSIDERS_EXE` și argumentul
`use_insiders: true` al instrumentului.

| Instrument | Argumente | Rezultat structurat la succes |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Dosar și URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Dosar și editor |

Folosiți un URL exact din lista de adrese permise și un dosar țintă relativ nou pentru clonare.
Lansarea editorului necesită un dosar relativ existent și, opțional, `use_insiders`.
Se pot separa prin virgule mai multe URL-uri de depozite aprobate. Nu sunt acceptate caractere joker,
date de autentificare în URL-uri, URL-uri Git locale sau gazde arbitrare.
Submodulele nu sunt clonate recursiv. Argumentele pentru dosare trebuie să se rezolve strict
în interiorul spațiului de lucru. Nu acordați utilizatorilor locali neîncrezători acces de scriere la acel
spațiu de lucru: verificările căilor nu constituie o protecție împotriva modificărilor simultane ale sistemului de fișiere.

Testați mai întâi descoperirea instrumentelor și comportamentul la refuz folosind
[instrucțiunile Inspector comune](../../../inspector/README.md). O clonare reală
necesită aprobarea operatorului și acces la rețea. Un rezultat al instrumentului care confirmă lansarea editorului
nu dovedește că interfața grafică s-a afișat sau că proiectul este de încredere.
Examinați codul clonat și folosiți VS Code Workspace Trust înainte de a activa extensii,
sarcini sau scripturi ale proiectului.

## Depanare și testare

Opriți ascultătorul și porniți-l cu debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

În VS Code, selectați mediul și atașați Python Debugger la portul 5678.
Conectați separat clientul MCP; nu există un profil automat de lansare Toolkit.

Pentru a testa instrumentele fără acțiuni externe GitHub sau de pe desktop, folosiți
[mediul de validare din rădăcina modulului](../../../README.md#install-and-test-the-complete-module).
Din directorul modulului:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Testele folosesc un depozit Git temporar, un proces de editor capturat și expedierea reală a apelurilor către instrumentele MCP.
Ele nu clonează din GitHub, nu modifică copia locală a curriculumului
și nu lansează un editor real.

## Limitele implementării

HTTP se leagă la interfața loopback, cu un antet Host exact/și o listă de permisiuni Origin. Setați `PORT` pentru a-l schimba
și actualizați toate URL-urile clienților. Nu publicați ascultătorul neautentificat.
Preferați stdio pentru aplicațiile desktop. Utilizarea în producție necesită controalele de
[autorizare și izolare](../../../README.md#connect-and-deploy-safely)
descrise în prezentarea generală a modulului.

## Depanare

- Dacă clonarea este refuzată, verificați dacă URL-ul se potrivește exact cu o intrare din
  `MCP_ALLOWED_REPOSITORIES`și dacă `MCP_WORKSPACE` există. Reporniți
  serverul după modificarea variabilelor de mediu.
- Dacă ținta există deja, alegeți un alt dosar relativ. După un
  timeout, inspectați orice țintă parțială înainte de a încerca din nou.
- Dacă lansarea editorului este refuzată, confirmați aprobarea dvs., `MCP_ALLOW_EDITOR`,
  calea către executabilul nativ și dosarul existent. O încercare de lansare
  nu dovedește că s-a deschis o fereastră a editorului.
- Dacă portul 3001 este ocupat, opriți celălalt ascultător sau setați `PORT` și actualizați URL-ul
  clientului.

Reveniți la [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->