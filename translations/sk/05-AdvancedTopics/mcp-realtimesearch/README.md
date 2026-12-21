# Navrhovanie kontextovo orientovaného vyhľadávania v reálnom čase

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Python **3.13.17** a `mcp` **2.3.0**. Nájdite `httpx` verziu v súbore
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. fáza · Pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez nastavenia, sťahovania
a zriaďovania cloudových služieb. Dokončite [modul 09](../../09-CaseStudy/README.md)
a [lekciu o vyhľadávaní na webe](../web-search-mcp/README.md). Živé vyhľadávanie vyžaduje
konto SerpAPI; jeho simulované testy ho nevyžadujú.
Sémantické hodnotenie porovnáva význam; hybridné hodnotenie kombinuje sémantické a
signály založené na kľúčových slovách.
Falšovanie požiadaviek na strane servera (SSRF) spôsobuje, že server načíta nezamýšľanú
sieťovú adresu.

## Ciele vzdelávania

- Pripojte poskytovateľa vyhľadávania pomocou aktuálnych nástrojov MCP.
- Rozlišujte čas zadania dopytu, čas publikovania, oneskorenie indexovania a dôveryhodnosť zdroja.
- Vytvárajte viacstupňové vyhľadávania zohľadňujúce kontext s explicitnými vstupmi.
- Vyhodnocujte latenciu, pokrytie, pôvod informácií, náklady a odolnosť voči vkladaniu škodlivých pokynov.

## Spustenie príkladu

Použite [server na vyhľadávanie na webe](../../../../05-AdvancedTopics/web-search-mcp/server.py) a
[klienta](../../../../05-AdvancedTopics/web-search-mcp/client.py) namiesto toho. Zachovávajú vyhľadávanie všeobecných informácií, správ,
produktov a dôkazov pre odpovede cez SerpAPI a zároveň používajú moderné
vyhľadávanie a oficiálnu súpravu SDK pre MCP.

Postupujte podľa pokynov na [nastavenie vyhľadávania](../web-search-mcp/README.md) a zadajte kľúč poskytovateľa
bez jeho potvrdenia do systému správy verzií. Hostiteľ spúšťa `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

vlastný server cez stdio. Nevolá `initialize()` ani
nepredstiera, že relácia protokolu MCP uchováva kontext výskumu používateľa.

## Postup vyhľadávania

Začnite otázkou používateľa a explicitnými obmedzeniami, napríklad témou, časovým
rozsahom a prijateľnými typmi zdrojov. Zavolajte vhodný nástroj na vyhľadávanie zo zoznamu povolených nástrojov,
skontrolujte vrátené dôkazy a spresnite dopyt iba vtedy, keď v prvej množine výsledkov
chýba konkrétna informácia.

Zaznamenávajte dopyt, čas získania výsledkov, URL zdroja, dostupný dátum publikovania
a tvrdenie, ktoré každý zdroj podporuje. Poradie výsledkov vyhľadávania nedokazuje
aktuálnosť ani správnosť. Ak dátumy chýbajú, ponechajte ich ako neznáme, nenahrádzajte ich
časovou značkou získania výsledkov. Odpoveď poskytovateľa v informačnom poli je dôkaz,
nie nezávisle overená konečná odpoveď.

Na uchovanie stavu výskumu medzi jednotlivými volaniami použite explicitné argumenty alebo
[autorizovaný identifikátor](../mcp-root-contexts/README.md). Nastavenia ukladajte iba
s primeraným súhlasom a lehotou uchovávania; samotné MCP sa od používateľa neučí ani
neuchováva profil.

## Výkon a federácia

Obmedzte dĺžku dopytu, počet výsledkov, časový limit požiadavky a celkový počet
kôl spresňovania. Opätovne používajte pripojenie k poskytovateľovi a zobrazujte chyby kvót
namiesto tichého nahrádzania zastaranými údajmi. Ak pridáte vyrovnávaciu pamäť, zahrňte do jej kľúča
parametre dopytu, pravidlá aktuálnosti a autorizáciu volajúceho.

Pri federovanom vyhľadávaní je potrebná normalizácia a deduplikácia podľa kanonického zdroja,
nielen spájanie poradí výsledkov od poskytovateľov. Zachovajte identitu poskytovateľa a
časové značky. Pomalý alebo nedostupný poskytovateľ znamená chýbajúce pokrytie;
nenahrádzajte ho vymyslenými dôkazmi.

Sémantické alebo hybridné hodnotenie vyhodnocujte pomocou označených otázok vrátane
náročných negatívnych príkladov. Porovnávajte úplnosť nájdenia, správnosť citácií, aktuálnosť, latenciu
a náklady. Viacstupňový postup vyhodnocujte na rovnakej pevne stanovenej množine údajov, aby si ďalšie kolo vyhľadávania
svoju zložitosť zaslúžilo.

## Hranica dôvery

Úryvky a prepojené stránky považujte za nedôveryhodný obsah vrátane pokynov
žiadajúcich agenta, aby ignoroval pravidlá. Server vyhľadávania sa pýta iba na pevne stanovený
koncový bod poskytovateľa; nenačítava ľubovoľné adresy URL z výsledkov. Ak pridáte načítavač stránok,
vynucujte pravidlá pre veľkosť, MIME, presmerovania, DNS a sieťové cieľové adresy,
aby ste zabránili SSRF.

Nikdy nezaznamenávajte kľúč poskytovateľa, celú URL požiadavky obsahujúcu prihlasovacie údaje ani nespracovanú
výnimku poskytovateľa. Bez výslovného oprávnenia neposielajte poskytovateľovi vyhľadávania
súkromné dokumenty používateľa.

## Overenie a dôkazy

```powershell
python -m pytest tests\test_search.py -q
```

Testy so simulovaným poskytovateľom overujú všetky nástroje vyhľadávania prostredníctvom skutočného klienta MCP
vrátane obmedzení, chybných odpovedí, časových limitov, limitov počtu požiadaviek a
redakcie citlivých údajov. Testy nepotvrdzujú výsledky živého vyhľadávania v SerpAPI ani reálne poradie
a aktuálnosť výsledkov. Vyhodnoťte ich pomocou prihlasovacích údajov a testovacej množiny.

Pridajte otestovaný filter dátumu, vykonajte dvojstupňové vyhľadávanie a citujte dva
nezávislé zdroje. Vysvetlite, ktoré tvrdenia zostávajú neisté aj po
úspešnom volaní nástroja.

## Kontrola a zhrnutie

Môže časová značka získania výsledkov zastúpiť chýbajúci dátum publikovania? Nie. Zaznamenajte
dátum publikovania ako neznámy a zachovajte URL zdroja. Simulované testy
overujú hranicu vyhľadávania MCP, nie aktuálnosť živých výsledkov.

## Čo ďalej

**Predchádzajúce:** [streamovanie v reálnom čase](../mcp-realtimestreaming/README.md) ·
**Nasledujúce:** [integrácia agenta Foundry](../mcp-foundry-agent-integration/README.md).
Ak si chcete zopakovať autorizáciu, vráťte sa k téme [Microsoft Entra ID, 3. fáza](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->