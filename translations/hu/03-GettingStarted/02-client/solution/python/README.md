# Python MCP-kliens

Ez a lecke az [MCP 2026-07-28-as specifikációra összpontosít](https://modelcontextprotocol.io/specification/2026-07-28).

Futtass egy klienst, amely elindít egy helyi MCP-kiszolgálót, és kommunikál vele.

## Amit megtanulsz

Fedezze fel a szerver képességeit, olvasson be egy erőforrást, és hívjon meg egy eszközt.

## Előfeltételek

Használja a CPythont **3.13.17** és **mcp==2.3.0**.

## Beállítás és futtatás

Ebből a könyvtárból:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

macOS vagy Linux rendszeren aktiválja a következő paranccsal: `source .venv/bin/activate`.
A kliens elindítja `server.py` stdio-n keresztül, a következővel: `sys.executable`, felderíti
a szervert, felsorolja az eszközöket és az erőforrásokat, beolvassa `greeting://World`, és meghívja
`add(1, 7)`. Az eszköz eredménye `{"result": 8}`.
A stdio azt jelenti, hogy a folyamatok szabványos bemeneten és kimeneten keresztül cserélnek üzeneteket;
`sys.executable` azonosítja az ügyfelet futtató Python-értelmezőt.

## Amit megtanulsz

`Client(..., mode="2026-07-28")` megakadályozza az automatikus visszaállást egy régi
kézfogás (egy kezdeti protokoll-egyeztetési üzenetváltás). A rögzített mód gyorsítótáraz egy
szintetikus felderítési eredményt: egy generált értéket
helyben, nem pedig a szervertől kapott módon. Ennek eredményeként,
`session.discover()` a szerverrel való kapcsolatfelvétel nélkül is visszatérhet. Az ügyfél
kifejezetten használja `send_discover("2026-07-28")`ellenőrzi `DiscoverResult`és
a későbbi kérésekhez átveszi a visszaadott eredményt.
A típusos eredményobjektumok elérhetővé teszik a `.tools`, `.resources`és `.resource_templates`;
nem puszta listák.

A repository gyökérkönyvtárából futtasd a
[közös Python-teszteket](../../../tests/python/README.md).
Ezek a klienst egy másik munkakönyvtárból is futtatják.

Opcionális helyi kódkeresési gyakorlatként lásd
[kódkeresés stdio-n keresztül](./code-lookup/README.md). Ez a különbséget vizsgálja
a mappaválasztás, a folyamatengedélyek és a modelladatok kitettsége között.

Forrásminta: [hivatalos SDK-kliens transzportjai](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Hibaelhárítás

Ha a kliens nem tudja importálni `mcp`, aktiváld azt a környezetet, amelybe telepítetted
a függőségeket. Ha a felderítés sikertelen, ellenőrizd a hibaüzenetet, és győződj meg arról, hogy a
kliens- és szerverfájlok jelen vannak ebben a megoldáskönyvtárban.

## Ellenőrizd a tudásodat

Miért küld ez a kliens kifejezett felderítési kérést? A rögzített mód önmagában képes
gyorsítótárazott, szintetikus eredményt visszaadni a szerver megkeresése helyett.

## Összefoglaló

A kliens elindít egy szervert, felderíti annak képességeit, és meghív egy eszközt.

## Mi következik?

Folytassa az [LLM-kliens leckét](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->