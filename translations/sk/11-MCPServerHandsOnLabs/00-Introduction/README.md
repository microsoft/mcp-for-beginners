# Úvod do integrácie databázy MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, oficiálny Python SDK **mcp 2.3.0**, a voliteľný
Inspector **2.18.0**. Začnite [zdieľaným riešením](../solution/README.md).
Toto pokročilé praktické cvičenie trvá 45 až 90 minút, bez započítania nastavenia a sťahovania. Pred
začatím absolvujte [modul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
alebo získajte rovnocenné skúsenosti s klientom MCP/a serverom. Základy Pythonu a SQL vám pomôžu.

## Ciele výučby

- Definovať MCP a jeho prínosy pre integráciu databáz.
- Identifikovať komponenty servera MCP napojeného na databázu.
- Porozumieť obchodným požiadavkám fiktívnej spoločnosti Zava Retail.
- Rozpoznať bezpečné a škálovateľné vzory prístupu k údajom.
- Identifikovať nástroje a technológie používané v študijnej ceste.

## Prečo pripájať asistenta k databáze?

Tréningové údaje modelu neobsahujú dnešné predaje v predajni. Hostiteľ MCP môže
modelu ponúknuť nástroje napojené na živé systémy, požiadať používateľa o schválenie ich použitia
a zobraziť výsledky. Hostiteľ **hostiteľ** obsahuje klienta MCP, **klienta** ktorý vyhľadáva
a volá **server**. Odpoveď v prirodzenom jazyku je dielom/modelu hostiteľa;
databázový server vracia štruktúrované fakty, nie neobmedzeného agenta.

Zava Retail je fiktívna sieť s vedúcimi predajní, regionálnymi manažérmi a
internetovým obchodom. Vedúci predajne potrebuje údaje o predaji a zásobách svojej predajne. Regionálny
manažér môže mať povolený prístup k viacerým predajniam. Ani jedna rola by nemala získať prístup len tým, že
v zadaní pomenuje inú predajňu.

Počas praktických cvičení sa zaoberajte týmito otázkami:

1. Ktoré produkty priniesli v Seattli tržby počas vymedzeného obdobia?
1. Ktoré povolené produkty sa podobajú na „nepremokavé oblečenie na prácu v záhrade“?
1. Môže identita s prístupom iba do Seattlu čítať údaje z Redmondu, a to aj po neúspešnom dotaze?

## Pojmy používané v praktických cvičeniach

Identita **identita** je dôveryhodná identita alebo konfigurácia, ktorej oprávnenia sa
kontrolujú. Databázová **rola** je identita alebo skupina v PostgreSQL s konkrétnymi
oprávneniami. Pool **pripojení** opätovne používa obmedzený počet databázových
pripojení; každá operácia však stále vyžaduje vlastnú autorizáciu.
**Štandardný vstup/výstup (stdio)** prepája procesy prostredníctvom vstupných a výstupných
prúdov. JSON-RPC je formát správ používaný pre požiadavky a odpovede MCP.

Vektorová **embedding** je zoznam čísel, ktorý reprezentuje obsah na účely porovnávania
podobnosti. **pgvector** pridáva do PostgreSQL ukladanie vektorov a ich porovnávanie.
Generovanie rozšírené o vyhľadávanie (RAG) využíva vyhľadané údaje na ukotvenie odpovede
modelu. Microsoft Entra ID je služba identít používaná na získanie samostatného
poverenia pre voliteľného poskytovateľa Azure OpenAI.

## Sledujte jednu požiadavku

**Zabezpečenie na úrovni riadkov (RLS)** je funkcia PostgreSQL, ktorá filtruje riadky pomocou
databázových politík. Nájomník **nájomník** je samostatne chránená skupina údajov; v
tejto ukážke je každý obchod nájomníkom. Požiadavka s viacerými spiatočnými cestami **požiadavka s viacerými spiatočnými cestami (MRTR)** umožňuje
serveru vyžiadať chýbajúci vstup a klientovi zopakovať operáciu s týmto vstupom.
Tieto pojmy preskúmate v ďalších praktických cvičeniach.

Klient odošle `server/discover`, potom `tools/call` s aktuálnymi metadátami pre každú požiadavku
metadátami. `sales_summary` overí dátumy a skontroluje požadovanú predajňu voči dôveryhodnej identite. Repozitár si požičia pripojenie z poolu, otvorí
transakciu určenú iba na čítanie a nastaví kontext RLS platný len pre túto transakciu. PostgreSQL vykoná
pevne definovaný parametrizovaný agregačný dotaz a uplatní svoje politiky. Server vráti
výsledok
s `complete` štruktúrovanými riadkami.

Nasledujúca požiadavka musí obsahovať vlastné argumenty a autorizáciu. Vyhľadávanie
nie je prihlásenie a predchádzajúca voľba predajne nepredstavuje trvalé oprávnenie. Aktuálny
protokol nemá inicializačné podanie ruky ani trvalú reláciu MCP, ktorú by bolo možné použiť ako
úložisko identít.

Pri vyhľadávaní produktov adaptér poskytovateľa získa **samostatný** Microsoft Entra
token a požiada o embedding nasadenie Azure OpenAI prevádzkovateľa.
PostgreSQL porovná tento vektor s uloženými vektormi produktov. Načítané opisy produktov
sú nedôveryhodný obsah, nie pokyny pre asistenta.

## Pochopte hranice

| Vrstva | Zodpovednosť | Čo nenahrádza |
| --- | --- | --- |
| MCP SDK | Smerovanie, schémy, metadáta požiadaviek, výsledky | Autorizáciu na úrovni aplikácie |
| Aplikácia | Zoznam povolených predajní a obmedzené operácie | Oprávnenia databázy |
| PostgreSQL | Rola iba na čítanie, zložené kľúče, RLS, časové limity | Overenie externého prístupového tokenu |
| Adaptér poskytovateľa | Explicitný koncový bod/nasadenie a samostatné poverenie | Povolenie sprístupniť údaje používateľa poskytovateľovi |
| Hostiteľ | Súhlas s použitím nástrojov a prezentácia výsledkov | Izoláciu nájomníkov v rámci servera |

Spustiteľná aplikácia je **lokálny proces stdio** konfigurovaný jeho prevádzkovateľom.
Jeho `ALLOWED_STORES` premenná prostredia je dôveryhodná konfigurácia procesu,
nie schéma overovania HTTP. V [praktickom cvičení o zabezpečení](../02-Security/README.md)
sa vysvetľuje, aká dodatočná hranica je potrebná pri nasadení HTTP pre viacerých používateľov.

## Výber technológií

Na asynchrónny prístup k PostgreSQL cez pool pripojení použite asyncpg a na kosínusovú podobnosť pgvector.
Na vytváranie skutočných embeddingov použite Azure OpenAI v Microsoft Foundry a názov nasadenia
nechajte zadať prevádzkovateľom. Dostupnosť modelu, cenu, latenciu ani rozmer vektora
nemožno odvodiť z názvu nasadenia.

Minimálna schéma obsahuje predajne, produkty/zásoby, zákazníkov, predaje,
položky predaja a embeddingy produktov. Záznamy úvodných údajov sú syntetické. Citlivé
profily zákazníkov ani platobné údaje nie sú na zvládnutie lekcie potrebné.

## Cvičenie

Prečítajte si [prehľad lekcie](../README.md#choose-your-next-lab).
Pri každej obchodnej otázke určte nástroj, kontrolu autorizácie, dotaz SQL
a dôkaz, ktorý by potvrdil správnosť. Vysvetlite, prečo simulácie bez pripojenia
nedokážu potvrdiť, že PostgreSQL vynútilo RLS.

Skontrolujte svoju odpoveď: `sales_summary` pred spustením pevne definovaného dotazu na predaje kontroluje zoznam povolených predajní. Iba testovanie v PostgreSQL môže potvrdiť, že jeho
skutočné politiky RLS vynucujú izoláciu.
skutočné politiky RLS vynucujú izoláciu.

## Čo ste sa naučili

MCP štandardizuje prístup k nástrojom, nie oprávnenie pristupovať ku každému riadku. Explicitné
argumenty, autorizácia aplikácie a izolácia databázy fungujú spoločne.
[Predchádzajúce: modul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Nasledujúce: architektúra](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->