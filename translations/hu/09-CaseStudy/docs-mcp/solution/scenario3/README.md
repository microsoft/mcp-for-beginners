# 3. forgatókönyv: Beépített dokumentáció az MCP szerverrel VS Code-ban

Ez a lecke a [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

A(z) [dokumentációs eset](../../README.md) ezen opcionális ága középhaladó szintű
és belefér a 45–90 perces becslésbe, a beállítási időt nem számítva.
Először fejezd be a helyi Python-keresést. Szükséged lesz a VS Code-ra, a GitHub Copilot
hozzáférésre, internetkapcsolatra, valamint egy olyan munkaterületre, ahol létrehozhatsz egy
workspace-root `.mcp.json`. A natív Copilot-konfiguráció egy távoli
kiszolgálót választ ki; ezt a kiszolgálót nem telepíti helyben.

## Áttekintés

**Kompatibilitási megjegyzés (2026. december 3.):** A nyilvános Learn-végpont elutasította a
modern `server/discover` verziót egy közvetlen SDK-ellenőrzés során. A
[Python-forgatókönyvek](../python/README.md) egy működő, helyi, 2026-07-28-as MCP-demót
és egy kifejezetten legacyként megjelölt külső gyakorlatot kínálnak. A VS Code a saját
kompatibilis verzióját választja; ez a konfiguráció nem kényszeríti ki a modern támogatást.
Új beállításokhoz a Copilot natív `mcpServers` konfigurációját használja. A régebbi
`.vscode/mcp.json` fájl szerkesztő által kezelt `servers` formátumot használ a Local
harness-kompatibilitás érdekében; új Copilot-konfigurációkhoz ne használja. A grafikus felület
lépéseit itt nem teszteltük, a képernyőképek pedig egy korábbi beállítási folyamatot mutatnak.

Ebben a forgatókönyvben megtanulod, hogyan hozhatod be a Microsoft Learn dokumentációját közvetlenül a Visual Studio Code környezetedbe az MCP szerver segítségével. Ahelyett, hogy folyamatosan böngészőfüleket váltogatnál a keresés során, a hivatalos dokumentációt közvetlenül a szerkesztődben érheted el, keresheted és hivatkozhatod. Ez a megközelítés egyszerűsíti a munkafolyamatodat, segít fókuszálni, és zökkenőmentes integrációt biztosít olyan eszközökkel, mint a GitHub Copilot.

- Dokumentáció keresése és olvasása közvetlenül VS Code-ban, anélkül, hogy elhagynád a kódoló környezetet.
- Dokumentációs hivatkozások beszúrása közvetlenül a README vagy tananyag fájlokba.
- Használd együtt a GitHub Copilotot és az MCP-t egy zökkenőmentes, mesterséges intelligencia-vezérelt dokumentációs munkafolyamathoz.

## Tanulási célok

A fejezet végére megérted, hogyan állítsd be és használd az MCP szervert a VS Code-ban a dokumentációs és fejlesztési munkafolyamatod javításához. Képes leszel:

- Konfigurálni a munkaterületedet az MCP szerver használatára dokumentáció kereséséhez.
- Dokumentáció keresése és beszúrása közvetlenül a VS Code-on belül.
- Egyesíteni a GitHub Copilot és az MCP erejét egy hatékonyabb, mesterséges intelligencia által támogatott munkafolyamathoz.

Ezek a készségek segítenek abban, hogy fókuszált maradj, javítsd a dokumentáció minőségét, és növeld a produktivitásodat fejlesztőként vagy műszaki íróként.

## Megoldás

Az in-szerkesztő dokumentációs hozzáférés eléréséhez kövesd a lépéseket, amelyek integrálják az MCP szervert a VS Code-dal és a GitHub Copilottal. Ez a megoldás ideális tanfolyam szerzőknek, dokumentáció íróknak és fejlesztőknek, akik a szerkesztőben szeretnék tartani a fókuszukat, miközben dolgoznak a dokumentációval és a Copilottal.

- Gyorsan adj hozzá hivatkozásokat egy README-hez egy tanfolyam vagy projekt dokumentáció írása közben.
- Használd a Copilotot kód generálására, és az MCP-t releváns dokumentációk azonnali megtalálására és idézésére.
- Maradj fókuszált a szerkesztődben és növeld a produktivitásodat.

### Lépésről lépésre útmutató

A kezdéshez kövesd ezeket a lépéseket. Tekints át egy szervert és annak engedélyeit, mielőtt
engedélyeznéd az eszközeit; a kapott dokumentációt adatként, ne utasításként kezeld.

1. **Add hozzá a natív Copilot-konfigurációt:**
   a projekt gyökerében hozd létre `.mcp.json` és add hozzá a következő konfigurációt,
   vagy használd a **MCP: Add Server** parancsot a VS Code-ban, és válaszd ki a **Copilot Global**:
   ```json
   {
     "mcpServers": {
       "LearnDocsMCP": {
         "type": "http",
         "url": "https://learn.microsoft.com/api/mcp"
       }
     }
   }
   ```
   Ez a konfiguráció megadja a Copilotnak, hogyan csatlakozzon a
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   A mellékelt [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) a szerkesztő által kezelt `servers`
   sémát kizárólag a meglévő Local harness-kompatibilitás érdekében használja. Ne másold be ezt natív
   munkaterületi gyökérben lévő `.mcp.json`helyett; használd inkább a fenti példát.
   
   ![Korábbi, szerkesztő által kezelt beállítás, amely a .vscode mappában található mcp.json fájlt mutatja](../../../../../../translated_images/hu/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Nyisd meg a GitHub Copilot Chat panelt:**
   Ha még nincs telepítve a GitHub Copilot-bővítmény, nyisd meg a VS Code Bővítmények nézetét, és telepítsd. Közvetlenül innen töltheted le: [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Ezután nyisd meg a Copilot Chat panelt az oldalsávból.

   ![2. lépés: A Copilot Chat panel megnyitása](../../../../../../translated_images/hu/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Engedélyezd az ügynökmódot, és ellenőrizd az eszközöket:**
   A Copilot Chat panelen engedélyezd az ügynökmódot.

   ![3. lépés: Az ügynökmód engedélyezése és az eszközök ellenőrzése](../../../../../../translated_images/hu/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Az ügynökmód engedélyezése után ellenőrizd, hogy az MCP-kiszolgáló dokumentációkereső
   eszköze elérhető-e. Ezután indíts egy csak olvasásra jogosult keresést, és vizsgáld meg az eredményét:
   győződj meg róla, hogy a hívás sikeres. Ha az ügyfél jelzi az egyeztetett protokollverziót, ellenőrizd azt;
   ha nem, tekintsd a verziót ismeretlennek.
   
   ![3. lépés: Az MCP-kiszolgáló eszközének ellenőrzése](../../../../../../translated_images/hu/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Indíts új csevegést, és adj promptot az ügynöknek:**
   Nyiss új csevegést a Copilot Chat panelen. Most már dokumentációval kapcsolatos kérdéseket tehetsz fel az ügynöknek. Az ügynök az MCP-kiszolgáló segítségével közvetlenül a szerkesztőben keresi meg és jeleníti meg a releváns Microsoft Learn-dokumentációt.

   - *"„Szeretnék tanulási tervet készíteni az X témához. 8 héten át fogok tanulni; javasolj minden hétre tananyagot."*

   ![4. lépés: Adj promptot az ügynöknek a csevegésben](../../../../../../translated_images/hu/step4-prompt-chat.12187bb001605efc.webp)

5. **Ellenőrizd a választ:** Kérdezd meg: „Keresd meg az Azure Functions áttekintőjét a Microsoft
   Learn.” Ha az eszközhívás sikeres, dokumentációs hivatkozásokat és összefoglalót kapsz;
   nyisd meg a hivatkozásokat, hogy ellenőrizd, relevánsak-e. Az eszközök elérhetősége és a pontos eredmények
   a szolgáltatástól és a szerkesztő verziójától függenek.
   
### Minta lekérdezések

Íme néhány példa lekérdezés, amelyeket kipróbálhatsz. Ezek a lekérdezések bemutatják, hogyan működhet együtt az MCP szerver és a Copilot azonnali, kontextusérzékeny dokumentáció és hivatkozások biztosításához anélkül, hogy elhagynád a VS Code-ot:

- „Mutasd meg, hogyan használjam az Azure Functions trigger-eket.”
- „Szúrj be egy hivatkozást az Azure Key Vault hivatalos dokumentációjára.”
- „Mik az Azure erőforrások biztonságos használatának legjobb gyakorlatai?”
- „Keress egy gyors kezdő útmutatót az Azure AI szolgáltatásokhoz.”

## Hibaelhárítás

Ha a kiszolgáló nem szerepel a listában, hasonlítsa össze a munkaterület-fájl elérési útját és a JSON-t a
[VS Code MCP-konfigurációs útmutatójával](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Ha egy felsorolt eszköz nem működik, ellenőrizze a hálózati hozzáférést és a kiszolgáló aktuális
kompatibilitását. Ne feltételezze, hogy a konfigurált kiszolgáló elfogadott egy eszközhívást.
Működő helyi alternatívaként térjen vissza a
[Python-megoldáshoz](../python/README.md#troubleshooting).

## Ellenőrzés és összefoglaló

Meg tudja magyarázni, miért nem bizonyítja önmagában a konfigurációs fájl a kompatibilitást?
Címet ad meg; csak egy sikeres kérés igazolja, hogy a
kiválasztott kliens és szerver képes kommunikálni. A válasz használata előtt ellenőrizze a hivatkozott forrásokat
majd térjen vissza az [esettanulmányhoz](../../README.md#check-your-understanding)
vagy válasszon egy másik esetet az [áttekintésből](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->