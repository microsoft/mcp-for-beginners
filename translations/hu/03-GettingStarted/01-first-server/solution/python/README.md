# Első MCP-szerver Pythonban

Ez a lecke a következőre épül: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Készíts egy helyi szervert, amely aritmetikai eszközöket és egy üdvözlő erőforrást kínál.
A szerver szabványos bemenetet és kimenetet használ (stdio) strukturált
JSON-RPC-üzeneteket vált az ügyféllel.

## Amit megtanulsz

Indíts el egy stdio-szervert, és csatlakoztass hozzá egy ügyfelet az eszközei és az erőforrása használatához.

## Előfeltételek

Használd a CPython **3.13.17** és a hivatalos Python SDK **mcp==2.3.0**.

## Beállítás és futtatás

Ebben a könyvtárban hozz létre és aktiválj egy virtuális környezetet:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

macOS vagy Linux rendszeren ehelyett ezzel aktiváld a környezetet: `source .venv/bin/activate` parancsot.
A szerver a szabványos bemenetről várja a JSON-RPC-üzeneteket; normális, ha a terminál tétlennek látszik.
A leállításához nyomd meg a Ctrl+C billentyűkombinációt. A példakliens kipróbálásához nyiss egy második terminált,
aktiváld ugyanazt a virtuális környezetet, majd futtasd ezt a parancsot ebben a könyvtárban:

```sh
python ../../../02-client/client_example_python.py
```

Az ügyfél elindítja a saját szerverét, felderíti azt, majd meghívja `add` és `subtract`,
majd beolvassa `greeting://World`. A kimenet tartalmazza az eredményeket `8` és `6` valamint az
üdvözlő üzenetet `Hello, World!`. A szerver elérési útját az aktuális könyvtáradtól függetlenül oldja fel
A jelenlegi könyvtáradtól függetlenül oldja fel. Ha végeztél, külön állítsd le az első szervert.

## Amit megtanulsz

`MCPServer` típusmegadásokból származtatja az eszközök sémáit, és regisztrál egy dinamikus
erőforrássablont. A séma leírja az eszköz várt bemeneteit; az erőforrássablon
egy változót tartalmaz, például `{name}` változót a(z) `greeting://{name}`címen. Egy típus
Egy típus `a: int`típusjelölés, például
felderítést, kérésmetaadatokat (a kérést kísérő információkat), valamint hibákat.
Nincs szükség egyedi protokollfolyam-adapterre vagy inicializálási kézfogásra.

A tároló gyökeréből kövesd a
[közös Python-tesztelési útmutatót](../../../tests/python/README.md).
A tesztek a tényleges stdio-szervert, mindkét eszközt, az erőforrássablont,
az érvénytelen argumentumokat, a determinisztikus listákat, a gyorsítótárra vonatkozó jelzéseket és a nem támogatott verziókat vizsgálják.

Forrásminta: [a hivatalos SDK első lépései](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Hibaelhárítás

Ha az ügyfél nem tudja importálni `mcp`, aktiváld azt a környezetet, amelyben telepítetted
a függőségeket. Ha a szerver tétlennek tűnik, az normális, amíg az ügyfél
nem küld kérést stdio-n keresztül.

## Ellenőrizd, hogy érted-e

Szüksége van a példakliensnek arra a szerverre, amelyet az első terminálban indítottál el?
Nem. Elindítja a saját szerverfolyamatát.

## Összefoglalás

A szerver aritmetikai eszközöket és egy üdvözlő erőforrást biztosít stdio-n keresztül.

## Mi következik?

Folytasd ezzel: [az első kliensed](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->