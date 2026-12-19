# A Skills, a Server Cards és az Events összehasonlítása

> Ez a lecke a következő célt veszi alapul: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

A Skills, a Server Cards és az Events hivatalos MCP-bővítmények. Mindhárom
a **béta**: "Valós használatuk üdvözlendő. A kompatibilitástörő változásokat dokumentáljuk.” Mindegyik
könnyen összetéveszthető azzal, ami nem, és egyik sem jogosít fel
semmilyen műveletre. Ez az oldal bemutatja, hogy melyik mit szabványosít, hogyan
működik a folyamata, és mit nem bizonyít.

Képzelj el egy szállodát. A Skill egy nyomtatott eljárás, amit a recepció ad
oda neked, az átadó recepció megjelölésével. A Server Card a kint elhelyezett tábla.
Az Event pedig olyan, mintha a recepció felhívná a szobádat, amikor megérkezik egy csomag. Előbb
elolvasnád az eljárást, mielőtt követed, ellenőriznéd a táblát a recepciósnál,
és még így is magad döntenéd el, hogy lemenj-e a csomagért.

A bővítmények alapértelmezés szerint ki vannak kapcsolva. A szerver egy bővítményt itt hirdet meg:
`server/discover`, és a kliens csak akkor használja, ha engedélyezi, és látja ezt a
A labor által rögzített Python SDK, `mcp==2.3.0`, nem tartalmaz beépített
támogatást a három közül egyikhez sem: a forráskód átvizsgálásakor nem található `skills/list`,
`skills/get`, `events/list`, `events/poll`sem `server-card`. Ezért ennek az oldalnak
az egyetlen futtatható része a Server Card választható feladat, amelyet a labor
kézzel valósít meg.

## Rövid áttekintés

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Bővítmény** | `io.modelcontextprotocol/skills` | MCP Server Card, médiatípus `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Állapot** | Béta, a célállapot még nincs megadva | Béta, a célállapot még nincs megadva | Béta, a célállapot még nincs megadva |
| **Béta címke a bővítmények áttekintőjében ettől a dátumtól:** | 2026-10-29 (a specifikáció is ekkor lépett át `specification/beta/` abba az állapotba) | 2026-10-29 | 2026-11-20 (a specifikáció 2026-11-19-én került be béta állapotban) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), végleges. Megnyitva: 2026-04-23, egyesítve: 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), végleges. Megnyitva: 2026-01-21, egyesítve: 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), végleges. Megnyitva: 2026-10-05, egyesítve: 2026-11-19. |
| **Mit szabványosít** | Agent Skills kiszolgálása MCP-n keresztül: `skills/list`, `skills/get`, opcionális `resources/directory/read`, valamint egy skill-bejegyzés frontmatterrel és fájlkivonatok jegyzékével. A fájlok olvasása a következővel történik: `resources/read`. | Egy JSON-dokumentum, amely leírja egy szerver identitását és kapcsolati adatait, mielőtt csatlakozol hozzá; az AI Catalogban található itt: `/.well-known/ai-catalog.json` | Feliratkozás upstream eseményekre argumentumokkal: `events/list`, majd lekérdezés (`events/poll`), push (`events/stream`)vagy webhookos (`events/subscribe`) kézbesítés folytatható kurzorral |
| **Ki szolgáltatja** | Egy csatlakoztatott MCP-szerver az MCP-kapcsolaton keresztül | A szerver üzemeltetője egy HTTP-originről. Egy katalógus más domaineken lévő kártyákra is mutathat. | Egy csatlakoztatott MCP-szerver, amely egy upstream rendszert, például levelezőrendszert vagy incidenskezelőt kapcsol össze |
| **Mikor olvasod** | Miután a `server/discover` meghirdette a bővítményt, amikor a host összeállítja a skill-listát, vagy a modell, illetve a felhasználó kiválaszt egy skillt | Mielőtt csatlakozol egy távoli HTTP-szerverhez, például a kapcsolat beállításához | Miután a `server/discover` meghirdette a bővítményt, amikor feliratkozol, és minden alkalommal, amikor esemény érkezik |
| **Mit nem bizonyít** | Azt, hogy a skill biztonságos, vagy attól származik, akit gondolsz. A kivonatok azt bizonyítják, hogy a fájl megegyezik a bejegyzésben szereplővel, nem azt, hogy bármelyik megbízható. A skill neve nem jelent szerzőséget vagy jóváhagyást. | Semmi hiteleset. A kliensek NEM tekinthetik a kártya tartalmát hitelesnek biztonsági vagy hozzáférés-vezérlési döntésekhez. A bővítmény támogatása felhasználónként eltérhet. A kártya nem sorol fel eszközöket. | Azt, hogy a hasznos adat igaz vagy biztonságos. A hasznos adatok nem megbízhatók, akárcsak az eszközök eredményei. Egy esemény fogadása soha nem jogosítja fel az agentet a cselekvésre. |
| **Nem azonos ezekkel:** | A gyártói skillek, például a [Microsoft Foundry-agentekben használt skillek (előzetes verziója)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), amelyeket az adott terméken belül készítesz és verziózol. A helyi fájlrendszerben tárolt skillek, amelyeket a hostok NEM engedhetnek MCP-n keresztül szolgáltatott skillnek álcázni. Egy eszköz, amely a szerveren fut, nem pedig a modellt utasítja. | Egy regisztrációs jegyzék `server.json`, amelybe a közzétevő hitelesített névtér alatt küldi be az elemet az MCP Registrybe. `server/discover`, amely élő és kapcsolatonként változik. A felhasználónkénti katalógus az általad meghívható eszközökről. | `notifications/tools/list_changed` és a `list_changed` család többi tagja, amelyek csupán azt jelzik, hogy egy lista megváltozott; nem tartalmaznak argumentumokat, hasznos adatot vagy kurzort. `notifications/resources/updated`. A Tasks, amelyek egy, a kliens által indított műveletet követnek nyomon. |
| **Támogatás a következőben: `mcp==2.3.0`** | Nincs | Nincs. Ez a labor saját kóddal tölti le és ellenőrzi a kártyákat. | Nincs |
| **Ebben a laborban** | Összehasonlítva, nem futtatva | A [béta, választható feladat](README.md#elective-check-a-server-card-against-serverdiscover) | Összehasonlítva, nem futtatva |

A regisztrációs jegyzék bejegyzését, a Server Cardot, `server/discover`és az `tools/list`
egymás mellett lásd itt:
[Négy módja egy szerver megismerésének](README.md#four-ways-to-learn-about-a-server).

## Originhez kötött Skills-felderítés

Egy skill identitását annak a címkepárnak az együttese adja, amelyet a host a kiszolgáló szerverhez rendel,
és a skill URI-ja. Két szerver is kiszolgálhatja ugyanazt a
`skill://refunds/SKILL.md`URI-t, de ezek egymástól független skillek.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. A szerver a következőket deklarálja: `resources` és `io.modelcontextprotocol/skills` a
   `server/discover`A kliensek a következőket hívják meg: `skills/list` és `skills/get` csak azután, hogy
   látták ezt a deklarációt.
2. `skills/list` minden skill frontmatterét és fájljainak teljes jegyzékét adja vissza,
   a fájlok SHA-256-kivonatával és méretével együtt. Ha a hostnak csak egy URI-ja van, a
   `skills/get` csak azt az egy bejegyzést adja vissza. Az ismeretlen URI válasza: `-32602`.
3. Amikor a host beolvas egy jegyzékben szereplő fájlt, ELLENŐRIZNIE KELL annak méretét és kivonatát, és
   NEM HASZNÁLHAT olyan tartalmat, amely nem egyezik. Össze is KELL hasonlítania a
   `SKILL.md` frontmattert a bejegyzéssel.
4. A hostoknak a modellszövegkörnyezetbe kerüléskor meg kell jelölniük a skill tartalmának eredeti szerverét,
   és a szervereket a host által hozzárendelt címkével KELL azonosítaniuk,
   nem pedig a következővel: `serverInfo.name`.
5. Ha egy host jóváhagyást őriz meg, azt hozzá KELL kötnie a bejegyzés összes `uri` és
   `digest` eleméhez. Az értékek bármilyen eltérése visszavonja a jóváhagyást, és
   a hostnak újra engedélyt KELL kérnie a betöltés vagy végrehajtás előtt.

A felderítés nem jelent engedélyt. A hostoknak a skill tartalmát nem megbízható bemenetként KELL kezelniük,
és NEM SZABAD nagyobb tekintélyűnek tekinteniük más kontextusnál. A hostoldali kód
végrehajtásához és a `allowed-tools` mezőhöz minden skill esetén kifejezett jóváhagyás szükséges. A
specifikáció lehetővé teszi, hogy a hostok magát a betöltést is jóváhagyáshoz kössék; ebben a laborban az a gyakorlat, hogy
ezt tesszük, és újra engedélyt kérünk, valahányszor megváltozik a jegyzék.

A [Skills választható feladat](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
minden számozott lépést rögzített pillanatképek alapján ellenőriz a következőben:
`SkillsElectiveTests` itt:
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
Ebben a laborban nincs élő `skills/list` szerver.

## Nyilvános Server Card lekérése

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. A doménszintű felderítést végző klienseknek meg KELL próbálniuk a következőt:
   `/.well-known/ai-catalog.json`.
2. Egy Server Card bejegyzés tartalmaz egy `identifier`értéket, egy `type` értéket
   `application/mcp-server-card+json`és pontosan egyet a következők közül: `url` vagy `data`.
3. A kliensnek a következőt KELL küldenie: `Accept: application/mcp-server-card+json` amikor
   megkapja a kártyát. A szerver a kártyáját itt tárolhatja:
   `<streamable-http-url>/server-card`.
4. Az éles környezetben kiszolgált kártyáknak HTTPS-t KELL használniuk. A HTTP csak helyi fejlesztésre való,
   ezért marad a választható feladat a következőn: `127.0.0.1`.
5. A klienseknek ellenőrizniük KELL a kártya állításait az élő kapcsolattal szemben, és
   ellentmondás esetén előnyben kell részesíteniük a futásidejű értékeket. A kliensek NEM tekinthetik a kártya
   tartalmát hitelesnek biztonsági vagy hozzáférés-vezérlési döntésekhez.

A felderítés nem jelent engedélyt. A kártya nyilvános, előzetes leírás. Nem
sorolja fel az eszközöket, nem felhasználónkénti, és a bővítménytámogatásról
a következőben állapodnak meg: `server/discover`.

## Upstream Events kézbesítése

Ez a folyamat a lekérdezéses kézbesítést mutatja be. A push és a webhook ugyanilyen
esemény-előfordulási formát használ.

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. A kliens NEM KÜLDHET `events/*` kéréseket olyan szervernek, amely nem
   hirdette meg a bővítményt.
2. `events/list` leírja az egyes eseménytípusokat. A kliens egy névvel
   és argumentumokkal iratkozik fel, a `null` kurzor pedig azt jelenti: „innentől kezdve”.
3. Minden esemény-előfordulás egy `{eventId, name, timestamp, data, cursor}`érték. A kliens
   eltárolja a kurzort, és onnan folytatja.
4. `truncated: true` azt jelenti, hogy események maradhattak ki. A klienseknek ezt résként KELL kezelniük, és el kell menteniük
   az új kurzort.
5. A hasznos adatokat ugyanolyan körültekintően KELL kezelni, mint az eszközök eredményeit, a
   klienseknek pedig fertőtleníteniük vagy sandboxba helyezniük KELL őket, mielőtt eljutnak a modellhez.

A felderítés nem jelent engedélyt. Egy esemény fogadása nem jogosítja fel az agentet a
cselekvésre. Az ezt követő eszközhívásai a szokásos MCP-hitelesítésen mennek keresztül, és egy
ehhez a laborhoz hasonló hostban ugyanazon az eszközjóváhagyási kapun is át kell jutniuk.

> [!NOTE]
> Ez a három folyamat béta állapotú és választható. A labor elvégzéséhez nincs szükséged rájuk. Ellenőrizd a
> bővítmények [áttekintőjét](https://modelcontextprotocol.io/extensions/overview)
> az aktuális állapotért, mielőtt bármelyikre építenél.

## Források és eredetük

Állapotok és az állapotok dátumai:

- [A bővítmények áttekintője](https://modelcontextprotocol.io/extensions/overview),
  az egyes állapotcímkék és a béta leírásának forrása. Az előzményekben
  `modelcontextprotocol/modelcontextprotocol` találhatók a címkék dátumai:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills és Server
  Cards) és `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  „A Skills specifikáció áthelyezése a specifikáció/béta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  „Az Events bővítmény specifikációjának hozzáadása béta állapotban”, 2026-11-19.
- A SEP-ek pull requestjeinek dátumai a GitHubról származnak:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  és [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Folyamatok és szabályok:

- Skills:
  [áttekintés](https://modelcontextprotocol.io/extensions/skills/overview) és
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (képesség-egyeztetés, L35-67; skill URI-k, L196-205; integritás, L476-512;
  biztonsági megfontolások, L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) és
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (jól ismert URI, L20-31; katalógusbejegyzések, L33-43; kliensfolyamat, L102-126;
  konzisztencia, L146-179; kiszolgálási hely, L181-200; átviteli biztonság,
  L287-290).
- Events:
  [áttekintés](https://modelcontextprotocol.io/extensions/events/overview) és
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (bevezetés, L11-17; tartalékmegoldás, L78; lekérdezési kurzor, L281; hézagok, L689;
  nem megbízható hasznos adatok, L823-831; hitelesítés, L837-843).
- Gyártói skillek:
  [Skillek használata Microsoft Foundry-agentekkel (előzetes verzió)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  NEM ELLENŐRZÖTT, hogy ez a funkció képes-e MCP-n keresztül szolgáltatott skilleket használni.
- SDK-támogatás: a telepített `mcp==2.3.0` csomagban a következő metódus
  neveire és bővítményazonosítókra keresve nem volt találat.

Vissza a [laborhoz](README.md) vagy a [közösségi közreműködésekhez](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->