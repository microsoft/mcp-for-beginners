# Unos kroz više razmjena s .NET-om

Ova lekcija cilja na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naučite `InputRequiredException`, zaštićeno stanje s vremenskim ograničenjem i SDK
rukovatelj za prikupljanje podataka koji traži stvarnu odluku korisnika. Pročitajte
[granice identiteta i zaštite od ponovne reprodukcije](../../README.md#protect-continuation-state).

## Preduvjeti i postavljanje

Upotrijebite .NET SDK 10.0.404 i Python 3.13.17 za pokretač testova iz standardne biblioteke.
U ovom direktoriju:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` i `ModelContextProtocol.AspNetCore` zaključani su na
2.4.1, ciljajući `net10.0`. Minimalna podržana verzija SDK-a je 2.0.0; ovaj primjer koristi
noviju ciljnu verziju repozitorija. Kompilacija tretira upozorenja kao pogreške.

## Pokretanje

```powershell
dotnet run --no-build -- --client
```

Očekujte `input_required: original request has ended`. Upišite `brief` kada
se to zatraži, a zatim očekujte `complete: brief note about MCP`Ponovite s `decline`
ili `cancel`; ne bi se trebala pojaviti nikakva napomena. SDK odražava stanje i ponavlja pokušaj tek nakon što
rukovatelj vrati korisnikovu odluku.

Za HTTP ostavite ovaj poslužitelj pokrenut:

```powershell
dotnet run --no-build -- --http
```

U drugom terminalu:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Interakcija je ista. Zaustavite poslužitelj pomoću Ctrl+C.

## Provjera

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Očekujte pet uspješno položenih testova i alat `preview_note` Testovi pokreću i zaustavljaju
vlastite poslužitelje. Inspector provjerava otkrivanje; testovi klijenta SDK-a provjeravaju
cijelu razmjenu. Pogledajte [izvore API-ja i dokaze](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->