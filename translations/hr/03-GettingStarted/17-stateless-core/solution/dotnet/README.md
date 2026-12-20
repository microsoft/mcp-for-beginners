# Jezgra bez stanja s .NET-om

Ova je lekcija usmjerena na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučite stvarno otkrivanje, metapodatke po zahtjevu, eksplicitne ručke i
autorizaciju između replika. Pročitajte [lekciju i upozorenje o identitetu samo za lokalnu upotrebu](../../README.md)
prije pokretanja HTTP načina rada.

## Preduvjeti i postavljanje

Za standardni testni pokretač iz biblioteke standardnih funkcija upotrijebite .NET SDK 10.0.404 i Python 3.13.17.
U ovom direktoriju:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` i `ModelContextProtocol.AspNetCore` fiksirani su na
2.4.1, s ciljem `net10.0`. Minimalna podržana verzija SDK-a je 2.0.0; ovaj primjer upotrebljava
noviji cilj repozitorija. Kompilacija tretira upozorenja kao pogreške.

## Pokreni

```powershell
dotnet run --no-build -- --client
```

Očekujte `Discovered 2026-07-28`, oba naziva alata i rezultat koji sadrži `guide`.
Klijent fiksira reviziju i provodi stvarno otkrivanje bez zamjenskog mehanizma za naslijeđeni način rada.

Za HTTP način rada ostavite ovaj poslužitelj pokrenutim:

```powershell
dotnet run --no-build -- --http
```

U drugom terminalu:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Očekujte JSON rezultat koji sadrži `guide`. Testovi provjeravaju da stvaranje i
nastavak koriste različite replike. Zaustavite poslužitelj pritiskom na Ctrl+C.

## Provjerite

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Očekujte pet uspješnih testova i dva navedena alata. Testovi pokreću i zaustavljaju vlastite
poslužitelje. Podrijetlo API-ja i ograničenja dokaza obrađeni su u [lekciji](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->