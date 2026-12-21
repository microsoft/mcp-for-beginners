# .NET-i esimene server

See õppetund järgib [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) koos ametliku C# SDK 2.4.1.

Käivita kohalik .NET-server, mis pakub liitmistööriista.

## Mida õpid

Käivita server stdio kaudu ja uuri selle tööriista.

## Eeltingimused

Kasuta [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (käituskeskkonda 10.0.15). Inspector 2.18.0 jaoks installi [Node.js 26.14.0 LTS](https://nodejs.org/).
Käivita alltoodud käsud sellest kataloogist.
Vaata üle [esimese serveri õppetund](../../README.md).

SDK haldab `server/discover`, päringupõhiseid versiooni- ja võimekuse metaandmeid ning `resultType` välju. Automatiseeritud test fikseerib protokolliversiooni, et see ei saaks märkamatult vanemale käepigistusele tagasi langeda.

## -1- Sõltuvuste installimine

```bash
dotnet restore
```

## -2- Näidise käivitamine

```bash
dotnet run
```

Server kasutab stdio-transporti: see ootab klienti stdin-is ja kirjutab logiteated stderr-i. Vajuta `Ctrl+C` selle peatamiseks.

## -3- Näidise testimine

Inspector käivitab serveri oma koopia, seega pole vaja 2. sammus käivitatud serverit töös hoida. Käivita järgmine käsk:

Koosta esmalt ja käivita seejärel kompileeritud server, et pakettide taastamine või koosteväljund protokolli ei segaks:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

See peaks käivitama visuaalse liidesega veebiserveri, mille abil saad näidist testida.

Kui server on ühendatud, proovi tööriistu loetleda ja käivita `add`, argumentidega 2 ja 4 peaksid tulemuses nägema `Sum 6` tulemust.

### Testimine CLI-režiimis

Saad selle käivitada otse CLI-režiimis, käivitades järgmise käsu:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

Loend peaks sisaldama `add` ja selle täisarvulisi argumente `a` ning `b`. Täielikud
vastused sisaldavad protokolli välju, näiteks `resultType`, `ttlMs`ja
`cacheScope`. Serveri logid võivad ilmuda ka stderr-is.

> [!NOTE]
> C# meetodit kutsutakse `Add`, kuid MCP C# SDK avaldab tööriistade nimed kujul snake_case, seega nimetatakse tööriista `add`.

Tööriista käivitamiseks sisesta:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Tööriista tulemus peaks sisaldama `Sum 3`.

> [!TIP]
> Lisateavet [MCP Inspectorist](https://github.com/modelcontextprotocol/inspector).

### Automatiseeritud protokollitest

Täielikust hoidla kloonist alates järgi [.NET-i testimisjuhiseid](../../../tests/dotnet/README.md). Need koostavad selle serveri ja kontrollivad avastamist, tööriistade loetlemist, `add`ning toetamata protokolliversiooni tagasilükkamist.

Kui sinu npm-i registris pole kinnitatud Inspectori väljalaset, selgitatakse lingitud
testijuhistes, kuidas seda lähtekoodist koostada. Hoia
`--protocol-era modern` CLI pärandvaikeseadistuse vältimiseks.

## Tõrkeotsing

Kui Inspector ei saa serverit käivitada, kontrolli, kas `dotnet build` on lõpule viidud ja
kompileeritud DLL asub eespool näidatud asukohas.

## Kontrolli oma arusaamist

Miks tuleks enne Inspectori käivitamist koostada? Kompileeritud serveri käivitamine väldib
koosteväljundi lisamist stdio-protokolli voogu.

## Kokkuvõte

Inspector käivitab serveri ja kutsub stdio kaudu selle liitmistööriista.

## Järgmisena

Jätka teemaga [sinu esimene klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->