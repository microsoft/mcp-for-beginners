# Funkcie protokolu v bezstavovej aplikácii MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Všetky spustiteľné príklady v Pythone používajú **3.13.17** a oficiálny `mcp` SDK
**2.3.0**. Nainštalujte [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) pre
`pytest` **9.2.0** a pripnutú sadu závislostí.

**Fáza 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez času na nastavenie, sťahovanie
a zriaďovanie cloudových služieb. Dokončite [Modul 09](../../09-CaseStudy/README.md),
a potom pripravte [lokálne testovacie prostredie](../README.md#run-and-validate).
Čas platnosti (TTL) určuje, ako dlho možno opätovne použiť výsledok z vyrovnávacej pamäte.
JSON-RPC je formát správ používaný pre požiadavky, odpovede a chyby.
Udalosti odosielané serverom (SSE) prenášajú udalosti servera cez HTTP.

## Ciele vzdelávania

- Zisťovať možnosti servera bez inicializačného podania ruky.
- Vyskúšať nástroje, zdroje, šablóny zdrojov a výzvy.
- Oznamovať priebeh viazaný na požiadavku a upratať po zrušenej práci.
- Dokončiť požiadavku s viacerými výmenami (MRTR).
- Rozlišovať chyby protokolu od zlyhaní pri vykonávaní nástrojov.
- Používať aktuálne pokyny pre vyrovnávaciu pamäť, pravidlá protokolovania a hranice rozšírení.

## Spustenie skutočných príkladov

Zo `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Server [servera](../../../../05-AdvancedTopics/samples/advanced_server.py) a
[klient](../../../../05-AdvancedTopics/samples/advanced_client.py) sú spustiteľným zdrojom tejto
lekcie. Klient spúšťa skutočný podproces stdio s `sys.executable`,
používa `Client(..., mode="2026-07-28")`, a volá zisťovanie, výpis nástrojov,
čítanie zdrojov, načítanie výziev a nástroj vyžadujúci doplňujúce informácie. Nevolá
`initialize()` ani neoznamuje Roots, Sampling alebo Logging.

Klient vypíše `Protocol: 2026-07-28 complete`, zoznam nástrojov, zdroj
a výsledky z nástrojov brief a observation. Príkaz testu hlási súhrn
úspešných/a neúspešných testov. Ak `mcp` import zlyhá, aktivujte prostredie
podľa pokynov v [nastavení modulu](../README.md#run-and-validate) a znova spustite príkazy.

## Zisťovanie a metadáta požiadaviek

`server/discover` oznamuje podporované verzie, možnosti a identitu
servera. Každá požiadavka samostatne obsahuje verziu a možnosti klienta
v `_meta`; identifikácia klienta sa odporúča. SDK
dopĺňa tieto polia. Zisťovanie nepredstavuje overenú reláciu ani udelenie
oprávnenia. Nepovažujte metadáta identity klienta za dôkaz totožnosti volajúceho.

Klient výslovne zavolá `client.session.send_discover("2026-07-28")`,
overí vrátené `DiscoverResult`a prevezme ho. V SDK 2.3.0 môže vynútenie
moderného režimu vopred naplniť syntetické údaje o zisťovaní; samotné zavolanie
`session.discover()` potom nedokazuje, že sa uskutočnila kontrolná požiadavka po sieti.
Prevzatie skutočného výsledku aktualizuje lokálne metadáta bez vytvorenia
protokolovej relácie.

Úspešné bežné výsledky obsahujú `resultType: "complete"`. Zisťovanie,
výpisy, čítanie zdrojov a výpisy šablón zdrojov obsahujú aj `ttlMs`
a `cacheScope`. Nulové TTL znamená, že sa obsah nepovažuje za čerstvý na opätovné použitie. Súkromné údaje vo vyrovnávacej pamäti
musia zostať obmedzené na volajúceho s príslušným oprávnením, aj keď sa URI zdroja zhoduje.
Vráťte deterministické poradie nástrojov; nemusí byť abecedné.

## MRTR

Nástroj `prepare_brief` vyžaduje voľbu publika, ktorá neobsahuje citlivé údaje:

1. Klient zavolá nástroj s témou.
2. Server skontroluje, či klient podporuje vyžiadanie doplňujúcich informácií, a vráti
   `InputRequiredResult` so `elicitation/create` požiadavkou a schémou objektu.
3. Klient získa publikum a zopakuje volanie toho istého nástroja s
   `inputResponses`, pričom použije nové ID požiadavky JSON-RPC.
4. Server načíta `ctx.input_responses`, overí odpoveď a vráti
   dokončený prehľad.

Vysokoúrovňové rozhranie `Client` spracúva opakovania cez spätné volanie. Test tiež
používa `client.session.call_tool(..., allow_input_required=True)` na kontrolu
priebežného výsledku a výslovné zadanie odpovede. Starší pomocný nástroj SDK 2.3.0 na spätný kanál
`ctx.elicit()` je zámerne **nepoužívaný** moderným
serverom. Pred overením odpovede sa nevykoná žiadna práca s vedľajšími účinkami.

Nepriehľadný `requestState`, ak je prítomný, sa musí vrátiť bez zmeny. Chráňte
stav servera, ktorý ovplyvňuje prístup alebo obchodnú logiku, väzbou na integritu, identitu subjektu,
parametre požiadavky a dobu platnosti. Jednorazové akcie vyžadujú aj ochranu pred opakovaným vykonaním na strane
servera. Tento príklad výberu publika, ktorý umožňuje iba čítanie, nepotrebuje stav pokračovania
a nepovažuje vyžiadanie doplňujúcich informácií za overenie totožnosti ani schválenie akcie.

## Priebeh a zrušenie

`stream_observations` spracúva obmedzenú syntetickú dávku. Po každom dokončenom
zázname sa vytvorí `ctx.report_progress(...)`; výsledok sa vráti až po
dokončení dávky. Klient poskytne spätné volanie priebehu, aby prijímal tieto
oznámenia viazané na požiadavku.

Používajte operácie await reagujúce na zrušenie, obmedzené dávky, termíny a `finally`
upratovanie. Nezachytávajte `BaseException` zrušenie ani ho nepotláčajte. Zrušenie
požiadavky MCP nevráti späť zápis v nadväzujúcom systéme. Pred opätovným odoslaním neúspešnej
požiadavky zvážte, či aplikácia potrebuje idempotency key.

Dlhodobé oznámenia o zmenách patria do `subscriptions/listen`, teda do streamu odpovede POST, na ktorý sa výslovne prihlásil klient,
nie do samostatnej požiadavky GET ani do kanála SSE pre celú reláciu.
Priebeh jednej operácie zostáva v streame odpovede danej operácie.

## Zdroje, výzvy a chyby

Server poskytuje `lesson://catalog`, šablónu
`lesson://documents/{document}`a `review_evidence`. Parameter dokumentu
je uvedený v zozname povolených hodnôt, namiesto toho, aby sa interpretoval ako cesta k súboru. Výzva
vytvára navrhovaný vstup pre model; nejde o vykonateľnú autorizačnú politiku.

| Zlyhanie | Aktuálne spracovanie |
| --- | --- |
| Nepodporovaná verzia | JSON-RPC `-32022`, s podporovanými verziami |
| Nezhoda smerovania HTTP/a hlavičky | JSON-RPC `-32020` |
| Chýbajúca požadovaná možnosť | JSON-RPC `-32021` |
| Chýbajúci zdroj alebo neplatné parametre | JSON-RPC `-32602` |
| Neznáma metóda | JSON-RPC `-32601` |
| Neplatné údaje nástroja/zlyhanie poskytovateľa | Výsledok nástroja s `isError: true` |

Pri Streamable HTTP nesie stavový kód časť odpovede:

- Nepodporovaná metóda, napríklad odstránená metóda `ping`, vracia HTTP `404` s
  `-32601`. To sa líši od samotného `404` z koncového bodu, ktorý vôbec nepodporuje
  MCP.
- Prijatá požiadavka POST s oznámením vracia `202 Accepted` bez tela. Jadro špecifikácie z júla
  nedefinuje žiadne oznámenie klienta, ktoré by mal odosielať HTTP klient; ak chcete zrušiť
  požiadavku HTTP, zatvorte jej odpoveď.
- Keď volanie odošle oznámenie o priebehu ešte pred dokončením, server odošle
  `text/event-stream` odpoveď. Servery BY MALI odosielať `X-Accel-Buffering: no` aby
  proxy servery odpoveď neukladali do vyrovnávacej pamäte; pravidelné komentáre SSE ju udržiavajú aktívnu. Volanie, ktoré
  nič neodosiela, vráti obyčajný JSON.

`test_http_request_contract_and_boundary` a
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
v [testoch/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) kontrolujú každý prípad.

Vyvolajte výnimku SDK `ToolError` pri očakávaných zlyhaniach nástroja; nevracajte
zdanlivo úspešný reťazec začínajúci slovom „Error“. Neodhaľujte adresy URL poskytovateľa
obsahujúce kľúče, tokeny ani nespracované údaje výnimiek.

## Protokolovanie a rozšírenia

Prevádzkové záznamy zapisujte pri použití stdio na stderr, nikdy nie na stdout. Pri nasadenom telemetrickom riešení uprednostnite
OpenTelemetry. Protokolové Logging je zastarané; ak ho
udržiavate, nastavte `io.modelcontextprotocol/logLevel` pri **každej** požadujúcej
požiadavke a pri volaniach, ktoré ho neuvádzajú, neodosielajte žiadnu protokolovú správu. `logging/setLevel`
a `ping` sú odstránené.

Dlhodobé úlohy boli presunuté z jadra do rozšírenia
[Tasks](https://modelcontextprotocol.io/extensions/tasks).
Podporu rozšírení dohodnite výslovne. Nekopírujte staršie experimentálne
`tasks/result` ani `tasks/list` príklady do aktuálnej implementácie. Táto
obmedzená ukážka jadra neoznamuje podporu Tasks.

## Vyskúšajte

Skontrolujte nespracovaný výsledok MRTR v teste. Odmietnite vyžiadanie doplňujúcich informácií a potvrďte,
že sa nevráti žiadny prehľad. Pridajte test zrušenia počas operácie poskytovateľa,
ktorú ovládate, vrátane upratania jej zdrojov; nepredpokladajte, že zrušenie
vráti späť externú akciu.

## Kontrola a zhrnutie

Oprávňuje výsledok `input_required` na vykonanie vedľajšieho účinku? Nie. Vyžaduje
ďalšie vstupy; autorizácia a prípadné požadované schválenie zostávajú samostatné.
Zisťovanie opisuje možnosti a každá aktuálna požiadavka obsahuje vlastné
metadáta namiesto spoliehania sa na protokolovú reláciu.

## Referencie

- [Záznam zmien revízie](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Zdrojový kód Python SDK vo verzii v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Čo ďalej

**Predchádzajúce:** [vlastný transport](../mcp-transport/README.md) ·
**Nasledujúce:** [protivnícke uvažovanie viacerých agentov](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->