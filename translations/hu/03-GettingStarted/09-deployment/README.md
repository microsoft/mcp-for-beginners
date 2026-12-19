# MCP-kiszolgálók üzembe helyezése

Ez a lecke a [2026. július 28-i MCP-specifikációt](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Középhaladó. **Becsült időigény:** 60–120 perc, a beállítást
és az üzembe helyezést nem számítva. **Előfeltétel:** [Tesztelés](../08-testing/README.md) és a
biztonsági szakasz, amelyet ismertet a [tanulási útvonal](../README.md#your-learning-path).

**Utazás:** [Előző: Tesztelés](../08-testing/README.md) |
[Következő: Gyakorlati megvalósítás](../../04-PracticalImplementation/README.md).

A tárhelyplatform kiválasztása előtt csomagoljon be egy naprakész MCP-kiszolgálót. Egy csomag
frissítése önmagában nem elég: a telepített klienseknek modern szolgáltatásfelderítést kell használniuk, és
minden hívásnál el kell küldeniük a kérés metaadatait és a HTTP-útválasztási fejléceket.

## Tanulási célok

- Válasszon a helyi alfolyamat és a hálózati szolgáltatás között.
- Csomagolja konténerbe a verziókezelőben tárolt aktuális szervert.
- Határozza meg a felhőbe telepítés előtt szükséges jogosultsági és hálózati szabályozásokat.

## Helyi alfolyamatok

Egy stdio-gazdagép maga indítja el a szervert. Készítsd el az
[első TypeScript-szervert](../01-first-server/solution/typescript/README.md)
a Node.js 26.14.0 LTS használatával:
Futtasd ezeket a parancsokat innen `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Állítsa be a gazdagépet a `node` indításához; ehhez használja az abszolút elérési utat: `build/index.js`.
Olyan gazdagépet használjon, amely támogatja `2026-07-28`; az egyéni klienseknek ezt a revíziót kell rögzíteniük.
Ne írjon indítási diagnosztikát az stdoutra.

## Helyi HTTP-konténerek

Használd a verziókezelőben tárolt [Java-számológépet](../samples/java/calculator/README.md),
amely modern MCP-t valósít meg egy oda nem illő régi időjárás-kiszolgáló helyett.
A Dockerfile Java 25-re és Maven 3.9.16-ra épül.

A(z) `03-GettingStarted/samples/java/calculator`, futtassa:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

A cím felülbírálása lehetővé teszi, hogy a szolgáltatás forgalmat fogadjon **a konténeren belül**.
A gazdagépport továbbra is csak a loopback címhez van kötve. Ne módosítsd a gazdagépport kötését erre
`0.0.0.0` vagy ne tedd közzé az interneten: ez a helyi kalkulátor nem egy
hitelesített távoli szolgáltatás.

Inspector 2.18.0 csatlakoztatása:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

A modern Streamable HTTP önálló POST-kéréseket használ, nem `/sse`,
`initialize`, munkamenet-azonosítókat vagy önálló GET értesítési adatfolyamot. Az SDK
beállítja `MCP-Protocol-Version`, `Mcp-Method`, valamint névvel ellátott műveletek esetén,
`Mcp-Name`, összhangban a JSON-RPC törzsével.

## Felhőalapú telepítés

A konténerszolgáltatások, a Kubernetes és a megfelelő szerver nélküli platformok képesek üzemeltetni
ugyanazt a protokollt. Mielőtt elérhetővé tenné ezt a helyi példát, valósítsa meg és ellenőrizze:

1. HTTPS és engedélyezés, a
   [jelenlegi engedélyezési követelményeknek megfelelően](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. A telepített végpontra vonatkozó pontos, megbízható Host- és Origin-szabályzatok.
1. Titkok tárolása, a token célközönségének ellenőrzése, valamint engedélyezés minden műveletnél.
1. Kérések korlátozása, megszakítás, időkorlátok, állapotellenőrző próbák, valamint stderr- vagy telemetria-naplózás.
1. Megosztott, tartós tároló a kifejezett alkalmazásazonosítók számára, ha szükséges, ideértve a
   hívóhoz kötést, lejáratot és műveletenkénti engedélyezést.

Ne használd a protokoll-munkameneteket azonosításra vagy jogosultságkezelésre. Állítsd be a
klienst a telepített `/mcp` végponthoz, és ellenőrizd a felderítést, minden közzétett
eszközt, az útválasztási fejléc elutasítását és a nem támogatott verzióra vonatkozó hibát `-32022`.

**Érvényesítési korlátok:** a helyi Java-protokolltesztek felhő-erőforrások nélkül futnak.
A Docker-képek készítését, a platform kiépítését, a nyilvános bejövő forgalmat és az éles felhőbeli
engedélyezést továbbra is az Ön környezetében kell ellenőrizni.
Ez a feladat nem foglal magában felhőbeli telepítést vagy díjköteles erőforrások létrehozását.

## Hibaelhárítás

Ha a helyi konténer nem indul el, ellenőrizd a Docker kimenetét, és hogy a port
8080 már használatban van-e. Ha az Inspector nem tud csatlakozni, ellenőrizd, hogy a konténer
fut-e, és hogy a gazdagép portja loopback címhez van-e kötve.

## Ellenőrizd, mennyire érted

1. Miért köti a konténerpélda a gazdagép portját a `127.0.0.1`?
2. Hitelesítési mechanizmusnak számít egy MCP-protokoll-munkamenet?

A loopback interfészhez kötés korlátozza a más gazdagépekről történő hozzáférést. A protokollmunkamenetek nem
szolgálnak hitelesítési mechanizmusként; ehelyett minden műveletre alkalmazzon jogosultság-ellenőrzést.

## Összefoglaló

Futtass helyi szervereket korlátozott hozzáféréssel, és ellenőrizd az átviteli és engedélyezési
szabályozásokat, mielőtt távoli hozzáférésre szolgáló szervert telepítesz.

## További források

- [Az Azure Container Apps áttekintése](https://learn.microsoft.com/azure/container-apps/overview)
- [Az MCP átviteli követelményei](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Az MCP biztonsági bevált gyakorlatai](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Mi következik

Lépjen tovább a [gyakorlati megvalósításra](../../04-PracticalImplementation/README.md).
Ha szeretne mélyebben elmerülni a témában, tekintse át a [haladó szervertémákat](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->