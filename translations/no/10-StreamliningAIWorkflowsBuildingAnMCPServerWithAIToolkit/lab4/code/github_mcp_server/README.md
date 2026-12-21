# GitHub-arbeidsflyt-MCP-server

Lær om eksplisitt autorisering for Git-kloning og oppstart av redigeringsprogrammer.
Denne leksjonen bruker [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Bruk CPython **3.13.17**, MCP SDK **2.3.0**, valgfri debugpy **1.8.22**,
og valgfri Inspector **2.18.0**. Disse lokale undervisningsverktøyene er ikke en
autentisert produksjonstjeneste.

Dette er den kjørbare følgedelen til [Lab 4](../../README.md). Serveren tilbyr
to verktøy, men operatøren må uttrykkelig godkjenne bivirkningene deres.
En tillatelsesliste er mengden av URL-er til repositorier som operatøren tillater.

## Installer og kjør

Fra denne katalogen i PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Endepunktet er `http://127.0.0.1:3001/mcp`. For stdio-klienter bruker du den samme
tolken med `src\__init__.py stdio`. Begge verktøyene vises umiddelbart,
men bivirkninger avvises til operatøren konfigurerer tillatelser.
Stopp HTTP-serveren med Ctrl+C når du er ferdig.

For uv angir du `UV_PROJECT_ENVIRONMENT` til en kort, dedikert bane, for eksempel
`$env:TEMP\mcp10-github-uv`. For den innsendte transitive avhengighetsoppløsningen kjører du
`uv sync --frozen --extra dev
--python 3.13.17`, og deretter `uv run --frozen python src/__init__.py http`.
Se [modulens oppsett- og plattformmerknader](../../../README.md#install-and-test-the-complete-module).

## Godkjenn en bestemt arbeidsflyt

Stopp lytteren før du endrer miljøet. I din egen terminal
velger du et eksisterende, dedikert arbeidsområde som ikke er læreplanens utsjekking.
Bruk et HTTPS GitHub-repositorium du har tilgang til å lese:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Opprett `C:\mcp-workshop` selv først; serveren velger ikke et arbeidsområde
for deg. På macOS/Linux bruker du en absolutt, opprinnelig VS Code-kjørbar filbane, ikke
en skall-wrapper. Insiders bruker `MCP_VSCODE_INSIDERS_EXE` og
`use_insiders: true` argumentet til verktøyet.

| Verktøy | Argumenter | Vellykket strukturert resultat |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Mappe og URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Mappe og redigeringsprogram |

Bruk en nøyaktig URL på tillatelseslisten og en ny relativ målkatalog for kloning.
Oppstart av redigeringsprogrammet tar en eksisterende relativ katalog og en valgfri `use_insiders`.
Flere godkjente URL-er til repositorier kan skilles med komma. Jokertegn,
legitimasjon i URL-er, lokale Git-URL-er eller vilkårlige verter godtas ikke.
Undermoduler klones ikke rekursivt. Mappeargumenter må løses strengt
innenfor arbeidsområdet. Ikke gi lokale, ikke-betrode brukere skrivetilgang til dette
arbeidsområdet: banekontroller er ikke en sandkasse mot samtidige endringer i filsystemet.

Test først verktøyoppdagelse og avvisningsatferd med de
[delte Inspector-instruksjonene](../../../inspector/README.md). En faktisk kloning
krever godkjenning fra operatøren og nettverkstilgang. Et verktøyresultat som bekrefter oppstart av redigeringsprogrammet
beviser ikke at det grafiske grensesnittet ble vist, eller at prosjektet er til å stole på.
Gå gjennom klonet kode, og bruk VS Code Workspace Trust før du aktiverer utvidelser,
oppgaver eller prosjektskript.

## Feilsøking og testing

Stopp lytteren og start den med debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

I VS Code velger du miljøet og kobler Python Debugger til port 5678.
Koble til MCP-klienten separat; det finnes ingen automatisk Toolkit-startprofil.

Hvis du vil teste verktøyene uten eksterne GitHub- eller skrivebordshandlinger, bruker du
[valideringsmiljøet i modulroten](../../../README.md#install-and-test-the-complete-module).
Fra modulens katalog:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Testene bruker et midlertidig Git-repositorium, en fanget redigeringsprosess og ekte MCP
verktøydispatch. De kloner ikke fra GitHub, endrer ikke læreplanens utsjekking
eller starter et faktisk redigeringsprogram.

## Avgrensning for utrulling

HTTP bindes til loopback med en eksakt Host/Origin-tillatelsesliste. Angi `PORT` for å endre
dette, og oppdater alle klient-URL-er. Ikke publiser den uautentiserte lytteren.
Foretrekk stdio for skrivebordsprogrammer. Produksjonsbruk krever
[autoriserings- og isoleringskontrollene](../../../README.md#connect-and-deploy-safely)
beskrevet i moduloversikten.

## Feilsøking

- Hvis kloning avvises, kontroller at URL-en samsvarer nøyaktig med en oppføring i
  `MCP_ALLOWED_REPOSITORIES`, og at `MCP_WORKSPACE` finnes. Start
  serveren på nytt etter endring av miljøvariabler.
- Hvis målet allerede finnes, velg en annen relativ mappe. Etter et
  tidsavbrudd undersøker du eventuelle delvise mål før du prøver på nytt.
- Hvis oppstart av redigeringsprogrammet avvises, bekreft godkjenningen din, `MCP_ALLOW_EDITOR`,
  banen til den opprinnelige kjørbare filen og at mappen finnes. Et forsøk på oppstart
  beviser ikke at et redigeringsvindu ble åpnet.
- Hvis port 3001 er opptatt, stopp den andre lytteren eller angi `PORT` og oppdater
  klient-URL-en.

Gå tilbake til [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->