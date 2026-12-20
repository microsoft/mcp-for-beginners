# Strežnik MCP za poteke dela GitHub

Spoznajte izrecno odobritev za kloniranje Gitovih repozitorijev in zagone urejevalnika.
Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Uporabite CPython **3.13.17**, SDK MCP **2.3.0**, izbirni debugpy **1.8.22**,
in izbirni Inspector **2.18.0**. Ta lokalna učna orodja niso
avtenticirana produkcijska storitev.

To je izvedljivi spremljevalni projekt za [Laboratorijsko vajo 4](../../README.md). Strežnik ponuja
dve orodji, vendar mora upravljavec izrecno odobriti njune stranske učinke.
Seznam dovoljenih je množica URL-jev repozitorijev, ki jih upravljavec dovoli.

## Namestitev in zagon

V PowerShellu iz tega imenika:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Končna točka je `http://127.0.0.1:3001/mcp`. Za odjemalce stdio uporabite isti
tolmač z `src\__init__.py stdio`. Obe orodji sta takoj prikazani,
vendar so stranski učinki zavrnjeni, dokler upravljavec ne nastavi dovoljenj.
Ko končate, zaustavite strežnik HTTP s Ctrl+C.

Za uv nastavite `UV_PROJECT_ENVIRONMENT` na kratko, namensko pot, na primer
`$env:TEMP\mcp10-github-uv`. Za uveljavljeno prehodno razrešitev zaženite
`uv sync --frozen --extra dev
--python 3.13.17`, nato `uv run --frozen python src/__init__.py http`.
Oglejte si [opombe o nastavitvi in platformah v modulu](../../../README.md#install-and-test-the-complete-module).

## Odobrite določen potek dela

Pred spreminjanjem okolja zaustavite poslušalnik. V svojem terminalu
izberite namenski obstoječi delovni prostor, ki ni odjava učnega gradiva.
Uporabite repozitorij GitHub HTTPS, za katerega imate dovoljenje za branje:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Najprej sami ustvarite `C:\mcp-workshop` ; strežnik ne bo izbral delovnega prostora
namesto vas. V sistemih macOS/in Linux uporabite absolutno izvorno pot do izvedljive datoteke VS Code, ne
ovojne skripte lupine. Insiders uporablja `MCP_VSCODE_INSIDERS_EXE` in argument orodja
`use_insiders: true` za orodje.

| Orodje | Argumenti | Uspešen strukturiran rezultat |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Mapa in URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Mapa in urejevalnik |

Za kloniranje uporabite natančen URL s seznama dovoljenih in novo relativno ciljno mapo.
Zagon urejevalnika zahteva obstoječo relativno mapo in neobvezni `use_insiders`.
Več odobrenih URL-jev repozitorijev lahko ločite z vejicami. Nadomestni znaki,
poverilnice v URL-jih, lokalni URL-ji Git in poljubni gostitelji niso dovoljeni.
Podmoduli se ne klonirajo rekurzivno. Poti map se morajo razrešiti strogo
znotraj delovnega prostora. Ne dovolite nezaupanja vrednim lokalnim uporabnikom pisanja v ta
delovni prostor: preverjanje poti ni zaščita pred sočasnimi spremembami datotečnega sistema.

Najprej preizkusite zaznavanje orodij in njihovo zavračanje z uporabo
[skupnih navodil za Inspector](../../../inspector/README.md). Pravo kloniranje
zahteva odobritev upravljavca in dostop do omrežja. Rezultat orodja, ki potrjuje zagon urejevalnika,
ne dokazuje, da se je njegov grafični vmesnik prikazal ali da je projekt zaupanja vreden.
Preglejte klonirano kodo in uporabite VS Code Workspace Trust, preden omogočite razširitve,
opravila ali skripte projekta.

## Odpravljanje napak in preizkušanje

Zaustavite poslušalnik in ga zaženite z debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

V VS Code izberite okolje in se z razhroščevalnikom Python povežite z vrati 5678.
Odjemalca MCP povežite ločeno; samodejni zagonski profil Toolkit ne obstaja.

Če želite preizkusiti orodja brez zunanjih dejanj GitHub ali namizja, uporabite
[okolje za preverjanje v korenskem imeniku modula](../../../README.md#install-and-test-the-complete-module).
V imeniku modula:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Preizkusi uporabljajo začasni Gitov repozitorij, zajet proces urejevalnika in dejansko
odpošiljanje orodij MCP. Ne klonirajo z GitHuba, ne spreminjajo učnega gradiva
in ne zaženejo pravega urejevalnika.

## Omejitve uporabe

HTTP se veže na loopback z natančnim seznamom dovoljenih vrednosti Host/in Origin. Nastavite `PORT` za spremembo
tega in posodobite vse URL-je odjemalcev. Ne objavite poslušalnika brez avtentikacije.
Za namizne aplikacije dajte prednost stdio. Produkcijska uporaba zahteva
[ukrepe za avtorizacijo in izolacijo](../../../README.md#connect-and-deploy-safely)
opisane v pregledu modula.

## Odpravljanje težav

- Če je kloniranje zavrnjeno, preverite, ali se URL natančno ujema z vnosom v
  `MCP_ALLOWED_REPOSITORIES`, in ali `MCP_WORKSPACE` obstaja. Po spremembi spremenljivk okolja znova zaženite
  strežnik.
- Če cilj že obstaja, izberite drugo relativno mapo. Po
  časovni omejitvi pred ponovnim poskusom preverite morebitni delni cilj.
- Če je zagon urejevalnika zavrnjen, preverite svojo odobritev, `MCP_ALLOW_EDITOR`,
  pot do izvorne izvedljive datoteke in obstoječo mapo. Poskus zagona
  ne dokazuje, da se je odprlo okno urejevalnika.
- Če so vrata 3001 zasedena, zaustavite drug poslušalnik ali nastavite `PORT` in posodobite
  URL odjemalca.

Vrnite se na [Laboratorijsko vajo 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->