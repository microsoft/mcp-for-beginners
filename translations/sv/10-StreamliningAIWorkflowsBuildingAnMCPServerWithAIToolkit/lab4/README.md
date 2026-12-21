# Lab 4: Automatisera ett GitHub- och VS Code-arbetsflöde

Bygg MCP-verktyg som klonar ett uttryckligen godkänt GitHub-arkiv och öppnar
den resulterande mappen i VS Code med MCP SDK **2.3.0**.
Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Nivå:** Medel. **Tid:** 45–90 minuter, exklusive konfiguration, nedladdningar,
och molnprovisionering.

## Lärandemål

- Skilj modellens avsikt från operatörens godkännande.
- Begränsa åtkomsten till filsystem och processer innan du lägger till verktyg i en agent.
- Returnera typade resultat och uttryckliga körningsfel.
- Testa verktyg med sidoeffekter via riktiga MCP-rutter med isolerade testdata.
- Skilj lokal utbildningskod från en autentiserad produktionstjänst.

## Förkunskaper

Slutför [labb 1–3](../README.md#learning-path). Installera CPython **3.13.17**
och Git. För att starta redigeraren krävs även VS Code eller VS Code
Insiders samt operatörens uttryckliga godkännande. Felsökning använder det valfria debugpy
**1.8.22** och [Inspector **2.18.0**](../inspector/README.md).
Testerna kräver ingen modellprenumeration.

## Utforma verktygen

Läs [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Den tillhandahåller
`git_clone_repo` och `open_in_vscode`; den kopierade väderfunktionen har tagits bort.
Verktygen returnerar Pydantic-modeller så att klienter får maskinläsbara utdata.

Operatören (personen som kör servern) konfigurerar en särskild, befintlig
`MCP_WORKSPACE`. En tillåtelselista är en uttrycklig uppsättning tillåtna värden.
Varje begärd mapp måste strikt ligga inom den. Kloning kräver dessutom
en exakt HTTPS-URL till GitHub i `MCP_ALLOWED_REPOSITORIES`.
Befintliga mål avvisas. Git-processen hämtar inte rekursivt undermoduler
och har en begränsad tidsgräns. Inget skal används.

Att öppna ett projekt är en separat sidoeffekt. Kräv `MCP_ALLOW_EDITOR=1`
och en betrodd inbyggd körbar fil i `MCP_VSCODE_EXE` eller
`MCP_VSCODE_INSIDERS_EXE`. Verktygen omvandlar inte en sökväg från modellen till
ett skalkommando och förlitar sig inte på Windows-filassociationer.

En annotering som `destructiveHint: false` är beskrivande metadata, inte
ett godkännande. En autentiserad driftsättning behöver fortfarande behörigheter
per användare och ett bekräftelseflöde innan ett arkiv klonas eller en redigerare startas.

## Kör exemplet

Följ [exemplets exakta konfiguration och kommandon](code/github_mcp_server/README.md).
Som standard fungerar verktygsidentifieringen, men båda verktygen vägrar utföra sidoeffekter. Behåll den
standardinställningen medan du undersöker scheman och felsvar i Inspector.
Prova `git_clone_repo` med en HTTPS-URL till GitHub och en ny relativ mapp
utan att konfigurera en tillåtelselista. Förvänta dig ett felmeddelande om att arkivet inte finns
i `MCP_ALLOWED_REPOSITORIES`; ingen kloning ska starta.

För Agent Builder på datorn eller Copilot-agentläge lägger du manuellt till den lokala
Streamable HTTP-slutpunkten eller konfigurerar stdio-processen. Använd endast en värdversion
som stöder målprotokollet och godkänn endast de avsedda verktygen.
Välj en tillgänglig modell på ditt konto; utgå inte från ett modellnamn från
den gamla workshopen.

När operatören har konfigurerat arbetsytan, arkivets tillåtelselista och redigeraren
ser en exempelprompt ut så här:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Verktygsprompter ersätter inte värdens tvingande bekräftelse. Ange inte
autentiseringsuppgifter och kör inte den här prompten mot ett verkligt arkiv under automatiserad
validering.

## Testa utan externa ändringar

Från [valideringsmiljön för modulens rotmapp](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Git-testet skapar och klonar ett tillfälligt lokalt arkiv. Det ersätter endast
den externa GitHub-källan, så faktisk Git- och filsystemshantering körs i
testmiljön. Redigerartestet fångar det exakta anropet till den inbyggda processen
utan att öppna ett program. Fall med upprepade mål, ogiltiga URL:er, sökvägar utanför tillåtna mappar,
behörighetsfel och tidsgränser returnerar uttryckliga fel via MCP.

De här testerna bevisar inte att ett verkligt GitHub-arkiv kan klonas eller att ett grafiskt skrivbordsgränssnitt fungerar. Kör sådana
kontroller endast med separat godkännande i en särskild katalog. Läs om
[produktionsgränsen](../README.md#connect-and-deploy-safely) innan du driftsätter
en tjänst som startar processer.

## Kontrollera och felsök

Varför räcker inte exempelprompten som godkännande? Modellen kan begära
ett verktyg, men servern tillämpar arbetsytan, URL-tillåtelselistan och redigerarvalet
; en produktionsvärd behöver också en användarspecifik bekräftelse. Om ett anrop
nekas efter godkännande kontrollerar du den exakta URL:en, den befintliga arbetsytan och
den relativa mappen med hjälp av [exemplets instruktioner](code/github_mcp_server/README.md#troubleshooting).

## Workshopresultat

Du har övat på modellval, modern verktygsidentifiering, webbläsarautomatisering,
typade väderfunktioner och arbetsflödesverktyg som tar hänsyn till behörigheter.
Föregående: [Lab 3: Bygg och felsök en väderserver](../lab3/README.md).
Fortsätt till
[Modul 11](../../11-MCPServerHandsOnLabs/README.md), eller gå tillbaka till
[översikten över modul 10](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->