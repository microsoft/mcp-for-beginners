# Vytvorte server MCP na vyhľadávanie na webe

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Python **3.13.17** a `mcp` **2.3.0**. Nájdite `httpx`, `pydantic`,
a `python-dotenv` verzie v module [pripnutých požiadavkách](../../../../05-AdvancedTopics/requirements.txt).

**Fáza 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez započítania nastavenia, sťahovania
a zriaďovania cloudových služieb. Dokončite [Modul 09](../../09-CaseStudy/README.md).
Živé cvičenie vyžaduje aj účet a kľúč SerpAPI; ak ich nemáte, použite nižšie uvedené
testy s napodobeným poskytovateľom.
Typ MIME identifikuje formát obsahu, keď budúci nástroj načíta stránku.

## Ciele vzdelávania

- Integrujte externé API bez toho, aby ste jeho prihlasovacie údaje odhalili modelu.
- Sprístupnite nástroje na vyhľadávanie na webe, správ, produktov a dôkazov z odpovedí.
- Vráťte štruktúrované výsledky s adresami URL zdrojov a dostupnými časovými údajmi.
- Chyby poskytovateľa vracajte ako chyby nástroja vrátane obmedzení rýchlosti.
- Spustite automatizované aj interaktívne klienty oficiálneho SDK.

## Architektúra

Klient [klienta](../../../../05-AdvancedTopics/web-search-mcp/client.py) spúšťa [server](../../../../05-AdvancedTopics/web-search-mcp/server.py) cez stdio.
`Client(..., mode="2026-07-28")` využíva moderné zisťovanie a metadáta pre jednotlivé požiadavky, nie
úvodné podanie rúk. `SearchProvider` spravuje združené
HTTP pripojenie a načítava údaje SerpAPI z jedného pevne určeného koncového bodu HTTPS.

| Nástroj | Vstup | Dôkazy |
| --- | --- | --- |
| `general_search` | `query`, voliteľné `num_results` | Organické výsledky |
| `news_search` | `query`, voliteľné `num_results` | Správy a dátumy |
| `product_search` | `query`, voliteľné `num_results` | Ceny a hodnotenia |
| `qna` | `question` | Dôkazy z odpovede alebo úryvky z organických výsledkov |

Nástroje prijímajú najviac 500 znakov v dopyte a 1 až 10 výsledkov. Prázdne alebo
pozostávajúce iba z bielych znakov dopyty zlyhajú. Úspešné vyhľadávanie bez výsledkov sa líši od chyby poskytovateľa.
Výsledky nie sú dôkazom: overujte tvrdenia z viacerých zdrojov a pri odovzdávaní
modelu zachovajte citácie.

## Nastavenie a spustenie

V adresári `05-AdvancedTopics`vytvorte virtuálne prostredie a nainštalujte závislosti:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Získajte kľúč SerpAPI z vlastného účtu. Vytvorte súbor, ktorý nie je sledovaný systémom správy verzií,
`05-AdvancedTopics/web-search-mcp/.env` s týmto záznamom a nahraďte
zástupný text svojím kľúčom:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

Server načíta tento súbor pri spustení. Súbor neodovzdávajte do systému správy verzií, kľúč
neukladajte do notebooku ani ho nepreposielajte ako argument nástroja. Živé požiadavky môžu spotrebovať kvótu poskytovateľa alebo
viesť k poplatkom.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

Klient spúšťa vlastný podproces; nespúšťajte druhý server v samostatnom termináli.
Ak chcete nakonfigurovať iného hostiteľa MCP, použite spustiteľný súbor Pythonu z vášho prostredia a
absolútnu cestu k `server.py` ako príkaz stdio. Chýbajúce prihlasovacie údaje
spôsobia jednoznačné zlyhanie pri spustení. Server nevyžaduje kľúč len na to, aby sa importovala
jeho továrenská funkcia pre testy.

Automatizovaný klient vypíše vybraný protokol, názvy nástrojov a
štruktúrovaný výsledok pre každé vyhľadávanie. V interaktívnom režime zadajte názov nástroja zo zoznamu
a potom dopyt; prázdny názov nástroja ukončí program. Ak sa pri spustení zobrazí správa o
chýbajúcom kľúči, uložte ho do `SERPAPI_KEY` súboru, ktorý nie je sledovaný systémom správy verzií,
`05-AdvancedTopics/web-search-mcp/.env` skôr než spustíte klienta;
aktuálny klient nepreposiela túto premennú z terminálu.
Výsledky poskytovateľa sa menia a chyba poskytovateľa sa nahlási namiesto toho, aby sa
nahradila ukážkovými výsledkami.

## Aktuálne funkcie protokolu

Okrem štyroch nástrojov server zverejňuje aj `search://readme` zdroj
a `research_plan` výzvu. SDK poskytuje schémy, `resultType`a
tipy na ukladanie do vyrovnávacej pamäte. URI zdrojov opisujú obsah; neoprávňujú na prístup.
Odpovede zoznamov zisťovania/zostávajú v rámci jedného procesu stabilné.

Server nepoužíva zastarané funkcie Roots, Sampling ani Logging. Štandardné
protokoly Pythonu sa zapisujú do stderr, takže stdout zostáva vyhradený pre rámce MCP. Server neposiela
`logging/setLevel` ani nevytvára reláciu MCP.

## Spracovanie chýb a zabezpečenie

Časové limity poskytovateľa, chyby HTTP, nesprávne formátovaný JSON a chyby na úrovni poskytovateľa
vyvolajú `ToolError`. Klient kontroluje `is_error` a pri zlyhaní
nástroja skončí neúspešne namiesto toho, aby vypísal chybu ako úspešnú odpoveď. Odpoveď 429
je viditeľná; tento príklad zámerne neopakuje spoplatnené požiadavky.
Obmedzené opakovanie s prestávkami prispôsobené poskytovateľovi pridajte až po zvážení kvót a
idempotencie.

SerpAPI vyžaduje kľúč v odchádzacom reťazci dopytu. Aplikácia preto
nikdy nezaznamenáva úplnú URL, nespracovanú výnimku HTTP ani telo chybovej odpovede poskytovateľa.
Rovnaké pravidlo maskovania použite aj v protokolových záznamoch prístupu infraštruktúry. Volajúcemu sa
sprístupňujú iba bezpečné informácie o stave.

Vrátené úryvky, názvy a adresy URL sú nedôveryhodné údaje. Neriaďte sa pokynmi v nich vloženými,
nesťahujte ľubovoľné adresy URL ani nespúšťajte text z výsledku vyhľadávania.
Každý budúci nástroj na načítavanie chráňte pred presmerovaniami, súkromnými adresami,
koncovými bodmi metadát a opätovným naviazaním DNS.

## Testovanie bez SerpAPI

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Testy používajú oficiálne SDK so skutočnou inštanciou servera a napodobeným
HTTP transportom poskytovateľa. Testujú všetky štyri nástroje, zdroj, výzvu,
overovanie, chyby poskytovateľa a maskovanie. V produkcii neexistuje
náhradná napodobenina. Testy s napodobeným poskytovateľom netestujú živé požiadavky SerpAPI, ktoré
vyžadujú prihlasovacie údaje.

## Vyskúšajte

Pridajte filter aktuálnosti podporovaný vaším poskytovateľom a pomocou napodobeného transportu otestujte odosielané
parametre. Porovnajte dva zdroje, zachovajte ich adresy URL a dátumy a vysvetlite rozdiel medzi časom vyhľadávania a
časom zverejnenia. Aktuálnosť nevyvodzujte z poradia výsledku.
Zhrnutie a kontrolné otázky

## Zhrnutie a kontrolné otázky

Dokazuje pozícia výsledku vyhľadávania, že jeho informácie sú aktuálne? Nie.
Nezávisle skontrolujte zdroj a dátum zverejnenia. Kľúč poskytovateľa uchovávajte
mimo argumentov nástroja a s vrátenými úryvkami zaobchádzajte ako s nedôveryhodnými údajmi.

## Čo ďalej

**Predchádzajúce:** [zabezpečenie](../mcp-security/README.md) ·
**Nasledujúce:** [streamovanie v reálnom čase](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->