# Správa o implementácii medzier v produkčnej pripravenosti

Táto lekcia sa zameriava na [špecifikáciu MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Dátum správy:** 2026-12-05.
**Stručný prehľad:** „MCP pre začiatočníkov: v čom súčasný kurz zaostáva za produkčným nasadením“,
auditovaný `063e064` voči stabilnej revízii 2026-07-28.
**Základná vetva:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Rozsah:** anglické zdroje v moduloch 00–12, koreňové dokumenty a CI. Nebol upravený žiadny súbor v
`translations/` ani v `translated_images/` .

> [!NOTE]
> Táto správa nahrádza tvrdenia o otvorených medzerách v
> [inventári migrácie k 2026-07-28](mcp-2026-07-28-migration.md) v prípadoch, keď sa tieto dva dokumenty
> nezhodujú. Inventár zostáva nezmenený ako datovaná história auditu.

## Ako čítať výsledky

**Chýbajúca brána pre klienta/server je teraz implementovaná.** Zosúladenie plánu
z 5. decembra zistilo, že pôvodná brána testovala iba servery. Následná úprava
pridáva všetkých 32 povinných upstreamových scenárov klienta a negatívny klient, pričom
zachováva dôkazy. Všetkých 36 riadkov matice je OK podľa nižšie uvedených kritérií/testovacieho
prípravku, nejde však o certifikáciu pripravenosti na produkciu. Opravených bolo päť kanonických
zlyhaní servera; **29 zostáva výslovne označených ako
neimplementované v rozsahu lekcie**.

- **Testované** znamená, že kontrolované správanie pokrýva test uložený v repozitári a ten prešiel v
  nižšie uvedenom prostredí.
- **Vysvetlené** znamená, že lekcia objasňuje pravidlo, ale žiadna ukážka v kurze nemá
  spustiteľnú podobu, ktorá by ho overila. Dôvod je uvedený.
- **NEOVERENÉ** znamená, že kontrola nebola spustená, s uvedením dôvodu.
- Stav OK v matici medzier znamená, že odporúčané opatrenie zo stručného prehľadu bolo
  vykonané a jeho prípravok alebo test prešiel. Nejde o certifikáciu každej
  implementácie v kurze.

## Prostredie

| Nástroj | Použitá verzia | Cieľ repozitára |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (nebol dostupný na zostavovacom počítači; presná oprava NEOVERENÁ) |
| `mcp` (SDK pre Python) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| SDK pre .NET | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Upstreamová zhoda | `@modelcontextprotocol/conformance@0.2.0-alpha.12` na `c37eec8` | Pozrite si [pripnutú verziu zhody](#open-decisions-and-defaults) |

Všetky lokálne spustenia prebehli v systéme Windows 11. Obnovenie balíkov použilo interné zrkadlo, preto obnovenie z verejného
npm alebo PyPI nie je OVERENÉ.

Vyššie uvedené lokálne prostredie sa líši od
[pozorovaných spustení GitHub Actions](#observed-github-actions).
[Datované vzdialené pozorovania](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
použili toho istého klienta Python, bez prihlasovacích údajov a volaní nástrojov.

## Reprodukcia časti 10

| Príkaz | Výsledok |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 testov OK vrátane localhost/akceptovanie Origin 127.0.0.1 a odmietnutie externého Origin |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 testov OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 úspešných |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 úspešných |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 úspešných |

Všetkých päť príkazov sa opakovane spustilo 5. decembra po zmenách vzdialených pozorovaní.
Po zmene Origin pre loopback sa znova spustili testy protokolu 3.17 a obe upstreamové
spustenia servera: server lekcie má 29 známych, 0 neočakávaných a 0 zastaraných
kontrolných zlyhaní v základnej sade, pričom referenčný prípravok prešiel všetkými 37 povinnými scenármi
bez základnej sady. Rozšírená migračná sada samostatne úspešne prešla **25 testami,
21 podtestami**; a jej päť testov pozorovania používa iba loopback alebo zmrazené rámce.

Kontrola pripravenosti HTTP v 3.18 už pri prvom spustení za studena nevyprší. Oprava
je v [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
žiadne tvrdenie nebolo oslabené.

### Ukážkové CI a jazykové sady

Spúšťač ukážok je [`samples_ci.py`](../../../.github/scripts/samples_ci.py), riadený
nástrojom [`samples.json`](../../../.github/samples.json). Jeho vlastné jednotkové testy prešli (55 OK,
vrátane výberu offline migračnej sady, keď sa zmení vzdialený záznam).
Ide o výsledky jednotlivých sád, nie o mieru úspešnosti celého kurzu.

| Ekosystém | Výsledok | Nespustené, dôvod |
| --- | --- | --- |
| npm (TypeScript) | Úspech | Žiadny |
| pip (Python) | Úspech | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` NEOVERENÉ (vyžaduje hostiteľa AI Toolkit). Príkaz sady modulu 05 prejde (33 úspešných), ale inštalácia v CI je NEOVERENÁ, pretože zrkadlo zaostáva za `openai==3.61.0`, upstreamovým pripnutím Dependabot |
| NuGet (.NET) | Úspech | Žiadny |
| Maven (Java) | Úspech | Žiadny |
| Cargo (Rust) | Úspech | `03-llm-client` a `06-http-streaming` server HTTP potrebujú na kompiláciu kompilátor C `ring`/`aws-lc-sys`; na tomto počítači NEOVERENÉ |
| Upstreamová zhoda | Následné lokálne spustenia: všetkých 32 povinných scenárov klienta prešlo (402 kontrol); všetkých 37 povinných scenárov servera prípravku prešlo; oba negatívne kontrolné scenáre zlyhali presne podľa očakávania; kanonický server má 29 známych, 0 neočakávaných a 0 zastaraných zlyhaní | Skoršie GitHub Actions na `def2bac38` pokrývali iba servery a 34 kanonických zlyhaní; tieto výsledky nepotvrdzujú následnú úpravu |

Samostatný `pytest` v `05-AdvancedTopics` sa používal na rekurzívne zhromažďovanie priečinkov laboratórnych cvičení
kde sa názvy `client.py` a `server.py` prekrývajú.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) teraz obmedzuje spúšťanie
na sadu modulu, v súlade s príkazom CI. Laboratórne cvičenia si zachovávajú vlastné
`unittest` príkazy.

### Pozorovania GitHub Actions

Spustenie [testu zhody](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
sa úspešne dokončilo **2026-12-05 o 01:58:02 UTC** pre
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Jeho protokoly uvádzajú:

- Kanonický server: 34 známych zlyhaní v základnej sade, 0 neočakávaných, 0 zastaraných.
- Server prípravku: žiadne neúspešné povinné kontroly.
- Negatívny prípravok: kód ukončenia 1 presne pri troch očakávaných kontrolách verzie.

Spustenie [ukážkového CI](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
pre tú istú revíziu sa úspešne dokončilo **2026-12-05 o 02:08:12 UTC**:
všetkých **58 úloh** bolo úspešných (výber plus 57 ukážkových úloh). Zahŕňa to
testy autentifikácie TypeScript, ovládače wire protokolu, Python,/kontrakty .NET a sady Java/a Rust.
Workflow bežal na `ubuntu-24.04`; päť jazykových úloh lekcie 3.20 vrátane
nových offline testov vzdialených pozorovaní prešlo. Ide o výsledky úloh
workflow, nie o mieru úspešnosti testovacích prípadov v celom kurze.

Tieto spustenia nahrádzajú skoršie dôkazy z `da9ffd081`, vrátane
predchádzajúcej výhrady správy o čakajúcom overení v Linuxe. Potvrdzujú iba uvedenú revíziu;
ani úloha vo fronte, ani úspech skoršej revízie nepotvrdzuje novší commit.

### Následná kontrola zhody, 5. decembra

Nová brána [pre klienta](../.github/conformance/README.md#sdk-client-and-negative-client)
nemá základnú sadu zlyhaní. Všetkých 32 povinných scenárov prešlo vrátane
prípadov s neplatným vydavateľom, zvýšenia rozsahu oprávnení, metadát, zrkadlenia hlavičiek a MRTR.
Sedem ďalších informačných scenárov tento ovládač výslovne nepodporuje; ich
upstreamové zlyhania sa uchovávajú samostatne.

Klient s chýbajúcimi metadátami zlyháva iba pri
`request-metadata:sep-2575-client-populates-meta`. Sedem testov spúšťača pokrýva
chýbajúce výsledky, neočakávané úspechy a nesprávne zlyhania. Dva testy so skutočnou bránou
pokrývajú opravený prúd odberu a metadáta identity. Všetkých päť príkazov §10
si po zmenách zachováva zaznamenaný počet úspešných testov.

Kanonická základná sada sa zmenšila z 34 na 29 po oprave vyrovnávaných odpovedí listen,
pridaní metadát verzie repliky a povolení Origin iba z loopbacku
v jazykových portoch HTTP 3.17.
Každá zostávajúca položka je označená ako `not implemented in lesson scope`;
ukážka s dvojicou nástrojov tieto možnosti upstreamového prípravku neposkytuje.
Samostatne referenčný prípravok v plnom rozsahu prechádza všetkými 37 povinnými scenármi servera
bez základnej sady. Výsledok prípravku nepotvrdzuje ukážku z lekcie.

Pripnutý `json-schema-ref-no-deref` simulátor klienta vyžaduje výslovne
vybratý starší životný cyklus. Jeho úspešný výsledok potvrdzuje bezpečné `$ref` spracovanie, nie podporu júlového wire protokolu
. Ovládač zaznamenáva túto výnimku spolu s ostatnými dôkazmi o wire protokole.

## Aktualizovaná matica medzier

Každý riadok zachováva znenie oblasti zo stručného prehľadu. Čísla riadkov v prehľade sa vzťahujú
na auditovaný commit.

| Oblasť špecifikácie | Predtým | Teraz | Dôkazy | Zvyškové problémy alebo prekážky |
| --- | --- | --- | --- | --- |
| Moderné obálky požiadaviek a chyby verzie | OK | OK | Anotovaná obálka v [prvom serveri](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) kontroly `-32022` s `supported`/`requested` | Žiadne |
| Musí klient najprv vykonať zisťovanie? | NESPRÁVNE | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) teraz uvádza „tento klient vykoná zisťovanie ako prvý“ a zobrazuje dve platné prvé požiadavky; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) odosiela `tools/list` ako prvú modernú požiadavku v piatich jazykoch | Žiadne |
| Polia identity verzus autentifikácia | NEKONZISTENTNÉ | OK | [Security](../02-Security/README.md) a [Core Concepts](../01-CoreConcepts/README.md) sa zhodujú: identita je odporúčaná (SHOULD) a predstavuje konvenciu ukážky. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Žiadne |
| Kompatibilita stdio a záložný postup | POVRCHNÉ | OK | Zmrazené protistrany v [lekcii 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 testov vrátane ochranných opatrení pre vzdialené pozorovania) plus porty pre TypeScript, C#, Rust a Java. Chyby oprávnení sa odlišujú od záložného postupu | Vzdialené pozorovania nepotvrdzujú podporu hostovaného júlového vydania |
| Žiadne relácie; identifikátory prideľuje server | OK | OK | Znenie „lístok na uplatnenie nároku“ v [3.17](../03-GettingStarted/17-stateless-core/README.md); identifikátor volajúceho A sa odmietne pre volajúceho B v [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Žiadne |
| Povinné hlavičky HTTP a zastarané GET | OK | OK | Negatívne prípady hlavičiek znovu použité v [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), vrátane `test_tools_list_without_mcp_name_passes` | Žiadne |
| Zrkadlenie vlastných parametrov a pravidlá brány | POVRCHNÉ | OK | [Laboratórne cvičenie s bránou](../05-AdvancedTopics/mcp-gateway-policy/README.md): anotované neobsahujúce tajné údaje `region`, platné/neplatné anotácie, nesúlad tela; Python (44 testov) a [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Voliteľná politika APIM sa nepoužíva na aktívnej bráne (NEOVERENÉ; žiadne platené zdroje) |
| Zahodená odpoveď SSE, opakovania | POVRCHNÉ | OK | Testy zahodenej odpovede brány (nové ID požiadavky nezopakuje zápis); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [stopy v reálnom čase](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Stopy v reálnom čase používajú prenosy v pamäti |
| Odbery verzus oznámenia požiadaviek | POVRCHNÉ | OK | [Lekcia 3.19](../03-GettingStarted/19-subscriptions/README.md): potvrdenie, filter, ID odberu, zrušenie a opätovné prihlásenie na odber, `test_graceful_close_then_relisten_and_refetch`; [záznamník wire komunikácie](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | iba Python |
| Polia vyrovnávacej pamäte a stabilné poradie nástrojov | OK | OK | Kontroly 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Žiadne |
| Súkromná vyrovnávacia pamäť, stránkovanie, ekonomika vyrovnávacej pamäte promptov | POVRCHNÉ | OK | [Laboratórne cvičenie s vyrovnávacou pamäťou](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: bez vyrovnávacej pamäte/s vyrovnávacou pamäťou/počty po vypršaní platnosti, odlišné kurzory, prepnutie volajúceho, jedno `listChanged` zneplatnenie, MRTR sa nikdy neukladá do vyrovnávacej pamäte, stabilita prefixu promptu sa meria samostatne); [Port TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Stabilita prefixu promptu sa meria v bajtoch, nie podľa zásahov do vyrovnávacej pamäte poskytovateľa |
| Chyby zdrojov a rezervované chyby | OK | OK | Rýchly prehľad chýb v [sprievodcovi z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) pokrýva `-32021`, starý server `-32002` a rezervovaný rozsah | Žiadne |
| Odstránené metódy a zastarané protokolovanie | OK | OK | Poznámka k úrovni protokolovania na referenčnej karte; `ping` a `logging/setLevel` vráti `404` s `-32601` v [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Žiadne |
| Šírenie trasovania cez skok MCP | SHALLOW | OK | W3C `traceparent`/`tracestate`/`baggage` kontroly v testoch brány; korelované trasovania naprieč dvoma procesmi v [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Nespúšťa sa žiadny exportér |
| MRTR a `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) odmieta neznámu hodnotu a obmedzuje význam „neprítomné znamená úplné“ na starších partnerov | Žiadne |
| Vyvolanie v režime URL | SHALLOW | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): presná cieľová adresa, súhlas, žiadne prednačítanie, žiadne tajné údaje v rámcoch, opakovanie pokusu na získanie výsledku, žiadne `elicitation/complete`; parita v Jave [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Nespúšťa sa žiadny prehliadač; cieľová adresa je lokálna testovacia pomôcka |
| Korene/Vzorkovanie ako koncepty kompatibility | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) zachováva svoju URL a presmerovanie; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) začína explicitnými argumentmi; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) je „Zavolať model priamo“ | Žiadne |
| Všeobecné vyjednávanie rozšírení | SHALLOW | OK | Rovnaká požiadavka s rozšírením aj bez neho v [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) a [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); náhradné riešenie pri nepodpore EMA | Žiadne |
| Politika vydávania rozšírení | OUTDATED | OK | Experimentálne, Beta a Stabilné, ako aj podpora balíka vs. protokolu vs. hostiteľa v [sprievodcovi z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Žiadne |
| Asynchrónne úlohy | SHALLOW | OK | [laboratórium úloh](../05-AdvancedTopics/mcp-tasks/README.md): voliteľné zapnutie, okamžité spracovanie vs. úloha, reštart, dotazovanie s náhodným oneskorením, `tasks/update`, koncový výsledok, zámer zrušenia, nesprávny volajúci; Python (21 testov) a C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Špecifikácia úloh pripnutá na `ext-tasks@cc9aaac`; laboratórne úlohy v TypeScripte ani Ruste nie sú k dispozícii |
| Aplikácie MCP | OK | OK | Porovnanie hostiteľa bez používateľského rozhrania v [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Žiadne |
| Rozšírenie pre spravované podnikové overovanie a M2M | MISSING | OK | [Voliteľná podniková časť](../05-AdvancedTopics/mcp-enterprise-auth/README.md): sedem prepisov HTTP, Python (33 testov) a TypeScript (13); tri odlišné skupiny príjemcov, odmietnutie nesprávnej skupiny a náhradné riešenie pri nepodpore | Iba lokálni vydavatelia: skutočné Entra a Okta, tvrdenia SAML a údaj `server/discover` sú UNVERIFIED |
| Zručnosti, karty serverov, udalosti | MISSING | OK | [Porovnávacia stránka](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) s fázou a dátumom; jedna ohraničená voliteľná časť v [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 testov); kontroly kariet a zručností v [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Zručnosti sa testujú iba na strane hostiteľa |
| OAuth, metadáta zdrojov, CIMD/DCR | OK | OK | Poradie registrácie uvedené v [Zabezpečenie](../02-Security/README.md); test náhradného riešenia DCR je zachovaný | Žiadne |
| Kontroly zámeny RFC 9207 | OK | OK | Lekcia odkazuje na `flow.test.ts` prípad a uvádza troch vydavateľov | Žiadne |
| Rozsahy a zvýšenie úrovne prístupu | SHALLOW | OK | Zjednotenie rozsahov, obmedzené opakovanie pokusov, odmietnutie zachová existujúci prístup: testy zvýšenia úrovne prístupu v bráne | Bez toku prehliadača PKCE (UNVERIFIED) |
| Obnovovacie tokeny a zisťovanie vydavateľa podľa cesty | SHALLOW | OK | Poradie zisťovania vydavateľa podľa cesty a odmietnutý obnovovací token v podnikových testoch; ani jedno nerozširuje prístup | Žiadne |
| Prepúšťanie tokenov, deputy, SSRF, krádež identifikátora | OK | OK | „Únos identifikátora stavu“ pre moderné koncové body v [Zabezpečenie](../02-Security/README.md) | Žiadne |
| Otrávenie nástrojov, vložený výstup nástroja, dodávateľský reťazec | SHALLOW | OK | Offline brána v [zisťovanie vs. dôvera](../06-CommunityContributions/discover-vs-trust/README.md): zmenený opis vyžaduje nové schválenie, výstup zostáva údajmi; kontroly návrhu nástrojov | Žiadne |
| Register/zisťovanie/publikovanie | SHALLOW | OK | Lokálne `server.json` overené podľa pripnutej schémy; identita balíka a menný priestor zosúladené; bez verejného odoslania | Žiadne |
| Inspector, kontrakty a regresné testy | SHALLOW | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) teraz zahŕňa 32 povinných scenárov klienta SDK a 37 povinných scenárov testovacieho servera, zachované záznamy protokolu a negatívne kontroly s presným zlyhaním pre obe roly; [výsledky následnej kontroly](#conformance-follow-up-december-5) | Kanonický server zachováva 29 kontrol označených ako `not implemented in lesson scope`; bezchybný výsledok testovacej pomôcky ho nepotvrdzuje. Jeden simulátor klienta z upstreamu je výslovne zastaraný; sedem informačných scenárov tento ovládač nepodporuje. Inspector 2.17.0 zostáva UNVERIFIED |
| Škálovanie, serverless a náklady/latencia | SHALLOW | OK | [Laboratórium s dvoma replikami](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): samostatné procesy, zdieľané úložisko, obmenená replika, latencia a korelované trasovania (7 testov) | Nasadenie ACA je voliteľná časť, nespúšťa sa (UNVERIFIED; platené) |
| Návrh nástrojov a štruktúrované výsledky | SHALLOW | OK | [Návrh nástrojov](../08-BestPractices/tool-design/README.md) (37 testov): výstupy typu pole a skalár, zlyhanie schémy, obmedzené skladanie, iba lokálne `$ref` | Výber nástroja modelom používa deterministický stub, nie aktívny model |
| Prázdny kurzor stránkovania | OK | OK | Prázdne a vynechané kurzory sa testujú samostatne v [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Žiadne |
| Migrácia medzi jazykmi | INCONSISTENT | OK | Jeden [zdieľaný prepis protokolu](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [karty](../../../03-GettingStarted/20-migrate-legacy-peer/cards) pre každý jazyk; [matica schopností](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) so [zachyteniami Learn s dátumom](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) a očakávanou nepodporovanou modernou sondou | Go a Ruby sú iba referenčné poznámky; hostované revízie Foundry zostávajú UNVERIFIED |
| Pokyny pre prispievateľov a aktuálnosť dôkazov | OUTDATED | OK | [AGENTS.md](../AGENTS.md) používa rozsah 00–12, riadok C# 2.4.1 a explicitné pravidlo nahradenia | Žiadne |

## Pokrytie normatívneho kontrolného zoznamu

| Položka kontrolného zoznamu | Lekcia | Test | Výsledok |
| --- | --- | --- | --- |
| M1 Bez relácií; identifikátory nie sú oprávnením | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Zabezpečenie](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (volajúcemu B bol odopretý prístup k identifikátoru volajúceho A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Otestované |
| M2 Bez inicializácie; pre každú požiadavku `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [prvý server](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Otestované |
| M3 `server/discover`; pravidlá sondy stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) a porty | Otestované |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Otestované (Python) |
| M5 Bez `ping`/`logging/setLevel`; pre každú požiadavku `logLevel` | [sprievodca z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Otestované |
| M6 Úlohy voliteľné; získať/aktualizovať/zrušiť | [laboratórium úloh](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Otestované |
| M7 MRTR `input_required`, nové ID, nepriehľadný viazaný stav | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Otestované |
| M8 `resultType`; neznáme sa odmieta; neprítomné iba pre starších partnerov | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Otestované |
| M9 Bez obnovenia SSE; nové ID; bezpečné opakovanie na úrovni aplikácie | [laboratórium brány](../05-AdvancedTopics/mcp-gateway-policy/README.md), [pomocné procesy](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Otestované |
| m1 Vyjednávanie rozšírení | [laboratórium úloh](../05-AdvancedTopics/mcp-tasks/README.md), [voliteľná časť Beta](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Otestované |
| m2 Kľúče trasovania W3C v `_meta` | [laboratórium brány](../05-AdvancedTopics/mcp-gateway-policy/README.md), [dve repliky](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Otestované |
| m3 Deterministické `tools/list` poradie | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Otestované |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; nie prihlasovacie údaje | [laboratórium brány](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Otestované |
| m5 `ttlMs`/`cacheScope`; súkromné vyrovnávacie pamäte; TTL nie je dotazovanie | [laboratórium ukladania do vyrovnávacej pamäte](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Otestované |
| m6 Chýbajúci zdroj `-32602`; prijímať staré `-32002` | [sprievodca z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` otestované; prijímanie `-32002` sa vyučuje (bez testovacej pomôcky starého servera zdrojov) |
| m7 RFC 9207 `iss` | [Zabezpečenie](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; podnikové testy | Otestované |
| m8 DCR `application_type` | [Zabezpečenie](../02-Security/README.md), [podnikový prepis 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` test DCR; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Otestované |
| m9 Prihlasovacie údaje priradené podľa vydavateľa | [Zabezpečenie](../02-Security/README.md) | `flow.test.ts`; podnikové testy v Pythone a TypeScripte | Otestované |
| m10 JSON Schema 2020-12; ľubovoľná hodnota JSON; bez siete `$ref`; ohraničená kompozícia | [Návrh nástrojov](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); testy výstupnej schémy 3.20 | Otestované |
| m11 Nie `elicitation/complete`; režim URL pre citlivý vstup | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Otestované |
| m12 Priraďovanie chýb | [sprievodca z 28. 7. 2026](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` brána, `-32021` úlohy, `-32022` 3.17 | Otestované; vysvetľuje sa „nikdy nevysielať `-32002` ani `-32042`“ |
| D1 Korene, vzorkovanie, protokolové logovanie | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Náhrady otestované: explicitné zamietnutie obsluhy v `test_advanced.py`; pre každú požiadavku `logLevel` v [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Náhrady otestované; dátum oprávnenosti 28. 7. 2027 sa vysvetľuje, nie je to prísľub odstránenia |
| D2 Staré HTTP+SSE | [sprievodca z 28. 7. 2026](../01-CoreConcepts/mcp-2026-07-28.md) | Zastarané holé `404` v `05-AdvancedTopics/tests/conftest.py` | Otestované |
| D3 Vzorkovanie `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Žiadne | Vysvetľuje sa: žiadna aktuálna vzorka neposiela vzorkovanie |
| D4 DCR iba na zabezpečenie kompatibility | [Bezpečnosť](../02-Security/README.md) | Zachovaný záložný test DCR | Otestované |
| Číselné hranice PR 2710 | [sprievodca z 28. 7. 2026](../01-CoreConcepts/mcp-2026-07-28.md) | Žiadne | Vysvetľuje sa: oprava generátora schém bez vplyvu na beh programu |
| Životný cyklus SEP-2596, proces SEP-1850 | [sprievodca z 28. 7. 2026](../01-CoreConcepts/mcp-2026-07-28.md) | Žiadne | Vysvetľuje sa ako proces, nie ako RPC |
| Obnovovacie tokeny SEP-2207 | [Voliteľná téma pre podniky](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test obnovovacieho tokenu zamietnutý | Otestované |
| Zhromažďovanie rozsahov SEP-2350 | [Laboratórium brány](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Testy zvýšenia úrovne | Otestované |
| Poradie metadát AS v SEP-2351 | [Voliteľná téma pre podniky](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test vydavateľa s cestou | Otestované |
| Zoznam v PR 2463 = autorizovaná množina, môže byť prázdna | [sprievodca z 28. 7. 2026](../01-CoreConcepts/mcp-2026-07-28.md), [laboratórium ukladania do vyrovnávacej pamäte](../04-PracticalImplementation/caching/README.md) | Prepnutie volajúceho v `test_caching.py` | Vysvetlené; zoznamy pre jednotlivých volajúcich sa testujú, prázdny autorizovaný zoznam nie |
| Stránkovanie: prázdny kurzor, jeden rozsah, náhodné oneskorenie/spätné čakanie | [Stránkovanie](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Otestované |
| Zrušenie a rámcovanie HTTP | [Funkcie protokolu](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` prázdny) | Otestované |
| Udržiavacie správy SSE, `X-Accel-Buffering: no` | [Funkcie protokolu](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Otestované |
| Životnosť stdio, vypínanie, jedinečnosť ID požiadaviek | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [v reálnom čase](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | testy zatvorenia stdin; test ID požiadavky v [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Otestované |
| Vo formulároch nie sú tajné údaje; Roots nevynucujú pravidlá; počet dokončení je obmedzený na 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Testy tajných údajov v rámci v `test_url_mode.py` | Formuláre otestované; limit 100 sa vysvetľuje (žiadna ukážka v kurze neimplementuje dokončovanie) |
| SEP-2484 je podmienkou SEP | [README o zhode](../.github/conformance/README.md) | Žiadne | Vysvetlené |
| Rozšírenie: Apps (Stabilné) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Existujúci hostiteľský projekt Apps | Vysvetlené na porovnaní s hostiteľom bez používateľského rozhrania |
| Rozšírenie: EMA, klientské poverenia (Stabilné) | [Voliteľná téma pre podniky](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Otestované (lokálni vydavatelia) |
| Rozšírenie: Tasks (Beta) | [Laboratórium Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` je ID úlohy; zrušenie neznamená dokončenie | Otestované |
| Rozšírenie: Skills, Server Cards, Events (Beta) | [Stránka porovnania](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Otestované (voliteľná téma) |
| Rozšírenie: Experimentálne | [Stránka porovnania](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Žiadne | Vysvetlené: pripnúť revízie, iba voliteľné témy |

## Súhrn zmien

| Stručná časť | Položka | Čo sa zmenilo | Súbory | Testy | Výsledok |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Nedostatok 1: súkromné ukladanie do vyrovnávacej pamäte | Klient vyrovnávacej pamäte s dvoma identitami; jedno `listChanged` zneplatnenie; MRTR sa nikdy neukladá do vyrovnávacej pamäte | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Úspešne |
| §1, §6.2 | Nedostatok 2: počúvanie a obnova | Lekcia 3.19 s dvoma zachytenými prúdmi, opätovným počúvaním a kľúčom operácie | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Úspešne |
| §1, §6.3 | Nedostatok 3: trvalé Tasks | Laboratórium Tasks v jazykoch Python a C# (Balík Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Úspešne |
| §1, §6.5 | Nedostatok 4: brána | `x-mcp-header` zrkadlenie, autentifikované pravidlá, zvýšenie úrovne a trasovanie W3C | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Úspešne |
| §1, §6.7 | Nedostatok 5: migračná brána | Lekcia 3.20 so zmrazenými partnermi v piatich jazykoch | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Úspešne |
| §2 | Migračné karty SDK | Karty pre TypeScript, Python, C#, Rust a Java; Go/referenčná poznámka Ruby; poznámky o úrovniach a nástrojoch | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Sady testov lekcie 3.20 | Úspešne |
| §2, §4 | C# 2.4.1 | Po regresných testoch sa verzie presunuli z 2.4.0; pridaný balík Tasks | `.csproj` súbory v moduloch 03–05 | Sady testov NuGet | Úspešne |
| §3 | Riadky matice nedostatkov | Všetkých 36 riadkov je teraz v poriadku, s poznámkami o zvyšných nedostatkoch | Pozrite si [maticu nedostatkov](#updated-gap-matrix) | Podľa zoznamu | Úspešne |
| §4 | Kontrola pripravenosti 3.18 | Kontrola čaká na skutočnú odpoveď; žiadne overenie nebolo oslabené | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | spustenie §10 | Úspešne |
| §4 | Zhoda Java a Rust | Java 3.17 iba so základnými funkciami/Prípravné dáta 3.18 a port Java 3.20 pre starého partnera; Rust 3.17 s výberom Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Sady testov Maven a Cargo | Úspešne |
| §4 | Upozornenia pre hostované prostredie | Stránky Foundry uvádzajú, že revízia hostovaného koncového bodu nie je overená | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Žiadne (text) | Hotovo |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Staré názvy navigácie boli vyradené, adresy URL zachované; vety o životnom cykle boli prepísané | Súbory README lekcií | Žiadne (text) | Hotovo |
| §5 | Komunikácia v reálnom čase a pomocné procesy | „Opýtaj sa znova neskôr“, „ozvi sa, keď sa to zmení“, „povedz mi, ako to pokračuje“ vedľa seba, po jednej stope zlyhania ku každému | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Úspešne |
| §6.4 | Súhlas pre režim URL | Režim formulára verzus režim URL, presný cieľ, súhlas, bez predbežného načítania, opakovanie pri neznámom výsledku | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Úspešne |
| §6.6 | Discover neznamená dôveru | Register, Server Cards, `server/discover` a `tools/list` porovnané; lokálne `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Úspešne |
| §6.8 | Voliteľná téma pre podniky | Delegovanie používateľa, M2M, EMA ID-JAG, tri publiká, záložná možnosť | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Úspešne |
| §6.9 | Dve repliky | Samostatné procesy, zdieľané úložisko, recyklovaná replika, latencia a stopy | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Úspešne; ACA NEOVERENÉ |
| §3 | Návrh nástrojov | Štruktúrované výsledky a bezpečnosť schém | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Úspešne |
| §3 | Beta rozšírenia | Porovnanie označené podľa fázy a jedna voliteľná téma Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Úspešne |
| §3, §7 | Brána zhody | Pripnuté sady testov klienta a servera; negatívne kontroly; streamovanie/identita/oprava pôvodu v kanonickom serveri | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [brána](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 scenárov klienta, 37 scenárov servera prípravných dát, obe negatívne kontroly a regresné testy brány | Prípravné testy prechádzajú bez problémov; ukážka lekcie zachováva 29 výslovne vymedzených základných kontrol |
| §7 Neskôr | Datované vzdialené pozorovania | Zachytili sme odmietnuté júlové zisťovanie a nezávisle zvolené staré pripojenie, ktoré dohodlo verziu 2025-06-18; bez poverení a volaní nástrojov | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Päť `RemoteObservationTests` v migračnej sade 25 testov; iba lokálni partneri a zachované rámce | Úspešne; bez tvrdenia o vzdialenej podpore v júli |
| §8 | Pokrytie | Každá položka kontrolného zoznamu je priradená | Pozrite si [pokrytie](#coverage-of-the-normative-checklist) | Podľa zoznamu | Hotovo |
| §0.7 | Pokyny pre prispievateľov | Rozsah 00–12, datovaná tabuľka SDK, pravidlo nahradenia | [AGENTS.md](../AGENTS.md), [zoznam zmien](../changelog.md) | Žiadne (text) | Hotovo |
| §10 | Oprava kolekcie | Holé `pytest` v module 05 spúšťa iba sadu testov modulu | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 úspešných | Úspešne |

## Kritériá dokončenia plánu

| Fáza | Kritérium dokončenia | Stav |
| --- | --- | --- |
| Teraz | Na učebnej ceste sa netvrdí, že existuje univerzálny handshake ani že sa uskutoční prvé volanie | Splnené: lekcie Inspector a klienta boli prepísané; zdieľaný prepis odosiela `tools/list` prvé |
| Teraz | Test vyrovnávacej pamäte zlyhá, ak sa kľúče používajú naprieč identitami | Splnené: `test_caching.py` testy rozdelenia a prepnutia volajúceho |
| Teraz | CI uvádza presnú verziu upstreamu, revíziu a scenár; negatívny prípravný test spôsobí zlyhanie úlohy | Splnené: `conformance.yml` pripína verziu, revíziu a súbor požiadaviek; `broken_server.py` zlyhá `sep-2575`. [Dôkazy z GitHub Actions](#observed-github-actions) pri uvedenej revízii |
| Teraz | Oprava .NET vyhodnotená | Splnené: skontrolovaná verzia 2.4.1 a aktualizované pripnuté verzie |
| Ďalej | Zachytené dva samostatné prúdy | Splnené: záznamník wire protokolu 3.19 |
| Ďalej | Úloha prežije reštart klienta; úlohy sa nepoužívajú bez výslovného povolenia | Splnené: `test_tasks.py` |
| Ďalej | Hlavička/konzistentnosť tela a identita overené | Splnené: testy brány |
| Ďalej | Žiadny test nepotrebuje produkčné poverenia | Splnené: iba lokálni vydavatelia, protistrany v slučke spätnej väzby a zmrazené údaje |
| Neskôr | Matica schopností s dôkazmi alebo dôvodom NEOVERENÉ pre každú bunku | Splnené: [matica schopností](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Neskôr | Dátované vzdialené pozorovania | Splnené pre verejný koncový bod Learn: [Záznamy s časovou pečiatkou UTC a postup na reprodukciu](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) oddeľujú očakávanú nepodporovanú júlovú sondu od katalógu z 2025-06-18. Foundry a interaktívni hostitelia zostávajú NEOVERENÍ |
| Neskôr | Po zverejnení znova skontrolovať rozšírenia Beta a cieľový termín v marci 2027 | Odložené, kým nebude existovať označená stabilná revízia, ako vyžaduje zadanie |

### Zosúladené akceptačné kritériá implementácie

Dymový test servera vo fáze Teraz nebol celým odporúčaním §3. Následná práca
poskytuje klienta SDK zohľadňujúceho scenáre, všetkých 32 požadovaných klientskych
scenárov, samostatnú úlohu CI klienta a uchované výsledky. Obmedzenia
[obmedzenia zhody](../.github/conformance/README.md#read-the-results-with-care)
stále oddeľujú úplné pokrytie fixture od kanonického servera sady testov a
nepodporované informačné scenáre od požadovaných zlyhaní.

Predtým otvorené položky implementácie boli zosúladené s ich commitmi
a dôkazmi o vykonaní. Sledovanie prekladov je na žiadosť používateľa vylúčené,
pretože preklady sa generujú automaticky.

## Otvorené rozhodnutia a predvolené nastavenia

Správcovia by mali potvrdiť tieto predvolené nastavenia.

1. **Povinná brána interoperability:** Python a TypeScript. Kanonickým
   cieľom zhody je server Python z lekcie 3.17.
2. **Zaručené rozšírenia:** Aplikácie (Stabilné) a Úlohy (Beta). Všetko ostatné je
   voliteľné.
3. **Platené nasadenie v cloude:** voliteľná možnosť, nie hodnotený výsledok.
4. **Žiadny prísľub pre každú bunku:** Obmedzenia rozšírení v Jave, dve upozornenia týkajúce sa hostovaných prostredí
   a chýbajúci modul Go sú uvedené v matici schopností.
5. **Pripnutá verzia zhody:** zadanie uvádzalo v0.1.16, ktorá predchádza júlovému
   Brána pripína `0.2.0-alpha.12` na `c37eec8` s
   `--requirements 2026-07-28`. Nahraďte ju prvým stabilným vydaním, ktoré
   obsahuje júlový súbor požiadaviek.

### Poznámky pre správcov

- TypeScript, C# a Rust `Auto` prechádzajú na `initialize` po stdio
  `-32010`. Laboratórne cvičenia bránia takémuto zhoršeniu; táto ochrana je osvedčený postup, nie
  pravidlo špecifikácie. Zatiaľ nebol podaný žiadny problém upstreamu.
- Interný proxy server npm sa objavuje v URL niektorých súborov `resolved` zámku.
- Ukážky Aspire a Foundry stále sťahujú staršie balíky MCP ako tranzitívne závislosti.
- `openai==3.61.0` (pripnutie upstreamovej verzie cez Dependabot) nebolo v zrkadle zostavovacieho počítača;
  inštaláciu CI modulu 05 sa nepodarilo reprodukovať lokálne.
- markdownlint (predvolené pravidlá) nevykazujú žiadne nové porušenia pravidiel v porovnaní so základným
  commitom okrem dĺžky riadka (MD013, ktorá už bola súčasťou základného stavu,) a jedného porušenia MD034 v
  `08-BestPractices/tool-design/README.md`. Táto holá e-mailová adresa je zámerná:
  `test_lesson_readme_lists_every_fixture_request` overuje, že README
  obsahuje každú požiadavku na fixture doslovne.

## NEOVERENÉ položky

| Položka | Dôvod |
| --- | --- |
| Lokálne spustenia Windowsu v Pythone 3.13.17 | Lokálne bola dostupná iba verzia 3.13.14; pozorovaný pracovný postup Linuxu je nakonfigurovaný pre verziu 3.13.17 |
| Obnovenia z verejných npm a PyPI | Obnovenia používali interné zrkadlo |
| Informačné scenáre brány klienta | Sedem neimplementovaných rozšírení/prípadov po vydaní sa ponecháva ako nepodporovaných a neboduje sa za júl. Požadované scenáre sa vykonávajú |
| Inspector 2.17.0 | Vyžaduje interaktívnu reláciu prehliadača |
| Politika APIM | Nie je použitá; vyžadovala by platenú bránu |
| Nasadenie ACA s dvoma replikami | Voliteľná platená možnosť |
| Skutočné Entra alebo Okta, SAML, tok PKCE v prehliadači | Zámerne sa používajú iba lokálni vydavatelia |
| Lokálne ukážky Rustu vo Windows, ktoré potrebujú kompilátor C | Na lokálnom počítači nie je kompilátor; ich ukážkové úlohy CI prešli v Linuxe pri uvedenej revízii |
| Integrácia hostiteľa AI Toolkit v module 10 | Jeho offline ukážková úloha CI prešla; netestuje však skutočného hostiteľa AI Toolkit |
| Hostované revízie Foundry a interoperabilita s interaktívnymi hostiteľmi | Dátované vzdialené pozorovanie sa týka iba verejného koncového bodu Learn a klienta SDK v Pythone; nepoužil sa žiadny koncový bod tenanta, skutočné poverenie, Inspector ani VS Code |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` od skutočnej protistrany | Súprava používa priamo SDK; žiadna zmrazená protistrana tieto chyby neposiela, preto ich pokrýva transportná stub implementácia |
| Špecifikácia Tasks nad rámec `ext-tasks@cc9aaac` | Rozšírenie Beta sa môže zmeniť |
| Tasks v TypeScripte alebo Ruste; Rust 3.18; odbery mimo Pythonu | Mimo jazykov požadovaných v zadaní |

## Následné práce na prekladoch

Vylúčené na žiadosť používateľa: preklady sa generujú automaticky.
Neboli zmenené žiadne preložené súbory ani konfigurácia prekladov.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->