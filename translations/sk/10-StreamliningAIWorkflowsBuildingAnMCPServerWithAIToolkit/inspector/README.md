# Preskúmanie serverov cvičení

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector je voliteľný klient na výpis a volanie
funkcií servera. Použite ho s [cvičeniami 2–4](../README.md#learning-path) po
inštalácii prostredia Python pre tento modul. Potrebujete Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git a prístup k zdrojovému repozitáru a npm.
Inspector ponechajte oddelený od behového prostredia serverov Python a jeho závislostí.
Tento postup používa oficiálny zdroj na nemennej revízii
`20660ba5501e9a2637f46301782fdb4c595cad7e`, označenej značkou `2.18.0`.

Toto zostavenie zo zdroja odstraňuje závislosť od dostupnosti príslušného
balíka Inspector v registri. Ak kontrola závislostí alebo inštalácia zlyhá,
vyriešte problém pred pokračovaním namiesto použitia staršej verzie Inspector.

## Zostavenie oficiálneho CLI

Príkazy spustite v PowerShelli z adresára Module 10. Ak sa vaša pracovná kópia vo Windowse
blíži k limitu maximálnej dĺžky cesty, použite radšej kratšiu cestu:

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

Očakávaný výsledok: `2.18.0`. Revízia zdroja zostáva pevne určená. Explicitné lokálne
prepísania závislostí zachovávajú nemenné určenie oficiálneho zdroja cross-spawn
7.1.1 a pevne určenú verziu shell-quote používané v cvičení a aktualizujú minimatch. Úzko vymedzená
aktualizácia súboru lock zaznamenáva integritu ich artefaktov pred `npm ci`; výsledný lokálny
súbor lock zachovajte. Inštalácie potláčajú skripty životného cyklu; zostavenie je
explicitný skontrolovaný krok. Nespúšťajte `npm audit fix` ani nezmierňujte kontroly integrity,
aby sa nastavenie podarilo. Neúspešný alebo nedostupný audit vyžaduje preverenie, nie tvrdenie, že
výsledok je bez problémov. Ak oficiálny register nie je
dostupný, použite schválený register npm.

## Vyskúšanie všetkých troch cvičení cez stdio

Nastavte `$python` na [validačné prostredie modulu](../README.md#install-and-test-the-complete-module).
Príkazy spustite z Module 10, nie z tohto `inspector` adresára dokumentácie:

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

Moderná éra používa `server/discover`, nie `initialize`. Očakávajte, že výsledok
prehliadača bude obsahovať `MCP browser lesson`a výsledok počasia bude označovať
syntetické počasie pre Seattle. Inspector normalizuje výsledky CLI a môže vynechať z prenášanej obálky pole
`resultType: "complete"`; testy s reálnym SDK overujú toto nespracované pole. Príklad
Git/editor
zámerne iba vypisuje nástroje bez povolenia vedľajších účinkov. Jeho
[izolované testy](../lab4/code/github_mcp_server/README.md#debug-and-test)
skúšajú skutočné klonovanie dočasnej testovacej vzorky a zachytávajú spustenie editora.

## Vyskúšanie Streamable HTTP

Spúšťajte vždy jeden server pomocou jeho zdokumentovaného `http` príkazu. V ďalšom
termináli sa vráťte do Module 10 a znova nastavte `$inspector` a `$modern` , potom
spustite:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Zopakujte postup pre servery prehliadača, počasia a Git/editor. Každý načúvajúci server zastavte
pred opätovným použitím jeho portu. Smerovacie hlavičky a metadáta preskúmajte v
[HTTP testoch s reálnym SDK](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); samotná odpoveď HTTP 200
nepreukazuje súlad s protokolom.

## Voliteľné webové rozhranie a vizuálne ladenie

Vyššie uvedené zostavenie len pre CLI neobsahuje webové rozhranie ani spúšťač. Ak ich chcete zostaviť
z rovnakého overeného zdroja, nainštalujte ich podprojekty a spustite pôvodné
zostavovacie skripty:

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

Otvorte úplnú lokálnu URL adresu vypísanú nástrojom Inspector vrátane prípadného tokenu.
Token a proxy udržujte v súkromí, pripojte sa ku koncovému bodu
na slučke loopback, vypíšte funkcie a vyvolajte nástroj testovacej vzorky. Nevypínajte
overovanie nástroja Inspector ani nesprístupňujte proxy verejne.

Prepísania pre web sú nezávislé od koreňových prepísaní, pretože npm považuje
tento adresár za samostatný projekt. Ak voliteľné rozhranie nie je dostupné,
použite vyššie uvedené príkazy CLI. Po dokončení zastavte spúšťač aj server.

## Riešenie problémov

- Ak sa revízia zdroja líši, zastavte postup a skontrolujte značku a sieťový zdroj.
- Ak inštalácia alebo audit zlyhá, preskúmajte nahlásenú chybu závislosti alebo registra;
  neobchádzajte kontroly.
- Ak sa klient nemôže pripojiť cez HTTP, overte, či server beží na
  uvedenej URL adrese a či port nepoužíva iný proces.

Vráťte sa na [cvičenie 2](../lab2/README.md), [cvičenie 3](../lab3/README.md)alebo
[cvičenie 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->