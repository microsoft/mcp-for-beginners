# Környezet beállítása

Ez a lecke a [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Használja a CPythont **3.13.17**, **mcp 2.3.0**, és az opcionális Inspectort **2.18.0**.
A [megoldás beállítása](../solution/README.md) a mérvadó futtatási útmutató.
A laborra 45–90 percet szánjon, a letöltések és a felhőerőforrások üzembe helyezésének ideje nélkül.
Először olvassa el a [biztonsági útmutatót](../02-Security/README.md) és készítse elő a Pythont, a Gitet és egy
szerkesztőt. Adatbázis és Azure az offline gyakorlathoz opcionális.

## Tanulási célok

- Fejlesztői eszközök telepítése és konfigurálása.
- Az opcionális szolgáltatói gyakorlatokhoz szükséges Azure-erőforrások üzembe helyezése.
- A PostgreSQL és az opcionális konténerek beállítása.
- A kapcsolat ellenőrzése az MCP használata előtt.
- A konfigurációs és függőségi hibák elhárítása.
- A fájlstruktúra és a fejlesztési munkafolyamat megismerése.

## Kezdje offline módban

Telepítse a támogatott CPython-kiadást a
[Python letöltései](https://www.python.org/downloads/release/python-31317/).
Git és egy szerkesztő használata. A tárház gyökérkönyvtárából, PowerShellben:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Ellenőrizze, hogy az interpreter ezt jelzi: `3.13.17`. Az offline tesztcsomag csak tesztelésre szolgáló
külső függőségeket használ a tényleges MCP SDK-val. Nincs szüksége adatbázis/felhő
hitelesítő adatokra. Ha az élő RLS-teszt kifejezetten kimarad, az elvárt, ha nincs
`TEST_DATABASE_URL`; ez nem jelenti az RLS működésének igazolását.

macOS-en/Linuxon ugyanazokat a parancsokat használja a `.venv/bin/python` helyett
Windows futtatható fájljának elérési útját, és a shell könyvtárelérési útjának/környezeti szintaxisát.
Ne kapcsolja ki a tanúsítvány-ellenőrzést a csomag letöltésének javításához.

## Valódi adatbázis konfigurálása

Használjon **erre a célra fenntartott, eldobható** PostgreSQL-adatbázist telepített pgvectorrel.
A PostgreSQL és a pgvector verzióinak elérhetősége szolgáltatónként és
telepítésenként eltér. A
[adatbázislaborban](../04-Database/README.md) hozza létre a sémát, töltse fel adatokkal, és
hozzon létre korlátozott jogosultságú bejelentkezést. A Transport Layer Security (TLS) védi a hálózati
forgalmat az alkalmazás és az adatbázis-szolgáltatás között.

Másolja a `.env.example` fájlba `.env` saját konfigurációs referenciaként. A Python
nem tölti be automatikusan ezt a fájlt. Az értékeket a shellen keresztül vagy a
gazdagép környezeti/titokkezelési mechanizmusával adja meg. `.env` fájlt a Git figyelmen kívül hagyja, és a konténer buildkörnyezetéből is ki van zárva. A környezeti változó egy megnevezett érték, amelyet egy folyamat kap; az adatforrásnév
egy folyamatnak átadott megnevezett érték; az adatforrásnév
DSN (olyan kapcsolati karakterlánc, amely azonosítja az) adatbázist és a bejelentkezést.
adatbázist és a bejelentkezést.

Állítsa be a `DATABASE_URL` értékét a korlátozott jogosultságú futásidejű bejelentkezés DSN-jére, és állítsa be a
`ALLOWED_STORES=seattle` értéket megbízható folyamatkonfigurációban. Ne tegyen jelszavakat
a parancselőzményekbe vagy verziókövetés alatt álló fájlba. A VS Code-ban használja a kérdésalapú
konfigurációt a [09. laborban](../09-VS-Code/README.md).

## A Microsoft Foundryt csak szükség esetén adja hozzá

értékesítési/séma/állapotellenőrző eszközeinek nincs szükségük beágyazási telepítésre. A kereséshez és
az adatbetöltéshez viszont igen. A szervezet jóváhagyott üzembehelyezési folyamatát követve:

1. Válassza ki a kívánt Azure-előfizetést, régiót, erőforráscsoportot és költségkeretet.
1. Helyezzen üzembe egy Azure OpenAI-erőforrást a Microsoft Foundryban, és telepítsen egy
   olyan beágyazási modellt, amely támogatja a mintában kért 1536 dimenziót.
1. Adja meg a futásidejű/adatbetöltési identitásnak a szükséges legkisebb jogosultságot, például
   `Cognitive Services OpenAI User`az erőforrásra korlátozva.
1. Állítsa be a `AZURE_OPENAI_ENDPOINT` értékét az erőforrás végpontjára, a
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` értékét pedig a **telepítés nevére**.
1. Jelentkezzen be helyben a jóváhagyott Azure CLI-identitásával, vagy használjon felügyelt
   identitást egy jóváhagyott Azure-környezetben.

Az erőforrás végpontja nem Foundry-projekt URL-je. Ne találgassa a modell
telepítésének nevét, elérhetőségét, tokenkorlátait vagy költségét egy példa alapján.
Kövesse [az aktuális beágyazási útmutatót](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
A felhőerőforrások üzembe helyezése és a díjköteles hívások opcionális gyakorlatok, nem részei
az alapértelmezett tesztparancsnak.

## Opcionális konténeres munkafolyamat

Használja a [mellékelt Dockerfile-t](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) helyi stdio
csomagolási gyakorlatként. Futtatás előtt olvassa el a [üzembe helyezési korlátozásokat](../10-Deployment/README.md)
A Docker telepítése, a virtualizáció engedélyezése vagy a felhőinfrastruktúra üzembe helyezése
nem szükséges az offline folyamathoz.

## Hibaelhárítás rétegenként

| Tünet | Ellenőrzés |
| --- | --- |
| SDK-importálási hiba | Ellenőrizze a kiválasztott interpretert és az `mcp==2.3.0` adott környezetben. |
| Hiányzó környezeti változó | Adja meg a megbízható `DATABASE_URL` értéket és a `ALLOWED_STORES`értéket; ne adjon hozzá megengedő alapértelmezéseket. |
| Nem sikerül az adatbázis-hozzáférés | Ellenőrizze külön a jelszót, a TLS-t, a hálózati útvonalat, a szerepkörtagságot, a sémát és a pgvector telepítését. |
| Üres jelentés | Ellenőrizze a szintetikus kezdőadatokat, a dátumokat és az engedélyezett üzletet. Ne tiltsa le az RLS-t. |
| Szolgáltatói 401-es hiba/403 | Ellenőrizze a külön szolgáltatói token célközönségét és az identitás erőforrásra korlátozott szerepkörét. |
| Szolgáltatói 404-es hiba | Ellenőrizze az erőforrás végpontját és a tényleges telepítésnevet. |
| Vektor-dimenzióhiba | Egyeztesse a sémát, az adatbetöltési és lekérdezési vektorokat, valamint a telepítés konfigurációját. Modellváltás után töltse be újra az adatokat. |
| A gazdagép régi protokollt használ | Frissítse a gazdagépet, vagy használja a hivatalos klienst; ne állítsa vissza ezt a mintát kézfogásra. |

## Gyakorlat

Futtassa az offline folyamatot egy frissen létrehozott virtuális környezetben. Jegyezze fel az interpretert,
az SDK verzióját, a parancs eredményét és a kifejezetten kihagyott teszteket. Ezután döntse el, hogy
üzembe helyez-e külső szolgáltatásokat; ezek eredményeit tartsa elkülönítve az offline bizonyítékoktól.

Ellenőrizze az eredményt: a pytestnek hibák nélkül kell lefutnia. A
`TEST_DATABASE_URL`nélkül az élő adatbázisteszt kimarad; ez a kihagyás nem bizonyítja,
hogy működik a PostgreSQL elkülönítése.

## A tanultak

A hasznos beállítás egy megismételhető helyi ellenőrzéssel kezdődik, nem a felhőbe telepítéssel.
[Előző: biztonság](../02-Security/README.md) |
[Következő: adatbázis-tervezés](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->