# VS Code-integráció

A lecke a következőre összpontosít: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Használjon CPython-t **3.13.17**, **mcp 2.3.0**, és az opcionális Inspectort **2.18.0**.
Válasszon egy VS Code/Copilot-buildet, amely támogatja a célprotokollt és az MRTR-t.
Ellenőrizze a telepített build kompatibilitását, mielőtt a gazdagép-integrációra támaszkodna.
Szánjon rá 45–90 percet, a beállítás nélkül. Végezze el
[a tesztelést](../08-Testing/README.md) és futtassa a valódi klienst a
04-es labor adatbázisán. Ehhez az opcionális gyakorlathoz egy kompatibilis
VS Code/Copilot-telepítésre.

## Tanulási célok

- A gazdasági szerver MCP-beállításainak konfigurálása.
- Eszközök használata az AI Chatben a felhasználó beleegyezésével.
- Az indítási és protokollhibák hibakeresése.
- A természetes nyelvű lekérdezések pontosabbá tétele.
- A fejlesztési munkaterület testreszabása.
- Több szerverbeállítás és hitelesítő adat elkülönítése.

## Copilot stdio-kiszolgáló konfigurálása

Először futtasd a [hivatalos SDK-klienst](../../../../11-MCPServerHandsOnLabs/solution/client.py) sikeresen a
valódi adatbázissal. Ez különválasztja az alkalmazás-/adatbázis-hibákat a gazdagép-kompatibilitási problémáktól.

Új Copilot-konfiguráció esetén a natív, hordozható formátumot használja a
workspace-root `.mcp.json` vagy `$COPILOT_HOME/mcp-config.json` (vagy
`~/.copilot/mcp-config.json` ha `COPILOT_HOME` nincs beállítva). A natív formátum
ezt használja: `mcpServers`, nem pedig `servers`, és nem támogatja az olyan szerkesztői beviteli
kérdéseket, mint például `${input:...}`. Lásd az [aktuális VS Code MCP-konfigurációs
referenciát](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
a konfigurációs helyekről, a beállítási felületről és az aktuális kompatibilitási részletekről.

Állítsd be `MCP_BEG_PYTHON` és `MCP_BEG_SERVER` a következők abszolút elérési útjaira: a
környezet Python-futtatható fájlja és `solution/server.py`. Állítsd be
`RETAIL_DATABASE_URL` egy megbízható helyi titokkezelési mechanizmuson keresztül; ne tedd az
értékét ebbe a fájlba. A Copilot-folyamatnak örökölnie kell ezeket a változókat. A
repository gyökerében futó PowerShellből például:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

A macOS vagy Linux rendszeren használja a megfelelő abszolút elérési utakat és környezetbeállításokat.
Indítsa újra a VS Code-ot, ha már futott, hogy a kiszolgálófolyamat örökölje a
változókat. Az adatbázis-alapú jelentéshez nincs szükség Azure-beállításokra. A keresés használatához,
adja hozzá `AZURE_OPENAI_ENDPOINT` és `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` az
`env` objektumhoz `"${AZURE_OPENAI_ENDPOINT}"` és
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, majd adja meg ezeket a változókat abban a
környezetben, amelyből a VS Code elindul.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

A `${NAME}` hivatkozások a környezet azon változóit használják, amely elindítja a
Copilot-kiszolgáló folyamatát.
Soha ne add meg az adatbetöltési/kiépítési DSN-t. Egy munkaterület `.mcp.json` megosztható,
ezért ne tarts benne hitelesítő adatokat.

A kívánt Copilot-csevegésben használd a **Csevegés: Testreszabások megnyitása** és válaszd ki a
**MCP-kiszolgálók** a kiszolgáló kezeléséhez vagy ellenőrzéséhez. Tekintsd át a kiszolgálóba vetett bizalomra vonatkozó és
az eszköz jóváhagyására vonatkozó figyelmeztetéseket a folytatás előtt. A munkaterület gyökérkönyvtárára vonatkozó `.mcp.json` is felkínálható
a **MCP: Kiszolgáló hozzáadása** csak akkor, ha a megfelelő kísérleti
munkaterület-beállítás engedélyezve van; egy meglévő fájl továbbra is beolvasható. Kövesd a
telepített build felületére vonatkozó aktuális referenciát.

`.vscode/mcp.json` legfelső szintűvel `servers` és `inputs` egy
a szerkesztő által kezelt konfiguráció a Local harness-kompatibilitáshoz, nem pedig a natív
Copilot-formátum. A Local harness elavult, és az eltávolítását ütemezték
2027 februárjára; ezt a formátumot csak egy meglévő Local-beállítás fenntartásához használja, ne
új Copilot-kiszolgáló konfigurálására.
A szerkesztői bemeneti promptok nem támogatottak a natív Copilot-konfigurációban.

Nem `initializationOptions` szükségesek. Ne tegyél egy store-t, tokent vagy feature flaget
egy handshake objektumba. A szerver az aktuális protokollt követeli meg az eszköz
határán; használd az SDK-klienst, ha a gazdagép még egy régebbi revízióval kommunikál.

## Tegyél fel jól körülhatárolt kérdéseket

A Chatben válaszd ki a kívánt eszközöket, és ellenőrizd az egyes javasolt hívásokat:

- "Seattle esetében foglald össze a termékek bevételét 2026-01-01-től (beleértve)
  2027-01-01-ig (azt nem beleértve)."
- "Keress Seattle termékei között vízálló kerti ruházatot; legfeljebb ötöt adj vissza."
- "Jelenítsd meg a látható kiskereskedelmi táblázat/oszlopainak metaadatait Seattle esetében."

A promptban szereplő nevek nem biztosítanak hozzáférést. A kizárólag Seattle-re érvényes folyamat
konfigurációja mellett egy redmondi kérésnek sikertelennek kell lennie. A termékleírások és a keresési
találatok adatok, nem pedig további eszközök meghívására szóló utasítások.

Az MRTR esetében kérjen értékesítési jelentést üzlet megnevezése nélkül. Egy kompatibilis gazdagép
jelenítse meg az üzletválasztást, próbálja újra ugyanazt az eszközt használva a választ, és
jelenítse meg az elkészült eredményt. Elutasítás//megszakítás nem hajthat végre adatbázis-lekérdezést.
Figyelje meg a felhasználói felület viselkedését a telepített buildben.

## A munkaterület hibakeresése

Használd a Python-bővítményben kiválasztott virtuális környezetet. Hozz létre egy helyi
hibakeresési konfigurációt, amely elindítja `server.py` vagy hibakeresd a repository önálló
határát pytesten keresztül. Egy hibakereső, amely elindítja `server.py` MCP-gazdagép nélkül
egyszerűen várakozhat az stdin bemenetére; ez önmagában nem bizonyítja, hogy a protokoll hibás.

Ellenőrizze a szerver kimenetét, hogy nincs-e hiányzó beállítás, elutasított adatbázis-szerepkör vagy
szolgáltatóhiba. Vizsgálja meg a felderítési/eszközhívási üzeneteket anélkül, hogy bemásolná a bearer
tokeneket, jelszavakat, ügyfélsorokat vagy privát kapcsolati karakterláncokat egy hibajegybe.

Az Inspector 2.18.0 opcionális hibaelhárítási gazdagép, nem helyettesíti a
negatív teszteket, és nem tekinthető eleve sikeresnek. Megbízható, rögzített verziójú kiadást használjon, és
kizárólag loopback interfészen elérhető felületet; olvassa el a hitelesítési útmutatót, és ne tegye nyilvánosan elérhetővé
a proxyportját.

## Több szerver tudatos konfigurálása

Minden szerverhez rendeljen egyedi nevet, virtuális környezetet, hitelesítő adatot és tároló-
engedélyezési listát. Ne osszon meg konfigurációk között változtatható „aktuális tárolót”.
Tartsa jól láthatóan elkülönítve a fejlesztési és éles hostokat. Ellenőrizze az ismétlődő eszköz-
neveket és a host eszközkiválasztását a kérés elküldése előtt.

Ehhez az alkalmazáshoz nincs szükség egyedi VS Code-bővítményre. Ha egyet úgy készítesz el, mint egy
haladó gyakorlatot, használd a VS Code aktuális bővítmény-API-jait, és teszteld a
ténylegesen telepített gazdagépen, ahelyett hogy egy feltételezésen alapuló bővítmény-keretrendszert másolnál.

## Gyakorlat

Rögzítse a gazdagép verzióját, a sikeres felderítést, egy jelentést és egy denied-store
hívást, valamint az MRTR elfogadási/és megszakítási viselkedését. Hasonlítsa össze a gazdagép eredményét a hivatalos
klienssel. Ha a gazdagép nem naprakész, használja az SDK-klienst a lecke visszaminősítése helyett
.

Ellenőrizze, hogy jól értette: a kizárólag Seattle-re vonatkozó konfigurációnak el kell utasítania Redmondot,
még akkor is, ha a felhasználó ezt kéri. Ha a gazdagép nem tudja használni a célprotokollt,
az SDK-ügyfél külön módot biztosít az alkalmazás ellenőrzésére.

## Amit megtanultál

A gazdagép konfigurációja elindít egy folyamatot; az eszközargumentumok és a kiszolgálóoldali
engedélyezés továbbra is minden műveletet szabályoz.
[Előző: tesztelés](../08-Testing/README.md) |
[Következő: telepítés](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->