# Adverzárne uvažovanie viacerých agentov s MCP

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Python **3.13.17**, `mcp` **2.3.0**, a `openai` **3.44.0**, pričom ich verzie sú pripnuté v
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. etapa · Pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez nastavenia, sťahovania,
a zriaďovania cloudových služieb. Dokončite [Modul 09](../../09-CaseStudy/README.md)
a pripravte [lokálne testovacie prostredie](../README.md#run-and-validate).
Adverzárne tu znamená, že agenti zámerne zvažujú protichodné argumenty;
neznamená to, že môžu obchádzať ochranné opatrenia nástrojov.
Základný prístup je porovnávací postup, napríklad zodpovedanie rovnakých otázok
pomocou jedného agenta, s ktorým porovnávate debatu.

## Ciele vzdelávania

- Priraďte nezávislým agentom protichodné roly uvažovania pri práci so spoločnými dôkazmi MCP.
- Zachovajte pôvod dôkazov a zároveň oddeľte konverzáciu každého agenta.
- Pridajte ohraničený krok rozhodcu, ktorý uvádza mieru neistoty.
- Rozlišujte zhodu v debate od správnosti a centrálne presadzujte pravidlá používania nástrojov.

## Preskúmajte príklad

Funkcia [funkcia debaty](../../../../05-AdvancedTopics/samples/debate.py) využíva aktuálnu súpravu SDK poskytovateľa a
oficiálny MCP `Client`. Získava rovnaké dôkazy dostupné iba na čítanie cez
`route_query`, a potom ich odošle do dvoch nezávislých volaní Responses:

| Rola | Pokyn |
| --- | --- |
| Za | Obhajujte tvrdenie a citujte zdroj aj mieru neistoty |
| Proti | Argumentujte proti tvrdeniu s použitím rovnakých dôkazov |
| Rozhodca | Porovnajte oba argumenty s dôkazmi; zhoda nie je dôkazom |

`asyncio.TaskGroup` ohraničuje dve paralelné argumentačné úlohy a pri zlyhaní jednej ruší
súrodeneckú úlohu. Tretie, samostatné volanie poskytovateľa posudzuje výsledky.
Každý argument má limit výstupu 400 tokenov; rozhodca má limit 500 tokenov.
Nedochádza k rekurzívnemu spúšťaniu agentov ani k neohraničenej debate.

Dôkazy pochádzajú z explicitnej syntetickej testovacej zostavy v
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)Nie je prezentovaná ako
aktuálne počasie ani ako náhrada po zlyhaní poskytovateľa. Pri živom výskumnom
cvičení ju zámerne nahraďte
[testovaným vyhľadávacím serverom](../web-search-mcp/README.md), pričom zachovajte URL a dátumy.

## Spustenie a testovanie

V `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

Test volá `debate` so skutočným moderným klientom MCP a simulovaným
poskytovateľom. Overuje spoločné dôkazy, protichodné roly, samostatné volania,
vstup rozhodcu, limity výstupu a spracovanie zlyhaní. Most Foundry
[most Foundry](../mcp-foundry-agent-integration/README.md) poskytuje
vzor nasadenia a prihlasovacích údajov pre živú hostiteľskú aplikáciu.

Ak chcete z hostiteľa spustiť debatu, zadajte jeho nakonfigurovaného klienta poskytovateľa,
`Client(..., mode="2026-07-28")`, názov nasadenia a ohraničené tvrdenie.
Uchovávajte prihlasovacie údaje poskytovateľa mimo promptov a argumentov nástrojov.
Lokálne testy neoverujú živé debaty modelov ani nepotvrdzujú zlepšenie
kvality alebo správanie fakturácie cloudu. Ich vyhodnotenie si vyžaduje prihlasovacie údaje
a súbor hodnotiacich údajov.

## Obmedzenia a bezpečnosť

Dvaja agenti môžu zdieľať rovnaký nepravdivý predpoklad. Rozhodca môže uprednostniť plynulý text
pred dôkazmi. Vyhodnoťte tento prístup v porovnaní so základným riešením s jedným agentom pomocou
otázok so známymi odpoveďami, kontroly citácií a ľudskej kontroly. Merajte aj dodatočnú
latenciu a náklady, ako aj mieru chýb.

Prístup k nástrojom zostáva rozhodnutím serverovej/politiky hostiteľa. Protichodné roly neudeľujú
oprávnenie spúšťať kód, prehliadať súkromné zdroje ani obchádzať schvaľovanie.
Tento príklad zámerne nesprístupňuje žiadny nástroj na ľubovoľné spúšťanie kódu.
Získaný text zostáva nedôveryhodnými údajmi, aj keď ho citujú obaja agenti.

MCP nemá protokolovú reláciu, ktorá by implicitne zdieľala históriu agentov. Táto
funkcia odosiela explicitný balík dôkazov do samostatných volaní poskytovateľa.
Ak ukladáte artefakty debaty, viažte identifikátory na overenú identitu používateľa,
obmedzte dobu uchovávania a opätovne autorizujte čítanie.

## Cvičenie

Vytvorte malú evaluačnú množinu s nejednoznačnými a nepravdivými tvrdeniami. Porovnajte
výsledky jedného agenta, debaty a ľudskej kontroly. Pridajte prípad zlyhania poskytovateľa
a potvrďte, že aplikácia nahlási zlyhanie namiesto toho, aby vytvorila
argument alebo vyhlásila zhodu.

## Kontrola a zhrnutie

Ak sa obaja agenti zhodnú, je tvrdenie dokázané? Nie. Môžu zdieľať nepravdivý predpoklad
alebo zavádzajúce dôkazy. Nezávisle overte zdroje a porovnajte debatu
so základným riešením; hostiteľ naďalej presadzuje rovnaké oprávnenia nástrojov.

## Čo ďalej

**Predchádzajúce:** [funkcie protokolu](../mcp-protocol-features/README.md) ·
**Nasledujúce:** vráťte sa na [register pokročilých tém](../README.md) a vyberte si inú tému.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->