# Esettanulmány: Azure AI utazási ügynökök

## Áttekintés

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
egy többügynökös referenciaprogram. Orkesztrátora értelmezi az utazási
kérést, és MCP-ügyfeleken keresztül speciális eszközöket hív meg. Az MCP szabványosítja ezeket az
eszköz-interakciókat; önmagában nem vezényli az ügynököket, és nem tárol beszélgetéseket.

Ez a lecke erről szól [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Középhaladó. **Idő:** 20–40 perc, a beállítást, a letöltéseket,
valamint a felhőkiépítést nem számítva. Végezze el a [dokumentációs esetet](./docs-mcp/README.md)
először. Ehhez a vizsgálathoz böngészőre és a hivatkozott forrásra van szükség; az alkalmazás futtatása
nem kötelező.

Az *orchestrátor* olyan alkalmazáskód, amely lépéseket koordinál. Egy MCP-kliens
összekapcsolja ezt az alkalmazást egy kiszolgálóval, amely eszközöknek nevezett műveleteket tesz elérhetővé.

Ez a leírás az upstream
[README-t a c80ca461 revízióban követi](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
amelyet 2026. december 3-án ellenőriztek. A külső alkalmazás és az
MCP 2026-07-28 közötti kompatibilitását itt nem ellenőriztük. Az architektúra leírása nem bizonyítéka a
protokolltámogatásnak vagy az éles üzemi felkészültségnek.

## Tanulási célok

- Különböztesd meg az alkalmazás-összehangolást az MCP-eszközök elérésétől.
- Kövesd végig a felhasználói kérést a specializált szolgáltatásokon át egészen a felhasználói felületig.
- Hasonlítsd össze az összehangolási keretrendszereket, miközben változatlanul tartod az eszközök hozzáférési határát.
- Azonosítsd, hová tartozik a telepítés, az identitáskezelés, a modellkövetkeztetés és a megfigyelhetőség.

## Architektúra

![Utazási alkalmazás felhasználói felülete, orchestratorok és függetlenül hosztolt MCP-eszközszerverek](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

A felsőbb szintű alkalmazás három önálló orchestrációs lehetőséget dokumentál:
**LangChain.js**, **LlamaIndex.TS**, és **Microsoft Agent Framework**. Mindegyik
orchestrátor ügynököket és MCP-klienseket koordinál. Az MCP-kiszolgálókat egymástól függetlenül valósítják meg
Pythonban, Node.js-ben, Javában és .NET-ben.

A dokumentált ügynöki feladatkörök:

| Komponens | Felelősség |
|---|---|
| Ügyfélkérések értelmezése | Az utazási preferenciák kinyerése a felhasználó kéréséből. |
| Úti cél ajánlása | Úti célok javaslata ezen preferenciák alapján. |
| Útiterv készítése | Útiterv és utazási terv összeállítása. |
| Echo Ping | Példa egy kis MCP-kiszolgálóra kapcsolódási ellenőrzésekhez. |

A konténerek támogatják az Azure Container Appsbe történő telepítést. Az upstream README
az OpenTelemetry műszerezését és az Aspire Dashboardot is ismerteti. Az
orchestrátor, a modell-szolgáltató és az MCP-kiszolgálók különálló felelősségi körök: egy
modellvégpont megváltoztatásához nem kell módosítani az eszköz bemeneti sémáját.

Ne feltételezd, hogy minden üzembe helyezés tartalmazza az Azure AI Search szolgáltatást, vagy hogy egy MCP
szerver kezeli a beszélgetést, illetve hogy a rendszer csupán azért engedélyez identitásvezérlőket,
mert az alkalmazás az Azure-ban fut. Ellenőrizd a kiválasztott upstream változatot
és az üzembehelyezési konfigurációt ezeknek a tulajdonságoknak a megléte szempontjából.

## Utazási kérelem követése

Vegyük a következő kérést: „Tervezz meg egy háromnapos párizsi látogatást múzeumokkal és közösségi
közlekedéssel.”

1. A felhasználói felület elküldi a kérést a kiválasztott alkalmazás-orkesztrátornak.
2. A lekérdezésértelmező komponens kinyeri az úti célt, az időtartamot és
   a preferenciákat. A gazdagép megőrzi a szükséges beszélgetési állapotot.
3. Az orkesztrátor MCP-kliensekkel hívja meg a megfelelő úti célhoz és
   útitervhez tartozó eszközöket. Minden szerver külön ellenőrzi az eszközei argumentumait.
4. Az orkesztrátor egyesíti az eszközök eredményeit a modell kimenetével, majd visszaküld egy tervet
   a felhasználói felületnek.
5. A megfigyelhetőségi rendszer rögzíti az egyes hívásokat, hogy a hibák
   megkülönböztethetők legyenek a hiányos vagy nem támogatott ajánlástól.

Ez a dokumentált összetevők fogalmi nyomon követése, nem rögzített
végrehajtás. Az utazási ajánlások nem megerősített foglalások. Minden olyan bővítmény
amely foglal vagy fizet, kifejezett jóváhagyást és szerveroldali engedélyezést igényel;
az eszközannotációk útmutatások, nem jogosultság-érvényesítési mechanizmusok.

## Gyakorlati vizsgálat

Kövesse az upstream
[beállítási és architektúrára vonatkozó útmutatót](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
a kiválasztott verzióhoz, ne pedig egy régi telepítési szkriptet másoljon.

1. A hivatkozott README-ben keresse meg az architektúra-diagramot, és válasszon ki egy
   orchestrátort. Azonosítsa a diagramon a felhasználói felületet, az orchestrátort és az eszközszervereket.
2. Jegyezze fel a párizsi kérés útját a felhasználótól az útiterv-szolgáltatásig
   és vissza. Hasonlítsa össze a [fenti fogalmi nyomvonallal](#follow-a-travel-request).
3. Opcionális: vizsgálja meg a kiválasztott implementációt, hogy nyomon kövesse egy eszköz sémáját és
   implementációját. Jegyezze fel a bemeneteit, kimeneteit, adatforrásait és hibáit.
4. Ha saját környezetben futtatja, vizsgálja meg a tényleges protokollverziót.
   Az MCP 2026-07-28 esetén küldjön kérést a `2026-07-28` verzióval a
   `_meta` (például `server/discover`majd ellenőrizze `supportedVersions`),
   majd listázza ki és hívjon meg egy csak olvasásra szolgáló eszközt. Egy működő `initialize` kézfogás azt bizonyítja,
   hogy csak a régi verziókkal való együttműködés működik, a jelenlegi protokoll támogatása viszont nem.
5. Hasonlítsa össze ugyanezt az eszközhatárt egy másik orchesztrációs változatban. Válassza külön
   a keretrendszer-specifikus állapotot a protokollüzenetektől és az üzleti logikától.

Az upstream helyi előnézet a Docker Model Runner szolgáltatást és egy nagy modellt használ; ez
nem része ennek a modulnak az offline Python-tesztcsomagjának. Az Azure-telepítés létrehozhat
díjköteles erőforrásokat. Futtatás előtt tekintse át az előfeltételeket, a költségbecsléseket, az identitásbeállításokat,
és az erőforrások eltávolítására vonatkozó utasításokat.

Ha megváltozott a forrás elérési útja, a fent rögzített README-t használd ahelyett, hogy azt feltételeznéd
hogy a legfrissebb ág azonos. Ha egy helyi modell vagy konténer nem indul el,
ellenőrizd a forrásoldali előfeltételeket és naplókat; az ábrás feladat nem
igényel telepítést.

## Ellenőrizd, mennyire értetted meg

Melyik komponens koordinálja az ügynököket? Az orchestrator végzi; az MCP továbbítja
a kliens-szerver eszközkéréseket. Egy ajánlás nem jelent megerősített foglalást.
Foglalási eszköz esetén követelj meg kifejezett jóváhagyást, és a jogosultság-ellenőrzést a
szerveren végezd el, ne csak a promptban.

## Átvihető minták

Az orchestráció maradjon az alkalmazásban, tegyünk elérhetővé szűk eszközinterfészeket, és
ellenőrizzük az adatokat a szerverhatáron. A védett HTTP-eszközöknél kérésenkénti identitást és engedélyezést használjunk
ahelyett, hogy egy korábbi kapcsolatra vagy munkamenet-azonosítóra támaszkodnánk. Részesítsük előnyben
az
[aktuális MCP-engedélyezési folyamatot](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a védett távoli szerverek esetében; a stdio hitelesítő adatait a környezetből kérjük le.

Ezek tervezési ajánlások az Ön megvalósításához, nem pedig annak állításai, hogy
minden upstream változat már megvalósítja őket.

## Hivatkozások

- [Azure AI utazási ügynökök forrása](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [MCP 2026-07-28 verziókezelése](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Helyi modern MCP-dokumentációs kliens](./docs-mcp/solution/python/README.md)

## Mi következik

- Előző: [Dokumentáció lekérése](./docs-mcp/README.md)
- Opcionális következő eset: [Azure DevOps-elemek frissítése YouTube-ról](./UpdateADOItemsFromYT.md)
- Vissza: [Esettanulmányok áttekintése](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->