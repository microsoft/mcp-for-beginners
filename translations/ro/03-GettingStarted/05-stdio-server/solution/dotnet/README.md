# Server MCP stdio - soluție .NET

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) cu SDK-ul C# oficial# 2.4.1.

## Prezentare generală

Această soluție comunică prin intrarea și ieșirea standard, în loc să deschidă un listener HTTP. SDK-ul implementează descoperirea, metadatele privind versiunea și capabilitățile pentru fiecare solicitare și câmpurile `resultType` .

## Ce vei învăța

Să pornești un server stdio și să-i inspectezi cele patru instrumente.

## Cerințe preliminare

- [SDK-ul .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) pentru Inspector 2.18.0
- Cunoștințe de bază despre injecția de dependențe în .NET
- Consultă [lecția despre stdio](../../README.md).

## Instrucțiuni de configurare

Execută aceste comenzi din acest director.

### Pasul 1: Restaurează dependențele

```bash
dotnet restore
```

### Pasul 2: Compilează proiectul

```bash
dotnet build
```

## Rularea serverului

Serverul stdio rulează diferit față de vechiul server bazat pe HTTP. În loc să pornească un server web, acesta comunică prin stdin/stdout:

```bash
dotnet run
```

**Important**: Serverul va părea că s-a blocat — acest lucru este normal! Așteaptă mesaje JSON-RPC de la stdin.
Serverul înregistrează numele și numerele furnizate în stderr. Folosește exemple
care nu conțin informații sensibile și verifică jurnalele înainte de a le distribui.

## Testarea serverului

Pentru verificări automate, urmează [instrucțiunile de testare .NET](../../../tests/dotnet/README.md) dintr-o clonă completă a depozitului. Acestea fixează versiunea protocolului `2026-07-28` și testează descoperirea și toate cele patru instrumente.

### Metoda 1: Utilizarea MCP Inspector (Recomandat)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Aceasta va:
1. Lansa serverul ca proces secundar
2. Deschide o interfață web pentru testare
3. Îți permite să testezi interactiv toate instrumentele serverului

### Metoda 2: Testarea directă din linia de comandă

Listează instrumentele fără a deschide interfața interactivă:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Dacă registrul tău npm nu conține versiunea fixată a Inspector,
[instrucțiunile de testare .NET](../../../tests/dotnet/README.md) explică cum să-l
compilezi din sursă. Păstrează `--protocol-era modern` pentru a evita valoarea implicită veche a CLI-ului
.

### Instrumente disponibile

Serverul oferă următoarele instrumente:

- **add_numbers(a, b)**: Adună două numere
- **multiply_numbers(a, b)**: Înmulțește două numere
- **get_greeting(name)**: Generează un salut personalizat
- **get_server_info()**: Obține informații despre server

Metodele C# sunt numite `AddNumbers`, `MultiplyNumbers`, și așa mai departe; SDK-ul MCP C# le publică în snake_case, așadar folosește aceste nume când apelezi instrumentele.

### Testarea cu Claude Desktop

Pentru a folosi acest server cu Claude Desktop, adaugă această configurație în `claude_desktop_config.json`:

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

Compilează mai întâi și folosește calea absolută către DLL-ul compilat, deoarece Claude
Desktop nu pornește serverul din acest folder. Astfel, rezultatul compilării rămâne și
în afara fluxului de protocol stdio.

## Structura proiectului

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Alegerea transportului

Această aplicație de consolă folosește `Host.CreateApplicationBuilder()` și `WithStdioServerTransport()`. Pentru un serviciu de rețea, folosește exemplul separat [Streamable HTTP](../../../06-http-streaming/solution/dotnet/README.md), care folosește ASP.NET Core și `app.MapMcp()`.

**Notă despre versiunea veche:** HTTP+SSE este depreciat. Streamable HTTP este în continuare acceptat; nu este același transport ca abordarea HTTP+SSE depreciată.

## Funcționalități pentru dezvoltare

- **Injecție de dependențe**: Suport complet pentru DI în servicii și înregistrarea în jurnal
- **Înregistrare structurată în jurnal**: Înregistrare corectă în stderr folosind `ILogger<T>`
- **Atribute pentru instrumente**: Definirea clară a instrumentelor folosind `[McpServerTool]` atribute
- **Suport asincron**: Toate instrumentele acceptă operații asincrone
- **Gestionarea erorilor**: Gestionare elegantă a erorilor și înregistrare în jurnal

## Sfaturi pentru dezvoltare

- Folosește `ILogger` pentru înregistrarea în jurnal (nu scrie niciodată direct în stdout)
- Compilează folosind `dotnet build` înainte de testare
- Testează cu Inspector pentru depanare vizuală
- Toate mesajele jurnalului sunt trimise în stderr: `Program.cs` setează `LogToStandardErrorThreshold = LogLevel.Trace` pentru loggerul de consolă, a cărui destinație implicită este stdout
- Serverul gestionează cu grație semnalele de oprire

Această soluție demonstrează transportul stdio folosind .NET și specificația MCP
actuală.

## Depanare

Dacă Inspector nu poate porni serverul, verifică dacă `dotnet build` s-a încheiat și dacă
DLL-ul compilat există la calea indicată mai sus.

## Verifică-ți înțelegerea

De ce ar trebui mesajele jurnalului serverului să fie trimise în stderr? Stdout transportă mesajele MCP către client.

## Rezumat

Serverul gestionează apelurile instrumentelor prin stdio, fără să deschidă un port HTTP.

## Ce urmează

Continuă cu [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->