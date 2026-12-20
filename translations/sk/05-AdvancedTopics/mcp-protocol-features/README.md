# Funkcie protokolu v bezstavovej aplikácii MCP

Táto lekcia sa zameriava na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Všetky spustiteľné príklady v Pythone používajú **3.13.17** a oficiálny `mcp` SDK
**2.3.0**. Nainštalujte [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) pre
`pytest` **9.2.0** a pripnutú sadu závislostí.

**Etapa 5 · Pokročilá · Odhadovaný čas 60–120 minút**, bez času na nastavenie, sťahovanie
a zriaďovanie cloudových zdrojov. Dokončite [Module 09](../../09-CaseStudy/README.md),
a potom pripravte [lokálne testovacie prostredie](../README.md#run-and-validate).
Čas platnosti (TTL) označuje, ako dlho možno opätovne použiť výsledok z vyrovnávacej pamäte.
JSON-RPC je formát správ používaný pre požiadavky, odpovede a chyby.
Udalosti odosielané serverom (SSE) prenášajú udalosti servera cez HTTP.

## Ciele vzdelávania

- Objavujte schopnosti servera bez inicializačného handshake.
- Testujte nástroje, zdroje, šablóny zdrojov a prompty.
- Oznamujte priebeh viazaný na požiadavku a upratujte po zrušenej práci.
- Dokončite požiadavku s viacerými spiatočnými výmenami (MRTR).
- Rozlišujte chyby protokolu od zlyhaní vykonávania nástrojov.
- Uplatňujte aktuálne rady pre vyrovnávaciu pamäť, pravidlá protokolovania a hranice rozšírení.

## Spustenie skutočných príkladov

Z `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Samotný [server](../../../../05-AdvancedTopics/samples/advanced_server.py) a
[klient](../../../../05-AdvancedTopics/samples/advanced_client.py) sú spustiteľným zdrojom pre túto
lekciu. Klient spúšťa skutočný podproces stdio pomocou `sys.executable`,
používa `Client(..., mode="2026-07-28")`, a volá objavovanie, výpis nástrojov,
čítanie zdrojov, získavanie promptov a nástroj, ktorý vyžaduje doplňujúce údaje. Nevolá
`initialize()` ani neoznamuje Roots, Sampling ani Logging.

Klient vypisuje `Protocol: 2026-07-28 complete`, zoznam nástrojov, zdroj
a výsledky nástrojov na vytvorenie stručného prehľadu a zaznamenanie pozorovania. Testovací príkaz zobrazuje
úspechov/zlyhaní `mcp` Ak zlyhá import, aktivujte prostredie z
nastavenia [modulu](../README.md#run-and-validate) a spustite príkazy znova.

## Objavovanie a metadáta požiadaviek

`server/discover` oznamuje podporované verzie, schopnosti a identitu servera
Každá požiadavka samostatne obsahuje svoju verziu a schopnosti klienta
v `_meta`; identifikácia klienta sa odporúča. SDK
dopĺňa tieto polia. Objavovanie nie je overenou reláciou ani udelením oprávnenia
Nespoliehajte sa na metadáta identity klienta ako na dôkaz toho, kto požiadavku odoslal.

Klient výslovne zavolá `client.session.send_discover("2026-07-28")`,
overí vrátenú hodnotu `DiscoverResult`a prevezme ju. V SDK 2.3.0 môže vynútenie
moderného režimu
`session.discover()` následne samo osebe nedokazuje, že sa uskutočnila kontrola cez sieťové rozhranie.
Prevzatie skutočného výsledku aktualizuje lokálne metadáta bez vytvorenia protokolovej
relácie.

Bežné úspešné výsledky obsahujú `resultType: "complete"`Objavovanie,
výpisy, čítania zdrojov a výpisy šablón zdrojov obsahujú tiež `ttlMs`
a `cacheScope`Nulová hodnota TTL znamená, že čerstvosť výsledku sa neobmedzene zachováva. Súkromné údaje vo vyrovnávacej pamäti
musia zostať obmedzené na oprávneného používateľa, aj keď sa URI zdroja zhoduje.
Vráťte deterministické poradie nástrojov; nemusí byť abecedné.

## MRTR

Nástroj `prepare_brief` vyžaduje výber publika, ktorý neobsahuje citlivé údaje:

1. Klient zavolá nástroj s témou.
2. Server skontroluje, či klient podporuje vyžiadanie doplňujúcich údajov, a vráti
   `InputRequiredResult` požiadavku `elicitation/create` s požiadavkou na údaje a schémou objektu.
3. Klient získa publikum a zopakuje volanie toho istého nástroja s
   `inputResponses`a použije nové ID požiadavky JSON-RPC.
4. Server prečíta `ctx.input_responses`, overí odpoveď a vráti
   dokončený stručný prehľad.

Vysokoúrovňové rozhranie `Client` spracúva opakovania volaní prostredníctvom svojej funkcie callback. Test tiež
používa `client.session.call_tool(..., allow_input_required=True)` na kontrolu
medzivýsledku a na výslovné zadanie odpovede. Starší pomocný nástroj na spätný kanál v SDK 2.3.0 sa zámerne
`ctx.elicit()` nepoužíva **nie** moderným
serverom. Pred overením odpovede sa nevykonáva žiadna práca s vedľajšími účinkami.

Nepriehľadný `requestState`, ak je prítomný, sa musí vrátiť bez zmien. Chráňte
stav servera, ktorý ovplyvňuje prístup alebo obchodnú logiku, pomocou väzieb na integritu, identitu používateľa, parametre
požiadavky a čas vypršania platnosti. Jednorazové akcie vyžadujú aj ochranu proti
opakovaniu na strane servera. Tento príklad určený len na čítanie nevyžaduje stav pokračovania
a nepovažuje vyžiadanie doplňujúcich údajov za overenie totožnosti ani schválenie akcie.

## Priebeh a zrušenie

`stream_observations` spracúva obmedzenú syntetickú dávku. Po každom dokončenom
zázname sa odošle `ctx.report_progress(...)`; výsledok sa vráti až po dokončení
celej dávky. Klient zadá funkciu callback pre priebeh, aby prijímal tieto oznámenia
viazané na požiadavku.

Používajte čakanie reagujúce na zrušenie, obmedzené dávky, časové limity a `finally`
upratanie. Nezachytávajte `BaseException` ani nepotláčajte zrušenie. Zrušenie
požiadavky MCP nevráti späť následný zápis. Pred opakovaním neúspešnej
požiadavky zvážte, či aplikácia potrebuje kľúč idempotencie.

Dlhodobé oznámenia o zmenách patria do `subscriptions/listen`, voliteľného
prúdu po odpovedi POST, nie do samostatného GET ani do kanála SSE platného pre celú reláciu.
Priebeh jednej operácie zostáva v prúde odpovede danej operácie.

## Zdroje, prompty a chyby

Server poskytuje `lesson://catalog`, šablónu
`lesson://documents/{document}`a `review_evidence`. Parameter dokumentu
vytvára navrhovaný vstup pre model; nejde o vykonateľnú autorizačnú politiku.
Prompt vytvára

| Zlyhanie | Aktuálne spracovanie |
| --- | --- |
| Nepodporovaná verzia | JSON-RPC `-32022`, s podporovanými verziami |
| Smerovanie HTTP/nesúlad hlavičky | JSON-RPC `-32020` |
| Chýbajúca požadovaná schopnosť | JSON-RPC `-32021` |
| Chýbajúci zdroj alebo neplatné parametre | JSON-RPC `-32602` |
| Neznáma metóda | JSON-RPC `-32601` |
| Neplatné údaje nástroja/zlyhanie poskytovateľa | Výsledok nástroja s `isError: true` |

Pri použití Streamable HTTP nesie stavový kód časť odpovede:

- Nepodporovaná metóda, napríklad odstránená metóda `ping`, vracia HTTP `404` so stavom
  `-32601`To sa líši od samotnej odpovede `404` z koncového bodu, ktorý vôbec nepodporuje
  MCP.
- Prijatý POST s oznámením vráti `202 Accepted` bez tela. Jadro špecifikácie z júla
  nedefinuje žiadne oznámenie klienta, ktoré by klient HTTP musel odoslať; na zrušenie
  požiadavky HTTP zatvorte jej odpoveď.
- Keď volanie odošle informáciu o priebehu pred dokončením, server odošle
  `text/event-stream` odpoveď. Servery BY MALI posielať `X-Accel-Buffering: no` aby
  proxy servery neukladali údaje do vyrovnávacej pamäte; pravidelné komentáre SSE udržiavajú spojenie aktívne. Volanie, ktoré
  nič neodošle, vráti obyčajný JSON.

`test_http_request_contract_and_boundary` a
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
v [testoch/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) overujú jednotlivé prípady.

Pri očakávaných zlyhaniach nástroja vyvolajte `ToolError` SDK; nevracajte reťazec, ktorý zdanlivo predstavuje úspech a začína sa slovom „Error“. Neodhaľujte
adresy URL poskytovateľov obsahujúce kľúče, tokeny ani nespracované údaje výnimiek.
a

## Protokolovanie a rozšírenia

Zapisujte prevádzkové protokoly do stderr pri použití stdio, nikdy nie do stdout. Pre nasadenú telemetriu uprednostnite
OpenTelemetry. Protokolové zaznamenávanie je zastarané; ak ho
naďalej používate, nastavte `io.modelcontextprotocol/logLevel` pre **každé** volanie, ktoré oň žiada,
a neodosielajte žiadnu protokolovú správu pri volaniach, ktoré oň nežiadajú. `logging/setLevel`
a `ping` sú odstránené.

Dlhodobé úlohy boli presunuté z jadra do rozšírenia
[Tasks](https://modelcontextprotocol.io/extensions/tasks).
Podporu rozšírení dohodnite výslovne. Nekopírujte bývalé experimentálne
`tasks/result` ani `tasks/list` príklady do súčasnej implementácie. Táto
obmedzená ukážka jadra neoznamuje podporu Tasks.

## Precvičenie

Skontrolujte nespracovaný výsledok MRTR v teste. Odmietnite vyžiadanie doplňujúcich údajov a potvrďte,
že sa nevráti žiadny stručný prehľad. Pridajte test zrušenia počas operácie poskytovateľa, ktorú ovládate,
vrátane upratania zdrojov, namiesto predpokladu, že zrušenie
vráti späť externú akciu.

## Kontrola a zhrnutie

Povoľuje výsledok `input_required` vedľajší účinok? Nie. Vyžaduje
ďalšie údaje; autorizácia a prípadné požadované schválenie zostávajú samostatné.
Objavovanie opisuje schopnosti a každá aktuálna požiadavka obsahuje svoje vlastné
metadáta namiesto spoliehania sa na protokolovú reláciu.

## Referencie

- [Záznam zmien revízie](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Zdrojový kód Python SDK vo verzii v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Čo ďalej

**Predchádzajúce:** [vlastný transport](../mcp-transport/README.md) ·
**Nasledujúce:** [kontradiktórne uvažovanie viacerých agentov](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->