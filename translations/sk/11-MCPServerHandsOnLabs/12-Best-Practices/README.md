# Osvedčené postupy a optimalizácia

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
Dokončite [spoločné riešenie](../solution/README.md) pred záverečným projektom.
Vyhraďte si 45–90 minút, bez započítania času na nastavenie a prípravu prostredia. Najprv si zopakujte predchádzajúce
cvičenia. Úlohy so živým načítavaním, databázou, balením a cloudom vyžadujú
príslušné voliteľné závislosti.

## Ciele vzdelávania

- Uplatňujte optimalizácie výkonu na základe meraní.
- Posilnite zabezpečenie hraníc aplikácie, identity, siete a databázy.
- Navrhujte škálovateľné vzory nasadenia.
- Zavádzajte postupy monitorovania, údržby a obnovy.
- Kontrolujte náklady bez zatajovania zlyhaní.
- Prispievajte reprodukovateľnými vylepšeniami komunite MCP.

## Optimalizujte na základe dôkazov

Pri ladení zachovajte hranice pomenovaných dotazov a tenantov. Začnite s
plánmi dotazov, čakaním na pripojenie v poole a latenciou poskytovateľa na známom súbore údajov. Zachovajte presné
výsledky a izoláciu tenantov pri porovnávaní zmeny indexu, vyrovnávacej pamäte alebo radenia.

Globálne nevypínajte sekvenčné skenovanie ani nenastavujte privilegované nastavenia servera pri
bežnom získavaní spojení z poolu ani nezvyšujte limity poolu iba podľa počtu CPU. Zohľadnite
každú repliku, proces ingestovania, úlohu údržby a kvótu nadväzujúceho systému.
Časové limity a zrušenie musia vrátiť transakciu späť a uvoľniť spojenia.

Ukladanie do vyrovnávacej pamäte vytvára novú hranicu údajov. Výsledky kľúčujte podľa nájomcu a z hľadiska autorizácie relevantnej
identity/verzie politiky, argumentov dotazu a verzie modelového/korpusu podľa potreby.
Obmedzte veľkosť a dobu životnosti vyrovnávacej pamäte. Odvolanie oprávnenia a aktualizácie údajov si vyžadujú zneplatnenie.
Výuková aplikácia sa zámerne vyhýba globálnej vyrovnávacej pamäti výsledkových/embeddingov,
aby žiadna skrytá vyrovnávacia pamäť nemohla preniesť výsledky jedného úložiska do druhého.

## Zachovajte bezpečnostný model neporušený

Preštudujte si [bezpečnostné laboratórium](../02-Security/README.md) pred sprístupnením akéhokoľvek sieťového
koncového bodu. Produkčný kontrolný zoznam zahŕňa aktuálne metadáta OAuth/PKCE/zdrojové
indikátory, presné overenie odpovede vydavateľa, kontroly publika, žiadne preposielanie tokenov
preposielanie tokenov, Host/Origin/ochrana DNS, princíp najmenších oprávnení, parametrizované SQL,
kľúče bezpečné pre tenantov a skutočné negatívne testy RLS.

Žiadny model/argument nástroja neposkytuje prístup k úložisku. Identifikátor pokračovania musí byť
explicitný, viazaný na volajúceho, obmedzený rozsahom, s obmedzenou platnosťou a odvolateľný, pričom autorizácia
sa musí opätovne overovať pri každom použití. Nikdy nepremieňajte requestState, zisťovanie, nastavenie databázy,
ani trvalé pripojenie na poverenie identity.

Udržiavajte oddelené identity pre beh aplikácie, príjem dát, migráciu, zálohovanie a nasadzovanie.
Obmieňajte poverenia podľa schváleného pracovného postupu operátora a overte, že staré
poverenia/úchyty už nefungujú. Neobmieňajte skutočné poverenia ani neoslabujte
nastavenia zabezpečenia ako súčasť predvoleného testovacieho príkazu v návode.

## Plánovanie spoľahlivej prevádzky

Zverejňujte nemenné artefakty spolu s revíziou zdrojového kódu, riešením závislostí,
dôkazmi o vykonaných testoch a známymi nedostatkami. Po aktualizáciách SDK znova
overte správanie protokolu: zisťovanie, požadované typy výsledkov, chyby verzií, MRTR a metadáta
požiadaviek sú pozorovateľné správanie, nie políčko na kontrolnom zozname verzie balíka.

Udržiavajte otestovanú zálohu/postup obnovy, plán prepnutia pri zlyhaní, artefakt na vrátenie zmien,
zodpovednú osobu v pohotovosti, pravidlá uchovávania a obmedzenú politiku opakovaných pokusov. Vyhraďte rozpočet na protokoly,
úložisko databázy/indexy, embeddingy, sieťové pripojenie a nevyužitú kapacitu. Poskytovateľ
chyba nie je dôvodom na vrátenie vymyslených embeddingov ani na tvrdenie, že prázdny
úspešný výsledok.

Nasadenie v cloude, interoperabilita hostiteľov a ciele úrovne služieb si vyžadujú
kontroly v príslušnom prostredí.

## Záverečné hodnotenie

| Úloha | Dôkaz o akceptácii |
| --- | --- |
| Spustiť oficiálneho klienta | Aktuálne zistenia a štruktúrovaná správa s očakávanými počtami počiatočných údajov |
| Predviesť MRTR | Kolo otázok bez práce s DB; prijať a zrušiť výsledky |
| Odmietnuť neoprávnené úložisko | Žiadne úložisko/volanie poskytovateľa a explicitná chyba |
| Overiť väzbu SQL/kontext | Offline kontraktové testy a skutočný test RLS s jednopriepojeniovým fondom |
| Porovnať vyhľadávanie | Autorizované sémantické/hybridné výsledky a vyhodnotená množina relevancie s použitím skutočných embeddingov |
| Doladiť dotaz | Pred/plány pred a po, rovnaká správnosť, realistické údaje o latencii |
| Zabaliť aplikáciu | Skontrolovaný obsah obrazu, beh bez práv roota, žiadne vložené prihlasovacie údaje |
| Navrhnúť vzdialené nasadenie | Otestovaný token/Origin/hranica nájomníka pred sprístupnením ingressu |
| Precvičiť prevádzku | Výsledok obnovenia, kritériá vrátenia zmien, zodpovedná osoba za upozornenia a redigovaná telemetria |

Dokončite všetky príslušné kontroly predtým, než budete považovať záverečný projekt za dokončený.
Úspešné absolvovanie offline sady samo osebe nepotvrdzuje správanie živej databázy/správanie cloudu
ani pripravenosť na produkčné nasadenie.

## Prispievajte zodpovedne

Predkladajte zmeny s minimálnou reprodukciou a aktuálnou verziou SDK/revíziou špecifikácie, explicitnými
testovacími príkazmi a zdrojom každej ukážky. Použite sprievodcu prispievaním v repozitári
[sprievodcu prispievaním](../../CONTRIBUTING.md) a
[bezpečnostné zásady](../../SECURITY.md) pre príslušný kanál nahlasovania.

Pre ďalšiu prácu pridajte jednu vymedzenú obchodnú zostavu alebo vyhodnoťte inú
stratégiu vyhľadávania. Nerozširujte server o podporu ľubovoľných SQL dotazov len preto, aby bola
ukážka flexibilnejšia.

## Čo ste sa naučili

Úplná cesta spája aktuálne mechanizmy MCP, výslovnú autoritu a súdržný
databázový model, skutočné adaptéry na získavanie údajov a prevádzku založenú na dôkazoch.
[Predchádzajúce: monitorovanie](../11-Monitoring/README.md) |
[Nasledujúce: modul 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->