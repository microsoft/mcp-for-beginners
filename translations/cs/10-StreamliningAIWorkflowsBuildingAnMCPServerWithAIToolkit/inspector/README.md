# Prozkoumejte servery workshopu

Tato lekce se vztahuje ke [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector je volitelný klient pro výpis a volání
funkcí serveru. Použijte jej ve [cvičeních 2–4](../README.md#learning-path) po
instalaci prostředí Pythonu pro tento modul. Potřebujete Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git a přístup ke zdrojovému repozitáři a npm.
Udržujte Inspector oddělený od běhových závislostí serverů v Pythonu.
Tento postup používá oficiální zdrojový kód v neměnné revizi
`20660ba5501e9a2637f46301782fdb4c595cad7e`, označené značkou `2.18.0`.

Toto sestavení ze zdrojového kódu není závislé na dostupnosti odpovídajícího
balíčku Inspector v registru. Pokud kontrola závislostí nebo instalace selže,
vyřešte problém před pokračováním, místo abyste použili starší Inspector.

## Sestavení oficiálního CLI

Příkazy spusťte z adresáře Module 10 v PowerShellu. Pokud se vaše pracovní kopie ve Windows
blíží maximální délce cesty, použijte místo toho kratší cestu:

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

Očekávejte `2.18.0`. Revize zdrojového kódu zůstává pevně daná. Explicitní lokální
přepsání závislostí zachovávají neměnné připnutí oficiálního zdroje cross-spawn
7.1.1 a připnutí shell-quote pro tento workshop a aktualizují minimatch. Úzce vymezená
aktualizace zámku zaznamená integritu jejich artefaktů před `npm ci`; výsledný
lokální soubor zámku zachovejte. Instalace potlačují skripty životního cyklu; sestavení je
samostatný, explicitně kontrolovaný krok. Nespouštějte `npm audit fix` ani nezmírňujte kontroly integrity
jen proto, aby nastavení prošlo. Neúspěšný nebo nedostupný audit vyžaduje kontrolu; nelze jej vydávat za
bezproblémový výsledek. Pokud oficiální registr není dostupný, použijte
schválený registr npm.

## Vyzkoušení všech tří cvičení přes stdio

Nastavte `$python` na [validační prostředí modulu](../README.md#install-and-test-the-complete-module).
Příkaz spusťte z Module 10, nikoli z tohoto `inspector` adresáře dokumentace:

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

Moderní varianta používá `server/discover`, nikoli `initialize`. Očekávejte, že výsledek
prohlížeče bude obsahovat `MCP browser lesson`a výsledek pro počasí označí
počasí pro Seattle jako syntetické. Inspector normalizuje výsledky CLI a může vynechat
`resultType: "complete"`z obálky přenášené zprávy; testy se skutečným SDK ověřují toto pole v surové podobě. Příklad
Git/editoru
záměrně vypisuje nástroje, aniž by povoloval vedlejší účinky. Jeho
[izolované testy](../lab4/code/github_mcp_server/README.md#debug-and-test)
provádějí skutečné klonování dočasné testovací předlohy a zachycují spuštění editoru.

## Vyzkoušení Streamable HTTP

Spouštějte vždy jen jeden server pomocí jeho zdokumentovaného příkazu `http` . V dalším
terminálu se vraťte do Module 10 a znovu nastavte `$inspector` a `$modern` , poté
spusťte:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Opakujte pro servery prohlížeče, počasí a Git/editoru. Každý naslouchající server zastavte
před opětovným použitím jeho portu. Směrovací hlavičky a metadata prozkoumejte v
[HTTP testech se skutečným SDK](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); samotná odpověď HTTP 200
neprokazuje shodu s protokolem.

## Volitelné webové rozhraní a vizuální ladění

Výše uvedené sestavení pouze s CLI neobsahuje webové rozhraní ani spouštěč. Chcete-li je sestavit
ze stejného ověřeného zdrojového kódu, nainstalujte jejich podprojekty a spusťte
původní sestavovací skripty:

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

Otevřete úplnou místní URL vypsanou Inspectorem, včetně případného tokenu. Token
ani proxy nezpřístupňujte jiným osobám, připojte se ke
koncovému bodu na rozhraní loopback, vypište dostupné funkce a vyvolejte nástroj testovací předlohy. Nevypínejte
ověřování Inspectoru ani nezpřístupňujte proxy veřejně.

Přepsání závislostí webové části jsou nezávislá na přepsáních v kořenovém adresáři, protože npm považuje
tento adresář za samostatný projekt. Pokud volitelné rozhraní není dostupné,
použijte výše uvedené příkazy CLI. Po dokončení zastavte spouštěč i server.

## Řešení problémů

- Pokud se revize zdrojového kódu liší, zastavte se a zkontrolujte značku a síťový zdroj.
- Pokud instalace nebo audit selže, prověřte nahlášenou chybu závislosti
  nebo registru; kontroly neobcházejte.
- Pokud se klient nemůže připojit přes HTTP, ověřte, že server běží na
  uvedené URL a že port neobsazuje jiný proces.

Vraťte se ke [cvičení 2](../lab2/README.md), [cvičení 3](../lab3/README.md)nebo
[cvičení 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->