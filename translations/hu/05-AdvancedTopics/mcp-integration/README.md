# MCP-integráció vállalati AI-szolgáltatásokkal

Ez a lecke a következőre épül: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Használj Pythont **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, és
`azure-ai-ml` **1.35.2**, rögzítve a következőben: [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. szakasz · Haladó · Becsült idő: 60–120 perc**, a beállítást, letöltéseket
és felhő-erőforrások létrehozását nem számítva. Végezze el a [09. modult](../../09-CaseStudy/README.md)
mielőtt visszatér ehhez a leckéhez. A helyi tesztkörnyezet beállításához kövesse a
[modul beállítási útmutatóját](../README.md#run-and-validate).
Szerepköralapú hozzáférés-vezérlés (RBAC) a hozzárendelt szerepkörökön keresztül biztosít jogosultságokat.
A Microsoft Foundry szolgáltatásokat biztosít AI-alkalmazások létrehozásához. Az Azure
Machine Learning (Azure ML) ML-feladatok és -modellek kezelésére szolgáló szolgáltatásokat biztosít.

## Tanulási célok

- Hívjon meg egy konfigurált Azure OpenAI/Foundry-modellt egy MCP-eszközből.
- Csatlakoztasson egy Microsoft Foundry-ügynököt eszközökhöz a hivatalos MCP-kliensen keresztül.
- Küldjön be egy operátor által konfigurált Azure ML-folyamatot, és tegye elérhetővé a modell metaadatait.
- A felhőbeli hitelesítő adatokat és az erőforrás kiválasztását tartsa a modell által vezérelt bemeneten kívül.

## Példa kiválasztása

Ezek a forrásfájlok aktuális SDK-kat használnak. A tesztjeik helyettesített szolgáltatókat és
hivatalos MCP-klienseket használnak:

| Integráció | Forrás | Határvonal |
| --- | --- | --- |
| Közvetlen modellgenerálás | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Az MCP-eszköz egy konfigurált Responses API-telepítést hív meg |
| Foundry-ügynökök összehangolása | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | A gazdagép a jóváhagyott függvényhívásokat modern MCP-hívásokhoz rendeli |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | A helyi kiszolgáló egy ellenőrzött feladatot és a regisztrált modell pontos verzióját teszi elérhetővé |

Az MCP továbbítja a kéréseket, sémákat és eredményeket. A modellkövetkeztetés, az ügynök
beszélgetési állapota és az ML-számítás a protokollon kívüli szolgáltatásokban marad.
Sem az erőforrás-felderítés, sem az eszköz annotációja nem ad engedélyt ezek használatára.

## Közvetlen modell- és ügynökbeállítás

Kövesse a [közvetlen szolgáltatói generálás](../mcp-sampling/README.md) útmutatóját az
OpenAI-kompatibilis végponthoz, és a [Foundry-integráció](../mcp-foundry-agent-integration/README.md)
útmutatóját a projekt végpontjához. Az erőforrás tényleges telepítési nevét használja,
ne egy oktatóanyagból kimásolt modellnevet. A végponttípusok nem felcserélhetők.

`DefaultAzureCredential` a fejlesztési környezetben engedélyezett identitását vagy egy
telepítés felügyelt identitását használja. Csak a szolgáltatások által igényelt szerepköröket adja meg.
A modell szolgáltatásának bearer tokenje nem MCP-hozzáférési token; ne adja tovább
egy másik erőforrásnak.

## Azure ML konfiguráció

Az ML-példa nem fogad el tetszőleges előfizetést, modellt, fájlrendszer-útvonalat
vagy végrehajtható feladatot az eszköz argumentumai között. Az operátor állítja be a következőket:

| Változó | Érték |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Az előfizetés, amely a munkaterületet tartalmazza |
| `AZURE_RESOURCE_GROUP` | A munkaterület erőforráscsoportja |
| `AZURE_ML_WORKSPACE` | Meglévő munkaterület |
| `AZURE_ML_JOB_FILE` | Az ellenőrzött feladat abszolút útvonala/pipeline YAML-fájl |
| `AZURE_ML_MODEL_NAME` | Meglévő regisztrált modell neve |
| `AZURE_ML_MODEL_VERSION` | A regisztrált modell pontos verziója |

A következőből: `05-AdvancedTopics`, a rögzített követelmények telepítése után, egy
engedélyezett identitással:

```powershell
python samples\ml_server.py
```

Állítsa be az MCP-gazdagépet ennek az stdio-parancsnak az indítására. `model_metadata` beolvassa
a konfigurált modell identitását és verzióját. `submit_pipeline` meghívja
`MLClient.jobs.create_or_update` a következő által betöltött feladattal: `load_job`; az eszköz
a beküldés nevét, azonosítóját és állapotát adja vissza, nem állítja, hogy a feladat befejeződött.
Az ellenőrzött YAML-fájlnak engedélyezett számítási erőforrásokra, környezetekre és bemenetekre kell hivatkoznia.

**A folyamat beküldése mellékhatással jár, és költségeket okozhat.** A végrehajtás előtt kérje a gazdagép
jóváhagyását és az Azure RBAC-jogosultságot. A romboló/nem idempotens
annotációk csak jelzések, nem érvényesítési mechanizmusok. Ne tegye közzé ezt a helyi
folyamatot hitelesítés nélküli távoli szolgáltatásként, és ne ismételje meg automatikusan a
bizonytalan kimenetelű beküldést. Új online modellvégpont telepítése szándékosan
operátori feladat, nem a modellfelderítésbe rejtett mellékhatás.

## Ellenőrzés és gyakorlás

```powershell
python -m pytest tests\test_providers.py -q
```

A tesztek aktuális SDK-modelltípusokat és fizetős/felhőműveletekhez készült helyettesítőket használnak.
Nem tesztelik éles Foundry-generálást, ügynöklétrehozást, Azure ML-
beküldést, modellhozzáférést vagy telepítést. Ezeket hitelesítő adatokkal és
létrehozott erőforrásokkal tesztelje; a helyettesített viselkedés nem bizonyítja az éles jogosultságokat vagy a modell
elérhetőségét.

Válasszon ki egy integrációt, és vázolja fel az identitás, a hozzájárulás, az adatmegőrzés és a
költségek határait. Az éles gyakorlat előtt teszteljen egy szolgáltatói hibát és egy megtagadott műveletet.
Őrizze meg a visszaadott feladatazonosítókat, hogy az operátor megvizsgálhassa vagy
megszakíthassa a munkát anélkül, hogy újra beküldené.

## Ellenőrzés és összefoglalás

Ha a `submit_pipeline` feladatazonosítót ad vissza, az azt jelenti, hogy a tanítás befejeződött? Nem. Az azonosító
a beküldést igazolja, nem a befejezést; ellenőrizze külön a feladat állapotát. A
gazdagépnek jóvá kell hagynia a mellékhatást, a felhőbeli hitelesítő adatok pedig külön maradnak az
MCP-hitelesítéstől.

## Hivatkozások

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Foundry-függvényhívás](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Azure OpenAI SDK-támogatás](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Mi következik?

**Előző:** [09. modul esettanulmánya](../../09-CaseStudy/README.md) ·
**Következő:** [multimodális tartalom](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->