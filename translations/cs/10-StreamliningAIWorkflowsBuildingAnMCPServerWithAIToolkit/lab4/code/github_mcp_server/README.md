# GitHub workflow MCP server

Naučte se explicitně autorizovat klonování z Git a spouštění editoru.
Tato lekce cílí na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použijte CPython **3.13.17**, MCP SDK **2.3.0**, volitelně debugpy **1.8.22**,
a volitelně Inspector **2.18.0**. Tyto lokální výukové nástroje nejsou
ověřenou produkční službou.

Toto je spustitelný doprovodný materiál k [Laboratoři 4](../../README.md). Server zpřístupňuje
dva nástroje, ale jejich vedlejší účinky musí operátor výslovně povolit.
Seznam povolených položek je sada adres URL repozitářů, které operátor povoluje.

## Instalace a spuštění

V PowerShellu z tohoto adresáře:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Koncový bod je `http://127.0.0.1:3001/mcp`. U klientů stdio použijte stejný
interpret s `src\__init__.py stdio`. Oba nástroje jsou ihned uvedeny,
ale vedlejší účinky jsou odmítnuty, dokud operátor nenastaví oprávnění.
Až budete hotovi, zastavte HTTP server stisknutím Ctrl+C.

Pro uv nastavte `UV_PROJECT_ENVIRONMENT` na krátkou vyhrazenou cestu, například
`$env:TEMP\mcp10-github-uv`. Chcete-li použít připravené tranzitivní závislosti, spusťte
`uv sync --frozen --extra dev
--python 3.13.17`, pak `uv run --frozen python src/__init__.py http`.
Viz poznámky k nastavení modulu [a platformám](../../../README.md#install-and-test-the-complete-module).

## Autorizace konkrétního workflow

Než změníte prostředí, zastavte naslouchající server. Ve vlastním terminálu
vyberte vyhrazený existující pracovní prostor, který není checkoutem studijních materiálů.
Použijte HTTPS repozitář GitHub, k jehož čtení máte oprávnění:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Nejprve si sami vytvořte `C:\mcp-workshop` ; server za vás pracovní prostor nevybere
pro vás. V systémech macOS/Linux použijte absolutní nativní cestu ke spustitelnému souboru VS Code, nikoli
obalovací skript shellu. Insiders používá `MCP_VSCODE_INSIDERS_EXE` a
`use_insiders: true` argument nástroje.

| Nástroj | Argumenty | Úspěšný strukturovaný výsledek |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Složka a URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Složka a editor |

Při klonování použijte přesnou adresu URL ze seznamu povolených položek a novou relativní cílovou složku.
Spuštění editoru vyžaduje existující relativní složku a volitelný `use_insiders`.
Lze zadat více schválených adres URL repozitářů oddělených čárkami. Nejsou povoleny zástupné znaky,
přihlašovací údaje v adresách URL, místní adresy URL Git ani libovolné hostitele.
Cesty ke složkám musí jednoznačně směřovat
do pracovního prostoru. Nedávejte nedůvěryhodným místním uživatelům právo zápisu do tohoto
pracovního prostoru: kontroly cest nejsou ochranou před souběžnými změnami souborového systému.

Nejprve otestujte zjišťování nástrojů a chování při odmítnutí pomocí
[sdílených pokynů k Inspectoru](../../../inspector/README.md). Skutečné klonování
vyžaduje souhlas operátora a přístup k síti. Výsledek nástroje potvrzující
spuštění editoru nedokazuje, že se jeho grafické rozhraní zobrazilo ani že je projekt důvěryhodný.
Zkontrolujte naklonovaný kód a před povolením rozšíření, úloh
nebo skriptů projektu použijte funkci Workspace Trust ve VS Code.

## Ladění a testování

Zastavte naslouchající server a spusťte jej pod debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Ve VS Code vyberte prostředí a připojte Python Debugger k portu 5678.
Připojte klienta MCP samostatně; automatický profil spuštění Toolkit není k dispozici.

Chcete-li nástroje otestovat bez externích akcí GitHubu nebo akcí na ploše, použijte
[validační prostředí v kořeni modulu](../../../README.md#install-and-test-the-complete-module).
Z adresáře modulu:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Testy používají dočasný repozitář Git, zachycený proces editoru a skutečné volání
nástrojů MCP. Neklonují z GitHubu, nemění checkout studijních materiálů
ani nespouštějí skutečný editor.

## Hranice nasazení

HTTP naslouchá na loopbacku s přesným seznamem povolených hodnot Host/Origin. Nastavte `PORT` pro změnu
této hodnoty a aktualizujte všechny adresy URL klientů. Nezveřejňujte naslouchající server bez ověřování.
U desktopových aplikací upřednostňujte stdio. Produkční použití vyžaduje
[mechanismy autorizace a izolace](../../../README.md#connect-and-deploy-safely)
popsané v přehledu modulu.

## Řešení potíží

- Pokud je klonování odmítnuto, zkontrolujte, zda adresa URL přesně odpovídá položce v
  `MCP_ALLOWED_REPOSITORIES`, a zda `MCP_WORKSPACE` existuje. Po změně proměnných prostředí server
  restartujte.
- Pokud cílová složka už existuje, zvolte jinou relativní složku. Po
  vypršení časového limitu před dalším pokusem zkontrolujte případnou neúplnou cílovou složku.
- Pokud je spuštění editoru odmítnuto, ověřte své schválení, `MCP_ALLOW_EDITOR`,
  nativní cestu ke spustitelnému souboru a existenci složky. Pokus o spuštění
  nedokazuje, že se otevřelo okno editoru.
- Pokud je port 3001 obsazený, zastavte jiný naslouchající server nebo nastavte `PORT` a aktualizujte
  adresu URL klienta.

Zpět na [Laboratoř 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->