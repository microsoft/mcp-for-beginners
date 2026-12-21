# MCP-szójegyzék

Ha egy kifejezés ismeretlen, használd ezt a szójegyzéket, majd térj vissza a
[tanulási útmutatóhoz](../study_guide.md) vagy a [bevezetőhöz](./README.md).
A meghatározások az MCP-t írják le, nem egy adott gazdaalkalmazás felületét.
Az utolsó három bejegyzés a Microsoft Foundry termékeinek és egy kurzusmintának a nevét tartalmazza.

Ez a lecke a következőhöz készült: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Az alábbi protokollhivatkozásokat 2026. december 3-án ellenőriztük.

## Kifejezés keresése

[MCP](#model-context-protocol-mcp), [Gazda](#host), [Kliens](#client),
[Kiszolgáló](#server), [LLM](#large-language-model-llm), [Ügynök](#agent),
[Eszköz](#tool), [Erőforrás](#resource), [Prompt](#prompt),
[Kontextus](#context), [Átvitel](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Séma](#schema), [SDK](#software-development-kit-sdk),
[Felderítés](#discovery), [Képesség](#capability),
[Kérés metaadatai](#request-metadata), [Eredménytípus](#result-type),
[Állapot nélküli](#stateless), [Adatkérés](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Bővítmény](#extension),
[Feladat](#task), [Hitelesítés](#authentication),
[Engedélyezés](#authorization), [OAuth](#oauth), [Token](#access-token),
[Hatókör](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Promptinjekció](#prompt-injection), [Eszközannotáció](#tool-annotation),
[Lapozás](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Beágyazás](#embedding), [Gyökerek](#roots), [Mintavételezés](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[MCP-híd](#mcp-bridge)

## Model Context Protocol (MCP)

Nyílt protokoll, amely lehetővé teszi a kontextus cseréjét és képességek meghívását a következők között:
alkalmazások és kiszolgálók. Az MCP szabványosítja a kliens és a/kiszolgáló közötti határt, nem pedig azt az
API-t, amellyel egy modellt hívunk meg. Kezdd a [bevezetővel](./README.md).

## Gazda

Az alkalmazás, amely összehangolja a felhasználói felületet, a modellekhez való hozzáférést, az engedélyeket
és az MCP-klienseket. Például egy szerkesztő is lehet gazda. A gazda dönti el, hogy
elküldjön-e egy modell által javasolt eszközhívást; maga a modell nem MCP-kliens.

## Kliens

A gazda által létrehozott protokoll-összetevő, amely kommunikál egy MCP-kiszolgálóval.
Egy gazda több klienst is kezelhet, amelyek mindegyike más-más kiszolgálóhoz kapcsolódik.
A különbségről itt tanulhatsz: [alapfogalmak](../01-CoreConcepts/README.md).

## Kiszolgáló

Helyi folyamat vagy távoli szolgáltatás, amely MCP-képességeket, például eszközöket, erőforrásokat
és promptokat tesz elérhetővé. Egy számológépkiszolgáló kínálhat egy `add` eszközt anélkül, hogy
LLM-et futtatna. Próbáld ki az [első kiszolgálót](../03-GettingStarted/01-first-server/README.md).

## Nagy nyelvi modell (LLM)

Nyelvet feldolgozó és létrehozó modell. Egy alkalmazás eszközleírásokat adhat az LLM-nek,
és megkérheti, hogy javasoljon hívásokat. A végrehajtást és azt, hogy milyen eredmények jutnak el a modellhez,
továbbra is az alkalmazás szabályozza.

## Ügynök

Olyan alkalmazás-munkafolyamat, amely modell segítségével választ műveleteket egy cél elérése érdekében.
Az ügynök használhat MCP-eszközöket, az MCP azonban nem határozza meg a tervezési ciklusát, és
nem ad neki automatikusan engedélyt a cselekvésre.

## Eszköz

Névvel ellátott művelet, amelyet a kliens strukturált argumentumokkal hívhat meg, például
`add(a, b)` vagy dokumentumkeresésre. Az eszközöknek lehetnek mellékhatásaik. A bemeneti séma
leírja az érvényes argumentumokat, de nem ad engedélyt a végrehajtásukra.

## Erőforrás

A kiszolgáló által URI-n keresztül közzétett adat, például egy dokumentum vagy adatbázisséma.
Az erőforrássablon paramétereket tartalmazó URI-k egy csoportját írja le. Egy erőforrás URI-jának ismerete
nem biztosít hozzáférést az erőforrás tartalmához.

## Prompt

A hétköznapi MI-használatban a modellnek adott bemenet vagy utasítás. Az **MCP-prompt**
a kiszolgáló által biztosított, újra felhasználható üzenetsablon, amelyet a kliens lekérhet,
esetleg argumentumokkal. A prompt lekérése önmagában nem hív meg modellt.
Hasonlítsd össze ezeket: [eszközök, erőforrások és promptok](../04-PracticalImplementation/README.md).

## Kontextus

A modellnek vagy alkalmazásnak egy feladat elvégzéséhez megadott információ, például egy
dokumentumrészlet vagy egy eszköz eredménye. A kontextum nem automatikusan megbízható, és
nem írja felül az engedélyeket. Fedezd fel a
[kifejezett kontextust](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Átvitel

A protokollüzeneteket továbbító mechanizmus. Az MCP stdio- és Streamable
HTTP-kötéseket definiál; mindkettő ugyanazt az alapvető üzenetjelentést hordozza. Lásd a hivatalos
[áttekintést az átviteli módokról](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

A szabványos bemenet és kimenet, amellyel üzeneteket lehet cserélni egy
kliens által indított alfolyamattal. A diagnosztikai naplókat a szabványos hibakimenetre küldd, (`stderr`),
ne a protokoll szabványos kimenetére (`stdout`). Próbáld ki a
[stdio-leckét](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

Az MCP szabványos HTTP-átviteli módja. Minden üzenet egy HTTP POST-kérés az MCP
végpontjára; a válasz lehet JSON vagy egy kéréshez kötött SSE-adatfolyam. Ehhez nem
szükséges MCP-protokoll-munkamenet. Próbáld ki a
[HTTP-adatfolyamot](../03-GettingStarted/06-http-streaming/README.md).

## Kiszolgáló által küldött események (SSE)

HTTP-válaszformátum, amellyel a kiszolgáló eseményeket továbbíthat. A Streamable HTTP
használhat SSE-keretezést; ez nem azonos az elavult HTTP+SSE átviteli móddal.
Az SSE-válasz nem bizonyítja, hogy egy modell generált szöveget streamel.

## JSON-RPC

Strukturált üzenetformátum kérésekhez, válaszokhoz, hibákhoz és értesítésekhez.
Az MCP a JSON-RPC 2.0-t használja. A kérés azonosítót tartalmaz, így hozzá lehet rendelni a választ; egy
értesítés nem kér választ.

## Séma

Adatszerkezet géppel olvasható leírása. Az eszközök bemeneti sémái a JSON Schema segítségével írják le
az argumentumokat, például a kötelező tulajdonságokat és a szám típusú értékeket.
Az érvényesítés az adatok alakját ellenőrzi, nem azt, hogy a művelet engedélyezett-e.

## Szoftverfejlesztői készlet (SDK)

Könyvtár és a hozzá tartozó eszközök, amelyekkel egy adott programozási nyelven kliens vagy kiszolgáló valósítható meg.
Az SDK-csomagok verziói és az MCP-specifikáció revíziói
különböző azonosítók. Ellenőrizd külön a példa függőségeit és az általa támogatott
protokollrevíziót a [Kezdő lépések](../03-GettingStarted/README.md).

## Felderítés

A kiszolgáló által meghirdetett verziók és képességek megkeresése a
`server/discover`segítségével. A felderítés nem hitelesítés, és a támogatás meghirdetése nem jelent
engedélyt egy eszköz meghívására. Lásd:
[kiszolgáló felderítése](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Képesség

Annak deklarálása, hogy a kliens vagy a kiszolgáló támogat egy funkciót. A kliensek minden kérésben megadják
a képességeiket; a kiszolgálók a felderítés során hirdetik meg a sajátjaikat.
Egy opcionális funkció használatához mindkét oldalon támogatásra van szükség.
Lásd a hivatalos [architektúraleírást](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Kérés metaadatai

A kérésben továbbított protokollinformáció, beleértve a `_meta` mezőket, például a
verziót és a kliens képességeit. A Streamable HTTP bizonyos mezőket a fejlécekben is továbbít.
A metaadat nem igazolja a hívó fél személyazonosságát.

## Eredménytípus

A `resultType` mező, amely meghatározza a sikeres protokolleredmény típusát,
például `complete` vagy `input_required`. A JSON-RPC-hiba különálló hibaválasz,
nem sikeres eredmény. Tudj meg többet a
[protokollfunkciókról szóló leckében](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Állapot nélküli

Minden protokollkérés önálló, nem támaszkodik korábbi inicializálási kézfogásra vagy protokoll-munkamenetre.
Az alkalmazások ettől még kezelhetnek kifejezetten állapotot, például engedélyezett azonosítók révén. Az állapot nélküli
működés nem jelenti azt, hogy minden művelet megismételhető vagy biztonságosan újrapróbálható.
művelet megismételhető vagy biztonságosan újrapróbálható.

## Adatkérés

Olyan módszer, amellyel a kiszolgáló további felhasználói adatokat kérhet egy válasz részeként.
A gazda megjeleníti a kérést, és begyűjti a jóváhagyott adatokat. A jelenlegi
protokollban ez az MRTR-mintát használja, nem kéretlen kiszolgálói visszahívást.

## Több oda-vissza fordulós kérések (MRTR)

Olyan minta, amelyben a kiszolgáló ezt adja vissza: `input_required`, a kliens pedig megszerzi a
kért adatokat, majd megismétli a műveletet adatválaszokkal
és átlátszatlan kérésállapottal. Az új kérést továbbra is engedélyezni kell.
Lásd a hivatalos [MRTR-meghatározást](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Bővítmény

Az MCP-hez opcionálisan hozzáadható funkció, amelyhez kifejezett képességtámogatás szükséges.
A bővítmények nem érhetők el automatikusan minden gazdánál vagy kiszolgálónál.
Például a Tasks és az MCP Apps; lásd a
[specifikáció áttekintését](https://modelcontextprotocol.io/specification/2026-07-28).

## Feladat

Az opcionális Tasks bővítményben egy hosszú ideig futó műveletet jelölő
azonosító, amellyel a kliens ellenőrizheti az előrehaladást és lekérheti az eredményt.
Ez nem azonos egy szokásos eszközhívással vagy egy tananyagban szereplő gyakorlattal.
Olvasd el az [alapfogalmakat](../01-CoreConcepts/README.md) a bővítmény használata előtt.

## Hitelesítés

Annak megállapítása, hogy ki vagy mi küld egy kérést. Például egy hitelesítő adat
érvényesítésével azonosítható a hívó fél. Ez eltér annak eldöntésétől, hogy az adott
azonosító milyen konkrét műveleteket végezhet el.

## Engedélyezés

Annak eldöntése, hogy egy hitelesített hívó fél mihez férhet hozzá, illetve mit tehet. Minden
műveletre és kért erőforrásra alkalmazd, ne csak a kapcsolat felépítésekor.
Kezdd az [MCP biztonságával](../02-Security/README.md).

## OAuth

Delegált hozzáférést biztosító keretrendszer, amely hozzáférési tokeneket használ. Az MCP HTTP-alapú
engedélyezési folyamatában az MCP-kiszolgáló védett erőforrás-kiszolgáló, az MCP
kliens pedig az engedélyezési kiszolgálótól szerez tokeneket. Az OAuth önmagában nem felhasználói
bejelentkezési protokoll; az OpenID Connect identitásréteget ad hozzá.
Lásd: [MCP-engedélyezés](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
és az [OAuth-gyakorlat](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Hozzáférési token

A védett szolgáltatásnak bemutatott hitelesítő adat. A kiszolgálónak ellenőriznie kell a
tokent, többek között a kibocsátóját, a kívánt célközönségét, a lejáratát és az alkalmazandó
engedélyeket. Soha ne naplózz tokeneket, és ne továbbíts egy szolgáltatásnak szánt tokent
egy másik szolgáltatásnak kerülő megoldásként.

## Hatókör

Az engedélyezési folyamat során kért vagy megadott, névvel ellátott engedély.
A hatókör korlátozza a hozzáférést, de nem helyettesíti az adott adatokra vagy
műveletre vonatkozó ellenőrzéseket. Csak a szükséges engedélyeket kérd.

## Bizonyítékkulcs a kódváltáshoz (PKCE)

OAuth-védelem, amely az engedélyezési kód beváltását egy, a kliens által létrehozott
titkos értékhez, az úgynevezett kódellenőrzőhöz köti. Az engedélyezési kérés egy
származtatott kihívást küld; a tokenkérés a kódellenőrző ismeretét bizonyítja.
Az MCP engedélyezése az S256 kihívási módszert használja.

## JSON Web Token (JWT)

Állítások megjelenítésére szolgáló formátum, amelyet gyakran hozzáférési tokenekhez használnak. Az aláírt JWT
nem megbízható pusztán azért, mert dekódolható: elfogadása előtt ellenőrizd az aláírását, a kibocsátóját,
a célközönségét, a lejáratát és az alkalmazandó engedélyeket.
Lásd: [egyszerű hitelesítés](../03-GettingStarted/11-simple-auth/README.md).

## Ügyfél-azonosító metaadatdokumentum (CIMD)

OAuth-ügyfél metaadatdokumentuma, amelyet HTTPS-URL-cím használatával kérnek le ügyfél-azonosítóként.
Az engedélyezési kiszolgáló ellenőrzi a dokumentumot és a benne regisztrált átirányítási
címeket. A dokumentum leír egy klienst, de nem biztosít hozzáférést az adatokhoz.
Lásd: [MCP-engedélyezés](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Dinamikus ügyfélregisztráció (DCR)

OAuth-mechanizmus ügyfelek programozott regisztrálására. A DCR az MCP 2026-07-28 verziójában elavult;
az új integrációkhoz az ügyfél-azonosító metaadatdokumentumokat
vagy az előzetes regisztrációt célszerű használni. Az
[összehasonlító példa](../02-Security/samples/cimd-dcr-auth/README.md)
tanulási célból megtart egy régi megoldást, de új munkához nem ez az alapértelmezett.

## Promptinjekció

Nem megbízható tartalom, amely megpróbálja eltéríteni a modellt vagy az alkalmazást a
szándékolt utasításoktól. Egy lekért oldal vagy eszköz eredménye is tartalmazhat ilyen
tartalmat. A külső szöveget adatként kezeld, az engedélyeket pedig a modellen kívül érvényesítsd.
Fedezd fel a [biztonsági vezérlőket](../02-Security/mcp-security-controls.md).

## Eszközannotáció

Az eszközre vonatkozó metaadat-tippek, például a következők: `readOnlyHint`, `destructiveHint`, vagy
`idempotentHint`. A tippek segítenek a kliensnek a hívások ismertetésében vagy kezelésében; nem jelentenek
biztonsági érvényesítést, és nem bizonyítják, hogy egy eszköz biztonságos.

## Lapozás

Egy lista korlátozott részének visszaadása kurzorral, amely a következő oldal lekérésére szolgál.
Korlátozza a válasz méretét, és lehetővé teszi, hogy a kliensek tudatosan kérjék le a többi elemet.
Próbáld ki a [lapozást](../04-PracticalImplementation/pagination/README.md).

## Visszakereséssel bővített generálás (RAG)

Olyan alkalmazásminta, amely releváns információkat keres vissza, és azokat egy
modellnek adja át a válasz generálása előtt. Az MCP visszakeresési eszközöket vagy adatokat tehet elérhetővé,
de nem határozza meg és nem garantálja egy RAG-folyamat minőségét.
Fedezd fel az [adatbázis- és RAG-laborokat](../11-MCPServerHandsOnLabs/README.md).

## Beágyazás

A tartalom numerikus reprezentációja, amelyet például hasonlósági
kereséshez használnak. A hasonlóság nem bizonyítja, hogy az eredmény helyes, vagy hogy jogosult vagy hozzáférni.
Próbáld ki a [szemantikus keresést](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

Elavult MCP-funkció releváns fájlrendszer-helyek leírására.
A Roots tájékoztató jellegű volt, nem hozzáférés-vezérlési határ. Új fejlesztésekhez a jóváhagyott útvonalakat
eszközargumentumokon, erőforrás-URI-kon vagy szerverkonfiguráción keresztül add át,
és a hozzáférést ettől függetlenül érvényesítsd.

## Sampling

Elavult MCP-funkció, amelyen keresztül egy szerver modellgenerálást kérhetett
egy klienstől. Ez nem jelenti azt, hogy az általános modellgenerálás elavult.
Új szerveroldali integrációkhoz használj kifejezetten engedélyezett modell-szolgáltatói
API-t; lásd: [közvetlen generálás a szolgáltatón keresztül](../05-AdvancedTopics/mcp-sampling/README.md).
A hivatalos [elavulási nyilvántartás](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
megkülönbözteti az elavult funkciókat az eltávolítottaktól.

## Foundry Toolkit

A Microsoft Foundry Toolkit for Visual Studio Code egy bővítmény ügynökök,
modellek és MCP-szerverek létrehozásához és teszteléséhez a szerkesztőben. Ez egy
fejlesztőeszköz, nem MCP-végpont, bár létrehozhat kezdő kódvázakat
egy [Foundry Toolbox](#foundry-toolbox). Nem [MCP-híd](#mcp-bridge).
Próbáld ki a [Foundry Toolkit leckét](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
vagy olvasd el a [Learn áttekintőjét](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Felügyelt MCP-végpont egy Microsoft Foundry-projektben. Egyetlen végpontot biztosít az ügynököknek
számos eszközhöz, például MCP-szerverekhez, OpenAPI-hoz, A2A-hoz és webes kereséshez,
és Azure (fizetős erőforrásokra)van szüksége. Egy eszköz megjelölése `require_approval=always`
nem akadályozza meg a `tools/call`műveletet; az ügynök kódjának előbb engedélyt kell kérnie a felhasználótól.
Az MCP 2026-07-28-as verziójával való kompatibilitást nem teszteltük
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Hasonlítsd össze a [Foundry Toolkitet](#foundry-toolkit) és az [MCP-hidat](#mcp-bridge), vagy
olvasd el a [Toolbox áttekintőjét](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP-híd

Ebben a kurzusban olyan gazdakódot jelent, amely egy MCP-szerver eszközeit függvényeszközként kínálja fel egy Foundry-ügynöknek.
A gazda ellenőrzi az engedélyezési listát, minden hívás jóváhagyását kéri tőled,
MCP-klienssel futtatja, majd visszaadja az eredményt. Ez egy kurzusban bemutatott
minta, nem Microsoft-termék, és különbözik a következőtől:
[Foundry Toolbox](#foundry-toolbox) és a [Foundry Toolkit](#foundry-toolkit).
Lásd: [5.13. lecke](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
és a [Foundry függvényhívás](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Tanulj tovább

Térj vissza az [öt szakaszból álló tanulási útvonalhoz](../study_guide.md#five-stage-learning-path)
vagy a [alapfogalmakhoz](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->