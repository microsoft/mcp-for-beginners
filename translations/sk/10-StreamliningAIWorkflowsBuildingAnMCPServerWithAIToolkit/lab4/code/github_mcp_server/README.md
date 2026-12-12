# Server MCP pre pracovné postupy GitHubu

Naučte sa explicitne autorizovať klonovanie Git repozitárov a spúšťanie editorov.
Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite CPython **3.13.17**, MCP SDK **2.3.0**, voliteľný debugpy **1.8.22**,
a voliteľný Inspector **2.18.0**. Tieto lokálne výukové nástroje nie sú
autentifikovanou produkčnou službou.

Toto je spustiteľný sprievodný materiál k [Laboratóriu 4](../../README.md). Server poskytuje
dva nástroje, ale ich vedľajšie účinky musí operátor výslovne autorizovať.
Zoznam povolených obsahuje URL repozitárov, ktoré operátor povoľuje.

## Inštalácia a spustenie

Z tohto adresára v PowerShelli:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Koncový bod je `http://127.0.0.1:3001/mcp`. Pre klientov stdio použite ten istý
interpret s `src\__init__.py stdio`. Oba nástroje sa zobrazia okamžite,
ale vedľajšie účinky sú odmietnuté, kým operátor nenastaví oprávnenia.
Po dokončení zastavte HTTP server stlačením Ctrl+C.

Ak používate uv, nastavte `UV_PROJECT_ENVIRONMENT` na krátku vyhradenú cestu, napríklad
`$env:TEMP\mcp10-github-uv`. Ak chcete použiť potvrdené tranzitívne rozlíšenie závislostí, spustite
`uv sync --frozen --extra dev
--python 3.13.17`, potom `uv run --frozen python src/__init__.py http`.
Pozrite si [poznámky modulu k nastaveniu a platformám](../../../README.md#install-and-test-the-complete-module).

## Autorizácia konkrétneho pracovného postupu

Zastavte listener pred zmenou jeho prostredia. Vo vlastnom termináli
vyberte vyhradený existujúci pracovný priestor, ktorý nie je pracovnou kópiou učebných materiálov.
Použite HTTPS URL repozitára GitHubu, na čítanie ktorého máte oprávnenie:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Najprv sami vytvorte `C:\mcp-workshop` ; server za vás nevyberie pracovný priestor
za vás. V systémoch macOS a/Linux použite absolútnu natívnu cestu k spustiteľnému súboru VS Code, nie
obalovací skript shellu. Verzia Insiders používa `MCP_VSCODE_INSIDERS_EXE` a
`use_insiders: true` argument nástroja.

| Nástroj | Argumenty | Úspešný štruktúrovaný výsledok |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Priečinok a URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Priečinok a editor |

Na klonovanie použite presnú URL zo zoznamu povolených a nový relatívny cieľový priečinok.
Spustenie editora vyžaduje existujúci relatívny priečinok a voliteľný `use_insiders`.
Viacero schválených URL repozitárov možno oddeliť čiarkami. Nepovoľujú sa zástupné znaky,
prihlasovacie údaje v URL, lokálne Git URL ani ľubovoľné hostiteľské servery.
Podmoduly sa neklonujú rekurzívne. Cesty k priečinkom sa musia striktne vyriešiť
v rámci pracovného priestoru. Nedovoľte nedôveryhodným miestnym používateľom zapisovať do tohto
pracovného priestoru: kontroly ciest nepredstavujú bezpečnostnú izoláciu pred súbežnými zmenami súborového systému.

Najprv otestujte zisťovanie nástrojov a správanie pri odmietnutí pomocou
[zdieľaných pokynov pre Inspector](../../../inspector/README.md). Skutočné klonovanie
vyžaduje súhlas operátora a prístup k sieti. Výsledok nástroja potvrdzujúci spustenie editora
nedokazuje, že sa zobrazilo jeho grafické rozhranie ani že je projekt dôveryhodný.
Skontrolujte naklonovaný kód a pred povolením rozšírení,
úloh alebo skriptov projektu použite funkciu VS Code Workspace Trust.

## Ladenie a testovanie

Zastavte listener a spustite ho pod debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Vo VS Code vyberte prostredie a pripojte Python Debugger k portu 5678.
Klienta MCP pripojte samostatne; automatický profil spúšťania Toolkit neexistuje.

Ak chcete otestovať nástroje bez externých akcií GitHubu alebo pracovnej plochy, použite
[validačné prostredie v koreňovom adresári modulu](../../../README.md#install-and-test-the-complete-module).
Z adresára modulu:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Testy používajú dočasný Git repozitár, zachytený proces editora a skutočné
smerovanie volaní nástrojov MCP. Neklonujú z GitHubu, nemenia pracovnú kópiu učebných materiálov
ani nespúšťajú skutočný editor.

## Obmedzenia nasadenia

HTTP sa viaže na loopback a kontroluje presný zoznam povolených hodnôt Host/Origin. Nastavte `PORT` ak to chcete zmeniť,
a aktualizujte všetky URL klientov. Nezverejňujte listener bez autentifikácie.
Pre desktopové aplikácie uprednostnite stdio. Produkčné použitie vyžaduje
[ovládacie prvky autorizácie a izolácie](../../../README.md#connect-and-deploy-safely)
opísané v prehľade modulu.

## Riešenie problémov

- Ak sa klonovanie odmietne, skontrolujte, či URL presne zodpovedá položke v
  `MCP_ALLOWED_REPOSITORIES`zozname povolených a či `MCP_WORKSPACE` existuje. Po zmene premenných prostredia reštartujte
  server.
- Ak cieľ už existuje, vyberte iný relatívny priečinok. Po
  vypršaní časového limitu pred opakovaním skontrolujte prípadný čiastočný cieľ.
- Ak sa spustenie editora odmietne, overte svoje schválenie, `MCP_ALLOW_EDITOR`,
  cestu k natívnemu spustiteľnému súboru a existujúci priečinok. Pokus o spustenie
  nedokazuje, že sa otvorilo okno editora.
- Ak je port 3001 obsadený, zastavte iný listener alebo nastavte `PORT` a aktualizujte
  URL klienta.

Vráťte sa na [Laboratórium 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->