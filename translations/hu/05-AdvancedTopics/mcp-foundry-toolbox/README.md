# Készíts hosztolt ügynököt a Foundry Toolboxszal

**Opcionális – felhő szükséges.** Ez a lecke nem része az ingyenes kezdő tananyagnak.

**5. szakasz · Haladó · Opcionális.** **Becsült idő:** 60–90 perc,
a felhő-erőforrások kiépítése nélkül. **Előfeltétel:**
[Mi az a Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(3.16. lecke) és
[MCP integrálása a Foundry-ügynökökkel](../mcp-foundry-agent-integration/README.md)
(5.13. lecke).

> [!WARNING]
> **Azure szükséges (fizetős erőforrások).** Azure-előfizetésre, egy
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> projektre egy eszköztárral, valamint egy üzembe helyezett modellre van szükséged. Ezek az erőforrások pénzbe kerülhetnek
> amíg léteznek. Hagyd ki ezt a leckét, ha az ingyenes kezdő
> tananyagot követed; a kurzus későbbi részei nem függenek tőle. Ha végeztél, kövesd a
> [Takaríts el, amikor végeztél](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Ez a lecke a következőt célozza meg: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Megjegyzés a hosztolt végpontról:** Ez a célkitűzés a kurzus helyi kódjára és
eszközeire vonatkozik, nem a Microsoft hosztolt szolgáltatására. Ez a lecke nem tanúsítja, hogy a hosztolt Foundry Toolbox-végpont az MCP melyik
verzióját használja, és a kurzus nem
tesztelte ezt a végpontot a következővel: `2026-07-28`. Az itt található minták a toolboxot
a Microsoft ügynökkönyvtárain keresztül hívják meg, ezért nem írnak ki protokollverziót.
Mielőtt bármilyen `2026-07-28` viselkedésre hagyatkoznál, ellenőrizd a
[Foundry Toolbox dokumentációját](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
és futtasd a
[3.16. lecke listázó szkriptjét,](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
amely kiírja a toolbox által egyeztetett verziót. A haladást itt követheted:
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Amit megtanulsz

A lecke végére képes leszel:

- Python- vagy .NET-alapú hosztolt ügynököt futtatni, amely az eszközeit egy Foundry
  eszköztárból szerzi be.
- Bemutatni, hogy a `require_approval=always` önmagában nem állít meg egy eszközhívást, és
  hozzáadni egy hívóoldali jóváhagyási ellenőrzést, amely előbb megkérdezi a felhasználót.
- Egy eszköztár-verzióhoz rögzíteni az ügynököt, és elmagyarázni, hogyan működik az előléptetés.
- Elmagyarázni, mikor érdemes bekapcsolni az eszközkeresést egy nagy eszköztár esetén.
- Leírni, hogyan jelentkezik be egy eszköztár egy későbbi eszközbe a felhasználó nevében.

## A Toolkit, a Toolbox és a híd különböző dolgok

**A Foundry Toolkit** egy VS Code-bővítmény, amely kezdőkódot tud generálni egy
eszköztárhoz. **A Foundry Toolbox** az a felügyelt MCP-végpont, amelyet ez a lecke használ. Az
**MCP-híd** az [5.13. leckében](../mcp-foundry-agent-integration/README.md) egy
kurzusbeli minta, amelyben a saját kódod adja át az MCP-eszközöket egy ügynöknek. Lásd az
[összehasonlító táblázatot](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
és a szójegyzék következő bejegyzéseit:
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) és
[MCP-híd](../../00-Introduction/glossary.md#mcp-bridge).

## Hogyan épül fel a minta

Minden mintában két program van:

- Egy **hosztolt ügynök,** amely a Responses protokollt szolgálja ki a következő címen:
  `http://localhost:8088`. MCP-n keresztül csatlakozik az eszköztáradhoz egy
  Microsoft Entra-jogkivonattal, és hagyja, hogy a modell válasszon eszközöket.
- Egy kis **hívóprogram,** amely kérdést küld az ügynöknek. Ha az ügynök olyan eszközt szeretne
  futtatni, amelyhez jóváhagyás szükséges, a hívóprogram megjeleníti az eszköz nevét és
  argumentumait, és megkérdez téged, `y/N` mielőtt bármi lefutna.

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*Szöveges leírás:* te kérdést teszel fel a hívóprogramnak, az pedig elküldi azt
a hosztolt ügynöknek. Az ügynök lekéri az eszköztár eszközeit. Ha a modell olyan
eszközt választ, amelyhez jóváhagyás kell, az ügynök jóváhagyási kérést küld vissza ahelyett, hogy
meghívná az eszközt. A hívóprogram megjeleníti az eszköz nevét és argumentumait, és megkérdezi, hogy `y`.
elküldi a válaszodat ugyanabban a beszélgetésben. Az ügynök csak akkor hívja meg az eszközt,
ha jóváhagytad; egyébként az eszköz nélkül válaszol.

| Nyelv | Hosztolt ügynök | Hívóprogram | Jóváhagyási ellenőrzés |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

A beállítási és futtatási lépések itt találhatók: [Python README](python/README.md) és
[.NET README](dotnet/README.md).

## A jóváhagyás a te kódod feladata

Az eszköztárban egy eszközt megjelölhetsz `require_approval=always`
([Configure require_approval értékkel](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Ez a beállítás **metaadat.**. Az eszköztár MCP-végpontja **nem blokkolja**
`tools/call` az adott eszköz futtatását, így az ügynök bárki megkérdezése nélkül is meghívhatja. A rendszerpromptban szereplő olyan mondat, mint például „mindig kérdezz rá előbb”,
szintén nem kényszerít ki semmit. Az ügynököt futtató kódnak meg kell állnia, meg kell kérdeznie a
felhasználót, és csak igenlő válasz után szabad folytatnia. Lásd:
Az eszközjóváhagyás kikényszerítése
[.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Az ügynökkeretrendszerek segítenek, de nem ők végzik az ellenőrzést:

- A Pythonban a `FoundryToolbox` beolvassa az eszköz `require_approval` metaadatait,
  ha nem állítod be a `approval_mode`beállítást, és az eszköz meghívását
  `mcp_approval_request`.
- A .NET-ben a `AddFoundryToolboxes` becsomagolja az `always` eszközöket, hogy azok
  futtatás helyett jóváhagyási kérést adjanak vissza.

Mindkettő csak **létrehozza** a kérést. Valakinek még meg kell mutatnia egy embernek,
és vissza kell küldenie a választ. Ezekben a mintákban ezt a hívóprogram végzi, a döntést
pedig egy kisméretű, tesztelhető függvény hozza meg:

- Csak akkor hagyja jóvá, ha beírod, hogy `y` vagy `yes`.
- Egyébként **elutasít** mindent, az üres sort is.
- A függvény **elutasítja** a kérést, ha nincs kit megkérdezni, (például ha a bemenet átirányított, vagy a
  program CI-környezetben fut.).
- A függvény **elutasítja** a be nem érkezett kéréseket, illetve azokat, amelyekből hiányzik az eszköz neve, vagy
  az argumentumok nem JSON-objektumok.
- A választ egy `mcp_approval_response` típusúként küldi el, a megfelelő
  `approval_request_id`azonosítóval, ugyanabban a beszélgetésben. (`previous_response_id`).

Python (`approval.py`– rövidített változat; a teljes verzió azt is kiírja, miért utasította el):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) ugyanazokat a szabályokat követi a `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Ne kapcsold ki a válaszok tárolását.** A hosztolt ügynök megőrzi az egyes függőben lévő
> jóváhagyási kéréseket, hogy össze tudja kapcsolni őket a válaszoddal. Ha a hívóprogram a
> `"store": false`beállítást használja, a Python-hoszt nem menti el ezt az állapotot, ezért a
> `mcp_approval_response` válaszod nem párosítható a kéréssel. A minták soha nem állítják be a `store`.

A Learn azt javasolja, hogy a `require_approval: never` beállítást használd,
kivéve, ha a futtatókörnyezeted meg tud állni, be tudja gyűjteni a választ, majd folytatni tudja a végrehajtást. Ezek a minták képesek erre, ezért megtartják a
`always`beállítást. Hasonlítsd össze ezt a kurzus többi jóváhagyással foglalkozó anyagával:

- A jóváhagyásról szóló útmutató itt: [LLM hozzáadása az ügyfélalkalmazáshoz](../../03-GettingStarted/03-llm-client/README.md).
- A típusos`yes` jóváhagyás a [5.13. leckében](../mcp-foundry-agent-integration/README.md).
- [A jóváhagyás az ügynök feladata](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  a 3.16. leckében.
- A [biztonsági modul](../../02-Security/README.md).

## Eszköztár-verzió rögzítése

Az eszköztár minden módosítása új, megváltoztathatatlan **verziót hoz létre.**
([Eszköztár-verziók kezelése](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
Az első verzió lesz az eszköztár `default_version`alapértelmezett verziója. A későbbi verziók nem
jutnak el az ügynökökhöz, amíg nem
[léptetsz elő egyet alapértelmezetté.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Egy eszköztárnak két végpontja van
([Az eszköztár MCP-végpontjának lekérése](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Szerep | Végpont | Működés |
| --- | --- | --- |
| Felhasználó | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Mindig az aktuális `default_version` |
| Fejlesztő | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Pontosan az adott verziót szolgálja ki |

Válaszd a megfelelőt
([Válaszd ki az eszköztár végpontját](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Az alapértelmezett verzió követése** (felhasználói végpont). Egy új verzió előléptetése módosítja
  az ügynököd eszközeit újratelepítés nélkül. Alapértelmezés szerint mindkét minta így működik.
- **Verzió rögzítése** (fejlesztői végpont). Az ügynököd ugyanazokkal az eszközökkel marad
  mindaddig, amíg meg nem változtatod a konfigurációját. Ezt használd egy verzió tesztelésére, mielőtt
  előléptetnéd, vagy a módosítások fokozatos, ügynökönkénti bevezetésére.

A Python-mintában egy verzió rögzítéséhez állítsd be a `TOOLBOX_ENDPOINT` értékét a
fejlesztői végpontra; ez elsőbbséget élvez a `TOOLBOX_NAME`beállítással szemben. A .NET-minta
a `AddFoundryToolboxes` beállítást használja egy eszköztárnévvel, amely a felhasználói
végponthoz csatlakozik, és követi az alapértelmezett verziót.

## Eszközök keresése nagy eszköztárban

Ha egy eszköztár sok eszközt tartalmaz, az összes leírásuk elküldése a modellnek
pazarolja a kontextust, és növeli a hibás választások esélyét.
[Az eszközkeresés](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
megoldja ezt. Add hozzá a `{"type": "toolbox_search"}` beállítást az eszköztárhoz, vagy válaszd a **Tool
search** lehetőséget a Foundry Toolkitben. Ezután az `tools/list` elrejti az eszköztár eszközeit, és
helyettük két segédeszközt ad vissza:
([Az eszközkeresés működése](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` természetes nyelvű `query` lekérdezést és egy opcionális `limit`
  (értéket fogad (az alapértelmezett 5, a maximum 10),) majd visszaadja a legjobban illeszkedő eszközdefiníciókat,
  BM25 szerint rangsorolva.
- `call_tool` egy felfedezett eszközt futtat név alapján.

A Learn eszközkeresést javasol, ha egy eszköztárban több mint 10–15 eszköz van. Annak érdekében, hogy a
fontos eszközöket könnyű legyen megtalálni, állítsd be az `pin` vagy `additional_search_text` értéket egy eszközhöz.
([Eszközfelderítés finomhangolása](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

A jóváhagyás továbbra is érvényes: a hívóprogram ellenőrzése a **valódi** eszköznevet és az
argumentumokat látja a jóváhagyási kérelemben, ezért jóváhagyás előtt olvasd el figyelmesen a
`call_tool` kérést. Az eszközkeresés használatához a minták kódján nem kell módosítani.

## Bejelentkezés a felhasználó nevében

Az ügynök mindig a saját Entra-identitásával jelentkezik be az eszköztárba (a
fejlesztői hitelesítő adataiddal, amikor helyben futtatod). Egyes későbbi eszközöknek azt is tudniuk kell,
hogy **melyik felhasználó** küldi a kérést, például azért, hogy csak az adott felhasználó leveleit vagy
fájljait olvassák. Ezt az eszköz **projektkapcsolatánál**, állítod be, nem az ügynök
kódjában ([Microsoft Entra-felhasználódelegálás konfigurálása](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Válassz hitelesítési típust a kapcsolathoz
([Hitelesítési típus kiválasztása](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Hitelesítés típusa | Ki jár el | Megjegyzések |
| --- | --- | --- |
| `UserEntraToken` | A Foundry vagy az ügynök identitása, a felhasználó nevében | A bejövő ügynökkérés felhasználói környezetét használja |
| `AgentOnBehalfOfUser` (**Előzetes verzió**) | Az ügynök identitása, a felhasználó nevében | A következőt igényli: `AgentBlueprint` végpontséma |
| `OAuth2` | A felhasználó a beszélgetés során jelentkezik be az eszközbe | A felhasználó külön OAuth-hozzájárulást ad |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*Szöveges leírás:* a felhasználó bejelentkezik az ügyfélalkalmazásba, amely elküldi a
kérést a hosztolt ügynöknek. Az ügynök a saját jogkivonatával és a kérés hívásazonosítójával hívja meg az eszköztárat. Az eszköztár megkeresi az eszköz kapcsolatát, lekér egy
delegált jogkivonatot a felhasználóhoz, és meghívja a későbbi eszközt. Az eszköz
csak olyan adatokat ad vissza, amelyeket az adott felhasználó láthat.
Ezeket a szabályokat tartsd észben:

A következő szabályokra ügyelj:

- A hosztolt ügynök integrációi átadják az eszköztárnak a kérés hívásazonosítóját, hogy az
  számodra (a `x-agent-foundry-call-id` fejléc)értékeként használja. Soha ne kódold be rögzített értékként, és ne használd újra egy másik kérésből származót.
  OpenAPI-eszközök nem támogatják az OAuth-identitás továbbítását,
- [még eszköztáron keresztül sem. Használj helyettük névtelen, kulcsalapú vagy felügyelt identitású](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  hitelesítést.
  Teszteld két különböző felhasználóval, és ellenőrizd, hogy mindegyikük csak a saját adatait látja.
- Ne naplózz jogkivonatokat vagy hozzájárulási hivatkozásokat.
  A fogalmakról itt olvashatsz:

Felhasználódelegálási lehetőségek
[és](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
Az ügynök csatlakoztatása az eszköztárhoz
[Előzetes verziójú funkciók](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Ezek az eszköztárfunkciók

előzetes verzióban vannak. **Előzetes verzió**. Változhatnak, és előfordulhat, hogy nem
érhetők el minden régióban:

- **Készségek** (**Előzetes verzió**):
  [Készségek](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Felügyelt csatlakozók** (**Előzetes verzió**): a connector névterei által működtetett felügyelt MCP-kiszolgálók
  [connector névterei](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Hosszan futó feladatok** (**Előzetes verzió**):
  [Hosszan futó műveletek](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  A tananyag a funkciót az MCP-specifikációhoz köti `2025-11-25`. Ezt a tanfolyamot
  nem teszteltük azzal `2026-07-28`; lásd:
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** hitelesítés (**Előzetes verzió**): lásd:
  [Bejelentkezés a felhasználó nevében](#sign-in-on-the-users-behalf).

A példák nem támaszkodnak előzetes verziójú funkciókra.

## A példák futtatása

1. Hozz létre vagy használj újra legalább egy eszközt tartalmazó eszköztárat. A jóváhagyási ellenőrzés
   működésének megtekintéséhez jelölj meg egy eszközt `require_approval=always`. Kövesd
   [az eszköztár végpontjának lekéréséhez](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   a 3.16. leckében.
2. Kövesd a [Python README-fájljában](python/README.md) vagy a
   [.NET README-fájljában](dotnet/README.md) leírt lépéseket a beállításhoz `.env`, indítsd el az ügynököt, és futtasd a
   hívót.
3. Tegyél fel egy kérdést, amelyhez a jóváhagyási eszközre van szükség. Először válaszolj `n` és erősítsd meg, hogy az
   eszköz nem fut le. Ezután kérdezz újra, és válaszolj `y`.
4. Futtasd az offline teszteket. Ezek az Azure használata nélkül ellenőrzik a jóváhagyási szabályokat.

## Más nyelvek

A Microsoft a következőkhöz tart fenn eszköztár-integrációkat: **Python és .NET** kizárólag, ezért ez a
lecke nem tartalmaz TypeScript-, Java- vagy Rust-példákat. Egy másik nyelvhez
egyszerű MCP Streamable HTTP-ügyfélre, saját Entra-bejelentkezésre
`https://ai.azure.com/.default`és a hosztolt ügynök saját megvalósítására lenne szükség a következőhöz:
futtatókörnyezeti szerződés
([Használj hosztolt ügynökkel rendelkező eszköztárat](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Más nyelvekhez készült példák tervben vannak. Az MCP-specifikációval való
tesztelésre `2026-07-28`várnak; a haladásról itt tájékozódhatsz:
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Takaríts el, amikor végeztél

Töröld, amit létrehoztál, hogy ne kelljen tovább fizetned érte. Használd az
[Azure Developer CLI-t](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` (1.25-ös vagy újabb verzióját) a `microsoft.foundry` bővítménnyel):

1. Állítsd le a helyi ügynököt (Ctrl+C billentyűkombinációval) és töröld a `.env`
   fájlt. Ha a Python-gazdagépet futtattad, annak helyi állapotmappáját is törölheted
   (`~/.agentserver/state_stores`, illetve a mappát itt: `AGENTSERVER_STATE_ROOT`).
2. Töröld az eszköztárat. Ezután a végpontja nem fog működni:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Ha az eszköztár deklarációja a `azure.yaml`, `azd deploy --all`
   fájlban található, az újra létrehozza; távolítsd el onnan `azure.yaml` is.
3. Töröld azokat a kapcsolatokat is, amelyeket kizárólag ehhez a leckéhez hoztál létre:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Ha a `azd` projektet ehhez a leckéhez hoztad létre a Foundryban, futtasd a `azd down` parancsot a
   mappából. Ez véglegesen törli a projekt erőforráscsoportját és annak
   minden tartalmát, ezért ne futtasd megosztott projekten. Ha egy
   meglévő **projektet** választottál, a `azd down` meghagyja a projektet, annak erőforráscsoportját
   és a telepített hosztolt ügynököket; a már szükségteleneket külön töröld
   külön (például a Foundry portálon).
5. Ha csak ehhez a leckéhez hoztál létre egy erőforráscsoportot, az Azure Portalon is törölheted
   ehelyett.

Lásd: [Erőforrások törlése](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Hibaelhárítás

| Jelenség | Ellenőrizendő |
| --- | --- |
| Az ügynök hiányzó beállításra utaló hibával kilép | Másold át a `.env.example` helyére `.env` az értékeket, és töltsd ki mindegyiket. |
| HTTP 401-es vagy 403-as válasz érkezik az eszköztártól | Jelentkezz be újra a `az login`segítségével, és ellenőrizd a projektben betöltött szerepkörödet. Lásd: [Az ügynök hitelesítése az eszköztárhoz](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Az ügynök elindul, de nincsenek eszközei | Ellenőrizd a `TOOLBOX_NAME` beállítást, valamint azt, hogy az alapértelmezett verzió tartalmaz-e eszközöket. Lásd: [Kapcsolat hibaelhárítása](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Nem jelenik meg jóváhagyási kérés | Az eszköz nincs megjelölve `require_approval=always` az ügynök által használt verzióban. Ellenőrizd a verziót, vagy rögzítsd azt. |
| A rendszer elutasítja a jóváhagyási választ | A hívó új beszélgetésben küldte el a választ, vagy ki volt kapcsolva a tárolás. Küldd el a `previous_response_id` segítségével, és ne állítsd be a `store` értékét erre: `false`. |
| A hívó kérdés nélkül elutasít | A bemenet nem interaktív (csővezetéken érkezik vagy CI-környezetben fut). Futtasd a hívót terminálban. |
| Egyéb probléma | Lásd: [a 3.16. lecke hibaelhárítási útmutatója](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) és [Hibaelhárítás](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Soha ne szerepeltess hozzáférési tokeneket a támogatási kérésekben. |

## Ellenőrizd a tudásodat

1. Egy eszköz meg van jelölve ezzel: `require_approval=always`. Mi akadályozza meg a nem jóváhagyott hívást?
   *A saját kódod: a hívó megkérdezi a felhasználót, és csak a kifejezett igenlés jelent jóváhagyást.
   Az eszköztár végpontja nem akadályozza meg a hívást.*
2. A hívó CI-környezetben fut, terminál nélkül. Mit tegyen a jóváhagyási ellenőrzés?
   *Utasítsa el a hívást.*
3. Létrehoztál egy eszköztár 3-as verzióját, de az ügynökök továbbra is a 2-es verziót használják. Miért?
   *A 3-as verzió nincs alapértelmezettként beállítva. Állítsd be alapértelmezettként, vagy rögzítsd az ügynököket a
   3-as verzió fejlesztői végpontjához.*
4. Mikor érdemes bekapcsolni az eszközkeresést? *Ha egy eszköztárban sok eszköz található (A tananyag
   10–15-nél több eszközt javasol).*

## Összefoglalás és következő lépés

Futtattál egy hosztolt ügynököt, amely egy Foundry-eszköztárból kapja az eszközeit, és
saját kódodban jóváhagyási ellenőrzést adtál hozzá, mert az eszköztár nem kényszeríti ki
`require_approval`a jóváhagyást. Azt is megismerted, hogyan rögzíthetsz verziókat, kereshetsz nagy eszköztárakban,
és hogyan jelentkezhetsz be egy felhasználó nevében. Ne felejts el [takarítani](#clean-up-when-you-finish),
majd térj vissza a [Speciális témák áttekintéséhez](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->