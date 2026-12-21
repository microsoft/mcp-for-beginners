# Mitme edasi-tagasi vooruga sisend Pythonis

See õppetund käsitleb [MCP spetsifikatsioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Õpi tagastama `input_required`, kaitsma olekut, küsima kasutajalt otsust ja
proovima uuesti täpse olekukajaga. Loe läbi
[õppetunni identiteedi- ja taasesituspiirid](../../README.md#protect-continuation-state).

## Eeltingimused ja seadistus

Kasuta Python 3.13.17. Selles kataloogis:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-is/Linuxis `source .venv/bin/activate` selle asemel.
Versioonid on fikseeritud: MCP SDK 2.3.0, Uvicorn 0.54.0 ja httpx2 2.17.0.
SDK toe miinimumversioon on 2.0.0; selles näites kasutatakse uuemat hoidla sihtversiooni.

## Käivita

```powershell
python -W error client.py
```

Oodata on `input_required: original request has ended`. Sisesta `brief` kui
seda küsitakse, seejärel oota `complete: brief note about MCP`. Korda käsuga `decline`
või `cancel`; teadet ei tohiks ilmuda. Klient ei edasta nõusolekut kunagi automaatselt.

HTTP puhul jäta see server tööle:

```powershell
python -W error server.py --http
```

Teises terminalis, samas keskkonnas:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Suhtlus on sama. Peata server klahvikombinatsiooniga Ctrl+C.

## Käivita URL-režiimi labor

`url_server.py` pakub `demo_forecast`, mis kogub väljamõeldud API-võtme
enda loopback-lehel. `url_client.py` näitab täpset URL-i ja küsib enne, kui see
avab brauseri, ei laadi URL-i ise kunagi ning kordab algset kutset
tulemuse saamiseks. Loe esmalt
[õppetunni läbikäiku](../../README.md#ask-in-the-browser-without-exposing-credentials)
läbi.

```powershell
python -W error url_client.py
```

Sisesta `open`, logi lehele sisse kasutajana `local-process`, sisesta näiteks võti
`demo-key-12345`ja vajuta seejärel terminalis Enter. Oodata on
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Sisesta `decline` selle asemel, et näha
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Lisa `--no-browser` URL-i printimiseks brauseri avamise asemel.

HTTP puhul jäta `python -W error url_server.py --http` tööle, seejärel käivita:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Logi lehele sisse kasutajana `local-alice`, selle identiteedina, mille see klient saadab.

Mõlemad kliendid lükkavad tagasi `resultType` , mida nad ei tunne, selle asemel et käsitada seda
täielikuna; vaata
[Enne tegutsemist kontrolli resultType'i](../../README.md#check-resulttype-before-you-act).

## Kontrolli

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Oodata on viit edukalt läbitud protokollitesti, `Ran 27 tests` koos `OK` URL-režiimi
ja `resultType` testidega ning `preview_note` tööriistaga. Testid käivitavad ja peatavad
oma serverid ning ootavad enne käivitumist, kuni iga HTTP-server vastab.
Inspector kontrollib avastamist; SDK klienditestid katsetavad kogu edasi-tagasi suhtlust.
Vaata [API lähtekoode ja tõendusmaterjali](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->