# Transport átalakítása az MCP megváltoztatása nélkül

Ez a lecke a [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Használja a Pythont **3.13.17** és a hivatalos `mcp` SDK-t **2.3.0**, a következőben rögzítve:
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. szakasz · Haladó · Becsült idő: 60–120 perc**, a beállítás, a letöltések
és a felhő-erőforrások létrehozásának idejét nem számítva. Végezze el a [09. modult](../../09-CaseStudy/README.md)
és készítse elő a [helyi tesztkörnyezetet](../README.md#run-and-validate).
A transzport MCP-üzeneteket továbbít az ügyfél és a szerver között.
A mérgezett üzenet feldolgozása ismételten meghiúsul, ezért tudatos
kezelési szabályt igényel a végtelen újrapróbálkozási ciklus helyett.
Az idempotens művelet megismételhető anélkül, hogy további hatást váltana ki.
Szerver által küldött események (SSE) az a mód, ahogyan a szerver eseményeket küldhet HTTP-n keresztül.
A JSON-RPC a kérésekhez és válaszokhoz használt üzenetformátum.
A több oda-vissza fordulós kérés (MRTR) lehetővé teszi a szerver számára, hogy bemenetet kérjen, mielőtt az ügyfél
a válasszal újrapróbálkozik a művelettel.

## Tanulási célok

- Válassza külön a JSON-RPC/és az MCP szemantikáját a transzport kézbesítési mechanizmusától.
- Valósítson meg korlátozott sorokat, válaszkorrelációt és takarítást a megszakítás után.
- Őrizze meg a kérésenkénti metaadatokat és a jelenlegi felderítési viselkedést.
- Értékelje az Event Grid- és/Event Hubs-terveket SDK-felületek kitalálása nélkül.
- Ha egy együttműködőképes ügyfélnek kell csatlakoznia, részesítse előnyben a szabványos transzportokat.

## A példa futtatása

A [sortranszport](../../../../05-AdvancedTopics/samples/queue_transport.py) az adapter határát szemlélteti.
Nyilvános, alacsony szintű `Server` visszahívásokat,
a hivatalos SDK memóriastreamjeit és `ClientSession`.

A `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

sorpélda felsorol egy `echo` eszközt, és kiírja `Bounded queue transport`.
A tesztek összegzik a sikeres és sikertelen futások/eredményét. Ha a `mcp` nem importálható, aktiválja
a környezetet a [modul beállításából](../README.md#run-and-validate).

Két korlátozott, együzenetes sor továbbít `SessionMessage` objektumokat az
ügyfél és a szerver között. Az SDK kezeli a kérésazonosítókat, a felderítést, a verziómetaadatokat,
a sémákat és a válaszburkokat. Az adapter feladatcsoportban indítja el a szervert,
majd megszakítja és bevárja/azt, amikor a kapcsolat bezárul. A hasznos adatok ellenőrzése
1000 karakterre korlátozza a visszhangozandó bemenetet.

Ez egy **folyamaton belüli, oktatási célú transzport,**, nem közvetítői vezetékes formátum,
tartós sor vagy elosztott hitelesítési mechanizmus. Nem állítja, hogy
kapcsolódik az Event Gridhez, az Event Hubshoz, a Kafkához vagy a Pulsarhoz. Egy valódi hálózati adapternek
önállóan kell szerializálnia és ellenőriznie a kereteket, valamint hitelesítenie a partnereit.

## A jelenlegi szerződés megőrzése

Minden kérés önálló; a felderítés nem hoz létre munkamenetet.
Használja a `server/discover`értéket, a kérésenkénti verziót és az ügyfél képességeit, valamint az eredményeknél a
`resultType` értéket. A stabil listák tartalmazzák az aktuális gyorsítótárra vonatkozó utalásokat. Tartsa külön a
transzport üzenetazonosítóját és a JSON-RPC kérésazonosítóját.

A kéréshez tartozó előrehaladási és diagnosztikai értesítéseket az
eredeti művelethez rendelje. Adja vissza az MRTR `input_required` eredményeket, és dolgozza fel az
ügyfél újrapróbálkozását ahelyett, hogy kéretlen fordított RPC-hívásokat kezdeményezne. Ellenőrizzen minden
folytatási állapotot, és ne következtessen jogosultságra a sorpartícióból.

A tartós közvetítő legalább egyszeri kézbesítése nem tesz egy mellékhatással járó eszközt
pontosan egyszer végrehajthatóvá. Határozza meg az alkalmazásszintű idempotenciát, a duplikátumok kiszűrését, a korlátozott
megőrzést, a határidőket, a megszakítást és a mérgezett üzenetek kezelését. Az újrakézbesítés
egy bizonytalan kimenetel után nem hajthat végre észrevétlenül kétszer egy fizetős műveletet.

## Szabványos HTTP-alternatíva

A [HTTP-példa](../../../../05-AdvancedTopics/samples/http_server.py) a hivatalos Streamable HTTP
transzportot és a visszacsatolási címen végzett Host/és Origin-ellenőrzéseket használja. Futtassa a modul könyvtárából:

```powershell
python samples\http_server.py
```

A jelenlegi POST-kérések a következőket tartalmazzák: `Mcp-Method` és `Mcp-Name` ahol szükséges.
`MCP-Protocol-Version` A fejléc és a törzs metaadatainak egyezniük kell. A GET-folyamok, az SSE-események
azonosítói, `Last-Event-ID` az újrakézbesítés és a protokoll munkamenet-fejlécei nem részei
a jelenlegi transzportnak. A hosszan fennálló változásértesítésekhez külön engedélyezett
`subscriptions/listen` POST-folyamot használ.

A helyi aritmetikai szerver szándékosan nem hitelesít, és nem tartalmaz
védett adatokat. Használja az [OAuth-példát](../mcp-oauth2-demo/README.md) mielőtt
védett távoli üzembe helyezést tervezne.

## Tervezési feladat az Event Gridhez és az Event Hubshoz

Tartson fenn egy szabványos MCP-végpontot a peremhálózaton, a közvetítőt pedig egy eszköz mögött használja,
kivéve, ha az ügyfél és a szerver szándékosan ugyanazt az egyéni
transzportot valósítja meg. Ez megőrzi az ügyfelek közötti együttműködőképességet, és elkülöníti a közvetítő
kézbesítési szemantikáját a protokoll viselkedésétől.

Az Event Grid esetében döntse el, hogyan igazolja vissza egy webhook az átvételt az eszköz
befejezésétől elkülönítve, hogyan észleli a duplikált eseményeket, és hol lehet
lekérni a választ. Az Event Hubs esetében határozza meg a partíciókulcsokat, a fogyasztói ellenőrzőpontokat,
a sorrendet és a megőrzést. Mindkét tervben használjon felügyelt hitelesítő adatokat, a legkisebb szükséges
jogosultság elvét, titkosítást, biztonságos telemetriát és műveletenkénti jogosultság-ellenőrzést.

Tesztelje a sorrenden kívüli kézbesítést, a duplikált kézbesítést, a túlméretes üzeneteket,
a megszakítást, a lejárt kéréseket és az elveszett válaszokat. Mérje a késleltetést és a sor
mélységét korlátozott terhelés mellett. A sorpélda tesztjei nem igazolják az élő
Azure-közvetítők kézbesítését, üzembe helyezését vagy teljesítményét; ezekhez kiépített
erőforrások és külön tesztek szükségesek.

## Ellenőrzés és összefoglalás

Biztosít-e tartós kézbesítést a folyamaton belüli sorpélda? Nem. Korlátozott
sorai az üzenetváltást és a takarítást szemléltetik egyetlen folyamaton belül. Egy elosztott
adapter hitelesítését, kézbesítését és visszajátszási
viselkedését külön ellenőrizni kell, miközben megőrzi az MCP kérés- és válaszszerződését.

## Hivatkozások

- [Transzportkövetelmények](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Mi következik?

**Előző:** [kontextustervezés](../mcp-contextengineering/README.md) ·
**Következő:** [protokollfunkciók](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->