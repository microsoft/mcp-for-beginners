# Explicit kontextus és a szerver által létrehozott fogantyúk

Ez a lecke a [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
A példa a Python **3.13.17** és a hivatalos `mcp` SDK **2.3.0**.

**5. szakasz · Haladó · Becsült idő: 60–120 perc**, a beállítást, a letöltéseket
és a felhő-erőforrások kiépítését nem számítva. Végezze el a [09. modul](../../09-CaseStudy/README.md)
és készítse elő a [helyi tesztkörnyezetet](../README.md#run-and-validate).
A handle egy átlátszatlan azonosító, amely a kiszolgáló által tárolt állapotra hivatkozik. Az OS az
operációs rendszer rövidítése.

## Tanulási célok

- A kontextust kifejezetten az eszközargumentumokon és az erőforrás-URI-ken keresztül add át.
- Különböztesd meg a kontextus kiválasztását az adatokhoz való hozzáférés engedélyezésétől.
- Hozz létre, használj, járass le és vonj vissza egy opak kontextusazonosítót.
- Tervezz hívások közötti állapotot protokoll-munkamenetek nélkül.

## Miért váltja fel ez a Rootsot

Egy alkalmazásnak gyakran több hívásra van szüksége ahhoz, hogy ugyanarra a dokumentumra hivatkozzon. Ehhez
nem kell az ügyfélnek fájlrendszergyökereket közzétennie, vagy a szervernek megjegyeznie
egy inicializált kapcsolatot. Válasszon a jelenlegi három minta közül:

| Követelmény | Minta |
| --- | --- |
| Kis kontextus | Adjon át argumentumként egy engedélyezőlistán szereplő dokumentumnevet |
| Címezhető tartalom | Olvasás `lesson://documents/weather` |
| Hívásokon átívelő állapot | Adjon át argumentumként egy szerver által létrehozott, opak azonosítót |

Sem az URI, sem a handle nem jelent engedélyezési döntést. Egy megadott fájlrendszerbeli
elérési út nem ad engedélyt annak az útvonalnak az olvasására.

## Példa futtatása

A(z) `05-AdvancedTopics`, telepítsd a [rögzített függőségeket](../../../../05-AdvancedTopics/requirements.txt)
virtuális környezetben, majd futtasd:

```powershell
python samples\advanced_client.py
```

A [kiszolgáló](../../../../05-AdvancedTopics/samples/advanced_server.py) egy kis nyilvános dokumentum-
engedélyezési listát használ a tetszőleges fájlrendszerbeli elérési utak elfogadása helyett. A
[kliens](../../../../05-AdvancedTopics/samples/advanced_client.py) megnyitja `weather`, majd átadja a visszakapott
fogantyút a(z) `read_context`és bezárja azt egy `finally` blokkban. Ezt használja
`Client(..., mode="2026-07-28")`; nincs inicializálási kézfogás.

A `ContextStore` minden fogantyút a helyi operációs rendszerbeli felhasználóhoz köt, és lejáratja azt
60 másodperc elteltével, és minden olvasáskor újra ellenőrzi a dokumentumok engedélyezési listáját. A visszavonás
eltávolítja a fogantyút. Az ismeretlen, lejárt, nem megfelelő tulajdonosú és visszavont fogantyúk ugyanazt a hibát eredményezik
így a hívók nem tudják megkülönböztetni egy másik felhasználó fogantyúját.

Ez egy **kizárólag stdio-t használó kontextuspélda**. Az operációsrendszer-felhasználóhoz kötés megfelelő
helyileg indított alfolyamathoz, nem pedig megosztott távoli HTTP-kiszolgálóhoz. Egy telepített
verziónak azonosított hitelesítési köztesrétegből kell lekérnie a felhasználó személyazonosságát,
nem pedig egy eszközargumentumból, kliensmetaadatból vagy tetszőleges kérésfejlécből.
Ha több replika is használja őket, a kezelőazonosítókat tárolja jogosultságkezelt megosztott háttértárban.
A lejáratot és az egyes műveletek jogosultság-ellenőrzését akkor is tartsa meg, ha a kezelőazonosító
kriptográfiailag kiszámíthatatlan.

## Bizonyítsa be, hogy a B hívó hozzáférése megtagadásra kerül az A hívó handle-jéhez

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` a(z)
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) két folyamaton belüli
klienst futtat egy közös `ContextStore`, a következő főazonosítókkal `alice` és `bob`,
és egyezteti `2026-07-28`. Alice megnyit egy kontextust, és kap egy handle-t. Bob
újra felhasználja pontosan ugyanazt a handle-t, és ugyanazt a `Context unavailable` hibát kapja, mint
egy hamisított handle esetén, így a hiba nem árulja el, hogy a handle létezik. Bob
`close_context` művelete is meghiúsul, és Alice ezután is tud olvasni. Távolítsd el a
`entry.principal != principal` ellenőrzést a(z) `ContextStore.read` és ez a teszt
megbukik. A handle állapotot nevez meg; soha nem jogosítja fel a hívót.

## Az MRTR nem munkamenet

Ha egy eszköznek több nem érzékeny bemenetre van szüksége, adjon vissza egy `InputRequiredResult`
és hagyja, hogy az ügyfél az eredeti műveletet ezzel próbálja újra `inputResponses`.
A [protokolltanulság](../mcp-protocol-features/README.md) ezt a folyamatot gyakoroltatja.
Ha használja `requestState`, az integritásvédett állapotot kösse az alanyhoz,
a művelethez, a paraméterekhez és egy rövid lejárathoz; szerveroldalon kényszerítse ki az egyszeri használatot, amikor
a művelet ezt megköveteli. Ehhez a példához nincs szükség `requestState` mert a
közönség kiválasztása csak egy csak olvasható rövid összefoglalót érint.

## Gyakorlat

Futtassa le a kontextusteszteket, majd adjon hozzá egy harmadik dokumentumot a szerver engedélyezési listájához.
Ellenőrizze, hogy az ismeretlen név, az útvonalbejárási karakterlánc, a nem megfelelő tulajdonos és a lejárt handle,
valamint a lezárt handle mind hibát okoz-e. Magyarázza el, hogy távoli telepítés esetén hol biztosítaná a hitelesítés az identitást
.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Előzmények: hogyan működött régen a Roots

> [!NOTE]
> Korábban `2026-07-28`, a kiszolgáló kéretlenül küldhetett `roots/list` kérést
> annak megismeréséhez, hogy mely könyvtárakat tett elérhetővé a kliens. A Roots elavulttá vált a
> `2026-07-28` verzióban, és 2027-07-28-án vagy azt követően eltávolíthatóvá válik; ez a
> dátum nem jelenti azt, hogy biztosan eltávolítják. A kompatibilitás érdekében továbbra is Roots-ot igénylő kiszolgáló
> egy MRTR `input_required` eredményben kéri őket, nem pedig
> kiszolgáló által kezdeményezett kérésként. A Roots soha nem volt hozzáférés-vezérlési határ: a
> kliens nem kényszeríti ki ezeket, ezért a kiszolgáló továbbra is minden útvonalhoz engedélyt ad.
> Ehelyett használj explicit argumentumokat, erőforrás-URI-ket és a kiszolgáló által létrehozott azonosítókat,
> ahogy ez a lecke is teszi.

## Ellenőrzés és összefoglalás

Bizonyítja-e egy handle birtoklása, hogy a hívó olvashat egy dokumentumot? Nem. A
szervernek minden olvasáskor ellenőriznie kell a hívó személyét és a lejáratot. Ez a helyi példa a handle-öket az
operációs rendszer felhasználójához köti; egy megosztott szolgáltatásnak hitelesített
alanyra és megfelelő megosztott tárhelyre van szüksége.

## Hivatkozások

- [Elavult funkciók és helyettesítőik](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Állapotmentes életciklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Több körös kérés-válasz folyamatok](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Mi következik

**Előző:** [multimodális tartalom](../mcp-multi-modality/README.md) ·
**Következő:** [útválasztás](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->