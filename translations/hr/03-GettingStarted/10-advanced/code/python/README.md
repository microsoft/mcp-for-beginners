# Registrirajte Python alate sa shemama

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pokrenite Python poslužitelj niske razine koji opisuje i provjerava argumente alata.
Shema opisuje očekivane nazive i vrste argumenata.

## Što ćete naučiti

Registrirati alat pomoću sheme i pozvati ga iz MCP klijenta.

## Preduvjeti

Koristite CPython **3.13.17** i **mcp==2.3.0**.

## Postavljanje i pokretanje

Iz ovog direktorija:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Na macOS-u ili Linuxu aktivirajte pomoću `source .venv/bin/activate`.
Klijent pokreće poslužitelj niske razine preko stdio sučelja i poziva `add(5, 3)`.
Izlaz navodi `add` alat, a sadržaj rezultata sadrži `8.0`.

## Što ćete naučiti

`tools/schema.py` definira ulazni model pomoću Pydantica, Pythonove biblioteke za podatkovnu
validaciju;
`tools/add.py` uparuje shemu s pripadajućim rukovateljem. Poslužitelj oglašava
cjelovitu `model_json_schema()` umjesto da ručno ponovno izgrađuje shemu s gubitkom informacija.
Registrira SDK `on_*` rukovatelje i vraća pogreške alata za nevaljane ulaze.

Pokrenite [zajedničke Python testove](../../../tests/python/README.md) iz
korijena repozitorija. Oni provjeravaju otkrivanje, ispravne i neispravne pozive, stabilnost popisa
te izvršavanje klijenta izvan ovog direktorija.

Obrazac izvornog koda: [službeni vodič za poslužitelj niske razine](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Otklanjanje poteškoća

Ako Python ne može uvesti `mcp` ili `pydantic`, aktivirajte virtualno okruženje i
ponovno pokrenite `python -m pip install -r requirements.txt` iz ovog direktorija.

## Provjerite svoje razumijevanje

Zašto ponuditi cjelovitu ulaznu shemu? Ona klijentima govori koje argumente alat
prihvaća i omogućuje validaciju.

## Sažetak

Poslužitelj provjerava argumente alata prema shemi i obrađuje svaki poziv.

## Što slijedi

Vratite se na [naprednu lekciju o poslužitelju](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->