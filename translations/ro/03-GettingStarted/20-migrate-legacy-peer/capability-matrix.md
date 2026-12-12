# Matricea capabilităților: ce demonstrează fiecare limbaj

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Această pagină arată ce `2026-07-28` comportamente MCP demonstrează acest curs în fiecare
limbaj și cum. Fiecare celulă este una dintre următoarele:

- **Testat**: un test din CI-ul exemplului exercită comportamentul și eșuează din
  motivul corect. Celula numește testul.
- **Se așteaptă să nu fie acceptat**: SDK-ul fixat nu oferă funcția. Aceasta este o
  limitare cunoscută, nu o eroare.
- **Neimplementat**: cursul nu are un exemplu pentru această pereche. Celula indică
  motivul.
- **NEVERIFICAT**: există un exemplu sau un fragment de cod, dar niciun test din acest depozit
  nu execută comportamentul. Celula indică motivul.

Go este doar o coloană de referință. Cursul nu are o secțiune despre Go, deci nicio celulă Go nu este
evaluată. Consultați notele de referință pentru [Go și Ruby](cards/reference-go-ruby.md).

Ultima verificare: 2026-12-05, în raport cu versiunile fixate în [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 cu adaptorul Node 2.1.2, C# 2.4.1, Java
2.2.0 și Rust `rmcp` 3.12.1. Toate celulele „Testat” au trecut într-o rulare CI locală pentru exemple
din 2026-12-04 și 2026-12-05.

> [!IMPORTANT]
> Această matrice nu garantează toate celulele. API-ul modern din Java 2.2.0 nu acceptă Tasks,
> două endpointuri Foundry găzduite nu atestă o revizie wire, iar
> cursul nu are un modul Go. Recalibrați această pagină numai în raport cu o revizie MCP stabilă
> etichetată.

## Protocol de bază

| Comportament | Python | TypeScript | C# | Java | Rust | Go (de referință) |
| --- | --- | --- | --- | --- | --- | --- |
| Transcriere wire comună în nouă pași: descoperire, `_meta`, `-32022`, `tools/list` ca prima solicitare modernă, identitate opțională | Testat: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) cu `solution/python` | Testat: `npm test` rulează `test_transcript.py` cu `solution/typescript` | Testat: `test_transcript.py` cu `solution/dotnet` | Testat: `test_transcript.py` cu `solution/java` | Testat: `test_transcript.py` cu `solution/rust` | Doar referință |
| Mânere fără stare legate de apelant între replici (M1) | Testat: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Testat: același script prin `npm test` | Testat: același script cu `solution/dotnet` | Testat: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Testat: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Doar referință |
| Verificarea versiunii per solicitare prin stdio (M2) | Testat: `17 test_protocol.py` | Testat, cu o soluție alternativă etichetată: SDK 2.4.0 `serveStdio` verifică doar prima solicitare. Consultați [fișa TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Testat: `17 test_protocol.py` | Testat: `17 test_protocol.py` | Testat: `17 test_protocol.py` | Doar referință |
| Clientul SDK fixează revizia (`ProtocolVersion`, rezultat structurat nullable, conținut adnotat) | Testat: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Testat: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Testat: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | NEVERIFICAT: fișa Java arată clientul modern, dar există teste doar pentru server și clientul URL | Testat: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Doar referință |
| Compatibilitate de rezervă cu peer-uri vechi, protecție împotriva retrogradării silențioase, nesuportat versus eșuat (lecția 3.20) | Testat: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 de teste, inclusiv verificări de dovezi la distanță cu dată | Testat: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` cazuri, inclusiv o eroare de permisiune care nu declanșează niciodată retrogradarea și un răspuns invalid `structuredContent` | Testat: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 verificări; SDK-ul revine la alternativa de rezervă la o eroare de sondare stdio `-32010` astfel, wrapperul de laborator o refuză | Testat: [`solution/java`](solution/java/README.md), 19 teste JUnit pentru API-ul modern din SDK 2.2.0; nu există revenire automată, deci retrogradarea este explicită și opțională, iar un client strict eșuează în mod vizibil | Testat: [`solution/rust`](solution/rust/README.md), 13 `cargo test` cazuri; `Discover` refuză `-32010`, `Auto` revine la alternativa de rezervă | Doar referință |
| Conformitatea upstream, `0.2.0-alpha.12` la `c37eec8` | Testat: 32 de scenarii obligatorii pentru clientul SDK și controale negative pentru ambele roluri în [`conformance.yml`](../../../../.github/workflows/conformance.yml). Dispozitivul de testare de referință trece 37 de/37 de scenarii obligatorii pentru server fără o configurație de referință; aceasta nu certifică serverul canonic pentru coșul de teste, care păstrează 29 de verificări etichetate `not implemented in lesson scope`. [Un mock din dispozitivul de testare al clientului este explicit vechi](../../.github/conformance/README.md#sdk-client-and-negative-client) | Neimplementat: în mod intenționat există un singur limbaj canonic | Neimplementat: în mod intenționat există un singur limbaj canonic | Neimplementat: în mod intenționat există un singur limbaj canonic | Neimplementat: în mod intenționat există un singur limbaj canonic | Doar referință |

## Modele de interacțiune

| Comportament | Python | TypeScript | C# | Java | Rust | Go (de referință) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, ID de solicitare nou, stare opacă asociată (M7) | Testat: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Testat: `npm test` rulează `18 test_protocol.py` | Testat: `18 test_protocol.py` cu `solution/dotnet` | Neimplementat: exemplul Java 3.18 este doar un client în modul URL | Neimplementat: nu există exemplu Rust 3.18; [fișa Rust](cards/rust.md) numește tipurile de răspuns compatibile cu MRTR | Doar referință |
| Necunoscut `resultType` respins; absența înseamnă complet doar pentru peer-urile anterioare (M8) | Testat: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Neimplementat | Neimplementat | Testat: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) rescrie unul `resultType` | Neimplementat | Doar referință |
| Elaborare în modul URL: destinație exactă, consimțământ, fără preîncărcare, reîncercare pentru rezultat (m11) | Testat: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Neimplementat | Neimplementat | Testat (compatibilitate între clienți): `UrlClientTest` și `parity_check.py` | Neimplementat | Doar referință |
| `subscriptions/listen`: confirmare, filtru, reabonare, fără redare; progres pe fluxul apelului (M4, M9) | Testat: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Neimplementat: cerința solicită TS sau Python | Neimplementat | Neimplementat | Neimplementat | Doar referință |
| Cache privat între contexte de autorizare; `listChanged` invalidează o singură dată (m5) | Testat: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Testat: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Neimplementat | Neimplementat | Neimplementat | Doar referință |

## Extensii

| Comportament | Python | TypeScript | C# | Java | Rust | Go (de referință) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Stabil) cu o soluție de rezervă bazată pe text | Neimplementat | Testat: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Neimplementat | Neimplementat | Neimplementat | Doar referință |
| Tasks (Beta): opțional, interogare periodică, `tasks/update`, anulare, asociere cu apelantul, repornire (M6) | Testat: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Neimplementat | Testat: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) cu `ModelContextProtocol.Extensions.Tasks` | Se așteaptă să nu fie acceptat: API-ul modern din Java SDK 2.2.0 nu acceptă Tasks | Neimplementat | Doar referință |
| Negocierea extensiei, cu și fără extensie (m1) | Testat: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Neimplementat | Testat: `SelfTest.cs` | Se așteaptă să nu fie acceptat: nicio extensie Java nu este testată | Neimplementat | Doar referință |
| Evenimente (Beta) opțional | Testat: `test_events.py` | Neimplementat | Neimplementat | Neimplementat | Neimplementat | Doar referință |
| Autorizare gestionată de întreprindere și acreditările clientului (Stabil) | Testat: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testat: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), doar contractul de bază | Neimplementat | Neimplementat | Neimplementat | Doar referință |

## Transport, gateway și autorizare

| Comportament | Python | TypeScript | C# | Java | Rust | Go (de referință) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` să corespundă corpului; `400` cu `-32020` (m4) | Testat: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Testat: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Neimplementat | Neimplementat | Neimplementat | Doar referință |
| Antetele proiectate nu autorizează niciodată; refuzul domeniului și autentificarea suplimentară | Testat: `test_gateway.py` | Testat: `gateway.test.ts` | Neimplementat | Neimplementat | Neimplementat | Doar referință |
| Contextul de urmărire W3C de-a lungul saltului (m2) | Testat: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testat: `gateway.test.ts` | Neimplementat | Neimplementat | Neimplementat | Doar referință |
| RFC 9207 `iss` verificare înaintea solicitării tokenului (m7) | Testat: `test_gateway.py` teste de autentificare suplimentară; `test_enterprise_auth.py` | Testat: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Neimplementat | Neimplementat | Neimplementat | Doar referință |
| CIMD mai întâi, DCR ca soluție de rezervă pentru compatibilitate (D4, m8) | Testat: `test_enterprise_auth.py` teste de înregistrare | Testat: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Neimplementat | Neimplementat | Neimplementat | Doar referință |

## Observații la distanță

La data de **2026-12-05, 01:47 UTC**, Python `mcp==2.3.0` a observat endpointul public Microsoft
Learn. Capturile [datate și pașii de reproducere](remote-observations/README.md)
separă o sondare modernă eșuată de o conexiune veche selectată explicit.

| Comportament la distanță | Dovezi și stare |
| --- | --- |
| Iulie `server/discover` | Observat ca nesuportat: HTTP 200 conținea `-32601`. Clientul strict a refuzat retrogradarea; suportul din iulie nu a fost stabilit. |
| Inițializare veche și listarea catalogului | Observat: o conexiune separată a negociat **2025-06-18** și a listat trei instrumente publice. Nu a fost apelat niciun instrument. |
| Autorizare, abonamente, extensii și executarea instrumentelor | NEVERIFICAT: doar metadate; capabilitățile anunțate nu au fost exercitate. |
| Endpointuri Foundry Toolbox găzduite | NEVERIFICAT: nu s-au folosit endpointuri de proiect sau acreditări. [3.16](../16-foundry-toolbox/README.md) și [Foundry toolbox 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) își păstrează rezervele; clienții lor folosesc dispozitive locale de testare în CI. |
| Inspector, VS Code și alte gazde interactive | NEVERIFICAT prin această observație: folosește clientul Python SDK, nu acele gazde. |

Verificările locale `RemoteObservationTests` verifică aceste capturi fără a contacta
Microsoft Learn, inclusiv o afirmație negativă care nu dovedește nici măcar luna iulie
suport. Un endpoint găzduit se poate schimba independent de SDK-ul său sau de aceste
instantanee; nu transformați o observație într-o garanție de protocol.

## Cum să actualizați această pagină

1. Adăugați sau modificați o celulă numai dacă există un test rulat de CI-ul eșantionului sau un motiv declarat
   NEVERIFICAT.
2. Înregistrați data și versiunile SDK pe care le-ați verificat.
3. Dacă un SDK adaugă o funcționalitate care era **considerată neacceptată**, modificați celula
   numai după ce un test trece.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->