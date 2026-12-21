# .NET-i Streamable HTTP server

See õppetund on suunatud [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) ametliku C# SDK 2.4.1 abil.

Käivitage kohalik kalkulaatoriserver Streamable HTTP kaudu.

## Mida õpite

Avastage HTTP-serveri liitmistööriist ja kasutage seda.

## Eeltingimused

Kasutage [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (käituskeskkonda 10.0.15) ja [Node.js 26.14.0 LTS-i](https://nodejs.org/) (Inspector 2.18.0 jaoks).
Käivitage allolevad käsud sellest kataloogist.
Vaadake üle [Streamable HTTP õppetund](../../README.md).

SDK teenindab olekuta päringuid, kasutades `server/discover`päringupõhiseid versiooni- ja võimekusmetaandmeid ning `resultType` välju. Praegused HTTP-kliendid saadavad `Mcp-Method` ning tööriistakutsete korral `Mcp-Name`; lähtestamise käepigistust ega protokolliseanssi pole.

## -1- Sõltuvuste installimine

```bash
dotnet restore
```

## -2- Näidise käivitamine

```bash
dotnet run
```

Server seob end vaikimisi aadressiga `127.0.0.1:3001` ja teenindab MCP-d Streamable
HTTP kaudu aadressil `/mcp`. Vaikimisi lubab Host-i lubatud loend ainult loopback-nimesid ja
Päringud ilma päiseta `Origin` võetakse vastu; esitatud
`Origin` peab täpselt vastama päringu skeemile ja autoriteedile. Sellel kohalikul
näidisel pole autentimist. Lisage HTTPS ja autoriseerimine ning seadistage
`AllowedHosts` oma juurutuse hostinime jaoks enne selle kaugjuurdepääsuks avamist.

## -3- Näidise testimine

Avage eraldi terminal enne alloleva (käivitamist, et veenduda serveri töös püsimises).

Kui server töötab ühes terminalis, avage teine terminal ja käivitage järgmine käsk:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

See peaks käivitama veebiserveri visuaalse liidesega, mille abil saate näidist testida.

> Valige **Streamable HTTP** edastustüübiks ja määrake URL-iks `http://127.0.0.1:3001/mcp`.

Kui server on ühendatud: 

- proovige tööriistu loetleda ja käivitada `add_numbers`, kasutades argumente 2 ja 4; tulemuses peaksite nägema arvu 6.

> [!NOTE]
> C# meetodit kutsutakse `AddNumbers`; MCP C# SDK avaldab selle snake_case kujul `add_numbers`.

### CLI-režiimis testimine

Saate selle käivitada otse CLI-režiimis, käivitades järgmise käsu:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

Loend peaks sisaldama `add_numbers` täisarvuliste sisenditega `a` ja `b`. Täielikud
vastused sisaldavad ka `resultType`, `ttlMs`ning `cacheScope`.

Tööriista kutsumiseks sisestage:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Tööriista tulemus peaks sisaldama `3`.

> [!TIP]
> Lugege lisateavet [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automatiseeritud protokollitest

Täielikust repositooriumi kloonist lähtudes järgige [.NET-i testimisjuhiseid](../../../tests/dotnet/README.md). Testikomplekt kontrollib avastamist, loetlemist, `add_numbers`toetamata versioonide tõrkeid, HTTP metaandmepäiseid, protokolliseansside puudumist ning ebausaldusväärsete päritolude, lubatud loendisse lisamata hostide ja eraldiseisvate GET-voogude tagasilükkamist.

Kui teie npm-i registris pole kinnitatud Inspectori väljalaset, selgitatakse lingitud
testimisjuhistes, kuidas see lähtekoodist koostada. Jätke
`--protocol-era modern` valituks, et vältida CLI pärandlikku vaikeväärtust.

## Tõrkeotsing

Kui Inspector ei saa ühendust, kontrollige, kas server töötab pordil 3001 ja
kas valisite Streamable HTTP ja ülal näidatud lõpp-punkti.

## Kontrolli oma arusaamist

Kas see loopback-näidis autentib helistajaid? Ei. Lisage asjakohane autoriseerimine
ja juurutuse juhtelemendid enne selle kaugjuurdepääsuks kättesaadavaks tegemist.

## Kokkuvõte

Kohalik server töötleb kalkulaatori tööriistakutseid Streamable HTTP kaudu.

## Järgmisena

Jätkake [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->