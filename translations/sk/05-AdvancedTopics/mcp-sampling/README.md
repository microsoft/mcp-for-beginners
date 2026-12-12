# Priame volanie modelu

Táto lekcia vychádza zo špecifikácie [špecifikácia MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, a
`azure-identity` **1.27.1**, pripnuté v súbore [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fáza 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez prípravy, sťahovania
a zriaďovania cloudových zdrojov. Dokončite [Modul 09](../../09-CaseStudy/README.md)
a pripravte [lokálne testovacie prostredie](../README.md#run-and-validate).
Poskytovateľ modelu zabezpečuje službu, ktorá generuje odpovede modelu.
Responses API je rozhranie poskytovateľa, ktoré sa tu používa na vyžiadanie generovania.

## Ciele vzdelávania

- Vybrať parametre generovania na extrakciu, vysvetľovanie a brainstorming.
- Obmedziť veľkosť vstupu, výstupu, latenciu a náklady.
- Integrovať sa priamo s poskytovateľom namiesto zastaraného MCP Sampling.
- Rozlišovať medzi cieľmi reprodukovateľnosti a zárukami, ktoré služba modelu neposkytuje.
- Udržiavať schvaľovanie človekom a prihlasovacie údaje poskytovateľa mimo nedôveryhodného vstupu modelu.

## Architektúra

Server [generovania](../../../../05-AdvancedTopics/samples/generation_server.py) sprístupňuje `generate`
nástroj prostredníctvom oficiálneho MCP SDK. Volá nakonfigurované nasadenie modelu Microsoft Foundry
prostredníctvom rozhrania Responses API kompatibilného s OpenAI. Prenosy MCP
zabezpečujú prenos požiadavky na nástroj a výsledku; nevyberajú ani nespúšťajú model.

| Úloha | Úroveň uvažovania | Maximálny počet výstupných tokenov |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Ide o prednastavené hodnoty aplikácie, nie o polia MCP ani o univerzálne podporované parametre
modelu. Táto ukážka používa úroveň uvažovania GPT-5 prostredníctvom Responses API;
vyberte nasadenie, ktoré podporuje oboje. Vyššia úroveň môže zvýšiť latenciu a
spotrebu tokenov na uvažovanie. Tento `max_output_tokens` limit zahŕňa tokeny na uvažovanie aj
viditeľný výstup, takže odpoveď môže byť neúplná, ak je limit príliš nízky.
Nepodporované parametre musia vyvolať zreteľnú chybu; potichu neopakujte požiadavku s iným
modelom ani neodstraňujte obmedzenia.

Úroveň uvažovania určuje, koľko model uvažuje; nejde o ovládací prvok náhodnosti a
ani **nezaručuje deterministický výstup**. Zmeny verzie poskytovateľa,
infraštruktúry a nedeterministické operácie môžu zmeniť odpovede.
Ak je to možné, pripnite verziu nasadenia, zaznamenávajte vstupy vyhodnotení a identifikátory
poskytovateľa a porovnávajte metriky kvality namiesto sľubovania reprodukcie
výstupu bajt po bajte.

## Spustenie s vaším nasadením

Volanie nakonfigurovaného modelu môže byť spoplatnené; použite autorizované nasadenie
a dodržte rozpočet.

V `05-AdvancedTopics`, nainštalujte pripnuté závislosti, prihláste sa pomocou
`az login`a nastavte koncový bod a **skutočný názov vášho nasadenia**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Koncový bod musí používať HTTPS a končiť na `/openai/v1/`. `DefaultAzureCredential`
získa token pre službu Foundry; do argumentu nástroja sa nevkladá žiadny kľúč API ani prístupový token používateľa
Udeľte iba požadovanú rolu na vyvolávanie modelu.
Spustite tento proces stdio z hostiteľa MCP alebo nakonfigurujte hostiteľa tak, aby ho spúšťal.
Neposielajte voľne formulované výzvy obsahujúce prihlasovacie údaje ani osobné údaje.

Server overuje dĺžku vstupu a výčet úloh, odovzdáva explicitné
nasadenie a ohraničenú prednastavenú hodnotu a odmieta neúplné alebo prázdne odpovede
poskytovateľa. Chyby poskytovateľa sa prejavia ako zlyhania nástroja MCP, nie ako vymyslená
odpoveď. Pred pridaním automatických opakovaní pri
platenej operácii skontrolujte pravidlá chýb a opakovania.

## Testovanie bez prístupu ku cloudu

```powershell
python -m pytest tests\test_providers.py -q
```

Testy vkladajú falošného poskytovateľa a overujú skutočné parametre požiadavky SDK,
spracovanie neúplných odpovedí a šírenie chýb. Netestujú živé generovanie vo
Foundry, ktoré vyžaduje nakonfigurované nasadenie a prihlasovacie údaje.
Testy s náhradným poskytovateľom nepotvrdzujú regionálnu dostupnosť, podporu modelu ani
autorizáciu v živom prostredí.

## Kontrola človekom

Nastavenia generovania neznamenajú súhlas a volanie modelu nie je bezplatné. Oddeľujte tri
záležitosti:

| Záležitosť | Kde sa preberá |
| --- | --- |
| **Náklady**: obmedzte počet tokenov, latenciu, súbežnosť a výdavky u poskytovateľa | [Škálovanie: limity nákladov poskytovateľa](../mcp-scaling/README.md) a vyššie uvedené prednastavené hodnoty |
| **Súhlas**: schváliť predtým, než nástroj odošle správy, minie peniaze alebo upraví údaje | [Bezpečnostná prax: posúdenie požiadavky nástroja](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Chýbajúci vstup**: server potrebuje od používateľa necitlivú hodnotu | [Požiadavky s viacerými kolami 3.18](../../03-GettingStarted/18-multi-round-trip/README.md) |

Použite 3.18 iba na získanie chýbajúceho vstupu. Server vráti
`resultType: "input_required"` so žiadosťou o vyžiadanie vstupu a klient
zopakuje pôvodné volanie s odpoveďou používateľa. Táto odpoveď je vstup, nie
schválenie na minutie peňazí, a nejde o MCP Sampling: v tejto lekcii sa volá priamo
poskytovateľ modelu.
Na prevádzkové protokoly používajte stderr alebo OpenTelemetry; ak spravujete protokolové
záznamy, rešpektujte nastavenie volajúceho pre každú požiadavku
`io.modelcontextprotocol/logLevel` a bez neho nevytvárajte žiadny protokolový záznam.

## Cvičenie

Pridajte otestovanú prednastavenú hodnotu na sumarizáciu s menším limitom výstupu. Vyhodnoťte ju
na rovnakých vstupoch ako `explain`, zmerajte latenciu a kvalitu odpovedí a
zaznamenajte verziu nasadenia. Vysvetlite, prečo zmena úrovne uvažovania nie je
zárukou správnosti ani deterministickosti.

## Poznámka k staršiemu rozhraniu

MCP Sampling je zastarané vo verzii `2026-07-28`; nové implementácie by mali volať
priamo rozhrania API poskytovateľa. Pri údržbe kompatibility používajte pri požiadavkách na sampling
MRTR namiesto nevyžiadaných `sampling/createMessage` volaní. Do ukážky nepridávajte
možnosť sampling.

## Kontrola a zhrnutie

Zaručuje nastavenie úrovne uvažovania na `none` rovnakú odpoveď pri každom volaní?
Nie. Nasadenie a poskytovateľ môžu stále vytvárať rôzne odpovede. MCP prenáša
požiadavku na nástroj; generovanie vykonáva nakonfigurovaný poskytovateľ, ktorý musí vynucovať
vlastné pravidlá prístupu a kontroly nákladov.

## Referencie

- [Zastarané funkcie](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Koncový bod Foundry kompatibilný s OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Čo ďalej

**Predchádzajúce:** [smerovanie](../mcp-routing/README.md) ·
**Nasledujúce:** [škálovanie](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->