# MCP-eszközök

Ez a lecke a következő specifikációra vonatkozik: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Az utolsó szakaszod: juss még tovább

**Előző:** [MCP-adatbázis- és RAG-laborok](../11-MCPServerHandsOnLabs/README.md)

**Szint:** Középhaladó. **Idő:** 20–40 perc az áttekintés és
az erőforrásai felfedezésére, a telepítést, a letöltéseket és a felhőalapú erőforrások kiépítését nem számítva.

Használja ezt az opcionális záró szakaszt az adatbázis- és RAG-laborok után az MCP-kiszolgálók
gazdaalkalmazáshoz való csatlakoztatásához: az
program, amely elérhetővé teszi a kiszolgáló eszközeit egy AI-ügynök számára. Nincs szüksége
Azure-üzembe helyezésre vagy futó adatbázisra az itt található gyakorlatokhoz.

A kliensek, szerverek, eszközök és az eszközök biztonságos használatával kapcsolatos ismereteket már el kellett sajátítanod az
[Alapfogalmak](../01-CoreConcepts/README.md) és a
[Biztonság](../02-Security/README.md)modulokban. Ha valamelyik kifejezés nem ismerős,
először tekintsd át ezeket a modulokat.

## Válaszd ki a következő lépésed

1. Kövesd az [MCP-szerverek használata a GitHub Copilot alkalmazásban](./01-copilot-app/README.md)
   című útmutatót, hogy csatlakoztass egy nyilvános dokumentációs szervert és egy helyi számológépet, majd vizsgálj meg
   egy valódi eszközeredményt. Az útmutató 45–90 percet vesz igénybe, a beállítást nem számítva.
2. Hasonlítsd össze a gazdagép és a szerver viselkedését a jelenlegi specifikációval. Egy
   sikeres eszközhívás önmagában nem bizonyítja, hogy melyik protokollverziót használták.
3. Az alábbi források segítségével fedezz fel egy, a munkád szempontjából releváns szervert. Csatlakoztatás előtt tekintsd át
   a közzétevőjét, az engedélyeit és a biztonsági útmutatóját.

## Ellenőrizd a tudásodat

Mielőtt folytatnánk, magyarázd el a különbséget egy MI-válasz és egy eszköz
eredménye között. Egy válasz szerverhívás nélkül is létrejöhet; egy eszköz eredménye
szerverhívást és a visszakapott adatokat mutatja.

## Hivatalos MCP-erőforrások

- 📘 [MCP-dokumentáció](https://modelcontextprotocol.io/) –
  Részletes oktatóanyagok és felhasználói útmutatók
- 📜 [MCP-specifikáció (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
  Protokollarchitektúra és műszaki referenciák
- 🧑‍💻 [MCP GitHub-szervezet](https://github.com/modelcontextprotocol) –
  Nyílt forráskódú SDK-k, eszközök és kódminták
- 🌐 [MCP-közösség](https://modelcontextprotocol.io/community/communication) –
  Csatlakozz a beszélgetésekhez, és járulj hozzá a közösséghez
- 🔒 [MCP Azure biztonsági útmutató](https://microsoft.github.io/mcp-azure-security-guide/mcp/)
  Biztonsági ajánlott gyakorlatok és kockázatcsökkentő intézkedések

## Közösség és támogatás

### Segítség kérése

- **Azure AI Discord**: [Csatlakozz szakértői segítségért](https://discord.com/invite/ByRwuEEgH4)
- **MCP-közösség**: [Csatlakozz a szélesebb körű MCP-beszélgetésekhez](https://modelcontextprotocol.io/community/communication)

## Fejezd be az utazást

A bemutató után válassz egy feladatot, amelyet MCP-vel szeretnél továbbfejleszteni, és határozd meg a
minimálisan szükséges eszközöket és adatokat, és ellenőrizd az engedélyeiket, mielőtt csatlakoztatnál
egy szervert. Térj vissza a [tananyag kezdőlapjára](../README.md) hogy újra áttekints egy témát, vagy
megoszd a fent említett közösséggel, amit megtanultál.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->