# Navrhnite kontextovo orientované vyhľadávanie v reálnom čase

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Python **3.13.17** a `mcp` **2.3.0**. Nájdite `httpx` verziu v
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fáza 5 · Pokročilá · Odhadovaný čas 60–120 minút**, bez započítania nastavenia, sťahovania
a zriaďovania cloudových zdrojov. Dokončite [Modul 09](../../09-CaseStudy/README.md)
a [lekciu o webovom vyhľadávaní](../web-search-mcp/README.md). Živé vyhľadávanie vyžaduje
konto SerpAPI; jeho simulované testy ho nevyžadujú.
Sémantické hodnotenie porovnáva význam; hybridné hodnotenie kombinuje sémantické a
signály založené na kľúčových slovách.
Falšovanie požiadaviek na strane servera (SSRF) spôsobuje, že server načíta neúmyselne zvolenú
sieťovú adresu.

## Ciele vzdelávania

- Prepojte poskytovateľa vyhľadávania pomocou aktuálnych nástrojov MCP.
- Rozlišujte čas dotazu, čas publikovania, oneskorenie indexovania a autoritu zdroja.
- Vytvárajte postupné vyhľadávania zohľadňujúce kontext s explicitnými vstupmi.
- Vyhodnocujte latenciu, pokrytie, pôvod údajov, náklady a odolnosť voči vkladaniu inštrukcií.

## Spustenie príkladu

Použite [server na vyhľadávanie na webe](../../../../05-AdvancedTopics/web-search-mcp/server.py) a
[klienta](../../../../05-AdvancedTopics/web-search-mcp/client.py) namiesto nich. Zachovávajú všeobecné, spravodajské,
produktové a vyhľadávanie dôkazov v odpovediach cez SerpAPI, pričom používajú moderné
vyhľadávanie a oficiálnu súpravu SDK MCP.

Postupujte podľa [pokynov na nastavenie vyhľadávania](../web-search-mcp/README.md) a zadajte kľúč poskytovateľa
bez jeho uloženia do systému správy verzií. V adresári `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

Hostiteľ spúšťa vlastný server cez stdio. Nevolá `initialize()` ani
nepredstiera, že relácia protokolu MCP uchováva výskumný kontext používateľa.

## Vyhľadávací proces

Začnite otázkou používateľa a explicitnými obmedzeniami, napríklad témou, dátumovým
rozsahom a prijateľnými typmi zdrojov. Zavolajte vhodný nástroj vyhľadávania zo zoznamu povolených
nástrojov, skontrolujte vrátené dôkazy a spresnený dotaz odošlite iba vtedy, keď
v prvej skupine výsledkov chýba konkrétna informácia.

Zaznamenávajte dotaz, čas načítania, URL zdroja, dostupný dátum
publikovania a tvrdenie, ktoré každý zdroj podporuje. Poradie výsledkov vyhľadávania nedokazuje
aktuálnosť ani správnosť. Ak dátumy chýbajú, ponechajte ich ako neznáme a
nenahrádzajte ich časovou značkou načítania. Panel s odpoveďou poskytovateľa je dôkaz,
nie nezávisle overená konečná odpoveď.

Pre stav výskumu naprieč volaniami použite explicitné argumenty alebo
[autorizovaný identifikátor](../mcp-root-contexts/README.md). Predvoľby ukladajte iba
s príslušným súhlasom a dobou uchovávania; samotné MCP sa od používateľa neučí ani
neudržiava profil.

## Výkon a federácia

Obmedzte dĺžku dotazu, počet výsledkov, časový limit požiadavky a celkový počet
kôl spresňovania. Opätovne používajte pripojenie k poskytovateľovi a zobrazujte zlyhania kvóty
namiesto tichého nahradenia zastaranými údajmi. Ak pridáte vyrovnávaciu pamäť, zahrňte do jej kľúča
parametre dotazu, pravidlá aktuálnosti a oprávnenie volajúceho.

Federované vyhľadávanie vyžaduje normalizáciu a deduplikáciu podľa kanonického zdroja,
nie iba zreťazenie hodnotení poskytovateľov. Zachovajte identitu poskytovateľa a
časové značky. Pomalý alebo nefunkčný poskytovateľ treba uviesť ako chýbajúce pokrytie;
nenahrádzajte ho vymyslenými dôkazmi.

Sémantické alebo hybridné hodnotenie vyhodnocujte na označených otázkach vrátane
náročných negatívnych príkladov. Porovnávajte úplnosť nájdenia, správnosť citácií, aktuálnosť, latenciu
a náklady. Viacfázový proces porovnajte na rovnakej pevnej množine údajov, aby
ďalšie kolo vyhľadávania odôvodnilo svoju zložitosť.

## Hranica dôvery

Úryvky a odkazované stránky považujte za nedôveryhodný obsah vrátane pokynov,
ktoré žiadajú agenta, aby ignoroval pravidlá. Vyhľadávací server sa pýta iba pevne určeného
koncového bodu poskytovateľa; nenačítava ľubovoľné URL výsledkov. Ak pridáte načítavač stránok,
uplatňujte pravidlá týkajúce sa veľkosti, typu MIME, presmerovaní, DNS a sieťových cieľov,
aby ste zabránili SSRF.

Nikdy nezaznamenávajte kľúč poskytovateľa, úplnú URL požiadavky obsahujúcu prihlasovacie údaje ani nespracovanú
výnimku poskytovateľa. Bez výslovného oprávnenia neposielajte súkromné dokumenty používateľa poskytovateľovi vyhľadávania
.

## Cvičenie a dôkazy

```powershell
python -m pytest tests\test_search.py -q
```

Testy so simulovaným poskytovateľom preverujú každý vyhľadávací nástroj cez skutočného klienta MCP,
vrátane limitov, chybných odpovedí, časových limitov, obmedzení frekvencie a
redakcie citlivých údajov. Testy nepotvrdzujú výsledky SerpAPI v reálnom čase ani hodnotenie
a aktuálnosť v reálnom svete. Vyhodnoťte ich pomocou prihlasovacích údajov a evaluačnej množiny.

Pridajte otestovaný dátumový filter, vykonajte dvojfázové skúmanie a uveďte dva
nezávislé zdroje. Vysvetlite, ktoré tvrdenia zostávajú neisté aj po
úspešnom volaní nástroja.

## Kontrola a zhrnutie

Môže čas načítania nahradiť chýbajúci dátum publikovania? Nie. Zaznamenajte
dátum publikovania ako neznámy a zachovajte URL zdroja. Simulované testy
preverujú hranicu vyhľadávania MCP, nie aktuálnosť živých výsledkov.

## Čo ďalej

**Predchádzajúce:** [streamovanie v reálnom čase](../mcp-realtimestreaming/README.md) ·
**Ďalšie:** [integrácia agenta Foundry](../mcp-foundry-agent-integration/README.md).
Ak si chcete zopakovať autorizáciu, vráťte sa k [Fáze 3 Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->