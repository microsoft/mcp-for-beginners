# Opcionális gyakorlat: helyi kódkeresés stdio-n keresztül

Ez a lecke a következő specifikációt célozza meg: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Használd a CPython **3.13.17** és **mcp==2.3.0**, a
[Python-kliens beállítása](../README.md). A Gitre is szükséged lesz.

Hozz létre egy eldobható Git-tárházat, válaszd ki kifejezetten, majd egy MCP-klienssel
keress meg és hívj meg egy helyi keresőeszközt. Nincs szükség felhőfiókra.
A rögzített verziójú függőség telepítése után a gyakorlathoz nincs szükség hálózati kapcsolatra.

## Készíts elő egy eldobható tárházat

Ebből a könyvtárból válassz egy **új, üres** mappát. A példák létrehoznak egy
mappát ezen az útvonalon: `lookup-fixture` a rendszer ideiglenes könyvtárában, és átmásolják
csak a mellékelt példát ebbe. Ha ez az útvonal már létezik, válassz másikat.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS vagy Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

Az ügyfél elindítja `server.py` a kiválasztott könyvtárral, valódi
`server/discover`eszközöket listáz, `find_symbol`és meghívja azt a `parse_config`esetében.
Az eredmény megadja a definícióját az 1. sorban, valamint egy hívást a 6. sorban, a következőn belül:
`load_config`Próbáld meg módosítani az eldobható `example.py` fájlt, majd futtasd újra az ügyfelet.
Ha végeztél, csak az általad létrehozott eldobható mappát töröld.

## Ismerd meg a korlátokat

- Egy mappa kiválasztása nem jelent elszigetelést. A kiszolgálófolyamat ugyanazokkal az operációs
  rendszerbeli jogosultságokkal rendelkezik, mint az elindító felhasználó. Használj eldobható mappát,
  futtatás előtt vizsgálj meg minden kiszolgálót, és szükség esetén alkalmazz operációsrendszer-szintű elszigetelést.
- Ez a tesztpélda csak a következőt olvassa be: `example.py` és nem hoz létre indexet vagy gyorsítótárat.
  Más helyi kódkereső kiszolgálók írhatnak indexeket vagy gyorsítótárakat. `git init`
  maga egy `.git` könyvtárat ír.
- Ez az ügyfél nem csatlakozik modellhez. A modellhez csatlakozó ügyfél elküldheti
  a visszaadott forrássorokat a szolgáltatójának. Az ilyen integráció engedélyezése előtt
  ellenőrizd az adatokat és a jogosultságokat; ne küldj titkokat.
- Az eszköz végrehajtás nélkül elemzi a Python szintaxisát. Közvetlen név szerinti
  hívásokat jelez, nem teljes vagy ellenőrzött hívási gráfot: az aliasok, metódusok,
  dinamikus hívások, importok és futásidejű viselkedés külön elemzést igényelnek.
  A függvénydekorátorokban és alapértelmezett értékekben lévő hívásokat a befoglaló
  függvényhez rendeli, vagy annak hiányában a modulszinthez. Legfeljebb 64 KiB-ot olvas be,
  és elutasítja a szimbolikus hivatkozással megadott `example.py`.

Futtasd a [közös Module 03 Python-teszteket](../../../../tests/python/README.md)
a felderítés, a hívások és a hibakezelés teszteléséhez. Közösségi példaként a
[Sem](https://github.com/Ataraxy-Labs/sem) egy nyílt forráskódú kódkereső
kiszolgáló, amely hasonló ötleteket alkalmaz valódi tárházakra. A gyakorlat használatához nem szükséges, és
a gyakorlat nem is ajánlja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->