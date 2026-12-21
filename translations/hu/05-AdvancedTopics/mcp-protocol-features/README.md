# Protokollfunkciók egy állapotmentes MCP-alkalmazásban

Ez a lecke a következőre épül: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Minden futtatható Python-példa a következőt használja: **3.13.17** és a hivatalos `mcp` SDK-t
**2.3.0**. Telepítsd a [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) fájlt a következőhöz:
`pytest` **9.2.0** és a rögzített függőségi készlet.

**5. szakasz · Haladó · Becsült idő: 60–120 perc**, a beállítás, a letöltések
és a felhő-erőforrások előkészítésének ideje nélkül. Végezze el a következőt: [09. modul](../../09-CaseStudy/README.md),
majd készítse elő a [helyi tesztkörnyezetet](../README.md#run-and-validate).
Élettartam (TTL) megadja, hogy egy gyorsítótárazott eredmény mennyi ideig használható fel újra.
A JSON-RPC a kérésekhez, válaszokhoz és hibákhoz használt üzenetformátum.
Szerver által küldött események (SSE) eseményeket továbbítanak a szervertől HTTP-n keresztül.

## Tanulási célok

- A szerver képességeinek felderítése inicializálási kézfogás nélkül.
- Eszközök, erőforrások, erőforrás-sablonok és promptok kipróbálása.
- Kéréshez kötött előrehaladás jelentése és a megszakított munka megtisztítása.
- Több oda-vissza fordulóból álló kérés (MRTR).
- A protokollhibák megkülönböztetése az eszközvégrehajtási hibáktól.
- Az aktuális gyorsítótár-hintok, naplózási szabályok és bővítményi határok alkalmazása.

## Futtassa a valódi példákat

A következőből: `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

A [szerver](../../../../05-AdvancedTopics/samples/advanced_server.py) és a
[kliens](../../../../05-AdvancedTopics/samples/advanced_client.py) a lecke futtatható forráskódja
A kliens valódi stdio-alfolyamatot indít a következő használatával: `sys.executable`,
a következőt használja: `Client(..., mode="2026-07-28")`, és meghívja a felderítést, az eszközök felsorolását,
az erőforrás olvasását, a prompt lekérését és egy adatkérést végző eszközt. Nem hívja meg a következőt:
`initialize()` és nem hirdeti meg a Roots, Sampling vagy Logging funkciót.

A kliens kiírja a következőt: `Protocol: 2026-07-28 complete`, egy eszközlistát, az erőforrást,
valamint a rövid és a megfigyelési eszköz eredményeit. A tesztparancs egy
sikeres/sikertelen összesítést ad. Ha az `mcp` importálás sikertelen, aktiválja a környezetet a következőből:
a [modul beállítása](../README.md#run-and-validate) után futtassa újra a parancsokat.

## Felderítés és kérésmetaadatok

`server/discover` közzéteszi a támogatott verziókat, képességeket és a szerver
azonosítóját. Minden kérés külön tartalmazza a verziót és a kliens
képességeit a következőben: `_meta`; ajánlott a kliens azonosítása. Az SDK
beállítja ezeket a mezőket. A felderítés nem hitelesített munkamenet, és nem ad jogosultságot.
Ne tekintse a kliensazonosító metaadatait a hívó fél igazolásának.

A kliens kifejezetten meghívja a következőt: `client.session.send_discover("2026-07-28")`,
ellenőrzi a visszakapott `DiscoverResult`értéket, majd alkalmazza. Az SDK 2.3.0-ban a
modern mód kényszerítése előre feltöltheti a szintetikus felderítési adatokat; pusztán a
`session.discover()` későbbi meghívása nem bizonyítja, hogy történt hálózati lekérdezés.
A valódi eredmény alkalmazása frissíti a helyi metaadatokat, de nem hoz létre protokoll-munkamenetet.
munkamenetet.

A sikeres, szokásos eredmények tartalmazzák a következőt: `resultType: "complete"`. A felderítés,
a listázások, az erőforrás-olvasások és az erőforrás-sablonok listázásai szintén tartalmazzák a következőt: `ttlMs`
és a következőt: `cacheScope`. A nulla TTL azt jelenti, hogy az adat nem használható fel újra friss adatként. A privát gyorsítótárazott adatokat
az arra jogosult hívó félhez kell kötni akkor is, ha az erőforrás URI-ja egyezik.
Adjon vissza determinisztikus sorrendű eszközlistát; nem szükséges betűrendben lennie.

## MRTR

Az `prepare_brief` eszköz nem érzékeny közönségválasztást kér:

1. A kliens egy témával hívja meg az eszközt.
2. A szerver ellenőrzi a kliens adatkérési képességét, és visszaad egy
   `InputRequiredResult` elemet, benne egy `elicitation/create` kéréssel és objektumsémával.
3. A kliens bekéri a közönséget, majd újrapróbálja ugyanazt az eszközhívást a következővel:
   `inputResponses`, új JSON-RPC-kérésazonosítót használva.
4. A szerver beolvassa a következőt: `ctx.input_responses`, ellenőrzi a választ, majd visszaadja
   az elkészült rövid összefoglalót.

A magas szintű `Client` az újrapróbálásokat a visszahívásán keresztül kezeli. A teszt emellett
a következőt használja: `client.session.call_tool(..., allow_input_required=True)` az
átmeneti eredmény vizsgálatához és a válasz kifejezett megadásához. Az SDK 2.3.0 régi
`ctx.elicit()` háttércsatornás segédfüggvényét szándékosan **nem** használja a modern
szerver. A válasz ellenőrzése előtt nem történik mellékhatással járó művelet.

Az átlátszatlan `requestState`értéket, ha van ilyen, változatlanul vissza kell küldeni. Védje az
hozzáférést vagy üzleti logikát befolyásoló szerverállapotot sértetlenség-, főazonosító-,
kérésparaméter- és lejáratkötéssel. Az egyszer használatos műveletekhez szerveroldali
újrajátszás elleni védelemre is szükség van. Ehhez a csak olvasásra szolgáló, közönséget bekérő példához nincs szükség folytatási
állapotra, és az adatkérést nem tekinti hitelesítésnek vagy művelet jóváhagyásának.

## Előrehaladás és megszakítás

`stream_observations` korlátozott méretű, szintetikus kötegelt feldolgozást végez. Minden elkészült
rekord a következőt eredményezi: `ctx.report_progress(...)`; az eredmény csak akkor tér vissza, ha
a köteg feldolgozása befejeződött. A kliens előrehaladási visszahívást ad meg, hogy megkapja ezeket a
kéréshez kötött értesítéseket.

Használjon megszakításra reagáló awaiteket, korlátozott kötegeket, határidőket és `finally`
tisztítást. Ne kapja el `BaseException` a megszakítást, és ne nyomja el azt. Egy
MCP-kérés megszakítása nem von vissza egy downstream írási műveletet. Egy hibás
kérés újrapróbálása előtt döntse el, hogy az alkalmazásnak szüksége van-e idempotenciakulcsra.

A hosszú élettartamú változásértesítések a következőhöz tartoznak: `subscriptions/listen`, egy engedélyezett
POST-válaszfolyamhoz, nem pedig önálló GET-kéréshez vagy munkamenet-szintű SSE-csatornához.
Egy művelet előrehaladása az adott művelet válaszfolyamán marad.

## Erőforrások, promptok és hibák

A szerver a következőket biztosítja: `lesson://catalog`, a következő sablont:
`lesson://documents/{document}`, valamint a következőt: `review_evidence`. A dokumentumparaméter
engedélyezési listával van korlátozva, nem fájlrendszer-útvonalként értelmezve. A prompt
javasolt modellbemenetet hoz létre; nem végrehajtható jogosultsági szabályzat.

| Hiba | Jelenlegi kezelés |
| --- | --- |
| Nem támogatott verzió | JSON-RPC-válasz `-32022`, a támogatott verziókkal |
| HTTP-útválasztás/fejlécének eltérése | JSON-RPC-válasz `-32020` |
| Hiányzó kötelező képesség | JSON-RPC-hiba `-32021` |
| Hiányzó erőforrás vagy érvénytelen paraméterek | JSON-RPC-hiba `-32602` |
| Ismeretlen metódus | JSON-RPC-hiba `-32601` |
| Eszközellenőrzési/szolgáltatói hiba | Eszközeredmény a következővel: `isError: true` |

Streamable HTTP esetén az állapotkód a válasz egy részét hordozza:

- Egy nem támogatott metódus, például az eltávolított `ping`metódus, HTTP `404` kóddal tér vissza, és
  `-32601`választ ad. Ez eltér egy olyan végpont puszta `404` válaszától, amely egyáltalán nem támogatja az
  MCP-t.
- Egy elfogadott értesítést tartalmazó POST-kérés `202 Accepted` kóddal és választest nélkül tér vissza. A júliusi alapprotokoll
  nem határoz meg olyan kliensértesítést, amelyet egy HTTP-kliensnek el kellene küldenie; egy HTTP-kérés megszakításához
  zárja le a válaszát.
- Ha egy hívás a befejezés előtt előrehaladást küld, a szerver egy
  `text/event-stream` választ véglegesít. A szervereknek KELL a következőt küldeniük: `X-Accel-Buffering: no` hogy a
  proxyk ne puffereljék; az időszakos SSE-kommentek pedig életben tartják a kapcsolatot. Az a hívás, amely
  nem küld semmit, egyszerű JSON-választ ad.

`test_http_request_contract_and_boundary` és
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
a [tesztekben/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) minden esetet ellenőriznek.

Emelje ki az SDK `ToolError` típusát a várt eszközhibáknál; ne adjon vissza
látszólag sikeres, „Error” szóval kezdődő karakterláncot. Ne tegye közzé a szolgáltatói
URL-eket, ha azok kulcsot, tokent vagy nyers kivételadatot tartalmaznak.

## Naplózás és bővítmények

A működési naplókat stdio esetén stderrre írja, soha ne stdoutra. Telepített környezetben részesítse előnyben az
OpenTelemetryt. A protokollszintű Logging elavult; ha
karbantartja, állítsa be a következőt: `io.modelcontextprotocol/logLevel` a következőre: **minden** ezt kérő
hívásnál, és ne küldjön protokollüzenetet azokhoz a hívásokhoz, amelyek ezt nem kérik. `logging/setLevel`
A `ping` és a

funkció kikerült az alapprotokollból, és átkerült a
[Tasks-bővítménybe](https://modelcontextprotocol.io/extensions/tasks).
A bővítmények támogatását kifejezetten egyeztesse. Ne másolja át a korábbi kísérleti
`tasks/result` vagy `tasks/list` példákat a jelenlegi megvalósításba. Ez a
korlátozott alapprotokoll-minta nem hirdeti meg a Tasks funkciót.

## Gyakorlás

Vizsgálja meg a tesztben a nyers MRTR-eredményt. Utasítsa vissza az adatkérést, és ellenőrizze,
hogy nem érkezik vissza rövid összefoglaló. Adjon hozzá megszakítási tesztet egy olyan szolgáltatói művelet körül,
amelyet Ön felügyel, beleértve az erőforrások megtisztítását is, ahelyett hogy feltételezné,
hogy a megszakítás visszavon egy külső műveletet.

## Ellenőrzés és összefoglalás

Az `input_required` eredmény engedélyez mellékhatással járó műveletet? Nem. További
bemenetet kér; a jogosultság és az esetleges jóváhagyás továbbra is különálló marad.
A felderítés ismerteti a képességeket, és minden aktuális kérés a saját
metaadatait hordozza, nem protokoll-munkamenetre támaszkodik.

## Hivatkozások

- [Verziótörténet](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Python SDK-forráskód a v2.3.0 verzióban](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Mi következik?

**Előző:** [egyéni transzport](../mcp-transport/README.md) ·
**Következő:** [adverzariális többügynökös következtetés](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->