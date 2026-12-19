# Mi az a Foundry Toolbox?

**Nem kötelező – felhő szükséges.** Ez a lecke kívül esik az ingyenes kezdő tanulási útvonalon.

**Szint:** Középhaladó; nem kötelező. **Becsült idő:** 15 perc a
gyakorlati lépésekhez, ha már van toolboxod; 30–45 perc az
olvasással együtt. **Előfeltétel:** [Ügyfél létrehozása](../02-client/README.md),
[Kiszolgáló vizsgálata és hibakeresése](../13-mcp-inspector/README.md), és
[Toolkit, Toolbox és bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Nem kötelező útvonal:** A(z) [Kiszolgáló vizsgálata és hibakeresése](../13-mcp-inspector/README.md);
után térj vissza [a tanulási útvonalhoz](../README.md#your-learning-path).

> [!WARNING]
> **Azure szükséges (fizetős erőforrásokkal).** Szükséged lesz egy Azure-előfizetésre, egy
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> projektre toolboxszal és egy üzembe helyezett modellel. Ezek az erőforrások pénzbe kerülhetnek
> amíg léteznek. Hagyd ki ezt a leckét, ha az ingyenes kezdő
> tanulási útvonalat követed; a kurzus későbbi részei nem függnek ettől.

<!-- Separate callouts. -->

> Ez a lecke a következőre épül: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**A hosztolt végponttal kapcsolatos megjegyzés:** Ez a célverzió a kurzus helyi kódjára és
eszközeire vonatkozik, nem a Microsoft hosztolt szolgáltatására. Ez a lecke nem igazolja, hogy a hosztolt Foundry Toolbox-végpont az MCP melyik
verzióját használja, és a kurzus nem
tesztelte ezt a végpontot a(z `2026-07-28`. Mielőtt bármilyen `2026-07-28`
viselkedésre hagyatkoznál, ellenőrizd a
[Foundry Toolbox dokumentációját](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
és a kliensed által ténylegesen egyeztetett protokollverziót; a
[3. lépés szkriptje](#step-3-list-tools-with-python) kiírja. A haladásodat a(z
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## A befejezés után takaríts el

Ez a lecke csak adatokat olvas a toolboxból, ezért nem hoz létre erőforrásokat. Ha
kifejezetten ehhez a leckéhez hoztál létre toolboxot vagy projektet, utána töröld, hogy
ne kelljen tovább fizetned érte:

1. Töröld a hozzáférési tokent a parancsértelmezőből (lásd: [1. lépés](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` PowerShellben, vagy `unset TOKEN` bashben.
2. Töröld a toolboxot az
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25-ös vagy újabb verziójával, a(z) `microsoft.foundry` bővítménnyel), vagy töröld a Foundry Toolkit Toolboxes lapján
   :

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   A toolbox törlése után a végpontja nem fog működni.
3. Ha csak ehhez a leckéhez hoztál létre erőforráscsoportot, töröld az erőforráscsoportot
   az Azure Portalon, vagy futtasd a következő parancsot abból a projektmappából, amely `azd down` létrehozta azt.
   A parancs `azd down` véglegesen töröl mindent ebben az erőforráscsoportban,
   ezért ne futtasd megosztott vagy meglévő projekten. Lásd:
   [Erőforrások eltávolítása](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Amit megtanulsz

A lecke végére képes leszel a következőkre:

- Elmagyarázni, mi az a Foundry toolbox, és milyen eszköztípusokat képes csoportosítani.
- Leírni, hogyan csatlakoznak az ügynökök egy toolboxhoz.
- Bejelentkezni Microsoft Entra-azonosítóval, majd MCP Inspectorral és egy Python MCP-klienssel felsorolni egy toolbox eszközeit
  is.
- Elmagyarázni, hogy a(z) `require_approval=always` önmagában miért nem akadályoz meg egy eszközhívást.

## A Toolkit, a Toolbox és a bridge különböző dolgok

**A Foundry Toolkit** egy VS Code-bővítmény. **A Foundry Toolbox** egy felügyelt
MCP-végpont egy Foundry-projektben; ezzel foglalkozik ez a lecke. Az
**MCP bridge** az [5.13. leckében](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
bemutatott kurzusbeli megoldás, amelyben a saját kódod adja át az MCP-eszközöket egy ügynöknek. Lásd az
összehasonlító táblázatot [és a(z)](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) fogalomtárat
is. [fogalomtárat](../../00-Introduction/glossary.md#foundry-toolbox).

## Mi az a toolbox?

A [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
az eszközök gondosan összeállított készlete, amelyet a Foundry egy **MCP-kompatibilis
végponton keresztül tesz elérhetővé. Egyszer állítod össze egy Foundry-projektben, és bármely hozzáféréssel rendelkező ügynök vagy MCP-kliens**. fel tudja deríteni és használni tudja az eszközeit. Az egyes eszközök hitelesítő adatai
a projektkapcsolatokban találhatók, nem az ügynök kódjában.
A toolbox minden módosítása megváltoztathatatlan

verziót hoz létre. **Az első verzió**. lesz az alapértelmezett; a későbbi verziókat elő kell léptetni, mielőtt az ügynökök
láthatják `default_version`őket.
látják őket.

### A toolbox által csoportosítható eszköztípusok

A(z) [támogatott eszközök listája](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
szerint egy toolbox a következőket kombinálhatja:

- [MCP-kiszolgálók](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  köztük a [connector-névterek által biztosított felügyelt MCP-kiszolgálók](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Előzetes verzió**)
- [OpenAPI-eszközök](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [ügynökök közötti (A2A) eszközök](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [webes keresés](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), kódértelmező, fájlkeresés és böngésző
  automatizálás, Fabric IQ, Work IQ és az emlékeztetőeszköz
- [Eszközkeresés](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  amely hozzáadja a(z) `tool_search` és a(z) `call_tool` segédeszközöket nagy toolboxokhoz
- [Képességek](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Előzetes verzió**)

Néhány ügynökeszköz nem helyezhető toolboxba, ilyen például a(z)
[függvényhívás](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Nem minden eszköztípus érhető el minden régióban vagy minden modellel.

## Hogyan kapcsolódik a toolbox az ügynökökhöz?

A toolbox egy Streamable HTTP-n keresztül elérhető MCP-kiszolgáló. A hívók egy
Microsoft Entra bearer tokent küldenek a hatókörhöz `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Szöveges leírás:* egy ügynök vagy MCP-kliens Entra-tokennel küld MCP-kéréseket egyetlen toolbox-végpontra. A toolbox továbbítja az egyes hívásokat a megfelelő
MCP-kiszolgálónak, OpenAPI-eszköznek, A2A-ügynöknek vagy beépített eszköznek, a projekt kapcsolataiban tárolt
hitelesítő adatok használatával.
Gyakori csatlakozási módok:

Gyakori csatlakozási módok:

- **Hosztolt ügynökök** a Microsoft által karbantartott
  [Python- és .NET-integrációkkal](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (lásd: [hosztolt ügynökök](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** a(z) [Foundry Toolbox használata LangChainnel](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Bármely MCP-kliens**, például az MCP Inspector vagy az ebben a leckében szereplő Python-kliens, amellyel ellenőrizhető, hogy mely eszközöket tesz elérhetővé egy toolbox.
  eszközöket tesz elérhetővé.

Egy toolboxnak két [végpontmintája van](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Szerep | Végpont | Felhasználás |
| --- | --- | --- |
| Felhasználó | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Ügynökök csatlakoztatása; mindig az `default_version` |
| Fejlesztő | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Egy adott verzió tesztelése az előléptetés előtt |

`{project_endpoint}` alakja
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Az ügynököd feladata a jóváhagyás

Egy toolbox megjelölhet egy eszközt `require_approval=always`ként. A végpont **nem
tiltja le** `tools/call` az adott eszköz hívását: egy ügynök akkor is meghívhatja anélkül, hogy bárkitől engedélyt kérne. Az ügynök saját kódjának meg kell jelenítenie a felhasználónak az eszköz nevét és argumentumait, meg kell várnia a jóváhagyást, és csak ezután szabad végrehajtania a hívást. Egy rendszerutasítás önmagában
nem kényszeríti ki ezt. Lásd:
Eszközjóváhagyás kikényszerítése
a jóváhagyással kapcsolatos útmutatót a(z)
[Eszközjóváhagyás kikényszerítése](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
és a(z) [LLM hozzáadása az ügyfélhez](../03-llm-client/README.md),
valamint a típusos`yes` jóváhagyást az
[5.13. leckében](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Az eszközök felsorolása nem futtatja őket. A lecke példái csak felsorolják az eszközöket.

## Mielőtt elkezded

Szükséged lesz a következőkre:

- Egy meglévő Foundry-projekt, amelyben már van toolbox. Létrehozásához kövesd a(z)
  [Toolbox létrehozása és kezelése](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  vagy a(z) [toolbox gyorsútmutatót.](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- A projektben a(z) **Foundry User** szerepkör
  ([előfeltételei](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Az [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  eszközbe bejelentkezve `az login` a projektet birtokló bérlőbe.
- Node.js 26.14.0 LTS az MCP Inspectorhoz, és Python 3.13 a Python-klienshez.

### A toolbox végpontjának lekérése

Használd a(z) **felhasználói** végpontot. A lehetőségek:

- A VS Code-ban válaszd ki a(z) **Foundry Toolkitet** a Tevékenységsávon. A(z)
  **My Resources**, alatt bontsd ki a projektedet, majd a(z) **Tools**. lapon **a Toolboxes**
  fülön másold ki az értéket az **Endpoint URL** oszlopból.
- Vagy futtasd a következő parancsot: `azd ai toolbox show <toolbox-name>` és állítsd össze az URL-t a fenti
  felhasználói mintából.

Tárold környezeti változóban. PowerShellben:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

Bashben:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## 1. lépés: Bejelentkezés és token lekérése

Az Inspectornak bearer tokenre van szüksége. Kérj egy rövid élettartamú Entra-tokent a Foundryhoz, és
tárold környezeti változóban. Soha ne tedd a tokent az URL-be.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> A tokent kezeld jelszóként. Ne írd ki, ne oszd meg és ne véglegesítsd.
> A parancssorba beírt tokenek bekerülhetnek a parancsértelmező előzményeibe vagy a futó folyamatok
> listájába, ezért a munka végeztével töröld a változót (lásd:
> [Eltávolítás](#clean-up-when-you-finish)).

## 2. lépés: Eszközök felsorolása MCP Inspectorral

Futtasd a rögzített Inspector CLI-t a toolboxon. A parancs elküldi a(z) `tools/list` értéket, majd
kiírja az eredményt.

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

Az eredményben minden eszköznek van egy `name`értéke, egy `description`értéke, egy `inputSchema`értéke, valamint
a toolbox eszközeinél egy `_meta.tool_configuration.require_approval` értéke. Az
Inspector maszkolja az érzékeny fejléceket a kiíráskor. További Inspector-beállításokért lásd:
a(z) [Kiszolgáló vizsgálata és hibakeresése](../13-mcp-inspector/README.md).

## 3. lépés: Eszközök felsorolása Pythonnal

A(z) [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) szkript a(z)
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
segítségével jelentkezik be, amely újrahasználja a(z) `az login` munkamenetedet. Csatlakozik a toolboxhoz, felsorolja az összes eszközt, és kiírja mindegyik eszköz nevét, jóváhagyási beállítását és leírását. Soha nem
hív meg eszközt, és nem írja ki a tokent.
nem hív meg eszközt, és nem írja ki a tokent.

A(z) `16-foundry-toolbox/python` mappából:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

A szkript a(z) `TOOLBOX_ENDPOINT` értéket a környezetből olvassa be. Ehelyett bemásolhatod a végpontot ide:
`.env.example` ide: `.env` és beillesztheted oda a végpontot; a(z) `.env` értéket figyelmen kívül hagyja a
Git. Ha a változó nincs beállítva, a szkript leáll, mielőtt bejelentkezne.

A szkript lényegi része fejlécben küldi el a tokent, és lekéri az eszközöket:

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` lehetővé teszi, hogy a kliens a régebbi kapcsolódási kézfogásra váltson, ha
a kiszolgálónak erre van szüksége. A szkript kiírja a kliens által ténylegesen egyeztetett protokollverziót, így láthatod, hogy a toolbox melyiket használta.
így láthatod, hogy a toolbox melyiket használta.

Példa a kimenetre (csak szemléltetés; az eszközneveid, verzióid és leírásaid
eltérőek lesznek):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Ha a(z) `send_email` egy ügynök használta volna, az ügynök kódjának a felhasználótól kellene engedélyt kérnie az
eszköz meghívása előtt.

## Más programozási nyelvek

A Microsoft csak a(z) **Pythonhoz és .NET-hez** tart fenn toolboxintegrációkat, ezért ez a
lecke nem tartalmaz TypeScript-, Java- vagy Rust-példákat. Ha más nyelvből szeretnél toolboxot hívni, egy egyszerű MCP Streamable HTTP-klienst kell használnod, saját
Entra-tokenedet kell lekérned a(z)
hatókörhöz, és magadnak kell megvalósítanod a hosztoltügynök- `https://ai.azure.com/.default`futtatókörnyezeti szerződést
magadnak.
([Toolbox használata hosztolt ügynökkel](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Más nyelvekhez készült példák akkor várhatók, ha ez egyedi
bejelentkezési kód nélkül is bemutatható.

## Hibaelhárítás

| Jelenség | Ellenőrizendő |
| --- | --- |
| HTTP 401 | A token lejárt, vagy nem megfelelő hatókört használt. Kérj új tokent a(z) `https://ai.azure.com/.default`. |
| HTTP 403 | Két hozzáférési ellenőrzés van: a toolboxot hívó identitásé, valamint a toolbox által az egyes továbbított eszközök hívásakor végzett ellenőrzés. Először a projektet, a verziót és a szerepkörödet ellenőrizd; lásd: [Toolbox-hitelesítés](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Nincsenek eszközök, vagy kevesebb van a vártnál | Ellenőrizd a toolbox nevét, és hogy az alapértelmezett verzió tartalmazza-e az eszközöket. MCP-, A2A- vagy OpenAPI-eszközök esetén ellenőrizd a kapcsolataikat és engedélyeiket. Előfordulhat, hogy a beépített eszközök még létrehozás alatt állnak; várj néhány másodpercet, majd próbáld újra. |
| Az új verzió eszközei nem jelennek meg | A fogyasztói végpont csak az alapértelmezett verziót szolgálja ki. [Tegye közzé a verziót](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), vagy tesztelje a fejlesztői végponttal. |
| Bármi más | Kövesse [Hibaelhárítás](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) és [A felderítési hibák diagnosztizálása](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Soha ne tegyen tokeneket a támogatási kérésekbe. |

## Ellenőrizze, hogy megértette-e

1. Melyik a felügyelt MCP-végpont: a Foundry Toolkit vagy a Foundry Toolbox?
   *A Foundry Toolbox. A Foundry Toolkit a VS Code-bővítmény.*
2. Egy eszköz meg van jelölve `require_approval=always`. Elutasítja a toolbox azt a
   `tools/call` amit senki sem hagyott jóvá? *Nem. Az ügynök kódjának először meg kell kérdeznie a felhasználót
   először.*
3. Miért használják az ügynökök a fogyasztói végpontot? *Mindig az alapértelmezett verziót szolgálja ki
   így új verziót tehet közzé az ügynökkód módosítása nélkül.*

## Összefoglalás és következő lépés

A Foundry Toolbox sokféle eszközt helyez egyetlen MCP-végpont mögé, amelybe bejelentkezett
Microsoft Entra ID-val. Az eszközeit az Inspectorral és a Pythonnal sorolta
fel, anélkül, hogy bármelyiket is futtatta volna. Ne felejtse el [elvégezni a takarítást](#clean-up-when-you-finish),
majd térjen vissza a [tanulási útvonalhoz](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->