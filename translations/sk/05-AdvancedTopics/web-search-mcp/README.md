# Vytvorte server MCP na vyhľadávanie na webe

Táto lekcia je zameraná na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Python **3.13.17** a `mcp` **2.3.0**. Nájdite `httpx`, `pydantic`,
a `python-dotenv` verzie v súbore modulu [requirements s pripnutými verziami](../../../../05-AdvancedTopics/requirements.txt).

**Fáza 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez času na nastavenie, sťahovanie
a konfiguráciu cloudu. Dokončite [Modul 09](../../09-CaseStudy/README.md).
Cvičenie v reálnom prostredí vyžaduje aj účet a kľúč SerpAPI; ak ich nemáte, použite nižšie uvedené
testy s imitovaným poskytovateľom.
Typ MIME určuje formát obsahu, keď budúci nástroj načíta stránku.

## Ciele vzdelávania

- Integrujte externé rozhranie API bez toho, aby ste modelu sprístupnili jeho prihlasovacie údaje.
- Sprístupnite nástroje na vyhľadávanie na webe, správ, produktov a dôkazov v odpovediach.
- Vráťte štruktúrované výsledky s URL zdrojov a dostupnými časovými údajmi.
- Zobrazte zlyhania poskytovateľa ako chyby nástroja vrátane prekročenia limitu požiadaviek.
- Spustite automatizovaných aj interaktívnych klientov oficiálneho SDK.

## Architektúra

Klient [klient](../../../../05-AdvancedTopics/web-search-mcp/client.py) spúšťa [server](../../../../05-AdvancedTopics/web-search-mcp/server.py) cez stdio.
`Client(..., mode="2026-07-28")` používa moderné zisťovanie a metadáta pre každú požiadavku
metadáta, nie úvodné nadviazanie spojenia. `SearchProvider` spravuje združené
HTTP spojenie a načítava údaje SerpAPI z jedného pevne určeného koncového bodu HTTPS.

| Nástroj | Vstup | Dôkazy |
| --- | --- | --- |
| `general_search` | `query`, voliteľné `num_results` | Organické výsledky |
| `news_search` | `query`, voliteľné `num_results` | Správy a dátumy |
| `product_search` | `query`, voliteľné `num_results` | Ceny a hodnotenia |
| `qna` | `question` | Dôkazy z odpovedí alebo úryvky z organických výsledkov |

Nástroje prijímajú najviac 500 znakov v dopyte a 1 až 10 výsledkov. Prázdne alebo medzerami tvorené
dopyty zlyhajú. Úspešné vyhľadávanie bez výsledkov sa líši od chyby poskytovateľa.
Výsledky nie sú dôkazom: overujte tvrdenia z viacerých zdrojov a pri odovzdávaní
údajov modelu zachovajte citácie.

## Nastavenie a spustenie

V `05-AdvancedTopics`vytvorte virtuálne prostredie a nainštalujte závislosti:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Získajte kľúč SerpAPI zo svojho účtu. Vytvorte súbor, ktorý sa nesleduje systémom správy verzií,
`05-AdvancedTopics/web-search-mcp/.env` a vložte doň tento záznam; nahraďte
zástupný text svojím kľúčom:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

Server načíta tento súbor pri spustení. Súbor neodovzdávajte do systému správy verzií, nevkladajte kľúč
do poznámkového bloku ani ho neposielajte ako argument nástroja. Živé požiadavky môžu spotrebovať váš
limit u poskytovateľa alebo spôsobiť poplatky.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

Klient spúšťa vlastný podproces; nespúšťajte druhý server v termináli.
Ak chcete nakonfigurovať iného hostiteľa MCP, použite spustiteľný súbor Pythonu vo svojom prostredí a
absolútnu cestu k `server.py` ako príkaz stdio. Chýbajúce prihlasovacie údaje
spôsobia výslovné zlyhanie pri spustení. Server nevyžaduje kľúč len na importovanie
jeho továrenskej funkcie pre testy.

Automatizovaný klient vypíše vybraný protokol, názvy nástrojov a
štruktúrovaný výsledok každého vyhľadávania. V interaktívnom režime zadajte názov uvedeného nástroja
a potom dopyt; prázdny názov nástroja ukončí program. Ak sa pri spustení zobrazí hlásenie o
chýbajúcom kľúči, vložte `SERPAPI_KEY` do súboru, ktorý sa nesleduje systémom správy verzií,
`05-AdvancedTopics/web-search-mcp/.env` pred spustením klienta;
aktuálny klient túto premennú z terminálu nepreposiela.
Výsledky poskytovateľa sa líšia a zlyhanie poskytovateľa sa nahlási namiesto toho, aby sa
nahradilo ukážkovými výsledkami.

## Aktuálne funkcie protokolu

Okrem štyroch nástrojov server zverejňuje `search://readme` zdroj
a `research_plan` výzvu. SDK poskytuje schémy, `resultType`, ako aj
rady pre vyrovnávaciu pamäť. URI zdrojov opisujú obsah; neoprávňujú na prístup.
Odpovede v zozname/zisťovania zostávajú stabilné počas celého procesu.

Server nepoužíva zastarané funkcie Roots, Sampling ani Logging. Štandardné
protokoly Pythonu smerujú na stderr, takže stdout zostáva vyhradený pre rámce MCP. Server neposiela
`logging/setLevel` ani nenadväzuje reláciu MCP.

## Spracovanie chýb a bezpečnosť

Časové limity poskytovateľa, chyby HTTP, nesprávne naformátovaný JSON a chyby na úrovni poskytovateľa
vyvolajú výnimku `ToolError`. Klient kontroluje `is_error` a pri zlyhaní
nástroja skončí neúspešne namiesto toho, aby vypísal chybu ako úspešnú odpoveď. Odpoveď 429
je viditeľná; tento príklad zámerne neopakuje spoplatnené požiadavky.
Obmedzené opakovanie požiadaviek s odstupom a so zohľadnením poskytovateľa pridajte až po zvážení toho, ako sa uplatňujú limity
a idempotencia.

SerpAPI vyžaduje kľúč v reťazci dopytu odchádzajúcej požiadavky. Aplikácia preto
nikdy nezaznamenáva úplnú URL, nespracovanú výnimku HTTP ani telo chyby poskytovateľa.
Prístupové protokoly infraštruktúry nastavte tak, aby používali rovnaké pravidlo redakcie. Iba
bezpečné informácie o stave sa dostanú k volajúcemu.

Vrátené úryvky, názvy a URL sú nedôveryhodné údaje. Neriaďte sa vloženými
pokynmi, nesťahujte ľubovoľné URL ani nespúšťajte text z výsledku vyhľadávania.
Chráňte každý budúci nástroj na načítavanie pred presmerovaniami, súkromnými adresami,
koncovými bodmi metadát a opätovným naviazaním DNS.

## Testovanie bez SerpAPI

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Testy používajú oficiálne SDK so skutočnou inštanciou servera a imitovaným
HTTP prenosom poskytovateľa. Testujú všetky štyri nástroje, zdroj, výzvu,
overovanie, zlyhania poskytovateľa a redakciu. V produkcii nie je k dispozícii
náhradný imitovaný režim. Imitované testy neoverujú živé požiadavky SerpAPI, ktoré
vyžadujú prihlasovacie údaje.

## Vyskúšajte

Pridať filter aktuálnosti podporovaný poskytovateľom a otestovať jeho odchádzajúce
parametre pomocou imitovaného prenosu. Porovnať dva zdroje, zachovať ich
URL a dátumy a vysvetliť rozdiel medzi časom vyhľadávania a časom zverejnenia.
Aktuálnosť neodvodzujte z pozície výsledku.

## Kontrola a zhrnutie

Dokazuje pozícia výsledku vyhľadávania, že informácie v ňom sú aktuálne? Nie.
Zdroj a dátum zverejnenia overujte samostatne. Kľúč poskytovateľa
neuvádzajte v argumentoch nástroja a vrátené úryvky považujte za nedôveryhodné údaje.

## Čo ďalej

**Predchádzajúce:** [bezpečnosť](../mcp-security/README.md) ·
**Nasledujúce:** [streamovanie v reálnom čase](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->