# Pregledajte poslužitelje radionice

Ova se lekcija odnosi na [MCP specifikaciju 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector neobavezni je klijent za prikaz i pozivanje
mogućnosti poslužitelja. Upotrebljavajte ga s [vježbama 2–4](../README.md#learning-path) nakon
instalacije Python okruženja modula. Potrebni su vam Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git te pristup izvornom repozitoriju i npm-u.
Držite Inspector odvojeno od izvršnih ovisnosti Python poslužitelja.
Ovaj postupak koristi službeni izvor na nepromjenjivoj reviziji
`20660ba5501e9a2637f46301782fdb4c595cad7e`, označenoj oznakom `2.18.0`.

Ova izgradnja iz izvornog koda izbjegava ovisnost o dostupnosti odgovarajućeg
paketa Inspector u registru. Ako provjera ovisnosti ili instalacija ne uspije, riješite taj
problem prije nastavka, umjesto da upotrijebite stariju verziju Inspectora.

## Izgradite službeni CLI

Pokrenite naredbe iz direktorija Module 10 u PowerShellu. Ako se putanja vaše kopije repozitorija u sustavu Windows
približava ograničenju maksimalne duljine putanje, upotrijebite kraću putanju:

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

Očekivani rezultat: `2.18.0`. Revizija izvornog koda ostaje fiksna. Eksplicitna lokalna
nadjačavanja ovisnosti zadržavaju nepromjenjivu fiksiranu verziju službenog izvora za cross-spawn
7.1.1 i fiksiranu verziju za shell-quote koje koristi radionica te ažuriraju minimatch. Usko ograničeno
ažuriranje lock datoteke bilježi integritet njihovih artefakata prije `npm ci`; zadržite
nastalu lokalnu lock datoteku. Instalacije potiskuju skripte životnog ciklusa; izgradnja je
eksplicitan, provjeren korak. Nemojte pokretati `npm audit fix` niti ublažavati provjere integriteta
kako bi postavljanje prošlo. Neuspješna ili nedostupna revizija zahtijeva pregled; nemojte tvrditi da je rezultat bez problema.
Upotrijebite odobreni npm registar ako službeni registar nije
dostupan.

## Isprobajte sve tri vježbe putem stdio

Postavite `$python` na [okruženje za validaciju modula](../README.md#install-and-test-the-complete-module).
Pokrenite naredbe iz direktorija Module 10, a ne iz ovog `inspector` direktorija s dokumentacijom:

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

Suvremeno razdoblje koristi `server/discover`, a ne `initialize`. Očekujte da će rezultat
preglednika uključivati `MCP browser lesson`, a da će vremenski rezultat navesti
sintetičke vremenske podatke za Seattle. Inspector normalizira CLI rezultate i može izostaviti polje iz ovojnice podataka u prijenosu
`resultType: "complete"`; testovi sa stvarnim SDK-om provjeravaju to sirovo polje. Primjer
Git/uređivača
namjerno prikazuje popis alata bez dopuštanja nuspojava. Njegovi
[izolirani testovi](../lab4/code/github_mcp_server/README.md#debug-and-test)
provjeravaju stvarno kloniranje privremenih testnih podataka i bilježe pokretanje uređivača.

## Isprobajte Streamable HTTP

Pokrenite jedan po jedan poslužitelj pomoću njegove dokumentirane `http` naredbe. U drugom
terminalu vratite se u Module 10 i ponovno postavite `$inspector` i `$modern` , a zatim
pokrenite:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Ponovite postupak za poslužitelje preglednika, vremenskih podataka i Git/uređivača. Zaustavite svaki proces koji osluškuje
prije ponovne uporabe njegova priključka. Pregledajte zaglavlja usmjeravanja i metapodatke u
[HTTP testovima sa stvarnim SDK-om](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); sam odgovor HTTP 200
ne dokazuje usklađenost s protokolom.

## Neobavezno web-sučelje i vizualno otklanjanje pogrešaka

Gornja izgradnja koja sadrži samo CLI ne uključuje web-sučelje ni pokretač. Da biste ih izgradili
iz istog provjerenog izvornog koda, instalirajte njihove potprojekte i pokrenite izvorne
skripte za izgradnju:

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

Otvorite puni lokalni URL koji ispiše Inspector, uključujući eventualni token. Čuvajte
token i proxy kao privatne, povežite se s loopback
krajnjom točkom, prikažite popis mogućnosti i pozovite alat za testne podatke. Nemojte onemogućiti
autentifikaciju Inspectora niti javno izložiti proxy.

Nadjačavanja za web neovisna su o nadjačavanjima u korijenskom direktoriju jer npm smatra
taj direktorij zasebnim projektom. Ako neobavezno sučelje nije dostupno,
upotrijebite gornje CLI naredbe. Po završetku zaustavite pokretač i poslužitelj.

## Otklanjanje poteškoća

- Ako se revizija izvornog koda razlikuje, zaustavite se i provjerite oznaku i mrežni izvor.
- Ako instalacija ili revizija ne uspije, pregledajte prijavljenu pogrešku ovisnosti ili
  registra; nemojte zaobilaziti provjere.
- Ako se klijent ne može povezati putem HTTP-a, provjerite radi li poslužitelj na
  prikazanom URL-u i zauzima li neki drugi proces priključak.

Vratite se na [vježbu 2](../lab2/README.md), [vježbu 3](../lab3/README.md)ili
[vježbu 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->