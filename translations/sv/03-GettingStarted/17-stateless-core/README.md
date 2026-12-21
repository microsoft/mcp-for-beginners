# Tillståndslösa förfrågningar och explicita handtag

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skapa en varukorg på server A och lägg sedan till ett dokument på server B. En vanlig
round-robin-gateway växlar mellan förfrågningar utan sticky routing. Varukorgen är
applikationsdata, inte en protokollsession.

## Lärandemål

- Upptäck en server via STDIO och välj en protokollrevision som stöds.
- Skicka oberoende metadata för förfrågningar och motsvarande HTTP-routingheaders.
- Överför ett serverutfärdat handtag mellan anrop och auktorisera varje användning.
- Ersätt Roots med ett tillåtet dokumentargument.
- Observera `resultType`, privata cachetips och versionsfel på wire-nivå.

## Förkunskaper

Slutför [din första server](../01-first-server/README.md) och
[din första klient](../02-client/README.md). Välj en lokal implementation:

| Språk | Körmiljö | Låst SDK-version | Instruktioner |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-lösning](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modulära paket 2.4.0; Node-adapter 2.1.2 | [TypeScript-lösning](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` och ASP.NET Core-integrering 2.4.1 | [C# lösning](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (modernt API) | [Java-lösning](solution/java/README.md) |
| Rust | Rust 1.100.1, edition 2024 | `rmcp` 3.12.1 | [Rust-lösning](solution/rust/README.md) |

Inga molnresurser, modell-API:er eller privata autentiseringsuppgifter krävs. De första
stabila SDK-versionerna med stöd dokumenteras i
[tabellen över lägsta stödda versioner](../../working/mcp-2026-07-28-migration.md#sdk-support).
De här exemplen låser fast de nyare målversionerna från repot i stället för att nedgradera till dessa
och `test_protocol.py` wire-kontroller. Java- och Rust-portarna täcker endast kärn-
`test_transcript.py` utbytet: upptäckt, metadata per förfrågan
, ordnade `_meta`, `-32022`och varukorgshandtaget. Deras README-filer listar vad de inte täcker. `tools/list`,
Deras README-filer listar vad de inte täcker.

## Kör övningen

Följ installationsanvisningarna i mappen för den lösning du valt. Kör klienten först:
den startar en riktig STDIO-server och testar upptäckt i stället för att anta att en
paketversion garanterar kompatibilitet. I HTTP-läge startar du servern i en terminal
och kör klienten med `--url http://127.0.0.1:8017/mcp` i en annan.

HTTP-programmet startar två oberoende MCP-lyssnare och en gateway i en och samma
process. Båda lyssnarna använder ett begränsat applikationslager. Programmet skriver ut:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Klienten skapar en varukorg och skickar dess oförutsägbara `basket_id` till
`add_document` med `document: "guide"`. Utdata innehåller `guide`; Python
skriver också ut `Created on A; continued on B` (ordningen kan kastas om).
Protokolltesterna säkerställer att skapandet och fortsättningen når olika
repliker i alla språk.

Varje HTTP-förfrågan innehåller `Mcp-Method`, `MCP-Protocol-Version`, och för
`tools/call`, `Mcp-Name`. Gatewayen bevarar dessa headers; SDK:n kontrollerar
dem mot JSON-RPC-kuvertet. Metadata innehåller protokollversion, klientens
funktioner och klientinformation i **varje** anrop.

## Viktiga avgränsningar

> [!WARNING]
> De offentliga strängarna `Bearer local-alice` och `Bearer local-bob` är avsedda för undervisning, inte för autentisering i produktion.
> Alla lokala användare som känner till dem kan utge sig för att vara endera identiteten.
> Alla lyssnare binder till loopback, begränsar Host
> och accepterar endast `http` Origin-headers för `localhost` eller `127.0.0.1`.
> Tomma, felaktiga och andra Origins avvisas. Exponera eller tunnla inte
> dessa slutpunkter.

STDIO-processgränsen tillhandahåller den fasta identiteten `local-process`.
Varken `clientInfo` eller ett verktygsargument fastställer identiteten. En okänd
HTTP-autentiseringsuppgift för undervisning avvisas innan SDK-hanteraren anropas.

En varukorg tillhör den som skapade den, upphör att gälla efter fem minuter och innehåller endast
Tänk på
`basket_id` som en anspråksbiljett, inte som en nyckel till någon annans varukorg: den talar om för
servern vilken varukorg du menar, men bevisar inte att du får använda den. Servern
kontrollerar anroparens identitet mot varukorgens ägare vid varje anrop.
`../private.txt`
är inte en sökväg att öppna, utan en okänd nyckel. Upprepade tillägg skapar inte
dubbletter. Lagret rymmer högst 100 aktiva varukorgar och försvinner vid omstart.

Det här är **inte** ett exempel på distribuerad beständig lagring: separata processer skulle
behöva en delad databas med atomär auktorisering och uppdateringar. Skapandet av handtag
är inte idempotent; försök inte blint igen efter ett osäkert svar.

## Observera kompatibilitet, cachelagring och fel

Normala resultat innehåller `resultType: "complete"`. Upptäcktens/listresultat visar
SDK-cachetips; i den här övningen hålls verktygslistor på `ttlMs: 0`,
`cacheScope: "private"`. Den implementerar ingen cache och gör inga anspråk på isolering vid cacheträffar
. Dela aldrig anropsspecifika cachade data bara för att metodens
namn matchar.

Testerna skickar en version som inte stöds i en ny STDIO-process och förväntar sig
`-32022`, och visar sedan en giltig HTTP-förfrågan efter ett versionsavslag.
Python-klienten visar dessutom den här skrivskyddade återhämtningen direkt.
TypeScripts automatiska förhandling tillåter endast `2026-07-28`; C# låser fast den revisionen.
Ingen av dem faller tyst tillbaka på en äldre handskakning.

Samma tester kontrollerar stabil verktygsordning, saknad metadata (`-32602`),
och headers med felaktiga namn (`-32020`), privat ägarskap, otillåtna dokument-
nycklar, upprepade tillägg och de faktiska SDK-klienternas HTTP-metadata. En
transparent testregistrator vidarebefordrar till de riktiga SDK-servrarna; den
ersätter inte en simulerad MCP-server. Separata chunkade förfrågningar går direkt genom
gatewayen utan registratorn. När TypeScript-gatewayen buffrar en förfrågan
tar den bort inkommande framing-headers så att `fetch` nästa hopp kan rama in innehållet.

## Inspector och källproveniens

Använd kommandona för Inspector 2.18.0 i språkets README. Välj uttryckligen modernt läge:
Inspector använder äldre läge som standard. `tools/list` bör visa
`create_basket` och `add_document`; `tools/call create_basket` returnerar ett handtag.
Ett Inspector-kommando startar en ny STDIO-process, så ett handtag överlever inte
mellan separata CLI-anrop. Använd SDK-klienten eller testerna för det flödet.

Källor för API:er som ligger till grund för detta:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` och
  `src/mcp/server/mcpserver/server.py`
  ([version](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([källkod](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([källkod](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Se [versionsreglerna](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
och [registret över föråldrade funktioner](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Dokumenterade körningar och begränsningar finns i [migreringsrapporten](../../working/mcp-2026-07-28-migration.md).

## Vad händer härnäst

Fortsätt med [användarinmatning över flera tur- och returresor](../18-multi-round-trip/README.md),
gå tillbaka till [modulens lärstig](../README.md#your-learning-path), eller studera
[klienter för direkta leverantörsanrop](../03-llm-client/README.md) för modellintegrering.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->