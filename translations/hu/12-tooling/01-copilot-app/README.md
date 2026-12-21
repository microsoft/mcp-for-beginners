# MCP-kiszolgálók használata a GitHub Copilot alkalmazásban

Ez a lecke a következőre épül: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Előző:** [A 12. modul áttekintése](../README.md)

**Szint:** Középhaladó. **Időtartam:** 45–90 perc, a telepítés,
a függőségek letöltése és a felhő-erőforrások létrehozása nélkül.

Dokumentációs kiszolgáló és helyi számológép csatlakoztatása a
[GitHub Copilot alkalmazáshoz](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Az alkalmazás a **gazdagép**: MCP-kliense csatlakozik az egyes kiszolgálókhoz, és kiválasztott
eszközöket tesz elérhetővé az ügynök számára. Az **eszköz** a kiszolgáló által kínált művelet, például
két szám összeadása. Egy prompt önmagában nem bizonyítja, hogy lefutott egy eszköz; vizsgálja meg az
eszközhívást és annak eredményét.

A gyakorlatok két kommunikációs módot használnak, ezeket **átviteli módoknak**. nevezzük. A HTTP egy
hálózati végponthoz, azaz URL-hez csatlakozik. A **stdio esetén**, az alkalmazás elindít egy helyi kiszolgáló
folyamatot, és a szabványos bemenetén, illetve kimenetén keresztül vált üzeneteket.

## Tanulási célok

- MCP-kiszolgálók keresése és kezelése az alkalmazásban.
- Üzemeltetett dokumentációs kiszolgáló csatlakoztatása, majd az eszköz eredményeinek ellenőrzése.
- Helyi stdio-kiszolgáló regisztrálása egy végrehajtható fájllal és argumentumokkal.
- Az átviteli beállítások, a hitelesítés és a protokoll-kompatibilitás megkülönböztetése.

## Mielőtt elkezdi

Szüksége lesz a [GitHub Copilot alkalmazásra](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
egy bejelentkezett, annak használatára jogosult fiókra, valamint MCP-kiszolgálók hozzáadására vonatkozó engedélyre.
A Microsoft Learn-gyakorlathoz internetkapcsolat szükséges. A számológépes gyakorlathoz
helyi munkamenet, a tároló klónozott példánya és CPython 3.13.17 szükséges.
Nincs szükség felhőbeli erőforrásokra vagy API-kulcsokra.

A helyi gyakorlathoz hozzon létre egy virtuális környezetet, és telepítse a
[számológépes minta függőségeit](../../03-GettingStarted/samples/python/README.md).
Előfordulhat, hogy az alkalmazás nem veszi át a terminál aktivált környezetét vagy munkakönyvtárát,
ezért jegyezze fel a Python-futtatható fájl és a
`mcp_calculator_server.py`.

A lépések az [alkalmazás testreszabási útmutatóját](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
követik. A képernyőképek egy régebbi elrendezést mutatnak. Az alkalmazás jelenlegi felületét és a kiszolgálókhoz való kapcsolódását
itt nem teszteltük, ezért a címkék és az utasítások eltérhetnek.
Ha a szervezeti szabályzat akadályozza, kérje a rendszergazda segítségét.

## 1. lépés: Keresse meg az MCP vezérlőelemeit

1. Az alkalmazás oldalsávján válassza a **Testreszabás**, majd az **MCP**.
2. lehetőséget. Böngésszen az elérhető kiszolgálók között, vagy válassza egyéni kiszolgáló hozzáadását.
3. Már telepített kiszolgáló kezeléséhez nyissa meg a **Telepítve**.

A hivatalos útmutató szerint a tárolóban és a parancssorban konfigurált MCP-kiszolgálók is elérhetők az alkalmazásban.
A módosítás előtt ellenőrizze a konfiguráció hatókörét: a személyes telepítés és a tárolóban meghatározott kiszolgáló nem ugyanaz a
beállítás. Ne másolja át a VS Code beállításait az alkalmazásba, és ne feltételezze, hogy minden kliens
ugyanazt a konfigurációs sémát használja.
—

Telepítés előtt ellenőrizze a kiszolgáló kiadóját, forrását, a kért hozzáféréseket és az indítási parancsot.
A helyi kiszolgáló kódot futtat azon a gépen, amely elindítja.
Csak a gyakorlathoz szükséges eszközöket engedélyezze, és a végrehajtás engedélyezése előtt tekintse át az eszközök jogosultságait.
Ne feltételezze, hogy egy kiszolgáló hozzáadása korlátlan hozzáférést ad,
vagy hogy az alkalmazás minden verzióját újra kell indítani; ellenőrizze az állapotát és az esetleges újratöltési
utasításokat.

## 2. lépés: Csatlakozás a Microsoft Learnhez

A [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
a hivatalos dokumentációban keres, és cikkeket, valamint kódmintákat kér le. A közzétett
végpont Streamable HTTP-t használ, és nem igényel hitelesítést.
A Streamable HTTP válaszokat eseményfolyamként is visszaadhat. Az eseményküldés a szerverről
((SSE)) az ilyen adatfolyamokhoz használt formátum; a régebbi SSE-átviteli mód ettől
különálló lehetőség.

1. A **Testreszabás** > **MCP**, részén keressen rá a Microsoft Learnre. Ha szerepel a listában, válassza ki,
   és tekintse át a telepítési utasításokat. Ha nem szerepel, adja hozzá egyéni
   kiszolgálóként a következő értékekkel:

   | Beállítás | Érték |
   | --- | --- |
   | Név | `Microsoft Learn` |
   | Átvitel | HTTP (Streamable HTTP), nem a régi SSE-átviteli mód |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Hitelesítés | Nincs; ne adjon meg hitelesítő adatokat |

2. Erősítse meg a végpontot, majd fejezze be a telepítést. A **Telepítve**, részen ellenőrizze
   a kapcsolat állapotát és a jelzett hibákat.
3. Egy olyan csevegésben, ahol a kiszolgáló elérhető, küldje el ezt:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Vizsgálja meg az eszköz meghívását, argumentumait és a visszaadott dokumentációs
   hivatkozásokat. Ha a modell úgy válaszol, hogy nincs eszközeredmény, az nem bizonyítja, hogy
   a kapcsolat működött. Ha az eszköz nem érhető el, vizsgálja meg a kiszolgáló állapotát,
   a szabályzati korlátozásokat és a hibákat; ne tekintse sikernek a választ.

A végpont a régi `2025-03-26` revíziót használva adott vissza eredményeket.
A `2026-07-28` támogatása nem igazolt; a sikeres keresés
nem bizonyítja, hogy az alkalmazás melyik revíziót használta.

A végpont böngészőben való megnyitása nem MCP-teszt. A Learn dokumentációja
megjegyzi, hogy a böngésző HTTP 405-ös választ adhat. A sikertelen kapcsolat sem indok
a TLS-ellenőrzés kikapcsolására vagy hitelesítő adatok hozzáadására ehhez a nyilvános végponthoz.

## 3. lépés: Saját stdio-kiszolgáló csatlakoztatása

Használja a [Python-számológépet](../../03-GettingStarted/samples/python/README.md).
Ez a következőket teszi elérhetővé: `add`, `subtract`, `multiply`, valamint `divide`, és nem igényel API-kulcsot
vagy adatbázist.

1. Egy terminálban lépjen a klónozott tároló `03-GettingStarted/samples/python` könyvtárába,
   aktiválja a minta README-fájljában leírt virtuális környezetet, majd futtassa:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   A környezet aktiválása után ugyanazok a parancsok működnek macOS és Linux rendszeren is.
   A következő kimenet várható: `1 passed`. A teszt a Python `-u` opciójával
   indítja el a számológépet a pufferelés nélküli kimenethez. A teszt a számológépet stdio-n keresztül ellenőrzi, nem pedig az alkalmazáshoz való
   kapcsolatát. Folytatás előtt oldja meg a függőségekkel vagy a teszttel kapcsolatos hibákat.
2. A **Testreszabás** > **MCP**, részén adjon hozzá egyéni kiszolgálót a következő beállításokkal.
   A mezők pontos elnevezése az alkalmazás verziójától függ; az alábbi régebbi képernyőkép
   a stdio-átviteli módot **Helyi**.

   | néven jelöli. | Érték |
   | --- | --- |
   | Név | `Calculator` |
   | Átvitel | stdio (Helyi), nem HTTP vagy régi SSE |
   | Parancs | A virtuális környezet Python-futtatható fájljának abszolút elérési útja |
   | Argumentumok | `-u`, majd a `mcp_calculator_server.py`abszolút elérési útja, két külön argumentumként |
   | Környezeti változók | A mintához nem szükséges |

   Például Windows rendszeren a parancs a következő lehet:
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   a szkript argumentuma pedig a következő:
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Cserélje le mindkettőt a saját elérési útjára. Ha egy útvonal szóközt tartalmaz,
   a végrehajtható fájlt tartsa külön az argumentumaitól. Adja meg a `-u` értéket
   a szkript elérési útja előtt, és az űrlap argumentummegadási szabályainak megfelelően
   a szkript elérési útját egyetlen argumentumként őrizze meg. Ez a beállítás az alkalmazás kiszolgálófolyamatát külön konfigurálja a teszttől.

   ![Egy régebbi egyéni kiszolgáló-űrlap képernyőképe, amely a Helyi átviteli módot, a parancsot, az argumentumokat és a környezeti változókat mutatja.](../../../../translated_images/hu/config-stdio.7f605ca4d41a23a1.webp)

   A képernyőképen látható fájlrendszer-kiszolgálóra vonatkozó helykitöltő értékek nem használhatók ehhez a
   számológépes gyakorlathoz. A gazdagép indítja el a stdio-folyamatot; ne indítson
   külön HTTP-figyelőt, és ne adjon meg URL-t. Windowstól eltérő rendszeren válassza ki
   az adott operációs rendszerhez tartozó virtuális környezet Python-futtatható fájlját.

3. Mentse a konfigurációt, majd ellenőrizze a kiszolgáló állapotát és az elérhető eszközöket.
4. Egy olyan csevegésben, ahol a kiszolgáló elérhető, küldje el ezt:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Erősítse meg, hogy az `add` invokáció valóban lefutott ezekkel az argumentumokkal, és
   a következőt adta vissza: `8`. Opcionálisan próbálja meg újra a `divide`használatával, `a=10` és a `b=0`segítségével, hogy
   érvényes eredményként való értelmezés helyett megvizsgálja az eszközhibát.

stdio esetén az stdout továbbítja az MCP-üzeneteket. A kiszolgáló diagnosztikai üzenetei ehelyett a stderr kimenetre kerülnek.
Egy terminálban MCP-bemenetre váró folyamat önmagában nem bizonyítja sem a hibát, sem a sikert; az eszközök felderítését, listázását és meghívását MCP-klienssel ellenőrizze.
—

Az alkalmazás és a számológép közötti kapcsolatot, valamint a hibák megjelenítését itt nem teszteltük.
Az önálló teszt nem igazolja, hogy a telepített alkalmazás melyik
revíziót fogja használni.

## 4. lépés: Hitelesítés és környezeti változók beállítása

Hitelesítést igénylő HTTP-kiszolgáló esetén kövesse a szolgáltató útmutatóját.
Ha a szolgáltató OAuth-hitelesítést igényel, részesítse előnyben a gazdagép által támogatott OAuth-bejelentkezési folyamatot.
Az OAuth egy protokoll, amellyel korlátozott hozzáférés adható egy szolgáltatáshoz. Az OAuth
ügyfélazonosító azonosít egy klienst; ez nem hozzáférési
token, és önmagában a megadása nem fejezi be a hitelesítést.

Ha a szolgáltató kifejezetten API-kulcs fejlécet követel meg, csak a kiszolgáló
konfigurálására szolgáló mezőben adja meg, és ellenőrizze, hogyan tárolja azt a gazdagép. Ne illesszen be
tokeneket promptokba, képernyőképekre, forráskódba vagy megosztott konfigurációba. Távoli végpontokhoz
használjon HTTPS-t; a fejlesztési HTTP-figyelőt tartsa a
klienst futtató gép loopback interfészéhez kötve.

![Egy régebbi HTTP-kiszolgáló-űrlap képernyőképe, amely az URL-t, a fejléceket és egy opcionális OAuth-ügyfélazonosító-mezőt mutat.](../../../../translated_images/hu/config-http.b30537274d2c549a.webp)

Ez a régebbi űrlap a szállítási módhoz tartozó mezőket szemlélteti, nem pedig az összes szolgáltató OAuth-folyamatának igazolt
támogatását. A hitelesítő adatok tárolását, az OAuth-regisztrációt,
a tokenfrissítést és a hitelesített kapcsolatokat itt nem teszteltük.

stdio esetén a szükséges környezeti változókat a gyermekfolyamatnak adja át,
ne a parancsargumentumokba írja a titkos adatokat. Ne feltételezze, hogy az interaktív rendszerhéj tetszőleges változói öröklődnek.
A számológéphez nincs szükség titkos adatokra.
A hitelesítő adatokat nem igénylő kiszolgálók jogosultságait is ellenőrizze.

## A protokoll-kompatibilitás külön ellenőrzése

Az [MCP 2026-07-28 specification](https://modelcontextprotocol.io/specification/2026-07-28/)
alapérték, nem pedig általános érvényű állítás az összes gazdagépről és külső szolgáltatásról.

- [Verziókezelés:](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  minden modern kérés protokoll-metaadatokat tartalmaz; nincs `initialize`
  kézfogás. A kiszolgálók a következőt valósítják meg: `server/discover`, amellyel a kliensek lekérdezhetik a
  támogatott verziókat és képességeket.
- [Streamable HTTP esetén a](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  kérések POST-ot, verzió- és metódusfejléceket, valamint egyező kérésmetaadatokat használnak.
  `tools/call` Ehhez az is szükséges, hogy `Mcp-Name`a protokoll-munkamenetek és a régi GET SSE-adatfolyam
  megszűntek. Egy kérés válasza ettől még lehet SSE-adatfolyam.
- [stdio esetén](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  egy helyi gyermekfolyamat kommunikál a stdin és stdout csatornán. A stdio kiválasztása
  önmagában nem jelenti a modern protokoll kiválasztását.

A régi **SSE** átviteli mód nem azonos a
Streamable HTTP-kérésre adott SSE-válasszal. Csak akkor használja, ha szándékosan egy régi
szolgáltatáshoz csatlakozik kompatibilis klienssel. A régi kapcsolatokat régi protokollúként
rögzítse, ne a modern kompatibilitás bizonyítékaként.

A számológép önálló tesztje ellenőrzi a modern felderítést és a hívásokat, de nem bizonyítja,
hogy az alkalmazás melyik revíziót választotta. Saját kapcsolatánál jegyezze fel a gazdagép
buildjét, a kiszolgáló verzióját, az átviteli módot, a megfigyelt protokollrevíziót, az eszközargumentumokat,
valamint az eredményt vagy hibát. Az SDK-verziók és a zöld kapcsolati jelzés nem jelentenek hálózati
bizonyítékot.

## Hibaelhárítás

| Tünet | Ellenőrizendő |
| --- | --- |
| A Microsoft Learn nem szerepel a listában | Adja hozzá egyéni HTTP-kiszolgálóként a fenti URL használatával; ellenőrizze a szervezeti szabályzatot és a hálózati hozzáférést. |
| A számológép nem indul el | Ellenőrizze a Python és a szkript abszolút elérési útját, a kiválasztott stdio-átviteli módot, valamint hogy a függőségek telepítve vannak-e abban a Python-környezetben. Futtassa újra a pytest parancsot. |
| A számológép tesztje időtúllépéssel leáll a `server/discover` | ellenőrizze a Python- és SDK-verziókat, majd ismételje meg a tesztet. A teszt a kiszolgálót ezzel indítja: `-u`; ha továbbra sem sikerül, jegyezze fel a hibát, és ne feltételezze, hogy a kapcsolat működik. |
| Az alkalmazás számológépes kapcsolata időtúllépéssel leáll | Ellenőrizze, hogy a `-u` megelőzi-e a szkript elérési útját az alkalmazás kiszolgálóargumentumai között. Ha a kapcsolat továbbra sem működik, vizsgálja meg a kiszolgáló állapotát és a hibát. |
| Az eszköz nem érhető el a csevegésben | Ellenőrizze a kiszolgáló állapotát és az engedélyezett eszközöket a **Telepítve**, részen, majd tekintse át az engedélykéréseket vagy a hibákat. Erősítse meg, hogy a csevegés azt a környezetet használja, ahol a kiszolgáló elérhető. |
| A válasz nem tartalmaz eszközhívást | Kérje kifejezetten a megnevezett eszköz használatát, és vizsgálja meg a meghívást. Ne tekintse sikeres kapcsolatnak a közvetlen eszközhasználat nélküli választ. |
| A nullával való osztás hibát jelez | Ez várható: a minta elutasítja a nulla osztót. Sikeres eredményhez próbáljon ki egy nem nulla osztót. |

Hiba elhárítása érdekében ne kapcsolja ki a TLS-ellenőrzést, és ne osszon meg hitelesítő adatokat.

## Összefoglalás

Megtanulta, hogyan konfiguráljon üzemeltetett HTTP-kiszolgálót és helyi stdio-kiszolgálót,
majd hogyan különböztesse meg a tényleges eszközhívást a nem ellenőrzött választól. A hitelesítést,
az eszközök jogosultságait és a protokoll-kompatibilitást külön ellenőrizze,
amikor saját szolgáltatásait csatlakoztatja.

Végső ellenőrzésként magyarázza el, miért nem bizonyítja egy sikeres `add` eredmény, hogy az alkalmazás
a `2026-07-28`protokollt használta: egy kompatibilis, régi kapcsolat is ugyanilyen eredményt adhat.
Ha végzett, tiltsa le vagy távolítsa el a számológépkiszolgálót a **Testreszabás** >
**Telepítve** részén, ha már nincs rá szüksége.

Térjen vissza a [modul áttekintéséhez](../README.md#finish-the-journey) hogy válasszon egy
következő projektet, vagy megossza, amit tanult.

## További források

- [A GitHub Copilot alkalmazás testreszabása](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Az alkalmazás tárolókonfigurációjának referenciája](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Az alkalmazás tárolóbeállításaihoz a `.github/github-app.yml` formátumot használja; ne feltételezze, hogy ez egy
  MCP-kiszolgáló-konfigurációs séma.
- [Microsoft Learn MCP-kiszolgáló](https://learn.microsoft.com/en-us/training/support/mcp)
- [MCP-közösségi kommunikációs csatornák](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->