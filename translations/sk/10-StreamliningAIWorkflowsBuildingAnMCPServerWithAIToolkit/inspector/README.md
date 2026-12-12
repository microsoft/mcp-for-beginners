# Kontrola serverov workshopu

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector je voliteľný klient na vypisovanie možností servera a volanie
možností. Používajte ho s [laboratóriami 2–4](../README.md#learning-path) po
inštalácii prostredia Python modulu. Potrebujete Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git a prístup k zdrojovému repozitáru a npm.
Inspector ponechajte oddelene od runtime závislostí serverov Pythonu.
Tento postup používa oficiálny zdrojový kód na nemennej revízii
`20660ba5501e9a2637f46301782fdb4c595cad7e`, označenej značkou `2.18.0`.

Táto zostava zo zdrojového kódu nezávisí od dostupnosti zodpovedajúceho balíka Inspector v registri. Ak kontrola závislostí alebo inštalácia zlyhá, vyriešte tento
problém pred pokračovaním namiesto použitia staršej verzie Inspector.
problém pred pokračovaním namiesto použitia staršej verzie Inspector.

## Zostavenie oficiálneho CLI

Spustite z adresára Module 10 v PowerShelli. Ak sa váš checkout systému Windows
blíži k maximálnej povolenej dĺžke cesty, použite kratšiu cestu ku checkoutu:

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

Očakávajte `2.18.0`. Revízia zdrojového kódu zostáva nemenná. Explicitné lokálne
prepísania závislostí zachovávajú nemennú oficiálnu zdrojovú verziu cross-spawn
7.1.1 a verziu shell-quote a aktualizujú minimatch. Úzko vymedzená
aktualizácia lock súboru zaznamená integritu ich artefaktov pred `npm ci`; zachovajte
výsledný lokálny lock súbor. Pri inštalácii sa potláčajú skripty životného cyklu; zostavenie je
samostatný krok, ktorý treba skontrolovať. Nespúšťajte `npm audit fix` ani neuvoľňujte kontroly integrity,
aby inštalácia prešla. Neúspešný alebo nedostupný audit si vyžaduje kontrolu, nie tvrdenie, že výsledok je čistý. Ak oficiálny register nie je
dostupný, použite schválený register npm.
dostupný, použite schválený register npm.

## Otestujte všetky tri laboratóriá cez stdio

Nastavte `$python` na [validačné prostredie modulu](../README.md#install-and-test-the-complete-module).
Spustite z adresára Module 10, nie z tohto `inspector` adresára s dokumentáciou:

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

Moderná verzia používa `server/discover`, nie `initialize`. Očakávajte, že výsledok prehliadača
bude obsahovať `MCP browser lesson`, a výsledok počasia označí
syntetické počasie v Seattli. Inspector normalizuje výsledky CLI a môže vynechať pole obálky prenosového protokolu
`resultType: "complete"`; testy skutočného SDK overujú toto nespracované pole. Príklad
s Gitom/a editorom
zámerne vypisuje nástroje bez povolenia vedľajších účinkov. Jeho
[izolované testy](../lab4/code/github_mcp_server/README.md#debug-and-test)
vykonávajú skutočné klonovanie dočasného fixture a zachytávajú spustenie editora.

## Otestovanie Streamable HTTP

Spúšťajte vždy len jeden server pomocou jeho zdokumentovaného `http` príkazu. V inom
termináli sa vráťte do adresára Module 10 a nastavte `$inspector` a `$modern` znova, potom
spustite:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Zopakujte pre servery prehliadača, počasia a editora/Git. Pred opätovným použitím portu zastavte každý proces počúvajúci na porte
a skontrolujte smerovacie hlavičky a metadáta v testoch HTTP
[skutočného SDK](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); samotná odpoveď HTTP 200
nepotvrdzuje súlad s protokolom.

## Voliteľné webové používateľské rozhranie a vizuálne ladenie

Vyššie uvedené zostavenie iba pre CLI neobsahuje webové používateľské rozhranie ani spúšťač. Ak ich chcete zostaviť
z rovnakého overeného zdrojového kódu, nainštalujte ich podprojekty a spustite nadradené
skripty zostavenia:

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

Otvorte úplnú lokálnu URL, ktorú vypíše Inspector, vrátane prípadného tokenu. Token a
proxy ponechajte v súkromí, pripojte sa ku koncovému bodu loopback,
vypíšte možnosti a zavolajte nástroj fixture. Nevypínajte
overovanie Inspector ani verejne nesprístupňujte proxy.

Prepísania pre web sú nezávislé od koreňových prepísaní, pretože npm považuje
tento adresár za samostatný projekt. Ak voliteľné používateľské rozhranie nie je k dispozícii,
použite vyššie uvedené príkazy CLI. Po dokončení zastavte spúšťač aj server.

## Riešenie problémov

- Ak sa revízia zdrojového kódu líši, zastavte sa a skontrolujte značku aj sieťový zdroj.
- Ak inštalácia alebo audit zlyhá, skontrolujte nahlásenú závislosť alebo chybu
  registra; neobchádzajte kontroly.
- Ak sa klient nedokáže pripojiť cez HTTP, overte, či server beží na uvedenej
  URL a či port nepoužíva iný proces.

Vráťte sa na [laboratórium 2](../lab2/README.md), [laboratórium 3](../lab3/README.md)alebo
[laboratórium 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->