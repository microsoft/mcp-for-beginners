# Modul 07 – valideringsunderlag

**Kontrollerat:** 2026-12-03. **Omfattning:** den engelska källan och det nya lokala Python-exemplet
endast under `07-LessonsfromEarlyAdoption` . Den här dokumentationen intygar inte
andra moduler, översatta kopior, externa servrar eller produktionsdistributioner.

## Resultat

Den ersättande Python-servern och klienten körs mot det officiella
`mcp==2.3.0` paketet. **Nio integrationstester godkändes** efter att de
fastlåsta direktberoendena återställts i en ny miljö. De testar faktiska
stdio-underprocesser och råa moderna förfrågningar, inte ett simulerat SDK.

De tre affärsscenarierna är illustrativa. Tidigare påståenden om kundresultat
och regelefterlevnad saknade stöd i belägg i
artiklarna och har tagits bort. Faktiska kundresultat är fortfarande **EJ VERIFIERADE**.

## Belägg för resultat och ersättningar

Länkarna till originalkällorna nedan är låsta till den granskade baslinjen,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`, inte till en föränderlig gren.

| Resultat | Ursprungliga belägg | Åtgärd och belägg |
| --- | --- | --- |
| 07-01: Användare och numeriska resultat utan källhänvisning | [Stödresultat](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) påstår 30 % lägre kostnader och 45 % bättre konsekvens; [finansresultatet](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) påstår 40 % snabbare driftsättningar. Ingen studie, kundhänvisning, datamängd eller mätmetod anges för dessa siffror. | **EJ VERIFIERAT**, inte uppmätta resultat. [README.md](README.md) anger nu att scenarierna är påhittade, behåller lärdomarna inom respektive område och beskriver hur resultaten skulle kunna mätas. Inga ersättande prestationssiffror anges. |
| 07-02: Python-fragmentet är inte ett körbart exempel med det officiella SDK:t | [De ursprungliga importer och hanterare](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) använder `modelcontextprotocol.create_server`, `ServerConfig`, och odefinierade programhanterare. I den rena miljön med det officiella SDK:t `find_spec("modelcontextprotocol")` returnerade `None`; `mcp.server.mcpserver.MCPServer` importerades utan fel. | Ersatt med [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) och [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), baserade på [det officiella registreringsexemplet](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), samt faktiska stdio-tester. |
| 07-03: Vårdfragmentet och försäkran om regelefterlevnad saknar körbart underlag | [Det ursprungliga C# fragmentet](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) använder `MCPHostClient`, `EncryptionLevel.Medical`, och `HIPAACompliantAuthProvider` utan en paket-/projektimplementering, och påstår sedan fullständig HIPAA-efterlevnad. | Ersatt med ett kört syntetiskt verktyg för vårdreferenser. Klinisk användbarhet och regelefterlevnad är fortfarande **EJ VERIFIERADE**; ingen klinisk eller juridisk bedömning har utförts. Inget påstående görs om att det borttagna fragmentet kompilerades. |
| 07-04: Finansfragmentet saknar en körbar implementering | [Det ursprungliga Java-fragmentet](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) refererar till `org.mcp`, `SOCCompliantAccessControl`, och programspecifika providrar utan källkod eller byggmanifest. | Ersatt med avgränsad decimalaritmetik via MCP. Tester omfattar ett känt resultat, noll/fullständiga sannolikheter och återhämtning, maximal exponering, avrundning av halva cent och ogiltig indata. Java-kompilering av det gamla fragmentet är **EJ VERIFIERAD**; det fanns inget komplett Java-projekt i den här modulen. |
| 07-05: Återskapade Playwright- och Azure-exempel är inte körbara utgivarimplementeringar | [Den ursprungliga webbläsarkoden](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) använder `createServer` från `modelcontextprotocol`; [Azure-avsnittet](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) beskriver hanterad värdtjänst och en `mcp.microsoft.com/v1` anpassad resurs utan implementering. | Ersatt med länkar till utgivarnas källor och konkreta försöksgränser. Källan för [Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) anger det faktiska paketet. Källan för [Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) skiljer tjänsteverktyg från fjärrvärdtjänster. Ingen av de externa implementeringarna kördes. |
| 07-06: Installationsanvisningarna innehåller felaktiga paket och inaktuella råd om värdmiljöer | [Den ursprungliga leverantörsguiden](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) hänvisar VS Code-konfigurationen till `settings.json`; raderna 278, 319 och 338 innehåller gamla paketnamn för MarkItDown, Playwright och Dev Box. | [Den reviderade guiden](microsoft-mcp-servers.md) länkar till aktuell vägledning för värdmiljöer och låsta utgivarbelägg. De korrekta dokumenterade identiteterna är Python `markitdown-mcp`, npm `@playwright/mcp`och den som listas i katalogen `@microsoft/devbox-mcp`. Installationen är **EJ VERIFIERAD**; olåsta kommandon för installation med ett klick togs bort i stället för att tyst ersättas. |
| 07-07: Det gamla Foundry-kommandot är inte vägledning för den aktuella tjänsten | [Den ursprungliga Foundry-installationen](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) installerar den experimentella Git-baserade implementeringen. | Utgivarens [meddelande](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) markerar uttryckligen informationen som inaktuell och hänvisar läsare till en fjärrförhandsversion. Guiden behåller nu den skillnaden. Förhandsversionens tillgänglighet och protokollstöd är fortfarande **EJ VERIFIERADE**. |
| 07-08: Beskrivningar av externa servrar överdriver kompatibilitet och resultat | [Den ursprungliga översikten](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) påstår verklig effekt utan mätningar; [webbläsaranekdoten](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) påstår att ett genererat test klarades vid första körningen utan en körbar artefakt. | Varje extern integration har nu en uttrycklig **EJ VERIFIERAD** protokoll-/och körningsgräns. Källbeskrivningar är inte resultat från upptäckt, säkerhetscertifieringar eller uppmätta belägg för produktivitet. Hänvisningen till den otillgängliga SQL-bloggen och saknade anekdotiska belägg har tagits bort. |

Detta är resultat om dokumentation och reproducerbarhet för exempel. Den här dokumentationen
publicerar inte privat sårbarhetsinformation och gör inte anspråk på att vara en uttömmande
säkerhetsbedömning.

## Källor och versionskontroller

Den [senaste specifikationsadressen](https://modelcontextprotocol.io/specification/latest)
omdirigerades till `2026-07-28.md` under den här granskningen. Den
[versionshanterade ändringsloggen](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
definierar de tillståndslösa förfrågningar, den funktion för upptäckt, resultatmetadata, cachefält och
ändringar av felkoder som testerna använder.

Den officiella Python SDK-taggen `v2.3.0` kunde hämtas via GitHubs API för Git-referenser
till incheckningen `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
Det installerade paketet rapporterade version `2.3.0`. Länkar till källor för registrering, promptar,
upptäckt och tillämpning finns i [exemplets README](samples/python/README.md).
Domänfixturerna och formeln är ursprunglig undervisningskod.

Beskrivningarna av externa funktioner kontrollerades mot följande utgivarkällor:

| Utgivarens kodarkiv | Granskad version | Källa |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Katalog](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) och [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Avvecklingsmeddelande](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Beskrivningarna av Dev Box, SQL och Microsoft 365 Agents Toolkit tillskrivs
Microsofts katalog, inte en granskning av deras implementeringar.
Inget påstående görs om att någon av de tio externa integrationerna har körts.

## Återskapa de lokala kontrollerna

Från lagringsplatsens rot i PowerShell:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

Vid den dokumenterade körningen placerades den virtuella miljön i sessionens artefakt-
lagring i stället för att checkas in i lagringsplatsen. Kommandona använde den
miljöns absoluta Python-körbara fil; den relativa sökvägen ovan är
motsvarande arbetsflöde för bidragsgivare.

| Kontroll | Observerat resultat |
| --- | --- |
| Körmiljö | Windows x64, CPython `3.13.17` |
| Återställning av beroenden i ny miljö | Avslutningskod 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Avslutningskod 0; `No broken requirements found.` |
| Python-kompilering | Avslutningskod 0 |
| Pytest | Avslutningskod 0; `9 passed` |
| Dokumenterad klient | Avslutningskod 0; observerade fält nedan |
| Markdown-lintning | Avslutningskod 0; CLI `0.24.2`, motor `0.42.2` |

Observerade klientfält (utdrag, inte hela utdata):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

De [integrationstesterna](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) visar:

- Faktisk upptäckt från servern med cachelagring inaktiverad, följt av typade
  kontroller av funktioner, verktyg, resurser och promptar.
- Båda supportämnena och markörerna för mänsklig granskning, den fasta vårdfixturen
  och `"12.00"` resultatet för förväntad förlust.
- Fem finansiella gränsfall, inklusive noll/och fullständiga förlustgränser, maximal
  exponering och avrundning uppåt vid halva cent.
- Uttryckliga fel för okända/resurser, saknade fixture-argument och fjorton ogiltiga
  finansiella värden, inklusive icke-ändliga, negativa och utanför intervallet liggande värden,
  för hög precision, fel typ, vetenskaplig notation och avslutande radbrytning.
- Saknad JSON-RPC för resurs `-32602`.
- Den fullständiga dokumenterade klienten som en separat process.
- Rå stdio-upptäckt och listningar **utan initialisering**, obligatoriska resultat
  och cachefält, metadata för serveridentitet samt en version som inte stöds `-32022`.

De råa förfrågningarna är oberoende av serialiseringen i högnivåklienten.
Detta är inte en uttömmande testning av protokollöverensstämmelse.

## Oberoende kontroll med Inspector CLI

Den 2026-12-03 rapporterade det officiella Inspector CLI version `2.17.0` och
listade och anropade den nya serverns verktyg utan fel i **modernt** läge.
Den skrivskyddade utcheckningen av källkoden verifierades vid
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js rapporterade `v26.14.0`. Detta är belägg för det **CLI som byggts från källkod**,
inte det publicerade npm-paketet, webbläsargränssnittet eller en granskning av Inspector-trädet.

Båda anropen avslutades med noll som avslutningskod. `tools/list` returnerade tre verktyg:
`lookup_support_article`, `get_training_case`, och `estimate_demo_expected_loss`.
Anropet `estimate_demo_expected_loss` returnerade `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, och `formula_version="demo-el-v1"`.

Kommandona nedan använder samma Python-miljö som ovan. Ange `$node` som
Node-körbar fil, `$inspector` som
`clients\cli\build\index.js`från källkodens bygge, och `$artifacts` som en befintlig privat tillfällig
katalog som innehåller `inspector-client.json` med `{}`. Konfiguration och tillstånd förblir
i den tillfälliga katalogen, inte i en annan användares Inspector-konfiguration.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` bevarar decimalindata som strängar i stället för att förlita sig på
nyckel-/värdekonvertering. Varje kommando startar en egen stdio-serverprocess.
Den dokumenterade körningen sparade de fullständiga JSON-resultatfilerna samt motsvarande
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, och
`module07-inspector-loss.stderr.log` i sessionens artefaktlagring. De tolkade
resultaten kontrollerades så att de innehöll exakt tre verktyg och ett lyckat, syntetiskt
resultat för förväntad förlust på `"12.00"`.

Detta tillför belägg från en annan klient endast för den lokala servern. Det verifierar inte
externa integrationer, HTTP, arbetsflöden i gränssnittet eller fullständig protokollöverensstämmelse.

## Begränsningar och fortlöpande validering

**EJ VERIFIERAT:** HTTP-transport och headers, fjärrbaserad OAuth-/auktorisering, moln-
driftsättning, arbetsflöden i webbläsare, EHR-/och databasintegrationer, provideranrop,
klinisk effektivitet, riskmodellens giltighet, regelefterlevnad, externa serverversioner,
körning utanför Windows och andra körningsversioner än CPython
`3.13.17`. Inget av detta krävdes av eller testades i de lokala fixturtesterna.

Beroendena är direkta versionslåsningar, inte en fullständig transitiv låsfil.
Framtida pakettillgänglighet och framtida rena återställningar kräver nya belägg.
Att dessa kontroller godkänns visar inte att framtida versioner är aktuella eller säkra.

Valideringskontraktet består av `requirements-test.txt`, pytest-
kommandot ovan och det dokumenterade klientkommandot. Det lämnades till
den samordnande ägaren av rotens CI; den här ändringen begränsad till modulen ändrar inte rotens arbetsflöden
och gör inte anspråk på att dessa arbetsflöden har körts.

Engelska ändringar som kräver normal automatisk omöversättning:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, och
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Inga filer under `translations/` eller `translated_images/` ändrades.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->