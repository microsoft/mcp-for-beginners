# Võimekusmaatriks: mida iga keel tõendab

See õppetükk käsitleb [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

See leht näitab, milliseid MCP `2026-07-28` käitumisi see kursus igas
keeles tõendab ja kuidas. Iga lahter on üks järgmistest:

- **Testitud**: näidiskeskkonna CI test kontrollib käitumist ja nurjub
  õigel põhjusel. Lahtris on testi nimi.
- **Eeldatavasti toetamata**: fikseeritud SDK ei paku seda funktsiooni. See on
  teadaolev piirang, mitte tõrge.
- **Pole koostatud**: kursusel pole selle paari näidet. Lahtris on
  põhjus.
- **KONTROLLIMATA**: on näide või koodilõik, kuid selles hoidlas pole testi,
  mis käitumist käivitaks. Lahtris on põhjus.

Go on ainult võrdlusveerg. Kursusel pole Go õpperada, seega Go lahtrite
hindamine puudub. Vaadake [Go ja Ruby võrdlusmärkmeid](cards/reference-go-ruby.md).

Viimati kontrollitud 2026-12-05 failis [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 koos Node-adapteriga 2.1.2, C# 2.4.1, Java
2.2.0 ja Rust `rmcp` 3.12.1. Kõik „Testitud” lahtrid läbisid näidiskeskkonna CI
käivituse 2026-12-04 ja 2026-12-05.

> [!IMPORTANT]
> See maatriks ei taga, et iga lahter oleks kaetud. Java 2.2.0 tänapäevasel API-l puudub Tasksi
> tugi, kaks majutatud Foundry lõpp-punkti ei tõenda traadiprotokolli versiooni ning
> kursusel puudub Go moodul. Selle lehe lähtealuseks tuleb võtta ainult märgendatud stabiilne
> MCP versioon.

## Põhiprotokoll

| Käitumine | Python | TypeScript | C# | Java | Rust | Go (võrdlus) |
| --- | --- | --- | --- | --- | --- | --- |
| Ühine üheksast sammust koosnev traadiprotokolli transkriptsioon: avastamine, `_meta`, `-32022`, `tools/list` esimese tänapäevase päringuna, identiteet valikuline | Testitud: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) versiooniga `solution/python` | Testitud: `npm test` käivitub `test_transcript.py` versiooniga `solution/typescript` | Testitud: `test_transcript.py` versiooniga `solution/dotnet` | Testitud: `test_transcript.py` versiooniga `solution/java` | Testitud: `test_transcript.py` versiooniga `solution/rust` | Ainult võrdluseks |
| Olekuta käepidemed, mis jäävad koopiate vahel päringut teinud helistajaga seotuks (M1) | Testitud: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Testitud: sama skriptiga läbi `npm test` | Testitud: sama skriptiga vastu `solution/dotnet` | Testitud: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Testitud: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Ainult võrdluseks |
| Versiooni kontroll iga stdio-päringu puhul (M2) | Testitud: `17 test_protocol.py` | Testitud, märgistatud lahendusega: SDK 2.4.0 `serveStdio` kontrollib ainult esimest päringut. Vaadake [TypeScripti kaarti](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Testitud: `17 test_protocol.py` | Testitud: `17 test_protocol.py` | Testitud: `17 test_protocol.py` | Ainult võrdluseks |
| SDK klient fikseerib versiooni (`ProtocolVersion`, nullitav struktureeritud väljund, kommenteeritud sisu) | Testitud: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Testitud: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Testitud: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | KONTROLLIMATA: Java kaart näitab tänapäevast klienti, kuid testid on ainult serveril ja URL-kliendil | Testitud: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Ainult võrdluseks |
| Vanema partneri varuvariant, vaikse alandamise kaitse, toetamata ja nurjunud (õppetükk 3.20) | Testitud: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 testi, sealhulgas kuupäevaga kaugvaatluste kontrollid | Testitud: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` juhtumit, sealhulgas loa tõrge, mille korral versiooni ei alandata, ja vigane `structuredContent` | Testitud: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 kontrolli; SDK kasutab stdio puhul varuvariandina `-32010` proovitõrget, seega labori ümbris keeldub sellest | Testitud: [`solution/java`](solution/java/README.md), 19 JUnit-testi SDK 2.2.0 tänapäevasel API-l; automaatset varuvarianti pole, seega on alandamine selgesõnaliselt lubatav ja range klient annab selge vea | Testitud: [`solution/rust`](solution/rust/README.md), 13 `cargo test` juhtumit; `Discover` keeldub `-32010`, `Auto` kasutab varuvarianti | Ainult võrdluseks |
| Ülesvoolu vastavus, `0.2.0-alpha.12` aadressil `c37eec8` | Testitud: 32 nõutud SDK kliendistsenaariumit ja negatiivsed kontrollid mõlema rolli jaoks asukohas [`conformance.yml`](../../../../.github/workflows/conformance.yml). Võrdlusnäidis läbib 37/37 nõutud serveristsenaariumit ilma lähtealuseta; see ei kinnita kanoonilist ostukorvi serverit, millel on endiselt 29 kontrolli märgendiga `not implemented in lesson scope`. [Üks kliendiharnessi makett on selgesõnaliselt pärandvariant](../../.github/conformance/README.md#sdk-client-and-negative-client) | Pole koostatud: vaikimisi üks kanooniline keel | Pole koostatud: vaikimisi üks kanooniline keel | Pole koostatud: vaikimisi üks kanooniline keel | Pole koostatud: vaikimisi üks kanooniline keel | Ainult võrdluseks |

## Koostoime mustrid

| Käitumine | Python | TypeScript | C# | Java | Rust | Go (võrdlus) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, värske päringu ID, läbipaistmatu seotud olek (M7) | Testitud: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Testitud: `npm test` käivitub `18 test_protocol.py` | Testitud: `18 test_protocol.py` vastu `solution/dotnet` | Pole koostatud: Java 3.18 näidis on ainult URL-režiimi klient | Pole koostatud: Rust 3.18 näidist pole; [Rusti kaart](cards/rust.md) kirjeldab MRTR-teadlikke vastusetüüpe | Ainult võrdluseks |
| Tundmatu `resultType` lükatakse tagasi; puudumine tähendab täielikkust ainult varasemate partnerite puhul (M8) | Testitud: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Pole koostatud | Pole koostatud | Testitud: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) kirjutab ühe ümber `resultType` | Pole koostatud | Ainult võrdluseks |
| URL-režiimi esilekutsumine: täpne sihtkoht, nõusolek, eellaadimise puudumine, tulemuse kordusküsimine (m11) | Testitud: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Pole koostatud | Pole koostatud | Testitud (kliendi vastavus): `UrlClientTest` ja `parity_check.py` | Pole koostatud | Ainult võrdluseks |
| `subscriptions/listen`: kinnitus, filter, uuesti kuulama asumine, kordusesituse puudumine; edenemine päringu voos (M4, M9) | Testitud: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Pole koostatud: ülesanne nõuab TS-i või Pythonit | Pole koostatud | Pole koostatud | Pole koostatud | Ainult võrdluseks |
| Privaatne vahemälu eri autoriseerimiskontekstide vahel; `listChanged` kehtetuks muudetakse üks kord (m5) | Testitud: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Testitud: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Pole koostatud | Pole koostatud | Pole koostatud | Ainult võrdluseks |

## Laiendused

| Käitumine | Python | TypeScript | C# | Java | Rust | Go (võrdlus) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Stabiilne) koos tekstilise varuvariandiga | Pole koostatud | Testitud: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Pole koostatud | Pole koostatud | Pole koostatud | Ainult võrdluseks |
| Tasks (Beeta): valikuline lubamine, küsitlemine, `tasks/update`, tühistamine, seos helistajaga, taaskäivitamine (M6) | Testitud: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Pole koostatud | Testitud: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) koos `ModelContextProtocol.Extensions.Tasks` | Eeldatavasti toetamata: Java SDK 2.2.0 tänapäevasel API-l puudub Tasksi tugi | Pole koostatud | Ainult võrdluseks |
| Laienduse läbirääkimine laiendusega ja ilma selleta (m1) | Testitud: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Pole koostatud | Testitud: `SelfTest.cs` | Eeldatavasti toetamata: ükski Java laiendus ei kontrolli | Pole koostatud | Ainult võrdluseks |
| Sündmused (Beeta) valikuline | Testitud: `test_events.py` | Pole koostatud | Pole koostatud | Pole koostatud | Pole koostatud | Ainult võrdluseks |
| Ettevõtte hallatav autoriseerimine ja kliendi mandaadid (Stabiilne) | Testitud: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testitud: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), ainult põhileping | Pole koostatud | Pole koostatud | Pole koostatud | Ainult võrdluseks |

## Transport, lüüs ja autoriseerimine

| Käitumine | Python | TypeScript | C# | Java | Rust | Go (võrdlus) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` vastavad sisule; `400` koos `-32020` (m4) | Testitud: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Testitud: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Pole koostatud | Pole koostatud | Pole koostatud | Ainult võrdluseks |
| Projekteeritud päised ei anna kunagi autoriseerimisõigust; ulatuse keelamine ja kõrgema taseme autentimine | Testitud: `test_gateway.py` | Testitud: `gateway.test.ts` | Pole koostatud | Pole koostatud | Pole koostatud | Ainult võrdluseks |
| W3C jäljekontekst läbi vahendusahela (m2) | Testitud: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testitud: `gateway.test.ts` | Pole koostatud | Pole koostatud | Pole koostatud | Ainult võrdluseks |
| RFC 9207 `iss` kontroll enne loa päringut (m7) | Testitud: `test_gateway.py` kõrgema taseme autentimise testid; `test_enterprise_auth.py` | Testitud: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Pole koostatud | Pole koostatud | Pole koostatud | Ainult võrdluseks |
| Esmalt CIMD, DCR ühilduvuse varuvariandina (D4, m8) | Testitud: `test_enterprise_auth.py` registreerimistestid | Testitud: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Pole koostatud | Pole koostatud | Pole koostatud | Ainult võrdluseks |

## Kaugvaatlused

Kuupäeval **2026-12-05 kell 01:47 UTC**, Python `mcp==2.3.0` vaatles avalikku Microsofti
Learni lõpp-punkti. The [kuupäevaga jäädvustused ja korduskatse](remote-observations/README.md)
eristavad nurjunud tänapäevase proovimise selgesõnaliselt valitud pärandühendusest.

| Kaugkäitumine | Tõendid ja olek |
| --- | --- |
| Juuli `server/discover` | Vaadeldi, et HTTP 200 sisaldas `-32601`. Range klient keeldus versiooni alandamisest; juulikuu tuge ei tuvastatud. |
| Pärandvariandi lähtestamine ja kataloogi loetlemine | Vaadeldi: eraldi ühendus leppis kokku versioonis **2025-06-18** ja loetles kolm avalikku tööriista. Ühtegi tööriista ei kasutatud. |
| Autoriseerimine, tellimused, laiendused ja tööriistade käivitamine | KONTROLLIMATA: ainult metaandmed; reklaamitud võimalusi ei katsetatud. |
| Foundry Toolboxi majutatud lõpp-punktid | KONTROLLIMATA: projekti lõpp-punkti ega mandaate ei kasutatud. [3.16](../16-foundry-toolbox/README.md) ja [5.x Foundry tööriistakast](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) säilitavad oma märkused; nende kliendid kasutavad CI-s kohalikke näidisandmeid. |
| Inspector, VS Code ja muud interaktiivsed hostid | Selle vaatlusega KONTROLLIMATA: see kasutab Python SDK klienti, mitte neid hoste. |

Kohalik `RemoteObservationTests` kontrollib neid jäädvustusi ilma ühendust võtmata
Microsoft Learn, sealhulgas eitav väide, et kumbki ei tõenda juulikuu
tuge. Majutatud lõpp-punkt võib muutuda SDK-st või neist
hetktõmmistest sõltumatult; ära muuda tähelepanekut protokolligarantiiks.

## Kuidas seda lehte värskendada

1. Lisa või muuda lahtrit ainult siis, kui on olemas test, mida näidis-CI käitab, või märgitud
   KINNITAMATA põhjus.
2. Märgi kontrollimise kuupäev ja SDK-de versioonid, mida kontrollisid.
3. Kui SDK-le lisatakse funktsioon, mis oli **eeldatavasti toetamata**, muuda lahtrit
   alles pärast testi edukat läbimist.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->