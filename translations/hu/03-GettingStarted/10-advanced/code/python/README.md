# Python-eszközök regisztrálása sémákkal

Ez a lecke a következő specifikációra épül: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Futtasson egy alacsony szintű Python-kiszolgálót, amely leírja és ellenőrzi egy eszköz argumentumait.
A séma leírja az elvárt argumentumneveket és -típusokat.

## Amit megtanulsz

Eszköz regisztrálása sémával, majd meghívása MCP-ügyfélből.

## Előfeltételek

Használd a CPythont **3.13.17** és **mcp==2.3.0**.

## Beállítás és futtatás

Ebből a könyvtárból:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

macOS vagy Linux rendszeren aktiváld ezzel: `source .venv/bin/activate`.
Az ügyfél elindítja az alacsony szintű stdio-kiszolgálót, és meghívja a `add(5, 3)`.
A kimenet felsorolja a `add` eszközt, az eredménytartalom pedig ezt tartalmazza: `8.0`.

## Amit megtanulsz

`tools/schema.py` a bemeneti modellt a Pydantic, egy Pythonhoz készült adat-
érvényesítési könyvtár segítségével határozza meg;
`tools/add.py` a sémát összekapcsolja a kezelőfüggvénnyel. A kiszolgáló a
teljes `model_json_schema()` sémát hirdeti meg, ahelyett, hogy kézzel újraépítene egy veszteséges sémát.
Regisztrálja az SDK `on_*` kezelőfüggvényeit, és érvénytelen bemenet esetén eszközhibákat ad vissza.

Futtasd a [közös Python-teszteket](../../../tests/python/README.md) a
repository gyökérkönyvtárából. Ellenőrzik az eszközfelderítést, a helyes és érvénytelen hívásokat, a lista
stabilitását, valamint az ügyfél futtatását ezen a könyvtáron kívül.

Forrásminta: [hivatalos, alacsony szintű kiszolgáló-útmutató](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Hibaelhárítás

Ha a Python nem tudja importálni a `mcp` vagy a `pydantic`, aktiváld a virtuális környezetet, és
futtasd újra `python -m pip install -r requirements.txt` ebből a könyvtárból.

## Ellenőrizd a tudásodat

Miért érdemes teljes bemeneti sémát megadni? Tájékoztatja az ügyfeleket arról, hogy az eszköz milyen argumentumokat
fogad el, és lehetővé teszi az érvényesítést.

## Összefoglalás

A kiszolgáló egy séma alapján ellenőrzi az eszköz argumentumait, és kezeli az egyes hívásokat.

## Mi következik?

Térj vissza a [haladó kiszolgálóleckéhez](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->