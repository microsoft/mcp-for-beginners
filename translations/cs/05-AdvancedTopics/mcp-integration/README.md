# Integrujte MCP s podnikovými službami AI

Tato lekce se zaměřuje na [Specifikace MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použijte Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, a
`azure-ai-ml` **1.35.2**, uvedenými v [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fáze 5 · Pokročilá · Odhadovaný čas 60–120 minut**, bez času na nastavení, stahování
a zřizování cloudových prostředků. Než se k této lekci vrátíte, dokončete [Modul 09](../../09-CaseStudy/README.md)
před návratem k této lekci. Pro místní testovací prostředí postupujte podle pokynů pro
[nastavení modulu](../README.md#run-and-validate).
Řízení přístupu na základě rolí (RBAC) uděluje oprávnění prostřednictvím přiřazených rolí.
Microsoft Foundry poskytuje služby pro vytváření aplikací AI. Azure
Machine Learning (Azure ML) poskytuje služby pro správu úloh ML a modelů.

## Cíle výuky

- Volat nakonfigurovaný model Azure OpenAI/Foundry z nástroje MCP.
- Propojit agenta Microsoft Foundry s nástroji prostřednictvím oficiálního klienta MCP.
- Odeslat kanál Azure ML nakonfigurovaný operátorem a zpřístupnit metadata modelu.
- Ponechat přihlašovací údaje cloudu a výběr prostředků mimo vstup ovládaný modelem.

## Výběr příkladu

Tyto zdrojové soubory používají aktuální SDK. Jejich testy používají simulované poskytovatele a
oficiální klienty MCP:

| Integrace | Zdroj | Hranice |
| --- | --- | --- |
| Přímé generování modelem | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Nástroj MCP volá nakonfigurované nasazení Responses API |
| Orchestrace agenta Foundry | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Hostitel převádí schválená volání funkcí na moderní MCP |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Místní server zpřístupňuje prověřenou úlohu a přesnou verzi registrovaného modelu |

MCP přenáší požadavky, schémata a výsledky. Odvozování modelem, stav konverzace agenta a výpočetní prostředky ML zůstávají službami mimo protokol.
Ani zjišťování, ani anotace nástroje neudělují oprávnění k jejich použití.
Ani zjišťování, ani anotace nástroje neudělují oprávnění k jejich použití.

## Přímé nastavení modelu a agenta

Postupujte podle pokynů pro [přímé generování u poskytovatele](../mcp-sampling/README.md) pro
koncový bod kompatibilní s OpenAI a podle pokynů pro [integraci Foundry](../mcp-foundry-agent-integration/README.md)
pro koncový bod projektu. Použijte skutečný název nasazení z vašeho prostředku,
nikoli název modelu převzatý z tutoriálu. Typy koncových bodů nelze zaměňovat.

`DefaultAzureCredential` využívá vaši autorizovanou vývojářskou identitu nebo spravovanou identitu
nasazení. Každé službě udělte pouze potřebné role.
Přístupový token služby modelu není přístupový token MCP; nepředávejte jej
dál jinému prostředku.

## Konfigurace Azure ML

Příklad ML nepřijímá v argumentech nástroje libovolné předplatné, model, cestu k souborovému systému
ani spustitelnou úlohu. Operátor nastaví:

| Proměnná | Hodnota |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Předplatné obsahující pracovní prostor |
| `AZURE_RESOURCE_GROUP` | Skupina prostředků pracovního prostoru |
| `AZURE_ML_WORKSPACE` | Existující pracovní prostor |
| `AZURE_ML_JOB_FILE` | Absolutní cesta k prověřenému souboru/YAML kanálu |
| `AZURE_ML_MODEL_NAME` | Název existujícího registrovaného modelu |
| `AZURE_ML_MODEL_VERSION` | Přesná verze registrovaného modelu |

V prostředí `05-AdvancedTopics`, s nainstalovanými připnutými požadavky a
autorizovanou identitou:

```powershell
python samples\ml_server.py
```

Nakonfigurujte hostitele MCP tak, aby spouštěl tento příkaz stdio. `model_metadata` načte
identitu a verzi nakonfigurovaného modelu. `submit_pipeline` zavolá
`MLClient.jobs.create_or_update` s úlohou načtenou pomocí `load_job`; nástroj
vrátí název, ID a stav odeslané úlohy, místo aby tvrdil, že byla dokončena.
Prověřený YAML musí odkazovat na autorizované výpočetní prostředky, prostředí a vstupy.

**Odeslání kanálu je vedlejší účinek a může být zpoplatněno.** Před spuštěním vyžadujte souhlas hostitele
a Azure RBAC. Destruktivní/neidempotentní
anotace jsou pouze upozornění, nikoli mechanismus vynucování. Tento místní
proces nezpřístupňujte jako vzdálenou službu bez ověřování ani automaticky neopakujte
nejisté odeslání. Nasazení nového koncového bodu online modelu je záměrně
úkolem operátora, nikoli vedlejším účinkem skrytým při zjišťování modelu.

## Ověření a cvičení

```powershell
python -m pytest tests\test_providers.py -q
```

Testy používají aktuální typy modelů SDK a simulace placených/cloudových operací.
Netestují živé generování ve Foundry, vytváření agentů, odesílání úloh Azure ML,
přístup k modelu ani jeho nasazení. Otestujte je s přihlašovacími údaji a
zřízenými prostředky; chování simulací nedokazuje živá oprávnění ani dostupnost
modelu.

Vyberte jednu integraci a vyznačte hranice identity, souhlasu, uchovávání dat a
nákladů. Před spuštěním živého cvičení otestujte selhání poskytovatele a zamítnutou operaci.
Uchovejte vrácená ID úloh, aby mohl operátor práci zkontrolovat nebo
zrušit, aniž by ji znovu odeslal.

## Kontrola a shrnutí

Pokud `submit_pipeline` vrátí ID úlohy, znamená to, že je trénování dokončeno? Ne. ID
potvrzuje odeslání, nikoli dokončení; stav úlohy je třeba ověřit samostatně. Hostitel
musí schválit vedlejší účinek a přihlašovací údaje cloudu zůstávají oddělené od
autorizace MCP.

## Reference

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Volání funkcí Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Podpora Azure OpenAI SDK](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Co dál

**Předchozí:** [Případová studie modulu 09](../../09-CaseStudy/README.md) ·
**Další:** [multimodální obsah](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->