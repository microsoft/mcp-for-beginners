# Priame volanie modelu

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, a
`azure-identity` **1.27.1**, uzamknuté v súbore [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fáza 5 · Pokročilá úroveň · Odhadovaný čas 60–120 minút**, bez času na nastavenie, sťahovanie
a zriaďovanie cloudových služieb. Dokončite [modul 09](../../09-CaseStudy/README.md)
a pripravte [lokálne testovacie prostredie](../README.md#run-and-validate).
Poskytovateľ modelu poskytuje službu, ktorá generuje odpovede modelu.
Rozhranie Responses API slúži na vyžiadanie generovania od poskytovateľa.

## Ciele vzdelávania

- Vyberte parametre generovania pre extrakciu, vysvetľovanie a brainstorming.
- Obmedzte veľkosť vstupu, veľkosť výstupu, latenciu a náklady.
- Integrujte sa priamo s poskytovateľom namiesto zastaraného MCP Sampling.
- Odlišujte ciele reprodukovateľnosti od záruk, ktoré služba modelu neposkytuje.
- Schválenie človekom a prihlasovacie údaje poskytovateľa ponechajte mimo nedôveryhodného vstupu modelu.

## Architektúra

Server [generovania](../../../../05-AdvancedTopics/samples/generation_server.py) sprístupňuje `generate`
nástroj prostredníctvom oficiálneho SDK MCP. Volá nakonfigurované nasadenie modelu Microsoft Foundry
cez rozhranie Responses API kompatibilné s OpenAI. Prenosy MCP
prenášajú požiadavku na nástroj a výsledok; nevyberajú ani nespúšťajú model.

| Úloha | Úroveň uvažovania | Maximálny počet výstupných tokenov |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Ide o prednastavené hodnoty aplikácie, nie o polia MCP ani univerzálne podporované
parametre. Táto ukážka používa úroveň uvažovania GPT-5 cez rozhranie Responses API;
vyberte nasadenie, ktoré podporuje oboje. Vyššia úroveň môže zvýšiť latenciu a
počet tokenov na uvažovanie. Tento `max_output_tokens` limit zahŕňa uvažovanie aj
viditeľný výstup, takže odpoveď môže byť neúplná, ak je rozpočet príliš nízky.
Nepodporované parametre musia viesť k viditeľnej chybe; potichu neopakujte požiadavku voči inému
modelu ani neodstraňujte obmedzenia.

Úroveň uvažovania určuje, koľko model uvažuje; nejde o ovládanie náhodnosti
a **nezaručuje deterministický výstup**. Zmeny verzie poskytovateľa
infraštruktúra a nedeterministické operácie môžu zmeniť odpovede.
Ak je to podporované, pripnite verziu nasadenia, zaznamenávajte vstupy hodnotenia a identifikátory
poskytovateľa a porovnávajte metriky kvality namiesto sľubovania reprodukcie
na úrovni jednotlivých bajtov.

## Spustenie s vaším nasadením

Volanie nakonfigurovaného modelu môže byť spoplatnené; použite autorizované nasadenie
a dodržte rozpočet.

V `05-AdvancedTopics`, nainštalujte uzamknuté závislosti, prihláste sa pomocou
`az login`a nastavte koncový bod a **skutočný názov svojho nasadenia**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Koncový bod musí používať HTTPS a končiť na `/openai/v1/`. `DefaultAzureCredential`
získa token pre službu Foundry; do argumentu nástroja sa nevkladá žiadny kľúč API ani prístupový token používateľa.
Udeľte iba rolu potrebnú na vyvolanie modelu.
Spustite tento proces cez stdio z hostiteľa MCP alebo nakonfigurujte hostiteľa, aby ho spúšťal.
Neposielajte voľne formulované výzvy obsahujúce prihlasovacie údaje ani osobné údaje.

Server overuje dĺžku vstupu a výčet úloh, odovzdáva explicitné
nasadenie a obmedzenú prednastavenú hodnotu a odmieta neúplné alebo prázdne odpovede
poskytovateľa. Chyby poskytovateľa sa prejavia ako zlyhania nástroja MCP, nie ako vymyslená
odpoveď. Pred pridaním automatického opakovania
plateného úkonu si skontrolujte pravidlá pre chyby a opakovanie.

## Testovanie bez prístupu ku cloudu

```powershell
python -m pytest tests\test_providers.py -q
```

Testy vkladajú fiktívneho poskytovateľa a overujú skutočné parametre požiadavky SDK,
spracovanie neúplných odpovedí a šírenie chýb. Netestujú živé
generovanie vo Foundry, ktoré vyžaduje nakonfigurované nasadenie a prihlasovacie údaje.
Testy s fiktívnym poskytovateľom nepotvrdzujú dostupnosť v regióne, podporu modelu ani
autorizáciu v živom prostredí.

## Kontrola človekom

Nastavenia generovania neznamenajú súhlas a volanie modelu nie je zadarmo. Oddeľte tri
aspekty:

| Aspekt | Kde sa preberá |
| --- | --- |
| **Náklady**: obmedzte počet tokenov, latenciu, súbežnosť a výdavky u poskytovateľa | [Škálovanie: limity nákladov poskytovateľa](../mcp-scaling/README.md) a vyššie uvedené prednastavené hodnoty |
| **Súhlas**: schváľte predtým, než nástroj odošle správy, minie peniaze alebo upraví údaje | [Bezpečnostné postupy: posúdenie požiadavky nástroja](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Chýbajúci vstup**: server potrebuje od používateľa necitlivú hodnotu | [3.18 požiadavky s viacerými výmenami](../../03-GettingStarted/18-multi-round-trip/README.md) |

Použite 3.18 iba na získanie chýbajúceho vstupu. Server vráti
`resultType: "input_required"` spolu s požiadavkou na vyžiadanie vstupu a klient
zopakuje pôvodné volanie s odpoveďou používateľa. Táto odpoveď je vstup, nie
schválenie minutia peňazí, a nejde o MCP Sampling: táto lekcia volá priamo
poskytovateľa modelu.
Na prevádzkové záznamy používajte stderr alebo OpenTelemetry; ak spravujete protokolové
záznamy, rešpektujte nastavenie volajúceho pre jednotlivé požiadavky
`io.modelcontextprotocol/logLevel` a bez neho nevytvárajte žiadny protokolový záznam.

## Cvičenie

Pridajte otestovanú prednastavenú konfiguráciu na sumarizáciu s menším rozpočtom výstupu. Vyhodnoťte ju
na rovnakých vstupoch ako `explain`, zmerajte latenciu a kvalitu odpovedí a
zaznamenajte verziu nasadenia. Vysvetlite, prečo zmena úrovne uvažovania nezaručuje
správnosť ani deterministickosť.

## Poznámka k zastaranej funkcii

MCP Sampling je v `2026-07-28`zastarané; nové implementácie by mali volať
rozhrania API poskytovateľov priamo. Pri údržbe kompatibility používajte pre požiadavky na sampling
MRTR namiesto nevyžiadaných `sampling/createMessage` volaní. Do ukážky nepridávajte
funkciu sampling.

## Kontrola a zhrnutie

Zaručuje nastavenie úrovne uvažovania na `none` rovnakú odpoveď pri každom volaní?
Nie. Nasadenie a poskytovateľ môžu stále vytvárať rôzne odpovede. MCP prenáša
požiadavku na nástroj; nakonfigurovaný poskytovateľ vykonáva generovanie a musí vynucovať
vlastné prístupové a nákladové obmedzenia.

## Referencie

- [Zastarané funkcie](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Koncový bod Foundry kompatibilný s OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Čo ďalej

**Predchádzajúce:** [smerovanie](../mcp-routing/README.md) ·
**Ďalšie:** [škálovanie](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->