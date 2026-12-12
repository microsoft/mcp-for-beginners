# Monitorovanie a observabilita

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
Začnite telemetriou, ktorú už generujú
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) a [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Vyhraďte si 45–90 minút bez času na nastavenie a zriaďovanie. Dokončite
[testovanie](../08-Testing/README.md); voliteľné cloudové cvičenie tiež vyžaduje
schválený zdroj Azure Monitor a samostatne nakonfigurovaný exportér.

## Ciele vzdelávania

- Naplánovať integráciu s Application Insights.
- Navrhnúť štruktúrované záznamy s ohľadom na ochranu súkromia.
- Zhromažďovať užitočné metriky výkonu.
- Nakonfigurovať upozornenia, na základe ktorých možno konať.
- Vytvoriť prevádzkové informačné panely.
- Pripraviť príručky na riešenie incidentov.

## Pozorovanie implementovanej lokálnej cesty

Obal operácie nástroja meria uplynutý čas pomocou monotónnych hodín a
zaznamenáva stabilný názov nástroja spolu s trvaním do stderr. Očakávané zlyhania zaznamenávajú typ
typu; adaptéry/databázového poskytovateľa redigujú súkromné podrobnosti odpovede z
chyby zobrazovanej nástroju. Proces nikdy nevypisuje diagnostiku do MCP stdout
kanála.

`tool_finished` znamená, že sa operácia skončila, **nie** že bola úspešná. Korelujte
s `tool_failed` a výsledkom nástroja; nepoužívajte počet dokončených udalostí
ako metriku úspešnosti. Produkčný exportér by mal zaznamenávať explicitný, ohraničený štítok
výsledku a koreláciu požiadavky v jednej udalosti/rozsahu.

Nástroj na vytváranie zostáv tiež zapisuje počet riadkov po sanitizácii (`sales_summary row_count=N`)
do stderr prostredníctvom toho istého operátorského zapisovača. Neposiela protokolové oznámenia
pretože funkcia zapisovania do protokolu MCP je v 2026-07-28 zastaraná.
Požiadavka, ktorá poskytuje `io.modelcontextprotocol/logLevel` kľúč metadát
stále nedostane žiadne takéto oznámenia a nič nemení v operátorskom zapisovaní ani nezakladá
trvalý stav zapisovania do protokolu.

Spustite test prenosu, aby ste pozorovali toto správanie. Zachytáva stderr servera
a overuje, že stdout obsahuje iba JSON-RPC:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Ide o prevádzkové signály, nie o trvalé úložisko udalostí vhodné na audit ani o
nezávislý dôkaz autorizácie. Do telemetrie nikdy nezahŕňajte hodnoty SQL, nespracované výzvy,
vektory, tokeny, DSN, údaje zákazníkov ani citlivé výsledky nástrojov.

## Pridajte Application Insights ako explicitné cvičenie

Exportér **odosiela** telemetriu z aplikácie do služby observability.
Application Insights je služba Azure používaná v tomto voliteľnom cvičení.
Histogram **zoskupuje** merania do intervalov, čím pomáha znázorniť ich rozloženie.

V schválenom prostredí Azure postupujte podľa aktuálnych pokynov
[pre Azure Monitor OpenTelemetry pre Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
V samostatnej, preverenej zmene závislostí vyberte a pripnite kompatibilnú distribúciu Azure Monitor
a potom ju nakonfigurujte pri spustení procesu. Táto lokálna aplikácia
nenainštaluje cloudový exportér ani nepredstiera, že odoslala telemetriu.

1. Určte schválený zdroj Application Insights a zásady uchovávania/a prístupu
   údajov. Konfiguráciu exportéra zadajte prostredníctvom chránených nastavení procesu.
1. Instrumentujte vstup do nástroja/a jeho ukončenie, získanie spojenia z fondu, vykonanie SQL a volania
   poskytovateľa pomocou nadradených a/podradených rozsahov. Nezaznamenávajte príkazy databázy ani telá požiadaviek
   obsahujúce citlivé hodnoty.
1. Namapujte udalosti miestnych výsledkov/a trvaní na počítadlá a histogramy s ohraničenými štítkami
   nástroja/a stavu. V štítkoch metrík vynechajte identifikátory/obchodov,/zákazníkov a produktov.
1. Overte šírenie kontextu pri súbežných požiadavkách a zrušení; žiadny používateľský
   ani nájomnícky kontext nesmie zostať priradený k opätovne použitému spojeniu alebo/úlohe.
1. Vygenerujte syntetický úspech, zamietnuté úložisko, časový limit a zlyhanie poskytovateľa.
   Overte prijatie, redigovanie, vzorkovanie a správanie pri vyprázdňovaní/pri vypínaní.

Toto cvičenie vyžaduje nainštalovanie a nakonfigurovanie exportéra a potvrdenie,
že Application Insights prijíma udalosti. Použite nainštalované
SDK a/aktuálne rozhrania API exportéra namiesto kopírovania špekulatívnej inštrumentácie.

## Vyberte metriky, ktoré odpovedajú na prevádzkové otázky

| Otázka | Signál | Čo overiť pred upozornením |
| --- | --- | --- |
| Dostávajú používatelia zostavy? | Volania podľa nástroja/a výsledku a pomer chýb | Minimálny počet požiadaviek a chýbajúca telemetria |
| Je databáza preťažená? | Čakanie na spojenie z fondu a trvanie príkazu | Počet replík, maximálna veľkosť fondu a limit databázových spojení |
| Spomaľuje sa vyhľadávanie? | Latencia poskytovateľa/Odpovede 429 a trvanie dotazu | Kvóta, veľkosť vektorového korpusu a plán indexu |
| Dochádza k sondovaniu hranice? | Zamietnuté úložisko/tokenu/– udalosti pôvodu | Korelácia a falošne pozitívne výsledky bez odhalenia tajných údajov |
| Zhoršilo vydanie výkon? | Porovnanie latencie/a chýb podľa revízie | Podobná skladba požiadaviek, časové okno a veľkosť vzorky |

Informačný panel by mal zobrazovať objem požiadaviek, chyby, percentily latencie, čakanie
na spojenie s databázou, obmedzovanie požiadaviek poskytovateľom a revíziu nasadenia. Rozlišujte nulovú aktivitu
od chýbajúcej telemetrie. Používajte namerané východiskové hodnoty a ciele úrovne služieb,
nie vymyslené percentuálne/prahové hodnoty latencie prevzaté zo vzorového príkladu.

## Vytvorte príručku na riešenie problémov, podľa ktorej možno konať

Pri každom upozornení zaznamenajte dotknutú službu, závažnosť, zodpovednú osobu, dotaz na triedenie problémov,
bezpečné zmierňujúce opatrenie, eskalačnú cestu a overenie obnovenia.

Pri zvýšenom počte chýb nástrojov porovnajte výsledky nástrojov so zlyhaniami fondu/a poskytovateľa.
Pri pomalých odpovediach oddeľte získanie spojenia z fondu, čas databázy, čas vkladania
a čas/brány hostiteľa. V prípade obáv týkajúcich sa izolácie obmedzte prístup prostredníctvom
schváleného procesu a uchovajte sanitizované dôkazy; nikdy nevypínajte RLS s cieľom obnoviť
dostupnosť.

Zlyhanie exportéra nesmie potichu vyzerať ako zdravá nečinnosť. Nezávisle monitorujte zlyhania
exportu/a vyprázdňovania a definujte ohraničenú politiku vyrovnávacej pamäte pre/zahadzovanie.
Poverenia na audit a monitorovanie musia mať minimálne potrebné oprávnenia a obmedzenú dobu uchovávania.

## Cvičenie

Zachyťte lokálnu úspešnú zostavu, zamietnuté úložisko a zlyhanie závislosti
bez zaznamenávania súkromných argumentov. Na základe týchto polí udalostí navrhnite informačný panel a pravidlo upozornenia.
V cloudovom cvičení pozorujte rovnaké syntetické prípady
v zamýšľanom zdroji.

Overte si porozumenie: `tool_finished` zahŕňa úspešné aj neúspešné
operácie. Samo osebe nemôže slúžiť ako počítadlo úspechov.

## Čo ste sa naučili

Telemetria je užitočná, keď zachováva hranice požiadaviek, súkromie a význam
výsledku. [Predchádzajúce: nasadenie](../10-Deployment/README.md) |
[Nasledujúce: osvedčené postupy](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->