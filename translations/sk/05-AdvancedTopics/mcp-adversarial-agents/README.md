# Adverzariálne uvažovanie viacerých agentov s MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Python **3.13.17**, `mcp` **2.3.0**, a `openai` **3.44.0**, pripnuté v súbore
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fáza 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez započítania nastavenia, sťahovania
a zriaďovania cloudových zdrojov. Dokončite [Modul 09](../../09-CaseStudy/README.md)
a pripravte [lokálne testovacie prostredie](../README.md#run-and-validate).
Tu adversariálne znamená, že agenti zámerne zvažujú protichodné argumenty;
nedáva im to povolenie obchádzať ochranné mechanizmy nástrojov.
Východisková metóda je porovnávací prístup, napríklad odpovedanie na rovnaké otázky
pomocou jedného agenta, s ktorým vyhodnocujete debatu.

## Ciele vzdelávania

- Priraďte nezávislým agentom protichodné úlohy uvažovania nad spoločnými dôkazmi z MCP.
- Zachovajte pôvod dôkazov a zároveň udržujte konverzáciu každého agenta oddelenú.
- Pridajte ohraničený krok posudzovania, ktorý uvádza mieru neistoty.
- Rozlišujte medzi zhodou v debate a správnosťou a presadzujte pravidlá používania nástrojov centrálne.

## Preskúmajte príklad

Funkcia [debate](../../../../05-AdvancedTopics/samples/debate.py) používa aktuálnu súpravu SDK poskytovateľa a
oficiálny server MCP `Client`. Načíta rovnaké dôkazy dostupné iba na čítanie prostredníctvom
`route_query`, potom ich odošle do dvoch nezávislých volaní Responses:

| Úloha | Pokyn |
| --- | --- |
| Za | Argumentujte v prospech tvrdenia, uvádzajte zdroj a mieru neistoty |
| Proti | Argumentujte proti tvrdeniu na základe rovnakých dôkazov |
| Posudzovateľ | Porovnajte oba argumenty s dôkazmi; zhoda nie je dôkazom správnosti |

`asyncio.TaskGroup` obmedzuje tieto dve paralelné argumentačné úlohy a pri zlyhaní jednej zruší
druhú úlohu. Výsledky posudzuje tretie, samostatné volanie poskytovateľa.
Výstup každého argumentu je obmedzený na 400 tokenov; výstup posudzovateľa na 500 tokenov.
Nedochádza k rekurzívnemu spúšťaniu agentov ani k neohraničenej debatnej slučke.

Dôkazy pochádzajú z explicitného syntetického testovacieho súboru v súbore
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Neprezentuje sa ako
aktuálne počasie ani ako náhrada pri zlyhaní poskytovateľa. Ak chcete uskutočniť živé výskumné
cvičenie, zámerne ho nahraďte
[otestovaným vyhľadávacím serverom](../web-search-mcp/README.md)a zachovajte pritom adresy URL a dátumy.

## Spustenie a testovanie

V adresári `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

Test volá `debate` pomocou skutočného moderného klienta MCP a simulovaného
poskytovateľa. Kontroluje spoločné dôkazy, protichodné úlohy, odlišné volania,
vstup posudzovateľa, limity výstupu a spracovanie zlyhaní. Most Foundry
[Most Foundry](../mcp-foundry-agent-integration/README.md) poskytuje vzor nasadenia a poverení
pre živú hostiteľskú aplikáciu.

Ak chcete z tohto hostiteľa spustiť debatu, zadajte nakonfigurovaného klienta poskytovateľa,
`Client(..., mode="2026-07-28")`, názov nasadenia a ohraničené tvrdenie.
Poverenia poskytovateľa uchovávajte mimo výziev a argumentov nástrojov.
Lokálne testy neskúšajú debaty so živými modelmi ani nepreukazujú zlepšenie
kvality či správanie účtovania v cloude. Ich vyhodnotenie si vyžaduje poverenia
a súbor vyhodnocovacích údajov.

## Obmedzenia a bezpečnosť

Dvaja agenti môžu vychádzať z rovnakého nepravdivého predpokladu. Posudzovateľ môže uprednostniť plynulý text
pred dôkazmi. Vyhodnoťte tento prístup v porovnaní s východiskovou metódou s jedným agentom pomocou
otázok so známymi odpoveďami, kontroly citácií a ľudského posúdenia. Merajte aj dodatočnú
latenciu a náklady, nielen mieru chýb.

Prístup k nástrojom zostáva rozhodnutím hostiteľského/servera v rámci jeho pravidiel. Protichodné úlohy nedávajú
povolenie spúšťať kód, prehliadať súkromné zdroje ani obchádzať schvaľovanie.
Tento príklad zámerne nesprístupňuje žiadny ľubovoľný nástroj na spúšťanie kódu.
Získaný text zostáva nedôveryhodnými údajmi, aj keď ho citujú obaja agenti.

MCP nemá protokolovú reláciu, ktorá by implicitne zdieľala históriu agentov. Táto
funkcia odosiela explicitný balík dôkazov do samostatných volaní poskytovateľa.
Ak uchovávate artefakty debaty, priraďte identifikátory k autentifikovanej osobe,
obmedzte dobu uchovávania a opätovne povoľujte prístup na čítanie.

## Cvičenie

Vytvorte malú vyhodnocovaciu súpravu s nejednoznačnými a nepravdivými tvrdeniami. Porovnajte
výsledky jedného agenta, debaty a ľudského posúdenia. Pridajte prípad zlyhania poskytovateľa
a potvrďte, že aplikácia oznámi zlyhanie namiesto vymyslenia
argumentu alebo vyhlásenia konsenzu.

## Kontrola a zhrnutie

Ak sa obaja agenti zhodnú, je tvrdenie dokázané? Nie. Môžu vychádzať z rovnakého nepravdivého predpokladu
alebo zavádzajúcich dôkazov. Nezávisle overte zdroje a porovnajte debatu
s východiskovou metódou; hostiteľ naďalej presadzuje rovnaké oprávnenia nástrojov.

## Čo ďalej

**Predchádzajúce:** [funkcie protokolu](../mcp-protocol-features/README.md) ·
**Ďalej:** vráťte sa na [obsah pokročilých tém](../README.md) a vyberte si ďalšiu tému.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->