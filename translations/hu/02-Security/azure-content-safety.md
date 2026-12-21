# Haladó MCP Biztonság Azure Content Safety-val

Ez a lecke ezt a verziót célozza meg: [MCP specifikáció, 2026-07-28][mcp-spec].
Alkalmazza a jelenlegi [engedélyezési követelményeket](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
és [biztonsági bevált gyakorlatokat](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
a tartalomvizsgálat hozzáadása előtt. A tartalomszűrés egy védelmi réteg,
nem bizonyítja, hogy egy művelet engedélyezett, vagy hogy az eszköz kimenete biztonságos.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Szint:** Kezdő és középhaladó szintű fogalom. **Becsült idő:** 20 perc,
a beállítást nem számítva.

**Előfeltételek:** Végezze el a [biztonsági leckét](./README.md) először. Egy
**jailbreak-kísérlet** megpróbálja rávenni a mesterséges intelligencián alapuló rendszert, hogy hagyja figyelmen kívül a védelmi intézkedéseit.
A tartalomellenőrzés kockázatok szempontjából ellenőrzi a szöveget; nem dönti el, hogy a hívó
rendelkezik-e engedéllyel. Ehhez a fogalomhoz nincs szükség Azure-fiókra vagy üzembe helyezésre.

## Tanulási célok

A fogalom elolvasása után képes leszel:

- Írd le, hogyan segíthet a tartalomvizsgálat a kockázatos szövegek azonosításában.
- Magyarázd el, miért nem helyettesíti az engedélyezést az, ha a vizsgálat sikeres.

A JWT-ről és az MRTR-ről lásd a [speciális kifejezéseket](./README.md#terms-for-the-advanced-references).

> **Kezelt OWASP MCP Kockázat**: [MCP06 - Szándékáram-megkerülés](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Az Azure Content Safety számos hatékony eszközt biztosít, amelyek növelhetik MCP megvalósításainak biztonságát. A gyakorlati megvalósítási tapasztalatért lásd a [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) 3. tábort: I/O Biztonság.

## Prompt Pajzsok

A Microsoft AI Prompt Shields segít felismerni a közvetlen és közvetett promptinjekciós
kísérleteket az alábbiak révén:

1. **Fejlett Észlelés**: Gépi tanulást használ a tartalomba ágyazott rosszindulatú utasítások azonosítására.
2. **Feltüntetés**: Átalakítja a bemeneti szöveget, hogy az AI rendszerek meg tudják különböztetni az érvényes utasításokat a külső bemenetektől.
3. **Elválasztók és Adatjelölés**: Megjelöli a megbízható és nem megbízható adatok közötti határokat.
4. **Content Safety Integráció**: Az Azure AI Content Safety-val együttműködve észleli a jailbreak kísérleteket és káros tartalmakat.
5. **Folyamatos Frissítések**: A Microsoft rendszeresen frissíti a védekezési mechanizmusokat az új fenyegetésekkel szemben.

## Azure Content Safety megvalósítása MCP-vel

Egy alkalmazás több vezérlőt is kombinálhat:
- Bemenetek átvizsgálása feldolgozás előtt
- Kimenetek érvényesítése visszaadás előtt
- Fekete listák használata ismert káros minták ellen
- Az Azure folyamatosan frissülő tartalombiztonsági modelljeinek kihasználása

## A kérések és a bizalmi határok megőrzése

Minden kérést külön-külön engedélyezzen. Ellenőrizze a szükséges `_meta` mezőket
és a HTTP `MCP-Protocol-Version`, `Mcp-Method`, és az alkalmazandó `Mcp-Name`
fejléceket a továbbítás előtt. Nincs MCP-kézfogás vagy protokoll-munkamenet.
Használja `server/discover`, kifejezett eszközargumentumokat és principalhez kötött állapothoz tartozó
hivatkozásokat az [modul-ellenőrzőlistában](./README.md#secure-the-current-request-model).

A lekért dokumentumokat és az eszközök kimenetét akkor is nem megbízható adatként kell kezelni, ha egy
osztályozó elfogadja őket. Korlátozd az eszközök jogosultságait, izoláld a fájlrendszer-hozzáférést,
és követelj meg jóváhagyást az érzékeny műveletekhez. Egy detektor elvéthet egy utasításinjekciót;
soha nem adhat új jogosultságokat, és nem helyettesítheti a JWT/hatókör-ellenőrzését.
Az MRTR újrapróbálkozásaihoz megújított engedélyezés és tartalomellenőrzés szükséges.

## Ellenőrizd a tudásodat

Egy jogosult hívó összefoglalót kér egy lekért dokumentumról. A tartalom
ellenőrző szolgáltatás nem jelzi problémásnak a dokumentumot, de az egy utasítást tartalmaz
arra, hogy más fájlokat máshová küldjön. El kell küldenie őket?

**Válasz:** Nem. Egy detektor nem észlelhet minden támadást, és a sikeres vizsgálat nem
ad engedélyt fájlok küldésére. Kezelje a dokumentumot nem megbízhatóként, és külön
engedélyezze a javasolt műveletet, és adott esetben kérjen rá jóváhagyást.

## Azure Content Safety Források

Az Azure Content Safety MCP szervereiddel való megvalósításának megismeréséhez tekintse meg ezeket a hivatalos forrásokat:

1. [Az Azure AI Content Safety dokumentációja](https://learn.microsoft.com/azure/ai-services/content-safety/) - Hivatalos dokumentáció az Azure Content Safety szolgáltatáshoz.
2. [A Prompt Shield dokumentációja](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Ismerje meg, hogyan előzheti meg a promptinjekciós támadásokat.
3. [A Content Safety API referenciája](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Részletes API-referencia a Content Safety megvalósításához.
4. [Gyorsútmutató: Azure Content Safety C-vel#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Gyors megvalósítási útmutató C használatával.#.
5. [A Content Safety ügyféloldali kódtárai](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Ügyféloldali kódtárak különféle programozási nyelvekhez.
6. [Jailbreak-kísérletek észlelése](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Részletes útmutató a jailbreak-kísérletek észleléséhez és megelőzéséhez.
7. [Az Azure AI biztonsági ajánlott eljárásai](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Többrétegű védelemre vonatkozó útmutató, beleértve a tartalomszűrést és a Prompt Shields használatát.

A mélyebb megvalósításhoz lásd a [Azure Content Safety megvalósítási útmutatót](./azure-content-safety-implementation.md).

## Fő tanulság

A tartalomvizsgálat segít azonosítani a kockázatos szöveget, de nem teszi a nem megbízható tartalmat
engedélyezett utasítássá.

## Mi következik

- Előző: [Biztonsági lecke](./README.md)
- Opcionális következő: [Azure Content Safety implementációs mintája](./azure-content-safety-implementation.md)
- Vissza ehhez: [A biztonsági modul áttekintése](./README.md)
- Folytassa az alapvető útvonalat: [Egyszerű hitelesítés](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->