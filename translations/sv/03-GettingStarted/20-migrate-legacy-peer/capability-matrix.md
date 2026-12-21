# Kapabilitetsmatris: vad varje språk verifierar

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Den här sidan visar vilka MCP- `2026-07-28` beteenden kursen verifierar i varje
språk och hur. Varje cell är något av följande:

- **Testat**: ett test i exempel-CI:n testar beteendet och misslyckas av
  rätt anledning. Cellen anger testet.
- **Förväntas saknas**: den låsta SDK-versionen erbjuder inte funktionen. Det är en
  känd begränsning, inte ett fel.
- **Inte implementerat**: kursen har inget exempel för den här kombinationen. Cellen anger
  orsaken.
- **OVERIFIERAT**: det finns ett exempel eller kodavsnitt, men inget test i det här arkivet
  kör beteendet. Cellen anger orsaken.

Go är endast en referenskolumn. Kursen har inget Go-spår, så inga Go-celler har
bedömts. Se [referensanteckningarna om Go och Ruby](cards/reference-go-ruby.md).

Senast kontrollerat 2026-12-05 mot versionerna som anges i [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 med Node-adaptern 2.1.2, C# 2.4.1, Java
2.2.0 och Rust `rmcp` 3.12.1. Alla celler märkta ”Testat” klarade en lokal exempel-CI-
körning 2026-12-04 och 2026-12-05.

> [!IMPORTANT]
> Den här matrisen lovar inte att varje cell täcks. Java 2.2.0:s moderna API saknar stöd
> för Tasks, två hostade Foundry-slutpunkter intygar inte en wire-revision och
> kursen har ingen Go-modul. Grunda om den här sidan endast mot en taggad stabil
> MCP-revision.

## Kärnprotokoll

| Beteende | Python | TypeScript | C# | Java | Rust | Go (referens) |
| --- | --- | --- | --- | --- | --- | --- |
| Delad wire-transkription i nio steg: upptäckt, `_meta`, `-32022`, `tools/list` som den första moderna begäran, identitet valfri | Testat: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) mot `solution/python` | Testat: `npm test` körs `test_transcript.py` mot `solution/typescript` | Testat: `test_transcript.py` mot `solution/dotnet` | Testat: `test_transcript.py` mot `solution/java` | Testat: `test_transcript.py` mot `solution/rust` | Endast referens |
| Tillståndslösa handtag bundna till anroparen mellan repliker (M1) | Testat: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Testat: samma skript via `npm test` | Testat: samma skript mot `solution/dotnet` | Testat: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Testat: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Endast referens |
| Versionskontroll per begäran över stdio (M2) | Testat: `17 test_protocol.py` | Testat, med en märkt lösning: SDK 2.4.0 `serveStdio` kontrollerar endast den första begäran. Se [TypeScript-kortet](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Testat: `17 test_protocol.py` | Testat: `17 test_protocol.py` | Testat: `17 test_protocol.py` | Endast referens |
| SDK-klienten låser revisionen (`ProtocolVersion`, nullbar strukturerad utdata, kommenterat innehåll) | Testat: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Testat: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Testat: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | OVERIFIERAT: Java-kortet visar den moderna klienten, men endast servern och URL-klienten har tester | Testat: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Endast referens |
| Reservlösning för äldre motpart, skydd mot tyst nedgradering, ej stödd kontra misslyckad (lektion 3.20) | Testat: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 tester, inklusive kontroller av daterade fjärrobservationer | Testat: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` fall, inklusive ett behörighetsfel som aldrig leder till nedgradering och ett felaktigt `structuredContent` | Testat: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 kontroller; SDK:n faller tillbaka vid ett fel i stdio- `-32010` probningen, så labbens omslag vägrar den | Testat: [`solution/java`](solution/java/README.md), 19 JUnit-tester för SDK 2.2.0:s moderna API; ingen automatisk reservlösning, så nedgradering kräver ett uttryckligt val och en strikt klient misslyckas tydligt | Testat: [`solution/rust`](solution/rust/README.md), 13 `cargo test` fall; `Discover` vägrar `-32010`, `Auto` faller tillbaka | Endast referens |
| Konformitet uppströms, `0.2.0-alpha.12` vid `c37eec8` | Testat: 32 obligatoriska SDK-klientsituationer och negativa kontroller för båda rollerna i [`conformance.yml`](../../../../.github/workflows/conformance.yml). Referensfixturen klarar 37/37 obligatoriska serversituationer utan en baslinje; detta intygar inte den kanoniska basket-servern, som fortfarande har 29 kontroller märkta `not implemented in lesson scope`. [En mock i klientharnessen är uttryckligen äldre](../../.github/conformance/README.md#sdk-client-and-negative-client) | Inte implementerat: avsiktligt ett kanoniskt språk | Inte implementerat: avsiktligt ett kanoniskt språk | Inte implementerat: avsiktligt ett kanoniskt språk | Inte implementerat: avsiktligt ett kanoniskt språk | Endast referens |

## Interaktionsmönster

| Beteende | Python | TypeScript | C# | Java | Rust | Go (referens) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, nytt begärande-ID, ogenomskinligt bundet tillstånd (M7) | Testat: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Testat: `npm test` körs `18 test_protocol.py` | Testat: `18 test_protocol.py` mot `solution/dotnet` | Inte implementerat: Java 3.18-exemplet är endast en klient i URL-läge | Inte implementerat: inget Rust 3.18-exempel; [Rust-kortet](cards/rust.md) anger de MRTR-medvetna svarstyperna | Endast referens |
| Okänd `resultType` avvisas; om den saknas innebär det endast att tidigare motparter är klara (M8) | Testat: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Inte implementerat | Inte implementerat | Testat: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) skriver om en `resultType` | Inte implementerat | Endast referens |
| Framkallning i URL-läge: exakt destination, samtycke, ingen förhandsläsning, nytt försök för resultatet (m11) | Testat: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Inte implementerat | Inte implementerat | Testat (klientparitet): `UrlClientTest` och `parity_check.py` | Inte implementerat | Endast referens |
| `subscriptions/listen`: bekräfta, filtrera, lyssna igen, ingen återuppspelning; förlopp i anropsströmmen (M4, M9) | Testat: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Inte implementerat: uppgiften efterfrågar TS eller Python | Inte implementerat | Inte implementerat | Inte implementerat | Endast referens |
| Privat cache mellan auktoriseringskontexter; `listChanged` ogiltigförklaras en gång (m5) | Testat: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Testat: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Inte implementerat | Inte implementerat | Inte implementerat | Endast referens |

## Tillägg

| Beteende | Python | TypeScript | C# | Java | Rust | Go (referens) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Stabil) med en textbaserad reservlösning | Inte implementerat | Testat: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Inte implementerat | Inte implementerat | Inte implementerat | Endast referens |
| Tasks (Beta): valfritt, polla, `tasks/update`, avbryt, anroparbindning, omstart (M6) | Testat: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Inte implementerat | Testat: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) med `ModelContextProtocol.Extensions.Tasks` | Förväntas saknas: Java SDK 2.2.0:s moderna API saknar stöd för Tasks | Inte implementerat | Endast referens |
| Förhandling om tillägg med och utan tillägget (m1) | Testat: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Inte implementerat | Testat: `SelfTest.cs` | Förväntas saknas: inget Java-tillägg testar | Inte implementerat | Endast referens |
| Händelser (Beta) valbart | Testat: `test_events.py` | Inte implementerat | Inte implementerat | Inte implementerat | Inte implementerat | Endast referens |
| Företagshanterad auktorisering och klientuppgifter (Stabil) | Testat: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testat: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), endast kärnkontraktet | Inte implementerat | Inte implementerat | Inte implementerat | Endast referens |

## Transport, gateway och auktorisering

| Beteende | Python | TypeScript | C# | Java | Rust | Go (referens) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` matcha brödtexten; `400` med `-32020` (m4) | Testat: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Testat: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Inte implementerat | Inte implementerat | Inte implementerat | Endast referens |
| Projicerade headers ger aldrig behörighet; omfattningsavslag och stegvis starkare autentisering | Testat: `test_gateway.py` | Testat: `gateway.test.ts` | Inte implementerat | Inte implementerat | Inte implementerat | Endast referens |
| W3C-spårningskontext genom hoppet (m2) | Testat: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testat: `gateway.test.ts` | Inte implementerat | Inte implementerat | Inte implementerat | Endast referens |
| RFC 9207 `iss` kontroll före tokenbegäran (m7) | Testat: `test_gateway.py` stegvis starkare autentisering-tester; `test_enterprise_auth.py` | Testat: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Inte implementerat | Inte implementerat | Inte implementerat | Endast referens |
| CIMD först, DCR som reservlösning för kompatibilitet (D4, m8) | Testat: `test_enterprise_auth.py` registreringstester | Testat: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Inte implementerat | Inte implementerat | Inte implementerat | Endast referens |

## Fjärrbaserade observationer

Den **2026-12-05 kl. 01:47 UTC**, Python `mcp==2.3.0` observerade den offentliga Microsoft-
Learn-slutpunkten. De [daterade avbildningarna och reproduktionen](remote-observations/README.md)
skiljer en misslyckad modern probning från en uttryckligen vald äldre anslutning.

| Fjärrbeteende | Belägg och status |
| --- | --- |
| Juli `server/discover` | Observerat som ej stödd: HTTP 200 innehöll `-32601`. Den strikta klienten vägrade nedgradering; stöd i juli fastställdes inte. |
| Äldre initiering och kataloglistning | Observerat: en separat anslutning förhandlade fram **2025-06-18** och listade tre offentliga verktyg. Inget verktyg anropades. |
| Auktorisering, prenumerationer, tillägg och verktygskörning | OVERIFIERAT: endast metadata; annonserade funktioner testades inte. |
| Hostade Foundry Toolbox-slutpunkter | OVERIFIERAT: ingen projekt-slutpunkt eller några autentiseringsuppgifter användes. [3.16](../16-foundry-toolbox/README.md) och [5.x Foundry toolbox](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) har fortfarande sina reservationer; deras klienter använder lokala fixturer i CI. |
| Inspector, VS Code och andra interaktiva värdar | OVERIFIERAT genom den här observationen: den använder Python SDK-klienten, inte dessa värdar. |

Den lokala `RemoteObservationTests` kontrollerar dessa avbildningar utan att kontakta
Microsoft Learn, inklusive ett negativt påstående som varken bevisar juli
stöd. En värdtjänstbaserad slutpunkt kan ändras oberoende av dess SDK eller dessa
ögonblicksbilder; gör inte en observation till en protokollgaranti.

## Så här uppdaterar du den här sidan

1. Lägg till eller ändra en cell endast med ett test som exempel-CI kör, eller ange ett
   OVIFTERAT skäl.
2. Anteckna datumet och de SDK-versioner du kontrollerade.
3. Om ett SDK lägger till en funktion som **Förväntas inte ha stöd**, ändrar cellen
   först efter att ett test har godkänts.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->