# Brezstansko jedro z .NET

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spoznajte resnično odkrivanje, metapodatke za posamezno zahtevo, izrecne ročice in medreplikacijsko
Preberite [lekcijo in opozorilo o identiteti samo za lokalno uporabo](../../README.md)
pred zagonom načina HTTP.

## Predpogoji in nastavitev

Za testni izvajalnik iz standardne knjižnice uporabite .NET SDK 10.0.404 in Python 3.13.17.
V tem imeniku:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` in `ModelContextProtocol.AspNetCore` sta zaklenjena na
2.4.1, s ciljno različico `net10.0`. Najnižja podprta različica SDK-ja je 2.0.0; ta vzorec uporablja
novejši cilj repozitorija. Pri prevajanju se opozorila obravnavajo kot napake.

## Zaženite

```powershell
dotnet run --no-build -- --client
```

Pričakujte `Discovered 2026-07-28`, imeni obeh orodij in rezultat, ki vsebuje `guide`.
Odjemalec zaklene revizijo in izvede resnično odkrivanje brez nadomestne starejše poti.

Za HTTP naj ta strežnik ostane zagnan:

```powershell
dotnet run --no-build -- --http
```

V drugem terminalu:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Pričakujte rezultat JSON, ki vsebuje `guide`. Preizkusi preverijo, da ustvarjanje in
nadaljevanje uporabljata različni repliki. Strežnik ustavite s Ctrl+C.

## Preverjanje

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Pričakujte pet uspešnih preizkusov in dva navedena orodja. Preizkusi zaženejo in zaustavijo svoje
strežnike. Izvor API-ja in omejitve dokazov so opisani v [lekciji](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->