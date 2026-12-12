# Škálovanie bezstavovej aplikácie MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Spustiteľné príklady používajú Python **3.13.17**, `mcp` **2.3.0**, a modulové
[pripnuté závislosti](../../../../05-AdvancedTopics/requirements.txt).

**Fáza 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez započítania nastavenia, sťahovania
a zriaďovania cloudu. Dokončite [Modul 09](../../09-CaseStudy/README.md)
a pripravte [lokálne testovacie prostredie](../README.md#run-and-validate).
Škálovanie zvyšuje kapacitu pridaním zdrojov alebo kópií služby (replík).
Napríklad p95 latencia je čas odozvy, do ktorého sa dokončilo 95 %
meraných požiadaviek.
Čas do vypršania platnosti (TTL) je interval, počas ktorého možno výsledok z vyrovnávacej pamäte znova použiť.
Idempotentnú operáciu možno opakovať bez toho, aby vznikol ďalší účinok.
Udalosti odosielané serverom (SSE) prenášajú udalosti servera cez HTTP. JSON-RPC je
formát správ používaný pre požiadavky a odpovede.

## Ciele vzdelávania

- Škálujte repliky bez spoliehania sa na stav pripojenia MCP.
- Obmedzte CPU, I/O, súbežnosť a náklady poskytovateľa.
- Používajte nápovedy vyrovnávacej pamäte bez prekračovania hraníc autorizácie.
- Navrhujte spracovanie zlyhaní a merajte priepustnosť a latenciu chvosta.

## Začnite skutočným protokolom

Použite [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Exponuje aritmetický
nástroj, používa Streamable HTTP a
viaže sa iba na loopback s kontrolami Host a Origin.

Z `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

Server počúva na `http://127.0.0.1:8000` a zostáva spustený, kým nestlačíte
Ctrl+C. Samotný spustený proces nedokazuje škálovanie. Ak je
port už používaný, zastavte inú lokálnu službu alebo vyberte voľný port v
kópii príkladu a skúste to znova.

Ide o **lokálnu ukážku s verejnými údajmi**, nie o nasadenie s autentifikáciou.
Pri chránených úlohách začnite od
[ukážky OAuth](../mcp-oauth2-demo/README.md) a
[požiadaviek na zabezpečenie](../mcp-security/README.md) pred sprístupnením služby.

## Horizontálne a vertikálne škálovanie

Každá aktuálna požiadavka obsahuje verziu protokolu a možnosti klienta;
neexistuje inicializačné nadviazanie spojenia ani `Mcp-Session-Id`. Repliky bez stavu
môžu obsluhovať nezávislé požiadavky. Zisťovanie služieb neznamená vytvorenie pripnutej relácie
a zoznamy katalógu sa nemenia podľa pripojenia.

Uchovávajte stav aplikácie v autorizovanej zdieľanej službe, na ktorú odkazujú
explicitné identifikátory vytvorené serverom. Ukážka
[kontextu](../../../../05-AdvancedTopics/samples/advanced_server.py) zámerne ukladá svoje
krátkodobé identifikátory v jednom procese: demonštruje vlastníctvo a expiráciu,
**nie** distribuované úložisko. Presunutie za nástroj na vyvažovanie záťaže bez
nahradenia tohto úložiska by spôsobilo, že identifikátory nebudú dostupné na iných replikách.

Pri vertikálnom škálovaní opakovane používajte pripojenia poskytovateľa a zabezpečte, aby I/O podporovalo zrušenie,
vyhýbajte sa blokovaniu slučky udalostí a obmedzte prácu na jedno volanie. Vyhľadávací server
opakovane používa jedného HTTP klienta; `stream_observations` prijíma iba 1 až 10 záznamov.
Pri výpočtovo náročnej práci používajte ohraničený fond pracovníkov namiesto vytvárania neobmedzeného počtu
úloh.

## Ukladanie do vyrovnávacej pamäte

Zisťovanie, zoznamy a čítanie zdrojov zahŕňajú `ttlMs` a `cacheScope`.
Dodržiavajte TTL 0 a rozlišujte medzi verejnými a súkromnými údajmi vo vyrovnávacej pamäti.
Kľúče vyrovnávacej pamäte pre chránený obsah musia zahŕňať kontext autorizácie a
relevantné parametre; samotná zdieľaná URI nestačí.

Vracajte nástroje v stabilnom poradí a zámerne zneplatňujte údaje vo vyrovnávacej pamäti.
Nikdy neukladajte časový limit upstreamu ani zlyhanie autorizácie ako prázdny
úspešný výsledok. Rešpektujte aktuálnosť údajov poskytovateľa a licenčné obmedzenia.

## Spoľahlivosť a pozorovateľnosť

Nastavte koncové termíny a časové limity pre každého poskytovateľa. Obmedzte opakovania, pridajte náhodný rozptyl
tam, kde je to vhodné, a pri opakovaných vedľajších účinkoch vyžadujte idempotenciu aplikácie
. Odpojená odpoveď nie je dôkazom, že operácia neprebehla.
ID udalostí SSE a `Last-Event-ID` opätovné doručenie nie sú súčasťou aktuálneho
transportu; zopakujte vhodnú požiadavku s novým ID JSON-RPC.

Merajte mieru požiadaviek, mieru chýb, hĺbku frontu, využitie zdrojov a p50/p95/p99
latenciu. Nedávajte tokeny a súkromné údaje nástrojov do telemetrie. Oddeľte
zlyhania prijatia, zlyhania poskytovateľa a chyby protokolu.

## Testovanie a dôkazy

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Ide o funkčné kontroly, nie o záťažový test kapacity. Navrhnite záťažový test
s nemennou záťažou, limitom súbežnosti, cieľovou latenciou a rozpočtom zlyhaní.
Spustite ho na dvoch chránených replikách a zdieľanom úložisku kontextu. Lokálne
kontroly nepreukazujú distribuovanú záťaž, automatické škálovanie ani cloudové prepnutie pri zlyhaní; na to
je potrebné zriadené nasadenie a merania.

## Kontrola a zhrnutie

Môžu dve repliky bezpečne zdieľať úchyty kontextu tejto ukážky tak, ako je napísaná? Nie.
Úchyty sú uložené v jednom procese. Nasadenie s viacerými replikami potrebuje
autorizované zdieľané úložisko, kontroly pri každom použití a nameranú kapacitu, nie
predpoklad, že funkčné testy preukazujú cieľovú priepustnosť.

## Čo ďalej

**Predchádzajúce:** [zavolať model priamo](../mcp-sampling/README.md) ·
**Ďalej:** [zabezpečenie](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->