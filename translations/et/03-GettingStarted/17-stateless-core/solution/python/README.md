# Olekuta tuum Pythonis

See õppetund lähtub [MCP spetsifikatsioonist 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Õpi avastamist, kõnepõhiseid metaandmeid, selgesõnalisi käepidemeid ja koopiatevahelist
autoriseerimist. Loe [õppetundi ja hoiatust, et identiteet on ainult kohalik](../../README.md)
enne HTTP-režiimi käivitamist.

## Eeldused ja seadistamine

Kasuta Python 3.13.17. Loo selles kataloogis virtuaalkeskkond ja aktiveeri see,
seejärel installi täpselt määratud versioonid:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-is/Linuxis aktiveeri käsuga `source .venv/bin/activate` selle asemel.
Versioonid on MCP SDK 2.3.0, Uvicorn 0.54.0 ja httpx2 2.17.0.
SDK minimaalne toetatud versioon on 2.0.0; hoidla sihtversioon on 2.3.0.

## Käivita

```powershell
python -W error client.py
```

Eelda, et leitakse `2026-07-28`ning lükatakse tagasi tahtlikult toetamata
versioon (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`, ning
`Documents: guide`. Mõlemad STDIO-kutsed teatavad koopiast `stdio`.

HTTP puhul jäta see server tööle:

```powershell
python -W error server.py --http
```

Teises sama keskkonnaga terminalis:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Eelda, et loomise ja jätkamise puhul on koopiad erinevad, ning `Documents: guide`.
Peata server klahvikombinatsiooniga Ctrl+C.

Lüüs edastab vastuse tükid kohe, sealhulgas tellimuse
kinnitused. Ainult `subscriptions/listen` puhul pole lugemise ajalõppu; tavalistel
kõnedel säilib ülesvoolu päringu viiesekundiline ajalõpp. See sulgeb ülesvoolu vastuse
allavoolu voo lõppedes. Vt [õppetundi 3.19](../../../19-subscriptions/README.md)
muudatuste sündmuste ja uuesti kuulamise kohta; selle näidisrakenduse kataloog ei muutu.
Selgesõnaliselt määratud serveri versioon annab soovitatud vastuse identiteedi metaandmed.
See identiteet ei asenda kunagi õppetööks mõeldud mandaati.

## Kontrollimine

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Eelda, et kõik viis testi läbivad ja loendis on kaks tööriista. Testid käivitavad ja peatavad oma serverid. API päritolu ja tõendusmaterjali piirangute kohta leiad teavet
õppetunnist [õppetund](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->