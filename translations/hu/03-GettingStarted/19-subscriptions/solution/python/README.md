# Feliratkozások Pythonban

Ez a lecke a [2026-07-28-as MCP-specifikációt célozza](https://modelcontextprotocol.io/specification/2026-07-28).

Figyelje a tábla változásait, kérje le újra az adatokat minden eseménynél, és álljon helyre, miután a kiszolgáló
lezárja az adatfolyamot. Először olvassa el a [lecke áttekintését](../../README.md) először.

## Előfeltételek és beállítás

Használja a Python 3.13.17-et. Ebben a könyvtárban:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-en//Linuxon ehelyett a következő paranccsal aktiválja `source .venv/bin/activate` a virtuális környezetet.
Az egyetlen rögzített függőség az MCP SDK 2.3.0.

## Futtatás

```powershell
python -W error client.py
```

Az ügyfél elindul `server.py` stdio-n keresztül, végigmegy egy feliratkozási
életcikluson, és JSON-jelentést ír ki. Hasonlítsa össze a
[várt kimenettel](../../README.md#run-the-lab).

## Ellenőrzés

```powershell
python -W error -m unittest -v test_subscriptions
```

14 sikeres tesztre számítson. A legtöbb közvetlenül egy folyamaton belüli kiszolgálóhoz csatlakozik.
A kapcsolatvesztést tesztelő eset ehelyett az SDK JSON-RPC diszpécserét memóriabeli
adatfolyamokon futtatja, befejezési eredmény nélkül lezárja a kiszolgáló kimenetét, majd új
kapcsolatot nyit. Ellenőrzi a `SubscriptionLost`, az újbóli figyelést, egy friss pillanatképet
egy kihagyott változás után, az események visszajátszásának hiányát és az új események kézbesítését.
Az újrapróbálkozási tesztek a kiszolgálót ezen keresztül irányítják `recording_relay` forrásból
`wire_recorder.py`, eldobják az első `add_task` választ, majd újrapróbálkoznak a(z)
egy `operation_key`. A dokumentált kliens tesztje a stdio-klienst
alfolyamatként futtatja a(z) `--record`, majd ellenőrzi a rögzített nyomvonalat.

## Protokollnyomvonal rögzítése

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Bármilyen nyelven írt stdio-kiszolgáló rögzítéséhez helyezze a rögzítőt a
parancsa elé: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Lásd: [Különböztesse meg a figyelési adatfolyamot a hívási adatfolyamtól](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->