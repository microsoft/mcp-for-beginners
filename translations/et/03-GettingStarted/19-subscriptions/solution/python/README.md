# Tellimused Pythonis

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kuula tahvli muudatusi, laadi andmed iga sündmuse korral uuesti ja taastu pärast seda, kui server
sulgeb voo. Loe kõigepealt [õppetunni ülevaadet](../../README.md) .

## Eeldused ja seadistus

Kasuta Python 3.13.17. Selles kataloogis:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-is/Linuxis aktiveeri käsuga `source .venv/bin/activate` selle asemel.
Ainus fikseeritud sõltuvusversioon on MCP SDK 2.3.0.

## Käivita

```powershell
python -W error client.py
```

Klient käivitub `server.py` stdio kaudu, läbib ühe tellimuse elutsükli
ning väljastab JSON-aruande. Võrdle seda
[oodatava väljundiga](../../README.md#run-the-lab).

## Kontrolli

```powershell
python -W error -m unittest -v test_subscriptions
```

Oodata on 14 edukalt läbitud testi. Enamik neist loob ühenduse otse protsessisisese serveriga.
Transpordiühenduse katkemise test käivitab selle asemel SDK JSON-RPC dispetšeri mälupõhiste
voogude kaudu, sulgeb serveri väljundi ilma lõpetamise tulemuseta ja avab uue
ühenduse. See kontrollib `SubscriptionLost`, uuesti kuulama asumist, värsket hetktõmmist
pärast vahelejäänud muudatust, sündmuste taasesituse puudumist ning uute sündmuste edastamist.
Korduskatsetes suunatakse serveri liiklus läbi `recording_relay` moodulist
`wire_recorder.py`, jäetakse esimene `add_task` vastus vahele ning korratakse päringut nii võtmega kui ka ilma
selle `operation_key`ta.
alamprotsessina koos `--record`ning kontrollib seejärel salvestatud jälge.

## Salvesta juhtmejälg

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Mis tahes keeles kirjutatud stdio-serveri jälje salvestamiseks pane salvesti selle
käsu ette: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Vaata [Erista kuulamisvoogu kõnevoost](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->