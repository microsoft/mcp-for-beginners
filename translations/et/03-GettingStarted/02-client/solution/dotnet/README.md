# .NET-i kalkulaatoriklient

See õppetund järgib [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) ametliku C# SDK-ga 2.4.1.

Käivita klient, mis käivitab kohaliku .NET-i kalkulaatoriserveri.

## Mida õpid

Avasta server ja kutsu selle liitmistööriista stdio kaudu.

## Eeldused

Kasuta [.NET 10 SDK-d 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (käituskeskkonda 10.0.15).
Kasuta täielikku hoidla klooni ja käivita käsud sellest kataloogist.
Vaata üle [esimene kliendiõppetund](../../README.md).

Klient fikseerib versiooni `McpClientOptions.ProtocolVersion` väärtusele `2026-07-28`, mis välistab tagasipöördumise pärandkäepigistuse juurde. SDK avastab serveri ning saadab iga päringuga versiooni- ja võimaluste metaandmed.

## -1- Koosta server

Klient käivitab kompileeritud serveri kõrvalasuvast
[serveri](../server/README.md) projektist, seega koosta see esmalt:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Paigalda sõltuvused

```bash
dotnet restore
```

## -3- Käivita näidis

```bash
dotnet run
```

Klient loetleb `add` tööriista ja esitab `Result: Sum 4`. Serveri logiteated
võivad ilmuda ka stderr-väljundisse.

## Automatiseeritud test

Täielikus hoidla kloonis järgi [.NET-i testimisjuhiseid](../../../tests/dotnet/README.md). Testikomplekt käivitab selle kliendi ja kontrollib `Result: Sum 4` lisaks serveri protokollivastustele.

## Tõrkeotsing

Kui klient ei saa serverit käivitada, koosta kõrvalasuv `server` projekt nii, nagu
eespool näidatud, ja kontrolli SDK versiooni. Seejärel käivita klient sellest kataloogist.

## Kontrolli oma arusaamist

Miks tuleb server esmalt koostada? See klient käivitab kompileeritud serverikoostu.

## Kokkuvõte

Klient käivitab serveri, avastab selle tööriista ja kutsub seda.

## Järgmisena

Jätka [LLM-kliendi õppetunniga](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->