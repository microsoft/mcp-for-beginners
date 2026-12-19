# MCP stdio-kiszolgáló – .NET-megoldás

Ez a lecke a [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) a hivatalos C# SDK 2.4.1-es verzióját célozza.

## Áttekintés

Ez a megoldás HTTP-figyelő megnyitása helyett szabványos bemeneten és kimeneten keresztül kommunikál. Az SDK kezeli az eszközfelderítést, a kérésenkénti verzió- és képesség-metaadatokat, valamint a `resultType` mezőket.

## Amit megtanulsz

Indíts stdio-kiszolgálót, és vizsgáld meg a négy eszközét.

## Előfeltételek

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (10.0.15-ös futtatókörnyezet)
- [Node.js 26.14.0 LTS](https://nodejs.org/) az Inspector 2.18.0-s verziójához
- A .NET-függőséginjektálás alapvető ismerete
- Nézd át a [stdio-leckét](../../README.md).

## Telepítési útmutató

Futtasd ezeket a parancsokat ebből a könyvtárból.

### 1. lépés: Függőségek visszaállítása

```bash
dotnet restore
```

### 2. lépés: Projekt összeállítása

```bash
dotnet build
```

## A kiszolgáló futtatása

A stdio-kiszolgáló másképp fut, mint a régi, HTTP-alapú kiszolgáló. Webkiszolgáló indítása helyett a stdin/és a stdout között kommunikál:

```bash
dotnet run
```

**Fontos**: Úgy tűnik majd, mintha a kiszolgáló lefagyott volna – ez normális! A stdin felől JSON-RPC-üzenetekre vár.
A kiszolgáló a megadott neveket és számokat a stderr kimenetre naplózza. Használj nem érzékeny
példákat, és megosztás előtt ellenőrizd a naplókat.

## A kiszolgáló tesztelése

Az automatizált ellenőrzésekhez kövesd [a .NET-tesztekre vonatkozó útmutatót](../../../tests/dotnet/README.md) egy teljes adattárklónból. Ezek rögzítik a protokoll verzióját, `2026-07-28` és tesztelik a felderítést, valamint mind a négy eszközt.

### 1. módszer: Az MCP Inspector használata (Ajánlott)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Ez a következőket teszi:
1. Alfolyamatként elindítja a kiszolgálót
2. Tesztelésre szolgáló webes felületet nyit meg
3. Lehetővé teszi a kiszolgáló összes eszközének interaktív tesztelését

### 2. módszer: Közvetlen tesztelés parancssorból

Az eszközök felsorolása az interaktív felület megnyitása nélkül:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Ha az npm-regisztered nem tartalmazza a rögzített Inspector-kiadást, a
[.NET-tesztekre vonatkozó útmutató](../../../tests/dotnet/README.md) elmagyarázza, hogyan
építsd fel `--protocol-era modern` a CLI régi
alapértelmezésének elkerüléséhez.

### Elérhető eszközök

A kiszolgáló a következő eszközöket biztosítja:

- **add_numbers(a, b)**: Két szám összeadása
- **multiply_numbers(a, b)**: Két szám összeszorzása
- **get_greeting(name)**: Személyre szabott üdvözlés létrehozása
- **get_server_info()**: Információk lekérése a kiszolgálóról

A C# metódusok neve `AddNumbers`, `MultiplyNumbers`, és így tovább; az MCP C# SDK snake_casea snake_case formátumban teszi közzé őket, ezért ezeket a neveket használd az eszközök meghívásakor.

### Tesztelés a Claude Desktop alkalmazással

Ha ezt a kiszolgálót a Claude Desktop alkalmazással szeretnéd használni, add hozzá ezt a konfigurációt a `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

Először végezd el az összeállítást, és használd a lefordított DLL abszolút elérési útját, mert a Claude
Desktop nem ebből a könyvtárból indítja a kiszolgálót. Ez azt is biztosítja, hogy az összeállítás kimenete
ne kerüljön a stdio protokoll adatfolyamába.

## A projekt felépítése

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## A transzport kiválasztása

Ez a konzolalkalmazás a `Host.CreateApplicationBuilder()` és a `WithStdioServerTransport()`használja. Hálózati szolgáltatáshoz használd a különálló [Streamable HTTP-mintát](../../../06-http-streaming/solution/dotnet/README.md), amely az ASP.NET Core-t és a `app.MapMcp()`.

**Megjegyzés a korábbi megoldásról:** A HTTP+SSE elavult. A Streamable HTTP továbbra is támogatott; nem azonos az elavult HTTP+SSE-megközelítéssel.

## Fejlesztési funkciók

- **Függőséginjektálás**: Teljes DI-támogatás szolgáltatásokhoz és naplózáshoz
- **Strukturált naplózás**: Megfelelő naplózás a stderr kimenetre, a `ILogger<T>`
- **Eszköztulajdonságok**: Letisztult eszközdefiníció a `[McpServerTool]` attribútumok használatával
- **Aszinkron támogatás**: Minden eszköz támogatja az aszinkron műveleteket
- **Hibakezelés**: Kíméletes hibakezelés és naplózás

## Fejlesztési tippek

- Használd a `ILogger` naplózáshoz (soha ne írj közvetlenül a stdout kimenetre)
- A tesztelés előtt végezd el az összeállítást a `dotnet build` használatával
- A vizuális hibakereséshez tesztelj az Inspectorral
- Minden naplózás a stderr kimenetre kerül: `Program.cs` beállítja a `LogToStandardErrorThreshold = LogLevel.Trace` értékét a konzolnaplózóban, amelynek alapértelmezett célja a stdout
- A kiszolgáló szabályosan kezeli a leállítási jelzéseket

Ez a megoldás a .NET és az aktuális MCP
specifikáció használatával mutatja be a stdio transzportot.

## Hibaelhárítás

Ha az Inspector nem tudja elindítani a kiszolgálót, ellenőrizd, hogy az `dotnet build` sikeresen lefutott-e, és hogy
a lefordított DLL megtalálható-e a fent megadott elérési úton.

## Ellenőrizd a tudásodat

Miért kell a kiszolgáló naplóinak a stderr kimenetre kerülniük? A stdout MCP-üzeneteket továbbít az ügyfélnek.

## Összefoglalás

A kiszolgáló HTTP-port megnyitása nélkül, stdio-n keresztül kezeli az eszközhívásokat.

## Mi következik?

Folytasd ezzel: [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->