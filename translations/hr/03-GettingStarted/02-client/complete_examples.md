# Samostalni primjeri MCP klijenata

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ovi samostalni primjeri nadopunjuju [vodič za klijenta](./README.md).
Odaberite jezik da biste vidjeli kako klijent otkriva poslužitelj i poziva njegove alate.
Primjeri ne nude svi iste operacije.

## Što ćete naučiti

Prepoznati transport, pokrenuti klijenta i pregledati rezultate njegovih alata.

## Preduvjeti

Dovršite lekcije [prvi poslužitelj](../01-first-server/README.md) i
[prvi klijent](./README.md) Instalirajte izvršno okruženje jezika i
ovisnosti navedene za odabrani primjer. Java se povezuje s već
pokrenutim poslužiteljem; ostali primjeri pokreću poslužitelj putem standardnog ulaza i
izlaza (stdio).

## Dostupni klijenti

### 1. Java klijent (`client_example_java.java`)

- **Transport**: Streamable HTTP
- **Ciljni poslužitelj**: `http://127.0.0.1:8080/mcp`
- **Značajke**:
  - Suvremeno otkrivanje i mogućnosti poslužitelja
  - Popis alata
  - Operacije kalkulatora (zbrajanje, oduzimanje, množenje, dijeljenje, pomoć)
  - Ispisuje rezultate alata

**Pokretanje:**

Datoteka deklarira `SDKClient` i upotrebljava službeni suvremeni Java SDK 2.2.0.
Pokrenite prvi Java poslužitelj, a zatim iz ove mape prevedite ovu samostalnu kopiju pomoću Jave 25
i Mavena 3.9.16. Ovaj primjer za PowerShell koristi privremenu
izlaznu mapu, a da pritom ne zamijeni izvorno rješenje:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Kad završite, uklonite tu određenu privremenu mapu.
Izlaz sadrži dostupne alate i rezultate operacija
kalkulatora te alata za pomoć.

### 2. C# klijent (`client_example_csharp.cs`)

- **Transport**: Stdio (Standardni ulaz/Izlaz)
- **Ciljni poslužitelj**: Prevedeni .NET prvi poslužitelj, pokrenut pomoću `dotnet`
- **Značajke**:
  - Automatsko pokretanje poslužitelja putem stdio transporta
  - Popis alata
  - Alat `add` alat (C# SDK objavljuje metodu `Add` kao `add`)
  - Izdvajanje tekstualnog rezultata iz `CallToolResult`

**Pokretanje:** upotrijebite .NET SDK 10.0.404. Iz ove mape izradite poslužitelj,
a zatim izradite projekt konzole pokraj primjera:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

Popis alata i `Add 5 + 3 = Sum 8` prikazuju se u izlazu.
Odaberite novu `csharp-example` mapu kako ne biste prebrisali postojeće datoteke.

### 3. TypeScript klijent (`client_example_typescript.ts`)

- **Transport**: Stdio (Standardni ulaz/Izlaz)
- **Ciljni poslužitelj**: TypeScript poslužitelj iz `01-first-server/solution/typescript`
- **Značajke**:
  - Popis alata i `add` alat
  - Popis predložaka resursa i njihovo čitanje `greeting://World`
  - Popis upita i `review-code` upit
  - Zatvara vezu kako bi se proces završio

**Pokretanje:** uz Node.js 26.14.0; klijent pokreće poslužitelj pomoću
`node build/index.js`, stoga ga pokrenite iz projekta TypeScript prvog poslužitelja.
Prije kopiranja provjerite da `src/client_example_typescript.ts` ne postoji:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

Izlaz sadrži `Add 5 + 3 = 8`, pozdravni resurs i upit za pregled.
Kopija ostaje u mapi `src` projekta prvog poslužitelja.

### 4. Python klijent (`client_example_python.py`)

- **Transport**: Stdio (Standardni ulaz/Izlaz)  
- **Ciljni poslužitelj**: Python poslužitelj iz `01-first-server/solution/python`
- **Značajke**:
  - Asinkroni/obrazac await za operacije
  - Otkrivanje alata te alati `add` i `subtract` alati
  - Popis predložaka resursa i njihovo čitanje `greeting://World`

**Pokretanje:** iz ove mape upotrijebite CPython 3.13.17 i virtualno okruženje
s instaliranim MCP Python SDK-om. Pogledajte
[vodič za prvi Python poslužitelj](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

Izlaz prikazuje alate, rezultate zbrajanja i oduzimanja te pozdrav.
Točan prikaz strukturiranih rezultata ovisi o SDK-u.

## Ključne razlike među implementacijama

| Jezik | Transport | Pokretanje poslužitelja | Izvršavanje | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | Vanjsko | Sinkrono | Java MCP SDK |
| C# | Stdio | Automatsko | Asinkrono/await | .NET MCP SDK |
| TypeScript | Stdio | Automatsko | Asinkrono/await | Node MCP SDK |
| Python | Stdio | Automatsko | AsyncIO | Python MCP SDK |

## Provjerite svoje razumijevanje

Za koji je primjer potrebno zasebno pokrenuti poslužitelj? Za Java klijent; stdio
klijenti pokreću vlastite poslužitelje.

## Sažetak

Ovi klijenti prikazuju otkrivanje i pozivanje alata putem HTTP-a ili stdio-a.

## Što slijedi

Nastavite na [lekciju o LLM klijentu](../03-llm-client/README.md).

## Otklanjanje poteškoća

### Česti problemi

1. **Veza je odbijena**: Za Javu provjerite poslužitelj i krajnju točku.
2. **Modul nije pronađen**: Instalirajte potreban MCP SDK za svoj jezik
3. **Pristup je odbijen**: Provjerite dopuštenja datoteka za stdio transport
4. **Alat nije pronađen**: Provjerite implementira li poslužitelj očekivane alate

### Savjeti za otklanjanje pogrešaka

1. **Omogućite detaljno zapisivanje** u svojem MCP SDK-u
2. **Provjerite zapisnike poslužitelja** ima li poruka o pogreškama
3. **Provjerite podudaraju li se nazivi i potpisi alata** između klijenta i poslužitelja
4. **Najprije testirajte pomoću MCP Inspectora** kako biste provjerili funkcionalnost poslužitelja

## Povezana dokumentacija

- [Glavni vodič za klijenta](./README.md)
- [Primjeri MCP poslužitelja](../01-first-server/README.md)
- [MCP s integracijom LLM-a](../03-llm-client/README.md)
- [Službena dokumentacija MCP-a](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->