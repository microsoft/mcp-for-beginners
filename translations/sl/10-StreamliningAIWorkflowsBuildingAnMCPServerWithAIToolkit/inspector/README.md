# Preglejte strežnike delavnice

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector je izbirni odjemalec za izpisovanje in klicanje
zmogljivosti strežnika. Uporabite ga z [vajami 2–4](../README.md#learning-path) po
namestitvi Pythonovega okolja modula. Potrebujete Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git in dostop do izvornega repozitorija ter npm.
Inspector naj bo ločen od izvajalnih odvisnosti strežnikov Python.
Ta postopek uporablja uradni vir pri nespremenljivi reviziji
`20660ba5501e9a2637f46301782fdb4c595cad7e`, označeni z oznako `2.18.0`.

Ta gradnja iz izvorne kode ne zahteva, da je ustrezen paket Inspector na voljo v registru. Če pregled odvisnosti ali namestitev ne uspe, odpravite težavo
pred nadaljevanjem, namesto da bi uporabili starejšo različico Inspector.
pred nadaljevanjem, namesto da bi uporabili starejšo različico Inspector.

## Zgradite uradni CLI

V PowerShellu zaženite iz imenika Module 10. Če se vaša kopija repozitorija v sistemu Windows
bliža omejitvi največje dolžine poti, raje uporabite krajšo pot do kopije repozitorija:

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

Pričakujte `2.18.0`. Revizija izvorne kode ostane nespremenjena. Izrecne lokalne
preglasitve odvisnosti ohranijo nespremenljivo uradno izvorno različico cross-spawn
7.1.1 in različico shell-quote ter posodobijo minimatch. Ozko omejena
posodobitev zaklepa zabeleži celovitost njihovih artefaktov pred `npm ci`; ohranite nastalo lokalno datoteko zaklepa. Namestitve onemogočijo skripte življenjskega cikla; gradnja je
izrecen korak, ki ga je treba pregledati. Ne zaženite
in ne omilite preverjanj celovitosti `npm audit fix` z namenom, da bi namestitev uspela. Neuspešna ali nedostopna revizija zahteva pregled, ne pa trditve o brezhibnem
rezultatu. Če uradni register ni
dosegljiv, uporabite odobreni register npm.
dosegljiv.

## Preizkusite vse tri vaje prek stdio

Nastavite `$python` na [okolje za preverjanje modula](../README.md#install-and-test-the-complete-module).
Zaženite iz imenika Module 10, ne iz tega `inspector` imenika dokumentacije:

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

Sodobna izvedba uporablja `server/discover`, ne `initialize`. Pričakujte, da bo rezultat v brskalniku
vseboval `MCP browser lesson`, rezultat za vreme pa označeval
sintetično vreme za Seattle. Inspector normalizira rezultate CLI in lahko izpusti polje ovojnice protokola na žici
`resultType: "complete"`; testi z dejanskim SDK preverijo to surovo polje. Primer
Git/urejevalnika
namenoma navaja orodja, ne da bi jim dodelil stranske učinke. Njegovi
[izolirani testi](../lab4/code/github_mcp_server/README.md#debug-and-test)
preizkusijo dejansko kloniranje začasnega vzorca in zajamejo zagon urejevalnika.

## Preizkusite Streamable HTTP

Zaženite po en strežnik z njegovim dokumentiranim `http` ukazom. V drugem
terminalu se vrnite v imenik Module 10 in nastavite `$inspector` ter `$modern` znova, nato
zaženite:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Ponovite za strežnike brskalnika, vremena in Git/urejevalnika. Ustavite vsakega poslušalca
pred ponovno uporabo njegovih vrat. Preverite glave za usmerjanje in metapodatke v
[testih HTTP z dejanskim SDK](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); sam odgovor HTTP 200
ne dokazuje skladnosti s protokolom.

## Izbirni spletni uporabniški vmesnik in vizualno odpravljanje napak

Zgornja gradnja samo za CLI ne vključuje spletnega uporabniškega vmesnika ali zaganjalnika. Če ju želite zgraditi
iz istega preverjenega vira, namestite podprojekte in zaženite izvorne
skripte za gradnjo:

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

Odprite celoten lokalni URL, ki ga izpiše Inspector, vključno z morebitnim žetonom. Žeton in posrednik ohranite
zasebna, povežite se s končno točko zanke lokalnega gostitelja,
izpišite zmogljivosti in pokličite orodje vzorca. Ne onemogočite
preverjanja pristnosti Inspector ali javno izpostavite posrednika.

Spletne preglasitve so neodvisne od korenskih preglasitev, ker npm ta
imenik obravnava kot ločen projekt. Če izbirni uporabniški vmesnik ni na voljo,
uporabite zgornje ukaze CLI. Ko končate, ustavite zaganjalnik in strežnik.

## Odpravljanje težav

- Če se revizija izvorne kode razlikuje, se ustavite ter preverite oznako in omrežni vir.
- Če namestitev ali revizija ne uspe, preglejte sporočeno napako odvisnosti ali registra
  in ne obidite preverjanj.
- Če se odjemalec ne more povezati prek HTTP, preverite, ali strežnik deluje na prikazanem
  URL-ju in ali vrata zaseda kak drug proces.

Vrnite se na [Vajo 2](../lab2/README.md), [Vajo 3](../lab3/README.md)ali
[Vajo 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->