# Matice schopností: co jednotlivé jazyky prokazují

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tato stránka ukazuje, které `2026-07-28` chování MCP tento kurz prokazuje v jednotlivých
jazycích a jak. Každá buňka spadá do jedné z těchto kategorií:

- **Otestováno**: test ve vzorovém CI ověřuje dané chování a selže ze
  správného důvodu. Buňka uvádí název testu.
- **Očekávaná nepodporovaná funkce**: připnutá verze SDK tuto funkci nenabízí. Jde o
  známé omezení, nikoli o selhání.
- **Není implementováno**: kurz pro tuto dvojici nemá žádný vzor. Buňka uvádí
  důvod.
- **NEOVĚŘENO**: existuje vzor nebo úryvek kódu, ale žádný test v tomto úložišti
  dané chování nespouští. Buňka uvádí důvod.

Go slouží pouze jako referenční sloupec. Kurz nemá studijní část pro Go, takže žádná buňka Go není
hodnocena. Viz poznámky k referencím pro [Go a Ruby](cards/reference-go-ruby.md).

Naposledy ověřeno 2026-12-05 podle připnutých verzí v [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 s adaptérem Node 2.1.2, C# 2.4.1, Java
2.2.0 a Rust `rmcp` 3.12.1. Všechny buňky označené „Otestováno“ prošly při místním běhu vzorového CI
2026-12-04 a 2026-12-05.

> [!IMPORTANT]
> Tato matice nezaručuje pokrytí každé buňky. Moderní API Java 2.2.0 nepodporuje Tasks,
> dva hostované koncové body Foundry nepotvrzují revizi protokolu a
> kurz nemá modul Go. Tuto stránku znovu ověřujte pouze vůči označené stabilní
> revizi MCP.

## Základní protokol

| Chování | Python | TypeScript | C# | Java | Rust | Go (reference) |
| --- | --- | --- | --- | --- | --- | --- |
| Sdílený devítikrokový přepis komunikace: zjišťování, `_meta`, `-32022`, `tools/list` jako první moderní požadavek, identita nepovinná | Otestováno: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) vůči `solution/python` | Otestováno: `npm test` běží `test_transcript.py` vůči `solution/typescript` | Otestováno: `test_transcript.py` vůči `solution/dotnet` | Otestováno: `test_transcript.py` vůči `solution/java` | Otestováno: `test_transcript.py` vůči `solution/rust` | Pouze reference |
| Bezstavové handly vázané na volajícího napříč replikami (M1) | Otestováno: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Otestováno: stejný skript přes `npm test` | Otestováno: stejný skript vůči `solution/dotnet` | Otestováno: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Otestováno: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Pouze reference |
| Kontrola verze při každém požadavku přes stdio (M2) | Otestováno: `17 test_protocol.py` | Otestováno, s označeným náhradním postupem: SDK 2.4.0 `serveStdio` kontroluje pouze první požadavek. Viz kartu [TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Otestováno: `17 test_protocol.py` | Otestováno: `17 test_protocol.py` | Otestováno: `17 test_protocol.py` | Pouze reference |
| Klient SDK připíná revizi (`ProtocolVersion`, strukturovaný výstup s možnou hodnotou null, anotovaný obsah) | Otestováno: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Otestováno: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Otestováno: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | NEOVĚŘENO: karta Java ukazuje moderního klienta, ale testy má pouze server a klient URL | Otestováno: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Pouze reference |
| Záložní režim pro staršího peeru, ochrana proti tichému snížení úrovně, nepodporované versus neúspěšné (lekce 3.20) | Otestováno: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 testů včetně kontrol vzdálených důkazů s datem | Otestováno: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` případy včetně chyby oprávnění, která nikdy nepřejde na záložní režim, a chybného `structuredContent` | Otestováno: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 kontrol; SDK přechází na záložní režim při chybě sondy stdio `-32010` proto ji obalová vrstva laboratoře odmítá | Otestováno: [`solution/java`](solution/java/README.md), 19 testů JUnit pro moderní API SDK 2.2.0; bez automatického záložního režimu, takže snížení úrovně vyžaduje výslovný souhlas a přísný klient nahlásí chybu | Otestováno: [`solution/rust`](solution/rust/README.md), 13 `cargo test` případy; `Discover` odmítá `-32010`, `Auto` přechází na záložní režim | Pouze reference |
| Shoda s upstreamem, `0.2.0-alpha.12` v `c37eec8` | Otestováno: 32 povinných scénářů klienta SDK a negativních kontrol pro obě role v [`conformance.yml`](../../../../.github/workflows/conformance.yml). Referenční přípravek projde 37/37 povinných scénářů serveru bez základního testu; tím se nepotvrzuje kanonický server basket, který si ponechává 29 kontrol označených `not implemented in lesson scope`. [Jedna maketa klientského testovacího prostředí je výslovně starší](../../.github/conformance/README.md#sdk-client-and-negative-client) | Není implementováno: záměrně jeden kanonický jazyk | Není implementováno: záměrně jeden kanonický jazyk | Není implementováno: záměrně jeden kanonický jazyk | Není implementováno: záměrně jeden kanonický jazyk | Pouze reference |

## Vzory interakce

| Chování | Python | TypeScript | C# | Java | Rust | Go (reference) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, nové ID požadavku, neprůhledný vázaný stav (M7) | Otestováno: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Otestováno: `npm test` běží `18 test_protocol.py` | Otestováno: `18 test_protocol.py` vůči `solution/dotnet` | Není implementováno: vzor Java 3.18 je pouze klient v režimu URL | Není implementováno: žádný vzor Rust 3.18; [karta Rust](cards/rust.md) uvádí typy odpovědí podporující MRTR | Pouze reference |
| Neznámá `resultType` odmítnuta; nepřítomnost znamená dokončení pouze u starších peerů (M8) | Otestováno: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Není implementováno | Není implementováno | Otestováno: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) přepíše jednu `resultType` | Není implementováno | Pouze reference |
| Vyžádání v režimu URL: přesné cílové umístění, souhlas, žádné přednačítání, opakování pokusu kvůli výsledku (m11) | Otestováno: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Není implementováno | Není implementováno | Otestováno (shoda klientů): `UrlClientTest` a `parity_check.py` | Není implementováno | Pouze reference |
| `subscriptions/listen`: potvrzení, filtr, opětovné naslouchání, žádné přehrání; průběh v datovém proudu volání (M4, M9) | Otestováno: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Není implementováno: zadání vyžaduje TS nebo Python | Není implementováno | Není implementováno | Není implementováno | Pouze reference |
| Soukromá mezipaměť napříč kontexty autorizace; `listChanged` zneplatní se jednou (m5) | Otestováno: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Otestováno: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Není implementováno | Není implementováno | Není implementováno | Pouze reference |

## Rozšíření

| Chování | Python | TypeScript | C# | Java | Rust | Go (reference) |
| --- | --- | --- | --- | --- | --- | --- |
| Aplikace MCP (Stabilní) s textovou záložní variantou | Není implementováno | Otestováno: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Není implementováno | Není implementováno | Není implementováno | Pouze reference |
| Úlohy (Beta): volitelný souhlas, dotazování, `tasks/update`, zrušení, vazba na volajícího, restart (M6) | Otestováno: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Není implementováno | Otestováno: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) s `ModelContextProtocol.Extensions.Tasks` | Očekávaná nepodporovaná funkce: moderní API Java SDK 2.2.0 nepodporuje Tasks | Není implementováno | Pouze reference |
| Vyjednávání rozšíření s rozšířením i bez něj (m1) | Otestováno: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Není implementováno | Otestováno: `SelfTest.cs` | Očekávaná nepodporovaná funkce: žádný test rozšíření v Javě | Není implementováno | Pouze reference |
| Události (Beta) volitelné | Otestováno: `test_events.py` | Není implementováno | Není implementováno | Není implementováno | Není implementováno | Pouze reference |
| Autorizace spravovaná podnikovou organizací a přihlašovací údaje klienta (Stabilní) | Otestováno: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Otestováno: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), pouze základní kontrakt | Není implementováno | Není implementováno | Není implementováno | Pouze reference |

## Přenos, brána a autorizace

| Chování | Python | TypeScript | C# | Java | Rust | Go (reference) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` odpovídají tělu; `400` s `-32020` (m4) | Otestováno: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Otestováno: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Není implementováno | Není implementováno | Není implementováno | Pouze reference |
| Promítnuté hlavičky neopravňují k přístupu; zamítnutí rozsahu a zvýšení oprávnění | Otestováno: `test_gateway.py` | Otestováno: `gateway.test.ts` | Není implementováno | Není implementováno | Není implementováno | Pouze reference |
| Kontext trasování W3C přes celý přenos (m2) | Otestováno: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Otestováno: `gateway.test.ts` | Není implementováno | Není implementováno | Není implementováno | Pouze reference |
| RFC 9207 `iss` kontrola před požadavkem na token (m7) | Otestováno: `test_gateway.py` testy zvýšení oprávnění; `test_enterprise_auth.py` | Otestováno: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Není implementováno | Není implementováno | Není implementováno | Pouze reference |
| Nejprve CIMD, DCR jako záložní varianta kvůli kompatibilitě (D4, m8) | Otestováno: `test_enterprise_auth.py` registrační testy | Otestováno: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Není implementováno | Není implementováno | Není implementováno | Pouze reference |

## Vzdálená pozorování

Dne **2026-12-05 v 01:47 UTC**, Python `mcp==2.3.0` pozoroval veřejný koncový bod Microsoftu
Learn. Záznamy [s datovanými zachycenými přenosy a reprodukcí](remote-observations/README.md)
odlišují neúspěšnou moderní sondu od výslovně zvoleného staršího připojení.

| Vzdálené chování | Důkazy a stav |
| --- | --- |
| Červenec `server/discover` | Pozorována nepodporovaná funkce: HTTP 200 obsahovalo `-32601`. Přísný klient odmítl snížení úrovně; podpora v červenci nebyla potvrzena. |
| Starší inicializace a výpis katalogu | Pozorováno: samostatné připojení vyjednalo **2025-06-18** a vypsalo tři veřejné nástroje. Žádný nástroj nebyl zavolán. |
| Autorizace, odběry, rozšíření a spouštění nástrojů | NEOVĚŘENO: pouze metadata; deklarované schopnosti nebyly vyzkoušeny. |
| Hostované koncové body Foundry Toolbox | NEOVĚŘENO: nebyl použit žádný koncový bod projektu ani přihlašovací údaje. [3.16](../16-foundry-toolbox/README.md) a [Foundry toolbox 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) zachovávají si svá omezení; jejich klienti v CI používají místní přípravky. |
| Inspector, VS Code a další interaktivní hostitelé | Toto pozorování NEOVĚŘUJE: používá klienta Python SDK, nikoli tyto hostitele. |

Místní `RemoteObservationTests` ověřují tyto záznamy bez kontaktování
Microsoft Learn, včetně záporného tvrzení, které samo o sobě nedokazuje červencovou
podporu. Hostovaný endpoint se může měnit nezávisle na svém SDK nebo těchto
snímcích; nepovyšujte pozorování na záruku protokolu.

## Jak tuto stránku aktualizovat

1. Buňku přidejte nebo změňte pouze na základě testu, který spouští sample CI, nebo s uvedeným
   důvodem UNVERIFIED.
2. Zaznamenejte datum a verze SDK, které jste ověřili.
3. Pokud SDK přidá funkci, která byla **Očekávaně nepodporovaná**, změňte buňku
   až po úspěšném testu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->