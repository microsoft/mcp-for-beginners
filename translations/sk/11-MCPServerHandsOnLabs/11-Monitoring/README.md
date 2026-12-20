# Monitorovanie a pozorovateľnosť

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
Začnite telemetriou, ktorú už vytvára
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) a [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Vyhraďte si 45–90 minút bez započítania nastavenia a zriaďovania. Dokončite
[testovanie](../08-Testing/README.md); voliteľné cloudové cvičenie tiež vyžaduje
schválený prostriedok Azure Monitor a samostatne nakonfigurovaný exportér.

## Ciele vzdelávania

- Naplánovať integráciu Application Insights.
- Navrhnúť štruktúrované logy s ohľadom na ochranu súkromia.
- Zhromažďovať zmysluplné metriky výkonu.
- Nakonfigurovať použiteľné upozornenia.
- Vytvoriť prevádzkové informačné panely.
- Zostaviť príručky na riešenie incidentov.

## Pozorovanie implementovaného lokálneho postupu

Obal operácie nástroja meria uplynulý čas pomocou monotónnych hodín a
zaznamenáva stabilný názov nástroja a trvanie na stderr. Očakávané zlyhania zaznamenávajú typ zlyhania
typu; databázové/adaptéry poskytovateľa odstraňujú súkromné podrobnosti odpovede z
chyby zobrazenej nástroju. Proces nikdy nevypisuje diagnostiku do
kanála stdout protokolu MCP.

`tool_finished` znamená, že operácia sa skončila, **nie** že bola úspešná. Korelujte
s `tool_failed` výsledkom nástroja; počet dokončených udalostí nepoužívajte
ako metriku úspešnosti. Produkčný exportér by mal zaznamenávať explicitný, obmedzený
štítok výsledku a koreláciu požiadavky v rámci jednej udalosti/spanu.

Nástroj na vytváranie reportov zapisuje aj počet riadkov bez citlivých údajov (`sales_summary row_count=N`)
na stderr prostredníctvom toho istého prevádzkového loggera. Neposiela protokolové logovacie
upozornenia, pretože možnosť protokolového logovania MCP je od 2026-07-28 zastaraná.
Požiadavka, ktorá obsahuje `io.modelcontextprotocol/logLevel` kľúč metadát
stále nedostane žiadne upozornenia a nič nemení prevádzkové logovanie ani nezavádza
trvalý stav logovania.

Spustite test prenosu a pozorujte toto správanie. Zachytáva stderr servera
a overuje, že stdout obsahuje iba JSON-RPC:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Ide o prevádzkové signály, nie o trvalé úložisko udalostí vhodné na audit ani o
nezávislý dôkaz autorizácie. Do telemetrie nikdy nezahŕňajte hodnoty SQL, nespracované výzvy,
vektory, tokeny, DSN, údaje zákazníkov ani citlivé výsledky nástrojov.

## Pridajte Application Insights ako samostatné cvičenie

Jeden **exportér** odosiela telemetriu z aplikácie do služby na pozorovateľnosť.
Application Insights je služba Azure používaná v tomto voliteľnom cvičení.
Jeden **histogram** zoskupuje merania do rozsahov, čím pomáha zobraziť ich rozloženie.

V schválenom prostredí Azure postupujte podľa aktuálnych pokynov
[pre OpenTelemetry v Azure Monitor pre Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Vyberte kompatibilnú distribúciu Azure Monitor a pripnite jej verziu v samostatnej, schválenej
zmene závislostí a nakonfigurujte ju raz pri spustení procesu. Táto lokálna aplikácia
neinštaluje cloudový exportér ani nepredstiera, že odoslala telemetriu.

1. Určte schválený prostriedok Application Insights a zásady uchovávania/a prístupu.
   Konfiguráciu exportéra zadajte prostredníctvom chránených nastavení procesu.
1. Instrumentujte vstup/a výstup z nástroja, získanie spojenia z fondu, vykonávanie SQL a volania poskytovateľa
   pomocou nadradených/a podradených spanov. Nezaznamenávajte príkazy databázy ani telá požiadaviek
   obsahujúce citlivé hodnoty.
1. Priraďte lokálne udalosti výsledku/a trvania k počítadlám a histogramom s obmedzenými
   označeniami nástroja/a stavu. ID úložísk/zákazníkov/a produktov neuvádzajte v označeniach metrík.
1. Overte šírenie kontextu pri súbežných požiadavkách a rušení; žiadny kontext používateľa
   ani nájomníka nesmie zostať priradený k opätovne použitej úlohe pripojenia/z fondu.
1. Vytvorte syntetický prípad úspechu, zamietnutého úložiska, časového limitu a zlyhania poskytovateľa.
   Overte prijatie, odstránenie citlivých údajov, vzorkovanie a správanie pri/vypĺšťaní a ukončení.

Toto cvičenie vyžaduje, aby ste nainštalovali a nakonfigurovali exportér a overili,
že Application Insights prijíma udalosti. Riaďte sa aktuálnymi rozhraniami nainštalovaného
exportéra SDK/namiesto kopírovania špekulatívnej instrumentácie.

## Vyberte metriky, ktoré odpovedajú na prevádzkové otázky

| Otázka | Signál | Čo overiť pred upozornením |
| --- | --- | --- |
| Dostávajú používatelia reporty? | Počet volaní podľa nástroja/výsledok a pomer chýb | Minimálny počet požiadaviek a chýbajúca telemetria |
| Je databáza preťažená? | Čakanie na spojenie z fondu a trvanie príkazu | Počet replík, maximálna veľkosť fondu a limit databázových spojení |
| Spomaľuje sa vyhľadávanie? | Latencia poskytovateľa/Odpovede 429 a trvanie dopytu | Kvóta, veľkosť vektorového korpusu a plán indexu |
| Testuje niekto hranicu? | Udalosti zamietnutého úložiska/tokenu/a pôvodu | Korelácia a falošne pozitívne výsledky bez odhalenia tajných údajov |
| Zhoršilo vydanie výkon? | Porovnanie latencie/a chýb podľa revízie | Podobné zloženie požiadaviek, časové okno a veľkosť vzorky |

Informačný panel by mal zobrazovať objem požiadaviek, chyby, percentily latencie, čakanie
na spojenie s databázou, obmedzovanie požiadaviek poskytovateľom a revíziu nasadenia. Rozlišujte nulovú aktivitu
od chýbajúcej telemetrie. Používajte namerané základné hodnoty a ciele úrovne služieb,
nie vymyslené percentuálne/prahové hodnoty latencie skopírované z ukážky.

## Vytvorte použiteľnú príručku

Pri každom upozornení zaznamenajte dotknutú službu, závažnosť, vlastníka, dopyt na triedenie,
bezpečné zmiernenie, spôsob eskalácie a overenie obnovenia.

Pri zvýšenom počte chýb nástrojov porovnajte výsledky nástrojov so zlyhaniami fondu/a poskytovateľa.
Pri pomalých odpovediach oddeľte získanie spojenia z fondu, čas databázy, čas tvorby embeddingov
a čas hostiteľskej/brány. Pri obavách o izoláciu obmedzte prístup schváleným postupom
a uchovajte dôkazy zbavené citlivých údajov; nikdy nevypínajte RLS s cieľom obnoviť
dostupnosť.

Zlyhanie exportéra sa nesmie potichu javiť ako zdravá nečinnosť. Monitorujte
export/a zlyhania vypĺňania nezávisle a definujte obmedzenú zásadu vyrovnávacej pamäte a/zahadzovania.
Prístupové údaje na audit a monitorovanie musia mať minimálne potrebné oprávnenia a obmedzené obdobie uchovávania.

## Cvičenie

Zachyťte lokálny úspešný report, zamietnuté úložisko a zlyhanie závislosti
bez zaznamenávania súkromných argumentov. Na základe týchto polí udalostí pripravte návrh informačného panela a pravidla upozornenia.
V cloudovom cvičení pozorujte tie isté syntetické prípady
v príslušnom prostriedku.

Overte si porozumenie: `tool_finished` zahŕňa úspešné aj neúspešné
operácie. Samo osebe nemôže slúžiť ako počítadlo úspešných operácií.

## Čo ste sa naučili

Telemetria je užitočná, keď zachováva hranice požiadaviek, súkromie a význam
výsledku. [Predchádzajúce: nasadenie](../10-Deployment/README.md) |
[Nasledujúce: osvedčené postupy](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->