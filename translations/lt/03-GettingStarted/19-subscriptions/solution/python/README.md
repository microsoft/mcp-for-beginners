# Prenumeratos Python kalboje

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Klausykitės lentos pakeitimų, iš naujo gaukite duomenis po kiekvieno įvykio ir atkurkite veikimą serveriui
uždarius srautą. Pirmiausia perskaitykite [pamokos apžvalgą](../../README.md) pirmiausia.

## Būtinosios sąlygos ir sąranka

Naudokite Python 3.13.17. Šiame kataloge:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linux sistemoje aktyvinkite naudodami `source .venv/bin/activate` vietoj to.
Vienintelė prisegta versija yra MCP SDK 2.3.0.

## Paleidimas

```powershell
python -W error client.py
```

Klientas paleidžia `server.py` per stdio ir pereina vieną prenumeratos gyvavimo ciklą
ir išveda JSON ataskaitą. Palyginkite ją su
[numatoma išvestimi](../../README.md#run-the-lab).

## Patikrinimas

```powershell
python -W error -m unittest -v test_subscriptions
```

Tikėkitės 14 sėkmingų testų. Dauguma jų tiesiogiai prisijungia prie tame pačiame procese veikiančio serverio.
Ryšio praradimo testas vietoj to paleidžia SDK JSON-RPC dispečerį per atminties
srautus, uždaro serverio išvestį negavęs užbaigimo rezultato ir atveria naują
ryšį. Jis patikrina `SubscriptionLost`, pakartotinį klausymąsi, naują momentinę kopiją
po praleisto pakeitimo, įvykių pakartotinio atkūrimo nebuvimą ir naujų įvykių pristatymą.
Pakartotinio bandymo testai nukreipia serverį per `recording_relay` iš
`wire_recorder.py`atmeta pirmąjį `add_task` atsakymą ir pakartoja užklausą tiek su, tiek be
vieno `operation_key`. Dokumentuoto kliento testas paleidžia stdio klientą kaip
antrinį procesą su `--record`ir tada patikrina įrašytą seką.

## Įrašykite tinklo sąveikos seką

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Norėdami įrašyti bet kurį stdio serverį bet kuria kalba, įterpkite įrašymo įrankį prieš jo
komandą: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Žr. [Atskirkite klausymosi srautą nuo iškvietimų srauto](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->