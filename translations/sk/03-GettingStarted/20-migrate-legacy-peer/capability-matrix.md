# Matica schopností: čo dokazuje každý jazyk

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Táto stránka ukazuje, ktoré `2026-07-28` správanie MCP tento kurz dokazuje v jednotlivých
jazykoch a ako. Každá bunka predstavuje jednu z týchto možností:

- **Testované**: test v ukážkovej CI overuje správanie a zlyhá zo
  správneho dôvodu. V bunke je uvedený test.
- **Očakávane nepodporované**: pripnuté SDK túto funkciu neposkytuje. Ide o
  známy limit, nie o zlyhanie.
- **Nevytvorené**: kurz pre túto dvojicu neobsahuje ukážku. V bunke je uvedený
  dôvod.
- **NEOVERENÉ**: existuje ukážka alebo úryvok kódu, ale v tomto repozitári nie je test, ktorý by
  dané správanie vykonal. V bunke je uvedený dôvod.

Go je iba referenčný stĺpec. Kurz nemá študijný program pre Go, preto sa žiadna bunka Go
neposudzuje. Pozrite si [referenčné poznámky pre Go a Ruby](cards/reference-go-ruby.md).

Naposledy skontrolované 2026-12-05 podľa verzií uvedených v [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 s adaptérom Node 2.1.2, C# 2.4.1, Java
2.2.0 a Rust `rmcp` 3.12.1. Všetky bunky označené „Testované“ prešli lokálnym spustením ukážkovej CI
2026-12-04 a 2026-12-05.

> [!IMPORTANT]
> Táto matica nesľubuje pokrytie každej bunky. Moderné API Java 2.2.0 nepodporuje Tasks,
> dva hostované koncové body Foundry nepotvrdzujú revíziu protokolu a
> kurz nemá modul Go. Túto stránku aktualizujte iba podľa označenej stabilnej
> revízie MCP.

## Základný protokol

| Správanie | Python | TypeScript | C# | Java | Rust | Go (referenčný) |
| --- | --- | --- | --- | --- | --- | --- |
| Spoločný deväťkrokový výpis komunikácie: zisťovanie, `_meta`, `-32022`, `tools/list` ako prvá moderná požiadavka, identita je voliteľná | Testované: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) voči `solution/python` | Testované: `npm test` beží `test_transcript.py` voči `solution/typescript` | Testované: `test_transcript.py` voči `solution/dotnet` | Testované: `test_transcript.py` voči `solution/java` | Testované: `test_transcript.py` voči `solution/rust` | Iba referencia |
| Bezstavové identifikátory viazané na volajúceho naprieč replikami (M1) | Testované: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Testované: ten istý skript cez `npm test` | Testované: ten istý skript voči `solution/dotnet` | Testované: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Testované: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Iba referencia |
| Kontrola verzie pri každej požiadavke cez stdio (M2) | Testované: `17 test_protocol.py` | Testované, s označeným náhradným riešením: SDK 2.4.0 `serveStdio` kontroluje iba prvú požiadavku. Pozrite si [kartu TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Testované: `17 test_protocol.py` | Testované: `17 test_protocol.py` | Testované: `17 test_protocol.py` | Iba referencia |
| Klient SDK pripína revíziu (`ProtocolVersion`, štruktúrovaný výstup s možnosťou null, anotovaný obsah) | Testované: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Testované: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Testované: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | NEOVERENÉ: karta Java zobrazuje moderného klienta, no testy existujú iba pre server a klienta URL | Testované: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Iba referencia |
| Návrat k starému partnerovi, ochrana pred tichým znížením úrovne, rozlíšenie medzi nepodporovaným a neúspešným (lekcia 3.20) | Testované: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 testov vrátane kontrol vzdialených dôkazov s dátumom | Testované: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` prípady vrátane chyby povolení, ktorá nikdy nespustí návrat k nižšej úrovni, a neplatného `structuredContent` | Testované: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 kontrol; SDK pri chybe sondy stdio prejde na záložný režim `-32010` preto ho laboratórny obal odmietne | Testované: [`solution/java`](solution/java/README.md), 19 testov JUnit pre moderné API SDK 2.2.0; bez automatického návratu, takže zníženie úrovne je výslovne voliteľné a prísny klient ohlási chybu | Testované: [`solution/rust`](solution/rust/README.md), 13 `cargo test` prípady; `Discover` odmietne `-32010`, `Auto` prejde na záložný režim | Iba referencia |
| Zhoda s upstreamom, `0.2.0-alpha.12` na `c37eec8` | Testované: 32 povinných scenárov klienta SDK a negatívne kontroly oboch rolí v [`conformance.yml`](../../../../.github/workflows/conformance.yml). Referenčný testovací prípravok prejde 37/37 povinných scenárov servera bez základného porovnania; tým sa necertifikuje kanonický server košíka, ktorý si ponecháva 29 kontrol označených `not implemented in lesson scope`. [Jedna simulácia klienta v testovacom prostredí výslovne používa starú verziu](../../.github/conformance/README.md#sdk-client-and-negative-client) | Nevytvorené: zámerne existuje jeden kanonický jazyk | Nevytvorené: zámerne existuje jeden kanonický jazyk | Nevytvorené: zámerne existuje jeden kanonický jazyk | Nevytvorené: zámerne existuje jeden kanonický jazyk | Iba referencia |

## Vzory interakcie

| Správanie | Python | TypeScript | C# | Java | Rust | Go (referenčný) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, nové ID požiadavky, nepriehľadný viazaný stav (M7) | Testované: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Testované: `npm test` beží `18 test_protocol.py` | Testované: `18 test_protocol.py` voči `solution/dotnet` | Nevytvorené: ukážka Java 3.18 je iba klient v režime URL | Nevytvorené: bez ukážky Rust 3.18; [karta Rust](cards/rust.md) uvádza typy odpovedí podporujúce MRTR | Iba referencia |
| Neznámy `resultType` odmietnutý; chýbajúci údaj znamená dokončenie iba pre starších partnerov (M8) | Testované: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Nevytvorené | Nevytvorené | Testované: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) prepíše jeden `resultType` | Nevytvorené | Iba referencia |
| Vyžiadanie v režime URL: presný cieľ, súhlas, bez prednačítania, opakovanie pri získavaní výsledku (m11) | Testované: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Nevytvorené | Nevytvorené | Testované (zhoda klientov): `UrlClientTest` a `parity_check.py` | Nevytvorené | Iba referencia |
| `subscriptions/listen`: potvrdenie, filter, opätovné prihlásenie na odber, bez prehrávania; priebeh v prúde volania (M4, M9) | Testované: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Nevytvorené: zadanie požaduje TS alebo Python | Nevytvorené | Nevytvorené | Nevytvorené | Iba referencia |
| Súkromná vyrovnávacia pamäť naprieč kontextmi autorizácie; `listChanged` zneplatní sa raz (m5) | Testované: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Testované: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Nevytvorené | Nevytvorené | Nevytvorené | Iba referencia |

## Rozšírenia

| Správanie | Python | TypeScript | C# | Java | Rust | Go (referenčný) |
| --- | --- | --- | --- | --- | --- | --- |
| Aplikácie MCP (Stabilné) s textovou náhradou | Nevytvorené | Testované: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Nevytvorené | Nevytvorené | Nevytvorené | Iba referencia |
| Úlohy (Beta): výslovné zapnutie, zisťovanie stavu, `tasks/update`, zrušenie, väzba na volajúceho, reštart (M6) | Testované: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Nevytvorené | Testované: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) s `ModelContextProtocol.Extensions.Tasks` | Očakávane nepodporované: moderné API Java SDK 2.2.0 nepodporuje Tasks | Nevytvorené | Iba referencia |
| Dohodnutie rozšírenia s rozšírením aj bez neho (m1) | Testované: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Nevytvorené | Testované: `SelfTest.cs` | Očakávane nepodporované: žiadny test rozšírenia Java | Nevytvorené | Iba referencia |
| Udalosti (Beta) voliteľné | Testované: `test_events.py` | Nevytvorené | Nevytvorené | Nevytvorené | Nevytvorené | Iba referencia |
| Autorizácia spravovaná podnikom a poverenia klienta (Stabilné) | Testované: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testované: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), iba základná zmluva | Nevytvorené | Nevytvorené | Nevytvorené | Iba referencia |

## Prenos, brána a autorizácia

| Správanie | Python | TypeScript | C# | Java | Rust | Go (referenčný) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` zhodujú sa s telom; `400` s `-32020` (m4) | Testované: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Testované: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Nevytvorené | Nevytvorené | Nevytvorené | Iba referencia |
| Premietnuté hlavičky nikdy neoprávňujú; zamietnutie rozsahu a zvýšenie úrovne overenia | Testované: `test_gateway.py` | Testované: `gateway.test.ts` | Nevytvorené | Nevytvorené | Nevytvorené | Iba referencia |
| Kontext trasovania W3C cez celý prenos (m2) | Testované: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Testované: `gateway.test.ts` | Nevytvorené | Nevytvorené | Nevytvorené | Iba referencia |
| RFC 9207 `iss` kontrola pred požiadavkou na token (m7) | Testované: `test_gateway.py` testy zvýšenia úrovne; `test_enterprise_auth.py` | Testované: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Nevytvorené | Nevytvorené | Nevytvorené | Iba referencia |
| Najprv CIMD, DCR ako záložná možnosť kompatibility (D4, m8) | Testované: `test_enterprise_auth.py` testy registrácie | Testované: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Nevytvorené | Nevytvorené | Nevytvorené | Iba referencia |

## Vzdialené pozorovania

Dňa **2026-12-05 o 01:47 UTC**, Python `mcp==2.3.0` pozoroval verejne dostupný koncový bod Microsoft
Learn. Zaznamenané [záznamy s dátumom a postup na zopakovanie](remote-observations/README.md)
oddeľujú neúspešnú modernú sondu od výslovne vybraného staršieho pripojenia.

| Vzdialené správanie | Dôkazy a stav |
| --- | --- |
| Júl `server/discover` | Zaznamenaná nepodpora: HTTP 200 obsahovalo `-32601`. Prísny klient odmietol zníženie úrovne; podpora v júli nebola potvrdená. |
| Inicializácia v staršom režime a výpis katalógu | Zaznamenané: samostatné pripojenie dohodlo **2025-06-18** a vypísalo tri verejné nástroje. Žiadny nástroj nebol zavolaný. |
| Autorizácia, odbery, rozšírenia a spúšťanie nástrojov | NEOVERENÉ: iba metadáta; deklarované schopnosti sa nevyskúšali. |
| Hostované koncové body Foundry Toolbox | NEOVERENÉ: nepoužil sa žiadny projektový koncový bod ani poverenia. [3.16](../16-foundry-toolbox/README.md) a [Foundry toolbox 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) si ponechávajú svoje výhrady; ich klienti v CI používajú lokálne testovacie prípravky. |
| Inspector, VS Code a ďalší interaktívni hostitelia | Týmto pozorovaním NEOVERENÉ: používa klient Python SDK, nie uvedených hostiteľov. |

Lokálne `RemoteObservationTests` kontrolujú tieto záznamy bez pripájania sa ku
Microsoft Learn vrátane negatívneho tvrdenia, ktoré nedokazuje ani júlovú
podporu. Hostovaný koncový bod sa môže meniť nezávisle od svojho SDK alebo týchto
snímok; nepovyšujte pozorovanie na záruku protokolu.

## Ako aktualizovať túto stránku

1. Pridajte alebo zmeňte bunku iba spolu s testom, ktorý spúšťa CI ukážky, alebo s uvedením
   dôvodu UNVERIFIED.
2. Zaznamenajte dátum a pripnuté verzie SDK, ktoré ste skontrolovali.
3. Ak SDK pridá funkciu, ktorá bola **očakávane nepodporovaná**, zmeňte bunku
   až po úspešnom teste.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->