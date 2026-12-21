# Kalkulaatori server .NET-i kliendile

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) koos ametliku C# SDK-ga 2.4.1.

Loo kalkulaatori server, mida kasutab .NET-i klient.

## Mida õpid

Käivita stdio-server ja ühenda see kaasrakendusega.

## Eeldused

Kasuta [.NET 10 SDK-d 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (käituskeskkonda 10.0.15) ja täielikku hoidla klooni.
Tutvu [esimese kliendi õppetunniga](../../README.md).

## Ehitamine ja käivitamine

Sellest kataloogist:

```shell
dotnet build
dotnet run --no-build
```

Server ootab stdio-päringuid ja logib stderr-i. SDK tegeleb tuvastamise, päringupõhiste protokolli metaandmete ja tulemuseümbristega. Selle `add` tööriist võtab täisarvulised argumendid `a` ja `b`; `a=2, b=4` tagastab `Sum 6`.

See [põhiklient](../dotnet/README.md) käivitab kompileeritud serveri automaatselt. Ära jäta selle jaoks eraldi serveriprotsessi tööle.

## Testimine

Järgi hoidla juurkataloogis [.NET-i testimisjuhiseid](../../../tests/dotnet/README.md). Testikomplekt kasutab ranget `2026-07-28` klienti serveri tuvastamiseks ning tööriistade loetlemiseks ja kutsumiseks `add`ning kontrollib toetamata versioonide veateateid ilma lähtestuskätluseta.

## Tõrkeotsing

Kui klient ei saa serverit käivitada, käivita `dotnet build` selles kataloogis
ja kontrolli, et valitud oleks .NET 10 SDK.

## Kontrolli oma arusaamist

Kas .NET-i klient vajab eraldi serveriprotsessi? Ei. Klient
käivitab kompileeritud serveri automaatselt.

## Kokkuvõte

Kaasrakendus käivitab selle kompileeritud serveri alamprotsessina.

## Järgmiseks

Käivita [põhiline .NET-i klient](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->