# Integrácia MCP so službami podnikovej umelej inteligencie

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, a
`azure-ai-ml` **1.35.2**, pripnuté v súbore [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fáza 5 · Pokročilá úroveň · Odhadovaný čas: 60–120 minút**, bez nastavenia, sťahovania
a zriaďovania cloudových zdrojov. Dokončite [modul 09](../../09-CaseStudy/README.md)
až potom sa vráťte k tejto lekcii. Pri nastavovaní lokálneho testovacieho prostredia postupujte podľa pokynov v
[nastavení modulu](../README.md#run-and-validate).
Riadenie prístupu na základe rolí (RBAC) udeľuje oprávnenia prostredníctvom priradených rolí.
Microsoft Foundry poskytuje služby na vytváranie aplikácií umelej inteligencie. Azure
Machine Learning (Azure ML) poskytuje služby na správu úloh a modelov strojového učenia.

## Ciele vzdelávania

- Vyvolať nakonfigurovaný model Azure OpenAI/Foundry z nástroja MCP.
- Pripojiť agenta Microsoft Foundry k nástrojom prostredníctvom oficiálneho klienta MCP.
- Odoslať operátorom nakonfigurovanú pipeline Azure ML a sprístupniť metadáta modelu.
- Ponechať cloudové poverenia a výber zdrojov mimo vstupu ovládaného modelom.

## Výber príkladu

Tieto zdrojové súbory používajú aktuálne súpravy SDK. Ich testy používajú simulovaných poskytovateľov a
oficiálnych klientov MCP:

| Integrácia | Zdrojový súbor | Hranica |
| --- | --- | --- |
| Priame generovanie modelom | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Nástroj MCP vyvoláva nakonfigurované nasadenie Responses API |
| Orchestrácia agenta Foundry | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Hostiteľ mapuje schválené volania funkcií na moderné MCP |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Lokálny server sprístupňuje skontrolovanú úlohu a presnú verziu registrovaného modelu |

MCP prenáša požiadavky, schémy a výsledky. Inferencia modelu, stav konverzácie agenta
a výpočtové prostriedky ML zostávajú službami mimo protokolu.
Samotné vyhľadávanie ani anotácia nástroja neudeľujú oprávnenie na ich použitie.

## Priame nastavenie modelu a agenta

Postupujte podľa pokynov na [generovanie prostredníctvom priameho poskytovateľa](../mcp-sampling/README.md) pre
koncový bod kompatibilný s OpenAI a podľa pokynov na [integráciu Foundry](../mcp-foundry-agent-integration/README.md)
pre koncový bod projektu. Použite skutočný názov nasadenia z vášho prostriedku,
nie názov modelu skopírovaný z návodu. Typy koncových bodov nie sú vzájomne zameniteľné.

`DefaultAzureCredential` používa vašu autorizovanú vývojársku identitu alebo
spravovanú identitu nasadenia. Každej službe udeľte iba potrebné roly.
Token bearer služby modelu nie je prístupový token MCP; nepreposielajte ho
ďalšiemu prostriedku.

## Konfigurácia Azure ML

Príklad ML neprijíma v argumentoch nástroja ľubovoľné predplatné, model, cestu k súboru
ani spustiteľnú úlohu. Operátor nastaví:

| Premenná | Hodnota |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Predplatné obsahujúce pracovný priestor |
| `AZURE_RESOURCE_GROUP` | Skupina prostriedkov pracovného priestoru |
| `AZURE_ML_WORKSPACE` | Existujúci pracovný priestor |
| `AZURE_ML_JOB_FILE` | Absolútna cesta ku skontrolovanej úlohe/YAML pipeline |
| `AZURE_ML_MODEL_NAME` | Názov existujúceho registrovaného modelu |
| `AZURE_ML_MODEL_VERSION` | Presná verzia registrovaného modelu |

Z `05-AdvancedTopics`, s nainštalovanými pripnutými závislosťami a
autorizovanou identitou:

```powershell
python samples\ml_server.py
```

Nakonfigurujte hostiteľa MCP tak, aby spúšťal tento príkaz stdio. `model_metadata` číta
identitu a verziu nakonfigurovaného modelu. `submit_pipeline` volá
`MLClient.jobs.create_or_update` s úlohou načítanou pomocou `load_job`; nástroj
vráti názov, ID a stav odoslanej úlohy, nie tvrdenie, že je dokončená.
Skontrolovaný YAML musí odkazovať na autorizované výpočtové prostriedky, prostredia a vstupy.

**Odoslanie pipeline je vedľajší účinok a môže byť spoplatnené.** Pred vykonaním vyžadujte schválenie hostiteľa
a Azure RBAC. Deštruktívne/neidempotentné
anotácie sú len upozornenia, nie mechanizmus vynucovania. Tento lokálny
proces nesprístupňujte ako neautentifikovanú vzdialenú službu ani automaticky
neopakujte odoslanie, pri ktorom nie je istý jeho výsledok. Nasadenie nového online koncového bodu modelu je zámerne
úlohou operátora, nie vedľajším účinkom skrytým vo vyhľadávaní modelov.

## Overenie a praktické cvičenie

```powershell
python -m pytest tests\test_providers.py -q
```

Testy používajú aktuálne typy modelov súprav SDK a simulácie platených/cloudových operácií.
Netestujú živé generovanie vo Foundry, vytváranie agentov, odosielanie úloh Azure ML,
prístup k modelom ani nasadenie. Testujte ich s povereniami a
zriadenými prostriedkami; simulované správanie nedokazuje, že máte oprávnenia v živom prostredí ani že je model
dostupný.

Vyberte jednu integráciu a znázornite hranice identity, súhlasu, uchovávania údajov a
nákladov. Pred živým cvičením otestujte zlyhanie poskytovateľa a zamietnutú operáciu.
Uchovajte vrátené ID úloh, aby ich operátor mohol skontrolovať alebo
zrušiť bez opätovného odoslania.

## Kontrola a zhrnutie

Ak `submit_pipeline` vráti ID úlohy, je už tréning dokončený? Nie. Toto ID
potvrdzuje odoslanie, nie dokončenie; stav úlohy skontrolujte samostatne. Hostiteľ
musí schváliť vedľajší účinok a cloudové poverenia zostávajú oddelené od
autorizácie MCP.

## Zdroje

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Volanie funkcií vo Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Podpora súpravy SDK Azure OpenAI](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Čo ďalej

**Predchádzajúce:** [Prípadová štúdia modulu 09](../../09-CaseStudy/README.md) ·
**Nasledujúce:** [multimodálny obsah](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->