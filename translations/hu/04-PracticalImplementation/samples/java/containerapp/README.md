# Tartalombiztonsági kalkulátor

Ez a lecke a következőre épül: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Használja a Java 25 LTS-t (Temurin 25.0.5.1+2), a Maven 3.9.16-ot, a Spring Boot 4.1.2-t és a
LangChain4j 1.24.1-et. Az MCP-kliens kifejezetten a következőt választja: `2026-07-28`, örökölt
tartalék megoldás nélkül.

Ez a
[gyakorlati megvalósítási lecke](../../../README.md)opcionális, haladó ága, becsült időtartama 60–120
perc, a beállítás, a letöltések és a felhő-erőforrások létrehozása nélkül. Ismernie kell
a Javát, a HTTP MCP-szerver futtatását és a környezeti változókat.
Az offline tesztekhez nincs szükség Azure-erőforrásokra; a webes gyakorlathoz Microsoft
Foundry-modelltelepítés, Azure Content Safety-erőforrás és működő
kalkulátorszerver szükséges. A felhőszolgáltatások díjkötelesek lehetnek.

Végigköveti a prompt útját a szűrésen, a modellen és egy kalkulátort használó eszközön keresztül, és
azonosítja, mely ellenőrzések nem helyettesítik a hitelesítést vagy a jogosultság-ellenőrzést.
A LangChain4j egy Java-könyvtár, amely összekapcsolja a modellt az MCP-klienssel. Egy
végpont annak a címe, amelyen keresztül az alkalmazás elér egy szolgáltatást. A modelltelepítés
egy szolgáltatás végpontján elérhetővé tett modell.

## Rendszerarchitektúra

Ez a projekt egy olyan webalkalmazást mutat be, amely tartalombiztonsági ellenőrzést végez a felhasználói promptokon, mielőtt azokat a Model Context Protocol segítségével továbbítaná egy kalkulátorszolgáltatásnak (MCP).

![Szekvenciadiagram a promptok szűréséről, a kalkulátorhívásokról és a válaszok ellenőrzéséről.](../../../../../../translated_images/hu/plant.b079fed84e945b7c.webp)

A diagram „Figyelmeztetés megjelenítése” lépése nem teljes, ha a válasz nem biztonságos:
a megjelenített biztonsági elemzés a kifogásolt válasz szövegét is tartalmazza.

### Működés

1. **Felhasználói bevitel**: A felhasználó egy számítási promptot ír be a webes felületen
2. **Tartalombiztonsági ellenőrzés (Bemenet)**: A promptot az Azure Content Safety API elemzi
3. **Biztonsági döntés (Bemenet)**:
   - Ha a tartalom biztonságos (súlyossága < minden kategóriában 2 alatti), továbbításra kerül a kalkulátorhoz
   - Ha a rendszer potenciálisan ártalmasnak jelöli a tartalmat, a folyamat leáll, és figyelmeztetést jelenít meg
4. **Kalkulátorintegráció**: A biztonságos tartalmat a LangChain4j dolgozza fel, amely kommunikál az MCP-kalkulátorszerverrel
5. **Tartalombiztonsági ellenőrzés (Kimenet)**: A bot válaszát az Azure Content Safety API elemzi
6. **Biztonsági döntés (Kimenet)**:
   - Ha a bot válasza biztonságos, megjelenik a felhasználónak
   - Ha a bot válaszát potenciálisan ártalmasnak jelöli a rendszer, a válaszmező
     figyelmeztetést jelenít meg, a megjelenített biztonsági elemzés azonban továbbra is tartalmazza a
     kifogásolt válasz szövegét
7. **Válasz**: Eredmények (ha biztonságos) a felhasználó mindkét biztonsági elemzéssel együtt látja őket

## A Model Context Protocol használata kalkulátorszolgáltatásokkal

Ez a projekt bemutatja, hogyan használható a Model Context Protocol (MCP) a LangChain4j keretében MCP-kalkulátorszolgáltatások hívására. A megvalósítás egy 8080-as porton futó helyi MCP-szervert használ a kalkulátorműveletek biztosításához.

### Az Azure Content Safety beállítása

A tartalombiztonsági funkciók használata előtt létre kell hoznia egy Azure Content Safety szolgáltatáserőforrást:

1. Jelentkezzen be az [Azure Portalra](https://portal.azure.com)
2. Kattintson az „Erőforrás létrehozása” lehetőségre, és keressen rá a „Content Safety” kifejezésre
3. Válassza ki a „Content Safety” lehetőséget, majd kattintson a „Létrehozás” gombra
4. Adjon meg egy egyedi nevet az erőforrásnak
5. Válassza ki az előfizetését és az erőforráscsoportot (vagy hozzon létre egy újat)
6. Válasszon egy támogatott régiót (a [Régiók elérhetősége](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) részleteiért)
7. Válasszon megfelelő díjszabási szintet
8. Kattintson a „Létrehozás” gombra az erőforrás üzembe helyezéséhez
9. Az üzembe helyezés befejezése után kattintson az „Ugrás az erőforráshoz” gombra
10. A bal oldali ablaktáblán az „Erőforrás-kezelés” alatt válassza a „Kulcsok és végpont” lehetőséget
11. Másolja ki az egyik kulcsot és a végpont URL-címét a következő lépéshez

### Környezeti változók beállítása

Állítsa be a Microsoft Foundry-modell végpontját, az API-kulcsot és a meglévő
telepítés nevét abban a terminálban, amelyből elindítja az alkalmazást. Az alábbi
példa PowerShellhez készült; helyben cserélje le a helyőrzőket, és soha ne véglegesítsen kulcsokat:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

POSIX-shellben használja ezt: `export` a PowerShell helyett:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

A tartalombiztonsági funkciókhoz állítsa be a következőket:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

Az alkalmazásnak érvényes hitelesítő adatokra van szüksége. A hiányzó Content Safety-beállítások
helyőrző értékek használatát eredményezik, amelyekkel nem lehet hitelesíteni; a hiányzó
modellvégpont pedig megakadályozza az indítást. Ne illesszen be titkos adatokat a promptokba, és ne
osszon meg ilyen adatokat tartalmazó terminálkimenetet.

### Az MCP-kalkulátorszerver elindítása

Egy külön terminálban kövesse a
[Java-kalkátorszerverre vonatkozó utasításokat](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
a szerver lefordításához és localhost:8080 címen történő futtatásához. Tartsa futva az alkalmazás használata közben.
A kliens a következőhöz csatlakozik: `http://127.0.0.1:8080/mcp` Streamable
HTTP-n keresztül.

## A projekt leírása

Ez a projekt bemutatja a Model Context Protocol (MCP) és a LangChain4j integrációját kalkulátorszolgáltatások hívására. Főbb funkciók:

- Az MCP használata kalkulátorszolgáltatáshoz való kapcsolódásra alapvető matematikai műveletekhez
- Kétrétegű tartalombiztonsági ellenőrzés a felhasználói promptokon és a bot válaszain
- Üzembe helyezett Microsoft Foundry-modell integrációja LangChain4j használatával
- A Streamable HTTP átviteli mód használata az MCP-hez (LangChain4j `StreamableHttpMcpTransport`)
- Java 25 LTS-szel, Spring Boot 4.1.2-vel és LangChain4j 1.24.1-gyel készült

## Összeállítás és tesztelés

```powershell
mvn clean verify
```

Futtassa ezt innen: `04-PracticalImplementation/samples/java/containerapp` és
számítson a Maven következő `BUILD SUCCESS`kimenetére. Ha a Maven vagy a Java nem található, ellenőrizze a
telepített verziókat és a terminál `PATH`beállításait; ha a függőségek letöltése nem sikerül, ellenőrizze
a csomagnyilvántartás kapcsolatát, és a hiba kivizsgálása után próbálkozzon újra.

Az offline tesztek elindítanak egy helyi tesztszervert, és ellenőrzik, hogy az MCP-kliens képes-e
felderíteni, listázni és meghívni az eszközöket az előírt verzióval és HTTP-fejlécekkel.
Más tesztek tesztduplákkal helyettesítik a modellt és a Content Safety-szolgáltatásokat,
így Azure nélkül ellenőrizhetik a bemeneti és kimeneti szűrést. A kalkulátor
eszközlistája rögzített; a kliens nem iratkozik fel az eszközlista változásaira.

A Microsoft Entra ID a Microsoft identitás- és hozzáférés-kezelési szolgáltatása.
Az éles Content Safety- és Microsoft Foundry-modellhívások, az Entra ID és az Azure
üzembe helyezése külön hitelesítő adatokat igényel, és ezeket külön kell ellenőrizni.
A webalkalmazás alapértelmezés szerint a következő címen figyel: `127.0.0.1` ; mielőtt a saját gépén kívül más számára is elérhetővé tenné, tekintse át a hitelesítést és a
HTTP-védelmi intézkedéseket.

## Content Safety-integráció

A projekt ellenőrzi a felhasználói bemeneteket és a rendszer válaszait is:

1. **Bemenet ellenőrzése**: A rendszer az összes felhasználói promptot feldolgozás előtt elemzi az olyan ártalmas tartalomkategóriákra, mint a gyűlöletbeszéd, az erőszak, az önkárosítás és a szexuális tartalom.

2. **Kimenet ellenőrzése**: A rendszer a generált válaszokat is ellenőrzi a
   tartalombiztonsági szűrőkkel. Az elemzés megjeleníti az ellenőrzött szöveget,
   beleértve a kifogásolt válaszokat is.

A szűrés csökkenti a kockázatot, de nem garantálja, hogy minden ártalmas tartalom
felismerhető. Ellenőrizze, hogy az adott felhasználási esethez megfelelőek-e a szolgáltatás kategóriái és küszöbértékei.

## Webes kliens

Az alkalmazás felhasználóbarát webes felülettel rendelkezik, amely lehetővé teszi, hogy a felhasználók kapcsolatba lépjenek a Tartalombiztonsági kalkulátor rendszerével:

### A webes felület funkciói

- Egyszerű, áttekinthető űrlap számítási promptok megadásához
- Kétrétegű tartalombiztonsági ellenőrzés (a bemeneten és a kimeneten)
- Valós idejű visszajelzés a prompt és a válasz biztonságosságáról
- Színkódolt biztonsági jelzések az egyszerű értelmezés érdekében
- Letisztult, reszponzív kialakítás, amely különféle eszközökön működik
- Példák biztonságos promptokra a felhasználók útmutatásához

### A webes kliens használata

1. Indítsa el az alkalmazást:
   ```sh
   mvn spring-boot:run
   ```

2. Nyissa meg a böngészőt, és lépjen a következő címre: `http://localhost:8087`

3. Írjon be egy számítási promptot a megadott szövegmezőbe (például: „Számítsa ki 24,5 és 17,3 összegét”)

4. Kattintson a „Küldés” gombra a kérés feldolgozásához

5. Tekintse meg az eredményeket, amelyek a következőket tartalmazzák:
   - A prompt tartalombiztonsági elemzése
   - A kiszámított eredmény (ha a prompt biztonságos volt)
   - A bot válaszának tartalombiztonsági elemzése
   - Biztonsági figyelmeztetések, ha a rendszer a bemenetet vagy a kimenetet kifogásolta

A fenti példa esetén a sikeres válasznak a következő eredményt kell mutatnia: `41.8`
valamint mindkét biztonsági elemzést. A modell megfogalmazása eltérhet. Ha az indítás nem sikerül,
ellenőrizze a környezeti változókat, és győződjön meg róla, hogy a kalkulátor figyel a
8080-as porton. Ha a szűrés vagy a modellhívások nem működnek, ellenőrizze a megfelelő végpontot,
telepítést, hitelesítő adatokat és szolgáltatáshoz való hozzáférést; hibák megosztásakor ne tegyen közzé hitelesítő adatokat.
A helyi folyamatok leállításához nyomja meg a Ctrl+C billentyűkombinációt mindkét terminálban.
A gyakorlat befejezése után törölje az ehhez létrehozott felhő-erőforrásokat.

## Ellenőrzés és továbblépés

**Ellenőrzés:** A bemeneti ellenőrzésen való megfelelés azt jelenti, hogy a generált válasz biztonságos,
vagy hogy a felhasználó jogosult egy eszköz meghívására? Nem. Az alkalmazás külön ellenőrzi a
választ, a szűrés pedig nem ad jogosultságot és nem garantálja a
biztonságot.

Az alkalmazás ellenőrzi a promptot, elfogadott bemenet esetén meghívja a modellt és a kalkulátort,
majd ellenőrzi a választ. A példa helyi bemutató, nem pedig
éles környezetben használható biztonsági határ.
Térjen vissza a következőhöz: [lecke gyakorlata](../../../README.md#exercise) vagy folytassa a következővel:
[bevált gyakorlatok](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->