# Matrika zmogljivosti: kaj dokazuje posamezni jezik

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ta stran prikazuje, katera `2026-07-28` vedenja MCP ta tečaj dokazuje v posameznem
jeziku in kako. Vsaka celica je ena od naslednjih možnosti:

- **Preizkušeno**: preizkus v vzorčnem CI preverja vedenje in se iz ustreznega
  razloga ne uspe. Celica navaja preizkus.
- **Pričakovano nepodprto**: pripeti SDK ne ponuja te funkcije. To je
  znana omejitev, ne napaka.
- **Ni implementirano**: tečaj nima vzorca za ta par. Celica navaja
  razlog.
- **NEPREVERJENO**: obstaja vzorec ali izsek, vendar noben preizkus v tem repozitoriju
  ne izvaja tega vedenja. Celica navaja razlog.

Go je samo referenčni stolpec. Tečaj nima sklopa za Go, zato nobena celica za Go ni
ocenjena. Glejte [referenčne opombe za Go in Ruby](cards/reference-go-ruby.md).

Zadnji pregled 2026-12-05 glede na pripete različice v [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 z adapterjem Node 2.1.2, C# 2.4.1, Java
2.2.0 in Rust `rmcp` 3.12.1. Vse celice z oznako »Preizkušeno« so prestale lokalni vzorec CI
zagonoma 2026-12-04 in 2026-12-05.

> [!IMPORTANT]
> Ta matrika ne zagotavlja vseh celic. Sodobni API Java 2.2.0 ne podpira opravil
> dve gostovani končni točki Foundry ne potrjujeta različice protokola, tečaj pa
> nima modula za Go. To stran ponovno umerite samo glede na označeno stabilno
> različico MCP.

## Osnovni protokol

| Vedenje | Python | TypeScript | C# | Java | Rust | Go (referenca) |
| --- | --- | --- | --- | --- | --- | --- |
| Skupni devetstopenjski prepis komunikacije: odkrivanje, `_meta`, `-32022`, `tools/list` kot prva sodobna zahteva, identiteta ni obvezna | Preizkušeno: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) zoper `solution/python` | Preizkušeno: `npm test` deluje `test_transcript.py` zoper `solution/typescript` | Preizkušeno: `test_transcript.py` zoper `solution/dotnet` | Preizkušeno: `test_transcript.py` zoper `solution/java` | Preizkušeno: `test_transcript.py` zoper `solution/rust` | Samo referenčno |
| Brezstanjskim ročajem, vezanim na klicatelja v vseh replikah (M1) | Preizkušeno: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Preizkušeno: isti skript prek `npm test` | Preizkušeno: isti skript zoper `solution/dotnet` | Preizkušeno: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Preizkušeno: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Samo referenčno |
| Preverjanje različice za vsako zahtevo prek stdio (M2) | Preizkušeno: `17 test_protocol.py` | Preizkušeno z označeno obvodno rešitvijo: SDK 2.4.0 `serveStdio` preverja samo prvo zahtevo. Glejte [kartico TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Preizkušeno: `17 test_protocol.py` | Preizkušeno: `17 test_protocol.py` | Preizkušeno: `17 test_protocol.py` | Samo referenčno |
| Odjemalec SDK pripne različico (`ProtocolVersion`, ničelni strukturirani izhod, vsebina z opombami) | Preizkušeno: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Preizkušeno: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Preizkušeno: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | NEPREVERJENO: kartica Java prikazuje sodobnega odjemalca, vendar imajo preizkuse samo strežnik in odjemalec URL | Preizkušeno: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Samo referenčno |
| Preklop na starejšo različico za staro vrstniško napravo, zaščita pred tihim znižanjem različice, nepodprto v primerjavi z neuspešnim (lekcija 3.20) | Preizkušeno: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 preizkusov, vključno s preverjanji oddaljenih dokazov z datumi | Preizkušeno: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` primerov, vključno z napako dovoljenja, ki nikoli ne sproži znižanja različice, in napačno `structuredContent` | Preizkušeno: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 preverjanj; SDK preklopi na starejšo različico ob napaki pri sondiranju stdio `-32010` zato jo ovoj laboratorijske vaje zavrne | Preizkušeno: [`solution/java`](solution/java/README.md), 19 preizkusov JUnit za sodobni API SDK 2.2.0; samodejnega preklopa na starejšo različico ni, zato je znižanje izrecna možnost, strogi odjemalec pa glasno sporoči napako | Preizkušeno: [`solution/rust`](solution/rust/README.md), 13 `cargo test` primerov; `Discover` zavrne `-32010`, `Auto` preklopi na starejšo različico | Samo referenčno |
| Skladnost z izvorno implementacijo, `0.2.0-alpha.12` pri `c37eec8` | Preizkušeno: 32 zahtevanih scenarijev odjemalca SDK in negativni kontrolni primeri za obe vlogi v [`conformance.yml`](../../../../.github/workflows/conformance.yml). Referenčna testna priprava prestane 37/37 zahtevanih strežniških scenarijev brez izhodiščne vrednosti; to ne potrjuje kanoničnega strežnika košarice, ki ohranja 29 preverjanj z oznako `not implemented in lesson scope`. [En ponaredek odjemalskega testnega ogrodja je izrecno podedovan](../../.github/conformance/README.md#sdk-client-and-negative-client) | Ni implementirano: po zasnovi obstaja en kanonični jezik | Ni implementirano: po zasnovi obstaja en kanonični jezik | Ni implementirano: po zasnovi obstaja en kanonični jezik | Ni implementirano: po zasnovi obstaja en kanonični jezik | Samo referenčno |

## Vzorci interakcije

| Vedenje | Python | TypeScript | C# | Java | Rust | Go (referenca) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, nov ID zahteve, neprosojno vezano stanje (M7) | Preizkušeno: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Preizkušeno: `npm test` deluje `18 test_protocol.py` | Preizkušeno: `18 test_protocol.py` zoper `solution/dotnet` | Ni implementirano: vzorec Java 3.18 je samo odjemalec v načinu URL | Ni implementirano: vzorca Rust 3.18 ni; [kartica Rust](cards/rust.md) navaja odzivne tipe, ki upoštevajo MRTR | Samo referenčno |
| Neznano `resultType` zavrnjeno; odsotnost pomeni, da je končano, samo za starejše vrstniške naprave (M8) | Preizkušeno: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Ni implementirano | Ni implementirano | Preizkušeno: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) prepiše enega `resultType` | Ni implementirano | Samo referenčno |
| Izzivanje v načinu URL: natančen cilj, soglasje, brez vnaprejšnjega pridobivanja, ponovni poskus za izid (m11) | Preizkušeno: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Ni implementirano | Ni implementirano | Preizkušeno (ujemanje odjemalcev): `UrlClientTest` in `parity_check.py` | Ni implementirano | Samo referenčno |
| `subscriptions/listen`: potrditev, filter, ponovna naročitev, brez ponovnega predvajanja; napredek v toku klica (M4, M9) | Preizkušeno: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Ni implementirano: navodila zahtevajo TS ali Python | Ni implementirano | Ni implementirano | Ni implementirano | Samo referenčno |
| Zasebni predpomnilnik v različnih kontekstih avtorizacije; `listChanged` razveljavi enkrat (m5) | Preizkušeno: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Preizkušeno: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Ni implementirano | Ni implementirano | Ni implementirano | Samo referenčno |

## Razširitve

| Vedenje | Python | TypeScript | C# | Java | Rust | Go (referenca) |
| --- | --- | --- | --- | --- | --- | --- |
| Aplikacije MCP (Stabilno) z besedilno nadomestno možnostjo | Ni implementirano | Preizkušeno: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Ni implementirano | Ni implementirano | Ni implementirano | Samo referenčno |
| Opravila (Beta): izrecna vključitev, poziv, `tasks/update`, preklic, vezava na klicatelja, ponovni zagon (M6) | Preizkušeno: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Ni implementirano | Preizkušeno: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) z `ModelContextProtocol.Extensions.Tasks` | Pričakovano nepodprto: sodobni API Java SDK 2.2.0 ne podpira opravil | Ni implementirano | Samo referenčno |
| Dogovarjanje o razširitvi z razširitvijo in brez nje (m1) | Preizkušeno: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Ni implementirano | Preizkušeno: `SelfTest.cs` | Pričakovano nepodprto: noben preizkus razširitev Java ne izvaja | Ni implementirano | Samo referenčno |
| Dogodki (Beta) izbirno | Preizkušeno: `test_events.py` | Ni implementirano | Ni implementirano | Ni implementirano | Ni implementirano | Samo referenčno |
| Avtorizacija, upravljana v podjetju, in poverilnice odjemalca (Stabilno) | Preizkušeno: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Preizkušeno: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), samo osnovna pogodba | Ni implementirano | Ni implementirano | Ni implementirano | Samo referenčno |

## Prenos, prehod in avtorizacija

| Vedenje | Python | TypeScript | C# | Java | Rust | Go (referenca) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` ujemajo z vsebino; `400` z `-32020` (m4) | Preizkušeno: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Preizkušeno: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Ni implementirano | Ni implementirano | Ni implementirano | Samo referenčno |
| Projicirane glave nikoli ne avtorizirajo; zavrnitev obsega in dodatno preverjanje pristnosti | Preizkušeno: `test_gateway.py` | Preizkušeno: `gateway.test.ts` | Ni implementirano | Ni implementirano | Ni implementirano | Samo referenčno |
| Kontekst sledenja W3C prek vmesnega koraka (m2) | Preizkušeno: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Preizkušeno: `gateway.test.ts` | Ni implementirano | Ni implementirano | Ni implementirano | Samo referenčno |
| RFC 9207 `iss` preverjanje pred zahtevo za žeton (m7) | Preizkušeno: `test_gateway.py` preizkusi dodatnega preverjanja pristnosti; `test_enterprise_auth.py` | Preizkušeno: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Ni implementirano | Ni implementirano | Ni implementirano | Samo referenčno |
| Najprej CIMD, DCR kot združljiva nadomestna možnost (D4, m8) | Preizkušeno: `test_enterprise_auth.py` preizkusi registracije | Preizkušeno: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Ni implementirano | Ni implementirano | Ni implementirano | Samo referenčno |

## Oddaljena opažanja

Dne **2026-12-05 ob 01:47 UTC**, je Python `mcp==2.3.0` zaznal javno končno točko Microsoft
Learn. Zajemki z datumom in [ponovitev postopka](remote-observations/README.md)
ločujejo neuspešno sodobno sondiranje od izrecno izbrane podedovane povezave.

| Oddaljeno vedenje | Dokazi in stanje |
| --- | --- |
| Julija `server/discover` | Opaženo nepodprto: HTTP 200 je vseboval `-32601`. Strogi odjemalec je zavrnil znižanje različice; podpora julija ni bila potrjena. |
| Podedovana inicializacija in izpis kataloga | Opaženo: ločena povezava se je dogovorila za **2025-06-18** in izpisala tri javna orodja. Nobeno orodje ni bilo poklicano. |
| Avtorizacija, naročnine, razširitve in izvajanje orodij | NEPREVERJENO: samo metapodatki; oglaševane zmogljivosti niso bile preizkušene. |
| Gostovane končne točke Foundry Toolbox | NEPREVERJENO: projektna končna točka ali poverilnice niso bile uporabljene. [3.16](../16-foundry-toolbox/README.md) in [orodjarna Foundry 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) ohranita pridržke; njuna odjemalca v CI uporabljata lokalne testne priprave. |
| Inspector, VS Code in druga interaktivna gostiteljska okolja | S tem opazovanjem NEPREVERJENO: uporablja odjemalca SDK Python, ne pa teh gostiteljskih okolij. |

Lokalni preizkusi `RemoteObservationTests` preverijo te zajeme brez vzpostavljanja stika z
Microsoft Learn, vključno z negativno trditvijo, ki ne dokazuje julijske
podpore. Gostovana končna točka se lahko spremeni neodvisno od svojega SDK-ja ali teh
posnetkov; opažanja ne predstavljajte kot jamstva protokola.

## Kako posodobiti to stran

1. Celico dodajte ali spremenite samo, če obstaja test, ki ga izvaja vzorčni CI, ali če navedete
   razlog UNVERIFIED.
2. Zabeležite datum in fiksne različice SDK-jev, ki ste jih preverili.
3. Če SDK doda funkcijo, ki je bila **pričakovano nepodprta**, spremenite celico
   šele ko je test uspešno opravljen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->