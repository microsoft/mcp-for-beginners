# Skapa MCP-arbetsflöden med Microsoft Foundry Toolkit

Föregående lektion i utbildningsvägen: [Modul 07: Lärdomar från tidig användning](../07-LessonsfromEarlyAdoption/README.md).
Tillämpa dess MCP-begrepp på en webbläsaragent, en väderserver och ett
auktoriserat Git-/redigerararbetsflöde.
Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Det här är en **medelsvår** utökning av nybörjarspåret. Gå först igenom de
tidigare lektionerna om MCP-klienter, servrar och verktyg. Varje labb tar
**45–90 minuter**, utöver installation av programvara, nedladdningar och eventuell
molnprovisionering. Labbarna bygger på varandra; Inspector-sidan är en
valfri referens som används i labb 2–4.

En **agent** är ett program som använder en modell och verktyg för att utföra en
uppgift. Värden **kör** agenten, en MCP- **klient** ansluter den till en
**server**, och servern tillhandahåller funktioner som verktyg. Ett verktyg utför
en åtgärd; en resurs tillhandahåller data; en prompt ger en återanvändbar meddelandemall
En **distribution** är den namngivna instansen av en modell hos din leverantör.
Till exempel är Python-agenten i webbläsarlabben värden, `mcp.Client` är klienten
och webbläsaradaptern är servern.
**stdio** ansluter en lokal klient och server via standard in och standard ut.
Streamable HTTP använder i stället HTTP-förfrågningar; `127.0.0.1` är datorns aktuella
loopback-adress, inte en offentlig nätverksadress.

## Utbildningsväg

| Labb | Det här får du lära dig | Körbart exempel |
| --- | --- | --- |
| [1: Utforska modeller och agenter](lab1/README.md) | Jämför distributioner, utforma promptar och identifiera värd-/klient-/servergränsen | Ingen MCP-server i den här övningen som bara använder gränssnittet |
| [2: Anslut en webbläsaragent](lab2/README.md) | Upptäck verktyg, automatisera Chromium och översätt verktygsanrop till en modellleverantör | [Webbläsaradapter och agent](lab2/code/README.md) |
| [3: Skapa en väderserver](lab3/README.md) | Publicera typade verktyg, resurser och promptar; felsök stdio och HTTP | [Väderexempel](lab3/code/weather_mcp/README.md) |
| [4: Automatisera ett utvecklingsarbetsflöde](lab4/README.md) | Auktorisera GitHub-kloning och start av redigeraren; testa utan externa skrivåtgärder | [Git-/redigerarexempel](lab4/code/github_mcp_server/README.md) |

Den ursprungliga [workshopvideon](https://youtu.be/r34Csn3rkeQ) och skärmbilderna
är från tiden före den här migreringen. Använd den incheckade koden och kommandona i stället för att
återskapa gamla Toolkit-mallfiler.

## Versioner och förutsättningar

Den reproducerbara baslinjen är CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, och valfria Inspector **2.18.0** med Node.js **26.14.0 LTS**.
De låsta versionerna för modellleverantören och webbläsarbiblioteket är testade versioner som finns tillgängliga,
inte påståenden om att det är de senast publicerade paketen.

Installera Python och Git först. Installera VS Code för de visuella övningarna,
Python-tillägget och Python Debugger-tillägget samt
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot är valfritt. Inga Azure-resurser eller autentiseringsuppgifter behövs för de
vanliga webbläsar-/och väderflödena eller de automatiserade testerna.

**Microsoft Foundry** är det aktuella produktnamnet. Etiketterna i Toolkit-gränssnittet och
tillgängligheten för leverantörer beror på tilläggsversionen och kontot. Ett modell-
distributionsnamn hör till din resurs; ersätt det inte med ett modellnamn från
en gammal skärmbild. Den valfria agenten använder
[Azure OpenAI i Microsoft Foundry Models v1-API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
på `/openai/v1/`, inte den avvecklade GitHub Models-slutpunkten eller ett daterat förhandsvisnings-API.

## Installera och testa hela modulen

Kör dessa PowerShell-kommandon från den här katalogen. En kort sökväg till den virtuella miljön
undviker Windows gamla gräns för maximal sökvägslängd i `pywin32` beroendet.
Använd en ny miljö i stället för att återanvända en annan projekttolksmiljö.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Förvänta dig ett testantal som inte är noll och inga fel. Agentens standardkörning startar
Chromium, navigerar till en medföljande sida och skriver ut `resultType: "complete"` med
`structuredContent.title` lika med `MCP browser lesson`. Den anropar ingen modell.
På macOS/och Linux använder du `python3`, en kort sökväg som `/tmp/mcp10-env`och den
miljöns `bin/python`; Playwrights systemförutsättningar för Linux kan kräva
`python -m playwright install --with-deps chromium`.

De incheckade låsfilerna registrerar exakta beroendeversioner och hashar. Som ett
alternativ till pip kan du installera uv **0.13.10** och köra:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Det här är lektioner som körs från källkoden, inte installerade Python-distributioner. Om en
paketvärd inte är tillgänglig använder du en godkänd spegel eller löser TLS-
problemet; inaktivera inte certifikatverifieringen. Se
[Inspector-installation](inspector/README.md) för en valfri väg för att bygga från källkod.

### Ändra beroenden

Håll `pyproject.toml`, `uv.lock`, och `requirements.lock` synkroniserade. Efter en
avsiktlig ändring av beroenden använder du den dokumenterade uv-versionen för att generera om
båda låsfilerna från den här katalogen:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

Uppdatera versionsbaslinjen ovan vid behov. Valideringsarbetsflödet för Sample
kontrollerar att manifestet stämmer överens med `uv.lock` och att de hashkontrollerade
kraven motsvarar en fryst export. Därefter testar det båda dokumenterade installations-
vägarna i separata, rena miljöer, inklusive testerna för den lokala HTTP-klient-/servern
och webbläsaragentens standardflöde med en lokal sida. Kontrollerna
verifierar inte valfri åtkomst till live-modeller, Azure-inloggning eller externa GitHub-skrivåtgärder.

## Förstå anslutningen

I de här exemplen kan klienten genom upptäckt ta reda på serverns identitet,
versioner som stöds och funktioner. Klienten använder
`Client(..., mode="2026-07-28")` följt av
`client.session.send_discover("2026-07-28")`, validerar det typade svaret
och använder det. Detta kringgår den syntetiska upptäcktscachen som fylls av
läget med uttrycklig version. Det kontrollerar den annonserade versionen och återgår aldrig
till `initialize`. SDK 2.3.0 hanterar versions-, klientfunktions-
och identitetsmetadata per förfrågan, HTTP- `Mcp-Method`/`Mcp-Name` rubriker, serveridentitet,
cacheanvisningar och `resultType`. Varje HTTP-förfrågan är fristående;
exemplen använder inte `Mcp-Session-Id`, återupptagbar SSE eller implicit anslutningstillstånd.

Testerna använder SDK-rutter för verktyg, resurser och promptar. De använder
syntetiskt väder, ett tillfälligt lokalt Git-arkiv, ett fångat redigeraranrop
och simulerade leverantörssvar. De skapar inga GitHub-arkiv, öppnar ingen redigerare,
distribuerar inte till Azure och medför inga modellkostnader.

## Anslut och distribuera säkert

Föredra stdio för skrivbordsverktyg. HTTP binds enbart till `127.0.0.1`; dess Host-/Origin-tillåtelselista
är aktiverad. En agent som körs i molnet kan inte nå din lokala loopback-adress.
HTTP-servrarna i labben har ingen autentisering och är inte produktions-
tjänster. Exponera dem inte via offentliga tunnlar och ändra inte bindningsadressen
till `0.0.0.0` som en genväg.

Implementera TLS, MCP-auktorisering med målgruppsbundna token,
verktygsbehörigheter per användare, en uttrycklig tillåtelselista för ursprung, kvoter, tidsgränser
och isolerade arbetare i produktion. Vidarebefordra inte leverantörsuppgifter till MCP-servrar och
acceptera inte server-/sidtext som behörighet att utföra ändringar. Läs igenom
[MCP:s bästa säkerhetspraxis](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
före distribution.

## Felsökning

- Om `python --version` inte är 3.13.17 installerar du den versionen och återskapar
  miljön innan du installerar låsfilen.
- Om Chromium inte är installerat kör du kommandot `playwright install chromium` igen
  med samma `$python` tolk som du använder för att köra agenten.
- Om port 3001 redan används stoppar du den andra servern innan du startar
  nästa server, eller anger `PORT` och uppdaterar klientens URL.
- Om `server/discover` får timeout kontrollerar du Python-versionen, miljön och
  serverfelen. Körningen har inte lyckats förrän upptäckten har slutförts.
- Ett test som använder en testfixtur visar inte att en live-leverantör, GitHub-kloning
  eller skrivbordsvärd fungerar. Följ varje labbs valfria live-steg separat.

## Nästa steg

Börja med [Labb 1](lab1/README.md). Fortsätt till
[Modul 11: Praktiska labbar med MCP-servrar](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->