# Monitorozás és megfigyelhetőség

Ez a lecke a következőkre épül: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Használja a CPythont **3.13.17**, **mcp 2.3.0**, és az opcionális Inspectort **2.18.0**.
Kezdje a következő által már kibocsátott telemetriával:
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) és [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Szánjon rá 45–90 percet, a beállítást és az erőforrások létrehozását nem számítva. Végezze el a
[tesztelést](../08-Testing/README.md); az opcionális felhőgyakorlathoz egy
jóváhagyott Azure Monitor-erőforrásra és külön konfigurált exportra is szükség van.

## Tanulási célok

- Tervezze meg az Application Insights integrációját.
- Tervezzen strukturált, adatvédelmi szempontokat figyelembe vevő naplókat.
- Gyűjtsön érdemi teljesítménymutatókat.
- Konfiguráljon használható riasztásokat.
- Készítsen üzemeltetési irányítópultokat.
- Alakítson ki incidensek elhárítására szolgáló eljárásokat.

## A megvalósított helyi útvonal megfigyelése

Az eszközművelet burkolója monotón órával méri az eltelt időt, és
stabil eszköznevet, valamint időtartamot naplóz a stderr fájlba. A várt hibáknál a naplóbejegyzés a
típusát tartalmazza; az adatbázis/szolgáltatói adapterei kitakarják a privát válaszrészleteket az eszköznek szánt
hibaüzenetből. A folyamat soha nem ír diagnosztikai adatokat az MCP stdout
csatornájára.

`tool_finished` azt jelenti, hogy a művelet véget ért, **nem** pedig azt, hogy sikeres volt. Vesse össze
a `tool_failed` naplóbejegyzést az eszköz eredményével; ne használja a befejezett események számát
sikerességi mutatóként. Egy éles környezetben használt expornak kifejezett, korlátozott értékkészletű
kimenetcímkét és kérésekkel való korrelációt kell rögzítenie egyetlen eseményben/spanben.

A jelentéskészítő eszköz a megtisztított sorok számát is kiírja (`sales_summary row_count=N`)
a stderr fájlba ugyanazon az üzemeltetési naplózón keresztül. Nem küld protokollszintű naplózási
értesítéseket, mert az MCP naplózási képessége 2026-07-28-án elavulttá vált.
Azt a kérést, amely megadja a `io.modelcontextprotocol/logLevel` metaadatkulcsot,
továbbra sem éri el semmilyen ilyen értesítés, és ez nem változtatja meg az üzemeltetési naplózást, illetve nem hoz létre
tartós naplózási állapotot.

Futtassa a vezetékes tesztet a viselkedés megfigyeléséhez. A teszt rögzíti a szerver stderr kimenetét,
és ellenőrzi, hogy a stdout csak JSON-RPC-adatokat tartalmaz:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Ezek üzemeltetési jelzések, nem auditálási szintű, tartós eseménytárak, és nem
jelentenek független bizonyítékot a jogosultságkezelésre. Soha ne vegyen fel telemetriába SQL-értékeket, nyers promptokat,
vektorokat, tokeneket, DSN-eket, ügyféladatokat vagy érzékeny eszközeredményeket.

## Az Application Insights hozzáadása külön gyakorlatként

Az **exportra** az alkalmazás küld telemetriát egy megfigyelhetőségi szolgáltatásnak.
Az Application Insights az opcionális gyakorlathoz használt Azure-szolgáltatás.
A **hisztogram** méréseket tartományokba csoportosít, így segít megjeleníteni az eloszlásukat.

Jóváhagyott Azure-környezet esetén kövesse az aktuális
[Azure Monitor OpenTelemetry Python útmutatót](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Válasszon ki és rögzítsen egy kompatibilis Azure Monitor-disztribúciót egy külön, ellenőrzött
függőségi módosításban, majd egyszer, a folyamat indulásakor konfigurálja. Ez a helyi alkalmazás
nem telepít felhőalapú exportert, és nem állítja, hogy telemetriát továbbított.

1. Azonosítsa a jóváhagyott Application Insights-erőforrást és az adatmegőrzési/hozzáférési
   szabályzatot. Az exporter konfigurációját védett folyamatbeállításokon keresztül adja meg.
1. Műszerezze az eszköz belépési/és kilépési pontját, a kapcsolatpoolból való kapcsolatfelvételt, az SQL-végrehajtást és a szolgáltatói
   hívásokat szülő- és/gyermek-spanekkel. Ne rögzítsen adatbázis-utasításokat vagy érzékeny értékeket tartalmazó
   kéréstörzseket.
1. Rendelje hozzá a helyi kimenet/és az időtartam eseményeit számlálókhoz és hisztogramokhoz, korlátozott
   eszköz-/és állapotcímkékkel. Az adattár/ügyfél-/és termékazonosítóit ne használja mutatócímkékben.
1. Ellenőrizze a környezet továbbadását párhuzamos kérések és megszakítás esetén; ne maradjon felhasználói
   vagy bérlői környezet egy újrafelhasznált kapcsolathoz/feladathoz kötve.
1. Hozzon létre mesterséges sikeres, megtagadott adattárhoz irányuló, időtúllépéses és szolgáltatói hibát.
   Ellenőrizze az események beérkezését, az adatok kitakarását, a mintavételezést és a kiürítés/leállításkori viselkedését.

Ehhez a gyakorlathoz exportra kell telepítenie és konfigurálnia, majd meg kell erősítenie,
hogy az Application Insights megkapja az eseményeket. Kövesse a telepített
SDK/exporterének aktuális API-jait, ne másoljon bizonytalan műszerezési példákat.

## Olyan mutatókat válasszon, amelyek választ adnak az üzemeltetési kérdésekre

| Kérdés | Jelzés | Riasztás előtt ellenőrizendő |
| --- | --- | --- |
| Kapnak a felhasználók jelentéseket? | Hívások eszközönként/kimenet és hibaarány | Minimális kérésszám és hiányzó telemetria |
| Túlterhelt az adatbázis? | Várakozás a kapcsolatpoolra és a parancs időtartama | Replikák száma, a pool maximális mérete és az adatbázis kapcsolati korlátja |
| Lassul a keresés? | Szolgáltatói késleltetés/429-es válaszok és lekérdezés időtartama | Kvóta, a vektorkorpusz mérete és az indexelési terv |
| Vizsgálják valamelyik védelmi határt? | Megtagadott adattár/token-/és eredetesemények | Korreláció és téves pozitív találatok a titkok felfedése nélkül |
| Visszaesést okozott egy kiadás? | Késleltetés-/és hibák összehasonlítása verziónként | Hasonló kérésösszetétel, időablak és mintanagyság |

Az irányítópulton jelenjen meg a kérések száma, a hibák, a késleltetés percentilisei, az adatbázis-
várakozás, a szolgáltatói korlátozások és a telepítés verziója. Különítse el a nulla aktivitást
a hiányzó telemetriától. Mért alapértékeket és szolgáltatási szintű célokat használjon,
ne pedig kitalált százalékos/késleltetési küszöbértékeket, amelyeket egy példából másolt át.

## Készítsen használható eljárásrendet

Minden riasztáshoz rögzítse az érintett szolgáltatást, a súlyosságot, a felelőst, a vizsgálati lekérdezést,
a biztonságos enyhítő intézkedést, az eszkaláció útvonalát és a helyreállítás ellenőrzését.

Megnövekedett eszközhibák esetén hasonlítsa össze az eszközök kimeneteit a kapcsolatpool és a/szolgáltató hibáival.
Lassú válaszok esetén különítse el a kapcsolatpoolhoz való csatlakozást, az adatbázisidőt, a beágyazás idejét
és a gazdagép/átjárójának idejét. Elkülönítési probléma esetén korlátozza a hozzáférést a
jóváhagyott folyamaton keresztül, és őrizze meg a megtisztított bizonyítékokat; soha ne kapcsolja ki az RLS-t a rendelkezésre állás
helyreállítása érdekében.

Az exporter meghibásodása nem tűnhet észrevétlenül egészséges inaktivitásnak. Kövesse nyomon az exportálás
kiürítési/hibáit külön, és határozzon meg korlátozott pufferelési/eldobási szabályzatot.
Az auditálási és monitorozási hitelesítő adatokhoz a legkisebb jogosultság elvét kell alkalmazni, és korlátozni kell az adatmegőrzést.

## Gyakorlat

Rögzítsen egy helyi sikeres jelentést, egy megtagadott adattárhoz irányuló kérést és egy függőségi hibát,
a privát argumentumok rögzítése nélkül. Készítsen irányítópultot és riasztási szabályt ezekből
az eseménymezőkből. A felhőgyakorlat során figyelje meg ugyanezeket a mesterséges eseteket
a kívánt erőforrásban.

Ellenőrizze, hogy megértette-e: `tool_finished` a sikeres és a sikertelen
műveleteket is tartalmazza. Önmagában nem használható sikerességi számlálóként.

## A tanultak

A telemetria akkor hasznos, ha megőrzi a kérés határait, az adatvédelmet és a kimenetek
jelentését. [Előző: üzembe helyezés](../10-Deployment/README.md) |
[Következő: bevált gyakorlatok](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->