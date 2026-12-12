# Osvedčené postupy a optimalizácia

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
Dokončite [zdieľané riešenie](../solution/README.md) pred záverečným projektom.
Vyhraďte si 45–90 minút bez započítania nastavenia a prípravy prostredia. Najprv si prejdite predchádzajúce
laboratóriá. Živé úlohy týkajúce sa vyhľadávania, databáz, balenia a cloudu vyžadujú
príslušné voliteľné závislosti.

## Ciele vzdelávania

- Uplatňujte optimalizácie výkonu založené na meraniach.
- Posilnite bezpečnostné hranice aplikácie, identity, siete a databázy.
- Navrhujte škálovateľné vzory nasadzovania.
- Zaveďte postupy monitorovania, údržby a obnovy.
- Kontrolujte náklady bez zakrývania zlyhaní.
- Prispievajte reprodukovateľnými vylepšeniami do komunity MCP.

## Optimalizujte na základe dôkazov

Pri ladení zachovajte hranice pomenovaných dotazov a tenantov. Začnite s
plánmi dotazov, čakaním na pool a latenciou poskytovateľa na známom súbore údajov. Zachovajte presné
výsledky a izoláciu tenantov pri porovnávaní zmeny indexu, vyrovnávacej pamäte alebo radenia.

Globálne nezakazujte sekvenčné skenovania, nenastavujte privilegované nastavenia servera pri
bežných výpožičkách z poolu ani nezvyšujte limity poolu iba podľa počtu CPU. Zohľadnite
každú repliku, proces ingestovania, úlohu údržby a kvótu nadväzujúceho systému.
Pri časových limitoch a zrušení sa musia transakcie vrátiť späť a spojenia uvoľniť.

Výsledky kľúčujte podľa tenanta a podľa z hľadiska autorizácie relevantnej
identity/, verzie politiky, argumentov dotazu a verzie korpusu modelu/podľa potreby.
Obmedzte veľkosť a dobu uchovávania vyrovnávacej pamäte. Odvolanie oprávnení a aktualizácie údajov vyžadujú zneplatnenie vyrovnávacej pamäte.
Výuková aplikácia zámerne nepoužíva globálnu pre celý proces vyrovnávaciu pamäť výsledkových/embeddingov,
takže žiadna skrytá vyrovnávacia pamäť nemôže preniesť výsledky jedného úložiska do iného.

## Zachovajte bezpečnostný model neporušený

Skontrolujte [bezpečnostné laboratórium](../02-Security/README.md) pred vystavením akéhokoľvek sieťového
koncového bodu. Kontrolný zoznam pre produkčné prostredie zahŕňa aktuálne metadáta OAuth/PKCE/zdrojové
indikátory, presnú validáciu odpovede vydavateľa, kontroly publika, žiadne tokeny
preposielanie, Host/Origin/ochranu DNS, princíp najnižších oprávnení, parametrizované SQL,
kľúče bezpečné pre tenantov a skutočné negatívne testy RLS.

Žiadny argument modelu/nástroja neposkytuje prístup k úložisku. Token pokračovania musí byť
explicitný, viazaný na volajúceho, obmedzený rozsahom, s obmedzenou platnosťou a odvolateľný, pričom autorizácia
sa musí opätovne overiť pri každom použití. Nikdy nepremieňajte requestState, zisťovanie, nastavenie databázy,
ani trvalé pripojenie na poverovací údaj identity.

Udržiavajte oddelené identity runtime prostredia, prijímania dát, migrácie, zálohovania a nasadzovania.
Obmieňajte poverenia podľa schváleného pracovného postupu operátora a overte, že staré
poverenia/identifikátory už nefungujú. Neotáčajte skutočné poverenia ani neoslabujte
nastavenia zabezpečenia v rámci predvoleného testovacieho príkazu tutoriálu.

## Plánujte spoľahlivú prevádzku

Propagujte nemenné artefakty spolu s revíziou ich zdroja, vyriešením závislostí,
dôkazmi o vykonaných testoch a známymi nedostatkami. Po aktualizáciách SDK znova
overte správanie protokolu: zisťovanie, povinné typy výsledkov, chyby verzií, MRTR a
metadáta požiadaviek sú pozorovateľným správaním, nie iba položkou na kontrolnom zozname verzií balíka.

Udržiavajte otestovaný postup zálohovania/obnovy, plán prepnutia pri zlyhaní, artefakt návratu k predchádzajúcej verzii,
osobu zodpovednú za pohotovosť, politiku uchovávania a politiku opakovaných pokusov s obmedzeným počtom. Vyhraďte rozpočet na logy,
úložisko databázy/indexy, embeddingy, sieťovú prevádzku a nevyužitú kapacitu. Poskytovateľská
chyba neoprávňuje vracať vymyslené embeddingy ani vydávať prázdny
výsledok za úspešný.

Nasadenie v cloude, interoperabilita hostiteľov a ciele úrovne služieb vyžadujú
kontroly v príslušnom prostredí.

## Záverečné hodnotenie

| Úloha | Dôkazy o splnení kritérií |
| --- | --- |
| Spustiť oficiálneho klienta | Aktuálne zisťovanie a štruktúrovaná správa s očakávanými súčtami seedov |
| Predviesť MRTR | Kolo otázok bez práce s DB; výsledky prijatia a zrušenia |
| Odmietnuť neoprávnený obchod | Žiadne volanie poskytovateľa/repozitára a explicitná chyba |
| Overiť väzbu SQL/kontextu | Offline kontraktné testy a test RLS so skutočným jedno-pripojovacím fondom |
| Porovnať vyhľadávanie | Autorizované sémantické/a hybridné výsledky a nameraná množina relevantnosti s použitím skutočných embeddingov |
| Doladiť dotaz | Plány pred zmenou/a po nej, rovnaká správnosť, realistické údaje o latencii |
| Zabaliť aplikáciu | Skontrolovaný obsah obrazu, beh ako používateľ bez oprávnení root, žiadne vložené poverenia |
| Navrhnúť vzdialené nasadenie | Otestovaný token/Origin/hranica tenanta otestovaná pred vystavením ingressu |
| Precvičiť prevádzkové postupy | Výsledok obnovenia, kritériá návratu k predchádzajúcej verzii, vlastník upozornení a redigovaná telemetria |

Dokončite každú relevantnú kontrolu, až potom považujte záverečný projekt za dokončený.
Samotné úspešné absolvovanie offline testovacej sady nepotvrdzuje správanie živej databázy ani/správanie cloudu
ani pripravenosť na produkčné nasadenie.

## Prispievajte zodpovedne

Otvárajte zmeny s minimálnou reprodukciou, aktuálnou revíziou SDK/špecifikácie, konkrétnymi
testovacími príkazmi a zdrojom každej ukážky. Použite
[príručku repozitára pre prispievateľov](../../CONTRIBUTING.md) a
[bezpečnostnú politiku](../../SECURITY.md) pre príslušný kanál nahlasovania.

Pri ďalšej práci pridajte jednu presne vymedzenú obchodnú zostavu alebo vyhodnoťte inú
stratégiu vyhľadávania. Nerozširujte server na podporu ľubovoľného SQL len preto, aby bola
ukážka flexibilnejšia.

## Čo ste sa naučili

Celá cesta spája aktuálne mechanizmy MCP, výslovnú autoritu a ucelený
databázový model, skutočné adaptéry na získavanie údajov a operácie založené na dôkazoch.
[Predchádzajúce: monitorovanie](../11-Monitoring/README.md) |
[Nasledujúce: modul 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->