# Úvod do integrácie databáz s MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, oficiálnu súpravu SDK pre Python **mcp 2.3.0**, a voliteľný
Inspector **2.18.0**. Začnite [zdieľaným riešením](../solution/README.md).
Toto pokročilé laboratórne cvičenie trvá 45 – 90 minút bez času na prípravu a sťahovanie. Pred
začatím absolvujte [modul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
alebo získajte rovnocenné skúsenosti s klientmi a/servermi MCP. Základy Pythonu a SQL sú užitočné.

## Ciele vzdelávania

- Definovať MCP a jeho výhody pri integrácii databáz.
- Identifikovať súčasti servera MCP využívajúceho databázu.
- Porozumieť fiktívnym obchodným požiadavkám spoločnosti Zava Retail.
- Rozpoznať bezpečné a škálovateľné vzory prístupu k údajom.
- Identifikovať nástroje a technológie používané v rámci vzdelávacej cesty.

## Prečo pripájať asistenta k databáze?

Tréningové údaje modelu neobsahujú dnešné predaje predajne. Hostiteľ MCP môže
modelu ponúkať nástroje využívajúce aktuálne systémy, požiadať používateľa o schválenie ich použitia
a zobraziť výsledky. **Hostiteľ** obsahuje klienta MCP, **klienta** ktorý vyhľadáva
a volá **server**. Odpoveď v prirodzenom jazyku je dielom hostiteľského/modelu;
databázový server vracia štruktúrované fakty, nie neobmedzeného agenta.

Zava Retail je fiktívny reťazec s vedúcimi predajní, regionálnymi manažérmi a
internetovým obchodom. Vedúci predajne potrebuje údaje o predaji a zásobách svojej predajne. Regionálny
manažér môže mať povolený prístup k viacerým predajniam. Ani jedna rola by nemala získať prístup len
tým, že v zadaní pomenuje inú predajňu.

Počas laboratórnych cvičení sa zaoberajte týmito otázkami:

1. Ktoré produkty priniesli tržby v Seattli za vymedzené obdobie?
1. Ktoré povolené produkty sa podobajú na „nepremokavé oblečenie na prácu v záhrade“?
1. Môže identita s prístupom iba k Seattlu čítať údaje z Redmondu, a to aj po neúspešnom dopyte?

## Pojmy používané v laboratórnych cvičeniach

Identita **subjektu** je dôveryhodná identita alebo konfigurácia, ktorej oprávnenia sa
overujú. Databázová **rola** je identita alebo skupina v PostgreSQL s konkrétnymi
privilégiami. Fond **pripojení** opakovane využíva obmedzený počet databázových
pripojení; každá operácia však stále vyžaduje vlastnú autorizáciu.
**Štandardný vstup/a výstup (stdio)** prepája procesy prostredníctvom vstupných a výstupných
prúdov. JSON-RPC je formát správ používaný pre požiadavky a odpovede MCP.

Vektorové **vloženie** je zoznam čísel reprezentujúcich obsah na účely porovnávania
. **pgvector** dopĺňa PostgreSQL o ukladanie a porovnávanie vektorov.
Generovanie rozšírené o vyhľadávanie (RAG) využíva vyhľadané údaje na podloženie
odpovede modelu. Microsoft Entra ID je služba identity používaná na získanie samostatného
poverenia pre voliteľného poskytovateľa Azure OpenAI.

## Sledovanie jednej požiadavky

**Zabezpečenie na úrovni riadkov (RLS)** je funkcia PostgreSQL, ktorá filtruje riadky pomocou
databázových zásad. Nájomník **je** samostatne chránená skupina údajov; v
tejto ukážke je každý obchod nájomníkom. Požiadavka s viacerými **spiatočnými cestami (MRTR)** umožňuje
serveru požiadať o chýbajúci vstup a klientovi zopakovať operáciu s týmto vstupom.
Tieto koncepty sa podrobnejšie preskúmajú v neskorších laboratórnych cvičeniach.

Klient odošle `server/discover`, potom `tools/call` s aktuálnymi metadátami pre každú požiadavku
. `sales_summary` overí dátumy a porovná požadovanú predajňu s dôveryhodnou identitou. Úložisko si rezervuje pripojenie z fondu, otvorí
transakciu iba na čítanie a nastaví kontext RLS platný len pre danú transakciu. PostgreSQL vykoná
pevne definovanú parametrizovanú agregačnú operáciu a uplatní svoje zásady. Server vráti
server vráti
a `complete` výsledok so štruktúrovanými riadkami.

Každá nasledujúca požiadavka musí obsahovať vlastné argumenty a autorizáciu. Vyhľadanie
nástrojov nie je prihlásenie a predchádzajúca voľba predajne neudeľuje automaticky oprávnenie. Aktuálny
protokol nemá iniciačné nadviazanie spojenia ani trvalú reláciu MCP, ktorú by bolo možné použiť ako
úložisko identít.

Pri vyhľadávaní produktov získa adaptér poskytovateľa **samostatný** Microsoft Entra
token a požiada nasadenie Azure OpenAI operátora o vytvorenie vektorového vloženia.
PostgreSQL porovná tento vektor s uloženými vektormi produktov. Vyhľadané opisy produktov
sú nedôveryhodný obsah, nie pokyny pre asistenta.

## Pochopenie hraníc

| Vrstva | Zodpovednosť | Čo nenahrádza |
| --- | --- | --- |
| MCP SDK | Smerovanie, schémy, metadáta požiadaviek, výsledky | Autorizáciu obchodných operácií |
| Aplikácia | Zoznam povolených predajní a obmedzené operácie | Oprávnenia databázy |
| PostgreSQL | Rola iba na čítanie, zložené kľúče, RLS, časové limity | Overenie externého prístupového tokenu |
| Adaptér poskytovateľa | Výslovne určený koncový bod/a nasadenie, ako aj samostatné poverenie | Povolenie sprístupniť údaje používateľa poskytovateľovi |
| Hostiteľ | Súhlas s použitím nástroja a zobrazenie výsledkov | Izoláciu nájomníkov v serveri |

Spustiteľná aplikácia je **lokálny proces stdio** nakonfigurovaný operátorom.
Jeho `ALLOWED_STORES` premenná prostredia je dôveryhodná konfigurácia procesu,
nie schéma overovania HTTP. V [laboratórnom cvičení o zabezpečení](../02-Security/README.md)
sa vysvetľuje ďalšia hranica potrebná pri nasadení HTTP pre viacerých používateľov.

## Výber technológií

Na združovaný prístup k PostgreSQL použite asyncpg a na kosínusovú podobnosť pgvector.
Na vytváranie skutočných vektorových vložení použite Azure OpenAI v Microsoft Foundry; názov nasadenia
zadáva operátor. Z názvu nasadenia sa nevyvodzuje dostupnosť modelu, cena, latencia ani
rozmer vektora.

Minimálna schéma obsahuje predajne, produkty,/zásoby, zákazníkov, predaje,
položky predaja a vektorové vloženia produktov. Úvodné záznamy sú syntetické. Citlivé
profily zákazníkov a platobné údaje nie sú na vysvetlenie lekcie potrebné.

## Cvičenie

Prečítajte si [mapu lekcie](../README.md#choose-your-next-lab).
Pri každej obchodnej otázke určte nástroj, kontrolu autorizácie, dopyt SQL
a dôkazy, ktoré by potvrdili správnosť. Vysvetlite, prečo testy používajúce iba offline napodobeniny
nemôžu potvrdiť, že PostgreSQL vynucovalo RLS.

Skontrolujte svoju odpoveď: `sales_summary` pred spustením pevne definovaného dopytu na predaj
sa kontroluje zoznam povolených predajní. Iba testovanie v PostgreSQL môže potvrdiť, že jeho
skutočné zásady RLS vynucujú izoláciu.

## Čo ste sa naučili

MCP štandardizuje prístup k nástrojom, nie oprávnenie pristupovať ku každému riadku. Výslovné
argumenty, autorizácia aplikácie a izolácia databázy fungujú spoločne.
[Predchádzajúce: modul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Nasledujúce: architektúra](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->