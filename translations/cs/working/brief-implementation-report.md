# Zpráva o implementaci mezer v produkční připravenosti

Tato lekce se zaměřuje na [specifikaci MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Datum zprávy:** 2026-12-05.
**Stručný přehled:** „MCP pro začátečníky: v čem současný kurz zaostává za produkčním nasazením“,
auditováno `063e064` podle stabilní revize 2026-07-28.
**Základní větev:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Rozsah:** Anglické zdroje v modulech 00–12, kořenové dokumenty a CI. Nebyl upraven žádný soubor v
`translations/` ani v `translated_images/` .

> [!NOTE]
> Tato zpráva nahrazuje tvrzení o nevyřešených mezerách v
> [inventáři migrace z 2026-07-28](mcp-2026-07-28-migration.md) v případech, kdy se tyto dva dokumenty
> rozcházejí. Inventář zůstává beze změny jako datovaná historie auditu.

## Jak číst výsledky

**Chybějící brána pro klienty/a servery je nyní implementována.** Odsouhlasení plánu
z 5. prosince zjistilo, že původní brána testovala pouze servery. Následná změna
přidává všech 32 požadovaných upstreamových scénářů pro klienty a jeden negativní scénář klienta;
důkazy jsou zachovány. Všech 36 řádků matice vyhovuje kritériím/testovacího přípravku
uvedeným níže, nejde však o certifikaci připravenosti pro produkční nasazení. Bylo opraveno pět kanonických
selhání serveru; **29 zůstává výslovně označeno jako ne
implementováno v rozsahu lekce**.

- **Testováno** znamená, že chování ověřuje test uložený v repozitáři a test prošel v
  níže uvedeném prostředí.
- **Vysvětleno** znamená, že lekce pravidlo vysvětluje, ale žádný příklad v kurzu pro něj nemá
  spustitelnou podobu. Důvod je uveden.
- **NEOVĚŘENO** znamená, že kontrola nebyla spuštěna, a uvádí důvod.
- Stav OK v matici mezer znamená, že bylo provedeno doporučené opatření ze zprávy
  a jeho testovací přípravek nebo test prošel. Nejde o certifikaci každé
  implementace v kurzu.

## Prostředí

| Nástroj | Použitá verze | Cíl repozitáře |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (na sestavovacím počítači není k dispozici; přesná záplata NEOVĚŘENA) |
| `mcp` (SDK pro Python) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| SDK .NET | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Upstreamová shoda | `@modelcontextprotocol/conformance@0.2.0-alpha.12` ke dni `c37eec8` | Viz [záznam shody](#open-decisions-and-defaults) |

Všechna místní spuštění proběhla ve Windows 11. Balíčky se stahovaly z interního zrcadla, takže
stahování z veřejných npm nebo PyPI je NEOVĚŘENO.

Výše uvedené místní prostředí se liší od
[pozorovaných běhů GitHub Actions](#observed-github-actions).
[Datovaná vzdálená pozorování](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
používala stejného klienta Python, bez přihlašovacích údajů a volání nástrojů.

## Reprodukce oddílu 10

| Příkaz | Výsledek |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 testů OK, včetně/přijetí Origin localhost 127.0.0.1 a odmítnutí externího Origin |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 testů OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 úspěšných |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 úspěšných |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 úspěšných |

Všech pět příkazů bylo znovu spuštěno 5. prosince po změnách vzdálených pozorování.
Po změně Origin pro loopback byly znovu spuštěny protokolové testy 3.17 a oba upstreamové
běhy serverů: server lekce má 29 známých, 0 neočekávaných a 0 zastaralých
kontrolních selhání základní sady a referenční testovací přípravek projde všech 37 požadovaných scénářů
bez základní sady. Rozšířená migrační sada samostatně úspěšně prošla: **25 testů,
21 podtestů**; a jejích pět testů pozorování používá pouze loopback nebo zmrazené rámce.

Sonda připravenosti HTTP 3.18 už při prvním spuštění za studena nevyprší. Oprava
je v [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
žádné tvrzení nebylo oslabeno.

### Ukázkové CI a jazykové sady

Ukázkový runner je [`samples_ci.py`](../../../.github/scripts/samples_ci.py), řízený
pomocí [`samples.json`](../../../.github/samples.json). Jeho vlastní jednotkové testy procházejí (55 OK,
včetně výběru offline migrační sady při změně vzdáleného záznamu).
Jde o výsledky jednotlivých sad, nikoli o úspěšnost celého kurzu.

| Ekosystém | Výsledek | Nespouštěno a důvod |
| --- | --- | --- |
| npm (TypeScript) | Úspěch | Žádný |
| pip (Python) | Úspěch | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` NEOVĚŘENO (vyžaduje hostitele AI Toolkit). Příkaz sady modulu 05 prochází (33 úspěšných), ale instalace v CI je NEOVĚŘENA, protože zrcadlo zaostává za `openai==3.61.0`, upstreamovým připnutím Dependabotu |
| NuGet (.NET) | Úspěch | Žádný |
| Maven (Java) | Úspěch | Žádný |
| Cargo (Rust) | Úspěch | `03-llm-client` a `06-http-streaming` HTTP server potřebují ke kompilaci C `ring`/`aws-lc-sys`; na tomto počítači NEOVĚŘENO |
| Upstreamová shoda | Následná místní spuštění: 32 požadovaných scénářů klienta prošlo (402 kontrol); prošlo 37 požadovaných scénářů testovacího serveru; obě negativní kontroly selhávají přesně podle očekávání; kanonický server má 29 známých, 0 neočekávaných a 0 zastaralých selhání | Dřívější běhy GitHub Actions v `def2bac38` pokrývaly pouze servery a 34 kanonických selhání; nepotvrzují výsledky následných změn |

Holý příkaz `pytest` v `05-AdvancedTopics` dříve rekurzivně shromažďoval laboratorní složky,
kde se názvy `client.py` a `server.py` střetávají.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) nyní omezuje shromažďování
na sadu modulu, stejně jako příkaz CI. Laboratoře si ponechávají vlastní
`unittest` příkazy.

### Pozorované běhy GitHub Actions

Běh [testu shody](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
byl úspěšně dokončen **5. 12. 2026 v 01:58:02 UTC** pro
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Protokoly ukazují:

- Kanonický server: 34 známých základních selhání, 0 neočekávaných, 0 zastaralých.
- Testovací server: žádné selhání povinných kontrol.
- Negativní testovací přípravek: kód ukončení 1 přesně u tří očekávaných kontrol verzí.

Běh [ukázkového CI](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
pro stejnou revizi byl úspěšně dokončen **5. 12. 2026 v 02:08:12 UTC**:
všech **58 úloh** uspělo (výběr plus 57 ukázkových úloh). To zahrnuje
testy ověřování TypeScriptu, ovladače wire protokolu, sady Python/a kontrakty .NET i sady Java/a Rust.
Workflow běžel na `ubuntu-24.04`; pět jazykových úloh lekce 3.20, včetně
nových offline testů vzdáleného pozorování, prošlo. Jde o výsledky úloh workflow,
nikoli o úspěšnost testovacích případů v celém kurzu.

Tyto běhy nahrazují dřívější důkazy na `da9ffd081`, včetně dřívější
poznámky zprávy o čekajícím ověření v Linuxu. Potvrzují pouze uvedenou revizi;
ani čekající úloha, ani úspěch dřívější revize nepotvrzuje novější commit.

### Následné ověření shody, 5. prosince

Nová brána [pro klienty](../.github/conformance/README.md#sdk-client-and-negative-client)
nemá základní sadu selhání. Všech 32 požadovaných scénářů prochází, včetně
případů s neplatným vydavatelem, navýšení rozsahu oprávnění, metadat, zrcadlení hlaviček a MRTR.
Sedm dalších informativních scénářů tento ovladač výslovně nepodporuje; jejich upstreamová selhání
jsou zachována odděleně.

Klient s chybějícími metadaty selže pouze při
`request-metadata:sep-2575-client-populates-meta`. Sedm testů runneru pokrývá
chybějící výsledky, neočekávané úspěchy a nesprávná selhání. Dva testy se skutečnou bránou
pokrývají opravený proud odběrů a metadata identity. Všech pět příkazů §10
si po změnách zachovává zaznamenaný počet úspěšně prošlých testů.

Základní sada kanonických testů se zmenšila z 34 na 29 po opravě ukládání do vyrovnávací paměti u odpovědí listen,
doplnění metadat verze repliky a povolení Origin pouze z loopbacku
v jazykových implementacích HTTP 3.17.
Každá zbývající položka je označena jako `not implemented in lesson scope`;
ukázka košíku se dvěma nástroji tyto možnosti upstreamového testovacího přípravku neposkytuje.
Samostatně referenční testovací přípravek projde všech 37 požadovaných scénářů serveru
bez základní sady. Výsledek tohoto přípravku nepotvrzuje ukázku z lekce.

Připnutá simulace `json-schema-ref-no-deref` klienta vyžaduje výslovně
vybraný starší životní cyklus. Její úspěch dokládá bezpečné `$ref` zpracování, nikoli podporu wire protokolu z července
. Ovladač zaznamenává tuto výjimku spolu s dalšími důkazy wire protokolu.

## Aktualizovaná matice mezer

Každý řádek zachovává znění oblasti ze stručného přehledu. Čísla řádků v přehledu odkazují
na commit, který byl auditován.

| Oblast specifikace | Předtím | Nyní | Důkazy | Zbývající problém nebo blokátor |
| --- | --- | --- | --- | --- |
| Moderní obálka požadavku a chyby verzí | OK | OK | Komentovaná obálka v [prvním serveru](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) kontroly `-32022` s `supported`/`requested` | Žádný |
| Musí klient nejprve provést zjišťování? | NESPRÁVNĚ | OK | [Inspektor](../03-GettingStarted/13-mcp-inspector/README.md) nyní uvádí „tento klient nejprve provádí zjišťování“ a ukazuje dva platné první požadavky; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) odesílá `tools/list` jako první moderní požadavek v pěti jazycích | Žádný |
| Pole identity oproti ověřování | NESTEJNÉ | OK | [Zabezpečení](../02-Security/README.md) a [Základní pojmy](../01-CoreConcepts/README.md) se shodují: identita je doporučená a jde o konvenci ukázky. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Žádný |
| Kompatibilita stdio a záložní řešení | POVRCHNÍ | OK | Zmrazení protějšci v [lekci 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 testů, včetně ochranných opatření pro vzdálená pozorování) a porty pro TypeScript, C#, Rust a Javu. Chyby oprávnění jsou odděleny od záložního řešení | Vzdálená pozorování nepotvrzují podporu hostované verze z července |
| Žádné relace; identifikátory přidělené serverem | OK | OK | Formulace „lístek požadavku“ v [3.17](../03-GettingStarted/17-stateless-core/README.md); identifikátor volajícího A je volajícímu B odepřen v [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Žádný |
| Požadované hlavičky HTTP a zastaralá metoda GET | OK | OK | Záporné případy hlaviček opakované v [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), včetně `test_tools_list_without_mcp_name_passes` | Žádný |
| Zrcadlení vlastních parametrů a zásady brány | POVRCHNÍ | OK | [Laboratoř brány](../05-AdvancedTopics/mcp-gateway-policy/README.md): komentované, neveřejné `region`, platné/a neplatné anotace, nesoulad těla požadavku; Python (44 testů) a [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Volitelná zásada APIM není použita na živé bráně (NEOVĚŘENO; nejsou k dispozici placené prostředky) |
| Zahozená odpověď SSE, opakované pokusy | POVRCHNÍ | OK | Testy zahozených odpovědí brány (nové ID požadavku neopakuje zápis); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [záznamy v reálném čase](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Záznamy v reálném čase používají transporty v paměti |
| Odběry oproti oznámením požadavků | POVRCHNÍ | OK | [Lekce 3.19](../03-GettingStarted/19-subscriptions/README.md): potvrzení, filtr, ID odběru, odpojení a nové připojení, `test_graceful_close_then_relisten_and_refetch`; [záznamník wire provozu](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | pouze Python |
| Pole mezipaměti a stabilní pořadí nástrojů | OK | OK | Kontroly 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Žádný |
| Soukromá mezipaměť, stránkování, ekonomika mezipaměti promptů | POVRCHNÍ | OK | [Laboratoř cachování](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: studené/teplé/a prošlé počty, odlišné kurzory, změna volajícího, jedna `listChanged` invalidace, MRTR se nikdy neukládá do mezipaměti, stabilita prefixu promptu měřená samostatně); [Port TypeScriptu](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Stabilita prefixu promptu se měří v bajtech, nikoli podle zásahů do mezipaměti poskytovatele |
| Chyby prostředků a rezervované chyby | OK | OK | Stručný přehled chyb v [průvodci z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) pokrývá `-32021`, starý server `-32002` a rezervovaný rozsah | Žádné |
| Odebrané metody a zastaralé protokolování | OK | OK | Poznámka k úrovním protokolování na referenční kartě; `ping` a `logging/setLevel` návrat `404` s `-32601` v [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Žádné |
| Propagace trasování na MCP hopu | ČÁSTEČNĚ | OK | W3C `traceparent`/`tracestate`/`baggage` aserce v testech brány; korelované trasování napříč dvěma procesy v [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Není spuštěn žádný backend exportéru |
| MRTR a `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) odmítá neznámou hodnotu a omezuje „nepřítomné znamená úplné“ na starší protějšky | Žádné |
| Vyvolání v režimu URL | ČÁSTEČNĚ | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): přesné cílové umístění, souhlas, žádné přednačítání, žádné tajné údaje v rámcích, opakování pokusu kvůli výsledku, žádný `elicitation/complete`; parita v Javě [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Nespouští se žádný prohlížeč; cílové umístění je smyčková testovací pomůcka |
| Kořeny/Vzorkování jako koncepty kompatibility | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) zachovává svou URL a přesměrování; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) začíná explicitními argumenty; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) je „Zavolat model přímo“ | Žádné |
| Obecné vyjednávání rozšíření | ČÁSTEČNĚ | OK | Stejný požadavek s rozšířením i bez něj v [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) a [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); fallback pro nepodporovanou EMA | Žádné |
| Zásady vydávání rozšíření | ZASTARALÉ | OK | Experimental, Beta a Stable a podpora balíčku vs. protokolu vs. hostitele v [průvodci z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Žádné |
| Async Tasks | ČÁSTEČNĚ | OK | [laboratoř Tasks](../05-AdvancedTopics/mcp-tasks/README.md): aktivace, okamžité provedení vs. úloha, restart, dotazování s náhodným rozptylem, `tasks/update`, terminální výsledek, záměr zrušení, nesprávný volající; Python (21 testů) a C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | specifikace Tasks připnutá na `ext-tasks@cc9aaac`; bez laboratoře Tasks pro TypeScript ani Rust |
| MCP Apps | OK | OK | Srovnání hostitele bez UI v [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Žádné |
| Rozšíření pro podnikovou spravovanou autentizaci a M2M | CHYBÍ | OK | [volitelné podnikové téma](../05-AdvancedTopics/mcp-enterprise-auth/README.md): sedm HTTP přepisů, Python (33 testů) a TypeScript (13); tři odlišné skupiny uživatelů, odmítnutí nesprávné skupiny a fallback pro nepodporovanou funkci | Pouze místní vydavatelé: skutečné Entra a Okta, aserce SAML a `server/discover` testovací pomůcka jsou NEOVĚŘENÉ |
| Skills, Server Cards, Events | CHYBÍ | OK | [Srovnávací stránka](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) s fází a datem; jedno ohraničené volitelné téma v [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 testů); kontroly karet a dovedností v [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Dovednosti se testují pouze na straně hostitele |
| OAuth, metadata prostředků, CIMD/DCR | OK | OK | Pořadí registrace uvedené v [Zabezpečení](../02-Security/README.md); test fallbacku DCR je zachován | Žádné |
| Kontroly záměny RFC 9207 | OK | OK | Lekce odkazuje na `flow.test.ts` případ a uvádí tři vydavatele | Žádné |
| Rozsahy a zvýšení oprávnění | ČÁSTEČNĚ | OK | Sjednocení rozsahů, omezený počet opakování, odmítnutí zachovává stávající přístup: testy zvýšení oprávnění v bráně | Bez toku prohlížeče PKCE (NEOVĚŘENO) |
| Obnovovací tokeny a zjišťování vydavatele podle cesty | ČÁSTEČNĚ | OK | Pořadí zjišťování vydavatele s cestou a odmítnutý obnovovací token v podnikových testech; ani jedno nerozšiřuje přístup | Žádné |
| Předávání tokenů, deputy, SSRF, krádež handle | OK | OK | „Únos handle stavu“ pro moderní endpointy v [Zabezpečení](../02-Security/README.md) | Žádné |
| Otrávení nástrojů, vložený výstup nástroje, dodavatelský řetězec | ČÁSTEČNĚ | OK | Offline brána v [rozlišování zjištění a důvěry](../06-CommunityContributions/discover-vs-trust/README.md): změněný popis vyžaduje nové schválení, výstup zůstává daty; kontroly návrhu nástrojů | Žádné |
| Registr/zjišťování/publikování | ČÁSTEČNĚ | OK | Místní `server.json` ověřené podle připnutého schématu; identita balíčku a jmenný prostor jsou sladěny; žádné veřejné odesílání | Žádné |
| Inspector, kontrakty a regrese | ČÁSTEČNĚ | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) nyní zahrnuje 32 povinných scénářů klienta SDK a 37 povinných scénářů testovacího serveru, zachované záznamy protokolu a negativní kontroly přesné chyby pro obě role; [následné výsledky](#conformance-follow-up-december-5) | Kanonický server zachovává 29 kontrol označených `not implemented in lesson scope`; čistý výsledek testovací pomůcky jej necertifikuje. Jedna nadřazená klientská mockovací implementace je výslovně zastaralá; sedm informativních scénářů tento ovladač nepodporuje. Inspector 2.17.0 zůstává NEOVĚŘENÝ |
| Škálování, serverless a náklady/latence | ČÁSTEČNĚ | OK | [Laboratoř se dvěma replikami](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): oddělené procesy, sdílené úložiště, recyklovaná replika, latence a korelované trasování (7 testů) | Nasazení ACA je volitelné téma, které nebylo spuštěno (NEOVĚŘENO; placené) |
| Návrh nástrojů a strukturované výsledky | ČÁSTEČNĚ | OK | [Návrh nástrojů](../08-BestPractices/tool-design/README.md) (37 testů): výstupy polí i skalárů, selhání schématu, omezená kompozice, pouze místní `$ref` | Volba nástroje modelem používá deterministickou náhradu, nikoli živý model |
| Prázdný kurzor stránkování | OK | OK | Prázdné a vynechané kurzory se testují odděleně v [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Žádné |
| Migrace napříč jazyky | NEKONZISTENTNÍ | OK | Jeden [sdílený přepis protokolu](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [karty](../../../03-GettingStarted/20-migrate-legacy-peer/cards) pro každý jazyk; [matice schopností](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) s [datovanými záznamy Learn](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) a očekávanou nepodporovanou moderní sondou | Go a Ruby jsou pouze referenční poznámky; hostované revize Foundry zůstávají NEOVĚŘENÉ |
| Pokyny pro přispěvatele a aktuálnost podkladů | ZASTARALÉ | OK | [AGENTS.md](../AGENTS.md) používá 00–12, řádek C# 2.4.1 a explicitní pravidlo nahrazení | Žádné |

## Pokrytí normativního kontrolního seznamu

| Položka kontrolního seznamu | Lekce | Test | Výsledek |
| --- | --- | --- | --- |
| M1 Bez relací; handly nejsou autorizací | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Zabezpečení](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (volající B má odepřen přístup k handlu volajícího A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Otestováno |
| M2 Bez inicializace; pro každý požadavek `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [první server](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Otestováno |
| M3 `server/discover`; pravidla sondy stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) a porty | Otestováno |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Otestováno (Python) |
| M5 Bez `ping`/`logging/setLevel`; pro každý požadavek `logLevel` | [průvodce z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Otestováno |
| M6 Aktivace Tasks; get/aktualizace/zrušení | [laboratoř Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Otestováno |
| M7 MRTR `input_required`, nové ID, neprůhledný vázaný stav | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Otestováno |
| M8 `resultType`; neznámá hodnota odmítnuta; nepřítomná pouze pro starší protějšky | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Otestováno |
| M9 Bez obnovení SSE; nové ID; bezpečnost opakování na úrovni aplikace | [laboratoř brány](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecary](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Otestováno |
| m1 Vyjednávání rozšíření | [laboratoř Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [volitelné téma Beta](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Otestováno |
| m2 Klíče trasování W3C v `_meta` | [laboratoř brány](../05-AdvancedTopics/mcp-gateway-policy/README.md), [dvě repliky](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Otestováno |
| m3 Deterministické `tools/list` pořadí | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Otestováno |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; nikoli přihlašovací údaje | [laboratoř brány](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Otestováno |
| m5 `ttlMs`/`cacheScope`; soukromé mezipaměti; TTL není dotazování | [laboratoř ukládání do mezipaměti](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Otestováno |
| m6 Chybějící prostředek `-32602`; přijímá starý `-32002` | [průvodce z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` otestováno; přijímání `-32002` je součástí výuky (žádná testovací pomůcka pro starý server prostředků) |
| m7 RFC 9207 `iss` | [Zabezpečení](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; podnikové testy | Otestováno |
| m8 DCR `application_type` | [Zabezpečení](../02-Security/README.md), [podnikový přepis 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` test DCR; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Otestováno |
| m9 Přihlašovací údaje klíčované podle vydavatele | [Zabezpečení](../02-Security/README.md) | `flow.test.ts`; podnikové testy v Pythonu a TypeScriptu | Otestováno |
| m10 JSON Schema 2020-12; libovolná hodnota JSON; bez sítě `$ref`; omezená kompozice | [Návrh nástrojů](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); testy výstupního schématu 3.20 | Otestováno |
| m11 Ne `elicitation/complete`; režim URL pro citlivý vstup | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Otestováno |
| m12 Alokace chyb | [průvodce 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` brána, `-32021` Tasks, `-32022` 3.17 | Otestováno; učí se „nikdy nevysílat `-32002` ani `-32042`“ |
| D1 Kořeny, vzorkování, protokolové protokolování | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Otestované náhrady: výslovné zamítnutí obsluhy v `test_advanced.py`; pro každý požadavek `logLevel` v [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Otestované náhrady; datum způsobilosti 2027-07-28 se probírá, nejde o příslib odstranění |
| D2 Staré HTTP+SSE | [průvodce 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Staré holé `404` v `05-AdvancedTopics/tests/conftest.py` | Otestováno |
| D3 Vzorkování `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Žádné | Probírá se: žádný aktuální vzorek neodesílá Sampling |
| D4 Pouze kompatibilita DCR | [Zabezpečení](../02-Security/README.md) | Záložní test DCR zachován | Otestováno |
| PR 2710 číselné meze | [průvodce 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Žádné | Probírá se: oprava generátoru schémat bez dopadu na běh |
| Životní cyklus SEP-2596, proces SEP-1850 | [průvodce 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Žádné | Probírá se jako proces, nikoli jako RPC |
| Obnovovací tokeny SEP-2207 | [Volitelná možnost pro podniky](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test obnovovacího tokenu zamítnut | Otestováno |
| Akumulace rozsahů SEP-2350 | [Laboratoř brány](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Testy opětovného ověření | Otestováno |
| Pořadí metadat AS SEP-2351 | [Volitelná možnost pro podniky](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test vydavatele s cestou | Otestováno |
| PR 2463 seznam = autorizovaná množina, může být prázdná | [průvodce 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [laboratoř ukládání do mezipaměti](../04-PracticalImplementation/caching/README.md) | Přepnutí volajícího v `test_caching.py` | Probírá se; testují se seznamy pro jednotlivé volající, nikoli prázdný autorizovaný seznam |
| Stránkování: prázdný kurzor, jeden rozsah, rozptyl/prodleva při opakování | [Stránkování](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Otestováno |
| Zrušení a rámcování HTTP | [Funkce protokolu](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` prázdné) | Otestováno |
| udržovací zprávy SSE, `X-Accel-Buffering: no` | [Funkce protokolu](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Otestováno |
| životnost stdio, ukončení, jedinečnost ID požadavků | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [reálný čas](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | testy zavření stdin; test ID požadavku v [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Otestováno |
| Ve formulářích nejsou tajné údaje; Roots nic nevynucují; počet doplnění omezen na 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Testy tajných údajů v rámcích v `test_url_mode.py` | Formuláře otestovány; limit 100 se probírá (žádný příklad kurzu doplnění neimplementuje) |
| SEP-2484 je bránou SEP | [README pro shodu](../.github/conformance/README.md) | Žádné | Probírá se |
| Rozšíření: Apps (Stabilní) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Existující hostitelský projekt Apps | Probírá se srovnáním hostitele bez UI |
| Rozšíření: EMA, přihlašovací údaje klienta (Stabilní) | [Volitelná možnost pro podniky](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Otestováno (místní vydavatelé) |
| Rozšíření: Tasks (Beta) | [Laboratoř Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` je ID úlohy; zrušení neznamená dokončení | Otestováno |
| Rozšíření: Skills, Server Cards, Events (Beta) | [Srovnávací stránka](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Otestováno (volitelná možnost) |
| Experimentální rozšíření | [Srovnávací stránka](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Žádné | Probírá se: připnout revize, pouze volitelné možnosti |

## Shrnutí změn

| Stručná část | Položka | Co se změnilo | Soubory | Testy | Výsledek |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Mezera 1: soukromá mezipaměť | Klient mezipaměti se dvěma principály; jeden `listChanged` zrušení platnosti; MRTR se nikdy neukládá do mezipaměti | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Prošlo |
| §1, §6.2 | Mezera 2: naslouchání a obnovení | Lekce 3.19 se dvěma zachycenými proudy, opětovným nasloucháním a klíčem operace | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Prošlo |
| §1, §6.3 | Mezera 3: trvalé Tasks | Laboratoř Tasks v Pythonu a C# (Balíček Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Prošlo |
| §1, §6.5 | Mezera 4: brána | `x-mcp-header` zrcadlení, ověřená zásada, opětovné ověření a trasování W3C | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Prošlo |
| §1, §6.7 | Mezera 5: migrační brána | Lekce 3.20 se zmrazenými protějšky v pěti jazycích | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Prošlo |
| §2 | Migrační karty SDK | Karty pro TypeScript, Python, C#, Rust a Java; Go/referenční poznámka k Ruby; poznámky k úrovním a nástrojům | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Sady testů lekce 3.20 | Prošlo |
| §2, §4 | C# 2.4.1 | Po regresních bězích byly připnuté verze změněny z 2.4.0; přidán balíček Tasks | `.csproj` soubory v modulech 03–05 | Sady testů NuGet | Prošlo |
| §3 | Řádky matice mezer | Všech 36 řádků je nyní OK, s poznámkami k nevyřešeným bodům | Viz [matice mezer](#updated-gap-matrix) | Jak je uvedeno | Prošlo |
| §4 | Kontrola připravenosti 3.18 | Kontrola čeká na skutečnou odpověď; žádné tvrzení nebylo oslabeno | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | spuštění §10 | Prošlo |
| §4 | Parita Java a Rust | Java 3.17 pouze se základními funkcemi/přípravná data 3.18 a port starého protějšku Java 3.20; Rust 3.17 s výběrem Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Sady testů Maven a Cargo | Prošlo |
| §4 | Výhrady k hostovaným službám | Stránky Foundry uvádějí, že revize hostovaného koncového bodu není potvrzena | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Žádné (text) | Hotovo |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Staré navigační popisky odstraněny, adresy URL zachovány; věty o životním cyklu přepracovány | README lekcí | Žádné (text) | Hotovo |
| §5 | Reálný čas a pomocné služby | „Zeptejte se znovu později“, „řekněte mi, až se to změní“, „řekněte mi, jak to probíhá“ vedle sebe, po jedné stopě selhání | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Prošlo |
| §6.4 | Souhlas pro režim URL | Režim formuláře vs. URL, přesný cíl, souhlas, žádné předběžné načítání, opakování při zjišťování výsledku | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Prošlo |
| §6.6 | Discover neznamená důvěru | Registr, Server Cards, `server/discover` a `tools/list` porovnány; místní `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Prošlo |
| §6.8 | Volitelná možnost pro podniky | Delegování uživatele, M2M, EMA ID-JAG, tři cílové skupiny, záložní postup | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Prošlo |
| §6.9 | Dvě repliky | Samostatné procesy, sdílené úložiště, znovu použitá replika, latence a trasování | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Prošlo; ACA NEOVĚŘENO |
| §3 | Návrh nástrojů | Strukturované výsledky a bezpečnost schémat | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Prošlo |
| §3 | Rozšíření beta | Srovnání označené podle fází a jedna volitelná lekce Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Prošlo |
| §3, §7 | Brána shody | Připnuté sady testů klienta a serveru; negativní kontroly; streamování/identita/oprava původu v kanonickém serveru | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [brána](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 scénářů klienta, 37 scénářů testovacího serveru, obě negativní kontroly a regresní testy brány | Testovací prostředí prochází čistě; ukázka lekce zachovává 29 výslovně vymezených základních kontrol |
| §7 Později | Datovaná vzdálená pozorování | Zachycena odmítnutá červencová sonda zjišťování a nezávisle zvolené starší spojení, které vyjednalo 2025-06-18; bez přihlašovacích údajů a volání nástrojů | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Pět `RemoteObservationTests` v migrační sadě 25 testů; pouze místní protějšky a zachované rámce | Prošlo; žádné tvrzení o podpoře vzdálené červencové verze |
| §8 | Pokrytí | Každá položka kontrolního seznamu je namapována | Viz [pokrytí](#coverage-of-the-normative-checklist) | Jak je uvedeno | Hotovo |
| §0.7 | Pokyny pro přispěvatele | Rozsah 00–12, datovaná tabulka SDK, pravidlo nahrazení | [AGENTS.md](../AGENTS.md), [seznam změn](../changelog.md) | Žádné (text) | Hotovo |
| §10 | Oprava kolekce | Holé `pytest` v modulu 05 spouští pouze sadu testů modulu | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 úspěšných | Prošlo |

## Definice dokončení plánu

| Fáze | Definice dokončení | Stav |
| --- | --- | --- |
| Nyní | Na cestě studenta není žádné tvrzení o univerzálním navázání spojení ani prvním volání | Splněno: lekce Inspector a klienta přepracovány; sdílený přepis odesílá `tools/list` první |
| Nyní | Test mezipaměti selže, pokud se klíče sdílejí mezi principály | Splněno: `test_caching.py` testy rozdělení a přepínání volajících |
| Nyní | CI uvádí přesnou verzi upstreamu, revizi a scénář; negativní testovací přípravek způsobí selhání úlohy | Splněno: `conformance.yml` připíná verzi, revizi a sadu požadavků; `broken_server.py` selže `sep-2575`. [Důkazy z GitHub Actions](#observed-github-actions) v uvedené revizi |
| Nyní | vyhodnocení opravy .NET | Splněno: 2.4.1 zkontrolována a piny aktualizovány |
| Další | Zachyceny dva samostatné proudy | Splněno: záznamník wire protokolu 3.19 |
| Další | Úloha přežije restart klienta; úlohy se nepoužívají bez výslovného zapnutí | Splněno: `test_tasks.py` |
| Další | Konzistence hlavičky/těla a identity ověřena | Splněno: testy gateway |
| Další | Žádný test nepotřebuje produkční přihlašovací údaje | Splněno: pouze lokální vydavatelé, protějšky přes loopback a zmrazená data |
| Později | Matice schopností s důkazy nebo důvodem UNVERIFIED pro každou buňku | Splněno: [matice schopností](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Později | Časově označená vzdálená pozorování | Splněno pro veřejný endpoint Learn: [Snímky s datem a časem UTC a reprodukce](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) oddělují očekávanou nepodporovanou červencovou sondu od katalogu z 2025-06-18. Foundry a interaktivní hostitelé zůstávají UNVERIFIED |
| Později | Po publikování znovu ověřit rozšíření Beta a cíl pro březen 2027 | Odloženo, dokud nebude existovat označená stabilní revize, jak vyžaduje zadání |

### Sladění akceptačních podmínek implementace

Brána kouřových testů serveru ve fázi Now nepokrývala celé doporučení §3.
Následná práce dodává klienta SDK zohledňujícího scénáře, všech 32 požadovaných klientských
scénářů, samostatnou úlohu CI klienta a uchovávané výsledky.
[omezení shody](../.github/conformance/README.md#read-the-results-with-care)
stále oddělují pokrytí úplnými fixture od kanonického serveru basket a
nepodporované informativní scénáře od požadovaných selhání.

Dříve otevřené položky implementace byly sladěny s jejich commity
a důkazy o provedení. Sledování překladů je na žádost uživatele
vyloučeno, protože překlady se generují automaticky.

## Otevřená rozhodnutí a výchozí nastavení

Správci by měli tato výchozí nastavení potvrdit.

1. **Povinná brána interoperability:** Python a TypeScript. Kanonickým
   cílem shody je server v Pythonu z lekce 3.17.
2. **Zaručená rozšíření:** Aplikace (stabilní) a Tasks (Beta). Všechno ostatní je
   volitelné.
3. **Placené cloudové nasazení:** je volitelná možnost, nikoli hodnocený výsledek.
4. **Bez příslibu pro každou buňku:** Omezení rozšíření Javy, dvě hostované
   výhrady a chybějící modul Go jsou uvedeny v matici schopností.
5. **Pevně stanovená verze pro shodu:** zadání uvádělo v0.1.16, která předchází červencové
   sadě požadavků. Brána připíná verzi `0.2.0-alpha.12` k `c37eec8` verzi
   `--requirements 2026-07-28`. Nahraďte ji prvním stabilním vydáním, které
   obsahuje červencovou sadu.

### Poznámky pro správce

- TypeScript, C# a Rust `Auto` přecházejí zpět na `initialize` po použití stdio
  `-32010`. Laboratorní cvičení tomuto snížení brání; tato ochrana je cvičný postup, nikoli
  pravidlo specifikace. Zatím nebyl podán žádný issue upstreamu.
- Interní npm proxy se objevuje v URL některých souborů `resolved` zámků.
- Ukázky Aspire a Foundry stále tranzitivně načítají starší balíčky MCP.
- `openai==3.61.0` (pin upstreamového Dependabotu) nebyl dostupný v
  zrcadle buildovacího počítače; instalaci CI modulu 05 se nepodařilo lokálně reprodukovat.
- markdownlint (výchozí pravidla) nevykazují oproti základnímu commitu žádné nové zásahy pravidel, s výjimkou délky řádku
  pravidla MD013, která je součástí výchozího stavu, (a jednoho MD034 v) souboru.
  `08-BestPractices/tool-design/README.md`Tato neoznačená e-mailová adresa je tam záměrně:
  `test_lesson_readme_lists_every_fixture_request` kontroluje, zda README
  obsahuje doslova každou žádost o fixture.

## Neověřené položky

| Položka | Důvod |
| --- | --- |
| Lokální běhy Windows na Pythonu 3.13.17 | Lokálně byla dostupná pouze verze 3.13.14; pozorovaný linuxový workflow je nakonfigurován pro 3.13.17 |
| Obnovení balíčků z veřejných npm a PyPI | Obnovení používala interní zrcadlo |
| Informativní scénáře brány klienta | Sedm neimplementovaných rozšíření/případů po vydání zůstává označeno jako nepodporovaných a nehodnotí se pro červenec. Požadované scénáře se testují |
| Inspector 2.17.0 | Vyžaduje interaktivní relaci prohlížeče |
| Zásada APIM | Nepoužita; vyžadovala by placenou gateway |
| Nasazení ACA se dvěma replikami | Volitelná placená možnost |
| Skutečné Entra nebo Okta, tok SAML a PKCE v prohlížeči | Záměrně pouze lokální vydavatelé |
| Ukázky Rustu pro lokální Windows, které potřebují kompilátor C | Na místním počítači není kompilátor; jejich ukázkové úlohy CI prošly na Linuxu při uvedené revizi |
| Integrace hostitele AI Toolkit v modulu 10 | Jeho offline ukázková úloha CI prošla; netestuje však skutečného hostitele AI Toolkit |
| Hostované revize Foundry a interoperabilita s interaktivním hostitelem | Časově označené vzdálené pozorování se týká pouze veřejného endpointu Learn a klienta SDK v Pythonu; nebyl použit žádný tenant endpoint, skutečné přihlašovací údaje, Inspector ani VS Code |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` od skutečného protějšku | Sada testů používá přímo SDK; žádný zmrazený protějšek tyto chyby neodesílá, takže je pokrývá stub transport |
| Specifikace Tasks nad rámec `ext-tasks@cc9aaac` | Rozšíření Beta se může změnit |
| Tasks v TypeScriptu nebo Rustu; Rust 3.18; odběry mimo Python | Mimo požadované jazyky zadání |

## Následné práce na překladech

Vyloučeno na žádost uživatele: překlady se generují automaticky.
Nebyly změněny žádné přeložené soubory ani konfigurace překladů.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->