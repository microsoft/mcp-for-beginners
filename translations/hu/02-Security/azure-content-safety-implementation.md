# Azure Content Safety megvalósítása MCP-vel

Ez a lecke a [2026-07-28-i MCP-specifikációhoz igazodik][mcp-spec].
Alkalmazza az aktuális [engedélyezési követelményeket](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
és [a hivatalos biztonsági bevált gyakorlatokat](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Ez egy integrációs mintát mutat be, nem pedig egy futtatható Azure SDK-implementációt.
A mellékelt helyi engedélyezési példa nem telepít Azure-erőforrásokat.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Szint:** Középhaladó tervezési útmutató. **Becsült idő:** 20 perc,
az előkészítési idő nélkül.

**Előfeltételek:** Olvassa el [az Azure Content Safety alapfogalmait](./azure-content-safety.md)
és végezze el a [biztonsági leckét](./README.md). **Köztes szoftver** olyan kód, amely
a kérés feldolgozásának részeként fut; egy **osztályozó** elemzi a tartalmat a lehetséges
kockázatok szempontjából. Az osztályozó eredménye nem ad felhatalmazást. Lásd a
[speciális kifejezéseket](./README.md#terms-for-the-advanced-references) az OAuth
kérések kifejezéseihez. Ez az oldal bemutatja, hová kell helyezni az ellenőrzéseket; ez nem futtatható
Azure SDK-implementáció. A szolgáltatás beállításához használja a hivatkozott Azure-gyorsútmutatót.

## Tanulási célok

A tervezési útmutató elolvasása után képes leszel:

- Helyezze a tartalomvizsgálatot és az engedélyezést a kérés folyamatába.
- Írja le, mi a teendő, ha egy kötelező vizsgálat időtúllépés miatt leáll.

> **OWASP MCP kockázat kezelve**: [MCP06 - Szándék folyamat megkerülése](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Az MCP biztonságának erősítése érdekében a prompt injekció, az eszközmérgezés és más mesterséges intelligenciára jellemző sérülékenységek ellen az Azure Content Safety integrálása erősen ajánlott. Ez a megvalósítási útmutató összhangban van a [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) 3. táborával: I/O biztonság.

## MCP szerverrel való integráció

Az Azure Content Safety MCP szerverbe történő integrálásához adja hozzá a tartalombiztonsági szűrőt middleware-ként a kérések feldolgozási csővezetéke során:

1. Inicializálja a szűrőt a szerver indításakor.
2. Hitelesítsen minden kérést, ellenőrizze a hatóköröket és az argumentumokat, valamint ellenőrizze annak
   `Host`, `Origin`, fenntartott `_meta`, valamint tükrözött HTTP-fejléceit.
3. Vizsgálja meg a nem megbízható tartalmat az eszköz végrehajtása előtt. A műveletekre vonatkozó engedélyeket tartsa
   függetlenül a tartalomosztályozó döntésétől.
4. Vizsgálja meg a kimenő tartalmat visszaadás előtt, beleértve az olyan tartalmat is, amelyet
   az alsóbb rétegbeli eszközöktől szerez be. Őrizze meg a protokoll `resultType` burkát.
5. Rögzítse a kitakart biztonsági eseményeket, és jelezze az irányelvsértéseket anélkül, hogy
   tokeneket, személyes adatokat vagy nyers, érzékeny tartalmat naplózna.
6. Sikertelen vizsgálat esetén állítsa le a védett műveletet, és adjon vissza egyértelmű
   hibát. Soha ne folytassa úgy, mintha a biztonsági ellenőrzés sikeres lett volna.

MCP `2026-07-28` nem rendelkezik inicializálási kézfogással vagy protokoll-munkamenettel. Használja
`server/discover` és explicit argumentumokat vagy principalhez kötött handle-öket. Az
MRTR-rel kapcsolatban minden újrapróbálkozáskor hitelesítse újra, és vizsgálja meg a tartalmat; ellenőrizze a védett
`requestState` használat előtt.
[kérésmodell ellenőrzőlistája](./README.md#secure-the-current-request-model).

A tartalomvizsgálat segíthet azonosítani a nem biztonságos vagy ellenséges szöveget, de nem tudja
garantálni az eszközmérgezés, az adatok kiszivárogtatása vagy a káros tartalom észlelését.
Alkalmazzon különálló
védelmi intézkedésként eszközintegritás-ellenőrzést, hozzáférés-vezérlést és kimenetkezelést.

## Hibakezelési útvonal ellenőrzése

Tegyük fel, hogy az ellenőrző szolgáltatás időtúllépés miatt hibát jelez, mielőtt egy eszköz végrehajtana egy műveletet
amelynek ellenőrzését az irányelved előírja számára. Állítsd le a műveletet, és adj vissza
egyértelmű hibát ahelyett, hogy az időtúllépést sikeres ellenőrzésként kezelnéd. Csak akkor próbáld újra
miután egy új kérést engedélyeztek, és az ellenőrzés sikeresen lezajlott.

## Legjobb gyakorlatok az Azure Content Safety integrációjához

1. **Egyéni tiltólisták**: Hozzon létre egyéni tiltólistákat kifejezetten az MCP-injekciós mintákhoz
2. **Súlyosság finomhangolása**: Módosítsa a súlyossági küszöbértékeket az adott felhasználási esethez és kockázattűréshez igazítva
3. **Átfogó lefedettség**: Alkalmazzon tartalombiztonsági ellenőrzéseket minden bemenetre és kimenetre
4. **Gyorsítótárazás**: A vizsgálati eredményeket a következők alapján kulcsolja: tartalom, szabályzat/modellverzió és
   bérlői határ. Tartsa be `ttlMs`/`cacheScope` az MCP-eredmények esetén; ne használja fel újra
   másik jogosult gyorsítótárazott tartalmát vagy engedélyezési döntéseit.
5. **Hibakezelés**: Az ellenőrzést igénylő műveleteknél hiba esetén tiltson
   a szolgáltatás időtúllépése vagy elérhetetlensége esetén; adjon vissza egyértelmű hibát
6. **Felhasználói visszajelzés**: Adjon egyértelmű visszajelzést a felhasználóknak, ha biztonsági aggályok miatt blokkolja a tartalmat
7. **Folyamatos fejlesztés**: Rendszeresen frissítse a tiltólistákat és mintákat a felmerülő fenyegetések alapján

Az osztályozók nem akadályoznak meg megbízhatóan minden promptinjekciót. Kezeld a jóváhagyott
tartalmat nem megbízhatóként, érvényesítsd a legkisebb jogosultság elvét, korlátozd a fájlrendszer-hozzáférést a szimbolikus hivatkozások feloldása után,
és érzékeny műveletekhez tartsd fenn az emberi jóváhagyást.

## További források

### OWASP MCP biztonsági útmutató
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/) - Átfogó OWASP MCP Top 10 Azure megvalósítással
- [MCP06 - Prompt Injection](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - Részletes prompt injekció elleni minták
- [MCP Security Summit Workshop](https://azure-samples.github.io/sherpa/) - Gyakorlati 3. tábor: I/O biztonság lefedi a tartalombiztonságot

### Azure dokumentáció
- [Azure Content Safety áttekintés](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Prompt Shields dokumentáció](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure AI Content Safety Quickstart](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## Legfontosabb tudnivaló

Vizsgálja meg a tartalmat külön rétegként, és állítsa le a védett műveleteket, ha egy szükséges
vizsgálat sikertelen. Továbbra is engedélyezze a kéréseket, és korlátozza az eszközökhöz való hozzáférést.

## Mi következik

- Előző: [Azure Content Safety-fogalmak](./azure-content-safety.md)
- Vissza ide: [Biztonsági lecke](./README.md)
- Folytassa az alapvető tanulási útvonalat: [Egyszerű hitelesítés](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->