# Matricea capabilităților: ce demonstrează fiecare limbaj

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Această pagină arată care `2026-07-28` comportamente MCP sunt demonstrate de acest curs în fiecare
limbaj și cum. Fiecare celulă este una dintre următoarele:

- **Testat**: un test din CI-ul exemplului exercită comportamentul și eșuează din
  motivul corect. Celula indică testul.
- **Se așteaptă să nu fie acceptat**: SDK-ul fixat nu oferă funcționalitatea. Aceasta este o
  limitare cunoscută, nu un eșec.
- **Neimplementat**: cursul nu are niciun exemplu pentru această pereche. Celula indică
  motivul.
- **NEVERIFICAT**: există un exemplu sau un fragment de cod, dar niciun test din acest depozit
  nu execută comportamentul. Celula indică motivul.

Go este inclus doar ca referință. Cursul nu are un parcurs pentru Go, așadar nicio celulă Go nu este
evaluată. Consultă notele de referință pentru [Go și Ruby](cards/reference-go-ruby.md).

Verificat ultima dată la 2026-12-05 în raport cu versiunile fixate în [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 cu adaptorul Node 2.1.2, C# 2.4.1, Java
2.2.0 și Rust `rmcp` 3.12.1. Toate celulele „Testat” au trecut într-o rulare CI locală a exemplelor
la 2026-12-04 și 2026-12-05.

> [!IMPORTANT]
> Această matrice nu garantează fiecare celulă. API-ul modern din Java 2.2.0 nu acceptă Tasks,
> două endpointuri Foundry găzduite nu atestă o revizie wire, iar
> cursul nu are un modul Go. Recalibrează această pagină doar în raport cu o revizie MCP
> stabilă etichetată.

## Protocol de bază

| Comportament | Python | TypeScript | C# | Java | Rust | Go (referință) |
| --- | --- | --- | --- | --- | --- | --- |
| Transcript wire comun în nouă pași: descoperire, `_meta`, `-32022`, `tools/list` ca primă solicitare modernă, identitate opțională | Testat: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) cu `solution/python` | Testat: `npm test` rulează `test_transcript.py` cu `solution/typescript` | Testat: `test_transcript.py` cu `solution/dotnet` | Testat: `test_transcript.py` cu `solution/java` | Testat: `test_transcript.py` cu `solution/rust` | Doar ca referință |
| Handle-uri fără stare, asociate apelantului între replici (M1) | Testat: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Testat: același script prin `npm test` | Testat: același script cu `solution/dotnet` | Testat: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Testat: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Doar ca referință |
| Verificarea versiunii pentru fiecare solicitare pe stdio (M2) | Testat: `17 test_protocol.py` | Testat, cu o soluție de ocolire etichetată: SDK-ul 2.4.0 `serveStdio` verifică doar prima solicitare. Vezi [fișa TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Testat: `17 test_protocol.py` | Testat: `17 test_protocol.py` | Testat: `17 test_protocol.py` | Doar ca referință |
| Clientul SDK fixează revizia (`ProtocolVersion`, ieșire structurată anulabilă, conținut adnotat) | Testat: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Testat: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Testat: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | NEVERIFICAT: fișa Java prezintă clientul modern, dar doar serverul și clientul URL au teste | Testat: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Doar ca referință |
| Fallback pentru peer-uri vechi, protecție împotriva retrogradării silențioase, nesuportat versus eșuat (lecția 3.20) | Testat: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 de teste, inclusiv verificări datate ale dovezilor la distanță | Testat: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` cazuri, inclusiv o eroare de permisiune care nu declanșează niciodată retrogradarea și o solicitare invalidă `structuredContent` | Testat: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 verificări; SDK-ul face fallback la o eroare de sondare `-32010` stdio, așa că învelișul laboratorului îl refuză | Testat: [`solution/java`](solution/java/README.md), 19 teste JUnit pentru API-ul modern din SDK-ul 2.2.0; nu există fallback automat, așadar retrogradarea necesită o opțiune explicită, iar un client strict eșuează cu un mesaj clar | Testat: [`solution/rust`](solution/rust/README.md), 13 `cargo test` cazuri; `Discover` refuză `-32010`, `Auto` face fallback | Doar ca referință |
| Conformitatea cu upstream, `0.2.0-alpha.12` la `c37eec8` | Testat: 32 de scenarii obligatorii pentru clientul SDK și controale negative pentru ambele roluri în [`conformance.yml`](../../../../.github/workflows/conformance.yml). Fixture-ul de referință trece 37 de/37 de scenarii obligatorii pentru server, fără o referință de bază; acest lucru nu certifică serverul canonic pentru setul de teste, care păstrează 29 de verificări etichetate `not implemented in lesson scope`. [Un mock al platformei de testare a clientului este marcat explicit ca vechi](../../.github/conformance/README.md#sdk-client-and-negative-client) | Neimplementat: un singur limbaj canonic, prin concepție | Neimplementat: un singur limbaj canonic, prin concepție | Neimplementat: un singur limbaj canonic, prin concepție | Neimplementat: un singur limbaj canonic, prin concepție | Doar ca referință |

## Modele de interacțiune

| Comportament | Python | TypeScript | C# | Java | Rust | Go (referință) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, ID nou pentru solicitare, stare opacă asociată (M7) | Testat: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Testat: `npm test` rulează `18 test_protocol.py` | Testat: `18 test_protocol.py` cu `solution/dotnet` | Neimplementat: exemplul Java 3.18 este doar un client în modul URL | Neimplementat: nu există exemplu Rust 3.18; [fișa Rust](cards/rust.md) numește tipurile de răspuns compatibile cu MRTR | Doar ca referință |
| Necunoscut `resultType` respins; absența înseamnă complet doar pentru peer-uri mai vechi (M8) | Testat: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Neimplementat | Neimplementat | Testat: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) rescrie unul `resultType` | Neimplementat | Doar ca referință |
| Solicitare de date în modul URL: destinație exactă, consimțământ, fără preîncărcare, reîncercare pentru rezultat (m11) | Testat: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Neimplementat | Neimplementat | Testat (paritate între clienți): `UrlClientTest` și `parity_check.py` | Neimplementat | Doar ca referință |
| `subscriptions/listen`: confirmare, filtru, reabonare, fără redare; progres pe fluxul apelului (M4, M9) | Testat: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Neimplementat: cerința solicită TS sau Python | Neimplementat | Neimplementat | Neimplementat | Doar ca referință |
| Memorie cache privată între contexte de autorizare; `listChanged` invalidează o singură dată (m5) | Testat: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Testat: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Neimplementat | Neimplementat | Neimplementat | Doar ca referință |

## Extensii

| Comportament | Python | TypeScript | C# | Java | Rust | Go (referință) |
| --- | --- | --- | --- | --- | --- | --- |
| Aplicații MCP (Stabil) cu fallback text | Neimplementat | Testat: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Neimplementat | Neimplementat | Neimplementat | Doar ca referință |
| Tasks (Beta): opțional, interogare, `tasks/update`, anulare, asocierea apelantului, repornire (M6) | Testat: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Neimplementat | Testat: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) cu `ModelContextProtocol.Extensions.Tasks` | Se așteaptă să nu fie acceptat: API-ul modern din SDK-ul Java 2.2.0 nu acceptă Tasks | Neimplementat | Doar ca referință |
| Negocierea extensiei cu și fără extensie (m1) | Testat: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Neimplementat | Testat: `SelfTest.cs` | Se așteaptă să nu fie acceptat: nicio extensie Java nu este exercitată | Neimplementat | Doar ca referință |
| Evenimente (Beta) opțional | Testat: `test_events.py` | Neimplementat | Neimplementat | Neimplementat | Neimplementat | Doar ca referință |
| Autorizare gestionată de întreprindere și acreditările clientului (Stabil) | Testat: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testat: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), doar contractul de bază | Neimplementat | Neimplementat | Neimplementat | Doar ca referință |

## Transport, gateway și autorizare

| Comportament | Python | TypeScript | C# | Java | Rust | Go (referință) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` să corespundă corpului; `400` cu `-32020` (m4) | Testat: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Testat: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Neimplementat | Neimplementat | Neimplementat | Doar ca referință |
| Antetele proiectate nu autorizează niciodată; refuzul domeniului de aplicare și autentificarea suplimentară | Testat: `test_gateway.py` | Testat: `gateway.test.ts` | Neimplementat | Neimplementat | Neimplementat | Doar ca referință |
| Contextul de trasare W3C de-a lungul saltului (m2) | Testat: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testat: `gateway.test.ts` | Neimplementat | Neimplementat | Neimplementat | Doar ca referință |
| RFC 9207 `iss` verificare înaintea solicitării tokenului (m7) | Testat: `test_gateway.py` teste pentru autentificarea suplimentară; `test_enterprise_auth.py` | Testat: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Neimplementat | Neimplementat | Neimplementat | Doar ca referință |
| CIMD mai întâi, DCR ca fallback de compatibilitate (D4, m8) | Testat: `test_enterprise_auth.py` teste de înregistrare | Testat: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Neimplementat | Neimplementat | Neimplementat | Doar ca referință |

## Observații la distanță

La **2026-12-05 la 01:47 UTC**, Python `mcp==2.3.0` a observat endpointul public Microsoft
Learn. Capturile [datate și reproducerea](remote-observations/README.md)
disting o sondare modernă eșuată de o conexiune veche selectată explicit.

| Comportament la distanță | Dovezi și stare |
| --- | --- |
| Iulie `server/discover` | S-a observat că nu este acceptat: HTTP 200 conținea `-32601`. Clientul strict a refuzat retrogradarea; suportul din iulie nu a fost stabilit. |
| Inițializare veche și listarea catalogului | S-a observat: o conexiune separată a negociat **2025-06-18** și a listat trei instrumente publice. Nu a fost apelat niciun instrument. |
| Autorizare, abonamente, extensii și executarea instrumentelor | NEVERIFICAT: doar metadate; capabilitățile anunțate nu au fost exercitate. |
| Endpointuri Foundry Toolbox găzduite | NEVERIFICAT: nu s-au folosit endpointuri de proiect sau acreditări. [3.16](../16-foundry-toolbox/README.md) și [caseta de instrumente Foundry 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) își păstrează rezervele; clienții lor folosesc fixture-uri locale în CI. |
| Inspector, VS Code și alte gazde interactive | NEVERIFICAT prin această observație: folosește clientul SDK Python, nu acele gazde. |

Verificările locale `RemoteObservationTests` verifică aceste capturi fără a contacta
Microsoft Learn, inclusiv o afirmație negativă care nici măcar nu dovedește, pentru luna iulie,
suportul. Un endpoint găzduit se poate schimba independent de SDK-ul său sau de aceste
instantanee; nu transformați o observație într-o garanție de protocol.

## Cum se actualizează această pagină

1. Adăugați sau modificați o celulă numai dacă există un test rulat de CI-ul pentru exemple sau un motiv declarat
   ca NEVERIFICAT.
2. Înregistrați data și versiunile fixate ale SDK-urilor pe care le-ați verificat.
3. Dacă un SDK adaugă o funcționalitate care era **preconizată ca neacceptată**, , modificați celula
   numai după ce un test trece.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->