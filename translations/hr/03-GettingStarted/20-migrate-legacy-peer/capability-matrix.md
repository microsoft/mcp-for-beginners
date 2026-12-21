# Matrica mogućnosti: što dokazuje svaki jezik

Ova lekcija cilja na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ova stranica prikazuje koje MCP `2026-07-28` ponašanje ovaj tečaj dokazuje u svakom
jeziku i kako. Svaka ćelija jedna je od sljedećih:

- **Testirano**: test u oglednom CI-ju provjerava ponašanje i pada iz
  ispravnog razloga. U ćeliji je naveden test.
- **Očekivano nepodržano**: prikvačeni SDK ne nudi tu značajku. To je
  poznato ograničenje, a ne neuspjeh.
- **Nije izrađeno**: tečaj nema ogledni primjer za ovaj par. U ćeliji je naveden
  razlog.
- **NEPROVJERENO**: postoji ogledni primjer ili isječak, ali nijedan test u ovom repozitoriju
  ne izvršava to ponašanje. U ćeliji je naveden razlog.

Go je samo referentni stupac. Tečaj nema Go program, pa se nijedna Go ćelija ne
ocjenjuje. Pogledajte [referentne napomene za Go i Ruby](cards/reference-go-ruby.md).

Zadnja provjera 2026-12-05 prema prikvačenim verzijama u [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 s adapterom za Node 2.1.2, C# 2.4.1, Java
2.2.0 i Rust `rmcp` 3.12.1. Sve ćelije „Testirano” prošle su u lokalnom oglednom CI-ju
pokrenutom 2026-12-04 i 2026-12-05.

> [!IMPORTANT]
> Ova matrica ne jamči svaku ćeliju. Moderni API Java SDK-a 2.2.0 nema podršku za Tasks
> , dvije hostane krajnje točke Foundryja ne potvrđuju verziju protokola, a
> tečaj nema Go modul. Ponovno utvrdite osnovicu ove stranice samo prema označenoj stabilnoj
> verziji MCP-a.

## Osnovni protokol

| Ponašanje | Python | TypeScript | C# | Java | Rust | Go (referentno) |
| --- | --- | --- | --- | --- | --- | --- |
| Zajednički deveterokoračni prijepis komunikacije: otkrivanje, `_meta`, `-32022`, `tools/list` kao prvi moderni zahtjev, neobavezni identitet | Testirano: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) prema `solution/python` | Testirano: `npm test` pokreće se `test_transcript.py` prema `solution/typescript` | Testirano: `test_transcript.py` prema `solution/dotnet` | Testirano: `test_transcript.py` prema `solution/java` | Testirano: `test_transcript.py` prema `solution/rust` | Samo referentno |
| Bezdržavna stanja vezana uz pozivatelja kroz replike (M1) | Testirano: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Testirano: ista skripta prolazi kroz `npm test` | Testirano: ista skripta prema `solution/dotnet` | Testirano: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Testirano: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Samo referentno |
| Provjera verzije po zahtjevu na stdio-u (M2) | Testirano: `17 test_protocol.py` | Testirano, uz označeno zaobilazno rješenje: SDK 2.4.0 `serveStdio` provjerava samo prvi zahtjev. Pogledajte [karticu za TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Testirano: `17 test_protocol.py` | Testirano: `17 test_protocol.py` | Testirano: `17 test_protocol.py` | Samo referentno |
| Klijent SDK-a prikvačuje verziju (`ProtocolVersion`, strukturirani izlaz koji može biti null, anotirani sadržaj) | Testirano: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Testirano: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Testirano: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | NEPROVJERENO: kartica za Java prikazuje modernog klijenta, ali postoje testovi samo za poslužitelj i URL-klijenta | Testirano: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Samo referentno |
| Vraćanje na starijeg ravnopravnog sudionika, zaštita od tihog snižavanja verzije, nepodržano nasuprot neuspjelom (lekcija 3.20) | Testirano: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 testova, uključujući provjere udaljenih dokaza s datumima | Testirano: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` slučajevi, uključujući pogrešku dopuštenja koja nikad ne pokreće vraćanje na stariju verziju te neispravan `structuredContent` | Testirano: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 provjera; SDK se vraća na stariju verziju pri pogrešci `-32010` sondiranja stdio-a pa je laboratorijski omotač odbija | Testirano: [`solution/java`](solution/java/README.md), 19 JUnit testova za moderni API SDK-a 2.2.0; nema automatskog vraćanja na stariju verziju pa je snižavanje verzije izričito omogućeno, a strogi klijent glasno prijavljuje neuspjeh | Testirano: [`solution/rust`](solution/rust/README.md), 13 `cargo test` slučajevi; `Discover` odbija `-32010`, `Auto` vraća se na stariju verziju | Samo referentno |
| Usklađenost s upstreamom, `0.2.0-alpha.12` na `c37eec8` | Testirano: 32 obvezna scenarija klijenta SDK-a i negativne kontrole za obje uloge u [`conformance.yml`](../../../../.github/workflows/conformance.yml). Referentna testna postava prolazi 37/37 obveznih scenarija poslužitelja bez osnovice; time se ne potvrđuje kanonski poslužitelj košarice, koji zadržava 29 provjera označenih kao `not implemented in lesson scope`. [Jedan lažni klijent u testnom okruženju izričito je naslijeđen](../../.github/conformance/README.md#sdk-client-and-negative-client) | Nije izrađeno: po dizajnu postoji samo jedan kanonski jezik | Nije izrađeno: po dizajnu postoji samo jedan kanonski jezik | Nije izrađeno: po dizajnu postoji samo jedan kanonski jezik | Nije izrađeno: po dizajnu postoji samo jedan kanonski jezik | Samo referentno |

## Obrasci interakcije

| Ponašanje | Python | TypeScript | C# | Java | Rust | Go (referentno) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, novi ID zahtjeva, neprozirno vezano stanje (M7) | Testirano: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Testirano: `npm test` pokreće se `18 test_protocol.py` | Testirano: `18 test_protocol.py` prema `solution/dotnet` | Nije izrađeno: Java primjer 3.18 samo je klijent u URL-načinu rada | Nije izrađeno: nema Rust primjera 3.18; [kartica za Rust](cards/rust.md) navodi vrste odgovora svjesne MRTR-a | Samo referentno |
| Nepoznato `resultType` odbacuje se; odsutnost znači dovršeno samo za starije ravnopravne sudionike (M8) | Testirano: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Nije izrađeno | Nije izrađeno | Testirano: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) preoblikuje jedan `resultType` | Nije izrađeno | Samo referentno |
| Dohvat podataka u URL-načinu rada: točno odredište, privola, bez unaprijednog dohvaćanja, ponovni pokušaj radi utvrđivanja ishoda (m11) | Testirano: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Nije izrađeno | Nije izrađeno | Testirano (ujednačenost klijenata): `UrlClientTest` i `parity_check.py` | Nije izrađeno | Samo referentno |
| `subscriptions/listen`: potvrda, filtar, ponovno slušanje, bez ponovne reprodukcije; napredak u toku poziva (M4, M9) | Testirano: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Nije izrađeno: zadatak traži TS ili Python | Nije izrađeno | Nije izrađeno | Nije izrađeno | Samo referentno |
| Privatna predmemorija u kontekstima autorizacije; `listChanged` poništava se jednom (m5) | Testirano: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Testirano: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Nije izrađeno | Nije izrađeno | Nije izrađeno | Samo referentno |

## Proširenja

| Ponašanje | Python | TypeScript | C# | Java | Rust | Go (referentno) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Stabilno) uz zamjenski tekst | Nije izrađeno | Testirano: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Nije izrađeno | Nije izrađeno | Nije izrađeno | Samo referentno |
| Tasks (Beta): uključivanje po izboru, anketiranje, `tasks/update`, otkazivanje, vezivanje uz pozivatelja, ponovno pokretanje (M6) | Testirano: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Nije izrađeno | Testirano: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) s `ModelContextProtocol.Extensions.Tasks` | Očekivano nepodržano: moderni API Java SDK-a 2.2.0 nema podršku za Tasks | Nije izrađeno | Samo referentno |
| Dogovaranje proširenja s proširenjem i bez njega (m1) | Testirano: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Nije izrađeno | Testirano: `SelfTest.cs` | Očekivano nepodržano: nijedno proširenje u Javi nije provjereno | Nije izrađeno | Samo referentno |
| Događaji (Beta) neobvezno | Testirano: `test_events.py` | Nije izrađeno | Nije izrađeno | Nije izrađeno | Nije izrađeno | Samo referentno |
| Autorizacija kojom upravlja tvrtka i vjerodajnice klijenta (Stabilno) | Testirano: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testirano: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), samo temeljni ugovor | Nije izrađeno | Nije izrađeno | Nije izrađeno | Samo referentno |

## Prijenos, pristupnik i autorizacija

| Ponašanje | Python | TypeScript | C# | Java | Rust | Go (referentno) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` podudaraju se s tijelom; `400` s `-32020` (m4) | Testirano: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Testirano: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Nije izrađeno | Nije izrađeno | Nije izrađeno | Samo referentno |
| Projicirana zaglavlja nikad ne daju ovlasti; uskraćivanje opsega i postupno traženje dodatnih ovlasti | Testirano: `test_gateway.py` | Testirano: `gateway.test.ts` | Nije izrađeno | Nije izrađeno | Nije izrađeno | Samo referentno |
| Kontekst praćenja W3C-a preko skoka (m2) | Testirano: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testirano: `gateway.test.ts` | Nije izrađeno | Nije izrađeno | Nije izrađeno | Samo referentno |
| RFC 9207 `iss` provjera prije zahtjeva za token (m7) | Testirano: `test_gateway.py` testovi za postupno traženje dodatnih ovlasti; `test_enterprise_auth.py` | Testirano: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Nije izrađeno | Nije izrađeno | Nije izrađeno | Samo referentno |
| Najprije CIMD, DCR kao rezervna mogućnost za kompatibilnost (D4, m8) | Testirano: `test_enterprise_auth.py` testovi registracije | Testirano: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Nije izrađeno | Nije izrađeno | Nije izrađeno | Samo referentno |

## Udaljena opažanja

Dana **2026-12-05 u 01:47 UTC**, Python `mcp==2.3.0` uočio je javnu krajnju točku Microsoft
Learn. Zabilježeni [snimke s datumom i reprodukcija](remote-observations/README.md)
razdvajaju neuspjelo moderno sondiranje od izričito odabrane naslijeđene veze.

| Udaljeno ponašanje | Dokazi i status |
| --- | --- |
| Srpanj `server/discover` | Uočeno nepodržano: HTTP 200 sadržavao je `-32601`. Strogi klijent odbio je snižavanje verzije; podrška u srpnju nije utvrđena. |
| Naslijeđena inicijalizacija i ispis kataloga | Uočeno: zasebna veza dogovorila je **2025-06-18** i izlistala tri javna alata. Nijedan alat nije pozvan. |
| Autorizacija, pretplate, proširenja i izvršavanje alata | NEPROVJERENO: samo metapodaci; oglašene mogućnosti nisu ispitane. |
| Hostane krajnje točke Foundry Toolboxa | NEPROVJERENO: nisu upotrijebljeni krajnja točka projekta ni vjerodajnice. [3.16](../16-foundry-toolbox/README.md) i [Foundry Toolbox 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) zadržavaju svoja ograničenja; njihovi klijenti u CI-ju upotrebljavaju lokalne testne podatke. |
| Inspector, VS Code i drugi interaktivni hostovi | Ovo opažanje nije provjerilo: upotrebljava se klijent Python SDK-a, a ne ti hostovi. |

Lokalni `RemoteObservationTests` provjerava te snimke bez povezivanja s
Microsoft Learn, uključujući i negativnu tvrdnju koja ne dokazuje srpanjsku
podršku. Hostana krajnja točka može se mijenjati neovisno o svom SDK-u ili ovim
snimkama; nemojte opažanje pretvarati u jamstvo protokola.

## Kako ažurirati ovu stranicu

1. Dodajte ili promijenite ćeliju samo uz test koji pokreće CI uzorka ili uz navedeni
   NEPROVJERENI razlog.
2. Zabilježite datum i verzije SDK-ova koje ste provjerili.
3. Ako SDK doda značajku koja je **Očekivano nije podržano**, promijenite ćeliju
   tek nakon što test prođe.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->