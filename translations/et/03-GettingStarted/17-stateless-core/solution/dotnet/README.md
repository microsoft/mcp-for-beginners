# Olekuta tuum .NET-iga

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Õpi tundma tegelikku avastamist, päringupõhiseid metaandmeid, selgesõnalisi käepidemeid ja replikaülest
autoriseerimist. Loe [õppetundi ja ainult lokaalse identiteedi hoiatust](../../README.md)
enne HTTP-režiimi käivitamist.

## Eeltingimused ja seadistus

Kasuta standardteegi testikäivitaja jaoks .NET SDK versiooni 10.0.404 ja Pythoni versiooni 3.13.17.
Selles kataloogis:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` ja `ModelContextProtocol.AspNetCore` on lukustatud versioonile
2.4.1, sihtides `net10.0`. SDK toe alampiir on 2.0.0; see näidis kasutab
uuemat hoidla sihtversiooni. Kompileerimisel käsitletakse hoiatusi vigadena.

## Käivita

```powershell
dotnet run --no-build -- --client
```

Oota `Discovered 2026-07-28`, mõlema tööriista nime ja tulemust, mis sisaldab `guide`.
Klient lukustab versiooni ja teeb tegeliku avastamise ilma pärandsüsteemi varuvariandita.

HTTP kasutamiseks jäta see server tööle:

```powershell
dotnet run --no-build -- --http
```

Teises terminalis:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Oota JSON-tulemust, mis sisaldab `guide`. Testid kontrollivad, et loomine ja
jätkamine kasutavad eri replikaid. Peata server klahvikombinatsiooniga Ctrl+C.

## Kontrolli

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Oota viit edukalt läbitud testi ja kahte loetletud tööriista. Testid käivitavad ja peatavad oma
serverid. API päritolu ja tõendite piirangud leiad [õppetunnist](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->