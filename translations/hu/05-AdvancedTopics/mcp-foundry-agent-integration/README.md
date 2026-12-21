# Microsoft Foundry-ügynökök csatlakoztatása a jelenlegi MCP-hez

Ez a lecke a következőre készült: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Használja a Pythont **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, és `openai` **3.44.0**, rögzítve a következőben:
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. szakasz · Haladó · Becsült idő: 60–120 perc**, a beállítás, letöltések
és a felhő-erőforrások kiépítése nélkül. Végezze el a [09. modult](../../09-CaseStudy/README.md)
és a [3. szakasz Entra-leckéjét](../mcp-security-entra/README.md). Az offline
tesztekhez nincs szükség Foundry-projektre; az éles hídhoz viszont igen.
Szerepköralapú hozzáférés-vezérlés (RBAC) rendel szerepkörökhöz jogosultságokat.

## Tanulási célok

- Fedezzen fel egy valódi MCP-kiszolgálót, és tegye elérhetővé az eszközeit egy Foundry-ügynök számára.
- Konfiguráljon egy projektvégpontot és egy meglévő modelltelepítést.
- Irányítsa az ügynök függvényhívásait egy hivatalos, rögzített verziójú MCP-ügyfélen keresztül.
- Követeljen meg jóváhagyást, őrizze meg a forrásadatokat, és jelenítse meg az eszközhibákat.
- Tisztítsa meg az alkalmazás által létrehozott beszélgetéseket és ügynökverziókat.

## Miért használjunk gazdagépoldali hidat?

Ez a példa a következőt használja: **Foundry-függvényeszközök és a hivatalos MCP-ügyfél**
az eszközök összehangolásához, jóváhagyás kéréséhez és a válaszok kezeléséhez. Nem
feltételezi, hogy egy üzemeltetett, natív MCP-csatlakozó támogatja a célverziót.

A [híd](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) egy `PromptAgentDefinition` létrehoz, a következőkkel:
`FunctionTool` az MCP-kiszolgálóról felderített sémák. A helyi gazdagép végrehajtja
a jóváhagyott függvényhívásokat a következővel: `Client(..., mode="2026-07-28")`, majd elküldi
`function_call_output` az elemeket a Foundry Responses API-n keresztül. Az
engedélyezési lista csak az írásvédett `route_query` eszközt tartalmazza.

A Microsoft Foundry a termék neve; a Python-csomag neve továbbra is
`azure-ai-projects`. A telepített SDK a következőt használja: `agents.create_version` és
`get_openai_client()`, nem pedig az alábbiakat: threads/runs a régebbi Persistent Agents API-ból.
Minden Responses-kérés tartalmaz egy `AgentReference` értéket, amely a létrehozott
verzióhoz van rögzítve. A híd nem használja az előzetes verziójú, kizárólag előzetes kiadásban elérhető ügynökvégpontot, és nem
vált át észrevétlenül egy másik folyamat által létrehozott legújabb verzióra.

## Híd, Toolkit vagy Toolbox

Ennek a leckének a hídja tananyagban bemutatott minta, nem Microsoft-termék: a gazdagép
kódja függvényeszközként kínálja fel az MCP-eszközöket egy Foundry-ügynöknek, és jóváhagyja az egyes
hívásokat. [A Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
más: ez egy felügyelt MCP-végpont egy Foundry-projektben. A Toolbox egyik eszköze, ha
jelölése `require_approval=always` nem akadályozza meg `tools/call`, ezért az ügynökkódnak
akkor is először a felhasználótól kell engedélyt kérnie, ahogyan ez a híd teszi. A Toolbox kompatibilitását az
MCP 2026-07-28-cal **nem teszteltük**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[A Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) a
VS Code-bővítmény. Hasonlítsa össze mindhármat itt:
[Toolkit, Toolbox és híd összehasonlítása](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## A híd futtatása

Ügynök létrehozása és modell meghívása költségekkel járhat; használjon engedélyezett,
költségkerettel rendelkező projektet.

Innen: `05-AdvancedTopics`, telepítse a rögzített követelményeket, jelentkezzen be a következővel:
`az login`, és használja a következő által megadott végpontot: **a** Foundry-projektje:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Adja meg identitásának a szükséges projekt- és modellengedélyeket. A modellek,
az eszközök és a régiók elérhetősége eltérő lehet; ellenőrizze ezeket a projektjében,
ne pedig egy rögzített régiólistára vagy beégetett modellnévre hagyatkozzon.

A híd elindítja a következőt: [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) helyi
stdio-alfolyamatként. Minden kért eszköznél ellenőrizze annak pontos argumentumait,
és írja be a következőt: `yes` a jóváhagyáshoz. Minden más bevitel elutasítja a műveletet. Az ügynök
nem bővítheti az engedélyezési listát. A ciklus legfeljebb hat válasz után leáll.

Az eszköz eredményei megőrzik az eredetmegjelöléshez használt `source` mezőt. A forrás címkéje nem
külső hivatkozás; webes keresés használatakor őrizze meg az URL-eket és a dátumokat,
és ellenőrizze önállóan az állításokat. Az eszköz kimenete nem megbízható utasítás.

## Jegyzetfüzetek

Használja a [Python-jegyzetfüzetet](./mcp_support_python.ipynb) ugyanennek a hídnak a futtatásához.
Az [offline jegyzetfüzet](./mcp_support_local.ipynb) a felderítést, az eszközöket,
az erőforrásokat, az utasításokat és az MRTR-t gyakoroltatja Azure-hitelesítő adatok nélkül.

A helyi jegyzetfüzet a Foundry meghívása előtt bemutatja a csatlakozás és az eszközök összehangolása közötti határt.
a Foundry meghívása előtt.

## Határok tesztelése

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

A tesztek példányosítják a Foundry SDK jelenlegi modelljeit, szimulálják a felhőügyfelet,
és egy tényleges, modern MCP-ügyféllel kapcsolódnak a lecke kiszolgálójához. Lefedik
a jóváhagyást és az elutasítást, az eredmények beküldését, az ismeretlen eszközök elutasítását és a takarítást.
A program csak az általa létrehozott beszélgetést és ügynökverziót törli.
A hibák láthatók maradnak, a takarítási hibákat is beleértve.

Az offline tesztek nem vizsgálják az éles Foundry-ügynök létrehozását, a modell meghívását,
a számlázást vagy az Entra-hitelesítést; ezekhez konfigurált erőforrásokra és
hitelesítő adatokra van szükség. A tesztek nem igazolják a natív, üzemeltetett MCP-adapterek
kompatibilitását sem. Ne cserélje le a hidat
üzemeltetett MCP-eszközre, amíg nem ellenőrizte annak felderítési, verzióegyeztetési,
HTTP-útválasztási, [többfordulós kéréskezelési](../mcp-protocol-features/README.md#mrtr)
(MRTR)és hitelesítési viselkedését. Az MRTR lehetővé teszi, hogy a kiszolgáló bemenetet kérjen,
mielőtt az ügyfél a válasszal újrapróbál egy műveletet.

## Üzembe helyezési biztonság

stdio esetén a szolgáltató hitelesítő adatait a környezetből vagy felügyelt
identitásból kérje le. Soha ne küldje el a Foundry-jogkivonatot MCP-jogkivonatként. Egy távoli MCP-erőforrásnak
saját, közönséghez kötött hitelesítő adatokra, védett erőforrás-metaadatokra és
engedélyezési ellenőrzésekre van szüksége; lásd: [Entra ID](../mcp-security-entra/README.md).
Ne használjon korlátozás nélküli egyéni Authorization-fejléceket vagy automatikus jóváhagyásokat
kerülőmegoldásként.

## Gyakorlati feladat

Cserélje le az engedélyezési listán szereplő mintaeszközt az egyik tesztelt
[keresőeszközre](../web-search-mcp/README.md). Őrizze meg a sémáját és a forrás
URL-jeit, követeljen meg jóváhagyást, és adjon hozzá teszteket az elutasított hívásokra és a sebességkorlátozás
miatti hibákra. A felhős feladatot csak engedélyezett, költségkerettel rendelkező projekttel futtassa.

## Ellenőrzés és összefoglalás

Automatikusan végrehajt egy eszközt a modell eszközkérése? Nem. A híd ellenőrzi
az engedélyezési listát, és megkéri a felhasználót, hogy hagyja jóvá a pontos argumentumokat. Ezután külön
eredményt küld vissza a Foundrynak, és törli az általa létrehozott erőforrásokat.

## Hivatkozások

- [Foundry-függvényhívás](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Foundry promptügynökök](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Mi következik?

**Előző:** [valós idejű webes keresés](../mcp-realtimesearch/README.md) ·
**Következő:** [kontextustervezés](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->