# Inspectarea serverelor atelierului

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector este un client opțional pentru enumerarea și apelarea
capabilităților unui server. Folosiți-l cu [Laboratoarele 2–4](../README.md#learning-path) după
instalarea mediului Python al modulului. Aveți nevoie de Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git și acces la depozitul sursă și la npm.
Păstrați Inspector separat de dependențele de execuție ale serverelor Python.
Această procedură folosește sursa oficială la revizia imuabilă
`20660ba5501e9a2637f46301782fdb4c595cad7e`, etichetată `2.18.0`.

Această compilare din sursă evită dependența de disponibilitatea în registru a pachetului Inspector corespunzător. Dacă verificarea dependențelor sau instalarea eșuează, rezolvați
problema înainte de a continua, în loc să înlocuiți Inspector cu o versiune mai veche.
problema înainte de a continua, în loc să înlocuiți Inspector cu o versiune mai veche.

## Compilarea CLI-ului oficial

Rulați din directorul Module 10 în PowerShell. Dacă directorul de lucru din Windows
se apropie de limita maximă a lungimii căii, folosiți în schimb o cale de lucru mai scurtă:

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

Așteptați `2.18.0`. Revizia sursei rămâne fixă. Suprascrierile explicite ale dependențelor locale păstrează pinul imuabil al sursei oficiale cross-spawn
7.1.1 și pinul shell-quote și actualizează minimatch. Actualizarea restrânsă a fișierului
lock înregistrează integritatea artefactelor înainte de
; păstrați fișierul `npm ci`rezultat
lock local rezultat. Instalările suprimă scripturile din ciclul de viață; compilarea este
un pas explicit, verificat. Nu executați `npm audit fix` și nu relaxați verificările de integritate
pentru a face configurarea să reușească. Un audit eșuat sau indisponibil necesită o verificare, nu o
afirmație că rezultatul este curat. Folosiți un registru npm aprobat dacă registrul oficial nu este
accesibil.

## Testarea tuturor celor trei laboratoare prin stdio

Setați `$python` la [mediul de validare al modulului](../README.md#install-and-test-the-complete-module).
Rulați din Module 10, nu din acest director de `inspector` documentație:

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

Era modernă folosește `server/discover`, nu `initialize`. Așteptați-vă ca rezultatul din browser
să includă `MCP browser lesson`, iar rezultatul meteo să identifice
vremea sintetică pentru Seattle. Inspector normalizează rezultatele CLI și poate omite învelișul de transport al câmpului
`resultType: "complete"`; testele cu SDK-ul real verifică acel câmp brut. Exemplul de editor
Git/enumeră intenționat instrumentele fără a permite efecte secundare. Testele sale
izolate
[teste](../lab4/code/github_mcp_server/README.md#debug-and-test)
exercită clonarea efectivă a unei configurații temporare și capturează lansarea editorului.

## Testarea Streamable HTTP

Porniți câte un server odată, folosind comanda `http` documentată. Într-un alt
terminal, reveniți la Module 10 și setați `$inspector` și `$modern` din nou, apoi
rulați:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Repetați pentru serverele browserului, meteo și ale editorului/Git. Opriți fiecare listener
înainte de a reutiliza portul acestuia. Inspectați antetele de rutare și metadatele din
[testele HTTP cu SDK-ul real](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); un răspuns HTTP 200, de unul singur,
nu demonstrează conformitatea cu protocolul.

## Interfață web opțională și depanare vizuală

Compilarea exclusivă pentru CLI de mai sus nu include interfața web sau lansatorul. Pentru a le compila
din aceeași sursă verificată, instalați subproiectele și rulați scripturile de compilare din proiectul original:
din aceeași sursă verificată, instalați subproiectele și rulați scripturile de compilare din proiectul original:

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

Deschideți adresa URL locală completă afișată de Inspector, inclusiv orice token. Păstrați
tokenul și proxy-ul private, conectați-vă la endpointul loopback, enumerați capabilitățile și invocați instrumentul de test. Nu dezactivați
autentificarea Inspector și nu expuneți proxy-ul public.
autentificarea Inspector și nu expuneți proxy-ul public.

Suprascrierile web sunt independente de suprascrierile din rădăcină, deoarece npm tratează
acel director ca pe un proiect separat. Dacă interfața opțională nu este disponibilă,
folosiți comenzile CLI de mai sus. Opriți lansatorul și serverul când ați terminat.

## Depanare

- Dacă revizia sursei diferă, opriți-vă și verificați eticheta și sursa de rețea.
- Dacă instalarea sau auditul eșuează, verificați dependența sau eroarea de registru
  raportată; nu ocoliți verificările.
- Dacă clientul nu se poate conecta prin HTTP, verificați dacă serverul rulează la
  adresa URL afișată și dacă niciun alt proces nu ocupă portul.

Reveniți la [Laboratorul 2](../lab2/README.md), [Laboratorul 3](../lab3/README.md)sau
[Laboratorul 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->