# Registruokite Python įrankius su schemomis

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Paleiskite žemo lygio Python serverį, kuris aprašo ir tikrina įrankio argumentus.
Schema aprašo numatomus argumentų pavadinimus ir tipus.

## Ko išmoksite

Užregistruoti įrankį su schema ir iškviesti jį iš MCP kliento.

## Būtinosios sąlygos

Naudokite CPython **3.13.17** ir **mcp==2.3.0**.

## Nustatymas ir paleidimas

Šiame kataloge:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

macOS arba Linux sistemoje aktyvinkite naudodami `source .venv/bin/activate`.
Klientas paleidžia žemo lygio stdio serverį ir iškviečia `add(5, 3)`.
Išvestyje pateikiamas `add` įrankis, o rezultato turinyje yra `8.0`.

## Ko išmoksite

`tools/schema.py` apibrėžia įvesties modelį naudodamas Pydantic – Python duomenų
tikrinimo biblioteką;
`tools/add.py` susieja schemą su jos apdorojimo funkcija. Serveris pateikia
visą `model_json_schema()` užuot rankiniu būdu iš naujo kūręs nuostolingą schemą.
Jis registruoja SDK `on_*` apdorojimo funkcijas ir pateikia įrankio klaidas, jei įvestys netinkamos.

Paleiskite [bendrinamus Python testus](../../../tests/python/README.md) iš
saugyklos šakninio katalogo. Jais tikrinamas aptikimas, sėkmingi ir netinkami iškvietimai, sąrašo
stabilumas ir kliento vykdymas ne šiame kataloge.

Šaltinio pavyzdys: [oficialus žemo lygio serverio vadovas](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Trikčių šalinimas

Jei Python negali importuoti `mcp` arba `pydantic`, aktyvinkite virtualiąją aplinką ir
paleiskite iš naujo `python -m pip install -r requirements.txt` šiame kataloge.

## Pasitikrinkite, ką išmokote

Kodėl reikia pateikti visą įvesties schemą? Ji nurodo klientams, kokius argumentus įrankis
priima, ir leidžia juos tikrinti.

## Santrauka

Serveris tikrina įrankio argumentus pagal schemą ir apdoroja kiekvieną iškvietimą.

## Kas toliau

Grįžkite į [pažangiųjų serverių pamoką](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->