# Užduotys su Python

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Įjunkite `io.modelcontextprotocol/tasks` plėtinį, išsaugokite užduoties identifikatorių,
paleiskite iš naujo ir tikrinkite tą patį identifikatorių, kol gausite rezultatą. Pirmiausia perskaitykite
[pamokos apžvalgą](../../README.md) pirmiausia.

## Būtinosios sąlygos ir sąranka

Naudokite Python 3.13.17. Šiame kataloge:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS sistemoje/Linux sistemoje aktyvinkite naudodami `source .venv/bin/activate` vietoj to.
Fiksuojama tik MCP SDK 2.3.0 versija. SQLite pateikiama kartu su Python.

## Failai

| Failas | Paskirtis |
| --- | --- |
| `server.py` | Ataskaitų serveris. `TasksExtension` aptarnauja Tasks protokolo sąsają ir saugo užduotis SQLite duomenų bazėje. |
| `client.py` | Tasks modeliai, `TaskClient`, `TasksClientExtension`ir stdio demonstracija, kuri paleidžiama iš naujo vykstant užduočiai. |
| `wire_trace.py` | Paleidžia serverį per atmintyje veikiantį Streamable HTTP su dviem demonstraciniais klientais ir įrašo protokolo duomenis. |
| `fixtures/wire-trace-2026-07-28.json` | Į repozitorijų įtrauktas protokolo pėdsakas. |
| `test_tasks.py` | 21 testas – po vieną kiekvienam elgsenos atvejui iš [pamokos](../../README.md#verify-the-behavior). |

## Paleiskite

```powershell
python -W error client.py
```

Klientas paleidžia `server.py` tris kartus per stdio. Kiekvienas serverio procesas
naudoja tą patį SQLite failą, todėl trečiasis procesas gali tęsti užduotį, kurią antrasis
sukūrė. Klientas išveda JSON ataskaitą. Palyginkite ją su
[numatoma išvestimi](../../README.md#run-the-lab).

Klientas ištrina savo būsenos katalogą (`.task-state`) jam baigus darbą. Jei norite išsaugoti
`tasks.db` ir `handle.json` kad galėtumėte juos patikrinti, paleiskite
`python -W error client.py --keep-state`.

## Patikrinkite protokolo pėdsaką

```powershell
python -W error wire_trace.py --check
```

Tikėkitės eilutės, kuri prasideda `Checked 8 exchanges` ir baigiasi
`every request sent 2026-07-28.` Patikra taip pat patvirtina, kad kiekviena
`tasks/*` užklausa perdavė savo užduoties ID `Mcp-Name` antraštėje.

Fikstūroje įrašytas paties SDK kliento pavadinimas ir versija. Atnaujinę
SDK, sugeneruokite ją iš naujo naudodami `python -W error wire_trace.py` ir peržiūrėkite
skirtumus prieš įtraukdami ją į pakeitimus.

## Patikrinkite

```powershell
python -W error -m unittest -v test_tasks
```

Tikėkitės 21 sėkmingai išlaikyto testo. Dauguma vykdomi su atmintyje veikiančiu Streamable HTTP serveriu
ir fiktyviu laikrodžiu, todėl niekas nelaukia ir joks procesas neklauso prievado. Testas
uždaro vieną serverį ir klientą, tada paleidžia naują serverį ir klientą
tame pačiame SQLite faile. Dokumentuoto kliento testas vykdomas `client.py` kaip
antrinis procesas.

Tuos pačius testus taip pat galite paleisti naudodami pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

Tikėkitės `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->