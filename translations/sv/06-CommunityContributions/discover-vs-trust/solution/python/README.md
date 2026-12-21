# Upptäckt är inte detsamma som tillit i Python

> Den här lektionen riktar sig till [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Validera en lokal registerlista, lås verktygsdefinitionerna som en person har godkänt,
och behåll verktygsutdata som citerade data. Läs [labböversikten](../../README.md)
först.

## Förkunskaper och konfiguration

Använd Python 3.13.17. I den här katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/Linux aktiverar du med `source .venv/bin/activate` i stället. Den enda
låsta versionen är MCP SDK 2.3.0. Schemakontrollen använder `jsonschema`, som SDK:t
redan installerar.

## Kör

```powershell
python -W error client.py
```

Klienten validerar de tre listningarna i `fixtures`, startar `server.py` över
stdio tre gånger och skriver ut en JSON-rapport. Jämför den med
[förväntad utdata](../../README.md#run-the-lab).

Det valfria momentet är Beta och frivilligt. Varje körning startar fixturen på en ledig
`127.0.0.1` port och stoppar den sedan:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Filer

| Fil | Syfte |
| --- | --- |
| `trust_gate.py` | Validering av listning, avstämning av paket, tillåtelselistan nycklad efter ursprung, hashning av definitioner, verktygsspärren och citerad utdata |
| `server.py` | fixturen. Kör den med `MCPServer` eller `--variant trusted` över stdio. För det valfria momentet `--variant changed` betjänar den på `loopback_http` med en AI Catalog och ett Server Card. `127.0.0.1` Genomgången med tre körningar |
| `client.py` | Hämtning och validering av Beta-momentets kort samt jämförelse med |
| `server_card.py` | Kör det valfria momentet för en kortvariant `server/discover` |
| `server_card_elective.py` | Värdprogrammets spärr för Skills-momentet: manifestkontroller, ursprungsbundna godkännanden, verifierade läsningar vid behov och |
| `skill_gate.py` | beviljar `allowed-tools` Tre registrerade |
| `fixtures/skills.json` | ögonblicksbilder: betrodd, en tillagd fil och en ändrad beskrivning `skills/list` De 37 offline-testerna |
| `test_discover_vs_trust.py` | En giltig listning, en ogiltig, en med fel namnrymd och lokala paketmetadata med dess |
| `fixtures/` | markör `mcp-name` De låsta register- och Server Card-schemana, deras licenser och |
| `schema/` | med URL:er, commits och SHA-256-hashar [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) Verifiera |

## Förvänta dig 37 godkända tester. Du kan också köra dem med

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Testerna använder inget nätverk utöver
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

och inga autentiseringsuppgifter, och fixturen `127.0.0.1` skriver aldrig någonstans. De flesta ansluter till en server i processen. Det valfria momentets
tester startar HTTP-fixturen på en ledig loopback-port, och testerna för det dokumenterade skriptet
kör
och `client.py` som underprocesser med `server_card_elective.py` varningar behandlade som fel.
Testklass

| Vad den bevisar | Den giltiga listningen godkänns. Den ogiltiga listningen klarar inte det låsta schemat, och listningen med fel namnrymd underkänns på grund av namnrymd och ägarskap. Snarlika namnrymder, paket som inte stämmer, felaktiga npm- eller OCI-markörer, versionsintervall och ändrade schemabyte nekas. |
| --- | --- |
| `ListingTests` | Ett upptäckt verktyg kan inte anropas förrän det finns på tillåtelselistan. |
| `DiscoveryIsNotPermissionTests` | ger inte godkännande. Godkännandet följer den konfigurerade ursprungsadressen, inte `readOnlyHint` En oförändrad definition godkänns. En ändrad beskrivning, ett nytt verktyg eller en ändring som bara gäller annoteringar blockeras tills en person godkänner den. Ändrad utdata och injicerad text förblir citerade data med sitt ursprung. `serverInfo`. |
| `ToolPoisoningTests` | Beta-momentet: ett korrekt kort matchar |
| `ServerCardElectiveTests` | och beviljar ingenting, ett avvikande kort förlorar mot `server/discover` , ett ogiltigt kort klarar inte schemat, vanlig HTTP utanför loopback nekas, och en katalogpost behöver exakt en av `server/discover`eller `url` Båda skripten körs med `data`. |
| `DocumentedScriptsTests` | , skriver inget till stderr och skriver ut nyckelresultaten. `-W error`Gå tillbaka till |

labböversikten [labböversikten](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->