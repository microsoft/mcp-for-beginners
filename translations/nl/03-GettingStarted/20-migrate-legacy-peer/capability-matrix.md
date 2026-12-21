# Mogelijkhedenmatrix: wat elke taal aantoont

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Op deze pagina zie je welke MCP `2026-07-28` gedragingen deze cursus in elke
taal aantoont, en hoe. Elke cel is een van de volgende:

- **Getest**: een test in de voorbeeld-CI oefent het gedrag en slaagt om de
  juiste reden. De cel vermeldt de test.
- **Naar verwachting niet ondersteund**: de vastgezette SDK biedt de functie niet. Dat is een
  bekende beperking, geen fout.
- **Niet gebouwd**: de cursus bevat geen voorbeeld voor deze combinatie. De cel vermeldt
  de reden.
- **NIET GECONTROLEERD**: er is een voorbeeld of fragment, maar geen test in deze repository
  voert het gedrag uit. De cel vermeldt de reden.

Go is alleen een referentiekolom. De cursus heeft geen Go-traject, dus geen enkele Go-cel wordt
beoordeeld. Zie de [referentienotities voor Go en Ruby](cards/reference-go-ruby.md).

Laatst gecontroleerd op 2026-12-05 aan de hand van de vastgezette versies in [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 met Node-adapter 2.1.2, C# 2.4.1, Java
2.2.0 en Rust `rmcp` 3.12.1. Alle cellen met ‘Getest’ zijn geslaagd tijdens een lokale voorbeeld-CI-
uitvoering op 2026-12-04 en 2026-12-05.

> [!IMPORTANT]
> Deze matrix garandeert niet dat elke cel is ingevuld. De moderne API van Java 2.2.0 ondersteunt Tasks niet, twee gehoste Foundry-eindpunten
> geven geen attestatie voor een wire-revisie en de
> cursus heeft geen Go-module. Baseer deze pagina alleen opnieuw op een stabiele, getagde
> MCP-revisie.

## Kernprotocol

| Gedrag | Python | TypeScript | C# | Java | Rust | Go (referentie) |
| --- | --- | --- | --- | --- | --- | --- |
| Gedeeld wire-transcript in negen stappen: ontdekking, `_meta`, `-32022`, `tools/list` als eerste moderne aanvraag, identiteit optioneel | Getest: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) tegen `solution/python` | Getest: `npm test` wordt uitgevoerd `test_transcript.py` tegen `solution/typescript` | Getest: `test_transcript.py` tegen `solution/dotnet` | Getest: `test_transcript.py` tegen `solution/java` | Getest: `test_transcript.py` tegen `solution/rust` | Alleen ter referentie |
| Stateloze handles gebonden aan de aanroeper, ook bij replica's (M1) | Getest: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Getest: hetzelfde script via `npm test` | Getest: hetzelfde script tegen `solution/dotnet` | Getest: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Getest: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Alleen ter referentie |
| Versiecontrole per aanvraag via stdio (M2) | Getest: `17 test_protocol.py` | Getest, met een duidelijk aangegeven tijdelijke oplossing: SDK 2.4.0 `serveStdio` controleert alleen de eerste aanvraag. Zie de [TypeScript-kaart](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Getest: `17 test_protocol.py` | Getest: `17 test_protocol.py` | Getest: `17 test_protocol.py` | Alleen ter referentie |
| SDK-client legt de revisie vast (`ProtocolVersion`, nullable gestructureerde uitvoer, geannoteerde inhoud) | Getest: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Getest: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Getest: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | NIET GECONTROLEERD: de Java-kaart toont de moderne client, maar alleen de server en de URL-client hebben tests | Getest: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Alleen ter referentie |
| Terugval bij oude peer, beveiliging tegen stille downgrade, niet ondersteund versus mislukt (les 3.20) | Getest: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 tests, waaronder controles van extern bewijs met datum | Getest: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` gevallen, waaronder een toestemmingsfout die nooit leidt tot een downgrade en een ongeldige `structuredContent` | Getest: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 controles; de SDK valt terug bij een stdio- `-32010` probeerfout, dus de lab-wrapper weigert dit | Getest: [`solution/java`](solution/java/README.md), 19 JUnit-tests voor de moderne API van SDK 2.2.0; geen automatische terugval, dus de downgrade is expliciet opt-in en een strikte client meldt de fout duidelijk | Getest: [`solution/rust`](solution/rust/README.md), 13 `cargo test` gevallen; `Discover` weigert `-32010`, `Auto` valt terug | Alleen ter referentie |
| Conformiteit met upstream, `0.2.0-alpha.12` bij `c37eec8` | Getest: 32 verplichte SDK-clientscenario's en negatieve controles voor beide rollen in [`conformance.yml`](../../../../.github/workflows/conformance.yml). De referentie-fixture slaagt voor 37/37 verplichte serverscenario's zonder baseline; dit certificeert niet de canonieke basketserver, die 29 controles met het label `not implemented in lesson scope`. [Eén mock in de client-harness is expliciet legacy](../../.github/conformance/README.md#sdk-client-and-negative-client) | Niet gebouwd: bewust één canonieke taal | Niet gebouwd: bewust één canonieke taal | Niet gebouwd: bewust één canonieke taal | Niet gebouwd: bewust één canonieke taal | Alleen ter referentie |

## Interactiepatronen

| Gedrag | Python | TypeScript | C# | Java | Rust | Go (referentie) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, nieuwe aanvraag-ID, ondoorzichtige gebonden status (M7) | Getest: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Getest: `npm test` wordt uitgevoerd `18 test_protocol.py` | Getest: `18 test_protocol.py` tegen `solution/dotnet` | Niet gebouwd: het Java-voorbeeld voor 3.18 is alleen een client in URL-modus | Niet gebouwd: geen Rust-voorbeeld voor 3.18; de [Rust-kaart](cards/rust.md) vermeldt de MRTR-bewuste responstypen | Alleen ter referentie |
| Onbekend `resultType` afgewezen; afwezig betekent alleen voor eerdere peers dat alles compleet is (M8) | Getest: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Niet gebouwd | Niet gebouwd | Getest: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) herschrijft er één `resultType` | Niet gebouwd | Alleen ter referentie |
| Elicitatie in URL-modus: exacte bestemming, toestemming, geen vooraf ophalen, opnieuw proberen voor het resultaat (m11) | Getest: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Niet gebouwd | Niet gebouwd | Getest (clientpariteit): `UrlClientTest` en `parity_check.py` | Niet gebouwd | Alleen ter referentie |
| `subscriptions/listen`: bevestiging, filter, opnieuw luisteren, geen herhaling; voortgang op de aanroepstream (M4, M9) | Getest: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Niet gebouwd: de opdracht vraagt om TS of Python | Niet gebouwd | Niet gebouwd | Niet gebouwd | Alleen ter referentie |
| Privécache tussen autorisatiecontexten; `listChanged` wordt één keer ongeldig gemaakt (m5) | Getest: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Getest: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Niet gebouwd | Niet gebouwd | Niet gebouwd | Alleen ter referentie |

## Uitbreidingen

| Gedrag | Python | TypeScript | C# | Java | Rust | Go (referentie) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Stabiel) met een tekstalternatief | Niet gebouwd | Getest: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Niet gebouwd | Niet gebouwd | Niet gebouwd | Alleen ter referentie |
| Tasks (Bèta): opt-in, peilen, `tasks/update`, annuleren, binding aan aanroeper, opnieuw starten (M6) | Getest: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Niet gebouwd | Getest: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) met `ModelContextProtocol.Extensions.Tasks` | Naar verwachting niet ondersteund: de moderne API van Java SDK 2.2.0 ondersteunt Tasks niet | Niet gebouwd | Alleen ter referentie |
| Onderhandeling over uitbreidingen, met en zonder de uitbreiding (m1) | Getest: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Niet gebouwd | Getest: `SelfTest.cs` | Naar verwachting niet ondersteund: geen Java-uitbreiding wordt getest | Niet gebouwd | Alleen ter referentie |
| Gebeurtenissen (Bèta) optioneel | Getest: `test_events.py` | Niet gebouwd | Niet gebouwd | Niet gebouwd | Niet gebouwd | Alleen ter referentie |
| Door de onderneming beheerde autorisatie en clientgegevens (Stabiel) | Getest: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Getest: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), alleen het kerncontract | Niet gebouwd | Niet gebouwd | Niet gebouwd | Alleen ter referentie |

## Transport, gateway en autorisatie

| Gedrag | Python | TypeScript | C# | Java | Rust | Go (referentie) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` overeenkomen met de body; `400` met `-32020` (m4) | Getest: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Getest: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Niet gebouwd | Niet gebouwd | Niet gebouwd | Alleen ter referentie |
| Geprojecteerde headers verlenen nooit autorisatie; weigering van scope en extra verificatie | Getest: `test_gateway.py` | Getest: `gateway.test.ts` | Niet gebouwd | Niet gebouwd | Niet gebouwd | Alleen ter referentie |
| W3C-tracecontext via de hop (m2) | Getest: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Getest: `gateway.test.ts` | Niet gebouwd | Niet gebouwd | Niet gebouwd | Alleen ter referentie |
| RFC 9207 `iss` controle vóór het tokenverzoek (m7) | Getest: `test_gateway.py` tests voor extra verificatie; `test_enterprise_auth.py` | Getest: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Niet gebouwd | Niet gebouwd | Niet gebouwd | Alleen ter referentie |
| Eerst CIMD, DCR als compatibiliteitsalternatief (D4, m8) | Getest: `test_enterprise_auth.py` registratietests | Getest: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Niet gebouwd | Niet gebouwd | Niet gebouwd | Alleen ter referentie |

## Externe waarnemingen

Op **2026-12-05 om 01:47 UTC**, heeft Python `mcp==2.3.0` het openbare Microsoft
Learn-eindpunt waargenomen. De [gedateerde vastleggingen en reproductie](remote-observations/README.md)
maken onderscheid tussen een mislukte moderne probe en een expliciet geselecteerde legacy-verbinding.

| Extern gedrag | Bewijs en status |
| --- | --- |
| Juli `server/discover` | Waargenomen als niet ondersteund: HTTP 200 bevatte `-32601`. De strikte client weigerde een downgrade; ondersteuning in juli is niet aangetoond. |
| Legacy-initialisatie en catalogusvermelding | Waargenomen: een afzonderlijke verbinding onderhandelde over **2025-06-18** en vermeldde drie openbare tools. Er is geen tool aangeroepen. |
| Autorisatie, abonnementen, uitbreidingen en uitvoering van tools | NIET GECONTROLEERD: alleen metadata; geadverteerde mogelijkheden zijn niet getest. |
| Gehoste Foundry Toolbox-eindpunten | NIET GECONTROLEERD: geen projecteindpunt of inloggegevens gebruikt. [3.16](../16-foundry-toolbox/README.md) en [Foundry-toolbox 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) blijven onder voorbehoud; hun clients gebruiken lokale fixtures in CI. |
| Inspector, VS Code en andere interactieve hosts | NIET GECONTROLEERD op basis van deze waarneming: hierbij wordt de Python SDK-client gebruikt, niet die hosts. |

De lokale `RemoteObservationTests` controleert deze vastleggingen zonder contact op te nemen met
Microsoft Learn, inclusief een negatieve bewering die juli niet bewijst
ondersteunt. Een gehost eindpunt kan onafhankelijk van zijn SDK of deze
momentopnamen veranderen; maak van een waarneming geen protocolgarantie.

## Deze pagina bijwerken

1. Voeg een cel alleen toe of wijzig deze alleen met een test die de voorbeeld-CI uitvoert, of met een vermelde
   NIET-GEVERIFIEERDE reden.
2. Noteer de datum en de SDK-versies die je hebt gecontroleerd.
3. Als een SDK een functie toevoegt die **Naar verwachting niet ondersteund**, wijzig dan de cel
   pas nadat een test slaagt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->