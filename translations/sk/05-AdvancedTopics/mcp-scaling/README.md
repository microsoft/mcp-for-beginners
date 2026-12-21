# Škálovanie bezstavovej aplikácie MCP

Táto lekcia vychádza zo špecifikácie [špecifikácie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Spustiteľné príklady používajú Python **3.13.17**, `mcp` **2.3.0**, a závislosti modulu
[s pevne určenými verziami](../../../../05-AdvancedTopics/requirements.txt).

**Fáza 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez času na nastavenie, sťahovanie
a zriaďovanie cloudových služieb. Dokončite [Modul 09](../../09-CaseStudy/README.md)
a pripravte [miestne testovacie prostredie](../README.md#run-and-validate).
Škálovanie zvyšuje kapacitu pridávaním zdrojov alebo kópií služby (replík).
Napríklad p95 je čas odozvy, do ktorého sa dokončilo 95 %
meraných požiadaviek.
Čas platnosti (TTL) je interval, počas ktorého možno výsledok z vyrovnávacej pamäte opätovne použiť.
Idempotentnú operáciu možno opakovať bez toho, aby spôsobila ďalší účinok.
Udalosti odosielané serverom (SSE) prenášajú udalosti servera cez HTTP. JSON-RPC je
formát správ používaný pre požiadavky a odpovede.

## Ciele vzdelávania

- Škálujte repliky bez závislosti od stavu pripojenia MCP.
- Obmedzte CPU, I/O, súbežnosť a náklady na poskytovateľa.
- Používajte pokyny pre vyrovnávaciu pamäť bez prekročenia hraníc autorizácie.
- Navrhnite spracovanie zlyhaní a merajte priepustnosť aj latenciu pri vysokých percentiloch.

## Začnite skutočným protokolom

Použite [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Sprístupňuje aritmetický
nástroj, používa Streamable HTTP a
viaže sa iba na rozhranie loopback s kontrolami Host a Origin.

Zo súboru `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

Server počúva na `http://127.0.0.1:8000` a zostane spustený, kým nestlačíte
Ctrl+C. Samotný bežiaci proces nedokazuje škálovanie. Ak sa port
už používa, zastavte inú miestnu službu alebo voľte voľný port
v kópii príkladu a skúste to znova.

Ide o verejne dostupné údaje **v miestnej testovacej zostave**, nie o nasadenie s autentifikáciou.
Pri chránených úlohách začnite od
[ukážky OAuth](../mcp-oauth2-demo/README.md) a pred sprístupnením služby si prečítajte
[bezpečnostné požiadavky](../mcp-security/README.md) .

## Horizontálne a vertikálne škálovanie

Každá aktuálna požiadavka nesie verziu protokolu a schopnosti klienta;
neprebieha inicializačné nadviazanie spojenia ani `Mcp-Session-Id`. Repliky bez stavov
môžu obsluhovať nezávislé požiadavky. Zisťovanie nevytvára pripnutú reláciu
a zoznamy katalógu sa nemenia podľa pripojenia.

Stav aplikácie uchovávajte v autorizovanej zdieľanej službe, na ktorú sa odkazuje
prostredníctvom explicitných identifikátorov vytvorených serverom. Súbor
[s kontextovou testovacou zostavou](../../../../05-AdvancedTopics/samples/advanced_server.py) zámerne ukladá svoje
krátkodobé identifikátory v jednom procese: demonštruje vlastníctvo a expiráciu,
**nie** distribuované úložisko. Presunutím za nástroj na vyrovnávanie záťaže bez
nahradenia tohto úložiska by sa identifikátory stali na ostatných replikách nedostupnými.

Pri vertikálnom škálovaní opätovne používajte pripojenia k poskytovateľom a zabezpečte, aby I/O reagovalo na zrušenie,
vyhýbajte sa blokovaniu slučky udalostí a obmedzte množstvo práce na jedno volanie. Vyhľadávací server
opätovne používa jedného klienta HTTP; `stream_observations` prijíma iba 1 až 10 záznamov.
Na úlohy náročné na CPU použite obmedzený fond pracovných vlákien namiesto vytvárania neobmedzeného počtu
úloh.

## Ukladanie do vyrovnávacej pamäte

Zisťovanie, zoznamy a čítania zdrojov obsahujú `ttlMs` a `cacheScope`.
Rešpektujte nulový TTL a rozdiel medzi verejnými a súkromnými údajmi vo vyrovnávacej pamäti.
Kľúče vyrovnávacej pamäte chráneného obsahu musia zahŕňať kontext autorizácie a
relevantné parametre; samotná zdieľaná URI nestačí.

Nástroje vracajte v stabilnom poradí a údaje vo vyrovnávacej pamäti zámerne zneplatňujte.
Nikdy neukladajte časový limit upstreamu ani zlyhanie autorizácie ako prázdny
úspešný výsledok. Rešpektujte aktuálnosť údajov poskytovateľa a licenčné obmedzenia.

## Spoľahlivosť a pozorovateľnosť

Nastavte koncové termíny pre celý tok a časové limity pre jednotlivých poskytovateľov. Obmedzte počet opakovaní a podľa potreby pridajte náhodné oneskorenie
a pri opakovaných vedľajších účinkoch vyžadujte idempotenciu na úrovni aplikácie. Odpojená odpoveď nedokazuje, že sa operácia nevykonala.
Odpojená odpoveď nedokazuje, že sa operácia nevykonala.
ID udalostí SSE a `Last-Event-ID` opätovné doručovanie nie sú súčasťou aktuálneho
transportu; odošlite znova vhodnú požiadavku s novým ID JSON-RPC.

Merajte počet požiadaviek, mieru chýb, hĺbku frontu, využitie zdrojov a latenciu p50,/p95/p99
latenciu. Do telemetrie nezahŕňajte tokeny ani súkromné údaje nástrojov. Oddeľte
zlyhania pri prijímaní požiadaviek, zlyhania poskytovateľov a chyby protokolu.

## Testovanie a dôkazy

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Ide o funkčné kontroly, nie o záťažový test kapacity. Navrhnite záťažový test
s pevne stanovenou záťažou, limitom súbežnosti, cieľovou latenciou a rozpočtom na zlyhania.
Spustite ho proti dvom chráneným replikám a zdieľanému úložisku kontextu. Miestne
kontroly nedokazujú distribuovanú záťaž, automatické škálovanie ani cloudové prepnutie pri zlyhaní; na to
je potrebné zriadiť nasadenie a vykonať merania.

## Kontrola a zhrnutie

Môžu dve repliky bezpečne zdieľať identifikátory kontextu z tejto testovacej zostavy tak, ako je napísaná? Nie.
Identifikátory sa ukladajú v jednom procese. Nasadenie s viacerými replikami potrebuje
autorizované zdieľané úložisko, kontroly pri každom použití a nameranú kapacitu namiesto
predpokladu, že funkčné testy potvrdzujú cieľovú priepustnosť.

## Čo ďalej

**Predchádzajúce:** [priame zavolanie modelu](../mcp-sampling/README.md) ·
**Nasledujúce:** [zabezpečenie](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->