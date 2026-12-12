# Správa o medzere vo výrobe: správa o implementácii

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Dátum správy:** 2026-12-05.
**Stručný prehľad:** „MCP pre začiatočníkov: kde súčasný kurz zaostáva za produkčnou úrovňou“,
auditovaný `063e064` podľa stabilnej revízie 2026-07-28.
**Základ vetvy:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Rozsah:** Anglické zdroje v moduloch 00–12, koreňové dokumenty a CI. Žiadny súbor v
`translations/` ani `translated_images/` nebol upravený.

> [!NOTE]
> Táto správa nahrádza tvrdenia o otvorených nedostatkoch v
> [inventári migrácie k 2026-07-28](mcp-2026-07-28-migration.md) v prípadoch, keď sa tieto dva dokumenty
> nezhodujú. Tento inventár sa ponecháva bez zmien ako datovaná história auditu.

## Ako čítať výsledky

**Chýbajúca brána klienta/servera je teraz implementovaná.** Zosúladenie plánu
z 5. decembra ukázalo, že pôvodná brána testovala iba servery. Následná úprava
pridáva všetkých 32 požadovaných upstreamových scenárov klienta a jeden negatívny scenár klienta, pričom
zachováva dôkazy. Všetkých 36 riadkov matice je OK podľa kritérií/testovacej
zostavy uvedených nižšie, nejde však o certifikáciu pripravenosti na produkciu. Opravených bolo päť kanonických
zlyhaní servera; **29 zostáva výslovne označených ako neimplementovaných
v rozsahu lekcie**.

- **Otestované** znamená, že správanie overuje test uložený v repozitári a tento test prešiel v
  nižšie uvedenom prostredí.
- **Vysvetlené** znamená, že lekcia vysvetľuje pravidlo, ale žiadna ukážka kurzu nemá
  spustiteľnú podobu. Dôvod je uvedený.
- **NEOVERENÉ** znamená kontrolu, ktorá sa nespustila, spolu s uvedením dôvodu.
- Stav OK v matici nedostatkov znamená, že sa vykonalo odporúčané opatrenie uvedené v stručnom prehľade
  a jeho testovacia zostava alebo test prešiel. Nejde o certifikáciu každej
  implementácie v kurze.

## Prostredie

| Nástroj | Použitá verzia | Cieľ v repozitári |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (nie je k dispozícii na zostavovacom počítači; presná oprava je NEOVERENÁ) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Zhoda s upstreamovou špecifikáciou | `@modelcontextprotocol/conformance@0.2.0-alpha.12` vo verzii `c37eec8` | Pozrite si [pripnutú verziu testov zhody](#open-decisions-and-defaults) |

Všetky lokálne spustenia prebehli v systéme Windows 11. Obnovenia balíkov používali interné zrkadlo, preto je
obnovenie z verejných npm alebo PyPI NEOVERENÉ.

Vyššie uvedené lokálne prostredie sa líši od
[pozorovaných behov GitHub Actions](#observed-github-actions). Tieto
[datované vzdialené pozorovania](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
používali toho istého klienta Python bez poverení a volaní nástrojov.

## Reprodukcia časti 10

| Príkaz | Výsledok |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 testov OK vrátane localhost/prijatie Origin 127.0.0.1 a odmietnutie externého Origin |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 testov OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 úspešných |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 úspešných |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 úspešných |

Všetkých päť príkazov sa 5. decembra spustilo znova po zmenách vzdialeného pozorovania.
Po zmene Origin pre loopback sa znova spustili testy protokolu 3.17 aj oba upstreamové
testy servera: server lekcie má 29 známych, 0 neočakávaných a 0 zastaraných
kontrolných bodov základného stavu, a referenčná testovacia zostava prechádza všetkými 37 požadovanými scenármi
bez základného stavu. Rozšírená migračná sada samostatne prešla **25 testami,
21 podtestami**; a jej päť testov pozorovania používa iba loopback alebo zmrazené rámce.

Sonda pripravenosti HTTP vo verzii 3.18 už pri prvom spustení za studena nevyprší. Oprava
je v [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
žiadne tvrdenie nebolo oslabené.

### Ukážková CI a jazykové testovacie sady

Ukážkový spúšťač je [`samples_ci.py`](../../../.github/scripts/samples_ci.py), riadený
pomocou [`samples.json`](../../../.github/samples.json). Jeho vlastné jednotkové testy prešli (55 OK,
vrátane výberu offline migračnej sady pri zmene vzdialeného záznamu).
Ide o výsledky jednotlivých sád, nie o mieru úspešnosti celého kurzu.

| Ekosystém | Výsledok | Nespustené a dôvod |
| --- | --- | --- |
| npm (TypeScript) | Úspech | Žiadny |
| pip (Python) | Úspech | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` NEOVERENÉ (vyžaduje hostiteľa AI Toolkit). Príkaz na spustenie sady modulu 05 prechádza (33 úspešných), ale inštalácia v CI je NEOVERENÁ, pretože zrkadlo zaostáva `openai==3.61.0`, pripnutá upstreamová verzia od Dependabotu |
| NuGet (.NET) | Úspech | Žiadny |
| Maven (Java) | Úspech | Žiadny |
| Cargo (Rust) | Úspech | `03-llm-client` a `06-http-streaming` server HTTP vyžaduje kompilátor C pre `ring`/`aws-lc-sys`; na tomto počítači NEOVERENÉ |
| Zhoda s upstreamovou špecifikáciou | Následné lokálne spustenia: všetkých 32 požadovaných scenárov klienta prešlo (402 kontrol); prešlo všetkých 37 požadovaných scenárov testovacieho servera; oba negatívne kontrolné scenáre zlyhali presne podľa očakávania; kanonický server má 29 známych, 0 neočakávaných a 0 zastaraných zlyhaní | Skoršie GitHub Actions na `def2bac38` pokrývali iba servery a 34 kanonických zlyhaní; nepotvrdzujú následnú úpravu |

Samotné `pytest` v `05-AdvancedTopics` sa predtým používalo na rekurzívny zber priečinkov laboratórnych cvičení,
kde sa názvy `client.py` a `server.py` prekrývajú.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) teraz obmedzuje zber
na sadu modulu, v súlade s príkazom CI. Laboratórne cvičenia si ponechávajú vlastné
`unittest` príkazy.

### Pozorovania GitHub Actions

Spustenie [testu zhody](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
úspešne sa dokončilo dňa **2026-12-05 o 01:58:02 UTC** pre
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Jeho protokoly uvádzajú:

- Kanonický server: 34 známych zlyhaní v základnom stave, 0 neočakávaných, 0 zastaraných.
- Testovací server: žiadne neúspešné požadované kontroly.
- Negatívna testovacia zostava: kód ukončenia 1 presne pri troch očakávaných kontrolách verzie.

Spustenie [ukážkového CI](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
pre tú istú revíziu sa úspešne dokončilo dňa **2026-12-05 o 02:08:12 UTC**:
všetkých **58 úloh** uspelo (výber a 57 ukážkových úloh). To zahŕňa
testy overovania TypeScript, ovládače protokolu, Python/kontrakty .NET a sady Java/Rust.
Workflow sa spustil na `ubuntu-24.04`; uspelo všetkých päť jazykových úloh lekcie 3.20 vrátane
nových offline testov vzdialeného pozorovania. Ide o výsledky úloh
workflow, nie o mieru úspešnosti testovacích prípadov celého kurzu.

Tieto spustenia nahrádzajú skoršie dôkazy na `da9ffd081`, vrátane správy o
predchádzajúcej výhrade týkajúcej sa čakajúceho overenia v systéme Linux. Potvrdzujú iba uvedenú revíziu;
ani úloha vo fronte, ani úspech staršej revízie nepotvrdzuje novší commit.

### Následná kontrola zhody, 5. decembra

Nová brána [klienta](../.github/conformance/README.md#sdk-client-and-negative-client)
nemá základný stav zlyhaní. Prechádza všetkých 32 požadovaných scenárov vrátane
prípadov s negatívnym vydavateľom, zvýšenia úrovne scope, metadát, zrkadlenia hlavičiek a MRTR.
Sedem ďalších informatívnych scenárov je výslovne nepodporovaných týmto
ovládačom a ich upstreamové zlyhania sa uchovávajú samostatne.

Klient s chýbajúcimi metadátami zlyháva iba pri
`request-metadata:sep-2575-client-populates-meta`. Sedem testov spúšťača pokrýva
chýbajúce výsledky, neočakávané úspechy a nesprávne zlyhania. Dva testy so skutočnou bránou
pokrývajú opravený tok odberu a metadáta identity. Všetkých päť príkazov §10
si po zmenách zachováva zaznamenané počty úspešných testov.

Po oprave vyrovnávania odpovedí listen, pridaní metadát verzie repliky a povolení iba loopbackových Origin
v jazykových portoch HTTP 3.17 sa počet položiek v kanonickom základnom stave znížil z 34 na 29.
v portoch jazykov HTTP 3.17.
Každá zostávajúca položka je označená ako `not implemented in lesson scope`;
ukážka košíka s dvoma nástrojmi tieto schopnosti upstreamovej testovacej zostavy neposkytuje.
Samostatne referenčná testovacia zostava prechádza všetkými 37 požadovanými scenármi servera
bez základného stavu. Výsledok tejto testovacej zostavy nepotvrdzuje ukážku z lekcie.

Pripnutá `json-schema-ref-no-deref` imitácia klienta vyžaduje výslovne
zvolený starší životný cyklus. Jej úspech dokazuje bezpečné `$ref` spracovanie, nie podporu júlového protokolu
. Ovládač zaznamenáva túto výnimku spolu s ostatnými dôkazmi o protokole.

## Aktualizovaná matica nedostatkov

Každý riadok zachováva znenie oblasti zo stručného prehľadu. Čísla riadkov v stručnom prehľade odkazujú
na auditovaný commit.

| Oblasť špecifikácie | Predtým | Teraz | Dôkazy | Zvyškové nedostatky alebo prekážka |
| --- | --- | --- | --- | --- |
| Moderný obal požiadavky a chyby verzie | OK | OK | Komentovaný obal v [prvom serveri](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) kontroly `-32022` s `supported`/`requested` | Žiadne |
| Musí klient najprv vykonať zisťovanie? | NESPRÁVNE | OK | [Kontrolný nástroj](../03-GettingStarted/13-mcp-inspector/README.md) teraz uvádza „tento klient najprv vykoná zisťovanie“ a ukazuje dve platné prvé požiadavky; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) odosiela `tools/list` ako prvú modernú požiadavku v piatich jazykoch | Žiadne |
| Polia identity verzus autentifikácia | NEKONZISTENTNÉ | OK | [Bezpečnosť](../02-Security/README.md) a [Základné koncepty](../01-CoreConcepts/README.md) sa zhodujú: identita je SHOULD a konvenciou ukážky. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Žiadne |
| Kompatibilita stdio a náhradný postup | POVRCHNÉ | OK | Zmrazení partneri v [lekcii 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 testov vrátane ochranných opatrení pre vzdialené pozorovanie) plus porty TypeScript, C#, Rust a Java. Chyby oprávnení sa evidujú oddelene od náhradného postupu | Vzdialené pozorovania nepotvrdzujú podporu hostovaného júlového vydania |
| Žiadne relácie; identifikátory vydávané serverom | OK | OK | Znenie „ticket na uplatnenie nároku“ v [3.17](../03-GettingStarted/17-stateless-core/README.md); identifikátor volajúceho A sa odmieta pre volajúceho B v [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Žiadne |
| Povinné hlavičky HTTP a zastaraný GET | OK | OK | Negatívne prípady hlavičiek opätovne použité v [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), vrátane `test_tools_list_without_mcp_name_passes` | Žiadne |
| Zrkadlenie vlastných parametrov a politika brány | POVRCHNÉ | OK | [Laboratórne cvičenie s bránou](../05-AdvancedTopics/mcp-gateway-policy/README.md): anotácie bez tajných údajov `region`, platné/neplatné anotácie, nesúlad tela; Python (44 testov) a [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Voliteľná politika APIM sa neuplatňuje na aktívnu bránu (NEOVERENÉ; platené zdroje nie sú k dispozícii) |
| Zahodená odpoveď SSE, opakovania | POVRCHNÉ | OK | Testy zahodených odpovedí brány (nové ID požiadavky neopakuje zápis); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [stopy realtime](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Stopy realtime používajú transporty v pamäti |
| Odbery verzus notifikácie požiadaviek | POVRCHNÉ | OK | [Lekcia 3.19](../03-GettingStarted/19-subscriptions/README.md): potvrdenie, filter, ID odberu, ukončenie a opätovné počúvanie, `test_graceful_close_then_relisten_and_refetch`; [záznamník protokolu](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | iba Python |
| Polia vyrovnávacej pamäte a stabilné poradie nástrojov | OK | OK | Kontroly 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Žiadne |
| Súkromná vyrovnávacia pamäť, stránkovanie, ekonomika vyrovnávacej pamäte výziev | POVRCHNÉ | OK | [Laboratórne cvičenie o vyrovnávacej pamäti](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: studené/teplé/počty po expirácii, odlišné kurzory, prepnutie volajúceho, jedno `listChanged` zneplatnenie, MRTR sa nikdy neukladá do vyrovnávacej pamäte, stabilita prefixu výzvy sa meria samostatne); [Port TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Stabilita prefixu výzvy sa meria v bajtoch, nie podľa zásahov do vyrovnávacej pamäte poskytovateľa |
| Chyby zdrojov a vyhradené chyby | V PORIADKU | V PORIADKU | Rýchly prehľad chýb v [príručke z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) pokrýva `-32021`, starý server `-32002` a vyhradený rozsah | Žiadne |
| Odstránené metódy a zastarané protokolovanie | V PORIADKU | V PORIADKU | Poznámka o úrovniach protokolovania na referenčnej karte; `ping` a `logging/setLevel` návrat `404` s `-32601` v [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Žiadne |
| Šírenie stôp cez skok MCP | PLYTKÉ | V PORIADKU | W3C `traceparent`/`tracestate`/`baggage` tvrdenia v testoch brány; korelované stopy v dvoch procesoch v [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Nepoužíva sa žiadny backend exportéra |
| MRTR a `resultType` | V PORIADKU | V PORIADKU | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) odmietne neznámu hodnotu a obmedzí význam „neprítomné znamená úplné“ na starších peerov | Žiadne |
| Vyžiadanie v režime URL | PLYTKÉ | V PORIADKU | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): presný cieľ, súhlas, žiadne predbežné načítanie, žiadne tajné údaje v rámcoch, opakovanie pokusu na získanie výsledku, bez `elicitation/complete`; parita v Jave [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Nespustí sa žiadny prehliadač; cieľom je lokálna testovacia pomôcka |
| Koreňové adresáre/Vzorkovanie ako koncepty kompatibility | V PORIADKU | V PORIADKU | [3.14](../03-GettingStarted/14-sampling/README.md) zachováva svoju URL a presmerovanie; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) začína výslovnými argumentmi; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) je „Priame volanie modelu“ | Žiadne |
| Všeobecné vyjednávanie rozšírení | PLYTKÉ | V PORIADKU | Rovnaká požiadavka s rozšírením aj bez neho v [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) a [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); náhradné riešenie pri nepodpore EMA | Žiadne |
| Zásady vydávania rozšírení | ZASTARANÉ | V PORIADKU | Experimentálne, Beta a Stabilné a podpora balíka, protokolu a hostiteľa v [príručke z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Žiadne |
| Asynchrónne úlohy | PLYTKÉ | V PORIADKU | [Praktické cvičenie s úlohami](../05-AdvancedTopics/mcp-tasks/README.md): voliteľné zapnutie, okamžité vykonanie alebo úloha, reštart, zisťovanie stavu s náhodným oneskorením, `tasks/update`, konečný výsledok, zámer zrušenia, nesprávny volajúci; Python (21 testov) a C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Špecifikácia Tasks je pripnutá na `ext-tasks@cc9aaac`; praktické cvičenie Tasks chýba pre TypeScript aj Rust |
| Aplikácie MCP | V PORIADKU | V PORIADKU | Porovnanie hostiteľa bez používateľského rozhrania v [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Žiadne |
| Spravované podnikové overovanie a rozšírenie M2M | CHÝBA | V PORIADKU | [Voliteľné podnikové cvičenie](../05-AdvancedTopics/mcp-enterprise-auth/README.md): sedem prepisov HTTP, Python (33 testov) a TypeScript (13); tri odlišné cieľové skupiny, odmietnutie nesprávneho publika a náhradné riešenie pri nepodpore | Iba lokálni vydavatelia: skutočné Entra a Okta, tvrdenia SAML a `server/discover` testovacieho prípravku sú NEOVERENÉ |
| Zručnosti, karty servera, udalosti | CHÝBA | V PORIADKU | [Stránka porovnania](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) s fázou a dátumom; jedno ohraničené voliteľné cvičenie v [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 testov); kontroly kariet a zručností v [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Zručnosti sa testujú iba na strane hostiteľa |
| OAuth, metadáta zdroja, CIMD/DCR | V PORIADKU | V PORIADKU | Poradie registrácie uvedené v [Zabezpečenie](../02-Security/README.md); zachovaný je záložný test DCR | Žiadne |
| Kontroly zámeny RFC 9207 | V PORIADKU | V PORIADKU | Lekcia odkazuje na `flow.test.ts` prípad a uvádza troch vydavateľov | Žiadne |
| Rozsahy oprávnení a dodatočné overenie | PLYTKÉ | V PORIADKU | Zjednotenie rozsahov, obmedzené opakovania pokusov, odmietnutie zachová existujúci prístup: testy dodatočného overenia brány | Bez toku prehliadača PKCE (NEOVERENÉ) |
| Obnovovacie tokeny a zisťovanie vydavateľa na základe cesty | PLYTKÉ | V PORIADKU | Poradie zisťovania vydavateľa s cestou a odmietnutý obnovovací token v podnikových testoch; ani jedno nerozširuje prístup | Žiadne |
| Odovzdávanie tokenov, zneužitie oprávnení sprostredkovateľa, SSRF, krádež identifikátora | V PORIADKU | V PORIADKU | „Únos stavového identifikátora“ pre moderné koncové body v [Zabezpečenie](../02-Security/README.md) | Žiadne |
| Otrávenie nástrojov, vložený výstup nástroja, dodávateľský reťazec | PLYTKÉ | V PORIADKU | Offline kontrolná brána v [zisťovanie verzus dôvera](../06-CommunityContributions/discover-vs-trust/README.md): zmenený opis vyžaduje nové schválenie, výstup zostáva údajmi; kontroly návrhu nástrojov | Žiadne |
| Register/zisťovanie/publikovanie | PLYTKÉ | V PORIADKU | Lokálne `server.json` overené oproti pripnutej schéme; identita balíka a menný priestor zosúladené; bez verejného odoslania | Žiadne |
| Inspector, kontrakty a regresné testy | PLYTKÉ | V PORIADKU | [`conformance.yml`](../../../.github/workflows/conformance.yml) teraz zahŕňa 32 povinných scenárov klienta SDK a 37 povinných scenárov testovacieho servera, zachované záznamy protokolu a negatívne kontroly presného zlyhania pre obe roly; [následné výsledky](#conformance-follow-up-december-5) | Kanonický server zachováva 29 kontrol označených `not implemented in lesson scope`; čistý výsledok testovacieho prípravku ho nepotvrdzuje. Jedna napodobňovacia pomôcka upstreamového klienta je výslovne zastaraná; tento ovládač nepodporuje sedem informačných scenárov. Inspector 2.17.0 zostáva NEOVERENÝ |
| Horizontálne škálovanie, bezserverové riešenia a náklady/latencia | PLYTKÉ | V PORIADKU | [Laboratórium s dvoma replikami](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): samostatné procesy, zdieľané úložisko, recyklovaná replika, latencia a korelované stopy (7 testov) | Nasadenie ACA je voliteľné cvičenie, nebolo spustené (NEOVERENÉ; platené) |
| Návrh nástrojov a štruktúrované výsledky | PLYTKÉ | V PORIADKU | [Návrh nástrojov](../08-BestPractices/tool-design/README.md) (37 testov): výstupy typu pole a skalár, zlyhanie schémy, ohraničená kompozícia, iba lokálne `$ref` | Pri výbere nástroja modelu sa používa deterministická náhrada, nie živý model |
| Prázdny kurzor stránkovania | V PORIADKU | V PORIADKU | Prázdne a vynechané kurzory sa testujú osobitne v [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Žiadne |
| Migrácia medzi jazykmi | NEKONZISTENTNÉ | V PORIADKU | Jeden [zdieľaný prepis protokolu](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [karty](../../../03-GettingStarted/20-migrate-legacy-peer/cards) pre každý jazyk; [matica schopností](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) s [datovanými snímkami Learn](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) a očakávanou nepodporovanou modernou sondou | Go a Ruby sú iba referenčné poznámky; hostované revízie Foundry zostávajú NEOVERENÉ |
| Pokyny pre prispievateľov a aktuálnosť dôkazov | ZASTARANÉ | V PORIADKU | [AGENTS.md](../AGENTS.md) používa 00–12, riadok C# 2.4.1 a výslovné pravidlo nadradenia | Žiadne |

## Pokrytie normatívneho kontrolného zoznamu

| Položka kontrolného zoznamu | Lekcia | Test | Výsledok |
| --- | --- | --- | --- |
| M1 Žiadne relácie; identifikátory nie sú oprávnením | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Zabezpečenie](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (volajúcemu B sa odmietne identifikátor volajúceho A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Otestované |
| M2 Bez inicializácie; na každú požiadavku `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [prvý server](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Otestované |
| M3 `server/discover`; pravidlá sondovania cez stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) a porty | Otestované |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Otestované (Python) |
| M5 Bez `ping`/`logging/setLevel`; na každú požiadavku `logLevel` | [príručka z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Otestované |
| M6 Úlohy voliteľné; získať/aktualizovať/zrušiť | [Praktické cvičenie s úlohami](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Otestované |
| M7 MRTR `input_required`, nový identifikátor, nepriehľadný viazaný stav | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Otestované |
| M8 `resultType`; neznáme hodnoty sa odmietajú; neprítomnosť sa povoľuje iba pre starších peerov | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Otestované |
| M9 Bez obnovenia SSE; nový identifikátor; bezpečnosť opakovania na úrovni aplikácie | [Praktické cvičenie s bránou](../05-AdvancedTopics/mcp-gateway-policy/README.md), [bočné procesy](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Otestované |
| m1 Vyjednávanie rozšírení | [Praktické cvičenie s úlohami](../05-AdvancedTopics/mcp-tasks/README.md), [voliteľné Beta](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Otestované |
| m2 Kľúče stôp W3C v `_meta` | [Praktické cvičenie s bránou](../05-AdvancedTopics/mcp-gateway-policy/README.md), [dve repliky](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Otestované |
| m3 Deterministické `tools/list` poradie | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Otestované |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; nie prihlasovacie údaje | [Praktické cvičenie s bránou](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Otestované |
| m5 `ttlMs`/`cacheScope`; súkromné vyrovnávacie pamäte; TTL nie je zisťovanie stavu | [Praktické cvičenie s vyrovnávacou pamäťou](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Otestované |
| m6 Chýbajúci zdroj `-32602`; akceptovať starý `-32002` | [príručka z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` otestované; akceptovanie `-32002` sa vyučuje (bez testovacieho prípravku starého servera zdrojov) |
| m7 RFC 9207 `iss` | [Zabezpečenie](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; podnikové testy | Otestované |
| m8 DCR `application_type` | [Zabezpečenie](../02-Security/README.md), [podnikový prepis 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` test DCR; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Otestované |
| m9 Prihlasovacie údaje viazané na vydavateľa | [Zabezpečenie](../02-Security/README.md) | `flow.test.ts`; podnikové testy v Pythone a TypeScripte | Otestované |
| m10 JSON Schema 2020-12; ľubovoľná hodnota JSON; bez siete `$ref`; ohraničená kompozícia | [Návrh nástrojov](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); testy výstupnej schémy 3.20 | Testované |
| m11 Nie `elicitation/complete`; režim URL pre citlivý vstup | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Testované |
| m12 Prideľovanie chýb | [príručka z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway, `-32021` Tasks, `-32022` 3.17 | Testované; učí sa „nikdy nevydávaj `-32002` ani `-32042`“ |
| D1 Korene, vzorkovanie a protokolové zaznamenávanie | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Testované náhrady: výslovné odmietnutie spracovania handle v `test_advanced.py`; pre každú požiadavku `logLevel` v [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Testované náhrady; dátum oprávnenosti 2027-07-28 je súčasťou výučby, nejde o prísľub odstránenia |
| D2 Staré HTTP+SSE | [príručka z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Staré holé `404` v `05-AdvancedTopics/tests/conftest.py` | Testované |
| D3 Vzorkovanie `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Žiadne | Učí sa: žiadna aktuálna vzorka neodosiela Sampling |
| D4 Iba kompatibilita DCR | [Zabezpečenie](../02-Security/README.md) | Test záložného riešenia DCR ponechaný | Testované |
| Číselné hranice PR 2710 | [príručka z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Žiadne | Učí sa: oprava generátora schémy bez vplyvu na beh |
| Životný cyklus SEP-2596, proces SEP-1850 | [príručka z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Žiadne | Uvádza sa ako proces, nie RPC |
| Obnovovacie tokeny SEP-2207 | [Voliteľná podniková téma](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test obnovovacieho tokenu odmietnutý | Testované |
| Kumulovanie rozsahov SEP-2350 | [Laboratórium gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Testy zvýšenia úrovne oprávnení | Testované |
| Poradie metadát AS SEP-2351 | [Voliteľná podniková téma](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test vydavateľa s cestou | Testované |
| PR 2463 zoznam = autorizovaná množina, môže byť prázdna | [príručka z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [laboratórium ukladania do vyrovnávacej pamäte](../04-PracticalImplementation/caching/README.md) | Prepnutie volajúceho v `test_caching.py` | Učí sa; zoznamy pre jednotlivých volajúcich sa precvičujú, prázdny autorizovaný zoznam nie |
| Stránkovanie: prázdny kurzor, jeden rozsah, kolísanie/opätovné čakanie | [Stránkovanie](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Testované |
| Zrušenie a rámcovanie HTTP | [Funkcie protokolu](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` prázdne) | Testované |
| SSE keep-alive, `X-Accel-Buffering: no` | [Funkcie protokolu](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Testované |
| životnosť stdio, ukončenie, jedinečnosť ID požiadaviek | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [v reálnom čase](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | testy zatvorenia stdin; test ID požiadavky v [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Testované |
| Žiadne tajomstvá vo formulároch; Roots nevynucujú obmedzenia; počet doplnení je obmedzený na 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Testy tajomstva v rámci v `test_url_mode.py` | Formuláre testované; limit 100 sa vysvetľuje (žiadna vzorka kurzu neimplementuje dopĺňanie) |
| SEP-2484 je bránou SEP | [README ku zhode](../.github/conformance/README.md) | Žiadne | Učí sa |
| Rozšírenie: Apps (Stabilné) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Existujúci hostiteľský projekt Apps | Vysvetlené porovnaním s hostiteľom bez používateľského rozhrania |
| Rozšírenie: EMA, Client Credentials (Stabilné) | [Voliteľná podniková téma](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Testované (lokálni vydavatelia) |
| Rozšírenie: Tasks (Beta) | [Laboratórium Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` je ID úlohy; zrušenie neznamená dokončenie | Testované |
| Rozšírenie: Skills, Server Cards, Events (Beta) | [Stránka porovnania](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Testované (voliteľná téma) |
| Rozšírenie: Experimental | [Stránka porovnania](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Žiadne | Učí sa: pripínať revízie, iba voliteľné témy |

## Zhrnutie zmien

| Stručný oddiel | Položka | Čo sa zmenilo | Súbory | Testy | Výsledok |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Nedostatok 1: súkromné ukladanie do vyrovnávacej pamäte | Klient vyrovnávacej pamäte s dvoma subjektmi; jedna `listChanged` invalidácia; MRTR sa nikdy neukladá do vyrovnávacej pamäte | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Úspešné |
| §1, §6.2 | Nedostatok 2: počúvanie a obnova | Lekcia 3.19 s dvoma zachytenými prúdmi, opätovným počúvaním a kľúčom operácie | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Úspešné |
| §1, §6.3 | Nedostatok 3: trvalé Tasks | Laboratórium Tasks v jazykoch Python a C# (Balík Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Úspešné |
| §1, §6.5 | Nedostatok 4: gateway | `x-mcp-header` zrkadlenie, overené pravidlá, zvýšenie úrovne oprávnení a trasovanie W3C | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Úspešné |
| §1, §6.7 | Nedostatok 5: migračná brána | Lekcia 3.20 so zmrazenými partnermi v piatich jazykoch | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Úspešné |
| §2 | Migračné karty SDK | Karty pre TypeScript, Python, C#, Rust a Java; Go/referenčná poznámka pre Ruby; poznámky o úrovniach a nástrojoch | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Súbory testov lekcie 3.20 | Úspešné |
| §2, §4 | C# 2.4.1 | Po regresných behoch sa pripnuté verzie zmenili z 2.4.0; pridaný balík Tasks | `.csproj` súbory v moduloch 03–05 | Súbory testov NuGet | Úspešné |
| §3 | Riadky matice nedostatkov | Všetkých 36 riadkov je teraz v poriadku, s poznámkami o zostávajúcich nedostatkoch | Pozrite si [maticu nedostatkov](#updated-gap-matrix) | Podľa zoznamu | Úspešné |
| §4 | Kontrola pripravenosti 3.18 | Kontrola čaká na skutočnú odpoveď; žiadne tvrdenie nebolo oslabené | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | spustenie §10 | Úspešné |
| §4 | Parita Javy a Rustu | Java 3.17 iba so základnými funkciami/testovacie prípravky 3.18 a portovanie starého partnera Java 3.20; Rust 3.17 s výberom Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Súbory testov Maven a Cargo | Úspešné |
| §4 | Výhrady k hostovaným službám | Stránky Foundry uvádzajú, že revízia hostovaného koncového bodu nie je potvrdená | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Žiadne (text) | Hotovo |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Staré označenia navigácie odstránené, adresy URL zachované; vety o životnom cykle prepracované | README lekcií | Žiadne (text) | Hotovo |
| §5 | Reálny čas a vedľajšie procesy | „Opýtať sa znova neskôr“, „povedať mi, keď sa to zmení“, „povedať mi, ako to pokračuje“ vedľa seba, po jednom zázname neúspešného priebehu | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Úspešné |
| §6.4 | Súhlas v režime URL | Režim formulára oproti režimu URL, presný cieľ, súhlas, bez prednačítania, opakovanie pri neznámom výsledku | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Úspešné |
| §6.6 | Discover neznamená dôveryhodnosť | Registry, Server Cards, `server/discover` a `tools/list` porovnané; lokálne `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Úspešné |
| §6.8 | Voliteľná podniková téma | Delegovanie používateľa, M2M, EMA ID-JAG, tri publiká, záložné riešenie | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Úspešné |
| §6.9 | Dve repliky | Samostatné procesy, zdieľané úložisko, recyklovaná replika, latencia a trasovania | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Úspešné; ACA NEOVERENÉ |
| §3 | Návrh nástrojov | Štruktúrované výsledky a bezpečnosť schémy | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Úspešné |
| §3 | Rozšírenia beta | Porovnanie označené podľa fázy a jedna voliteľná téma Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Úspešné |
| §3, §7 | Brána zhody | Pripnuté súbory testov klienta a servera; negatívne kontroly; streamovanie/identita/oprava pôvodu v kanonickom serveri | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 scenárov klienta, 37 scenárov testovacieho servera, obe negatívne kontroly a regresné testy gateway | Testovací server prechádza čisto; ukážka lekcie obsahuje 29 výslovne ohraničených základných kontrol |
| §7 Neskôr | Datované vzdialené pozorovania | Zachytená odmietnutá júlová sonda zisťovania a nezávisle zvolené staršie pripojenie, ktoré vyjednalo 2025-06-18; bez poverení a volaní nástrojov | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Päť `RemoteObservationTests` v migračnej súprave s 25 testami; iba lokálni partneri a zachované rámce | Úspešné; bez tvrdenia o podpore vzdialeného pripojenia v júli |
| §8 | Pokrytie | Každá položka kontrolného zoznamu je priradená | Pozrite si [pokrytie](#coverage-of-the-normative-checklist) | Podľa zoznamu | Hotovo |
| §0.7 | Pokyny pre prispievateľov | Rozsah 00–12, datovaná tabuľka SDK, pravidlo nahradenia | [AGENTS.md](../AGENTS.md), [záznam zmien](../changelog.md) | Žiadne (text) | Hotovo |
| §10 | Oprava zberu | Holé `pytest` v module 05 spúšťa iba súpravu testov modulu | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 úspešných | Úspešné |

## Definície dokončenia plánu vývoja

| Fáza | Definícia dokončenia | Stav |
| --- | --- | --- |
| Teraz | Na ceste študenta sa netvrdí, že existuje univerzálne nadviazanie spojenia ani že sa volá ako prvé | Splnené: lekcie Inspector a klienta boli prepísané; zdieľaný prepis odosiela `tools/list` prvý |
| Teraz | Test vyrovnávacej pamäte zlyhá, ak sa kľúče zdieľajú medzi subjektmi | Splnené: `test_caching.py` testy rozdelenia a prepnutia volajúceho |
| Teraz | CI uvádza presnú verziu, revíziu a scenár upstreamu; negatívny testovací prípad spôsobí zlyhanie úlohy | Splnené: `conformance.yml` pripína verziu, revíziu a súbor požiadaviek; `broken_server.py` zlyhá `sep-2575`. [Dôkazy z GitHub Actions](#observed-github-actions) pri uvedenej revízii |
| Teraz | Vyhodnotená oprava .NET | Splnené: 2.4.1 skontrolovaná a piny aktualizované |
| Ďalej | Zachytené dva samostatné prúdy | Splnené: záznamník wire protokolu 3.19 |
| Ďalej | Úloha prežije reštart klienta; úlohy sa nepoužívajú bez výslovného zapnutia | Splnené: `test_tasks.py` |
| Ďalej | Hlavička/konzistentnosť tela a identita overené | Splnené: testy brány |
| Ďalej | Žiadny test nepotrebuje produkčné poverenia | Splnené: používajú sa iba lokálne vydavateľské autority, loopback partneri a zmrazené údaje |
| Neskôr | Matica schopností s dôkazmi alebo dôvodom NEOVERENÉ pre každú bunku | Splnené: [matica schopností](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Neskôr | Časovo označené vzdialené pozorovania | Splnené pre verejný endpoint Learn: [snímky s dátumom a časom UTC a reprodukcia](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) oddeľujú očakávanú nepodporovanú júlovú sondu od katalógu z 2025-06-18. Hostitelia Foundry a interaktívne hostitelia zostávajú NEOVERENÍ |
| Neskôr | Po zverejnení znova skontrolovať rozšírenia Beta a cieľový termín marec 2027 | Odložené, kým nebude existovať označená stabilná revízia, ako vyžaduje zadanie |

### Akceptácia implementácie zosúladená

Brána dymového testu servera vo fáze Teraz nebola celým odporúčaním §3. Následné
doplnenie poskytuje klienta SDK zohľadňujúceho scenáre, všetkých 32 požadovaných klientskych
scenárov, samostatnú úlohu CI klienta a uchované výsledky. Obmedzenia
[zhody](../.github/conformance/README.md#read-the-results-with-care)
stále rozlišujú pokrytie úplnej testovacej sady od kanonického servera basketu a
nepodporované informačné scenáre od povinných zlyhaní.

Predtým otvorené položky implementácie boli zosúladené s ich commitmi
a dôkazmi o vykonaní. Sledovanie prekladu je na žiadosť používateľa vylúčené,
pretože preklady sa generujú automaticky.

## Otvorené rozhodnutia a predvolené nastavenia

Správcovia by mali potvrdiť tieto predvolené nastavenia.

1. **Povinná brána interoperability:** Python a TypeScript. Kanonickým
   cieľom zhody je server Python z lekcie 3.17.
2. **Garantované rozšírenia:** Aplikácie (Stabilné) a Tasks (Beta). Všetko ostatné je
   voliteľné.
3. **Platené nasadenie v cloude:** voliteľná možnosť, nie hodnotený výsledok.
4. **Bez záruky pre každú bunku:** Limity rozšírení Javy, dve upozornenia týkajúce sa hostiteľského prostredia
   a chýbajúci modul Go sú uvedené v matici schopností.
5. **Pripnutie zhody:** zadanie uvádzalo v0.1.16, ktoré predchádza júlovému
   súboru požiadaviek. Brána pripína verziu `0.2.0-alpha.12` k `c37eec8` pomocou
   `--requirements 2026-07-28`. Nahraďte ju prvým stabilným vydaním, ktoré
   obsahuje júlový súbor požiadaviek.

### Poznámky pre správcov

- TypeScript, C# a Rust `Auto` sa vracajú k `initialize` po stdio
  `-32010`. Laboratórne cvičenia chránia pred takýmto znížením úrovne; táto ochrana je praktické cvičenie, nie pravidlo
  špecifikácie. Zatiaľ nebol nahlásený žiadny problém upstream.
- Interný proxy server npm sa nachádza v adresách URL niektorých súborov lock. `resolved` Adresy URL.
- Ukážky Aspire a Foundry stále načítavajú staršie balíky MCP ako tranzitívne závislosti.
- `openai==3.61.0` (pripnutie Dependabotu upstream) nebolo na zostavovacom počítači dostupné v
  zrkadle; inštaláciu CI modulu 05 sa nepodarilo lokálne reprodukovať.
- markdownlint (predvolené pravidlá) nevykazujú žiadne nové zásahy pravidiel v porovnaní so základným
  commitom, okrem dĺžky riadka (MD013, ktorá už patrí do základného nastavenia,) a jedného MD034 v
  `08-BestPractices/tool-design/README.md`. Táto samostatná e-mailová adresa je zámerná:
  `test_lesson_readme_lists_every_fixture_request` kontroluje, či README
  obsahuje každú požiadavku na prípravu testovacích dát doslovne.

## NEOVERENÉ položky

| Položka | Dôvod |
| --- | --- |
| Lokálne spustenia Windows na Pythone 3.13.17 | Lokálne bola dostupná iba verzia 3.13.14; pozorovaný pracovný postup Linuxu je nakonfigurovaný na verziu 3.13.17 |
| Obnovenia balíkov z verejných npm a PyPI | Obnovenia používali interné zrkadlo |
| Informačné scenáre brány klienta | Sedem neimplementovaných rozšírení/prípadov po vydaní sa ponecháva ako nepodporovaných a nehodnotí sa v júli. Povinné scenáre sa testujú |
| Inspector 2.17.0 | Vyžaduje interaktívnu reláciu prehliadača |
| Politika APIM | Nepoužije sa; vyžadovala by platenú bránu |
| Nasadenie ACA s dvoma replikami | Voliteľná platená možnosť |
| Skutočné Entra alebo Okta, SAML, tok PKCE v prehliadači | Zámerne sa používajú iba lokálne vydavateľské autority |
| Lokálne ukážky Rustu vo Windows, ktoré potrebujú kompilátor C | Na lokálnom počítači nie je kompilátor; ich ukážkové úlohy CI prešli v Linuxe pri uvedenej revízii |
| Integrácia hostiteľa AI Toolkit modulu 10 | Jeho offline ukážková úloha CI prešla; tým sa však netestuje skutočný hostiteľ AI Toolkit |
| Hostované revízie Foundry a interoperabilita s interaktívnym hostiteľom | Časovo označené vzdialené pozorovanie sa týka iba verejného endpointu Learn a klienta Python SDK; nepoužil sa žiadny tenant endpoint, skutočné poverenie, Inspector ani VS Code |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` od skutočného partnera | Súprava používa SDK priamo; žiadny zmrazený partner tieto chyby neposiela, preto ich pokrýva prenos so stubom |
| Špecifikácia Tasks nad rámec `ext-tasks@cc9aaac` | rozšírenia Beta sa môžu zmeniť |
| Tasks v TypeScripte alebo Ruste; Rust 3.18; odbery mimo Pythonu | Mimo povinných jazykov uvedených v zadaní |

## Následné kroky týkajúce sa prekladu

Na žiadosť používateľa vylúčené: preklady sa generujú automaticky.
Nemenili sa žiadne preložené súbory ani konfigurácia prekladu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->