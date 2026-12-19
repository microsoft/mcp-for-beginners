# Alacsony szintű Python stdio-kiszolgáló

Ez a lecke a következőhöz készült: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ismerkedjen meg egy olyan kiszolgálóval, amely szabványos bemeneten és kimeneten keresztül kezeli az MCP-eszközkéréseket.
A gazdagép alfolyamatként indítja el a kiszolgálót, és JSON-RPC-üzeneteket cserél vele
(strukturált kéréseken és válaszokon) keresztül ezeken a folyamokon.

## Amit megtanul

Alacsony szintű kezelők használata az eszközök felsorolásához és a hívások ellenőrzéséhez.

## Előfeltételek

Szükséges a CPython **3.13.17** és **mcp==2.3.0**.

## Beállítás és futtatás

Ebből a könyvtárból:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

macOS vagy Linux rendszeren aktiválja a következővel: `source .venv/bin/activate`.
A kiszolgáló az stdin-re vár. Csatlakoztasson egy modern MCP-gazdagépet ennek a környezetnek a
Python-futtatható fájljával és a következőhöz vezető abszolút elérési úttal: `server.py`.
A diagnosztikai kimenetet tartsa az stderr-en: a stdout kizárólag JSON-RPC-t tartalmaz.
A kiszolgáló a megadott neveket és számokat az stderr-re naplózza. Használjon nem érzékeny
példaértékeket, és megosztás előtt tekintse át a naplókat.

## Amit megtanul

Az alacsony szintű `Server` a következőket fogadja: `on_list_tools` és `on_call_tool` kezelőket,
nem örökölt dekorátorokat használ. Elérhetővé teszi a következőket: `add`, `multiply`, `get_greeting`, valamint
`get_server_info`és `MCPServer`esetén az alacsony szintű kezelőnek ellenőriznie kell
az argumentumokat; ez a példa minden hívást az általa közzétett JSON-séma alapján ellenőriz.
A séma leírja az elvárt argumentumneveket és -típusokat.
Az érvénytelen argumentumok és az ismeretlen eszközök egyértelmű hibaválaszt eredményeznek.
Például a(z) `add` a következővel: `{"a": 5, "b": 3}` szöveget ad vissza `8`.

Futtassa a következőket: [megosztott Python-tesztek](../../../tests/python/README.md) a
adattár gyökérkönyvtárából. A tesztek megkeresik a valódi alfolyamatot, minden eszközt meghívnak, és
ellenőrzik a modern eredménymetaadatokat és a nem támogatott verziókra vonatkozó hibákat.

Forrásmintaként lásd: [a hivatalos, alacsony szintű kiszolgáló-útmutatót](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Próbálja ki a kiszolgálót

A megosztott tesztkövetelmények telepítése után futtassa ezt az adattár
gyökérkönyvtárából, ugyanabban a Python-környezetben:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

A kiválasztott teszteknek sikeresen le kell futniuk. Saját kiszolgáló-alfolyamatot indítanak, ezért
ha végzett, állítsa le a kiszolgálót az első terminálban.

## Hibaelhárítás

Ha az importálás nem sikerül, aktiválja azt a környezetet, amelyben a példa és a megosztott
tesztkövetelmények találhatók. Ha a felderítés időtúllépés miatt meghiúsul Windows rendszeren, próbálja meg beállítani a
`PYTHONUNBUFFERED=1` változót a tesztterminálban, majd futtassa újra a parancsot.
PowerShellben a következő paranccsal állíthatja be: `$env:PYTHONUNBUFFERED = "1"`.

## Ellenőrizze, mit tanult

Mit kell tennie ennek az alacsony szintű kezelőnek az eszközargumentumokkal? Ellenőrizze őket a
közzétett séma alapján az eszköz futtatása előtt.

## Összefoglalás

A kiszolgáló ellenőrzi az eszközbemeneteket, és stdio-n keresztül vált MCP-üzeneteket.

## Mi következik?

Folytassa ezzel: [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->