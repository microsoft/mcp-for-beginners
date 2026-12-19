# Pythonban futó állapotmentes alaprendszer

Ez a lecke az [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ismerje meg a felderítést, a hívásonkénti metaadatokat, a kifejezett kezelőket és a replikák közötti
engedélyezést. Olvassa el a [leckét és a csak helyi identitásra vonatkozó figyelmeztetést](../../README.md)
a HTTP-mód futtatása előtt.

## Előfeltételek és beállítás

Használja a Python 3.13.17-et. Ebben a könyvtárban hozzon létre és aktiváljon egy virtuális környezetet,
majd telepítse a pontos verziókat:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-en/Linuxon aktiválja a `source .venv/bin/activate` helyett.
A rögzített verziók: MCP SDK 2.3.0, Uvicorn 0.54.0 és httpx2 2.17.0.
Az SDK által támogatott legkorábbi verzió a 2.0.0; a tárház célverziója a 2.3.0.

## Futtatás

```powershell
python -W error client.py
```

Számítson a következők felderítésére: `2026-07-28`, valamint a szándékosan nem támogatott
verzióra (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`, továbbá
`Documents: guide`. Mindkét STDIO-hívás a következő replikát jelzi: `stdio`.

HTTP esetén hagyja futni ezt a szervert:

```powershell
python -W error server.py --http
```

Egy másik terminálban, ugyanazt a környezetet használva:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

A létrehozás és a folytatás esetén eltérő replikákra, valamint `Documents: guide`.
Állítsa le a szervert a Ctrl+C billentyűkombinációval.

Az átjáró azonnal továbbítja a válasz adatdarabjait, beleértve az előfizetési
visszaigazolásokat is. Csak a `subscriptions/listen` nem rendelkezik olvasási időkorláttal; a szokásos
hívásoknál megmarad az upstream öt másodperces időkorlátja. Lezárja az upstream választ
amikor a downstream adatfolyam véget ér. Lásd a [3.19. leckét](../../../19-subscriptions/README.md)
a változási eseményekről és az újbóli figyelésről; ennek a gyakorlófeladatnak a katalógusa nem változik.
A kifejezetten megadott szerververzió biztosítja az ajánlott válaszazonosító
metaadatokat. Ez az identitás soha nem helyettesíti az oktatási célú hitelesítő adatot.

## Ellenőrzés

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Öt sikeres tesztre és két felsorolt eszközre számítson. A tesztek elindítják és leállítják a saját
szervereiket. Az API eredetével és a bizonyítékok korlátaival kapcsolatban lásd a [leckét](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->