# GitHub-arbetsflödesserver för MCP

Lär dig uttrycklig auktorisering för Git-kloning och start av redigerare.
Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Använd CPython **3.13.17**, MCP SDK **2.3.0**, valfritt debugpy **1.8.22**,
och valfri Inspector **2.18.0**. De här lokala undervisningsverktygen är inte en
autentiserad produktionstjänst.

Det här är det körbara komplementet till [Lab 4](../../README.md). Servern tillhandahåller
två verktyg, men operatören måste uttryckligen godkänna deras sidoeffekter.
En tillåtelselista är mängden repository-URL:er som operatören tillåter.

## Installera och kör

Från den här katalogen i PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Slutpunkten är `http://127.0.0.1:3001/mcp`. För stdio-klienter använder du samma
tolk med `src\__init__.py stdio`. Båda verktygen visas omedelbart,
men sidoeffekter nekas tills operatören konfigurerar behörigheter.
Stoppa HTTP-servern med Ctrl+C när du är klar.

För uv anger du `UV_PROJECT_ENVIRONMENT` till en kort, dedikerad sökväg, till exempel
`$env:TEMP\mcp10-github-uv`. Kör
`uv sync --frozen --extra dev
--python 3.13.17`, och sedan `uv run --frozen python src/__init__.py http`.
Se [modulens installations- och plattformsanteckningar](../../../README.md#install-and-test-the-complete-module).

## Auktorisera ett specifikt arbetsflöde

Stoppa lyssnaren innan du ändrar dess miljö. Välj i din egen terminal
en dedikerad, befintlig arbetsyta som inte är kursens checkout.
Använd ett HTTPS GitHub-repository som du har behörighet att läsa:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Skapa `C:\mcp-workshop` själv först; servern väljer inte någon arbetsyta
åt dig. På macOS/Linux använder du en absolut, inbyggd sökväg till VS Code-körfilen, inte
ett skalskript. Insiders använder `MCP_VSCODE_INSIDERS_EXE` och
`use_insiders: true` verktygsargumentet.

| Verktyg | Argument | Lyckat strukturerat resultat |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Mapp och URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Mapp och redigerare |

Använd en exakt URL från tillåtelselistan och en ny relativ målmapp för kloningen.
Start av redigerare använder en befintlig relativ mapp och valfri `use_insiders`.
Flera godkända repository-URL:er kan anges kommaseparerade. Jokertecken,
autentiseringsuppgifter i URL:er, lokala Git-URL:er och godtyckliga värdar tillåts inte.
Undermoduler klonas inte rekursivt. Mappsökvägar måste ligga strikt
inom arbetsytan. Ge inte otillförlitliga lokala användare skrivbehörighet till den
arbetsytan: sökvägskontroller skyddar inte mot samtidiga ändringar i filsystemet.

Testa först identifiering och nekanden med
[de gemensamma Inspector-instruktionerna](../../../inspector/README.md). En riktig kloning
kräver operatörens godkännande och nätverksåtkomst. Ett verktygsresultat som bekräftar att redigeraren startats
bevisar inte att dess grafiska gränssnitt visades eller att projektet är pålitligt.
Granska klonad kod och använd VS Code Workspace Trust innan du aktiverar tillägg,
uppgifter eller projektskript.

## Felsök och testa

Stoppa lyssnaren och starta den med debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

I VS Code väljer du miljön och ansluter Python Debugger till port 5678.
Anslut MCP-klienten separat; det finns ingen automatisk startprofil för Toolkit.

Om du vill prova verktygen utan externa GitHub- eller skrivbordsåtgärder använder du
[valideringsmiljön i modulens rotkatalog](../../../README.md#install-and-test-the-complete-module).
Från modulens katalog:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Testerna använder ett tillfälligt Git-repository, en fångad redigerarprocess och riktig MCP
verktygsdispatch. De klonar inte från GitHub, ändrar inte kursens checkout
och startar inte en faktisk redigerare.

## Gräns för driftsättning

HTTP lyssnar på loopback med en exakt Host/Origin-tillåtelselista. Ange `PORT` för att ändra
den och uppdatera alla klient-URL:er. Publicera inte den oautentiserade lyssnaren.
Föredra stdio för skrivbordsprogram. För produktionsanvändning krävs de
[auktoriserings- och isoleringskontroller](../../../README.md#connect-and-deploy-safely)
som beskrivs i modulöversikten.

## Felsökning

- Om kloningen nekas kontrollerar du att URL:en exakt matchar en post i
  `MCP_ALLOWED_REPOSITORIES`, och att `MCP_WORKSPACE` finns. Starta om
  servern när du har ändrat miljövariabler.
- Om målet redan finns väljer du en annan relativ mapp. Efter en
  tidsgräns kontrollerar du eventuella ofullständiga mål innan du försöker igen.
- Om start av redigeraren nekas kontrollerar du ditt godkännande, `MCP_ALLOW_EDITOR`,
  sökvägen till den inbyggda körfilen och att mappen finns. Ett startförsök
  bevisar inte att ett redigerarfönster öppnades.
- Om port 3001 är upptagen stoppar du den andra lyssnaren eller anger `PORT` och uppdaterar
  klientens URL.

Gå tillbaka till [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->