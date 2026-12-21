# GitHub-arbejdsforløbets MCP-server

Lær om eksplicit godkendelse af Git-kloning og editorstarter.
Denne lektion er målrettet [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Brug CPython **3.13.17**, MCP SDK **2.3.0**, valgfri debugpy **1.8.22**,
og valgfri Inspector **2.18.0**. Disse lokale undervisningsværktøjer er ikke en
godkendt produktionstjeneste.

Dette er det kørbare supplement til [Laboratorium 4](../../README.md). Serveren stiller
to værktøjer til rådighed, men operatøren skal udtrykkeligt godkende deres bivirkninger.
En tilladelsesliste er mængden af repository-URL'er, som operatøren tillader.

## Installer og kør

Fra denne mappe i PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Endpointet er `http://127.0.0.1:3001/mcp`. Til stdio-klienter skal du bruge den samme
fortolker med `src\__init__.py stdio`. Begge værktøjer vises med det samme,
men bivirkninger afvises, indtil operatøren konfigurerer tilladelser.
Stop HTTP-serveren med Ctrl+C, når du er færdig.

For uv skal du angive `UV_PROJECT_ENVIRONMENT` til en kort, dedikeret sti som f.eks.
`$env:TEMP\mcp10-github-uv`. For den fastlåste transitive afhængighedsopløsning skal du køre
`uv sync --frozen --extra dev
--python 3.13.17`, og derefter `uv run --frozen python src/__init__.py http`.
Se [modulets opsætnings- og platformsnoter](../../../README.md#install-and-test-the-complete-module).

## Godkend et bestemt arbejdsforløb

Stop lytteren, før du ændrer dens miljø. I din egen terminal skal du
vælge et dedikeret eksisterende arbejdsområde, som ikke er curriculum-checkout'et.
Brug et HTTPS GitHub-repository, som du har tilladelse til at læse:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Opret `C:\mcp-workshop` selv først; serveren vælger ikke et arbejdsområde
for dig. På macOS/Linux skal du bruge en absolut, native VS Code-programsti, ikke
en shell-wrapper. Insiders bruger `MCP_VSCODE_INSIDERS_EXE` og
`use_insiders: true` -argumentet til værktøjet.

| Værktøj | Argumenter | Vellykket struktureret resultat |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Mappe og URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Mappe og editor |

Brug en nøjagtig URL fra tilladelseslisten og en ny relativ målmappesti til kloning.
Editorstart kræver en eksisterende relativ mappe og valgfri `use_insiders`.
Flere godkendte repository-URL'er kan adskilles med kommaer. Jokertegn,
legitimationsoplysninger i URL'er, lokale Git-URL'er eller vilkårlige værter accepteres ikke.
Undermoduler klones ikke rekursivt. Mappeargumenter skal resolve strengt
inden for arbejdsområdet. Giv ikke ikke-betroede lokale brugere skriveadgang til dette
arbejdsområde: stilkontroller er ikke en sandkasse mod samtidige ændringer af filsystemet.

Test først værktøjsregistrering og afvisningsadfærd med
[de fælles Inspector-instruktioner](../../../inspector/README.md). En faktisk kloning
kræver operatørgodkendelse og netværksadgang. Et værktøjsresultat, der bekræfter editorstart,
beviser ikke, at GUI'en blev vist, eller at projektet er troværdigt.
Gennemgå klonet kode, og brug VS Code Workspace Trust, før du aktiverer udvidelser,
opgaver eller projektscripts.

## Fejlfinding og test

Stop lytteren, og start den under debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

I VS Code skal du vælge miljøet og tilslutte Python Debugger til port 5678.
Tilslut MCP-klienten separat; der findes ingen automatisk Toolkit-startprofil.

Hvis du vil afprøve værktøjerne uden eksterne GitHub- eller skrivebordshandlinger, skal du bruge
[valideringsmiljøet i modulets rod](../../../README.md#install-and-test-the-complete-module).
Fra modulets mappe:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Testene bruger et midlertidigt Git-repository, en opsamlet editorproces og reel MCP
værktøjsafvikling. De kloner ikke fra GitHub, ændrer ikke curriculum-checkout'et,
eller starter en faktisk editor.

## Afgrænsning for deployment

HTTP binder til loopback med en præcis Host/Origin-tilladelsesliste. Angiv `PORT` for at ændre
den, og opdater alle klient-URL'er. Offentliggør ikke den ikke-godkendte lytter.
Foretræk stdio til skrivebordsprogrammer. Produktionsbrug kræver de
[godkendelses- og isoleringskontroller](../../../README.md#connect-and-deploy-safely)
der er beskrevet i modulets oversigt.

## Fejlfinding

- Hvis kloning afvises, skal du kontrollere, at URL'en nøjagtigt matcher en post i
  `MCP_ALLOWED_REPOSITORIES`, og at `MCP_WORKSPACE` findes. Genstart
  serveren efter ændring af miljøvariabler.
- Hvis målet allerede findes, skal du vælge en anden relativ mappe. Efter en
  timeout skal du kontrollere eventuelle delvise mål, før du prøver igen.
- Hvis editorstart afvises, skal du bekræfte din godkendelse, `MCP_ALLOW_EDITOR`,
  den native programsti og den eksisterende mappe. Et startforsøg
  beviser ikke, at et editorvindue blev åbnet.
- Hvis port 3001 er optaget, skal du stoppe den anden lytter eller angive `PORT` og opdatere
  klientens URL.

Vend tilbage til [Laboratorium 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->