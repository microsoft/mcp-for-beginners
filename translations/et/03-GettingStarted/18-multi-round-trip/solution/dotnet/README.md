# Mitme edasi-tagasi vooruga sisend .NET-is

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Õpi tundma `InputRequiredException`, ajapiiranguga kaitstud olekut ja SDK-d
ning kasutaja pärisotsust küsivat esilekutsumise käsitlejat. Loe
[identiteedi- ja kordusesituse piire](../../README.md#protect-continuation-state).

## Eeltingimused ja seadistus

Kasuta standardteegi testikäivitaja jaoks .NET SDK-d 10.0.404 ja Pythonit 3.13.17.
Selles kataloogis:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` ja `ModelContextProtocol.AspNetCore` on fikseeritud versioonile
2.4.1, sihtides `net10.0`. SDK toetatud miinimumversioon on 2.0.0; see näidis kasutab
uuemat hoidla sihtversiooni. Kompileerimisel käsitletakse hoiatusi vigadena.

## Käivita

```powershell
dotnet run --no-build -- --client
```

Oodata on `input_required: original request has ended`. Sisesta `brief` kui
küsitakse, seejärel oota `complete: brief note about MCP`. Korda valikutega `decline`
või `cancel`; teadet ei tohiks ilmuda. SDK kordab olekut ja proovib uuesti alles pärast seda, kui
käsitleja tagastab kasutaja otsuse.

HTTP puhul jäta see server tööle:

```powershell
dotnet run --no-build -- --http
```

Teises terminalis:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Suhtlus on sama. Peata server klahvikombinatsiooniga Ctrl+C.

## Kontrolli

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Oodata on viit edukalt läbitud testi ja `preview_note` tööriista. Testid käivitavad ja peatavad
oma serverid. Inspector kontrollib avastamist; SDK kliendi testid katsetavad
kogu edasi-tagasi suhtlust. Vaata [API lähtekoode ja tõendusmaterjali](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->