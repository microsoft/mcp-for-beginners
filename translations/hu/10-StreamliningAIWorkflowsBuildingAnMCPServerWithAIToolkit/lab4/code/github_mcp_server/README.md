# GitHub-munkafolyamatokhoz készült MCP-kiszolgáló

Ismerje meg a Git-klónozás és a szerkesztő indításának kifejezett engedélyezését.
Ez a lecke az alábbiakhoz készült: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Használjon CPython-t **3.13.17**, MCP SDK-t **2.3.0**, opcionális debugpy-t **1.8.22**,
és opcionális Inspectort **2.18.0**. Ezek a helyi oktatási eszközök nem
hitelesített éles szolgáltatások.

Ez a futtatható kiegészítője a következőnek: [4. laborfeladat](../../README.md). A kiszolgáló két eszközt tesz elérhetővé,
de a kezelőnek kifejezetten engedélyeznie kell a mellékhatásaikat.
Az engedélyezőlista azon tároló-URL-ek halmaza, amelyeket a kezelő engedélyez.

## Telepítés és futtatás

Ebből a könyvtárból, PowerShellben:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

A végpont: `http://127.0.0.1:3001/mcp`. stdio-kliensek esetén ugyanazt a
értelmezőt használja ezzel: `src\__init__.py stdio`. Mindkét eszköz azonnal megjelenik a listában,
de a mellékhatásokat a rendszer megtagadja, amíg a kezelő nem állítja be az engedélyeket.
Ha végzett, állítsa le a HTTP-kiszolgálót a Ctrl+C billentyűkombinációval.

uv használata esetén állítsa be a `UV_PROJECT_ENVIRONMENT` értékét egy rövid, erre a célra szolgáló elérési útra, például erre:
`$env:TEMP\mcp10-github-uv`. A véglegesített tranzitív függőségi feloldáshoz futtassa a következőt:
`uv sync --frozen --extra dev
--python 3.13.17`, majd ezt: `uv run --frozen python src/__init__.py http`.
Lásd a [modul telepítési és platformokra vonatkozó megjegyzéseit](../../../README.md#install-and-test-the-complete-module).

## Adott munkafolyamat engedélyezése

A környezet módosítása előtt állítsa le a figyelőt. A saját termináljában
válasszon egy meglévő, erre a célra fenntartott munkaterületet, amely nem a tananyag checkoutja.
Használjon olyan HTTPS-es GitHub-tárolót, amelynek olvasására jogosult:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Hozza létre `C:\mcp-workshop` először saját maga; a kiszolgáló nem választ munkaterületet
az Ön számára. macOS-en/Linuxon használjon abszolút elérési utat a natív VS Code-végrehajtható fájlhoz, ne
shellburkolót. Az Insiders a következőt használja: `MCP_VSCODE_INSIDERS_EXE` és az
`use_insiders: true` eszközargumentumot.

| Eszköz | Argumentumok | Sikeres strukturált eredmény |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Mappa és URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Mappa és szerkesztő |

Klónozáshoz használjon pontosan az engedélyezőlistán szereplő URL-t és egy új, relatív célmappát.
A szerkesztő indításához egy meglévő relatív mappa és egy opcionális `use_insiders`.
Több jóváhagyott tároló-URL vesszővel elválasztva is megadható. Helyettesítő karakterek,
URL-ben megadott hitelesítő adatok, helyi Git-URL-ek és tetszőleges gazdagépek nem fogadhatók el.
A submodule-okat a rendszer nem klónozza rekurzívan. A mappaargumentumoknak szigorúan
a munkaterületen belülre kell mutatniuk. Ne adjon írási hozzáférést ehhez a munkaterülethez
nem megbízható helyi felhasználóknak: az útvonal-ellenőrzések nem jelentenek védelmet a fájlrendszer egyidejű módosításaival szemben.

Először tesztelje az eszközök felderítését és az elutasítás viselkedését a
[megosztott Inspector-útmutatóval](../../../inspector/README.md). A tényleges klónozáshoz
kezelői jóváhagyás és hálózati hozzáférés szükséges. A szerkesztő
elindítását megerősítő eszközeredmény nem bizonyítja, hogy a grafikus felület megjelent, vagy hogy a projekt megbízható.
Ellenőrizze a klónozott kódot, és használja a VS Code Workspace Trust funkcióját a bővítmények,
feladatok vagy projektszkriptek engedélyezése előtt.

## Hibakeresés és tesztelés

Állítsa le a figyelőt, majd indítsa el debugpy alatt:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

A VS Code-ban válassza ki a környezetet, és csatlakozzon a Python Debuggerrel az 5678-as porthoz.
Csatlakoztassa külön az MCP-klienst; nincs automatikus Toolkit-indítási profil.

Ha külső GitHub-műveletek vagy asztali műveletek nélkül szeretné kipróbálni az eszközöket, használja a
[modul gyökerében található validációs környezetet](../../../README.md#install-and-test-the-complete-module).
A modul könyvtárából:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

A tesztek ideiglenes Git-tárolót, rögzített szerkesztőfolyamatot és valódi MCP-eszköz
diszpécselését használják. Nem klónoznak a GitHubról, nem módosítják a tananyag checkoutját,
és nem indítanak tényleges szerkesztőt.

## Telepítési határok

A HTTP loopback címre kötődik, pontos Host/Origin-engedélyezőlistával. A módosításához állítsa be a `PORT` értékét, és frissítse
az összes kliens-URL-t. Ne tegye közzé a hitelesítés nélküli figyelőt.
Asztali alkalmazásokhoz inkább a stdio-t használja. Éles használathoz szükségesek a
[engedélyezési és elkülönítési vezérlők,](../../../README.md#connect-and-deploy-safely)
amelyeket a modul áttekintése ismertet.

## Hibaelhárítás

- Ha a klónozás meghiúsul, ellenőrizze, hogy az URL pontosan megegyezik-e az alábbi bejegyzések egyikével:
  `MCP_ALLOWED_REPOSITORIES`, és hogy a `MCP_WORKSPACE` létezik. Indítsa újra a
  kiszolgálót a környezeti változók módosítása után.
- Ha a célmappa már létezik, válasszon másik relatív mappát. Időtúllépés után
  újrapróbálkozás előtt vizsgálja meg az esetlegesen részben létrejött célmappát.
- Ha a szerkesztő indítása meghiúsul, ellenőrizze a jóváhagyását, `MCP_ALLOW_EDITOR`,
  a natív végrehajtható fájl elérési útját és a mappa meglétét. A megkísérelt indítás
  nem bizonyítja, hogy megnyílt egy szerkesztőablak.
- Ha a 3001-es port foglalt, állítsa le a másik figyelőt, vagy állítsa be a `PORT` értéket, és frissítse a
  kliens URL-jét.

Vissza a következőhöz: [4. laborfeladat](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->